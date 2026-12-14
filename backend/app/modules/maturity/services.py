from fastapi import HTTPException
from sqlalchemy import select, update
from sqlalchemy.orm import Session

from app.modules.auth.models import Installation
from app.modules.maturity.models import Answer, Assessment, Domain, DomainNote, Framework, Question
from app.modules.maturity.schemas import AssessmentCreate, ProgressWrite
from app.modules.maturity.wording import WORDING_VERSION, question_wording
from app.modules.organizations.models import Organization


def organization_exists(session: Session, organization_id: int):
    if session.get(Organization, organization_id) is None:
        raise HTTPException(404, "Organização não encontrada")


def scoped_assessment(session: Session, organization_id: int, assessment_id: int):
    assessment = session.scalar(
        select(Assessment).where(
            Assessment.id == assessment_id, Assessment.organization_id == organization_id
        )
    )
    if assessment is None:
        raise HTTPException(404, "Avaliação não encontrada nesta organização")
    return assessment


def read_assessment(session: Session, organization_id: int, assessment_id: int):
    assessment = scoped_assessment(session, organization_id, assessment_id)
    framework = session.get(Framework, assessment.framework_id)
    domains = session.scalars(
        select(Domain).where(Domain.framework_id == assessment.framework_id).order_by(Domain.id)
    ).all()
    questions = session.scalars(
        select(Question)
        .join(Domain)
        .where(Domain.framework_id == assessment.framework_id)
        .order_by(Question.id)
    ).all()
    answers = {
        a.question_id: a
        for a in session.scalars(select(Answer).where(Answer.assessment_id == assessment_id))
    }
    notes = {
        n.domain_id: n.text
        for n in session.scalars(
            select(DomainNote).where(DomainNote.assessment_id == assessment_id)
        )
    }
    result_domains = []
    for domain in domains:
        rows = []
        for q in questions:
            if q.domain_id != domain.id:
                continue
            answer = answers.get(q.id)
            rows.append(
                {
                    "id": q.id,
                    "code": q.code,
                    **question_wording(q, framework.version),
                    "source": q.source,
                    "response_options": q.response_options or [],
                    "value": answer.value if answer else None,
                    "evidence": answer.evidence if answer else None,
                }
            )
        result_domains.append(
            {
                "id": domain.id,
                "name": domain.name,
                "answered": sum(r["value"] is not None for r in rows),
                "total": len(rows),
                "note": notes.get(domain.id, ""),
                "questions": rows,
            }
        )
    return {
        "id": assessment.id,
        "organization_id": organization_id,
        "title": assessment.title,
        "framework_id": assessment.framework_id,
        "status": assessment.status,
        "scoring_status": "scored_local_policy"
        if assessment.status == "completed"
        else "pending_methodology_review",
        "revision": assessment.revision,
        "framework": framework,
        "wording_version": WORDING_VERSION if framework.version == "source-v1" else None,
        "answered": sum(d["answered"] for d in result_domains),
        "total": len(questions),
        "domains": result_domains,
    }


def create_assessment(session: Session, organization_id: int, payload: AssessmentCreate):
    organization_exists(session, organization_id)
    framework = session.get(Framework, payload.framework_id)
    if framework is None or framework.status != "reference":
        raise HTTPException(422, "Selecione um catálogo de referência do protótipo")
    questions = session.scalars(
        select(Question).join(Domain).where(Domain.framework_id == framework.id)
    ).all()
    if not questions or any(not q.response_options for q in questions):
        raise HTTPException(422, "Catálogo sem opções de resposta completas")
    assessment = Assessment(
        organization_id=organization_id,
        framework_id=framework.id,
        title=payload.title,
        status="draft",
    )
    session.add(assessment)
    session.commit()
    return read_assessment(session, organization_id, assessment.id)


