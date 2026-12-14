import hashlib
import hmac
import secrets
import time

from fastapi import HTTPException
from sqlalchemy import delete, func, select
from sqlalchemy.exc import IntegrityError

from app.modules.auth.models import Credential, Installation, LoginSession, SignupRequest
from app.modules.maturity.seed import import_reference
from app.modules.organizations.models import Organization
from app.modules.users.models import Membership, User

SESSION_SECONDS = 8 * 60 * 60


def password_hash(password, salt=None):
    salt = salt or secrets.token_hex(16)
    derived = hashlib.scrypt(
        password.encode(), salt=bytes.fromhex(salt), n=32768, r=8, p=3, maxmem=64 * 1024 * 1024
    )
    return f"scrypt${salt}${derived.hex()}"


def verify_password(password, encoded):
    _, salt, _ = encoded.split("$")
    return hmac.compare_digest(password_hash(password, salt), encoded)


def token_hash(token):
    return hashlib.sha256(token.encode()).hexdigest()


def issue_session(session, user_id):
    now = int(time.time())
    session.execute(delete(LoginSession).where(LoginSession.expires_at <= now))
    token = secrets.token_urlsafe(32)
    session.add(
        LoginSession(
            token_hash=token_hash(token), user_id=user_id, expires_at=now + SESSION_SECONDS
        )
    )
    return token


def setup(session, payload):
    if session.get(Installation, 1):
        raise HTTPException(409, "setup_complete")
    try:
        organization = Organization(name=payload.company, slug="local-company")
        session.add(organization)
        session.flush()
        # Singleton primary key prevents concurrent setup transactions.
        session.add(Installation(id=1, organization_id=organization.id))
        session.flush()
        user = User(name=payload.name, email=payload.email)
        session.add(user)
        session.flush()
        session.add(Credential(user_id=user.id, password_hash=password_hash(payload.password)))
        session.add(Membership(user_id=user.id, organization_id=organization.id, role="admin"))
        import_reference(session)
        token = issue_session(session, user.id)
        session.commit()
        return token
    except IntegrityError:
        session.rollback()
        raise HTTPException(409, "setup_conflict") from None


def login(session, payload):
    user = session.scalar(select(User).where(User.email == payload.email))
    credential = (
        session.scalar(select(Credential).where(Credential.user_id == user.id).with_for_update())
        if user
        else None
    )
    now = int(time.time())
    if credential and credential.locked_until > now:
        raise HTTPException(429, "login_locked")
    encoded = (
        credential.password_hash if credential else password_hash("dummy-local-account", "00" * 16)
    )
    valid = verify_password(payload.password, encoded)
    if not credential or not valid:
        if credential:
            credential.failures = credential.failures + 1 if credential.locked_until == 0 else 1
            credential.locked_until = now + 300 if credential.failures >= 5 else 0
            session.commit()
        raise HTTPException(401, "invalid_credentials")
    if session.get(SignupRequest, user.id):
        raise HTTPException(403, "account_pending")
    installation = session.get(Installation, 1)
    membership = (
        session.get(Membership, (user.id, installation.organization_id)) if installation else None
    )
    if not membership or membership.role != "admin":
        raise HTTPException(403, "access_denied")
    credential.failures = 0
    credential.locked_until = 0
    token = issue_session(session, user.id)
    session.commit()
    return token


def change_password(session, identity, payload):
    credential = session.scalar(
        select(Credential).where(Credential.user_id == identity["user_id"]).with_for_update()
    )
    now = int(time.time())
    if not credential:
        raise HTTPException(401, "session_required")
    if credential.locked_until > now:
        raise HTTPException(429, "login_locked")
    # Recheck under the credential lock: another password change/recovery may have
    # revoked this request's session while it waited for the transaction.
    active = session.scalar(
        select(LoginSession)
        .where(
            LoginSession.token_hash == identity["session_hash"],
            LoginSession.user_id == identity["user_id"],
            LoginSession.expires_at > now,
        )
        .execution_options(populate_existing=True)
    )
    if not active:
        raise HTTPException(401, "session_required")
    if not verify_password(payload.current_password, credential.password_hash):
        credential.failures = credential.failures + 1 if credential.locked_until == 0 else 1
        credential.locked_until = now + 300 if credential.failures >= 5 else 0
        session.commit()
        raise HTTPException(400, "current_password_incorrect")
    if payload.current_password == payload.new_password:
        raise HTTPException(422, "password_unchanged")
    credential.password_hash = password_hash(payload.new_password)
    credential.failures, credential.locked_until = 0, 0
    session.execute(delete(LoginSession).where(LoginSession.user_id == identity["user_id"]))
    session.commit()


def register(session, payload):
    # Serialize public requests to cap the queue without granting company access.
    installation = session.scalar(
        select(Installation).where(Installation.id == 1).with_for_update()
    )
    if not installation:
        raise HTTPException(409, "setup_required")
    if session.scalar(select(func.count()).select_from(SignupRequest)) >= 100:
        raise HTTPException(429, "registration_full")
    try:
        user = User(name=payload.name, email=payload.email)
        session.add(user)
        session.flush()
        session.add(Credential(user_id=user.id, password_hash=password_hash(payload.password)))
        session.add(SignupRequest(user_id=user.id, organization_id=installation.organization_id))
        session.commit()
    except IntegrityError:
        session.rollback()
        raise HTTPException(409, "account_conflict") from None
