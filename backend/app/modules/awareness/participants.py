"""Awareness audience: preview first, then an atomic employee import."""

import csv
import hashlib
import io
import json
import re
from datetime import date, datetime
from typing import Annotated, Literal

from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import Response
from pydantic import BaseModel, Field, ValidationError, field_validator
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.core.access import require_company
from app.core.database import get_session
from app.modules.maturity.phase import require_answers
from app.modules.organizations.models import Organization
from app.modules.users.models import Department, Employee
from app.modules.users.schemas import DepartmentWrite, EmployeeUpdate, EmployeeWrite
from app.modules.users.services import save_employee

router = APIRouter(
    prefix="/organizations/{organization_id}/awareness/participants",
    tags=["Awareness participants"],
    dependencies=[Depends(require_company), Depends(require_answers)],
)
Db = Annotated[Session, Depends(get_session)]
ALIASES = {
    "nome": "name",
    "name": "name",
    "email": "email",
    "e-mail": "email",
    "setor": "department",
    "department": "department",
    "data_entrada": "joined_on",
    "data de entrada": "joined_on",
    "joined_on": "joined_on",
    "start_date": "joined_on",
}


class PreviewInput(BaseModel):
    content: str = Field(min_length=1, max_length=1_000_000)


class ImportInput(PreviewInput):
    digest: str = Field(pattern=r"^[a-f0-9]{64}$")


def preview(session, org, content):
    if len(content.encode("utf-8")) > 1_000_000:
        raise HTTPException(422, "csv_too_large")
    content = content.lstrip("\ufeff")
    departments = session.scalars(select(Department).where(Department.organization_id == org)).all()
    by_name = {}
    for department in departments:
        by_name.setdefault(department.name.casefold(), []).append(department)
    existing = set(session.scalars(select(Employee.email).where(Employee.organization_id == org)))
    rows, seen, new_departments = [], set(), {}
    try:
        reader = csv.reader(
            io.StringIO(content, newline=""),
            delimiter=";" if ";" in content.splitlines()[0] else ",",
            strict=True,
        )
        header = [ALIASES.get(v.strip().casefold()) for v in next(reader)]
        if len(header) != 4 or set(header) != {"name", "email", "department", "joined_on"}:
            raise HTTPException(422, "participants_headers_invalid")
        for cells in reader:
            if not cells or all(not cell.strip() for cell in cells):
                continue
            if len(rows) >= 1000:
                raise HTTPException(422, "csv_too_many_rows")
            values = dict(zip(header, [v.strip() for v in cells], strict=False))
            row = {
                "line": reader.line_num,
                "name": values.get("name", ""),
                "email": values.get("email", "").lower(),
                "department": values.get("department", ""),
                "joined_on": values.get("joined_on", ""),
                "department_id": None,
                "errors": [],
            }
            errors = row["errors"]
            if len(cells) != len(header):
                errors.append("csv_columns_invalid")
            try:
                EmployeeWrite(name=row["name"], email=row["email"], department_id=0)
            except ValidationError:
                errors.append("csv_person_invalid")
            try:
                DepartmentWrite(name=row["department"])
                key = row["department"].casefold()
                matches = by_name.get(key, [])
                if len(matches) > 1:
                    errors.append("participants_department_ambiguous")
                elif matches:
                    row["department_id"] = matches[0].id
                    row["department"] = matches[0].name
                else:
                    row["department"] = new_departments.setdefault(key, row["department"])
            except ValidationError:
                errors.append("participants_department_invalid")
            try:
                value = row["joined_on"]
                if re.fullmatch(r"\d{2}/\d{2}/\d{4}", value):
                    parsed = datetime.strptime(value, "%d/%m/%Y").date()
                elif re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
                    parsed = date.fromisoformat(value)
                else:
                    raise ValueError()
                if parsed > date.today():
                    raise ValueError()
                row["joined_on"] = parsed.isoformat()
            except ValueError:
                errors.append("participants_date_invalid")
            if row["email"] in seen:
                errors.append("csv_duplicate_email")
            if row["email"] in existing:
                errors.append("csv_email_exists")
            seen.add(row["email"])
            rows.append(row)
    except (csv.Error, StopIteration, IndexError):
        raise HTTPException(422, "csv_invalid") from None
    if not rows:
        raise HTTPException(422, "csv_empty")
    digest = hashlib.sha256(
        json.dumps(
            {"organization": org, "content": content, "rows": rows},
            ensure_ascii=False,
            sort_keys=True,
        ).encode()
    ).hexdigest()
    return {
        "rows": rows,
        "total": len(rows),
        "valid": sum(not r["errors"] for r in rows),
        "new_departments": list(new_departments.values()),
        "digest": digest,
    }


