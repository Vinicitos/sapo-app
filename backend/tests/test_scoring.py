from decimal import Decimal

import pytest

from app.modules.maturity.scoring import ScoredAnswer, weighted_mean


def test_weighted_result_and_missing_data():
    assert weighted_mean([]) is None
    assert weighted_mean([ScoredAnswer(Decimal(0)), ScoredAnswer(Decimal(4), Decimal(3))]) == 3


@pytest.mark.parametrize("weight", ["0", "-1", "NaN", "Infinity"])
def test_invalid_weight(weight):
    with pytest.raises(ValueError):
        weighted_mean([ScoredAnswer(Decimal(1), Decimal(weight))])
