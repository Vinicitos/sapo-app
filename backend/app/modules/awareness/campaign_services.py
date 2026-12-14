"""Versioned local indicators. Missing observations never imply success."""

from app.modules.awareness.records import delivered


def risk_level(score):
    if score is None:
        return None
    return "low" if score < 30 else "medium" if score < 60 else "high"


def summarize(records, people):
    campaigns = sorted(
        [r for r in records if r["kind"] in {"phishing", "training"} and r["status"] != "archived"],
        key=lambda r: (r["date"], r["id"]),
    )
    observed = [r for r in campaigns if r["status"] in {"completed", "in_progress"}]

    def metric(rows, key):
        values = [
            p[key]
            for p in rows
            if p.get(key) is not None and (key == "completed" or delivered(p))
        ]
        return {
            "count": sum(values),
            "measured": len(values),
            "rate": 100 * sum(values) / len(values) if values else None,
        }

    def indicators(rows):
        return {key: metric(rows, key) for key in ["opened", "clicked", "reported", "completed"]}

    all_rows = [p for r in observed for p in r["participants"]]
    person_scores = []
    for person in people:
        rows = [p for p in all_rows if p["employee_id"] == person["id"]]
        values = indicators(rows)
        rates = [values[k]["rate"] for k in ["clicked", "reported", "completed"]]
        score = (
            (rates[0] + 100 - rates[1] + 100 - rates[2]) / 3
            if all(r is not None for r in rates)
            else None
        )
        person_scores.append(
            {
                **person,
                "score": score,
                "risk_level": risk_level(score),
                "indicators": values,
                "coverage": sum(r is not None for r in rates),
            }
        )
    scored = [p for p in person_scores if p["score"] is not None]
    departments = []
    for name in sorted({p["department"] for p in person_scores}):
        members = [p for p in person_scores if p["department"] == name]
        measured = [p for p in members if p["score"] is not None]
        score = sum(p["score"] for p in measured) / len(measured) if measured else None
        departments.append({
            "name": name, "total": len(members), "measured": len(measured),
            "score": score, "risk_level": risk_level(score),
        })
    company_score = sum(p["score"] for p in scored) / len(scored) if scored else None
    rankings = {}
    for kind in ["phishing", "training"]:
        rows = [p for r in observed if r["kind"] == kind for p in r["participants"]]
        grouped = {"users": {}, "departments": {}}
        for row in rows:
            for group, key, label in [
                ("users", row["employee_id"], row["employee_name"]),
                ("departments", row["department_id"], row["department_name"]),
            ]:
                grouped[group].setdefault(key, {"id": key, "name": label, "rows": []})[
                    "rows"
                ].append(row)
        rankings[kind] = {}
        for group, buckets in grouped.items():
            ranked = []
            for bucket in buckets.values():
                values = indicators(bucket["rows"])
                rate = (
                    values["completed"]["rate"]
                    if kind == "training"
                    else (
                        (100 - values["clicked"]["rate"] + values["reported"]["rate"]) / 2
                        if values["clicked"]["rate"] is not None
                        and values["reported"]["rate"] is not None
                        else None
                    )
                )
                ranked.append(
                    {
                        "id": bucket["id"],
                        "name": bucket["name"],
                        "rate": rate,
                        "observations": len(bucket["rows"]),
                        "indicators": values,
                    }
                )
            rankings[kind][group] = sorted(
                ranked,
                key=lambda row: (row["rate"] is None, -(row["rate"] or 0), row["name"], row["id"]),
            )
    return {
        "campaigns": campaigns,
        "total": len(campaigns),
        "mix": {
            kind: 100 * sum(c["kind"] == kind for c in campaigns) / len(campaigns)
            if campaigns
            else None
            for kind in ["phishing", "training"]
        },
        "indicators": indicators(all_rows),
        "users": person_scores,
        "departments": departments,
        "rankings": rankings,
        "risk": {
            "version": "sapo-operational-risk-v1",
            "classification_version": "sapo-operational-risk-bands-v1",
            "score": company_score,
            "risk_level": risk_level(company_score),
            "measured": len(scored),
            "total": len(people),
        },
    }
