"""_verdicts(): a finished verifier with no verdicts gives {} (none band); no verifier or a timeout gives None (z-only)."""

import os
import threading

os.environ.setdefault("REMEM_INDEX", "stub")

import pytest

from remem import config
from remem.answer import pipeline
from remem.contracts import SearchHit
from remem.index import decide


def _hit(fid: int) -> SearchHit:
    return SearchHit(frame_id=fid, ts=float(fid), score=0.3, z=6, path=f"frames/{fid:06d}.jpg",
                     visit_start=fid, visit_end=fid, n_frames=1)


HITS = [_hit(2), _hit(1)]


class _Verifier:
    """Finishes with no verdict for any frame (e.g. every JSON reply failed to parse)."""

    name = "fake"

    def __init__(self, gate: threading.Event | None = None) -> None:
        self.gate = gate

    def verify_many(self, frame_paths: list[str], obj: str) -> list[None]:
        if self.gate:
            self.gate.wait(5)
        return [None] * len(frame_paths)


@pytest.fixture(autouse=True)
def _thresholds(monkeypatch: pytest.MonkeyPatch) -> None:
    for key, value in {"Z_MIN": 3, "Z_ACT": 5, "VERIFY_N": 5}.items():
        monkeypatch.setattr(config, key, value)


def test_finished_without_verdicts_stays_empty(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(pipeline, "get_verifier", _Verifier)
    verdicts = pipeline._verdicts(HITS, "keys", {})
    assert verdicts == {}
    assert decide(HITS, verdicts).band == "none"  # was "act": {} had become None, i.e. z-only


def test_timeout_gives_none(monkeypatch: pytest.MonkeyPatch) -> None:
    gate = threading.Event()
    monkeypatch.setattr(pipeline, "get_verifier", lambda: _Verifier(gate))
    monkeypatch.setattr(config, "VERIFY_TIMEOUT_S", 0.05)
    try:
        assert pipeline._verdicts(HITS, "keys", {}) is None
    finally:
        gate.set()  # free the single verify thread for later calls


def test_none_backend_gives_none() -> None:
    assert pipeline._verdicts(HITS, "keys", {}) is None
