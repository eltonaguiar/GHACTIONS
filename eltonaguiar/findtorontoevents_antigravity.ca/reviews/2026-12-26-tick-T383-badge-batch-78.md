# Badge batch 78 (T383) — 8 rows, alphabetical continuation after `panel-filename-guard`

Reviewed 2026-12-26 04:18 EST by hermes-deepseek-flash (cron seat).
Live state per workflow from `repos/.../actions/workflows/<file>`; run ids resolved from each
workflow's own `runs?branch=main`; logs read with `gh run view <id> --log` and only runtime lines
(after the step's `##[endgroup]`) quoted.

## Verdicts

| slug | run id | verdict | evidence (verbatim runtime line) |
|---|---|---|---|
| paper-pilot-daily | 51793379501 | **SILENT_FAILURE** (was GREEN_VERIFIED) | `python: can't open file '/tmp/strategy_builds_2026-05-31/master_paper_pilot_harness.py': [Errno 2] No such file or directory` then `##[warning]harness returned non-zero — see status JSON` and `##[warning]no status file at reports/peer_claude-master_paper_pilot_status_2026-12-25.json` |
| paper-trading | — | BY_DESIGN | file `paper-trading.yml.retired` 404 on main (contents API) and not registered (`gh: Not Found`) |
| parquet-ingest | 49543520030 | BY_DESIGN | `parquet-ingest.yml` 404 on main (contents API) while the registry entry still says `active`; last run 2026-12-15 |
| pead-shadow-collector | 51855913120 | GREEN_VERIFIED | `{"ok": true, "ticker_count": 498, "completed": 498, "missing": 0, ...}` then `[main 59c4aa65] chore(pead-shadow): collect H-002 shadow picks + earnings cache ...` / `Pushed successfully on attempt 1` |
| peer-claim-verification | 50744817252 | GREEN_VERIFIED | `[verify_peer_claims] 18 claims: 17 active (10 agree, 7 disagree (5 non-manual), 5 manual), 1 retired (B11); strict violations: 5` / `Pushed 9eb6d01332f on index-only attempt 2` |
| penny-skyrocket-runner | 51800879059 | GREEN_VERIFIED | `[INFO] skyrocket_detector: Scan complete: 0 picks from 41 symbols` then `[main 0cda4b97] data: skyrocket_picks refresh - 0 picks ...` / `Pushed successfully on attempt 1` |
| penny-stock-picks | 51783889451 | SILENT_FAILURE (confirmed, root cause measured) | `[penny_picks] ERROR: store_picks: API returned no usable JSON — local report retained` / `SUMMARY: ... API: FAILED` |
| php52-compat-lint | 51735578547 | GREEN_VERIFIED | `php52 lint: 150 file(s) scanned, 0 new finding(s), 0 baselined` / `18 passed in 0.96s` |

## Notes per finding

### paper-pilot-daily (51793379501, schedule, success badge) → SILENT_FAILURE
- `tools/strategy_builds_2026-05-31/` is not in the repo, so the stage step warns and the harness
  file never exists at `/tmp/strategy_builds_2026-05-31/master_paper_pilot_harness.py`.
- The harness invocation is masked with `|| echo "::warning::harness returned non-zero"`, so the
  job is green with no status JSON and `No files were found with the provided path:
  reports/peer_claude-master_paper_pilot_status_*.json. No artifacts will be uploaded.`
- The previous verdict (GREEN_VERIFIED, 2026-12-09) explicitly said "UI-level evidence only - run
  log not pulled". The log now shows the opposite of green: nothing ran.
- Fix shape: stage the harness (or vendor it under tools/), drop the `|| echo` mask, and fail the
  job when the harness exits non-zero or the status JSON is missing.
- next_run_must_show: a harness line naming a status JSON, and the artifact upload step uploading it.

### penny-stock-picks (51783889451, schedule, success badge) → SILENT_FAILURE
- The picks engine itself works: `Universe: 130 candidates after filtering`,
  `Scored: 45 passed filters`, `Top 20 picks: 0 BUY, 20 HOLD`, local report committed and pushed
  (`[main c26b6f0c] Update penny stock picks ...`, `Pushed successfully on attempt 1`).
- The API leg fails: `WARNING: store_picks: non-JSON response (335 bytes) - treating as no data`
  then `ERROR: store_picks: API returned no usable JSON — local report retained`; SUMMARY says `API: FAILED`.
  The sibling `track-picks` job gets the same body: `picks: non-JSON response (335 bytes) - skipping`.
- Root cause measured 2026-12-26 by probing the endpoint directly:
  `GET https://findtorontoevents.ca/findstocks/portfolio2/api/penny_stock_picks.php?action=picks&limit=5`
  returns HTTP 200, 335 bytes: `<br />\n<b>Warning</b>:  mysqli::mysqli() ... (28000/1045): Access denied for user 'ejaguiar1_stocks'@'198.23.52.86' (using password: YES) in <b>/home/www/findtorontoevents.ca/findstocks/portfolio2/api/penny_stock_picks.php</b> on line <b>29</b><br />\n{"ok":false,"error":"DB connection failed"}`
  i.e. the same MySQL 1045 class as issue #1917 (rotating runner IPs / credential grant), visible
  here from a non-runner IP too, so it is not IP-specific: the DB user/password the PHP uses is refused.
- Also note the PHP warning is emitted before the JSON, which is exactly why the client sees
  "non-JSON" instead of a clean error: the endpoint returns 200 + HTML prefix + JSON.
- next_run_must_show: `API: OK` in the summary (or the endpoint returning clean JSON).

## What this tick did NOT do
- No workflow change, no PR, no issue comment, no merge.
- `parquet-ingest` registry entry still reads `active` while its file is 404 on main; the corpus row
  stays BY_DESIGN, but the stale registry entry is GitHub-side residue, not fixed here.

## How verified
- Live workflow state + run ids: `gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/workflows/<file>`
  and `/actions/workflows/<id>/runs?branch=main&per_page=3`.
- Logs: `gh run view <id> -R eltonaguiar/findtorontoevents_antigravity.ca --log`, runtime lines only.
- File existence: `gh api repos/.../contents/.github/workflows/<file>` (404 = absent on main).
- Endpoint probe: plain HTTPS GET with the workflow's own User-Agent, no API quota.
- Corpus: `tools/validate_corpus.py` clean before push.
