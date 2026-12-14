import pytest
from alembic import command
from alembic.config import Config
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, func, select
from sqlalchemy.orm import Session

from app.core.access import require_company
from app.core.database import get_session
from app.main import app
from app.modules.maturity.models import Domain, Framework, Question
from app.modules.maturity.seed import import_reference
from app.modules.organizations.models import Organization


@pytest.fixture
def client(tmp_path, monkeypatch):
    from app.core.config import settings

    monkeypatch.setattr(settings, "maturity_only", False)
    engine = create_engine(
        f"sqlite:///{tmp_path / 'test.db'}", connect_args={"check_same_thread": False}
    )
    config = Config("alembic.ini")
    with engine.connect() as connection:
        config.attributes["connection"] = connection
        command.upgrade(config, "head")
    with Session(engine) as session:
        framework = import_reference(session)
        session.add_all([Organization(name="A", slug="a"), Organization(name="B", slug="b")])
        session.commit()
        framework_id = framework.id
        assert session.scalar(select(func.count(Question.id))) == 73
        assert session.scalar(select(func.count(Domain.id))) == 4
        # Re-importing must not alter questions or create duplicates.
        assert import_reference(session).id == framework_id
        session.commit()
        assert session.scalar(select(func.count(Question.id))) == 73

    def override():
        with Session(engine) as session:
            yield session

    app.dependency_overrides[get_session] = override
    app.dependency_overrides[require_company] = lambda: None
    try:
        with TestClient(app) as c:
            yield c, framework_id, engine
    finally:
        app.dependency_overrides.clear()
        engine.dispose()


def create(c, framework_id):
    response = c.post(
        "/api/v1/organizations/1/assessments",
        json={"title": "Avaliação teste", "framework_id": framework_id},
    )
    assert response.status_code == 201
    return response.json()


def path(data, operation=""):
    return f"/api/v1/organizations/1/assessments/{data['id']}{operation}"


def test_catalog_progress_roundtrip_and_clear(client):
    c, framework_id, _ = client
    data = create(c, framework_id)
    assert data["total"] == 73 and data["answered"] == 0
    assert data["scoring_status"] == "pending_methodology_review"
    domain = data["domains"][0]
    main, sub = domain["questions"][:2]
    assert main["response_options"] == ["Não", "Parcial", "Mediano", "Majoritariamente", "Completo"]
    assert sub["response_options"] == ["Sim", "Não"]
    saved = c.put(
        path(data, "/progress"),
        json={
            "revision": 0,
            "answers": [{"question_id": sub["id"], "value": "Não", "evidence": "Documento teste"}],
            "notes": [{"domain_id": domain["id"], "text": "Observação teste"}],
        },
    ).json()
    assert saved["answered"] == 1 and saved["revision"] == 1
    assert saved["status"] == "in_progress"
    reopened = c.get(path(data)).json()
    assert reopened["domains"][0]["note"] == "Observação teste"
    assert reopened["domains"][0]["questions"][1]["evidence"] == "Documento teste"
    cleared = c.put(
        path(data, "/progress"),
        json={"revision": 1, "answers": [{"question_id": sub["id"], "value": None}]},
    ).json()
    assert cleared["answered"] == 0
    assert cleared["domains"][0]["questions"][1]["evidence"] is None


def test_stale_revision_cannot_overwrite(client):
    c, framework_id, _ = client
    data = create(c, framework_id)
    q = data["domains"][0]["questions"][1]
    payload = {"revision": 0, "answers": [{"question_id": q["id"], "value": "Sim"}]}
    assert c.put(path(data, "/progress"), json=payload).status_code == 200
    payload["answers"][0]["value"] = "Não"
    assert c.put(path(data, "/progress"), json=payload).status_code == 409
    assert c.get(path(data)).json()["domains"][0]["questions"][1]["value"] == "Sim"


def test_invalid_batch_is_atomic_and_framework_bound(client):
    c, framework_id, engine = client
    data = create(c, framework_id)
    main, sub = data["domains"][0]["questions"][:2]
    assert (
        c.put(
            path(data, "/progress"),
            json={
                "revision": 0,
                "answers": [
                    {"question_id": main["id"], "value": "Completo"},
                    {"question_id": sub["id"], "value": "Completo"},
                ],
            },
        ).status_code
        == 422
    )
    with Session(engine) as session:
        other = Framework(name="Outro", version="1", status="reference")
        session.add(other)
        session.flush()
        domain = Domain(name="Outro", framework_id=other.id)
        session.add(domain)
        session.flush()
        q = Question(domain_id=domain.id, text="Outra pergunta", response_options=["Sim", "Não"])
        session.add(q)
        session.commit()
        other_id = q.id
    assert (
        c.put(
            path(data, "/progress"),
            json={"revision": 0, "answers": [{"question_id": other_id, "value": "Sim"}]},
        ).status_code
        == 422
    )
    assert c.get(path(data)).json()["revision"] == 0
    assert c.get(path(data)).json()["answered"] == 0


def test_organization_path_and_duplicate_items(client):
    c, framework_id, _ = client
    data = create(c, framework_id)
    wrong = path(data).replace("organizations/1", "organizations/2")
    assert c.get(wrong).status_code == 404
    assert c.put(wrong + "/progress", json={"revision": 0}).status_code == 404
    assert c.post(wrong + "/submit", json={"revision": 0}).status_code == 404
    q = data["domains"][0]["questions"][0]
    repeated = [{"question_id": q["id"], "value": "Parcial"}] * 2
    assert (
        c.put(path(data, "/progress"), json={"revision": 0, "answers": repeated}).status_code == 422
    )


def test_review_requires_all_questions_and_blocks_editing(client):
    c, framework_id, _ = client
    data = create(c, framework_id)
    assert c.post(path(data, "/submit"), json={"revision": 0}).status_code == 422
    answers = [
        {"question_id": q["id"], "value": q["response_options"][0]}
        for d in data["domains"]
        for q in d["questions"]
    ]
    saved = c.put(path(data, "/progress"), json={"revision": 0, "answers": answers}).json()
    assert saved["answered"] == 73
    reviewed = c.post(path(data, "/submit"), json={"revision": 1})
    assert reviewed.status_code == 200 and reviewed.json()["status"] == "awaiting_review"
    assert (
        c.put(path(data, "/progress"), json={"revision": 2, "answers": answers}).status_code == 409
    )


def test_private_routes_require_session():
    with TestClient(app) as c:
        assert c.get("/api/v1/frameworks").status_code == 401
        assert c.get("/api/v1/organizations").status_code == 404
        assert c.get("/api/v1/health/live").status_code == 200


def test_vendor_neutral_question_presentation_preserves_source(client):
    from app.modules.maturity.results import proposal

    c, framework_id, engine = client
    data = create(c, framework_id)
    assert data["wording_version"] == "vendor-neutral-v1"
    questions = [q for d in data["domains"] for q in d["questions"]]
    assert len(questions) == 73
    assert all("KnowBe4" not in q["text"] + (q["description"] or "") for q in questions)
    assert all("ADSync" not in q["text"] + (q["description"] or "") for q in questions)
    neutral = next(q for q in questions if q["code"] == "3.1")
    assert "indicadores" in neutral["text"]
    with Session(engine) as session:
        original = session.get(Question, neutral["id"])
        assert "KnowBe4" in original.text
        assert neutral["response_options"] == original.response_options
        rules = proposal(session)["rules"]
        assert rules["wording_version"] == "vendor-neutral-v1"
        assert all("KnowBe4" not in q["text"] for d in rules["domains"] for q in d["questions"])
