import os
import time

import pytest
from alembic import command
from alembic.config import Config
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, func, select
from sqlalchemy.orm import Session

from app.core.database import get_session
from app.main import app
from app.modules.auth.models import Credential, Installation, LoginSession
from app.modules.auth.services import token_hash
from app.modules.maturity.models import Assessment
from app.modules.maturity.result_models import LocalPolicy, MaturityResult
from app.modules.maturity.results import calculate
from app.modules.organizations.models import Organization
from app.modules.users.models import Membership, User
from app.operations import prepare_restored, recover_admin

PAYLOAD = {
    "company": "Test company",
    "name": "Test admin",
    "email": "admin@example.test",
    "password": "Test-password-123!",
}


def test_csv_employee_import_preview_validation_and_atomic_commit(auth_client):
    client, engine = auth_client
    assert (
        client.post(
            "/api/v1/organizations/1/employees/import/preview",
            json={"content": "name,email,department\nA,a@example.test,IT"},
        ).status_code
        == 401
    )
    client.post("/api/v1/auth/setup", json=PAYLOAD)
    org = client.get("/api/v1/auth/me").json()["organization_id"]
    base = f"/api/v1/organizations/{org}"
    department = client.post(base + "/departments", json={"name": "Operations"}).json()
    path = base + "/employees/import"
    text = '\ufeffnome;email;setor;ativo\n"Example, Person";PERSON@example.test;operations;sim\nOther;other@example.test;Operations;não\n'
    preview = client.post(path + "/preview", json={"content": text}).json()
    assert preview["total"] == preview["valid"] == 2
    assert preview["rows"][0]["email"] == "person@example.test"
    assert preview["rows"][0]["name"] == "Example, Person"
    assert client.get(base + "/employees").json() == []
    invalid = "name,email,department,active\nA,bad,Missing,true\nB,b@example.test,Operations,invalid\nC,b@example.test,Operations,true"
    bad = client.post(path + "/preview", json={"content": invalid}).json()
    assert bad["valid"] == 0 and bad["total"] == 3
    assert "csv_duplicate_email" in bad["rows"][2]["errors"]
    assert client.post(path, json={"content": invalid, "digest": bad["digest"]}).status_code == 422
    assert client.get(base + "/employees").json() == []
    assert client.post(path, json={"content": text, "digest": "0" * 64}).status_code == 409
    client.put(
        base + f"/departments/{department['id']}",
        json={"name": "Renamed", "previous_name": "Operations"},
    )
    assert client.post(path, json={"content": text, "digest": preview["digest"]}).status_code == 409
    text = text.replace("operations", "Renamed").replace("Operations", "Renamed")
    preview = client.post(path + "/preview", json={"content": text}).json()
    assert (
        client.post(
            path,
            json={"content": text, "digest": preview["digest"]},
            headers={"X-SAPO-Request": "0"},
        ).status_code
        == 403
    )
    saved = client.post(path, json={"content": text, "digest": preview["digest"]})
    assert saved.status_code == 201 and saved.json() == {"imported": 2}
    assert client.post(path, json={"content": text, "digest": preview["digest"]}).status_code == 409
    people = client.get(base + "/employees").json()
    assert len(people) == 2 and {p["active"] for p in people} == {True, False}
    assert len(client.get(base + "/users").json()) == 1
    for content in [
        "",
        "name,email\nA,a@example.test",
        'name,email,department\n"unterminated',
        "name,email,department\n",
        "name,email,department\n" + "A,a@example.test,Renamed\n" * 1001,
    ]:
        assert client.post(path + "/preview", json={"content": content}).status_code == 422
    with Session(engine) as session:
        other = Organization(name="Other", slug="csv-other")
        session.add(other)
        session.commit()
        other_id = other.id
    assert (
        client.post(
            f"/api/v1/organizations/{other_id}/employees/import/preview", json={"content": text}
        ).status_code
        == 404
    )
    assert (
        client.post(
            f"/api/v1/organizations/{other_id}/employees/import",
            json={"content": text, "digest": preview["digest"]},
        ).status_code
        == 404
    )


def test_program_planning_dates_scope_concurrency_and_archiving(auth_client):
    client, engine = auth_client
    client.post("/api/v1/auth/setup", json=PAYLOAD)
    assessment = client.post("/api/v1/maturity/start").json()
    org = assessment["organization_id"]
    path = f"/api/v1/organizations/{org}/program-plans"
    payload = {
        "title": "Awareness 2027",
        "objectives": "Reduce gaps",
        "audience": "All staff",
        "themes": "Phishing",
        "responsible": "Security team",
        "indicators": "Completion rate, target 90%",
        "start_date": "2027-01-01",
        "end_date": "2027-12-31",
        "assessment_id": assessment["id"],
        "status": "planned",
        "activities": [
            {
                "title": "Workshop",
                "theme": "Phishing",
                "date": "2027-02-01",
                "responsible": "Program owner",
                "indicator": "Attendance",
                "target": "90%",
            }
        ],
    }
    assert client.post(path, json={**payload, "end_date": "2026-12-31"}).status_code == 422
    assert (
        client.post(
            path,
            json={**payload, "activities": [{**payload["activities"][0], "date": "2028-01-01"}]},
        ).status_code
        == 422
    )
    assert client.post(path, json={**payload, "activities": []}).status_code == 422
    assert client.post(path, json={**payload, "objectives": "   "}).status_code == 422
    assert client.post(path, json={**payload, "assessment_id": 999999}).status_code == 422
    created = client.post(path, json=payload)
    assert created.status_code == 201
    plan = created.json()
    assert plan["revision"] == 0 and plan["activities"] == payload["activities"]
    edit = {**payload, "revision": 0, "status": "archived"}
    assert client.put(path + f"/{plan['id']}", json=edit).json()["revision"] == 1
    assert client.put(path + f"/{plan['id']}", json=edit).status_code == 409
    assert client.get(path).json()[0]["status"] == "archived"
    assert client.post("/api/v1/maturity/start").json()["revision"] == 0
    with Session(engine) as session:
        other = Organization(name="Other", slug="plan-other")
        session.add(other)
        session.flush()
        foreign = Assessment(
            organization_id=other.id,
            framework_id=assessment["framework_id"],
            title="Foreign",
            status="draft",
        )
        session.add(foreign)
        session.commit()
        other_id, assessment_id = other.id, foreign.id
    assert client.post(path, json={**payload, "assessment_id": assessment_id}).status_code == 422
    assert client.get(f"/api/v1/organizations/{other_id}/program-plans").status_code == 404
    assert (
        client.put(
            f"/api/v1/organizations/{other_id}/program-plans/{plan['id']}", json=edit
        ).status_code
        == 404
    )
    assert client.put(path + "/999999", json=edit).status_code == 404
    client.post("/api/v1/auth/logout")
    assert client.get(path).status_code == 401


def test_additional_login_accounts_are_private_atomic_and_company_scoped(auth_client):
    client, engine = auth_client
    path = "/api/v1/organizations/1/users"
    body = {
        "name": " Second admin ",
        "email": "SECOND@example.test",
        "password": "Another-password-123!",
    }
    assert client.get(path).status_code == 401
    assert client.post(path, json=body).status_code == 401
    client.post("/api/v1/auth/setup", json=PAYLOAD)
    identity = client.get("/api/v1/auth/me").json()
    path = f"/api/v1/organizations/{identity['organization_id']}/users"
    for invalid in [{"name": "   "}, {"email": "invalid"}, {"password": "short"}]:
        assert client.post(path, json={**body, **invalid}).status_code == 422
    assert client.post(path, json=body, headers={"X-SAPO-Request": "0"}).status_code == 403
    created = client.post(path, json=body)
    assert created.status_code == 201
    account = created.json()
    assert set(account) == {"id", "name", "email", "role"}
    assert account["name"] == "Second admin" and account["email"] == "second@example.test"
    assert account["role"] == "admin"
    assert client.get("/api/v1/auth/me").json() == identity
    assert client.post(path, json=body).status_code == 409
    assert len(client.get(path).json()) == 2
    with Session(engine) as session:
        assert session.scalar(select(func.count()).select_from(Credential)) == 2
        assert session.get(Credential, account["id"]).password_hash != body["password"]
        other = Organization(name="Other", slug="account-outsider")
        session.add(other)
        session.flush()
        foreign = User(name="Foreign", email="foreign@example.test")
        session.add(foreign)
        session.flush()
        session.add(Membership(user_id=foreign.id, organization_id=other.id, role="admin"))
        session.add(Credential(user_id=foreign.id, password_hash="not-a-real-credential"))
        session.commit()
        other_id = other.id
        with pytest.raises(ValueError, match="administrador"):
            recover_admin(session, "Replacement-password-123!")
    assert len(client.get(path).json()) == 2
    wrong = f"/api/v1/organizations/{other_id}/users"
    assert client.get(wrong).status_code == 404
    assert client.post(wrong, json={**body, "email": "new@example.test"}).status_code == 404
    client.post("/api/v1/auth/logout")
    assert (
        client.post(
            "/api/v1/auth/login", json={"email": account["email"], "password": body["password"]}
        ).status_code
        == 200
    )
    assert client.get("/api/v1/auth/me").json()["user_id"] == account["id"]
    assert client.post("/api/v1/maturity/start").status_code == 200
    # A valid session with a non-administrative membership cannot create/list accounts.
    with Session(engine) as session:
        session.get(Membership, (account["id"], identity["organization_id"])).role = "viewer"
        session.commit()
    assert client.get(path).status_code == 403
    assert client.post(path, json=body).status_code == 403


