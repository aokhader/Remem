"""GET /status reports the z cutoffs the running server uses."""

import os
import threading

os.environ.setdefault("REMEM_INDEX", "stub")

from remem import capture, config
from remem.capture import store


def test_status_reports_cutoffs_in_use(tmp_path, monkeypatch) -> None:
    monkeypatch.setattr(config, "DATA_DIR", tmp_path)
    monkeypatch.setattr(store, "_local", threading.local())  # own DB connection, not another test's cached one
    monkeypatch.setattr(config, "Z_MIN", 4.25)
    monkeypatch.setattr(config, "Z_ACT", 6.5)
    status = capture.status()
    assert (status.z_min, status.z_act) == (4.25, 6.5)
