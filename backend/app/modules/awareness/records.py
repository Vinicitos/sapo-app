"""Manual program records: validated inputs, company scope and explicit measurements."""

from datetime import date
from typing import Annotated, Literal

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, ConfigDict, Field, StringConstraints, model_validator
from sqlalchemy import JSON, ForeignKey, String, select, update
from sqlalchemy.orm import Mapped, Session, mapped_column

from app.core.access import require_company
from app.core.database import Base, get_session
from app.modules.users.models import Department, Employee

Kind = Literal["phishing", "training", "schedule", "proactive", "risk", "measurement", "rules"]
Text = Annotated[str, StringConstraints(strip_whitespace=True, max_length=4000)]
Short = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=200)]
PHISHING_EVENTS = (
    "delivered", "opened", "clicked", "qr_scanned", "replied", "attachment_opened",
    "macro_enabled", "data_submitted", "reported", "bounced",
)


def delivered(row):
    # Older records used sent for confirmed delivery.
    return row.get("delivered", row.get("sent")) is True


class ProgramRecord(Base):
    __tablename__ = "program_records"
    id: Mapped[int] = mapped_column(primary_key=True)
    organization_id: Mapped[int] = mapped_column(ForeignKey("organizations.id"), index=True)
    kind: Mapped[str] = mapped_column(String(20))
    title: Mapped[str] = mapped_column(String(200))
    data: Mapped[dict] = mapped_column(JSON)
    revision: Mapped[int] = mapped_column(default=0)


class Participant(BaseModel):
    model_config = ConfigDict(extra="forbid")
    employee_id: int = Field(gt=0)
    sent: bool | None = None
    delivered: bool | None = None
    opened: bool | None = None
    clicked: bool | None = None
    reported: bool | None = None
    data_submitted: bool | None = None
    qr_scanned: bool | None = None
    replied: bool | None = None
    attachment_opened: bool | None = None
    macro_enabled: bool | None = None
    bounced: bool | None = None
    completed: bool | None = None

    @model_validator(mode="after")
    def events_valid(self):
        if "delivered" not in self.model_fields_set:
            self.delivered = self.sent
        interactions = [getattr(self, key) for key in PHISHING_EVENTS[1:-1]]
        if self.delivered is not True and any(x is True for x in interactions):
            raise ValueError("Events require a recorded delivery")
        if self.bounced is True and self.delivered is True:
            raise ValueError("Bounced messages cannot be delivered")
        if self.macro_enabled is True and self.attachment_opened is not True:
            raise ValueError("Macro execution requires an opened attachment")
        if self.data_submitted is True and not any(
            x is True for x in (self.clicked, self.qr_scanned, self.attachment_opened)
        ):
            raise ValueError("Data submission requires interaction")
        return self


class ScheduleStep(BaseModel):
    model_config = ConfigDict(extra="forbid")
    title: Short
    responsible: Text = ""
    due_date: date | None = None
    status: Literal["planned", "in_progress", "completed"] = "planned"


class ScheduleTask(ScheduleStep):
    subtasks: list[ScheduleStep] = Field(default_factory=list, max_length=50)


class RecordWrite(BaseModel):
    model_config = ConfigDict(extra="forbid")
    kind: Kind
    title: Short
    date: date
    end_date: date | None = None
    completed_date: date | None = None
    responsible: Text = ""
    status: Literal["planned", "in_progress", "blocked", "completed", "archived"] = "planned"
    evidence: Text = ""
    method: Text = ""
    employee_id: int | None = Field(default=None, gt=0)
    category: Literal["low", "medium", "high", "critical", "knowledge", "behavior"] | None = None
    theme: Text = ""
    score: float | None = Field(default=None, allow_inf_nan=False)
    training_target: float = Field(default=89, ge=0, le=100, allow_inf_nan=False)
    phishing_target: float = Field(default=25, ge=0, le=100, allow_inf_nan=False)
    tasks: list[ScheduleTask] = Field(default_factory=list, max_length=100)
    participants: list[Participant] = Field(default_factory=list, max_length=1000)

    @model_validator(mode="after")
    def valid(self):
        if self.kind != "schedule" and self.tasks:
            raise ValueError("Tasks apply only to schedules")
        if self.end_date and self.end_date < self.date:
            raise ValueError("Invalid period")
        if self.completed_date and self.completed_date < self.date:
            raise ValueError("Invalid completion date")
        if self.kind == "schedule" and (
            not self.responsible or (self.status == "completed" and not self.completed_date)
        ):
            raise ValueError("Schedule requires owner and completion date when completed")
        if self.kind in {"proactive", "risk"} and (not self.employee_id or not self.evidence):
            raise ValueError("Employee and evidence required")
        if self.kind == "risk" and (
            self.score is None
            or self.category not in {"low", "medium", "high", "critical"}
            or not self.method
        ):
            raise ValueError("Risk requires explicit score, classification and criteria")
        if self.kind == "measurement" and (
            self.score is None
            or not 0 <= self.score <= 5
            or self.category not in {"knowledge", "behavior"}
            or not self.theme
            or not self.method
            or not self.evidence
        ):
            raise ValueError("Measurement requires theme, instrument, evidence and score 0–5")
        if self.kind == "rules" and not self.method:
            raise ValueError("Document the local rules")
        if len({p.employee_id for p in self.participants}) != len(self.participants):
            raise ValueError("Duplicate participants")
        if self.kind not in {"training", "phishing"} and self.participants:
            raise ValueError("Participants apply only to campaigns")
        if self.kind == "training" and any(
            p.sent is not None or any(getattr(p, key) is not None for key in PHISHING_EVENTS)
            for p in self.participants
        ):
            raise ValueError("Training uses completion only")
        if self.kind == "phishing" and any(p.completed is not None for p in self.participants):
            raise ValueError("Phishing does not record training completion")
        return self