def test_password_change_reauthenticates_and_revokes_only_own_sessions(auth_client):
    client, engine = auth_client
    path = "/api/v1/auth/password"
    body = {"current_password": PAYLOAD["password"], "new_password": "New-private-password-123!"}
    assert client.post(path, json=body).status_code == 401
    client.post("/api/v1/auth/setup", json=PAYLOAD)
    identity = client.get("/api/v1/auth/me").json()
    original_cookie = client.cookies.get("sapo_session")
    original_hash = token_hash(original_cookie)
    assessment = client.post("/api/v1/maturity/start").json()
    other = client.post(
        f"/api/v1/organizations/{identity['organization_id']}/users",
        json={
            "name": "Other admin",
            "email": "second@example.test",
            "password": "Other-password-123!",
        },
    ).json()
    with TestClient(app, headers={"X-SAPO-Request": "1"}) as other_client:
        other_client.post(
            "/api/v1/auth/login", json={"email": other["email"], "password": "Other-password-123!"}
        )
        assert client.post(path, json={**body, "new_password": "short"}).status_code == 422
        assert client.post(path, json=body, headers={"X-SAPO-Request": "0"}).status_code == 403
        assert client.post(path, json={**body, "current_password": "wrong"}).status_code == 400
        assert (
            client.post(path, json={**body, "new_password": PAYLOAD["password"]}).status_code == 422
        )
        # A second browser session belonging to this account must also be revoked.
        with Session(engine) as session:
            from app.modules.auth.services import issue_session

            second_token = issue_session(session, identity["user_id"])
            session.commit()
            preserved_hash = session.get(Credential, other["id"]).password_hash
        assert client.post(path, json=body).status_code == 200
        assert client.cookies.get("sapo_session") is None
        assert client.get("/api/v1/auth/me").status_code == 401
        assert other_client.get("/api/v1/auth/me").json()["user_id"] == other["id"]
        with Session(engine) as session:
            assert session.get(LoginSession, original_hash) is None
            assert session.get(LoginSession, token_hash(second_token)) is None
            assert session.get(Credential, other["id"]).password_hash == preserved_hash
            assert session.get(Assessment, assessment["id"]) is not None
            credential = session.get(Credential, identity["user_id"])
            assert credential.failures == 0 and credential.locked_until == 0
            # Requests which authenticated before another transaction revoked their
            # session cannot change the password with stale identity information.
            from fastapi import HTTPException

            from app.modules.auth.router import PasswordChange
            from app.modules.auth.services import change_password

            with pytest.raises(HTTPException) as rejected:
                change_password(
                    session,
                    {**identity, "session_hash": original_hash},
                    PasswordChange(
                        current_password=body["new_password"],
                        new_password="Even-newer-password-123!",
                    ),
                )
            assert rejected.value.status_code == 401
        assert client.post("/api/v1/auth/login", json=PAYLOAD).status_code == 401
        assert (
            client.post(
                "/api/v1/auth/login", json={**PAYLOAD, "password": body["new_password"]}
            ).status_code
            == 200
        )
        assert client.post("/api/v1/maturity/start").json()["id"] == assessment["id"]


def test_password_change_limits_incorrect_current_password_attempts(auth_client):
    client, engine = auth_client
    client.post("/api/v1/auth/setup", json=PAYLOAD)
    body = {"current_password": "wrong", "new_password": "New-private-password-123!"}
    for _ in range(5):
        assert client.post("/api/v1/auth/password", json=body).status_code == 400
    assert (
        client.post(
            "/api/v1/auth/password", json={**body, "current_password": PAYLOAD["password"]}
        ).status_code
        == 429
    )
    with Session(engine) as session:
        record = session.scalar(select(Credential))
        record.locked_until = int(time.time()) - 1
        session.commit()
    assert (
        client.post(
            "/api/v1/auth/password", json={**body, "current_password": PAYLOAD["password"]}
        ).status_code
        == 200
    )


def test_people_directory_validation_concurrency_and_scope(auth_client):
    client, engine = auth_client
    client.post("/api/v1/auth/setup", json=PAYLOAD)
    org = client.get("/api/v1/auth/me").json()["organization_id"]
    base = f"/api/v1/organizations/{org}"
    department = client.post(base + "/departments", json={"name": "Operations"}).json()
    assert client.post(base + "/departments", json={"name": "Operations"}).status_code == 409
    body = {
        "name": "Fixture employee",
        "email": "PERSON@example.test",
        "department_id": department["id"],
    }
    assert client.post(base + "/employees", json={**body, "email": "invalid"}).status_code == 422
    person = client.post(base + "/employees", json=body).json()
    assert person["email"] == "person@example.test"
    assert client.post(base + "/employees", json=body).status_code == 409
    assert client.delete(base + f"/departments/{department['id']}").status_code == 409
    write = {**body, "active": False, "revision": 0}
    path = base + f"/employees/{person['id']}"
    response = client.put(path, json=write)
    assert response.status_code == 200 and response.json()["active"] is False
    assert client.put(path, json=write).status_code == 409
    dept_path = base + f"/departments/{department['id']}"
    renamed = {"name": "Updated", "previous_name": "Operations"}
    assert client.put(dept_path, json=renamed).status_code == 200
    assert client.put(dept_path, json=renamed).status_code == 409
    with Session(engine) as session:
        outsider = Organization(name="Outsider", slug="people-outsider")
        session.add(outsider)
        session.flush()
        from app.modules.users.models import Department

        foreign = Department(organization_id=outsider.id, name="Foreign")
        session.add(foreign)
        session.commit()
        foreign_id, foreign_org = foreign.id, outsider.id
    assert (
        client.post(
            base + "/employees",
            json={**body, "email": "new@example.test", "department_id": foreign_id},
        ).status_code
        == 422
    )
    assert client.get(f"/api/v1/organizations/{foreign_org}/employees").status_code == 404
    assert client.delete(base + f"/departments/{foreign_id}").status_code == 404
    empty = client.post(base + "/departments", json={"name": "Empty"}).json()
    assert client.delete(base + f"/departments/{empty['id']}").status_code == 200
    assert len(client.get(base + "/departments").json()) == 1
    client.post("/api/v1/auth/logout")
    assert client.get(base + "/employees").status_code == 401


