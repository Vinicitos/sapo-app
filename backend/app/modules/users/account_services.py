from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from app.modules.auth.models import Credential, SignupRequest
from app.modules.auth.services import password_hash
from app.modules.users.models import Membership, User


def public_account(user):
    return {"id": user.id, "name": user.name, "email": user.email, "role": "admin"}


def list_accounts(session, organization_id):
    users = session.scalars(
        select(User)
        .join(Membership, Membership.user_id == User.id)
        .join(Credential, Credential.user_id == User.id)
        .where(Membership.organization_id == organization_id, Membership.role == "admin")
        .order_by(User.name, User.id)
    )
    return [public_account(user) for user in users]


def create_account(session, organization_id, payload):
    # Identity, credential and company membership must be persisted together.
    try:
        user = User(name=payload.name, email=payload.email)
        session.add(user)
        session.flush()
        session.add(Credential(user_id=user.id, password_hash=password_hash(payload.password)))
        session.add(Membership(user_id=user.id, organization_id=organization_id, role="admin"))
        session.commit()
        return public_account(user)
    except IntegrityError:
        session.rollback()
        raise HTTPException(409, "account_conflict") from None


def list_requests(session, organization_id):
    users = session.scalars(
        select(User)
        .join(SignupRequest)
        .where(SignupRequest.organization_id == organization_id)
        .order_by(User.id)
    )
    return [{"id": user.id, "name": user.name, "email": user.email} for user in users]


def review_request(session, organization_id, user_id, approve):
    pending = session.scalar(
        select(SignupRequest)
        .where(SignupRequest.user_id == user_id, SignupRequest.organization_id == organization_id)
        .with_for_update()
    )
    if not pending:
        raise HTTPException(404, "signup_not_found")
    session.delete(pending)
    session.flush()
    if approve:
        session.add(Membership(user_id=user_id, organization_id=organization_id, role="admin"))
    else:
        session.delete(session.get(Credential, user_id))
        session.flush()
        session.delete(session.get(User, user_id))
    session.commit()
    return {"status": "ok"}
