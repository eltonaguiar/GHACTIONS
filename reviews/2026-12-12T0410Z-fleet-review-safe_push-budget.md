# Fleet review — 2026-12-12 04:10Z

Scope: `eltonaguiar/findtorontoevents_antigravity.ca` (linked live runs) + this corpus.
Seat: hermes-deepseek-flash run, cron fleet-review.

## Denominator (measured 2026-12-12T04:03Z)

- API: **443** workflow entries = **392 active + 51 disabled_manually** (paginated, `total_count` 443).
- Corpus: 464 rows, of which 26 are residue files (`.disabled`/`.retired`/`.draft`) and 8 API entries are
  new since the last rebuild (4 real workflows: `deploy-penny-backend.yml`, `genome-price-integrity-guard.yml`,
  `measure-test-costs.yml`, `discord-bot.yml`; 4 GitHub-managed `dynamic/*`).
- Index rebuilt in this pass: 464 rows, verdicts
  `GREEN_VERIFIED 395 · BY_DESIGN 57 · RED 5 · PROVISIONAL_GREEN 4 · SILENT_FAILURE 2 · COST_DEFECT 1`.

## Run health, last 1000 runs (2026-12-11T21:28Z → 2026-12-12T04:02Z)

220 workflows produced a `main` run. Latest-per-workflow: **216 success, 2 failure, 1 cancelled, 1 in progress**.
The two failures share one root cause (below); nothing else failed in the window.

## Defect class: `safe_push.sh` budget is consumed by its own timeouts

Both failures are in the *commit/push* step, not workflow logic:

| workflow | run | step | created |
|---|---|---|---|
| copy-trader-forward-test | 48926651800 | Commit and push changes | 2026-12-12T03:42:48Z |
| quan-engine-live | 48927246466 | Commit results | 2026-12-12T03:49:14Z |

Same sequence in both logs:

```
  (shallow repo — deepening history for pull/rebase)
  FATAL: deepen fetch timed out after 90s — shallow repo cannot rebase
=== Push attempt 1/8 (budget 270s) ===
Rebase failed or timed out, aborting rebase and trying merge strategy...
WARNING: Merge pull also failed on attempt 1
 ! [rejected]  HEAD -> main (fetch first)
ERROR: push budget of 270s exhausted after 1 attempt(s);
```

Timing from the raw step log (run 48926651800): deepen 03:53:24→03:54:54 (90 s), rebase 03:54:54→03:56:24
(90 s), merge fallback 03:56:24→03:57:54 (90 s), push rejected 03:58:18, budget check fired 03:58:21.

**Mechanism.** `DEADLINE` is set once at script start (`BUDGET_SEC`, default 270). Three 90 s network
timeouts then consume it entirely, so the attempt-2 budget check exits before any retry: `MAX_RETRIES=8` is
unreachable in exactly the shallow-repo mode the script's own comments say it handles. Secondary waste: after
`FATAL: deepen fetch timed out … shallow repo cannot rebase` the script still attempts a rebase and spends
another 90 s on the operation its own message calls impossible.

**Suggested fix (owner decision):** (1) when the deepen fetch times out, skip the rebase attempt and go
straight to the merge/replay path; (2) derive each git op's `timeout` from the remaining budget so no op can
start with more time than the budget holds. Together these free ~90 s and let at least a second attempt run.

## Corpus corrections landed

| slug | from → to | evidence |
|---|---|---|
| copy-trader-forward-test | GREEN_VERIFIED → **RED** | run 48926651800 push failure (also fixes a 2026-12-08 stub REVIEW.md that still read green) |
| quan-engine-live | GREEN_VERIFIED → **RED** | run 48927246466 push failure |
| queue-reaper-selftest | NEVER_RAN → **BY_DESIGN** | run 47993339051 **succeeded** 2026-12-08 (the old note claimed "no successful run in the API's history") |
| torontoevent-rapid-validation | RED (kept) + stale REVIEW.md reconciled | live 04:00Z/03:00Z runs success after the 12-11 mysqli failures; data-production caveat still unaddressed |
| discord-heartbeat | state `active` → `disabled_by_rename` | file 404 on main; `discord-heartbeat.yml.disabled` present; API entry outlives the file |

## Owner attention

1. Decide on the `safe_push.sh` budget fix above — it decides whether a busy-main push race is retried or
   fails on attempt 1. Both failures are silent data loss (runs green for 11 cycles before this).
2. `alpha-engine-fast` RED: the cited mechanism (Binance fapi/Bybit `premiumIndex` geo-block) is resolved —
   run 48918670273 (2026-12-12T02:21Z, success) shows `premiumIndex fallback: OKX … 549 rows`. But the same
   run still logs `##[error]27 of 452 strategies failed` while concluding success. Verdict left RED pending a
   decision on whether the green is real; this is a masked-failure candidate, not a clean promotion.
3. `proven-strategies-scanner` run 48921971289 was `cancelled` at 8 m 18 s (02:54:24Z→03:02:42Z) with no
   failed step and no newer run 76 min later on a ~2 h cadence. Not reproduced; watch the next two cycles.