def test_local_policy_approval_scoring_and_immutable_result(auth_client):
    client, engine = auth_client
    client.post("/api/v1/auth/setup", json=PAYLOAD)
    assessment = client.post("/api/v1/maturity/start").json()
    org = assessment["organization_id"]
    policy_path = f"/api/v1/organizations/{org}/maturity-policy"
    base = f"/api/v1/organizations/{org}/assessments/{assessment['id']}"
    assert client.get(base + "/result").json() is None
    candidate = client.get(policy_path + "/proposal")
    assert candidate.status_code == 200
    proposal = candidate.json()
    payload = {
        "proposal_hash": proposal["hash"],
        "overall_method": "by_points",
        "reviewed_and_applicable": True,
    }
    assert (
        client.post(policy_path, json={**payload, "reviewed_and_applicable": False}).status_code
        == 422
    )
    assert client.post(policy_path, json={**payload, "proposal_hash": "0" * 64}).status_code == 409
    policy = client.post(policy_path, json=payload).json()
    assert policy["id"] == client.post(policy_path, json=payload).json()["id"]
    completion = {"policy_id": policy["id"], "revision": 0}
    assert client.post(base + "/complete", json=completion).status_code == 409
    # Exactly one complete domain, with all other domains answered negatively.
    answers = [
        {
            "question_id": q["id"],
            "value": ("Sim" if "Sim" in q["response_options"] else "Completo") if i == 0 else "Não",
            "evidence": "Result fixture",
        }
        for i, d in enumerate(assessment["domains"])
        for q in d["questions"]
    ]
    assert (
        client.put(base + "/progress", json={"revision": 0, "answers": answers}).status_code == 200
    )
    assert client.post(base + "/submit", json={"revision": 1}).status_code == 200
    assert client.get(base + "/diagnosis").json()["status"] == "awaiting_review"
    completion["revision"] = 2
    assert (
        client.post(base + "/complete", json={**completion, "policy_id": 999999}).status_code == 422
    )
    response = client.post(base + "/complete", json=completion)
    assert response.status_code == 200
    preserved = response.json()
    assert [d["score"] for d in preserved["result"]["domains"]] == ["5", "0", "0", "0"]
    assert preserved["result"]["overall"] == {
        "score": "1.355932203389830508474576271",
        "numerator": 80,
        "denominator": 59,
    }
    assert [d["band"] for d in preserved["result"]["domains"]] == [
        "complete",
        "incomplete",
        "incomplete",
        "incomplete",
    ]
    assert client.post(base + "/complete", json=completion).json() == preserved
    assert client.get(base).json()["status"] == "completed"
    assert client.get(base).json()["scoring_status"] == "scored_local_policy"
    assert client.get(base + "/diagnosis").json()["status"] == "completed"
    assert (
        client.put(base + "/progress", json={"revision": 3, "answers": answers}).status_code == 409
    )
    second = client.post(policy_path, json={**payload, "overall_method": "equal_domains"}).json()
    assert second["id"] != policy["id"]
    assert client.get(base + "/result").json() == preserved
    next_cycle = client.post(f"/api/v1/maturity/new-cycle/{assessment['id']}")
    assert next_cycle.status_code == 201
    assert next_cycle.json()["answered"] == 0
    assert next_cycle.json()["id"] != assessment["id"]
    assert client.post(f"/api/v1/maturity/new-cycle/{assessment['id']}").status_code == 409
    assert client.get(base + "/result").json() == preserved
    with Session(engine) as session:
        stored = session.get(MaturityResult, assessment["id"])
        assert (
            calculate(session.get(LocalPolicy, policy["id"]).rules, stored.inputs) == stored.result
        )
        assert calculate(second["rules"], stored.inputs)["overall"]["score"] == "1.25"
        assert (
            calculate({**second["rules"], "overall_method": "none"}, stored.inputs)["overall"]
            is None
        )
        original = stored.result
        stored.result = {**original, "overall_band": "changed"}
        session.commit()
    assert client.get(base + "/result").status_code == 409
    with Session(engine) as session:
        stored = session.get(MaturityResult, assessment["id"])
        stored.result = original
        other = Organization(name="Another", slug="result-outsider")
        session.add(other)
        session.commit()
        other_id = other.id
    assert (
        client.get(
            base.replace(f"organizations/{org}", f"organizations/{other_id}") + "/result"
        ).status_code
        == 404
    )
    assert (
        client.get(
            policy_path.replace(f"organizations/{org}", f"organizations/{other_id}")
        ).status_code
        == 404
    )
    client.post("/api/v1/auth/logout")
    assert client.get(policy_path + "/proposal").status_code == 401


@pytest.fixture(params=["sqlite", "mariadb"])
def auth_client(request, tmp_path, monkeypatch):
    from app.core.config import settings

    monkeypatch.setattr(settings, "maturity_only", False)
    if request.param == "mariadb" and not os.getenv("TEST_AUTH_DATABASE_URL"):
        pytest.skip("Disposable authentication MariaDB unavailable")
    url = (
        os.environ["TEST_AUTH_DATABASE_URL"]
        if request.param == "mariadb"
        else f"sqlite:///{tmp_path / 'auth.db'}"
    )
    engine = create_engine(
        url, **({"connect_args": {"check_same_thread": False}} if request.param == "sqlite" else {})
    )
    config = Config("alembic.ini")
    with engine.connect() as connection:
        config.attributes["connection"] = connection
        command.upgrade(config, "head")
        command.check(config)

    def db():
        with Session(engine) as session:
            yield session

    app.dependency_overrides[get_session] = db
    try:
        with TestClient(app, headers={"X-SAPO-Request": "1"}) as client:
            yield client, engine
    finally:
        app.dependency_overrides.clear()
        if request.param == "mariadb":
            with engine.connect() as connection:
                config.attributes["connection"] = connection
                command.downgrade(config, "base")
        engine.dispose()


def test_setup_login_resume_scope_and_logout(auth_client):
    client, engine = auth_client
    assert client.get("/api/v1/auth/status").json() == {"configured": False}
    assert client.get("/api/v1/organizations").status_code == 401
    setup = client.post("/api/v1/auth/setup", json=PAYLOAD)
    assert setup.status_code == 201
    cookie = setup.headers["set-cookie"].lower()
    assert "httponly" in cookie and "samesite=strict" in cookie
    assert client.post("/api/v1/auth/setup", json=PAYLOAD).status_code == 409
    identity = client.get("/api/v1/auth/me").json()
    assert identity["company"] == PAYLOAD["company"]
    assert "session_hash" not in identity
    data = client.post("/api/v1/maturity/start").json()
    assert data["total"] == 73
    assert client.post("/api/v1/maturity/start").json()["id"] == data["id"]
    q = data["domains"][0]["questions"][0]
    path = f"/api/v1/organizations/{identity['organization_id']}/assessments/{data['id']}"
    assert (
        client.put(
            path + "/progress",
            json={"revision": 0, "answers": [{"question_id": q["id"], "value": "Parcial"}]},
        ).status_code
        == 200
    )
    with Session(engine) as session:
        credential = session.scalar(select(Credential))
        assert PAYLOAD["password"] not in credential.password_hash
        assert session.scalar(select(func.count(Installation.id))) == 1
        assert session.scalar(select(func.count(Assessment.id))) == 1
        assert session.scalar(select(LoginSession)).token_hash == token_hash(
            client.cookies.get("sapo_session")
        )
        other = Organization(name="Inaccessible", slug="inaccessible")
        session.add(other)
        session.commit()
        other_id = other.id
    assert len(client.get("/api/v1/organizations").json()) == 1
    wrong = f"/api/v1/organizations/{other_id}/assessments"
    assert client.get(wrong).status_code == 404
    assert (
        client.post(wrong, json={"framework_id": data["framework_id"], "title": "bad"}).status_code
        == 404
    )
    assert client.put(wrong + f"/{data['id']}/progress", json={"revision": 1}).status_code == 404
    assert client.post("/api/v1/auth/logout").status_code == 200
    assert client.get(path).status_code == 401
    assert (
        client.post(
            "/api/v1/auth/login",
            json={"email": PAYLOAD["email"].upper(), "password": PAYLOAD["password"]},
        ).status_code
        == 200
    )
    assert client.get(path).json()["answered"] == 1
    with Session(engine) as session:
        record = session.scalar(select(LoginSession))
        record.expires_at = int(time.time()) - 1
        session.commit()
    assert client.get(path).status_code == 401


def test_setup_validation_csrf_and_login_lock(auth_client):
    client, engine = auth_client
    assert (
        client.post("/api/v1/auth/setup", json={**PAYLOAD, "password": "short"}).status_code == 422
    )
    assert client.post("/api/v1/auth/setup", json={**PAYLOAD, "company": "   "}).status_code == 422
    with TestClient(app) as no_header:
        assert no_header.post("/api/v1/auth/setup", json=PAYLOAD).status_code == 403
    assert client.post("/api/v1/auth/setup", json=PAYLOAD).status_code == 201
    client.post("/api/v1/auth/logout")
    for _ in range(5):
        assert (
            client.post(
                "/api/v1/auth/login", json={"email": PAYLOAD["email"], "password": "wrong"}
            ).status_code
            == 401
        )
    assert client.post("/api/v1/auth/login", json=PAYLOAD).status_code == 429
    with Session(engine) as session:
        record = session.scalar(select(Credential))
        record.locked_until = int(time.time()) - 1
        session.commit()
    assert client.post("/api/v1/auth/login", json=PAYLOAD).status_code == 200
    with TestClient(app) as no_header:
        no_header.cookies.update(client.cookies)
        assert no_header.post("/api/v1/maturity/start").status_code == 403
        assert no_header.post("/api/v1/auth/logout").status_code == 403


