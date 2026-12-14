from datetime import datetime, timedelta, timezone

import pytest

from app.core.types import UTCDateTime


def test_datetime_normalizes_offsets_and_preserves_utc_on_read():
    kind = UTCDateTime()
    value = datetime(2026, 10, 18, 9, 0, tzinfo=timezone(timedelta(hours=-3)))
    stored = kind.process_bind_param(value, None)
    assert stored == datetime(2026, 10, 18, 12, 0)
    assert kind.process_result_value(stored, None) == value.astimezone(timezone.utc)
    assert kind.process_bind_param(None, None) is None
    with pytest.raises(ValueError, match="timezone"):
        kind.process_bind_param(datetime(2026, 10, 18), None)
