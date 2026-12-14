"""Initial product scope: maturity first, with the framework library available."""

import re

from fastapi import Depends, HTTPException, Request
from sqlalchemy import select

from app.core.access import require_company
from app.core.config import settings
from app.core.database import get_session
from app.modules.maturity import services
from app.modules.maturity.models import Assessment


def enabled_route(path, method):
    if re.fullmatch(r"/api/v1/organizations/\d+/awareness/campaigns/preview", path):
        return method == "POST"
    if path.startswith("/api/v1/framework-library") or path in {
        "/docs",
        "/docs/oauth2-redirect",
        "/openapi.json",
        "/redoc",
    }:
        return method == "GET"
    if path in {
        "/api/v1/health/live",
        "/api/v1/health/ready",
        "/api/v1/auth/status",
        "/api/v1/auth/me",
        "/api/v1/frameworks",
    }:
        return method == "GET"
    if path in {
        "/api/v1/auth/setup",
        "/api/v1/auth/login",
        "/api/v1/auth/logout",
        "/api/v1/auth/password",
        "/api/v1/maturity/start",
    }:
        return method == "POST"
    if re.fullmatch(r"/api/v1/organizations/\d+/awareness/participants/\d+", path):
        return method == "PUT"
    if re.fullmatch(
        r"/api/v1/organizations/\d+/awareness/participants(?:/(preview|import|template|departments))?",
        path,
    ):
        return method == ("POST" if path.endswith(("/preview", "/import")) else "GET")
    if re.fullmatch(r"/api/v1/organizations/\d+/awareness/campaigns(?:/\d+)?", path):
        return method in {"GET", "POST"} if path.endswith("/campaigns") else method == "PUT"
    if re.fullmatch(r"/api/v1/organizations/\d+/assessments", path):
        return method == "GET"
    if re.fullmatch(r"/api/v1/organizations/\d+/maturity-policy(?:/proposal)?", path):
        return method == "GET" or (method == "POST" and not path.endswith("/proposal"))
    if re.fullmatch(r"/api/v1/organizations/\d+/assessments/\d+", path):
        return method == "GET"
    if re.fullmatch(r"/api/v1/organizations/\d+/assessments/\d+/(result|diagnosis)", path):
        return method == "GET"
    if re.fullmatch(r"/api/v1/organizations/\d+/assessments/\d+/progress", path):
        return method == "PUT"
    if re.fullmatch(r"/api/v1/organizations/\d+/assessments/\d+/(submit|complete)", path):
        return method == "POST"
    if re.fullmatch(r"/api/v1/organizations/\d+/assessments/\d+/actions", path):
        return method == "GET"
    if re.fullmatch(r"/api/v1/organizations/\d+/assessments/\d+/actions/generate", path):
        return method == "POST"
    if re.fullmatch(r"/api/v1/organizations/\d+/assessments/\d+/actions/\d+", path):
        return method == "PUT"
    if re.fullmatch(
        r"/api/v1/organizations/\d+/assessments/\d+/actions/\d+/(document|evolution)", path
    ):
        return method == ("GET" if path.endswith("/document") else "POST")
    if re.fullmatch(r"/api/v1/organizations/\d+/assessments/\d+/evolution", path):
        return method == "GET"
    if re.fullmatch(r"/api/v1/organizations/\d+/assessments/\d+/evolution/batch", path):
        return method == "POST"
    return False


def require_answers(
    request: Request, session=Depends(get_session), identity=Depends(require_company)
):
    if not settings.maturity_only:
        return
    path = request.url.path
    if (
        "maturity-policy" not in path
        and "/awareness/" not in path
        and "/actions" not in path
        and not path.endswith(
            ("/result", "/diagnosis", "/complete", "/evolution", "/evolution/batch")
        )
    ):
        return
    organization_id = identity["organization_id"]
    assessment_id = request.path_params.get("assessment_id")
    if assessment_id is None:
        assessment_id = session.scalar(
            select(Assessment.id)
            .where(Assessment.organization_id == organization_id)
            .order_by(Assessment.id.desc())
            .limit(1)
        )
    if assessment_id is None:
        raise HTTPException(403, "assessment_required")
    data = services.read_assessment(session, organization_id, int(assessment_id))
    if not data["total"] or data["answered"] != data["total"]:
        raise HTTPException(403, "assessment_required")