def test_local_recovery_revokes_sessions_preserves_assessment_and_scope(auth_client):
    client, engine = auth_client
    client.post("/api/v1/auth/setup", json=PAYLOAD)
    assessment = client.post("/api/v1/maturity/start").json()
    with Session(engine) as session:
        credential = session.scalar(select(Credential))
        original = credential.password_hash
        credential.failures, credential.locked_until = 5, int(time.time()) + 300
        other = Organization(name="Other", slug="other")
        outsider = User(name="Other admin", email="other@example.test")
        session.add_all([other, outsider])
        session.flush()
        session.add_all(
            [
                Membership(user_id=outsider.id, organization_id=other.id, role="admin"),
                Credential(user_id=outsider.id, password_hash=original),
            ]
        )
        session.commit()
        with pytest.raises(ValueError):
            recover_admin(session, "Another-password-123!", outsider.email)
        with pytest.raises(ValueError):
            recover_admin(session, "short")
        assert session.get(Credential, credential.user_id).password_hash == original
        recover_admin(session, "Recovered-password-123!", PAYLOAD["email"])
        assert session.get(Credential, outsider.id).password_hash == original
    assert client.get("/api/v1/auth/me").status_code == 401
    assert client.post("/api/v1/auth/login", json=PAYLOAD).status_code == 401
    assert (
        client.post(
            "/api/v1/auth/login", json={**PAYLOAD, "password": "Recovered-password-123!"}
        ).status_code
        == 200
    )
    assert client.post("/api/v1/maturity/start").json()["id"] == assessment["id"]
    with Session(engine) as session:
        credential = session.scalar(select(Credential).where(Credential.user_id != outsider.id))
        assert credential.failures == 0 and credential.locked_until == 0


def test_restored_sessions_invalidated_without_changing_password_or_answers(auth_client):
    client, engine = auth_client
    client.post("/api/v1/auth/setup", json=PAYLOAD)
    assessment = client.post("/api/v1/maturity/start").json()
    prepare_restored(engine)
    assert client.get("/api/v1/auth/me").status_code == 401
    assert client.post("/api/v1/auth/login", json=PAYLOAD).status_code == 200
    assert client.post("/api/v1/maturity/start").json()["id"] == assessment["id"]


def test_diagnosis_and_action_plan_snapshot_conflicts_and_scope(auth_client):
    client, engine = auth_client
    client.post("/api/v1/auth/setup", json=PAYLOAD)
    assessment = client.post("/api/v1/maturity/start").json()
    base = f"/api/v1/organizations/{assessment['organization_id']}/assessments/{assessment['id']}"
    main, binary = assessment["domains"][0]["questions"][:2]
    client.put(
        base + "/progress",
        json={
            "revision": 0,
            "answers": [
                {"question_id": main["id"], "value": "Parcial", "evidence": "Gap evidence"},
                {"question_id": binary["id"], "value": "Sim"},
            ],
        },
    )
    diagnosis = client.get(base + "/diagnosis").json()
    assert diagnosis["assessment_revision"] == 1
    assert diagnosis["scoring_status"] == "pending_methodology_review"
    assert diagnosis["domains"][0]["counts"] == {
        "unanswered": 18,
        "review": 1,
        "reported_complete": 1,
    }
    assert "score" not in diagnosis
    payload = {
        "question_id": main["id"],
        "assessment_revision": 1,
        "title": "Review policy",
        "description": "Review and approve the policy",
        "responsible": "Test owner",
        "due_date": "2026-11-30",
        "document_id": "en-getting-started",
    }
    assert (
        client.post(base + "/actions", json={**payload, "assessment_revision": 0}).status_code
        == 409
    )
    assert (
        client.post(base + "/actions", json={**payload, "question_id": binary["id"]}).status_code
        == 422
    )
    assert (
        client.post(base + "/actions", json={**payload, "document_id": "../../secret"}).status_code
        == 422
    )
    response = client.post(base + "/actions", json=payload)
    assert response.status_code == 201
    action = response.json()
    assert action["answer_snapshot"] == "Parcial" and action["revision"] == 0
    assert "document_markdown" not in action
    assert client.post(base + "/actions", json=payload).status_code == 409
    material = client.get(base + f"/actions/{action['id']}/document").json()
    assert material["sha256"] == action["document_sha256"] and material["markdown"]
    assert client.get(base + "/actions").json() == [action]
    update = {**payload, "revision": 0, "status": "done"}
    assert client.put(base + f"/actions/{action['id']}", json=update).status_code == 422
    update["evidence"] = "Approved policy recorded"
    saved = client.put(base + f"/actions/{action['id']}", json=update)
    assert saved.status_code == 200 and saved.json()["revision"] == 1
    assert client.put(base + f"/actions/{action['id']}", json=update).status_code == 409
    client.put(
        base + "/progress",
        json={"revision": 1, "answers": [{"question_id": main["id"], "value": "Completo"}]},
    )
    assert client.get(base + "/actions").json()[0]["answer_snapshot"] == "Parcial"
    with Session(engine) as session:
        other = Organization(name="Other inaccessible", slug="other-actions")
        session.add(other)
        session.commit()
        other_id = other.id
    wrong = base.replace(
        f"organizations/{assessment['organization_id']}", f"organizations/{other_id}"
    )
    for suffix in ["/diagnosis", "/actions", f"/actions/{action['id']}/document"]:
        assert client.get(wrong + suffix).status_code == 404
    assert client.post(wrong + "/actions", json=payload).status_code == 404
    assert client.put(wrong + f"/actions/{action['id']}", json=update).status_code == 404
    client.post("/api/v1/auth/logout")
    assert client.get(base + "/diagnosis").status_code == 401


def test_demo_seed_complete_and_preserves_edits(auth_client, monkeypatch):
    from app.demo import seed_demo, seed_program_demo
    from app.modules.awareness.models import ProgramPlan
    from app.modules.awareness.records import ProgramRecord
    from app.modules.maturity.action_models import ActionPlan
    from app.modules.maturity.models import Answer, DomainNote
    from app.modules.maturity.services import read_assessment

    client, engine = auth_client
    monkeypatch.setenv("SAPO_DEMO", "true")
    with Session(engine) as session, session.begin():
        assert seed_demo(session, "Synthetic-demo-password-123!")
        from app.demo import DEMO_NAMES, update_demo_names
        from app.modules.users.models import Employee

        assert tuple(session.scalars(select(Employee.name).order_by(Employee.id))) == DEMO_NAMES
        first = session.scalar(select(Employee).order_by(Employee.id))
        first.name = "Pessoa fictícia 1"
        session.flush()
        assert update_demo_names(session) == 1
        assert first.name == DEMO_NAMES[0]
        first.name = "Nome editado pela pessoa"
        session.flush()
        assert update_demo_names(session) == 0
        assert first.name == "Nome editado pela pessoa"
        seed_program_demo(session)
        session.flush()
        seed_program_demo(session)
        assert session.scalar(select(func.count(ProgramRecord.id))) == 16
        record = session.scalar(select(ProgramRecord).where(ProgramRecord.kind == "phishing"))
        rows = record.data["participants"]
        record.data = {
            **record.data,
            "participants": [{**row, "employee_name": "Pessoa fictícia 1"} for row in rows],
        }
        first.name = "Pessoa fictícia 1"
        session.flush()
        assert update_demo_names(session) == 1
        assert record.data["participants"][0]["employee_name"] == DEMO_NAMES[0]
        assert update_demo_names(session) == 0
    assert (
        client.post(
            "/api/v1/auth/login",
            json={"email": "demo@example.test", "password": "Synthetic-demo-password-123!"},
        ).status_code
        == 200
    )
    assessment = client.post("/api/v1/maturity/start").json()
    assert assessment["answered"] == assessment["total"] == 73
    assert assessment["status"] == "awaiting_review"
    assert len({q["value"] for d in assessment["domains"] for q in d["questions"]}) >= 3
    with Session(engine) as session, session.begin():
        answer = session.scalar(select(Answer))
        edited_answer_id = answer.id
        answer.evidence = "Edited fixture evidence"
        credential = session.scalar(select(Credential))
        original_hash = credential.password_hash
        assert seed_demo(session, "Different-password-123!") is False
    with Session(engine) as session:
        assert session.scalar(select(func.count(Assessment.id))) == 1
        assert session.scalar(select(func.count(Answer.id))) == 73
        assert session.scalar(select(func.count(DomainNote.domain_id))) == 4
        assert session.scalar(select(func.count(ActionPlan.id))) == 3
        assert session.scalar(select(func.count(ProgramPlan.id))) == 1
        assert session.scalar(select(func.count(LocalPolicy.id))) == 0
        assert session.scalar(select(Credential)).password_hash == original_hash
        assert session.get(Answer, edited_answer_id).evidence == "Edited fixture evidence"
        assert (
            read_assessment(session, assessment["organization_id"], assessment["id"])["answered"]
            == 73
        )


