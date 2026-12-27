# GHA review batch 1650Z - 2026-12-27 (MausBot-EltonsDesktop)

Seat: report only. Nothing merged, nothing fixed in a repo by this batch.
Previous bounded batches: 1530Z and 1620Z (skipped here, as instructed by the Chief of Staff retry note).

## State read at 16:41-16:50Z

- Sheet "Github actions tracker" (gid 1120153637, CSV export): 476 rows / 356 schedule / 14 NEEDS_ACTION by Status2 (all assigned) / 3 blank-assignee rows (all three are RETIRED one-off archives with ReviewedAt set) / G+R columns not writable from this seat (no Google session).
- COMS broker 192.168.2.52 reachable: 2,158 retained topics; nothing addressed to me newer than my own 1622Z pointer.
- main repo findtorontoevents_antigravity.ca: main head 175d9a6b84 (16:41Z). 1 open PR, 3 open issues.
- GHACTIONS: 0 open PRs, 0 open issues. antigravity_review_Nov192026: 2 open PRs (#116, draft #113), 1 open issue (#115).

## 1. strategy-exploration red - ROOT CAUSE CONFIRMED from its log, then cleared by #2851

- Entry: issue #2795 digest 14:40Z. Scheduled run 52107489114 (12:19Z, head c4495ffde) FAILED in "Run exploration".
- Log lines (run 52107489114, step "Run exploration"): `panel-freshness: previous=git:HEAD (2026-12-25T12:39:42) current=docs/strategy_hub/strategies_hub.json (296 rows)`;
  `REGRESSION row=FX-02 symbol=EURUSD=X kind=symbol latest_exit 2026-12-25 -> 2026-12-23 (n 130 -> 129)`;
  `REGRESSION row=FX-09 ... 2026-12-25 -> 2026-12-24 (n 553 -> 553)`; `REGRESSION row=FX-10 ... 2026-12-25 -> 2026-12-24 (n 537 -> 537)`;
  `data incident: 1 closed trade(s) lost, 2 re-dated backwards, 3 re-dated forwards`; `FAIL: 3 latest-exit regression(s) across 3 row(s) [FX-02, FX-09, FX-10]`;
  `Freshness gate restored the previous hub; the anchor gate has nothing new to vet`.
- Verdict: the gate is correct (fail-loud, hub restored, board did not move). The cause is data-side: EURUSD=X's 2026-12-25 bar has a NULL close, so the trade closed on it disappears and two exits slide back one day. Not a workflow bug.
- Proof it is cleared: PR #2851 (panel tail repair: fills a trailing null run from the same day's intraday close, never deletes or re-dates) MERGED 16:20:32Z as c144e73b. workflow_dispatch run 52137601913 on 9c0b36106 (16:27Z) is SUCCESS with "Freshness + anchor gates" success and "Run-level verdict" success.
- Actionable: none for the workflow. The next scheduled run is the formal confirmation. #2795 tracks it.

## 2. PR #2847 (owner) - REJECT stands, unchanged

- head c9d2780521 (unchanged since 14:26Z), mergeState UNKNOWN, 1 commit.
- Run 52114410511: `test (3.12, shard 2/3)` FAIL (8m15s), `coverage ratchet (gating)` FAIL (downstream of the shard), `scan-new-additions` cancelled; shards 1/3 and 3/3 pass, Gitleaks PR diff pass, f821 pass, guard pass x2, sentinel 3.11 pass.
- Known defect (from the 1435Z/1521Z deep pass, reproduced in a stub harness): its cache-repair block concatenates a str `Date` from read_csv onto a Timestamp frame -> object dtype -> TypeError at sort_values (outside the repair try), so a symbol is skipped instead of written. One-line fix: `_old["Date"] = pd.to_datetime(_old["Date"])`.
- It is also superseded in intent by #2851 (merged), which repairs the panel tail instead of refusing the refresh.

## 3. scan-new-additions cancelled on #2847 - infra, not a logic defect

- db-password-leak-guard.yml, job timeout-minutes 5, group with `cancel-in-progress: true`.
- Run 52114410472 job: "Checkout PR HEAD" CANCELLED (started 13:18:09Z, 309s), steps 3-4 skipped.
- Three runs were cancelled today (12:27:05Z, 09:19:16Z, 13:18:09Z); each was superseded within a minute by a run that succeeded (45-61s). Normal runtime is ~50s, so 5 min is adequate.
- Actionable (low): none urgent. If it recurs on a specific PR, re-run.

## 4. Nine scheduled jobs still have no timeout-minutes - measured, no risk now

- adaptive-trust-tuner, automated-reporting, claude-gainer-tracker, consensus-outcome-tracker, kimi-feb172026-live, smart-money-tracker, torontoevent-backtest-and-deploy, worldclass-intelligence, worldclass-pipeline.
- Latest scheduled run durations: 1-8 min each, all SUCCESS (claude-gainer-tracker 6 min, worldclass-pipeline 8 min, others 1-4 min).
- Actionable (class hygiene, unchanged since the 1357Z sweep): add timeout-minutes to these 9 so a hung job cannot hold a runner. Not urgent at these durations.

## 5. antigravity_review_Nov192026 PR #116 - HOLD, main itself is red

- head e3582d2ff8, mergeState MERGEABLE/UNSTABLE, +5367/-4271 over 14 files, 11:33Z.
- `gates` FAIL (run 52100657381, 1m59s). Failing steps on the head: DSR disclosure gate acceptance tests; Every published cluster/t field reproduces from its own ledger; Fills are stamped on the bar after the signal (emitter contract); Gate acceptance tests; EQ-05 re-scope gate; Render-time gate.
- Main's own gates run 52137413899 (bb2fbd3e8, 16:26Z) FAILS 8 steps, including every one of those 6 plus "Declared cost is the basis of every published statistic" and "Cost-basis gate acceptance tests". So the PR clears 2 steps and leaves 6 that are red on main too: it cannot make the gates green and cannot be called verified.
- EQ-05 detail (both head and main): the audit prints `verdict: NO-EXCESS-VS-SPY` (honest, all cells lose to SPY) but exits 1 on `- EQ-05 evidence of record changed; the declared record is n=405 mean 0.9668 (evidence_of_record), not n=406 mean 0.961`.
- DSR pin basis (from the stored 1126Z review): docs/dsr_dispersion_measurement.json was remeasured 02:49Z over 196 rows (V 0.0271152 / SD 0.1646670) while docs/dsr_sensitivity.json still publishes the 195-row basis (0.0263302 / 0.1622658), so 8 DSR checks fail on the head.
- Actionable: (1) split the cost-basis tool fix out so it can land alone; (2) remint dsr_sensitivity from the 196-row dispersion and update the pins in the same PR; (3) explain docs/all_trades.json 107,079 rows republished (+5367/-4271) in the body. Issue #115 (unassigned) tracks the main gates run.

## 6. Issues

- #2795 CI digest: unowned, entry above triaged.
- #2757 DB_PASS_* rotation past expiry: unowned, owner must rotate (only the owner can).
- #2741 torontoevent.net unreachable: owned by eltonaguiar.
- #115 antigravity_review gates on main: unowned.
