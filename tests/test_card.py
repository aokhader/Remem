"""Card times: old frames (Memories) get "N days ago" and a date on the clock (tasks.md item 9)."""

from datetime import datetime

import pytest

from remem.answer import card
from remem.answer.card import format_ago, format_clock, format_range

TZ = card._tz()  # None without tzdata (native Windows): naive datetimes then mean local time


def _ts(*args: int) -> float:
    return datetime(*args, tzinfo=TZ).timestamp()


class _Dec3(datetime):
    @classmethod
    def now(cls, tz=None):  # type: ignore[override]
        return datetime(2026, 12, 3, 15, 0, tzinfo=tz)


@pytest.fixture(autouse=True)
def _today_is_dec3(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(card, "datetime", _Dec3)


@pytest.mark.parametrize(("seconds", "text"), [
    (59, "just now"),
    (59 * 60, "59 min ago"),
    (23 * 3600 + 59 * 60, "23 h 59 min ago"),
    (24 * 3600, "1 day ago"),
    (8771 * 3600, "365 days ago"),
])
def test_format_ago(seconds: float, text: str) -> None:
    assert format_ago(seconds) == text


def test_format_clock_dates_other_days() -> None:
    assert format_clock(_ts(2026, 12, 3, 14, 41)) == "2:41 PM"
    assert format_clock(_ts(2026, 12, 2, 6, 46)) == "Dec 2, 6:46 AM"
    assert format_clock(_ts(2025, 12, 3, 6, 46)) == "Dec 3, 2025, 6:46 AM"


def test_format_range() -> None:
    assert format_range(_ts(2026, 12, 3, 14, 47), _ts(2026, 12, 3, 14, 49)) == "2:47–2:49 PM"
    assert format_range(_ts(2026, 12, 3, 11, 58), _ts(2026, 12, 3, 12, 3)) == "11:58 AM–12:03 PM"
    assert format_range(_ts(2026, 12, 2, 14, 47), _ts(2026, 12, 2, 14, 49)) == "Dec 2, 2:47–2:49 PM"
