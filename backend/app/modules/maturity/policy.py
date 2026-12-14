"""Review candidate derived from answer lists; not a published maturity policy."""

from decimal import Decimal

POLICY_VERSION = "source-review-v1"
LEVELS = {"Não": 0, "Parcial": 1, "Mediano": 2, "Majoritariamente": 3, "Completo": 4}
BINARY = {"Não": 0, "Sim": 1}
# Review proposal: preserve source thresholds where coherent, remove overlaps,
# and use actual catalog maxima. These bands are not a published policy.
DRAFT_BANDS = {
    "Governança": (8, 17, 25, 31, 32),
    "Pessoas e Cultura": (7, 14, 20, 22, 23),
    "Gestão Técnica": (10, 20, 30, 34, 35),
    "Métricas e Indicadores": (7, 14, 20, 27, 28),
}
BAND_CODES = ("incomplete", "partial", "median", "majority", "complete")


def proposed_band(domain, numerator):
    limits = DRAFT_BANDS.get(domain)
    if limits is None or type(numerator) is not int or not 0 <= numerator <= limits[-1]:
        raise ValueError("Unknown domain or invalid raw score")
    return next(code for code, upper in zip(BAND_CODES, limits, strict=True) if numerator <= upper)


def review_calculation(domains):
    """Explicit arithmetic for methodology review only. Missing answers prevent a score.

    Main questions contribute 0..4; binary questions 0..1, matching source lists.
    The denominator is the sum of actual maxima, avoiding hardcoded group divisors.
    No band or overall aggregation is approved. Runtime diagnostics do not expose this score.
    """
    result = []
    for domain in domains:
        numerator = maximum = answered = 0
        for question in domain["questions"]:
            options = question["response_options"]
            mapping = (
                LEVELS
                if options == list(LEVELS)
                else BINARY
                if set(options) == set(BINARY)
                else None
            )
            if mapping is None:
                raise ValueError("Unsupported answer scale")
            maximum += max(mapping.values())
            value = question.get("value")
            if value is not None:
                if value not in mapping:
                    raise ValueError("Invalid answer")
                numerator += mapping[value]
                answered += 1
        total = len(domain["questions"])
        result.append(
            {
                "domain": domain["name"],
                "policy_version": POLICY_VERSION,
                "status": "draft_pending_approval",
                "numerator": numerator,
                "maximum": maximum,
                "answered": answered,
                "total": total,
                "score": Decimal(numerator) * 5 / maximum
                if maximum and answered == total
                else None,
                "band": None,
                "proposed_band": proposed_band(domain["name"], numerator)
                if maximum and answered == total and domain["name"] in DRAFT_BANDS
                else None,
            }
        )
    return result


def qualitative_diagnosis(assessment):
    """Describe saved answers without equating completion or coverage to maturity."""
    domains = []
    for domain in assessment["domains"]:
        items = []
        counts = {"unanswered": 0, "review": 0, "reported_complete": 0}
        for question in domain["questions"]:
            value = question["value"]
            state = (
                "unanswered"
                if value is None
                else "reported_complete"
                if value in {"Sim", "Completo"}
                else "review"
            )
            counts[state] += 1
            items.append({**question, "state": state})
        domains.append(
            {"id": domain["id"], "name": domain["name"], "counts": counts, "questions": items}
        )
    return {
        "assessment_id": assessment["id"],
        "assessment_revision": assessment["revision"],
        "status": assessment["status"],
        "framework_version": assessment["framework"].version,
        "policy_version": "answer-review-v1",
        "scoring_status": assessment.get("scoring_status", "pending_methodology_review"),
        "domains": domains,
    }
