"""Tests for tools/add_quadrants.py (PR #9 review fixes 2, 3 and 8).

Imported by path so the suite runs read-only against the tool module
without needing the corpus or a tracker DB on disk.
"""
import importlib.util
import sys
from pathlib import Path

import pytest

TOOL = Path(__file__).resolve().parent.parent / "tools" / "add_quadrants.py"
_spec = importlib.util.spec_from_file_location("add_quadrants", TOOL)
aq = importlib.util.module_from_spec(_spec)
sys.modules[_spec.name] = aq
_spec.loader.exec_module(aq)


def flags_of(text):
    return aq.static_flags(text, "workflow.yml")


def flag_names(text):
    return [f["flag"] for f in flags_of(text)]


# ---------------------------------------------------------------- sample floor
def test_sample_floor_below_five_is_unknown():
    q, reason = aq.quadrant(0.0, 4, 22)
    assert q == "Q?"
    assert "n=4" in reason
    q, _ = aq.quadrant(50.0, 1, 22)
    assert q == "Q?"
    q, reason = aq.quadrant(None, None, 22)
    assert q == "Q?"


def test_sample_floor_at_five_is_measured():
    q, _ = aq.quadrant(0.0, 5, 22)
    assert q == "Q4"


# ------------------------------------------------------- php52-gate threshold
def test_php52_gate_case_threshold_22_vs_12():
    # php52-gate: tracker runs=12, failure 0%. The picked-cohort threshold
    # was 12 (max of 3 picked values) -> wrongly Q2. The all-tracker-paths
    # p75 is 22 -> correctly Q4.
    q_all, _ = aq.quadrant(0.0, 12, 22)
    q_picked, _ = aq.quadrant(0.0, 12, 12)
    assert q_all == "Q4"
    assert q_picked == "Q2"


def test_quadrant_high_failure_branches():
    assert aq.quadrant(50.0, 100, 22)[0] == "Q1"
    assert aq.quadrant(50.0, 6, 22)[0] == "Q3"


def test_high_runs_threshold_uses_given_universe():
    # The cohort handed in is the universe; with the full tracker universe
    # (values >=5, 75th percentile) the threshold is 22, not the picked max.
    universe = [5, 6, 8, 12, 15, 18, 20, 22, 25, 30, 40]
    assert aq.high_runs_threshold(universe) == 25
    # Degenerate picked subset of 3 values would give its max (12) --
    # exactly the bug fix 2 removes by feeding the all-paths universe in.
    assert aq.high_runs_threshold([8, 6, 12]) == 12


# ------------------------------------------------------------ static_flags FPs
def test_force_with_lease_comment_is_not_p0():
    text = (
        "jobs:\n"
        "  j:\n"
        "    timeout-minutes: 5\n"
        "    steps:\n"
        "      - name: x\n"
        "        run: |\n"
        "          # git push origin main --force-with-lease\n"
        "          echo done\n"
    )
    assert "P0" not in flag_names(text)


def test_force_with_lease_bare_is_not_p0_but_force_is():
    lease = "timeout-minutes: 5\nrun: git push origin main --force-with-lease\n"
    assert "P0" not in flag_names(lease)
    force = "timeout-minutes: 5\nrun: git push origin main --force\n"
    assert "P0" in flag_names(force)


def test_echo_curl_k_is_not_p0():
    text = 'timeout-minutes: 5\nrun: echo "curl -k https://example.invalid"\n'
    assert "P0" not in flag_names(text)
    real = "timeout-minutes: 5\nrun: curl -k https://example.invalid\n"
    assert "P0" in flag_names(real)


def test_commented_ssl_and_curl_are_not_p0():
    text = (
        "timeout-minutes: 5\n"
        "# set ssl:verify-certificate no (example)\n"
        "# curl -k https://example.invalid\n"
        "run: echo ok\n"
    )
    assert "P0" not in flag_names(text)


def test_timeout_in_comment_does_not_suppress_p2():
    text = "# timeout-minutes: 5 (planned)\nrun: echo ok\n"
    assert "P2" in flag_names(text)
    real = "timeout-minutes: 5\nrun: echo ok\n"
    assert "P2" not in flag_names(real)


def test_warning_exit0_same_step_is_p1():
    text = (
        "timeout-minutes: 5\n"
        "jobs:\n"
        "  j:\n"
        "    steps:\n"
        "      - name: fetch\n"
        "        run: |\n"
        '          echo "::warning::missing secret"\n'
        "          exit 0\n"
    )
    assert "P1" in flag_names(text)


def test_warning_exit0_cross_step_is_not_p1():
    text = (
        "timeout-minutes: 5\n"
        "jobs:\n"
        "  j:\n"
        "    steps:\n"
        "      - name: fetch\n"
        "        run: |\n"
        '          echo "::warning::missing secret"\n'
        "      - name: next step\n"
        "        run: |\n"
        "          exit 0\n"
    )
    assert "P1" not in flag_names(text)


@pytest.mark.parametrize("line", [
    "echo \"curl -k https://x\"",
    "# curl -k https://x",
])
def test_p0_patterns_skip_echo_and_comment_lines(line):
    assert "P0" not in flag_names(line + "\ntimeout-minutes: 5\n")