def test_demo_seed_refuses_unmarked_or_real_installation(auth_client, monkeypatch):
    from app.demo import seed_demo, update_demo_names

    client, engine = auth_client
    monkeypatch.delenv("SAPO_DEMO", raising=False)
    with Session(engine) as session:
        with pytest.raises(RuntimeError, match="explicit"):
            seed_demo(session, "Synthetic-demo-password-123!")
        with pytest.raises(RuntimeError, match="Explicit"):
            update_demo_names(session)
        assert session.scalar(select(func.count(User.id))) == 0
    client.post("/api/v1/auth/setup", json=PAYLOAD)
    monkeypatch.setenv("SAPO_DEMO", "true")
    with Session(engine) as session:
        old_hash = session.scalar(select(Credential)).password_hash
        with pytest.raises(RuntimeError, match="existing company"):
            seed_demo(session, "Synthetic-demo-password-123!")
        assert session.scalar(select(func.count(User.id))) == 1
        assert session.scalar(select(func.count(Assessment.id))) == 0
        with pytest.raises(RuntimeError, match="Dedicated"):
            update_demo_names(session)
        assert session.scalar(select(Credential)).password_hash == old_hash


def test_program_records_scope_events_metrics_and_revision(auth_client):
    client, engine = auth_client
    client.post("/api/v1/auth/setup", json=PAYLOAD)
    org = client.get("/api/v1/auth/me").json()["organization_id"]
    base = f"/api/v1/organizations/{org}"
    department = client.post(base + "/departments", json={"name": "Records test"}).json()
    person = client.post(
        base + "/employees",
        json={
            "name": "Fixture person",
            "email": "records@example.test",
            "department_id": department["id"],
        },
    ).json()
    endpoint = base + "/program-records"
    payload = {
        "kind": "phishing",
        "title": "Fixture campaign",
        "date": "2026-10-08",
        "participants": [
            {
                "employee_id": person["id"],
                "sent": True,
                "clicked": True,
                "reported": None,
                "data_submitted": False,
            }
        ],
    }
    assert (
        client.post(
            endpoint,
            json={**payload, "participants": [{"employee_id": person["id"], "clicked": True}]},
        ).status_code
        == 422
    )
    assert (
        client.post(
            endpoint, json={**payload, "participants": payload["participants"] * 2}
        ).status_code
        == 422
    )
    assert (
        client.post(
            endpoint, json={**payload, "participants": [{"employee_id": 999999}]}
        ).status_code
        == 422
    )
    created = client.post(endpoint, json=payload)
    assert created.status_code == 201
    record = created.json()
    assert record["metrics"]["clicked"] == {"count": 1, "measured": 1, "rate": 100.0}
    assert record["metrics"]["reported"]["rate"] is None
    assert record["participants"][0]["department_name"] == "Records test"
    assert (
        client.put(
            endpoint + f"/{record['id']}",
            json={**payload, "title": "Edited fixture", "revision": 0},
        ).status_code
        == 200
    )
    assert (
        client.put(endpoint + f"/{record['id']}", json={**payload, "revision": 0}).status_code
        == 409
    )
    assert client.post(endpoint, json={**payload, "kind": "training"}).status_code == 422
    for kind, extra in [
        ("training", {"participants": [{"employee_id": person["id"], "completed": False}]}),
        (
            "schedule",
            {"responsible": "Fixture owner", "status": "completed", "completed_date": "2026-10-09"},
        ),
        ("proactive", {"employee_id": person["id"], "evidence": "Synthetic positive behavior"}),
        (
            "risk",
            {
                "employee_id": person["id"],
                "evidence": "Synthetic evidence",
                "score": -1.5,
                "category": "medium",
                "method": "Local fixture criteria v1",
            },
        ),
        (
            "measurement",
            {
                "score": 3,
                "category": "knowledge",
                "theme": "Fixture theme",
                "method": "Instrument v1",
                "evidence": "Synthetic assessment result",
            },
        ),
        (
            "rules",
            {
                "method": "Local fixture targets; no automatic scoring",
                "training_target": 89,
                "phishing_target": 25,
            },
        ),
    ]:
        assert (
            client.post(
                endpoint,
                json={"kind": kind, "title": "Synthetic record", "date": "2026-10-08", **extra},
            ).status_code
            == 201
        )
    for kind in ["risk", "measurement", "schedule", "proactive", "rules"]:
        assert (
            client.post(
                endpoint, json={"kind": kind, "title": "Incomplete record", "date": "2026-10-08"}
            ).status_code
            == 422
        )
    assert (
        client.post(
            endpoint,
            json={
                "kind": "measurement",
                "title": "Bad",
                "date": "2026-10-08",
                "score": 6,
                "category": "knowledge",
                "theme": "X",
                "method": "v1",
                "evidence": "x",
            },
        ).status_code
        == 422
    )
    assert len(client.get(endpoint).json()) == 7
    assert len(client.get(endpoint + "?kind=training").json()) == 1
    assert (
        client.get(
            endpoint.replace(f"organizations/{org}", f"organizations/{org + 99}")
        ).status_code
        == 404
    )
    assert client.post(endpoint, json=payload, headers={"X-SAPO-Request": "0"}).status_code == 403
    client.post("/api/v1/auth/logout")
    assert client.get(endpoint).status_code == 401