def claim_revision(session: Session, assessment: Assessment, revision: int, status: str):
    if assessment.status not in {"draft", "in_progress"}:
        raise HTTPException(409, "Avaliação enviada para revisão; respostas bloqueadas")
    result = session.execute(
        update(Assessment)
        .where(
            Assessment.id == assessment.id,
            Assessment.revision == revision,
            Assessment.status.in_(["draft", "in_progress"]),
        )
        .values(revision=revision + 1, status=status)
        .execution_options(synchronize_session=False)
    )
    if result.rowcount != 1:
        session.rollback()
        raise HTTPException(409, "A avaliação foi alterada. Recarregue antes de salvar.")


def save_progress(
    session: Session, organization_id: int, assessment_id: int, payload: ProgressWrite
):
    assessment = scoped_assessment(session, organization_id, assessment_id)
    questions = {
        q.id: q
        for q in session.scalars(
            select(Question).join(Domain).where(Domain.framework_id == assessment.framework_id)
        )
    }
    domain_ids = set(
        session.scalars(select(Domain.id).where(Domain.framework_id == assessment.framework_id))
    )
    for item in payload.answers:
        question = questions.get(item.question_id)
        if question is None:
            raise HTTPException(422, "Pergunta fora do framework da avaliação")
        if item.value is not None and item.value not in (question.response_options or []):
            raise HTTPException(422, "Resposta não permitida para esta pergunta")
        if item.value is None and item.evidence:
            raise HTTPException(422, "Selecione uma resposta antes de registrar evidência")
    if any(note.domain_id not in domain_ids for note in payload.notes):
        raise HTTPException(422, "Observação fora do framework da avaliação")
    claim_revision(session, assessment, payload.revision, "in_progress")
    for item in payload.answers:
        answer = session.scalar(
            select(Answer).where(
                Answer.assessment_id == assessment_id, Answer.question_id == item.question_id
            )
        )
        if item.value is None:
            if answer:
                session.delete(answer)
        elif answer:
            answer.value, answer.evidence = item.value, item.evidence
        else:
            session.add(
                Answer(
                    assessment_id=assessment_id,
                    question_id=item.question_id,
                    value=item.value,
                    evidence=item.evidence,
                )
            )
    for item in payload.notes:
        note = session.get(DomainNote, (assessment_id, item.domain_id))
        if note:
            note.text = item.text
        else:
            session.add(
                DomainNote(assessment_id=assessment_id, domain_id=item.domain_id, text=item.text)
            )
    session.commit()
    return read_assessment(session, organization_id, assessment_id)


def submit_for_review(session: Session, organization_id: int, assessment_id: int, revision: int):
    current = read_assessment(session, organization_id, assessment_id)
    if current["revision"] != revision:
        raise HTTPException(409, "A avaliação foi alterada. Recarregue antes de enviar.")
    if current["total"] == 0 or current["answered"] != current["total"]:
        raise HTTPException(422, "Responda todas as perguntas antes de enviar para revisão")
    assessment = scoped_assessment(session, organization_id, assessment_id)
    claim_revision(session, assessment, revision, "awaiting_review")
    session.expire(assessment)
    from app.modules.maturity.evolution import generate

    generate(session, organization_id, assessment_id, commit=False)
    session.commit()
    return read_assessment(session, organization_id, assessment_id)


def start_assessment(session: Session, organization_id: int, previous_id: int | None = None):
    # Serialize starts within the one company installation; reuse its latest assessment.
    installation = session.scalar(
        select(Installation)
        .where(Installation.id == 1, Installation.organization_id == organization_id)
        .with_for_update()
    )
    if installation is None:
        raise HTTPException(404, "company_not_found")
    latest = session.scalar(
        select(Assessment)
        .where(Assessment.organization_id == organization_id)
        .order_by(Assessment.id.desc())
        .limit(1)
    )
    if previous_id is not None and (
        not latest or latest.id != previous_id or latest.status != "completed"
    ):
        raise HTTPException(409, "Conclua o ciclo atual antes de iniciar outro.")
    if latest and previous_id is None:
        return read_assessment(session, organization_id, latest.id)
    framework = session.scalar(
        select(Framework).where(Framework.version == "source-v1", Framework.status == "reference")
    )
    return create_assessment(
        session,
        organization_id,
        AssessmentCreate(framework_id=framework.id, title="Avaliação de maturidade"),
    )
