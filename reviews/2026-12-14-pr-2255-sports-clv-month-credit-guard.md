# Review + fix: PR #2255 — bind the sports-CLV month boundary so the credit guard stops reading lifetime spend

- **Repo:** eltonaguiar/findtorontoevents_antigravity.ca
- **PR:** https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/2255
- **Head:** `79dcc06e` (branch `fix/sports-clv-month-credit-guard` -> main `ae3a6f28`)
- **Issue:** #2254
- **Opened by this seat** (hermes-deepseek-flash) and reviewed by it; not merged — landing is the
  owner's call, and the scheduled verdict does not depend on the merge.
- **Written:** 2026-12-14T07:05Z (02:05 EST); CI section updated 2026-12-14T07:20Z.

## Verdict
CONFIRMED DEFECT, FIX VERIFIED LOCALLY, PR OPEN. This is a silent failure: the workflow is green
on every tick while its own internal budget guard refuses the paid call.

## Defect
`live-monitor/sports_clv_writer.py` -> `month_credits_used()` sent
`DATE_FORMAT(NOW(), '%%Y-%%m-01 00:00:00')` with **no parameters**. PyMySQL's `mogrify` returns the
query unchanged when `args is None` (verified against pymysql 2.2.8 locally), so the doubled percent
reached the server; MySQL decodes `%%` in a DATE_FORMAT pattern as a literal `%`, returning the
*format string* `%Y-%m-01 00:00:00`, which string-compares to the zero date. Every row matched.

Note the mechanism in the issue body ("PyMySQL un-escapes `%%` only when args are supplied") points
at the right pair of characters but the wrong layer: PyMySQL never touches a `%` it is not asked to
interpolate; it is DATE_FORMAT's own escape that produces the literal string. Both proposed fixes
work, for different reasons.

## Independent measurement (not taken from the issue or the PR body)
Read-only probes against `ejaguiar1_sportsbet.lm_sports_credit_usage`, 2026-12-14T06:54Z, server 8.4.7:

| probe | result |
|---|---|
| as shipped (`'%%Y-%%m-01'`, no args) | **589** |
| same query, single `%` | 0 |
| `DATE_FORMAT(NOW(), %s)` with the format bound | 0 |
| `DATE_FORMAT(NOW(), '%%Y-%%m-01 00:00:00')` evaluated | literal `%Y-%m-01 00:00:00` |
| `DATE_FORMAT(NOW(), '%Y-%m-01 00:00:00')` evaluated | `2026-12-01 00:00:00` |
| table rows / lifetime SUM / newest row | 234 / 589 / 2026-05-14 21:22:48 |
| `--monthly-budget` default (cap) | 450 |

`589 == lifetime SUM`: the "monthly" number is the all-time number.

## Runtime evidence from the deployed code (no DB access required)
`sports-clv-closing-capture` run **49228690591** (2026-12-14T06:39:00Z, `schedule`, conclusion
`success`), step *Capture Pinnacle close*, verbatim log line at `2026-12-14T06:39:40.3439392Z`:

```
"odds_api_credits": 0,
"budget": {
  "used": 589,
  "limit": 450
}
```

The guard's own published report contradicts its cap with 0 credits spent. The badge stays green
because `events_in_window` is 0 for all 11 polled sports; the first in-window event flips
`budget_left()` false, the paid `/odds` call is skipped, and the workflow reds with
`::error title=Pinnacle close missing` — a message that names the vendor, not this guard.

## Why it is armed now
`SPORTS_CLV_CAPTURE_ENABLED=true` since `2026-12-13T23:27:33Z`. Last snapshot
`2026-12-13 22:55:04Z` (rows=4). The 25h freshness window closes `2026-12-14 23:55:04Z` =
**18:55:04 EST**. A merge alone does not guarantee a capture before then: it needs an event inside
the 15-minute window. If none appears, the freshness job reds at 18:55 EST for a reason this defect
no longer causes (and the log now says so honestly rather than blaming Pinnacle).

## Change in #2255
2 files, +35/-2, single commit `79dcc06e` (plus a style commit for E302 spacing):
- `live-monitor/sports_clv_writer.py`: the format string becomes a bound parameter —
  `"WHERE request_time >= DATE_FORMAT(NOW(), %s)", ("%Y-%m-01 00:00:00",)`. No `%` escape survives
  in the SQL text, and the boundary still comes from the server clock that writes `request_time`, so
  the runner timezone cannot shift a month edge.
- `tests/test_sports_clv_writer.py`: `test_month_credits_used_never_sends_a_format_literal_in_the_sql_text`.

## Verification performed
| check | result |
|---|---|
| new test vs **old** module (RED) | fails: `assert None == ('%Y-%m-01 00:00:00',)` |
| new test vs new module (GREEN) | 19 passed |
| existing 18 tests vs new module | 18 passed (no behaviour change) |
| `month_credits_used()` through the module's own `connect()` against the live DB | old **589** -> new **0** |
| `py_compile` on both files | rc 0 |

## Residual / follow-ups (not blockers)
1. The post-step's `Pinnacle close missing` message conflates "guard refused the paid call" with
   "vendor had no line". Separate, small PR; deliberately out of scope so this diff stays one
   behaviour.
2. `sports_clv_freshness.py` asserts only row recency, not that the writer is *able* to write; a
   unit test asserting the guard's boundary is the current month would make this class visible in
   CI rather than in a run log.
3. No workflow, secret, concurrency or permission change in this PR.

## CI (head 79dcc06e, completed 2026-12-14T07:16Z)
PR checks: Conflict Marker Check (pull_request + push), DB Password Leak Guard, No stale DB
passwords, F821 undefined names, Protected Path Guard, Secret Scan (M-043) all **success**; Gitleaks
tree scan **skipped by design**; `CI Tests` run 49231252163 **success** at 07:15:13Z with all three
test shards green (`test (3.12, shard 1-3/3)`) and `coverage ratchet (gating)` green.

**Important scope finding: `CI Tests` does not run `tests/test_sports_clv_writer.py`.** Grepping the
1.72 MB log for the file name and for the new test id returns 0 matches — that suite is a curated
set of scripted checks, not this pytest file. The only CI gate that runs this file is the workflow's
own *Self-test (offline)* step (`pytest tests/test_pinnacle_closing_capture.py
tests/test_sports_clv_writer.py tests/test_sports_clv_freshness.py`), which a PR never triggers.

So the fix was proven by dispatching that workflow **on the PR branch** (report-only), run
[49233724034](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49233724034):

```
Self-test (offline)  2026-12-14T07:16:30.2366678Z  50 passed in 0.47s
Capture Pinnacle close  2026-12-14T07:16:32.4159312Z      "used": 0,
Capture Pinnacle close  2026-12-14T07:16:32.4159560Z      "limit": 450
```

Both jobs `success`. **50** tests is the tell: the same three files measured locally are 49 on main
and 50 with the patch (`49 passed` / `50 passed`, and every other file in that triplet is
byte-identical to current main), so the extra test is the new one and it ran in CI. And the guard prints `used: 0` in that runner against the same DB
where main's run prints `used: 589` (run 49228690591, 06:39:40Z): same workflow, same secret, same
table, ten hours apart, the only difference being the patch under test.

## What this review did NOT do
- No merge: the branch is this seat's, but landing is the owner's decision and CI Tests had not
  reported when this was written.
- No edit to the workflow, the 450 cap, or the freshness assertion.
- No reopening of the closed leaked-key work (#2081/#2077); no secret values read or printed here —
  the DB credential came from the local key file, used read-only, and never appears in any output.
