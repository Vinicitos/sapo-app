import re
from typing import Annotated

from fastapi import APIRouter, Depends, Response
from pydantic import BaseModel, Field, field_validator
from sqlalchemy.orm import Session

from app.core.access import current_identity, require_browser_write
from app.core.config import settings
from app.core.database import get_session
from app.modules.auth import services
from app.modules.auth.models import Installation, LoginSession

router = APIRouter(prefix="/auth", tags=["Access"])
Db = Annotated[Session, Depends(get_session)]


class Login(BaseModel):
    email: str = Field(min_length=3, max_length=254)
    password: str = Field(min_length=1, max_length=128)

    @field_validator("email")
    @classmethod
    def email_format(cls, value):
        value = value.strip().lower()
        if not re.fullmatch(r"[^@\s]+@[^@\s]+", value):
            raise ValueError("Invalid email")
        return value


class Registration(Login):
    name: str = Field(min_length=1, max_length=200)
    password: str = Field(min_length=12, max_length=128)

    @field_validator("name")
    @classmethod
    def nonempty(cls, value):
        if not value.strip():
            raise ValueError("Required")
        return value.strip()


class Setup(Registration):
    company: str = Field(min_length=1, max_length=200)

    @field_validator("company")
    @classmethod
    def company_nonempty(cls, value):
        if not value.strip():
            raise ValueError("Required")
        return value.strip()


class PasswordChange(BaseModel):
    current_password: str = Field(min_length=1, max_length=128)
    new_password: str = Field(min_length=12, max_length=128)


def cookie(response, token):
    response.set_cookie(
        "sapo_session",
        token,
        httponly=True,
        samesite="strict",
        secure=settings.cookie_secure,
        max_age=services.SESSION_SECONDS,
        path="/api",
    )
    response.headers["Cache-Control"] = "no-store"


@router.get("/status")
def status(session: Db, response: Response):
    response.headers["Cache-Control"] = "no-store"
    return {"configured": session.get(Installation, 1) is not None}


@router.post("/setup", dependencies=[Depends(require_browser_write)], status_code=201)
def setup(payload: Setup, session: Db, response: Response):
    cookie(response, services.setup(session, payload))
    return {"status": "ok"}


@router.post("/register", dependencies=[Depends(require_browser_write)], status_code=201)
def register(payload: Registration, session: Db, response: Response):
    services.register(session, payload)
    response.headers["Cache-Control"] = "no-store"
    return {"status": "pending_approval"}


@router.post("/login", dependencies=[Depends(require_browser_write)])
def login(payload: Login, session: Db, response: Response):
    cookie(response, services.login(session, payload))
    return {"status": "ok"}


@router.get("/me")
def me(response: Response, identity=Depends(current_identity)):
    response.headers["Cache-Control"] = "no-store"
    return {k: v for k, v in identity.items() if k != "session_hash"}


@router.post("/password", dependencies=[Depends(require_browser_write)])
def change_password(
    payload: PasswordChange, session: Db, response: Response, identity=Depends(current_identity)
):
    services.change_password(session, identity, payload)
    response.delete_cookie("sapo_session", path="/api")
    return {"status": "ok"}


@router.post("/logout", dependencies=[Depends(require_browser_write)])
def logout(session: Db, response: Response, identity=Depends(current_identity)):
    session.delete(session.get(LoginSession, identity["session_hash"]))
    session.commit()
    response.delete_cookie("sapo_session", path="/api")
    return {"status": "ok"}
