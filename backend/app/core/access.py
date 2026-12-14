import time

from fastapi import Depends, HTTPException, Request

from app.core.database import get_session
from app.modules.auth.models import Installation, LoginSession
from app.modules.auth.services import token_hash
from app.modules.organizations.models import Organization
from app.modules.users.models import Membership, User


def require_browser_write(request: Request):
    # Cross-origin forms cannot set this header; CORS is disabled.
    if (
        request.method not in {"GET", "HEAD", "OPTIONS"}
        and request.headers.get("X-SAPO-Request") != "1"
    ):
        raise HTTPException(403, "invalid_request")


def current_identity(request: Request, session=Depends(get_session)):
    token = request.cookies.get("sapo_session", "")
    record = session.get(LoginSession, token_hash(token)) if token else None
    if not record or record.expires_at <= int(time.time()):
        raise HTTPException(401, "session_required")
    installation = session.get(Installation, 1)
    membership = (
        session.get(Membership, (record.user_id, installation.organization_id))
        if installation
        else None
    )
    if not membership or membership.role != "admin":
        raise HTTPException(403, "access_denied")
    user = session.get(User, record.user_id)
    organization = session.get(Organization, membership.organization_id)
    return {
        "user_id": user.id,
        "name": user.name,
        "company": organization.name,
        "organization_id": organization.id,
        "session_hash": record.token_hash,
    }


def require_company(
    request: Request, identity=Depends(current_identity), _=Depends(require_browser_write)
):
    organization_id = request.path_params.get("organization_id")
    if organization_id is not None and int(organization_id) != identity["organization_id"]:
        raise HTTPException(404, "company_not_found")
    return identity
