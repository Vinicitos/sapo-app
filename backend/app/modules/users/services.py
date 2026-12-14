from fastapi import HTTPException
from sqlalchemy import delete, select, update
from sqlalchemy.exc import IntegrityError

from app.modules.users.models import Department, Employee


def commit(session):
    try:
        session.commit()
    except IntegrityError:
        session.rollback()
        raise HTTPException(409, "Já existe um registro com este nome ou e-mail.") from None


def save_department(session, org, payload):
    row = Department(organization_id=org, name=payload.name)
    session.add(row)
    commit(session)
    return row


def edit_department(session, org, department_id, payload):
    changed = session.execute(
        update(Department)
        .where(
            Department.id == department_id,
            Department.organization_id == org,
            Department.name == payload.previous_name,
        )
        .values(name=payload.name)
    )
    if changed.rowcount != 1:
        session.rollback()
        raise HTTPException(409, "O setor mudou. Recarregue antes de salvar.")
    commit(session)
    return session.get(Department, department_id)


def remove_department(session, org, department_id):
    row = session.scalar(
        select(Department)
        .where(Department.id == department_id, Department.organization_id == org)
        .with_for_update()
    )
    if not row:
        raise HTTPException(404, "Setor não encontrado.")
    if session.scalar(select(Employee.id).where(Employee.department_id == department_id).limit(1)):
        raise HTTPException(409, "Transfira os colaboradores antes de excluir o setor.")
    session.execute(
        delete(Department).where(Department.id == department_id, Department.organization_id == org)
    )
    commit(session)
    return {"removed": True}


def save_employee(session, org, payload, employee_id=None):
    if not session.scalar(
        select(Department)
        .where(Department.id == payload.department_id, Department.organization_id == org)
        .with_for_update()
    ):
        raise HTTPException(422, "Selecione um setor desta empresa.")
    fields = payload.model_dump(exclude={"revision"})
    if employee_id is None:
        row = Employee(organization_id=org, **fields)
        session.add(row)
    else:
        row = session.scalar(
            select(Employee).where(Employee.id == employee_id, Employee.organization_id == org)
        )
        if not row:
            raise HTTPException(404, "Colaborador não encontrado.")
        try:
            result = session.execute(
                update(Employee)
                .where(
                    Employee.id == employee_id,
                    Employee.organization_id == org,
                    Employee.revision == payload.revision,
                )
                .values(**fields, revision=payload.revision + 1)
            )
        except IntegrityError:
            session.rollback()
            raise HTTPException(409, "Já existe um registro com este nome ou e-mail.") from None
        if result.rowcount != 1:
            session.rollback()
            raise HTTPException(409, "O colaborador mudou. Recarregue antes de salvar.")
    commit(session)
    return row
