import pytest
from pydantic import ValidationError

from app.modules.awareness.campaign_services import risk_level, summarize
from app.modules.awareness.records import RecordWrite, metrics


def row(person, clicked=None, reported=None, completed=None):
    return dict(
        employee_id=person,
        employee_name=f"Person {person}",
        department_id=7,
        department_name="Original department",
        sent=True if completed is None else None,
        clicked=clicked,
        reported=reported,
        completed=completed,
    )


def record(kind, participants, status="completed", id=1):
    return dict(id=id, kind=kind, participants=participants, status=status, date="2026-12-01")


def test_missing_measurements_are_not_success_and_campaign_mix_excludes_archives():
    people = [dict(id=1, name="Person 1", department="Current department")]
    records = [
        record("phishing", [row(1)], id=1),
        record("training", [row(1, completed=False)], id=2),
        record("phishing", [row(1, clicked=False, reported=True)], "archived", id=3),
    ]
    result = summarize(records, people)
    assert result["total"] == 2
    assert result["mix"] == {"phishing": 50, "training": 50}
    assert result["risk"]["score"] is None
    assert result["users"][0]["coverage"] == 1
    assert result["indicators"]["clicked"] == dict(count=0, measured=0, rate=None)
    assert result["indicators"]["completed"] == dict(count=0, measured=1, rate=0)
    assert result["rankings"]["phishing"]["users"][0]["rate"] is None
    assert result["users"][0]["risk_level"] is None
    assert result["departments"][0]["risk_level"] is None


@pytest.mark.parametrize("score,level", [
    (None, None), (0, "low"), (29.999, "low"), (30, "medium"),
    (59.999, "medium"), (60, "high"), (100, "high"),
])
def test_risk_band_boundaries(score, level):
    assert risk_level(score) == level


def test_department_risk_averages_people_not_observations_and_uses_current_department():
    people = [dict(id=i, name=f"Person {i}", department="Current department") for i in [1, 2, 3]]
    records = [
        record("phishing", [row(1, clicked=False, reported=True),
                            row(2, clicked=True, reported=False)]),
        record("phishing", [row(2, clicked=True, reported=False)], id=2),
        record("training", [row(1, completed=True), row(2, completed=False)], id=3),
    ]
    result = summarize(records, people)
    assert result["departments"] == [dict(name="Current department", total=3, measured=2,
                                          score=50, risk_level="medium")]
    assert [p["risk_level"] for p in result["users"]] == ["low", "high", None]
    assert result["risk"]["risk_level"] == "medium"
    assert result["risk"]["classification_version"] == "sapo-operational-risk-bands-v1"


def test_risk_uses_measured_observations_then_equal_person_average_and_department_snapshots():
    people = [dict(id=i, name=f"Person {i}", department="Renamed department") for i in [1, 2, 3]]
    records = [
        record(
            "phishing", [row(1, clicked=True, reported=False), row(2, clicked=False, reported=True)]
        ),
        record("phishing", [row(1, clicked=False, reported=True)], id=2),
        record("training", [row(1, completed=False), row(2, completed=True)], id=3),
        record("phishing", [row(1, clicked=True, reported=False)], "planned", id=4),
    ]
    result = summarize(records, people)
    assert result["users"][0]["score"] == pytest.approx(200 / 3)
    assert result["users"][1]["score"] == 0
    assert result["users"][2]["score"] is None
    assert result["risk"]["score"] == pytest.approx(100 / 3)
    assert result["risk"]["measured"] == 2 and result["risk"]["total"] == 3
    assert result["indicators"]["clicked"]["rate"] == pytest.approx(100 / 3)
    rank = result["rankings"]["phishing"]["departments"][0]
    assert rank["id"] == 7 and rank["name"] == "Original department"
    assert rank["rate"] == pytest.approx(200 / 3)
    assert rank["observations"] == 3


def test_open_events_need_delivery_but_clicks_do_not_imply_pixel_open():
    payload = dict(kind="phishing", title="December", date="2026-12-01")
    with pytest.raises(ValidationError):
        RecordWrite(**payload, participants=[dict(employee_id=1, opened=True)])
    valid = RecordWrite(**payload, participants=[dict(employee_id=1, sent=True, clicked=True)])
    result = metrics(valid.model_dump(mode="json"))
    assert result["clicked"]["rate"] == 100
    assert result["opened"] == dict(count=0, measured=0, rate=None)
    with pytest.raises(ValidationError):
        RecordWrite(
            kind="training",
            title="Training",
            date="2026-12-01",
            participants=[dict(employee_id=1, sent=True, opened=False)],
        )


def test_expanded_phishing_events_keep_delivery_and_missing_results_explicit():
    payload = dict(kind="phishing", title="QR campaign", date="2026-12-01")
    valid = RecordWrite(**payload, participants=[
        dict(employee_id=1, delivered=True, qr_scanned=True, data_submitted=True,
             replied=True, attachment_opened=True, macro_enabled=True, bounced=False),
        dict(employee_id=2, delivered=False, bounced=True),
        dict(employee_id=3),
    ])
    result = metrics(valid.model_dump(mode="json"))
    assert result["participants"] == 3
    assert result["delivered"] == dict(count=1, measured=2, rate=50)
    assert result["bounced"] == dict(count=1, measured=2, rate=50)
    assert result["qr_scanned"] == dict(count=1, measured=1, rate=100)
    assert result["opened"]["rate"] is None
    # Existing delivery records retain the same interpretation.
    assert metrics(dict(participants=[dict(sent=True)]))["delivered"]["count"] == 1
    for events in [dict(delivered=True, bounced=True), dict(replied=True),
                   dict(delivered=True, macro_enabled=True),
                   dict(delivered=False, qr_scanned=True)]:
        with pytest.raises(ValidationError):
            RecordWrite(**payload, participants=[dict(employee_id=1, **events)])
    for key in ["delivered", "qr_scanned", "replied", "attachment_opened", "macro_enabled", "bounced"]:
        with pytest.raises(ValidationError):
            RecordWrite(kind="training", title="Training", date="2026-12-01",
                        participants=[dict(employee_id=1, **{key: False})])


def test_schedule_has_bounded_tasks_and_subtasks_and_other_kinds_reject_them():
    tasks = [
        dict(
            title="Define theme",
            responsible="Owner",
            due_date="2026-11-01",
            subtasks=[dict(title="Review audience", status="completed")],
        )
    ]
    data = RecordWrite(
        kind="schedule",
        title="December phishing",
        date="2026-12-01",
        responsible="Security",
        tasks=tasks,
    )
    assert data.tasks[0].subtasks[0].status == "completed"
    with pytest.raises(ValidationError):
        RecordWrite(kind="phishing", title="December", date="2026-12-01", tasks=tasks)
    with pytest.raises(ValidationError):
        RecordWrite(
            kind="schedule",
            title="December",
            date="2026-12-01",
            responsible="Security",
            tasks=[dict(title="Task", subtasks=[dict(title="s")] * 51)],
        )
