import json
from copy import deepcopy
from decimal import Decimal
from pathlib import Path

import pytest

from app.modules.maturity.policy import proposed_band, review_calculation


def catalog():
    return json.loads(Path("app/modules/maturity/catalog.json").read_text(encoding="utf-8"))[
        "domains"
    ]


def test_review_maxima_are_reproducible_and_missing_is_not_zero():
    domains = catalog()
    empty = review_calculation(domains)
    assert [d["maximum"] for d in empty] == [32, 23, 35, 28]
    assert all(d["score"] is None for d in empty)
    for domain in domains:
        for question in domain["questions"]:
            question["value"] = "Sim" if "Sim" in question["response_options"] else "Completo"
    complete = review_calculation(domains)
    assert all(d["score"] == Decimal(5) and d["band"] is None for d in complete)
    assert all(d["status"] == "draft_pending_approval" for d in complete)
    partial = deepcopy(domains)
    partial[0]["questions"][0]["value"] = None
    assert review_calculation(partial)[0]["score"] is None
    for domain in domains:
        for question in domain["questions"]:
            question["value"] = "Não"
    assert all(d["score"] == 0 for d in review_calculation(domains))


def test_review_rejects_unknown_scale_or_answer():
    domains = catalog()
    domains[0]["questions"][0]["value"] = "N/A"
    with pytest.raises(ValueError):
        review_calculation(domains)
    domains[0]["questions"][0]["response_options"] = ["N/A"]
    with pytest.raises(ValueError):
        review_calculation(domains)


@pytest.mark.parametrize(
    "domain,cases",
    [
        (
            "Governança",
            [
                (8, "incomplete"),
                (9, "partial"),
                (17, "partial"),
                (18, "median"),
                (25, "median"),
                (26, "majority"),
                (31, "majority"),
                (32, "complete"),
            ],
        ),
        (
            "Pessoas e Cultura",
            [
                (7, "incomplete"),
                (8, "partial"),
                (14, "partial"),
                (15, "median"),
                (20, "median"),
                (21, "majority"),
                (22, "majority"),
                (23, "complete"),
            ],
        ),
        (
            "Gestão Técnica",
            [
                (10, "incomplete"),
                (11, "partial"),
                (20, "partial"),
                (21, "median"),
                (30, "median"),
                (31, "majority"),
                (34, "majority"),
                (35, "complete"),
            ],
        ),
        (
            "Métricas e Indicadores",
            [
                (7, "incomplete"),
                (8, "partial"),
                (14, "partial"),
                (15, "median"),
                (20, "median"),
                (21, "majority"),
                (26, "majority"),
                (27, "majority"),
                (28, "complete"),
            ],
        ),
    ],
)
def test_proposed_boundaries_cover_conflicts_and_never_regress(domain, cases):
    for raw, expected in cases:
        assert proposed_band(domain, raw) == expected
    order = {
        name: i
        for i, name in enumerate(["incomplete", "partial", "median", "majority", "complete"])
    }
    ranks = [order[proposed_band(domain, raw)] for raw in range(cases[-1][0] + 1)]
    assert ranks == sorted(ranks)
    with pytest.raises(ValueError):
        proposed_band(domain, cases[-1][0] + 1)
    with pytest.raises(ValueError):
        proposed_band(domain, -1)
