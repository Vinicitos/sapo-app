"""Action suggestions and reassessment history; baseline answers remain immutable."""

import json
from datetime import datetime, timezone
from importlib.resources import files
from uuid import uuid4

from fastapi import HTTPException
from sqlalchemy import select, update

from app.modules.framework_library.content import content_root, manifest
from app.modules.maturity.action_models import ActionEvolution, ActionPlan
from app.modules.maturity.models import Question
from app.modules.maturity.result_models import MaturityResult
from app.modules.maturity.results import calculate, result_read
from app.modules.maturity.services import read_assessment, scoped_assessment


def generate(session, organization_id, assessment_id, commit=True):
    assessment = scoped_assessment(session, organization_id, assessment_id)
    session.refresh(assessment, with_for_update=True)
    if assessment.status not in {"awaiting_review", "completed"}:
        raise HTTPException(409, "Envie todas as respostas antes de gerar o plano de ação.")
    current = read_assessment(session, organization_id, assessment_id)
    existing = {
        a.question_id
        for a in session.scalars(
            select(ActionPlan).where(ActionPlan.assessment_id == assessment_id)
        )
    }
    templates = json.loads(
        files("app.modules.maturity").joinpath("action_templates.json").read_text(encoding="utf-8")
    )
    index = manifest()
    document = next(d for d in index["documents"] if d["id"] == "pt-lifecycle")
    markdown = content_root().joinpath(f"documents/{document['id']}.md").read_bytes()
    import hashlib

    if hashlib.sha256(markdown).hexdigest() != document["sha256"]:
        raise HTTPException(409, "O material mudou. Revise a biblioteca.")
    for domain in current["domains"]:
        for q in domain["questions"]:
            if q["id"] in existing or q["value"] in {None, "Sim", "Completo"}:
                continue
            title = templates["titles"][q["code"]]
            description = "Implemente ou aperfeiçoe esta prática e registre evidências antes de reavaliar a questão."
            session.add(
                ActionPlan(
                    assessment_id=assessment_id,
                    question_id=q["id"],
                    assessment_revision=assessment.revision,
                    answer_snapshot=q["value"],
                    title=title["pt"],
                    description=description,
                    responsible="A definir",
                    status="planned",
                    priority="medium",
                    evidence="",
                    document_id=document["id"],
                    document_sha256=document["sha256"],
                    document_commit=index["commit"],
                    document_markdown=markdown.decode("utf-8"),
                    generation={
                        "version": templates["version"],
                        "code": q["code"],
                        "title_pt": title["pt"],
                        "title_en": title["en"],
                        "description_pt": description,
                        "description_en": "Implement or improve this practice and record evidence before reassessing the question.",
                    },
                )
            )
    if commit:
        session.commit()
    else:
        session.flush()
    return session.scalars(
        select(ActionPlan).where(ActionPlan.assessment_id == assessment_id).order_by(ActionPlan.id)
    ).all()


def record(
    session,
    organization_id,
    assessment_id,
    action_id,
    user_id,
    payload,
    *,
    batch_id=None,
    commit=True,
):
    assessment = scoped_assessment(session, organization_id, assessment_id)
    session.refresh(assessment, with_for_update=True)
    action = session.scalar(
        select(ActionPlan)
        .where(ActionPlan.id == action_id, ActionPlan.assessment_id == assessment_id)
        .with_for_update()
    )
    if not action:
        raise HTTPException(404, "Ação não encontrada.")
    if action.status != "done":
        raise HTTPException(409, "Conclua a ação com evidência antes de reavaliar a questão.")
    question = session.get(Question, action.question_id)
    if payload.value not in question.response_options:
        raise HTTPException(422, "Resposta não permitida para esta pergunta")
    previous = session.scalar(
        select(ActionEvolution)
        .where(ActionEvolution.action_id == action_id)
        .order_by(ActionEvolution.id.desc())
        .limit(1)
    )
    changed = session.execute(
        update(ActionPlan)
        .where(
            ActionPlan.id == action.id,
            ActionPlan.revision == payload.revision,
            ActionPlan.status == "done",
        )
        .values(revision=payload.revision + 1, updated_at=datetime.now(timezone.utc))
    )
    if changed.rowcount != 1:
        session.rollback()
        raise HTTPException(409, "A ação foi alterada. Recarregue antes de salvar.")
    session.add(
        ActionEvolution(
            batch_id=batch_id,
            action_id=action.id,
            action_revision=payload.revision,
            author_id=user_id,
            previous_value=previous.value if previous else action.answer_snapshot,
            value=payload.value,
            evidence=payload.evidence,
        )
    )
    if not commit:
        session.flush()
        return
    session.commit()
    return history(session, organization_id, assessment_id)


def record_batch(session, organization_id, assessment_id, user_id, payload):
    assessment = scoped_assessment(session, organization_id, assessment_id)
    # Serialize cycles so events from concurrent batches cannot interleave.
    session.refresh(assessment, with_for_update=True)
    batch_id = str(uuid4())
    try:
        for item in sorted(payload.items, key=lambda item: item.action_id):
            record(
                session,
                organization_id,
                assessment_id,
                item.action_id,
                user_id,
                item,
                batch_id=batch_id,
                commit=False,
            )
        session.commit()
    except Exception:
        session.rollback()
        raise
    return history(session, organization_id, assessment_id)


def history(session, organization_id, assessment_id):
    scoped_assessment(session, organization_id, assessment_id)
    rows = session.execute(
        select(ActionEvolution, ActionPlan.question_id)
        .join(ActionPlan, ActionPlan.id == ActionEvolution.action_id)
        .where(ActionPlan.assessment_id == assessment_id)
        .order_by(ActionEvolution.id)
    ).all()
    entries = [
        {
            "id": e.id,
            "batch_id": e.batch_id,
            "action_id": e.action_id,
            "question_id": question_id,
            "previous_value": e.previous_value,
            "value": e.value,
            "evidence": e.evidence,
            "created_at": e.created_at,
            "author_id": e.author_id,
        }
        for e, question_id in rows
    ]
    baseline = result_read(session, organization_id, assessment_id)
    evolved = None
    timeline = []
    if baseline:
        # Reconstruct each observation with the inputs and rules preserved at completion.
        record = session.get(MaturityResult, assessment_id)
        answers = {a["question_id"]: a["value"] for a in record.inputs["answers"]}
        timeline.append({"entry_id": None, "at": None, "result": baseline["result"]})
        evolved = baseline["result"]
        for index, entry in enumerate(entries):
            answers[entry["question_id"]] = entry["value"]
            if (
                entry["batch_id"]
                and index + 1 < len(entries)
                and entries[index + 1]["batch_id"] == entry["batch_id"]
            ):
                continue
            evolved = calculate(
                baseline["policy"]["rules"],
                {
                    "answers": [
                        {"question_id": key, "value": value} for key, value in answers.items()
                    ]
                },
            )
            timeline.append({"entry_id": entry["id"], "at": entry["created_at"], "result": evolved})
    return {
        "entries": entries,
        "timeline": timeline,
        "baseline": baseline["result"] if baseline else None,
        "current": evolved,
        "policy_hash": baseline["policy"]["hash"] if baseline else None,
    }
