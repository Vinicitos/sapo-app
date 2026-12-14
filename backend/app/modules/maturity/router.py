from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.access import current_identity, require_company
from app.core.database import get_session
from app.modules.maturity import actions, evolution, results, services
from app.modules.maturity.action_schemas import (
    ActionCreate,
    ActionRead,
    ActionUpdate,
    EvolutionBatch,
    EvolutionWrite,
)
from app.modules.maturity.models import Assessment, Framework
from app.modules.maturity.phase import require_answers
from app.modules.maturity.policy import qualitative_diagnosis
from app.modules.maturity.result_schemas import CompleteWrite, PolicyApproval
from app.modules.maturity.schemas import (
    AssessmentCreate,
    AssessmentRead,
    AssessmentSummary,
    FrameworkRead,
    ProgressWrite,
    RevisionWrite,
)

router = APIRouter(
    tags=["Maturity"], dependencies=[Depends(require_company), Depends(require_answers)]
)
Db = Annotated[Session, Depends(get_session)]


@router.get("/organizations/{organization_id}/maturity-policy/proposal")
def proposed_policy(organization_id: int, session: Db):
    return results.proposal(session)


@router.get("/organizations/{organization_id}/maturity-policy")
def approved_policies(organization_id: int, session: Db):
    return results.policy_list(session, organization_id)


@router.post("/organizations/{organization_id}/maturity-policy", status_code=201)
def approve_policy(
    organization_id: int, payload: PolicyApproval, session: Db, identity=Depends(current_identity)
):
    return results.approve(session, organization_id, identity["user_id"], payload)


@router.get("/organizations/{organization_id}/assessments/{assessment_id}/result")
def saved_result(organization_id: int, assessment_id: int, session: Db):
    return results.result_read(session, organization_id, assessment_id)


@router.post("/organizations/{organization_id}/assessments/{assessment_id}/complete")
def complete_result(
    organization_id: int,
    assessment_id: int,
    payload: CompleteWrite,
    session: Db,
    identity=Depends(current_identity),
):
    return results.complete(session, organization_id, assessment_id, identity["user_id"], payload)


@router.post("/maturity/start", response_model=AssessmentRead)
def start(session: Db, identity=Depends(current_identity)):
    return services.start_assessment(session, identity["organization_id"])


@router.post("/maturity/new-cycle/{previous_id}", response_model=AssessmentRead, status_code=201)
def new_cycle(previous_id: int, session: Db, identity=Depends(current_identity)):
    return services.start_assessment(session, identity["organization_id"], previous_id)


@router.get("/frameworks", response_model=list[FrameworkRead])
def frameworks(session: Db):
    return session.scalars(select(Framework).where(Framework.status == "reference")).all()


@router.get("/organizations/{organization_id}/assessments", response_model=list[AssessmentSummary])
def assessments(organization_id: int, session: Db):
    services.organization_exists(session, organization_id)
    rows = session.scalars(
        select(Assessment)
        .where(Assessment.organization_id == organization_id)
        .order_by(Assessment.id.desc())
        .limit(100)
    ).all()
    return [services.read_assessment(session, organization_id, a.id) for a in rows]


@router.post(
    "/organizations/{organization_id}/assessments", response_model=AssessmentRead, status_code=201
)
def create(organization_id: int, payload: AssessmentCreate, session: Db):
    return services.create_assessment(session, organization_id, payload)


@router.get(
    "/organizations/{organization_id}/assessments/{assessment_id}", response_model=AssessmentRead
)
def detail(organization_id: int, assessment_id: int, session: Db):
    return services.read_assessment(session, organization_id, assessment_id)


@router.get("/organizations/{organization_id}/assessments/{assessment_id}/diagnosis")
def diagnosis(organization_id: int, assessment_id: int, session: Db):
    return qualitative_diagnosis(services.read_assessment(session, organization_id, assessment_id))


@router.get(
    "/organizations/{organization_id}/assessments/{assessment_id}/actions",
    response_model=list[ActionRead],
)
def action_list(organization_id: int, assessment_id: int, session: Db):
    return actions.list_actions(session, organization_id, assessment_id)


@router.post(
    "/organizations/{organization_id}/assessments/{assessment_id}/actions",
    response_model=ActionRead,
    status_code=201,
)
def action_create(organization_id: int, assessment_id: int, payload: ActionCreate, session: Db):
    return actions.create_action(session, organization_id, assessment_id, payload)


@router.put(
    "/organizations/{organization_id}/assessments/{assessment_id}/actions/{action_id}",
    response_model=ActionRead,
)
def action_update(
    organization_id: int, assessment_id: int, action_id: int, payload: ActionUpdate, session: Db
):
    return actions.update_action(session, organization_id, assessment_id, action_id, payload)


@router.get(
    "/organizations/{organization_id}/assessments/{assessment_id}/actions/{action_id}/document"
)
def action_material(organization_id: int, assessment_id: int, action_id: int, session: Db):
    return actions.action_document(session, organization_id, assessment_id, action_id)


@router.put(
    "/organizations/{organization_id}/assessments/{assessment_id}/progress",
    response_model=AssessmentRead,
)
def progress(organization_id: int, assessment_id: int, payload: ProgressWrite, session: Db):
    return services.save_progress(session, organization_id, assessment_id, payload)


@router.post(
    "/organizations/{organization_id}/assessments/{assessment_id}/submit",
    response_model=AssessmentRead,
)
def submit(organization_id: int, assessment_id: int, payload: RevisionWrite, session: Db):
    return services.submit_for_review(session, organization_id, assessment_id, payload.revision)


@router.post(
    "/organizations/{organization_id}/assessments/{assessment_id}/actions/generate",
    response_model=list[ActionRead],
)
def generate_actions(organization_id: int, assessment_id: int, session: Db):
    return evolution.generate(session, organization_id, assessment_id)


@router.get("/organizations/{organization_id}/assessments/{assessment_id}/evolution")
def evolution_history(organization_id: int, assessment_id: int, session: Db):
    return evolution.history(session, organization_id, assessment_id)


@router.post("/organizations/{organization_id}/assessments/{assessment_id}/evolution/batch")
def reassess_batch(
    organization_id: int,
    assessment_id: int,
    payload: EvolutionBatch,
    session: Db,
    identity=Depends(current_identity),
):
    return evolution.record_batch(
        session, organization_id, assessment_id, identity["user_id"], payload
    )


@router.post(
    "/organizations/{organization_id}/assessments/{assessment_id}/actions/{action_id}/evolution"
)
def reassess(
    organization_id: int,
    assessment_id: int,
    action_id: int,
    payload: EvolutionWrite,
    session: Db,
    identity=Depends(current_identity),
):
    return evolution.record(
        session, organization_id, assessment_id, action_id, identity["user_id"], payload
    )
