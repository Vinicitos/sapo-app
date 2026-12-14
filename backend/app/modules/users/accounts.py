from typing import Annotated, Literal

from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field, field_validator
from sqlalchemy.orm import Session

from app.core.access import require_company
from app.core.database import get_session
from app.modules.auth.router import Login
from app.modules.users import account_services

router = APIRouter(
    prefix="/organizations/{organization_id}/users",
    tags=["Users"],
    dependencies=[Depends(require_company)],
)
Db = Annotated[Session, Depends(get_session)]


class AccountCreate(Login):
    name: str = Field(min_length=1, max_length=200)
    password: str = Field(min_length=12, max_length=128)

    @field_validator("name")
    @classmethod
    def nonempty(cls, value):
        if not value.strip():
            raise ValueError("Required")
        return value.strip()


class AccountRead(BaseModel):
    id: int
    name: str
    email: str
    role: Literal["admin"]


@router.get("", response_model=list[AccountRead])
def list_accounts(organization_id: int, session: Db):
    return account_services.list_accounts(session, organization_id)


@router.post("", response_model=AccountRead, status_code=201)
def create_account(organization_id: int, payload: AccountCreate, session: Db):
    return account_services.create_account(session, organization_id, payload)


class PendingAccount(BaseModel):
    id: int
    name: str
    email: str


@router.get("/requests", response_model=list[PendingAccount])
def list_requests(organization_id: int, session: Db):
    return account_services.list_requests(session, organization_id)


@router.post("/requests/{user_id}/approve")
def approve_request(organization_id: int, user_id: int, session: Db):
    return account_services.review_request(session, organization_id, user_id, True)


@router.post("/requests/{user_id}/reject")
def reject_request(organization_id: int, user_id: int, session: Db):
    return account_services.review_request(session, organization_id, user_id, False)
