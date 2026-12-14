import csv
import io

import pytest

from app.modules.awareness.campaign_csv import HEADERS, METADATA, preview_campaign
from app.modules.awareness.records import PHISHING_EVENTS
from app.modules.maturity.phase import enabled_route

PEOPLE = [dict(id=7, email="ana@example.test", name="Ana", department="IT")]


def sheet(kind="training", language=0, delimiter=";", participants=None, **fields):
    metadata = dict(title="December campaign", date="08/12/2026", end_date="",
                    responsible="Ana", status="Concluída" if language == 0 else "Done",
                    completed_date="", theme="Credentials", evidence='Line one\nLine two; "quoted"')
    metadata.update(fields)
    events = list(PHISHING_EVENTS) if kind == "phishing" else ["completed"]
    rows = [["SAPO", kind, "1"], ["Campo", "Valor", "Orientações"]]
    rows += [[labels[language], metadata[key], ""] for key, labels in METADATA.items()]
    rows += [[], ["Participantes e medições"], [HEADERS[k][language] for k in ["email", "name", "department", *events]]]
    rows += participants if participants is not None else [["ANA@example.test", "Untrusted name", "Other department", *([""] * len(events))]]
    output = io.StringIO(newline="")
    csv.writer(output, delimiter=delimiter).writerows(rows)
    return "\ufeff" + output.getvalue()


@pytest.mark.parametrize("language,delimiter", [(0, ";"), (1, ",")])
def test_training_preview_resolves_company_people_and_keeps_missing_results(language, delimiter):
    result = preview_campaign(sheet(language=language, delimiter=delimiter), "training", PEOPLE)
    assert result["valid"]
    assert result["data"]["date"] == "2026-12-08"
    assert result["data"]["status"] == "completed"
    assert result["data"]["evidence"] == 'Line one\nLine two; "quoted"'
    assert result["data"]["participants"][0]["employee_id"] == 7
    assert result["data"]["participants"][0]["completed"] is None
    assert result["participants"][0]["name"] == "Ana"
    assert result["participants"][0]["department"] == "IT"


@pytest.mark.parametrize("value,expected", [("Concluiu", True), ("Não concluiu", False),
                                           ("Not completed", False), ("Sem medição", None)])
def test_training_completion_values(value, expected):
    text = sheet(participants=[["ana@example.test", "Ana", "IT", value]])
    result = preview_campaign(text, "training", PEOPLE)
    assert result["valid"]
    assert result["data"]["participants"][0]["completed"] is expected


def test_phishing_events_and_dates_are_validated_without_inventing_measurements():
    values = ["Sim", "", "Não", "Sim", "Não", "", "", "Sim", "Sim", "Não"]
    text = sheet("phishing", participants=[["ana@example.test", "Ana", "IT", *values]])
    result = preview_campaign(text, "phishing", PEOPLE)
    assert result["valid"]
    assert result["data"]["participants"][0]["qr_scanned"] is True
    assert result["data"]["participants"][0]["opened"] is None
    invalid = sheet("phishing", participants=[["ana@example.test", "Ana", "IT", "Não", *values[1:]]])
    assert any(e["code"] == "record_events_invalid" for e in preview_campaign(invalid, "phishing", PEOPLE)["errors"])
    assert not preview_campaign(sheet(end_date="2026-01-01"), "training", PEOPLE)["valid"]
    assert not preview_campaign(sheet(date="31/02/2026"), "training", PEOPLE)["valid"]


def test_rejects_unknown_people_duplicates_invalid_values_and_wrong_campaign_type():
    for row, code in [
        (["other-company@example.test", "Other", "IT", "Sim"], "campaign_sheet_person"),
        (["ana@example.test", "Ana", "IT", "Talvez"], "campaign_sheet_value"),
    ]:
        result = preview_campaign(sheet(participants=[row]), "training", PEOPLE)
        assert not result["valid"] and result["data"] is None
        assert any(e["code"] == code for e in result["errors"])
    repeated = [["ana@example.test", "Ana", "IT", "Sim"]] * 2
    assert any(e["code"] == "campaign_sheet_duplicate" for e in preview_campaign(sheet(participants=repeated), "training", PEOPLE)["errors"])
    assert not preview_campaign(sheet("training"), "phishing", PEOPLE)["valid"]
    assert not preview_campaign(sheet().replace("Concluiu", "Clicked"), "training", PEOPLE)["valid"]


def test_template_limits_formula_safety_and_scoped_route():
    assert preview_campaign(sheet(title="'=Literal text"), "training", PEOPLE)["data"]["title"] == "=Literal text"
    assert not preview_campaign("x" * 1_048_577, "training", PEOPLE)["valid"]
    assert not preview_campaign('"SAPO;training;1', "training", PEOPLE)["valid"]
    rows = [["unknown@example.test", "", "", ""]] * 1001
    assert any(e["code"] == "campaign_sheet_limit" for e in preview_campaign(sheet(participants=rows), "training", PEOPLE)["errors"])
    assert enabled_route("/api/v1/organizations/7/awareness/campaigns/preview", "POST")
    assert not enabled_route("/api/v1/organizations/7/awareness/campaigns/preview", "GET")


def test_preview_endpoint_enforces_session_company_and_write_header():
    from fastapi.testclient import TestClient

    from app.core.access import current_identity
    from app.main import app

    path = "/api/v1/organizations/7/awareness/campaigns/preview"
    body = dict(kind="training", content=sheet())
    with TestClient(app) as client:
        assert client.post(path, json=body, headers={"X-SAPO-Request": "1"}).status_code == 401
        app.dependency_overrides[current_identity] = lambda: {"organization_id": 8}
        try:
            assert client.post(path, json=body, headers={"X-SAPO-Request": "1"}).status_code == 404
            assert client.post(path, json=body).status_code == 403
        finally:
            app.dependency_overrides.clear()
