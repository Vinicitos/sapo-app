import csv
import hashlib
import io
import json

from fastapi import HTTPException
from pydantic import ValidationError
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from app.modules.users.models import Department, Employee
from app.modules.users.schemas import EmployeeWrite

ALIASES = {
    "nome": "name",
    "name": "name",
    "email": "email",
    "e-mail": "email",
    "setor": "department",
    "department": "department",
    "ativo": "active",
    "active": "active",
}


def preview(session, org, content, lock=False):
    if len(content.encode("utf-8")) > 1_000_000:
        raise HTTPException(422, "csv_too_large")
    content = content.lstrip("\ufeff")
    try:
        delimiter = ";" if ";" in content.splitlines()[0] else ","
        reader = csv.reader(io.StringIO(content, newline=""), delimiter=delimiter, strict=True)
        header = [ALIASES.get(v.strip().casefold()) for v in next(reader)]
        if (
            None in header
            or len(set(header)) != len(header)
            or not {"name", "email", "department"}.issubset(header)
        ):
            raise HTTPException(422, "csv_headers_invalid")
        query = select(Department).where(Department.organization_id == org).order_by(Department.id)
        if lock:
            query = query.with_for_update()
        departments = session.scalars(query).all()
        by_name = {}
        for department in departments:
            by_name.setdefault(department.name.casefold(), []).append(department)
        existing = set(
            session.scalars(select(Employee.email).where(Employee.organization_id == org))
        )
        seen, rows = set(), []
        for cells in reader:
            if not cells or all(not c.strip() for c in cells):
                continue
            if len(rows) >= 1000:
                raise HTTPException(422, "csv_too_many_rows")
            values = dict(zip(header, [c.strip() for c in cells], strict=False))
            row = {
                "line": reader.line_num,
                "name": values.get("name", ""),
                "email": values.get("email", "").lower(),
                "department": values.get("department", ""),
                "department_id": None,
                "active": True,
                "errors": [],
            }
            errors = row["errors"]
            if len(cells) != len(header):
                errors.append("csv_columns_invalid")
            matches = by_name.get(row["department"].casefold(), [])
            if len(matches) != 1:
                errors.append("csv_department_invalid")
            else:
                row["department_id"] = matches[0].id
                row["department"] = matches[0].name
            active = values.get("active", "true").casefold()
            if active in {"true", "1", "sim", "yes", "ativo", "active"}:
                row["active"] = True
            elif active in {"false", "0", "não", "nao", "no", "inativo", "inactive"}:
                row["active"] = False
            else:
                errors.append("csv_active_invalid")
            try:
                EmployeeWrite(
                    name=row["name"],
                    email=row["email"],
                    department_id=row["department_id"] or 0,
                    active=row["active"],
                )
            except ValidationError:
                errors.append("csv_person_invalid")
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
        "valid": sum(not row["errors"] for row in rows),
        "total": len(rows),
        "digest": digest,
    }


def import_employees(session, org, payload):
    result = preview(session, org, payload.content, lock=True)
    if result["digest"] != payload.digest:
        raise HTTPException(409, "csv_preview_changed")
    if result["valid"] != result["total"]:
        raise HTTPException(422, "csv_fix_errors")
    try:
        session.add_all(
            [
                Employee(
                    organization_id=org,
                    name=row["name"],
                    email=row["email"],
                    department_id=row["department_id"],
                    active=row["active"],
                )
                for row in result["rows"]
            ]
        )
        session.commit()
    except IntegrityError:
        session.rollback()
        raise HTTPException(409, "csv_preview_changed") from None
    return {"imported": result["total"]}
