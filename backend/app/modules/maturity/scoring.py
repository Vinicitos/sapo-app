"""Generic weighted mean; illustrative policy, not the workbook's final methodology."""

from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class ScoredAnswer:
    score: Decimal
    weight: Decimal = Decimal("1")


def weighted_mean(answers: list[ScoredAnswer]) -> Decimal | None:
    if not answers:
        return None
    if any(not a.score.is_finite() or not a.weight.is_finite() or a.weight <= 0 for a in answers):
        raise ValueError("Scores must be finite and weights finite and positive")
    return sum((a.score * a.weight for a in answers), Decimal(0)) / sum(
        (a.weight for a in answers), Decimal(0)
    )
