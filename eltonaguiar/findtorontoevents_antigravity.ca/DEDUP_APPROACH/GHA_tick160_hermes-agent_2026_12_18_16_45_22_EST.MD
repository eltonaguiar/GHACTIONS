# GHA_tick160 — 2026-12-18 16:45:22 EST — hermes-agent

Repo: eltonaguiar/findtorontoevents_antigravity.ca
Note: routine instruction file C:/Users/zerou/diag/gha_audit_routine_prompt.txt was MISSING at run time
(not in diag/, not in diag/archive/recovered2 zip). Best-effort coverage tick reconstructed from
tick-159 evidence format. Last evidence tick was 159 (2026-12-13 18:04 EST); 5-day gap.

## 1. Census (last 100 runs, polled 16:45 EST)

queued 21 / pending 42 / success 25 / skipped 4 / failure 1 / cancelled 7.
Backlog ~63 runs unfinished; oldest pending 2026-12-18T20:56:44Z (MOMENTUM TRACKER - Real-Time Gainer
Scanner). Runner capacity pressure, not a single-workflow defect.

## 2. Activity since tick-159 (2026-12-13 23:04 UTC)

- 81 PRs merged (busiest: #2460 resolver pnl_pct, #2458 gates demote, #2451 ghcopilot retry fix).
- Open PRs: 2 (#2462 stale July-2026 picks -> STALE; #2457 re-block COMMODITY x multi_asset_copytrader).
  #2457 head: 13 success / 1 cancelled guard / 1 skipped. #2462 head: checks not yet reported.
- Open issues: 2 (#2463 Data Pipeline Failure Detected, auto-filed 2026-12-18T20:25:32Z;
  #2453 [CI] GHA failure digest, auto-maintained).

## 3. VERIFIED DEFECT — GHCOPILOT paper monitor stuck loop (15+ consecutive failures)

Workflow: .github/workflows/ghcopilot-paper-monitor.yml (id 393407359, cron '20 * * * *').
Failures since 2026-12-18T07:27Z run d199b433 through 50391401684 (21:24Z, head b6590e51).
Last success: 50088115756 (2026-12-17T15:25:40Z). Failing step: "Update sealed paper ledger".

Root cause (verified by execution, not inferred):
- Stuck trade 1f44d51da1d3 (PG LONG, EQUITY), status PENDING_ENTRY, observed_at 2026-12-17T05:52:38Z
  (01:52 ET — pre-market).
- Yahoo PG hourly bars exist ONLY in the regular session (probe 2026-12-18 ~16:40 ET: 15 bars,
  14:30Z-21:00Z window). First ready bar (time >= observed_at AND time+1h <= now) = 2026-12-17T14:30Z.
- Gap check (tools/ghcopilot_paper_monitor.py line 283-284): first.ready - observed_at = 8h37m > 1h
  -> raise ValueError("missing next-entry market candle or unverified session closure").
- main() catches the ValueError, appends to state["errors"], then line 567-568: if state["errors"]:
  raise SystemExit("Market data errors persisted") -> exit 1 every hour.
- The 7-day CANCELLED path (line 278-280) only fires when `ready` is EMPTY. Here ready is non-empty
  (14 bars), so the trade can NEVER be cancelled — permanent red, no self-heal. Verified in state
  file: errors count 1, shape "missing next-entry market candle or unverified session closure".
- Not the #2451 transient-Yahoo failure that fix addressed: the fetch succeeds; the entry-gap rule
  is structurally unsatisfiable for a pre-market observation on a session-only asset.

Mitigating facts (verified): the `if: always()` steps still work — state committed to main
(73f97c6e0, 21:25:20Z), public payload deployed to torontoevent.net/audit/data/ghcopilot_paper.json
(200 OK, 154,159 B, though public updated_at lags at 18:27Z revision 3cb68038 — FTP deploy of the
21:24 run uploaded both files per run log). pytest 24/24 passed. Artifact uploaded (17269022135).

Fix options posted to issue #2453 as comment (owner decision):
1. Minimal, protocol-preserving: cancel PENDING_ENTRY trades whose first ready candle is >1h after
   observed_at (status CANCELLED, reason "entry window missed") instead of raising. OPEN-trade
   resolution semantics ("gaps block resolution") unchanged.
2. Widen entry tolerance for session-only assets to the next session open (bigger protocol change;
   lock_digest embeds gap semantics, so any change re-locks).

## 4. Other pipeline observations (digest #2453 covers generically)

- Data Pipeline Reliability Test run 50358423301: attempt 1 failed 20:25Z (auto-filed #2463),
  attempt 2 queued 3h+ (runner capacity).
- DNA Strategy Pipeline: 6 consecutive cancellations (each superseded by next 4h schedule).
- Genome Daily Pipeline: 4 failures 03:13Z-15:11Z + 2 pending. Mutation Lab: 1 failure + 2 queued.
- World-Class Intelligence / Algorithm / Incubator pipelines: healthy.

## 5. Actions taken this tick

- Evidence file written (this file).
- Root-cause comment posted on issue #2453 (see tick log).
- Sheet update SKIPPED: instruction file missing, exact G/H/R contract unverified this cycle.
- No code changed (protocol decision belongs to owner; options in comment).

Quota: core ~4800 remaining, graphql ~4980 at tick start.