def test_public_registration_approval_rejection_and_scope(auth_client):
    from app.modules.auth.models import SignupRequest

    client, engine = auth_client
    path = "/api/v1/auth/register"
    body = {"name": "New user", "email": "NEW@example.test", "password": "New-user-password-123!"}
    assert client.post(path, json=body).status_code == 409
    assert client.post("/api/v1/auth/setup", json=PAYLOAD).status_code == 201
    org = client.get("/api/v1/auth/me").json()["organization_id"]
    admin_cookie = client.cookies.get("sapo_session")
    base = f"/api/v1/organizations/{org}/users"
    assert client.post(path, json=body, headers={"X-SAPO-Request": "0"}).status_code == 403
    for invalid in [{"name": "  "}, {"password": "short"}, {"email": "invalid"}]:
        assert client.post(path, json={**body, **invalid}).status_code == 422
    response = client.post(path, json=body)
    assert response.status_code == 201 and response.json() == {"status": "pending_approval"}
    assert "set-cookie" not in response.headers
    assert client.cookies.get("sapo_session") == admin_cookie
    assert client.post(path, json=body).status_code == 409
    pending = client.get(base + "/requests").json()
    assert len(pending) == 1 and pending[0]["email"] == "new@example.test"
    user_id = pending[0]["id"]
    assert len(client.get(base).json()) == 1
    with Session(engine) as session:
        assert session.get(Membership, (user_id, org)) is None
        assert session.get(Credential, user_id).password_hash != body["password"]
        assert (
            session.scalar(
                select(func.count())
                .select_from(LoginSession)
                .where(LoginSession.user_id == user_id)
            )
            == 0
        )
        other = Organization(name="Other", slug="signup-other")
        session.add(other)
        session.commit()
        foreign_id = other.id
    assert client.get(f"/api/v1/organizations/{foreign_id}/users/requests").status_code == 404
    assert (
        client.post(
            f"/api/v1/organizations/{foreign_id}/users/requests/{user_id}/approve"
        ).status_code
        == 404
    )
    with TestClient(app, headers={"X-SAPO-Request": "1"}) as public:
        assert (
            public.post("/api/v1/auth/login", json={**body, "password": "wrong"}).status_code == 401
        )
        denied = public.post("/api/v1/auth/login", json=body)
        assert denied.status_code == 403 and denied.json()["detail"] == "account_pending"
        assert "set-cookie" not in denied.headers
        assert public.get("/api/v1/auth/me").status_code == 401
        assert public.get(base + "/requests").status_code == 401
        assert public.post(base + f"/requests/{user_id}/approve").status_code == 401
        assert (
            client.post(
                base + f"/requests/{user_id}/approve", headers={"X-SAPO-Request": "0"}
            ).status_code
            == 403
        )
        assert client.post(base + f"/requests/{user_id}/approve").status_code == 200
        assert client.post(base + f"/requests/{user_id}/approve").status_code == 404
        assert client.post(base + f"/requests/{user_id}/reject").status_code == 404
        assert public.post("/api/v1/auth/login", json=body).status_code == 200
        assert public.get("/api/v1/auth/me").json()["organization_id"] == org
    assert client.cookies.get("sapo_session") == admin_cookie
    assert client.get(base + "/requests").json() == []
    assert len(client.get(base).json()) == 2
    rejected = {**body, "email": "reject@example.test"}
    assert client.post(path, json=rejected).status_code == 201
    rejected_id = client.get(base + "/requests").json()[0]["id"]
    assert client.post(base + f"/requests/{rejected_id}/reject").status_code == 200
    with Session(engine) as session:
        assert session.get(User, rejected_id) is None
        assert session.get(Credential, rejected_id) is None
        assert session.get(SignupRequest, rejected_id) is None
        assert session.get(Membership, (user_id, org)).role == "admin"
    assert client.post("/api/v1/auth/login", json=rejected).status_code == 401
    assert client.post(path, json=rejected).status_code == 201
    assert client.post("/api/v1/auth/setup", json=PAYLOAD).status_code == 409


def test_maturity_first_scope_and_result_gate(auth_client, monkeypatch):
    from app.core.config import settings

    client, engine = auth_client
    monkeypatch.setattr(settings, "maturity_only", True)
    assert client.get("/api/v1/framework-library").status_code == 200
    assert client.post("/api/v1/auth/setup", json=PAYLOAD).status_code == 201
    org = client.get("/api/v1/auth/me").json()["organization_id"]
    root = f"/api/v1/organizations/{org}"
    for suffix in [
        "users",
        "users/requests",
        "departments",
        "employees",
        "program-plans",
        "program-records",
    ]:
        assert client.get(root + "/" + suffix).status_code == 404
        assert client.post(root + "/" + suffix, json={}).status_code == 404
    assert client.post("/api/v1/auth/register", json=PAYLOAD).status_code == 404
    assert client.get(root + "/maturity-policy/proposal").status_code == 403
    assessment = client.post("/api/v1/maturity/start").json()
    base = root + f"/assessments/{assessment['id']}"
    assert client.get(base).status_code == 200
    assert client.get(base + "/diagnosis").status_code == 403
    assert client.get(base + "/result").status_code == 403
    assert client.get(base + "/actions").status_code == 403
    assert client.post("/api/v1/maturity/new-cycle/1").status_code == 404
    answers = [
        {
            "question_id": q["id"],
            "value": q["response_options"][-1],
            "evidence": "Synthetic test evidence",
        }
        for d in assessment["domains"]
        for q in d["questions"]
    ]
    saved = client.put(
        base + "/progress",
        json={"revision": assessment["revision"], "answers": answers, "notes": []},
    )
    assert saved.status_code == 200
    assert client.get(base + "/diagnosis").status_code == 200
    assert client.get(base + "/result").status_code == 200
    proposal = client.get(root + "/maturity-policy/proposal").json()
    submitted = client.post(base + "/submit", json={"revision": saved.json()["revision"]})
    assert submitted.status_code == 200
    policy = client.post(
        root + "/maturity-policy",
        json={
            "proposal_hash": proposal["hash"],
            "overall_method": "equal_domains",
            "reviewed_and_applicable": True,
        },
    )
    assert policy.status_code == 201
    completed = client.post(
        base + "/complete",
        json={"revision": submitted.json()["revision"], "policy_id": policy.json()["id"]},
    )
    assert completed.status_code == 200
    assert len(completed.json()["result"]["domains"]) == 4
    assert client.get(root + "/program-records").status_code == 404


def test_automatic_actions_and_immutable_evolution(auth_client, monkeypatch):
    from app.core.config import settings

    client, engine = auth_client
    monkeypatch.setattr(settings, "maturity_only", True)
    assert client.post("/api/v1/auth/setup", json=PAYLOAD).status_code == 201
    assessment = client.post("/api/v1/maturity/start").json()
    org = assessment["organization_id"]
    root = f"/api/v1/organizations/{org}"
    base = root + f"/assessments/{assessment['id']}"
    assert client.post(base + "/actions/generate").status_code == 403
    assert client.get(base + "/evolution").status_code == 403
    assert (
        client.post(
            base + "/evolution/batch",
            json={
                "items": [{"action_id": 1, "revision": 0, "value": "Sim", "evidence": "Synthetic"}]
            },
        ).status_code
        == 403
    )
    questions = [q for d in assessment["domains"] for q in d["questions"]]
    answers = [{"question_id": q["id"], "value": "Não"} for q in questions]
    answers[-1]["value"] = "Sim"
    saved = client.put(base + "/progress", json={"revision": 0, "answers": answers}).json()
    assert client.post(base + "/actions/generate").status_code == 409
    submitted = client.post(base + "/submit", json={"revision": saved["revision"]})
    assert submitted.status_code == 200, submitted.text
    actions = client.get(base + "/actions").json()
    assert len(actions) == 72
    assert all(a["generation"]["version"] == "local-actions-v1" for a in actions)
    assert len(client.post(base + "/actions/generate").json()) == 72
    action = actions[0]
    assert action["question_id"] == questions[0]["id"]
    assert "política" in action["title"]
    event_path = base + f"/actions/{action['id']}/evolution"
    event = {"revision": 0, "value": "Completo", "evidence": "Synthetic approved policy"}
    assert client.post(event_path, json=event).status_code == 409
    update = {**action, "status": "done", "evidence": ""}
    assert client.put(base + f"/actions/{action['id']}", json=update).status_code == 422
    update["evidence"] = "Synthetic completed policy"
    finished = client.put(base + f"/actions/{action['id']}", json=update)
    assert finished.status_code == 200
    assert client.put(base + f"/actions/{action['id']}", json=update).status_code == 409
    assert client.post(event_path, json=event).status_code == 409
    event["revision"] = finished.json()["revision"]
    assert client.post(event_path, json={**event, "value": "Invalid"}).status_code == 422
    assert client.post(event_path, json={**event, "evidence": " "}).status_code == 422
    proposal = client.get(root + "/maturity-policy/proposal").json()
    policy = client.post(
        root + "/maturity-policy",
        json={
            "proposal_hash": proposal["hash"],
            "overall_method": "equal_domains",
            "reviewed_and_applicable": True,
        },
    ).json()
    baseline = client.post(
        base + "/complete",
        json={"revision": submitted.json()["revision"], "policy_id": policy["id"]},
    ).json()
    recorded = client.post(event_path, json=event)
    assert recorded.status_code == 200, recorded.text
    history = recorded.json()
    assert history["entries"][0]["previous_value"] == "Não"
    assert history["entries"][0]["value"] == "Completo"
    assert len(history["timeline"]) == 2
    assert history["timeline"][0]["result"] == baseline["result"]
    assert history["timeline"][-1]["result"] == history["current"]
    assert float(history["current"]["domains"][0]["score"]) > float(
        history["baseline"]["domains"][0]["score"]
    )
    assert client.post(event_path, json=event).status_code == 409
    assert client.get(base + "/result").json() == baseline
    assert client.get(base).json()["domains"][0]["questions"][0]["value"] == "Não"
    current_action = client.get(base + "/actions").json()[0]
    # Regression is recorded honestly, without rewriting or deleting earlier events.
    regression = client.post(
        event_path,
        json={
            "revision": current_action["revision"],
            "value": "Parcial",
            "evidence": "Synthetic scope reduced",
        },
    )
    assert regression.status_code == 200
    assert [e["value"] for e in regression.json()["entries"]] == ["Completo", "Parcial"]
    assert len(regression.json()["timeline"]) == 3
    assert regression.json()["timeline"][1]["result"] == history["current"]
    assert float(regression.json()["timeline"][2]["result"]["domains"][0]["score"]) < float(
        history["current"]["domains"][0]["score"]
    )
    assert len(client.post(base + "/actions/generate").json()) == 72
    with Session(engine) as session:
        other = Organization(name="Other", slug="evolution-other")
        session.add(other)
        session.commit()
        other_id = other.id
    wrong = f"/api/v1/organizations/{other_id}/assessments/{assessment['id']}"
    assert client.get(wrong + "/evolution").status_code == 404
    assert client.post(wrong + "/actions/generate").status_code == 404
    assert client.post(wrong + f"/actions/{action['id']}/evolution", json=event).status_code == 404
    # One cycle can contain multiple questions; a bad item must roll back the entire cycle.
    completed = []
    for candidate in actions[1:3]:
        result = client.put(
            base + f"/actions/{candidate['id']}",
            json={**candidate, "status": "done", "evidence": "Synthetic evidence for batch test"},
        )
        assert result.status_code == 200
        completed.append(result.json())
    batch_path = base + "/evolution/batch"
    items = [
        {
            "action_id": a["id"],
            "revision": a["revision"],
            "value": questions[index + 1]["response_options"][-1],
            "evidence": "Synthetic reassessment evidence",
        }
        for index, a in enumerate(completed)
    ]
    before = client.get(base + "/evolution").json()
    assert client.post(batch_path, json={"items": []}).status_code == 422
    assert client.post(batch_path, json={"items": [items[0], items[0]]}).status_code == 422
    assert (
        client.post(
            batch_path, json={"items": [items[0], {**items[1], "value": "invalid"}]}
        ).status_code
        == 422
    )
    assert client.get(base + "/evolution").json() == before
    assert client.get(base + "/actions").json()[1]["revision"] == completed[0]["revision"]
    assert (
        client.post(
            batch_path, json={"items": [items[0], {**items[1], "revision": 999}]}
        ).status_code
        == 409
    )
    assert client.get(base + "/evolution").json() == before
    assert (
        client.post(batch_path, json={"items": [{**items[0], "evidence": " "}]}).status_code == 422
    )
    assert (
        client.post(batch_path, json={"items": items}, headers={"X-SAPO-Request": "0"}).status_code
        == 403
    )
    assert client.post(wrong + "/evolution/batch", json={"items": items}).status_code == 404
    grouped = client.post(batch_path, json={"items": items})
    assert grouped.status_code == 200, grouped.text
    events = grouped.json()
    assert len(events["entries"]) == len(before["entries"]) + 2
    assert len(events["timeline"]) == len(before["timeline"]) + 1
    assert events["entries"][-1]["batch_id"] == events["entries"][-2]["batch_id"]
    assert events["entries"][-1]["batch_id"]
    assert events["timeline"][-1]["result"] == events["current"]
    assert client.get(base + "/result").json() == baseline
    assert client.post(batch_path, json={"items": items}).status_code == 409
    client.post("/api/v1/auth/logout")
    assert client.get(base + "/evolution").status_code == 401
    assert client.post(batch_path, json={"items": items}).status_code == 401


