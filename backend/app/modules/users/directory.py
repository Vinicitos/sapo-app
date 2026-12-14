from typing import Annotated

from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.access import require_company
from app.core.database import get_session
from app.modules.users import csv_import, services
from app.modules.users.models import Department, Employee
from app.modules.users.schemas import (
    DepartmentRead,
    DepartmentUpdate,
    DepartmentWrite,
    EmployeeRead,
    EmployeeUpdate,
    EmployeeWrite,
)

router = APIRouter(
    prefix="/organizations/{organization_id}",
    tags=["People"],
    dependencies=[Depends(require_company)],
)
Db = Annotated[Session, Depends(get_session)]


class CsvPreview(BaseModel):
    content: str = Field(min_length=1, max_length=1_000_000)


class CsvImport(CsvPreview):
    digest: str = Field(pattern=r"^[a-f0-9]{64}$")


@router.post("/employees/import/preview")
def preview_csv(organization_id: int, payload: CsvPreview, session: Db):
    return csv_import.preview(session, organization_id, payload.content)


@router.post("/employees/import", status_code=201)
def import_csv(organization_id: int, payload: CsvImport, session: Db):
    return csv_import.import_employees(session, organization_id, payload)


@router.get("/departments", response_model=list[DepartmentRead])
def departments(organization_id: int, session: Db):
    return session.scalars(
        select(Department)
        .where(Department.organization_id == organization_id)
        .order_by(Department.name)
    ).all()


@router.post("/departments", response_model=DepartmentRead, status_code=201)
def create_department(organization_id: int, payload: DepartmentWrite, session: Db):
    return services.save_department(session, organization_id, payload)


@router.put("/departments/{department_id}", response_model=DepartmentRead)
def department_update(
    organization_id: int, department_id: int, payload: DepartmentUpdate, session: Db
):
    return services.edit_department(session, organization_id, department_id, payload)


@router.delete("/departments/{department_id}")
def department_remove(organization_id: int, department_id: int, session: Db):
    return services.remove_department(session, organization_id, department_id)


@router.get("/employees", response_model=list[EmployeeRead])
def employees(organization_id: int, session: Db):
    return session.scalars(
        select(Employee).where(Employee.organization_id == organization_id).order_by(Employee.name)
    ).all()


@router.post("/employees", response_model=EmployeeRead, status_code=201)
def create_employee(organization_id: int, payload: EmployeeWrite, session: Db):
    return services.save_employee(session, organization_id, payload)


@router.put("/employees/{employee_id}", response_model=EmployeeRead)
def edit_employee(organization_id: int, employee_id: int, payload: EmployeeUpdate, session: Db):
    return services.save_employee(session, organization_id, payload, employee_id)