@router.post("/preview")
def preview_participants(organization_id: int, payload: PreviewInput, session: Db):
    return preview(session, organization_id, payload.content)


@router.post("/import", status_code=201)
def import_participants(organization_id: int, payload: ImportInput, session: Db):
    # Serialize imports for this organization, including creation of its departments.
    session.scalar(select(Organization).where(Organization.id == organization_id).with_for_update())
    result = preview(session, organization_id, payload.content)
    if result["digest"] != payload.digest:
        raise HTTPException(409, "csv_preview_changed")
    if result["valid"] != result["total"]:
        raise HTTPException(422, "csv_fix_errors")
    try:
        created = {}
        for name in result["new_departments"]:
            department = Department(organization_id=organization_id, name=name)
            session.add(department)
            session.flush()
            created[name.casefold()] = department.id
        for row in result["rows"]:
            session.add(
                Employee(
                    organization_id=organization_id,
                    name=row["name"],
                    email=row["email"],
                    joined_on=date.fromisoformat(row["joined_on"]),
                    active=True,
                    department_id=row["department_id"] or created[row["department"].casefold()],
                )
            )
        session.commit()
    except IntegrityError:
        session.rollback()
        raise HTTPException(409, "csv_preview_changed") from None
    return {"imported": result["total"]}


@router.get("")
def participants(organization_id: int, session: Db):
    rows = session.execute(
        select(Employee, Department.name)
        .join(Department)
        .where(Employee.organization_id == organization_id)
        .order_by(Employee.name, Employee.id)
    ).all()
    return [
        {
            "id": e.id,
            "name": e.name,
            "email": e.email,
            "joined_on": e.joined_on,
            "department": department,
            "active": e.active,
            "revision": e.revision,
            "department_id": e.department_id,
        }
        for e, department in rows
    ]


@router.get("/template")
def participant_template(language: Literal["pt-BR", "en"] = "pt-BR"):
    header = (
        "name;email;joined_on;department" if language == "en" else "nome;email;data_entrada;setor"
    )
    return Response(
        content=("\ufeff" + header + "\r\n").encode("utf-8"),
        media_type="text/csv; charset=utf-8",
        headers={"Content-Disposition": 'attachment; filename="sapo-participants-template.csv"'},
    )


class ParticipantUpdate(EmployeeUpdate):
    joined_on: date | None = None

    @field_validator("joined_on")
    @classmethod
    def valid_date(cls, value):
        if value and value > date.today():
            raise ValueError("participants_date_invalid")
        return value


@router.get("/departments")
def participant_departments(organization_id: int, session: Db):
    return [
        {"id": d.id, "name": d.name}
        for d in session.scalars(
            select(Department)
            .where(Department.organization_id == organization_id)
            .order_by(Department.name)
        )
    ]


@router.put("/{employee_id}")
def edit_participant(
    organization_id: int, employee_id: int, payload: ParticipantUpdate, session: Db
):
    save_employee(session, organization_id, payload, employee_id)
    return next(p for p in participants(organization_id, session) if p["id"] == employee_id)
