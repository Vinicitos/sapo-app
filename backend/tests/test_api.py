from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

from app.core import models  # noqa: F401
from app.core.access import current_identity, require_company
from app.core.database import Base, get_session
from app.main import app
from app.modules.organizations.models import Organization


def test_health_and_organization_listing(monkeypatch):
    from app.core.config import settings

    # This legacy API is intentionally paused in the maturity-first product.
    monkeypatch.setattr(settings, "maturity_only", False)
    engine = create_engine(
        "sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool
    )
    Base.metadata.create_all(engine)
    with Session(engine) as session:
        session.add(Organization(name="Empresa teste", slug="teste"))
        session.commit()

    def override():
        with Session(engine) as session:
            yield session

    app.dependency_overrides[get_session] = override
    app.dependency_overrides[require_company] = lambda: None
    app.dependency_overrides[current_identity] = lambda: {"organization_id": 1}
    try:
        with TestClient(app) as client:
            assert client.get("/api/v1/health/live").status_code == 200
            assert client.get("/api/v1/organizations").json()[0]["slug"] == "teste"
    finally:
        app.dependency_overrides.clear()
        engine.dispose()
