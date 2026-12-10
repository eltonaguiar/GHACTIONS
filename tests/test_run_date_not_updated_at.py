"""A workflow's "last run at" must be when it RAN, not when GitHub last touched its metadata.

2026-12-10: `refresh_meta.py` stored `updated_at` as `last_completed_run.at`. battle_test run 27452766767 executed
2026-06-13T01:39:52Z but carried updated_at 2026-12-06T05:44:57Z, so a six-month-old, retired workflow read as "ran last
week" and sat in PROVISIONAL_GREEN. `reconcile_latest_runs.py` had the same line.

The selection order is the whole fix, so the test asserts the order in both files: run_started_at (when the job began),
then created_at (when the run was queued), and only then updated_at.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _at_line(relpath: str) -> str:
    for line in (ROOT / relpath).read_text(encoding="utf-8").splitlines():
        if '"at":' in line:
            return line
    raise AssertionError("no last_completed_run at line found in " + relpath)


def test_run_date_prefers_run_started_at():
    line = _at_line("tools/refresh_meta.py")
    assert "run_started_at" in line, line
    assert line.index("run_started_at") < line.index("updated_at"), line


def test_run_date_falls_back_to_created_at_before_updated_at():
    line = _at_line("tools/refresh_meta.py")
    assert line.index("created_at") < line.index("updated_at"), line


def test_reconcile_tool_agrees():
    line = _at_line("tools/reconcile_latest_runs.py")
    assert "run_started_at" in line, line
    assert line.index("run_started_at") < line.index("updated_at"), line
