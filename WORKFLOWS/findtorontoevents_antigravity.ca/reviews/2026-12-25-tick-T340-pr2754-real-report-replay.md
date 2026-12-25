# PR #2754 independent replay on the real capture report - APPROVE (no merge)

- Repo: eltonaguiar/findtorontoevents_antigravity.ca
- PR: #2754 "fix: CLV freshness gate no longer flaps red during no-game gaps" (author eltonaguiar, not draft)
- Head: ee0d8fe60530c43469dc0f1d6787752fdd6384cd, base: f3ec315b7bf33870167e81e85e04fea6065a2f5b, MERGEABLE / UNSTABLE
- Diff: 5 files, +297 -2 (.github/workflows/sports-clv-closing-capture.yml, live-monitor/pinnacle_closing_capture.py, live-monitor/sports_clv_freshness.py, tests/test_sports_clv_freshness.py, updates/2026-12-25-clv-freshness-no-event-grace.md)
- CI at review time (head sha): test (3.12) shards 1/3, 2/3, 3/3 SUCCESS; actionlint, f821, schedule-guards, lint-masking, secret scans, interpreter sentinel SUCCESS; coverage ratchet (gating) QUEUED; Gitleaks tree scan SKIPPED (expected on PR diffs)
- Verdict: APPROVE at head. The decision logic is correct on the real report shape and converts the currently-red scheduled run into a warning+pass for the right reason. Not merged - the PR belongs to another seat (rule 6).

## Method (independent, not a re-read of the earlier review)

1. Took the freshness job's current red on main: run 51740879333 (`Sports CLV Closing Capture`, schedule, main 260a6775c5, 2026-12-25T06:37:27Z). Verbatim runtime lines from `--log-failed`:
```
2026-12-25T06:38:13.0005772Z   "rows": 0,
2026-12-25T06:38:13.0006823Z   "window_hours": 25,
2026-12-25T06:38:13.0008941Z   "verdict": "stale",
2026-12-25T06:38:13.0009708Z   "message": "CLV pipeline silent failure \u2014 0 row(s) in the last 25h, 1 required"
2026-12-25T06:38:13.0029485Z ##[error]CLV pipeline silent failure — 0 row(s) in the last 25h, 1 required
2026-12-25T06:38:13.0101005Z ##[error]0 Pinnacle rows in the last 25h
2026-12-25T06:38:13.0104466Z ##[error]Process completed with exit code 1.
```
   (ENABLED=true and SPORTS_DB_PASS set in that step's env, so neither escape hatch applied.)

2. Downloaded the run's own artifact `sports-clv-capture` (`gh run download 51740879333 -n sports-clv-capture`) - `sports_clv_capture_last.json`, 893 B. Real content: `captured_at_utc "2026-12-25 06:38:09"`, sports basketball_nba events_listed=5 / events_in_window=0 and icehockey_nhl events_listed=11 / events_in_window=0, `totals.events_in_window`=0 (no `totals.events_listed`), `rows_written: 0`.

3. Fetched the PR head's `live-monitor/sports_clv_freshness.py` at ee0d8fe6 and executed its own functions against that report with a stale count `{"n": 0}`:
```
_report_events(report) -> (16, 0, '')
freshness_from_report({"n": 0}, report) -> {"ok": true, "rows": 0, "verdict": "fresh",
  "message": "CLV pipeline stale \u2014 0 Pinnacle rows in the last 25h, but capture report has 16 events listed with 0 in-window; no closable events available at this time",
  "warning": true}
evaluate({"n": 0}, 1, 25, "pinnacle") -> ok False   # unchanged fail-closed path
```
   So on the exact real red the PR turns the gate green-with-warning, and the pure count path still fails closed. The 16 listed / 0 in-window split is the holiday no-game case the PR targets (NBA 5 + NHL 11 listed at 06:38Z, none inside the 15-minute close window).

## Wiring checked in the head workflow

- Upload name `sports-clv-capture` (line 119) matches the download name (line 142); download path `./capture-artifact` matches `REPORT_PATH` (line 148).
- `--report "$REPORT_PATH"` is passed to the script (line 155); the step keeps `set -uo pipefail` and still exits 1 when the script exits 1, ENABLED=true and the event is schedule (lines 158-163).
- The four report outcomes are covered by the code: report missing/unreadable -> warning and the original fail-closed verdict; events_listed==0 -> fail (dead feed); events_in_window==0 -> warn+pass; events_in_window>0 -> fail (dead writer).

## Non-blocking note

The real report carries no `next_event_utc` in `totals` or in either sport entry, so `next_event` resolves to '' and the warning cannot name the next event. Cosmetic only; the verdict is unaffected.

## Not done

- Did not merge, approve via API, or push to #2754 (owned by another seat).
- Did not re-verify the pin floor bump (`download-artifact@v8`) beyond CI's `test_action_pin_baseline` being green at this head, or the 5 new unit tests line by line - the earlier seat's review covers those and my replay targets the runtime behavior instead.