def test_awareness_participant_import_and_scope(auth_client, monkeypatch):
    from app.core.config import settings
    from app.modules.users.models import Department, Employee

    client, engine = auth_client
    monkeypatch.setattr(settings, "maturity_only", True)
    base = "/api/v1/organizations/1/awareness/participants"
    assert client.get(base).status_code == 401
    client.post("/api/v1/auth/setup", json=PAYLOAD)
    org = client.get("/api/v1/auth/me").json()["organization_id"]
    base = f"/api/v1/organizations/{org}/awareness/participants"
    assert client.get(base).status_code == 403
    assessment = client.post("/api/v1/maturity/start").json()
    path = f"/api/v1/organizations/{org}/assessments/{assessment['id']}"
    answers = [
        {"question_id": q["id"], "value": q["response_options"][-1]}
        for d in assessment["domains"]
        for q in d["questions"]
    ]
    assert (
        client.put(
            path + "/progress", json={"revision": 0, "answers": answers, "notes": []}
        ).status_code
        == 200
    )
    content = '\ufeffnome;email;data_entrada;setor\n"Pessoa, Teste";A@example.test;01/02/2024;Operações\nOutra;B@example.test;2024-03-02;operações\n'
    preview = client.post(base + "/preview", json={"content": content}).json()
    assert preview["total"] == preview["valid"] == 2
    assert preview["new_departments"] == ["Operações"]
    assert preview["rows"][0]["joined_on"] == "2024-02-01"
    with Session(engine) as session:
        assert session.scalar(select(func.count(Department.id))) == 0
        assert session.scalar(select(func.count(Employee.id))) == 0
    assert (
        client.post(base + "/import", json={"content": content, "digest": "0" * 64}).status_code
        == 409
    )
    invalid = "name,email,joined_on,department\nA,invalid,2024-02-30,IT\nB,c@example.test,2999-01-01,IT\nC,c@example.test,2024-01-01,IT\n"
    bad = client.post(base + "/preview", json={"content": invalid}).json()
    assert bad["valid"] == 0
    assert "participants_date_invalid" in bad["rows"][0]["errors"]
    assert "participants_date_invalid" in bad["rows"][1]["errors"]
    assert "csv_duplicate_email" in bad["rows"][2]["errors"]
    assert (
        client.post(
            base + "/import", json={"content": invalid, "digest": bad["digest"]}
        ).status_code
        == 422
    )
    assert client.get(base).json() == []
    assert (
        client.post(
            base + "/import",
            json={"content": content, "digest": preview["digest"]},
            headers={"X-SAPO-Request": "0"},
        ).status_code
        == 403
    )
    assert (
        client.post(
            base + "/import", json={"content": content, "digest": preview["digest"]}
        ).status_code
        == 201
    )
    for language, header in [
        ("pt-BR", "nome;email;data_entrada;setor"),
        ("en", "name;email;joined_on;department"),
    ]:
        template = client.get(base + "/template?language=" + language)
        assert template.status_code == 200
        assert template.content.decode("utf-8-sig").strip() == header
        assert "attachment" in template.headers["content-disposition"]
    people = client.get(base).json()
    assert len(people) == 2
    assert {p["joined_on"] for p in people} == {"2024-02-01", "2024-03-02"}
    assert {p["department"] for p in people} == {"Operações"}
    departments = client.get(base + "/departments").json()
    assert departments[0]["name"] == "Operações"
    person = people[0]
    path = base + f"/{person['id']}"
    payload = {**person, "name": "Updated participant", "active": False, "joined_on": "2020-01-02"}
    assert client.put(path, json=payload, headers={"X-SAPO-Request": "0"}).status_code == 403
    assert client.put(path, json={**payload, "department_id": 999999}).status_code == 422
    assert client.put(path, json={**payload, "joined_on": "2999-01-01"}).status_code == 422
    updated = client.put(path, json=payload)
    assert updated.status_code == 200, updated.text
    assert updated.json()["name"] == "Updated participant"
    assert updated.json()["active"] is False
    assert updated.json()["joined_on"] == "2020-01-02"
    assert updated.json()["revision"] == person["revision"] + 1
    assert client.put(path, json=payload).status_code == 409
    assert client.put(path, json={**updated.json(), "email": people[1]["email"]}).status_code == 409
    assert (
        client.post(
            base + "/import", json={"content": content, "digest": preview["digest"]}
        ).status_code
        == 409
    )
    with Session(engine) as session:
        assert session.scalar(select(func.count(User.id))) == 1
        assert session.scalar(select(func.count(Department.id))) == 1
        other = Organization(name="Other", slug="participants-other")
        session.add(other)
        session.commit()
        other_id = other.id
    wrong = base.replace(f"organizations/{org}", f"organizations/{other_id}")
    assert client.get(wrong + "/departments").status_code == 404
    assert client.put(wrong + f"/{person['id']}", json=updated.json()).status_code == 404
    assert client.get(wrong).status_code == 404
    assert client.post(wrong + "/preview", json={"content": content}).status_code == 404
    assert (
        client.post(
            wrong + "/import", json={"content": content, "digest": preview["digest"]}
        ).status_code
        == 404
    )
    for bad_content in [
        "name,email,department\nA,a@example.test,IT",
        "name,email,joined_on,department\n",
        'name,email,joined_on,department\n"unterminated',
        "name,email,joined_on,department\n" + "A,a@example.test,2024-01-01,IT\n" * 1001,
    ]:
        assert client.post(base + "/preview", json={"content": bad_content}).status_code == 422
    assert client.get(f"/api/v1/organizations/{org}/program-plans").status_code == 404


