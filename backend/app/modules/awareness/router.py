from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.access import require_company
from app.core.database import get_session
from app.modules.awareness import services
from app.modules.awareness.schemas import PlanRead, PlanUpdate, PlanWrite

router = APIRouter(
    prefix="/organizations/{organization_id}/program-plans",
    tags=["Awareness"],
    dependencies=[Depends(require_company)],
)
Db = Annotated[Session, Depends(get_session)]


@router.get("", response_model=list[PlanRead])
def plans(organization_id: int, session: Db):
    return services.list_plans(session, organization_id)


@router.post("", response_model=PlanRead, status_code=201)
def create(organization_id: int, payload: PlanWrite, session: Db):
    return services.save_plan(session, organization_id, payload)


@router.put("/{plan_id}", response_model=PlanRead)
def edit(organization_id: int, plan_id: int, payload: PlanUpdate, session: Db):
    return services.save_plan(session, organization_id, payload, plan_id)
