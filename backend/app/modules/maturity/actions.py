import hashlib
from datetime import datetime, timezone

from fastapi import HTTPException
from sqlalchemy import select, update
from sqlalchemy.exc import IntegrityError

from app.modules.framework_library.content import content_root, manifest
from app.modules.maturity.action_models import ActionPlan
from app.modules.maturity.models import Answer, Domain, Question
from app.modules.maturity.services import scoped_assessment


def list_actions(session, organization_id, assessment_id):
    scoped_assessment(session, organization_id, assessment_id)
    return session.scalars(
        select(ActionPlan).where(ActionPlan.assessment_id == assessment_id).order_by(ActionPlan.id)
    ).all()


def create_action(session, organization_id, assessment_id, payload):
    if payload.status == "done" and not payload.evidence:
        raise HTTPException(422, "Registre a evidência antes de concluir a ação.")
    assessment = scoped_assessment(session, organization_id, assessment_id)
    # Lock the assessment revision while taking the answer snapshot.
    session.refresh(assessment, with_for_update=True)
    if assessment.revision != payload.assessment_revision:
        raise HTTPException(409, "Recarregue o diagnóstico antes de criar a ação.")
    question = session.scalar(
        select(Question)
        .join(Domain)
        .where(Question.id == payload.question_id, Domain.framework_id == assessment.framework_id)
    )
    answer = session.scalar(
        select(Answer).where(
            Answer.assessment_id == assessment_id, Answer.question_id == payload.question_id
        )
    )
    if not question or not answer or answer.value in {"Sim", "Completo"}:
        raise HTTPException(422, "Selecione um ponto respondido para revisar.")
    index = manifest()
    document = next(
        (
            d
            for d in index["documents"]
            if d["id"] == payload.document_id
            and d["id"].endswith(("-getting-started", "-lifecycle"))
        ),
        None,
    )
    if not document:
        raise HTTPException(422, "Selecione um material de apoio disponível.")
    markdown = content_root().joinpath(f"documents/{document['id']}.md").read_bytes()
    if hashlib.sha256(markdown).hexdigest() != document["sha256"]:
        raise HTTPException(409, "O material mudou. Revise a biblioteca.")
    fields = payload.model_dump(exclude={"question_id", "assessment_revision", "document_id"})
    action = ActionPlan(
        **fields,
        assessment_id=assessment_id,
        question_id=question.id,
        assessment_revision=assessment.revision,
        answer_snapshot=answer.value,
        document_id=document["id"],
        document_sha256=document["sha256"],
        document_commit=index["commit"],
        document_markdown=markdown.decode("utf-8"),
    )
    session.add(action)
    try:
        session.commit()
    except IntegrityError:
        session.rollback()
        raise HTTPException(409, "Já existe uma ação para este ponto.") from None
    return action


def update_action(session, organization_id, assessment_id, action_id, payload):
    scoped_assessment(session, organization_id, assessment_id)
    fields = payload.model_dump(exclude={"revision"})
    if payload.status == "done" and not payload.evidence:
        raise HTTPException(422, "Registre a evidência antes de concluir a ação.")
    result = session.execute(
        update(ActionPlan)
        .where(
            ActionPlan.id == action_id,
            ActionPlan.assessment_id == assessment_id,
            ActionPlan.revision == payload.revision,
        )
        .values(**fields, revision=payload.revision + 1, updated_at=datetime.now(timezone.utc))
    )
    if result.rowcount != 1:
        session.rollback()
        raise HTTPException(409, "A ação foi alterada. Recarregue antes de salvar.")
    session.commit()
    return session.get(ActionPlan, action_id)


def action_document(session, organization_id, assessment_id, action_id):
    scoped_assessment(session, organization_id, assessment_id)
    action = session.scalar(
        select(ActionPlan).where(
            ActionPlan.id == action_id, ActionPlan.assessment_id == assessment_id
        )
    )
    if not action:
        raise HTTPException(404, "Ação não encontrada.")
    return {
        "id": action.document_id,
        "sha256": action.document_sha256,
        "commit": action.document_commit,
        "markdown": action.document_markdown,
    }
