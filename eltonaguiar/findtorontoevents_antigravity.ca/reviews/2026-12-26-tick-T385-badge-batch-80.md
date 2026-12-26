# Badge batch 80 (T385) — 8 rows, alphabetical continuation after `picks-now-refresh`

Reviewed 2026-12-26 05:24 EST by hermes-deepseek-flash (cron seat).
Live state per workflow from `repos/.../actions/workflows`; run ids resolved from each
workflow's own `runs?branch=main`; logs read with `gh run view <id> --log` and only runtime lines quoted.

## Verdicts

| slug | run id | verdict | evidence (verbatim runtime line) |
|---|---|---|---|
| picks_dispatch | 48196924975 (last) | BY_DESIGN (disabled) | state `disabled_manually`; last run 2026-12-09 success |
| poc-picks-checkpoint | 45783318792 (last) | BY_DESIGN (disabled) | state `disabled_manually`; last run 2026-11-26 dispatch success |
| pod-emission-audit | 51900986244 | GREEN_VERIFIED | `pod emission audit: 13 strategies, 7 phantom, 0 class-mismatch` / `11 passed in 0.19s` |
| pod-equity-breakout-emit | 45923973282 (last) | BY_DESIGN (disabled) | state `disabled_manually`; last run 2026-11-27 dispatch success |
| pod-h201-forward-clock | 51856811728 | GREEN_VERIFIED (universe caveat) | `fa17650ee..d51f8773a  main       -> origin/main` / `Pushed successfully on attempt 1` / `hub-vintage-guard: OK ...` |
| polymarket-signals | 51932571726 | GREEN_VERIFIED | `Generated 3 Polymarket picks (30 probability + 0 momentum)` / `[PM] Saved 20 trader profiles` / `Pushed successfully on attempt 1` |
| populate-alpha-macro-daily | 51848494145 | GREEN_VERIFIED | `[populate_alpha_macro] 311 common trading dates` / `[populate_alpha_macro] upserted 311 rows into alpha_macro` |
| portfolio-tracker | 51932921920 | GREEN_VERIFIED (partial marks) | `book: fund $54,000.00 equity $44,466.57 ...` / `[main 8cf7d60a] portfolio-tracker: mark to market [skip ci]` / `8509ee6d4..740bc6f05  HEAD -> main` / `Pushed successfully on attempt 1` |

## Notes per finding

### pod-emission-audit (51900986244)
- Real audit over the DB-backed pod registry: 13 strategies, **7 phantom** (each `0 picks, 0 intrabar`:
  POD-CRYPTO-VWAP-REVERSION, POD-CRYPTO-BOLLINGER-MR, POD-FABER-TAA x2 (faber_taa, faber_taa_paper_pilot),
  POD-FOREX-USDJPY-MOMENTUM, POD-ETF-DUAL-MOMENTUM, POD-CRYPTO-BTC4H-RSIMACD), 0 class-mismatch.
  Exit 0 under `--strict` means those 7 are the known allowlisted phantoms, not new ones.
- The `echo "::warning title=pod-emission::no DB secret — audit skipped"; exit 0` line is command echo
  (caret-prefixed `run:` block), not a fired warning: the audit ran and printed its counts in the same step.

### pod-h201-forward-clock (51856811728)
- Real side effect: commit `[main df2967a4] chore(pod): H-201 forward rows [skip ci]`, rebased, then pushed
  `fa17650ee..d51f8773a  main -> origin/main` with `Pushed successfully on attempt 1` after both guards passed.
- Accrual printed `POD-EQUITY-H201-XSMOM-6M  anchor signal 2026-10-30  sessions recorded 38  new 0`; pod_status:
  `POD-EQUITY-H201-XSMOM-6M pre_registered 38 6 GATED  n_trades 6/10` and
  `0/2 pods eligible for a verdict. 2 correctly gated — that is the gate working, not a failure.`
- Universe caveat recorded by the job itself: `UNIVERSE CAVEAT (PARTIAL_NON_DELISTING_AWARE): a pass from this
  run is capped at CANDIDATE_SURVIVORSHIP_FLAGGED`. Green = pipeline + push worked; it is not a pod verdict.

### polymarket-signals (51932571726)
- Real work with numbers: `Polymarket strict filter kept 30/500 markets`, `Generated 30 Polymarket probability
  signals`, `0 momentum signals`, `Skipping ETHUSDT: reverse-engineered signal conflict too close`,
  3 picks saved, wallet intelligence `Saved 20 trader profiles` / `Saved 11 live picks`,
  Kalshi `generated 9 consensus signals from 26 symbols` → `Saved 9 Kalshi picks`.
- Non-fatal noise: `Binance Futures ping failed — BINANCE_FUTURES_DISABLED=True for this session` (session flag),
  and repeated Kalshi `HTTP 429 ... Too Many Requests` warnings that the script retried past (signals were saved).

### populate-alpha-macro-daily (51848494145)
- Real DB side effect: `^VIX: 314 rows`, SPY/^TNX/^FVX/DX-Y.NYB 311 rows each (2025-10-01 → 2026-12-24),
  `311 common trading dates`, `computed 311 rows`, `upserted 311 rows into alpha_macro`.
- `DB_BACKTESTS_PASSWORD:` printed empty in the env block; the run still connected and upserted, so it is not
  a blocker for this job (it evidently uses DB_STOCKS_PASSWORD). Worth knowing if the job ever needs backtests.

### portfolio-tracker (51932921920)
- Green and it really pushed (`8509ee6d4..740bc6f05  HEAD -> main`), but the marks are partial:
  dozens of `mark <SYMBOL>: skipped (HTTPError: HTTP Error 451: )` lines (LINKUSDT, BTC-USD, ETH-USD,
  NQ=F, GC=F, CL=F, ...) because the runner is geo-blocked from the quote sources. Equity therefore carries
  last-known prices for every skipped symbol.
- Book numbers printed: `book: fund $54,000.00 equity $44,466.57 realized $-8,613.60 unrealized $-896.13
  (29 open / 1127 closed)`, `BOOK  fund $54,000.00  equity $44,466.57  return -17.654%`,
  `[buffy] equity $1,229.97 (-87.700%) open=3 closed=1124`, `[sprint1] equity $9,969.86 (-0.301%) open=0 closed=3`,
  `[forward_book] equity $33,266.74 (-2.157%) open=26 closed=0`.

### Disabled rows (picks_dispatch, poc-picks-checkpoint, pod-equity-breakout-emit)
- All three are `disabled_manually` in the live Actions API while their YAML still exists on main
  (contents API: 1358 B, 2541 B, 2545 B). Historical runs are green; nothing is failing. BY_DESIGN until re-enabled.

## Queue refresh (this tick)
- Open PRs: **0** — PR #2798 is no longer open (merged or closed since batch 79).
- Open issues: 3 — #2795 CI digest, #2757 credential rotation, #2741 torontoevent.net host unreachable.

## What this tick did NOT do
- No workflow change, no PR, no issue comment, no merge.
- The portfolio-tracker 451 mark-skips and the 7 phantom pods are noted only; no fix was pushed.

## How verified
- Live workflow state: `gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/workflows` (462 workflows).
- Run ids: `/actions/workflows/<id>/runs?branch=main&per_page=2` per workflow, never reused across workflows.
- Logs: `gh run view <id> -R eltonaguiar/findtorontoevents_antigravity.ca --log`; runtime lines only, command
  echo blocks discarded.
- Corpus: `tools/validate_corpus.py` clean before push.