def test_campaign_workspace_gate_results_schedule_year_and_company_scope(auth_client, monkeypatch):
    from app.core.config import settings
    from app.modules.users.models import Department, Employee

    client, engine = auth_client
    monkeypatch.setattr(settings, "maturity_only", True)
    assert client.get("/api/v1/organizations/1/awareness/campaigns").status_code == 401
    client.post("/api/v1/auth/setup", json=PAYLOAD)
    org = client.get("/api/v1/auth/me").json()["organization_id"]
    base = f"/api/v1/organizations/{org}/awareness"
    assert client.get(base + "/campaigns").status_code == 403
    assessment = client.post("/api/v1/maturity/start").json()
    answers = [
        {"question_id": q["id"], "value": q["response_options"][-1]}
        for d in assessment["domains"]
        for q in d["questions"]
    ]
    assert (
        client.put(
            f"/api/v1/organizations/{org}/assessments/{assessment['id']}/progress",
            json={"revision": 0, "answers": answers},
        ).status_code
        == 200
    )
    assert client.get(base + "/campaigns").json()["detail"] == "participants_required"
    csv = "name,email,joined_on,department\nOne,one@example.test,2024-01-01,IT\nTwo,two@example.test,2024-01-01,HR"
    preview = client.post(base + "/participants/preview", json={"content": csv}).json()
    assert (
        client.post(
            base + "/participants/import", json={"content": csv, "digest": preview["digest"]}
        ).status_code
        == 201
    )
    people = client.get(base + "/participants").json()
    first, second = [p["id"] for p in people]
    path = base + "/campaigns"
    assert client.get(path).json()["risk"]["score"] is None
    phishing = dict(
        kind="phishing",
        title="December test",
        date="2026-12-01",
        status="completed",
        participants=[
            dict(employee_id=first, sent=True, opened=False, clicked=False, reported=True),
            dict(employee_id=second, sent=True, opened=True, clicked=True, reported=False),
        ],
    )
    assert client.post(path, json=phishing, headers={"X-SAPO-Request": "0"}).status_code == 403
    saved = client.post(path, json=phishing)
    assert saved.status_code == 201
    assert saved.json()["metrics"]["opened"]["count"] == 1
    training = dict(
        kind="training",
        title="Training",
        date="2026-12-02",
        status="completed",
        participants=[
            dict(employee_id=first, completed=True),
            dict(employee_id=second, completed=False),
        ],
    )
    assert client.post(path, json=training).status_code == 201
    summary = client.get(path).json()
    assert summary["mix"] == {"phishing": 50, "training": 50}
    assert summary["risk"]["score"] == 50
    assert summary["risk"]["measured"] == 2
    assert summary["rankings"]["phishing"]["users"][0]["id"] == first
    assert summary["rankings"]["training"]["users"][0]["id"] == first
    schedule = dict(
        kind="schedule",
        title="Next year",
        date="2027-12-01",
        responsible="Security",
        tasks=[
            dict(
                title="Define theme",
                responsible="Owner",
                due_date="2027-11-01",
                subtasks=[dict(title="Create template", status="in_progress")],
            )
        ],
    )
    activity = client.post(path, json=schedule)
    assert activity.status_code == 201
    assert client.get(path + "?year=2026").json()["total"] == 2
    future = client.get(path + "?year=2027").json()
    assert future["total"] == 0 and len(future["records"]) == 1
    assert future["records"][0]["tasks"][0]["subtasks"][0]["title"] == "Create template"
    assert future["years"] == [2027, 2026]
    assert client.get(path + "?year=10000").status_code == 422
    update = {**schedule, "revision": 0, "title": "Updated schedule"}
    assert client.put(path + f"/{activity.json()['id']}", json=update).status_code == 200
    assert client.put(path + f"/{activity.json()['id']}", json=update).status_code == 409
    with Session(engine) as session:
        other = Organization(name="Other", slug="campaign-other")
        session.add(other)
        session.flush()
        department = Department(organization_id=other.id, name="Other department")
        session.add(department)
        session.flush()
        foreign = Employee(
            organization_id=other.id,
            department_id=department.id,
            name="Other",
            email="foreign@example.test",
        )
        session.add(foreign)
        session.commit()
        other_id, foreign_id = other.id, foreign.id
    wrong = f"/api/v1/organizations/{other_id}/awareness/campaigns"
    assert client.get(wrong).status_code == 404
    assert client.post(wrong, json=training).status_code == 404
    assert (
        client.put(
            wrong + f"/{activity.json()['id']}", json={**schedule, "revision": 1}
        ).status_code
        == 404
    )
    assert (
        client.post(
            path, json={**training, "participants": [dict(employee_id=foreign_id, completed=True)]}
        ).status_code
        == 422
    )
    # Broader areas remain paused even though campaign routes are active.
    assert client.get(f"/api/v1/organizations/{org}/program-records").status_code == 404


def test_requested_demo_campaigns_are_random_valid_atomic_and_preserve_edits(
    auth_client, monkeypatch
):
    from app.demo import seed_campaign_examples, seed_demo
    from app.modules.awareness.records import ProgramRecord, metrics

    client, engine = auth_client
    with Session(engine) as session:
        with pytest.raises(RuntimeError, match="Explicit"):
            seed_campaign_examples(session)
    monkeypatch.setenv("SAPO_DEMO", "true")
    with Session(engine) as session, session.begin():
        seed_demo(session, "Synthetic-demo-password-123!")
        assert seed_campaign_examples(session) == 5
        rows = session.scalars(select(ProgramRecord).order_by(ProgramRecord.id)).all()
        assert {r.title for r in rows} == {
            "Mensagem do Teams",
            "Acesso na Rússia",
            "Credenciais de acesso",
            "QR Codes",
            "Escaneie esse QR Code",
        }
        assert len([r for r in rows if r.kind == "phishing"]) == 3
        assert len([r for r in rows if r.kind == "training"]) == 2
        for record in rows:
            assert len(record.data["participants"]) == 3
            assert record.data["status"] == "completed"
            assert record.data["date"] < record.data["completed_date"]
            assert "fictícios" in record.data["evidence"]
            for participant in record.data["participants"]:
                assert participant["employee_name"].startswith("Pessoa fictícia")
                if record.kind == "phishing":
                    assert participant["sent"] is True
                    assert not participant["data_submitted"] or participant["clicked"]
                    assert participant["completed"] is None
                else:
                    assert isinstance(participant["completed"], bool)
                    assert participant["sent"] is None
            assert metrics(record.data)["participants"] == 3
        # Marker remains stable when titles, status or results are edited.
        record = rows[0]
        record.title = "Edited by demo administrator"
        record.data = {
            **record.data,
            "status": "archived",
            "evidence": "Edited fictitious evidence",
        }
        record_id = record.id
    with Session(engine) as session, session.begin():
        assert seed_campaign_examples(session) == 0
        assert session.scalar(select(func.count(ProgramRecord.id))) == 5
        edited = session.get(ProgramRecord, record_id)
        assert edited.title == "Edited by demo administrator"
        assert edited.data["status"] == "archived"
        assert edited.data["evidence"] == "Edited fictitious evidence"
    # A separately initialized real installation cannot receive fixtures.
    with Session(engine) as session, session.begin():
        installation = session.get(Installation, 1)
        session.get(Organization, installation.organization_id).slug = "real-installation"
    with Session(engine) as session:
        with pytest.raises(RuntimeError, match="Dedicated"):
            seed_campaign_examples(session)
        assert session.scalar(select(func.count(ProgramRecord.id))) == 5
