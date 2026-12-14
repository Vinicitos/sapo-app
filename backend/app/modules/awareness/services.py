from fastapi import HTTPException
from sqlalchemy import select, update

from app.modules.awareness.models import ProgramPlan
from app.modules.maturity.models import Assessment


def list_plans(session, org):
    return session.scalars(
        select(ProgramPlan)
        .where(ProgramPlan.organization_id == org)
        .order_by(ProgramPlan.start_date.desc(), ProgramPlan.id.desc())
    ).all()


def save_plan(session, org, payload, plan_id=None):
    if payload.status == "planned" and not payload.activities:
        raise HTTPException(422, "plan_schedule_required")
    if payload.assessment_id is not None and not session.scalar(
        select(Assessment.id).where(
            Assessment.id == payload.assessment_id, Assessment.organization_id == org
        )
    ):
        raise HTTPException(422, "plan_assessment_invalid")
    fields = payload.model_dump(exclude={"revision"})
    fields["activities"] = [a.model_dump(mode="json") for a in payload.activities]
    if plan_id is None:
        row = ProgramPlan(organization_id=org, **fields)
        session.add(row)
    else:
        row = session.scalar(
            select(ProgramPlan).where(ProgramPlan.id == plan_id, ProgramPlan.organization_id == org)
        )
        if row is None:
            raise HTTPException(404, "plan_not_found")
        changed = session.execute(
            update(ProgramPlan)
            .where(
                ProgramPlan.id == plan_id,
                ProgramPlan.organization_id == org,
                ProgramPlan.revision == payload.revision,
            )
            .values(**fields, revision=payload.revision + 1)
        )
        if changed.rowcount != 1:
            session.rollback()
            raise HTTPException(409, "plan_changed")
    session.commit()
    return row
