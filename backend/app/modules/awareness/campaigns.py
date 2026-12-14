"""Local campaign administration and explicitly measured program indicators."""

from typing import Annotated, Literal

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.access import require_company
from app.core.database import get_session
from app.modules.awareness.campaign_csv import preview_campaign
from app.modules.awareness.campaign_services import summarize
from app.modules.awareness.records import (
    RecordUpdate,
    RecordWrite,
    list_records,
    read_record,
    save_record,
)
from app.modules.maturity.phase import require_answers
from app.modules.users.models import Department, Employee


def require_participants(session=Depends(get_session), identity=Depends(require_company)):
    if not session.scalar(
        select(Employee.id).where(Employee.organization_id == identity["organization_id"]).limit(1)
    ):
        raise HTTPException(403, "participants_required")


router = APIRouter(
    prefix="/organizations/{organization_id}/awareness/campaigns",
    tags=["Campaigns"],
    dependencies=[
        Depends(require_company),
        Depends(require_answers),
        Depends(require_participants),
    ],
)
Db = Annotated[Session, Depends(get_session)]


class CampaignWrite(RecordWrite):
    kind: Literal["phishing", "training", "schedule"]


class CampaignUpdate(RecordUpdate):
    kind: Literal["phishing", "training", "schedule"]


class CampaignSheet(BaseModel):
    kind: Literal["phishing", "training"]
    content: str = Field(max_length=1_048_576)


@router.post("/preview")
def preview_sheet(organization_id: int, payload: CampaignSheet, session: Db):
    people = [
        {"id": e.id, "name": e.name, "email": e.email, "department": department}
        for e, department in session.execute(
            select(Employee, Department.name).join(Department)
            .where(Employee.organization_id == organization_id)
        )
    ]
    return preview_campaign(payload.content, payload.kind, people)


@router.get("")
def overview(organization_id: int, session: Db, year: int | None = None):
    if year is not None and not 1900 <= year <= 9999:
        raise HTTPException(422, "invalid_request")
    records = [
        read_record(r)
        for r in list_records(session, organization_id)
        if r.kind in {"phishing", "training", "schedule"}
    ]
    years = sorted({int(r["date"][:4]) for r in records}, reverse=True)
    selected = [r for r in records if year is None or int(r["date"][:4]) == year]
    people = [
        {"id": e.id, "name": e.name, "department": department}
        for e, department in session.execute(
            select(Employee, Department.name)
            .join(Department)
            .where(Employee.organization_id == organization_id)
            .order_by(Employee.name)
        )
    ]
    return {**summarize(selected, people), "records": selected, "years": years}


@router.post("", status_code=201)
def create(organization_id: int, payload: CampaignWrite, session: Db):
    return save_record(session, organization_id, payload)


@router.put("/{record_id}")
def edit(organization_id: int, record_id: int, payload: CampaignUpdate, session: Db):
    return save_record(session, organization_id, payload, record_id)