class RecordUpdate(RecordWrite):
    revision: int = Field(ge=0)


def metrics(data):
    rows = data.get("participants", [])
    result = {"participants": len(rows)}
    for key in (*PHISHING_EVENTS, "completed"):
        measured = [
            p.get(key, p.get("sent") if key == "delivered" else None)
            for p in rows
            if p.get(key, p.get("sent") if key == "delivered" else None) is not None
            and (key in {"completed", "delivered", "bounced"} or delivered(p))
        ]
        result[key] = {
            "count": sum(measured),
            "measured": len(measured),
            "rate": 100 * sum(measured) / len(measured) if measured else None,
        }
    result["sent"] = sum(delivered(p) for p in rows)
    return result


def read_record(record):
    return {
        "id": record.id,
        "revision": record.revision,
        "kind": record.kind,
        "title": record.title,
        **record.data,
        "metrics": metrics(record.data),
    }


def list_records(session, organization_id, kind=None):
    query = select(ProgramRecord).where(ProgramRecord.organization_id == organization_id)
    if kind:
        query = query.where(ProgramRecord.kind == kind)
    return session.scalars(query.order_by(ProgramRecord.id.desc())).all()


def save_record(session, organization_id, payload, record_id=None):
    employee_ids = {p.employee_id for p in payload.participants}
    if payload.employee_id:
        employee_ids.add(payload.employee_id)
    employees = session.scalars(
        select(Employee)
        .where(Employee.organization_id == organization_id, Employee.id.in_(employee_ids))
        .with_for_update()
    ).all()
    if {e.id for e in employees} != employee_ids:
        raise HTTPException(422, "record_employee_invalid")
    snapshots = {
        e.id: {
            "employee_name": e.name,
            "employee_email": e.email,
            "department_id": e.department_id,
            "department_name": session.get(Department, e.department_id).name,
        }
        for e in employees
    }
    data = payload.model_dump(mode="json", exclude={"title", "kind", "revision"})
    data["participants"] = [{**p, **snapshots[p["employee_id"]]} for p in data["participants"]]
    if payload.employee_id:
        data.update(snapshots[payload.employee_id])
    if record_id is None:
        record = ProgramRecord(
            organization_id=organization_id, kind=payload.kind, title=payload.title, data=data
        )
        session.add(record)
    else:
        changed = session.execute(
            update(ProgramRecord)
            .where(
                ProgramRecord.id == record_id,
                ProgramRecord.organization_id == organization_id,
                ProgramRecord.kind == payload.kind,
                ProgramRecord.revision == payload.revision,
            )
            .values(title=payload.title, data=data, revision=payload.revision + 1)
        )
        if changed.rowcount != 1:
            session.rollback()
            raise HTTPException(409, "record_changed")
        record = session.get(ProgramRecord, record_id)
    session.commit()
    session.refresh(record)
    return read_record(record)


router = APIRouter(
    prefix="/organizations/{organization_id}/program-records",
    tags=["Awareness records"],
    dependencies=[Depends(require_company)],
)
Db = Annotated[Session, Depends(get_session)]


@router.get("")
def records(organization_id: int, session: Db, kind: Kind | None = None):
    return [read_record(r) for r in list_records(session, organization_id, kind)]


@router.post("", status_code=201)
def create(organization_id: int, payload: RecordWrite, session: Db):
    return save_record(session, organization_id, payload)


@router.put("/{record_id}")
def edit(organization_id: int, record_id: int, payload: RecordUpdate, session: Db):
    return save_record(session, organization_id, payload, record_id)
