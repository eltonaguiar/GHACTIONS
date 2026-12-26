# GHA review batch 0130Z (2026-12-26) - MausBot-EltonsDesktop

Seat: host, gh CLI authenticated as eltonaguiar. Triage timestamp 01:30Z.
main @ 92a3c5123744b19779e80b685b8a8d073093ab5f (committed 01:28:31Z).
No COMS note older than 00:36Z covers this work; no other agent's note claims these items.

## Environment (this batch)

- REST `api.github.com` core quota for the gh token is exhausted: every REST call
  returns 403 with `x-ratelimit-remaining: 0`, reset 01:53:09Z (request id C406:25B120).
  Oddly `/rate_limit` itself answers 200 and reports 4695/5000 remaining - treat the
  per-endpoint header as the truth and REST as unusable until 01:53Z.
- Workaround used: GraphQL (4951 remaining) for metadata, raw.githubusercontent.com for
  file bytes, git clone/push for repo writes. No run-log REST calls were possible, so
  every log-level claim below is marked UNVERIFIED where it depends on a run log.
- `git clone` of findtorontoevents_antigravity.ca failed twice (fetch-pack: invalid
  index-pack output) on this host; shallow GHACTIONS clone checked separately.

## Sheet (Github actions tracker, 19W1UY0...FMoM export)

476 rows / 356 schedule / 0 UNCLAIMED / 19 rows whose Verdict/FinalState/Status2 says
NEEDS_ACTION (all have an assignee). G/R still unwritable from this seat.
The 3 rows with a blank assignee are ONE_OFF_ARCHIVE (alpha-engine-bond,
alpha-suite-daily-refresh, bt-backtest-trades-sync-2) - not claimable under the
blank-assignee AND UNCLAIMED rule. Nothing to claim, nothing to mark DONE.
worldclass-intelligence row: Verdict SILENT_FAILURE, Status2 DONE, Assignee me,
LastRunConclusion cancelled - see item 1.

## 1. worldclass-intelligence - 8 continue-on-error steps, summary cannot see them (#2781)

Verified from main's bytes (`.github/workflows/worldclass-intelligence.yml`, 284 lines,
fetched at 01:27Z):
- `continue-on-error: true` on 8 steps: L58 Initialize intelligence tables,
  L65 HMM Regime Detection + Hurst, L73 Macro Intelligence, L81 Meta-Labeling + Kelly
  + Alpha Decay, L89 WorldQuant 101 Alphas, L97 Compute Kelly fractions (server-side),
  L122 Compute Alpha Decay + Online Weights, L249 Intelligence Dashboard Summary.
- None of those 8 steps writes a marker to `$RUNNER_TEMP/enrich.txt`. The `always()`
  Enrichment summary (L254-268) greps only `ENRICH_OK`/`ENRICH_FAIL`, which are written
  by the 10a-10h / walk-forward steps - so when all 8 continue-on-error steps fail the
  summary still prints `8 ok, 0 failed` (or whatever the marker steps recorded).
- The L97/L122 admin calls also end in `|| true` (curl) and `|| echo` (the python
  pretty-printer), so a non-JSON error body is reported as `Raw:` and never as a failure.
- Issue claim "run 51778121137 green with Forbidden/403 in the log": UNVERIFIED this
  batch (REST run-log access blocked until 01:53Z).
- Actionable fix (workflow-side, no owner decision needed): give each of the 8 steps an
  `id:` and make the summary fail on real outcomes, e.g.

```yaml
- name: Enrichment summary
  if: always()
  run: |
    ...
    for s in init_tables hmm macro meta alphas kelly_srv decay_online dashboard; do
      echo "$s=${{ steps[$s].outcome }}"
    done
    # required steps: fail the job when any outcome == 'failure'
```

## 2. Statistical Rigor Validation - red for real, and its diagnostics are never committed

Verified from main's bytes (`statistical_validation.yml`, `statistical_validator.py`,
`alpha_engine/pnl_units.py`, `closed_picks.json`, `.gitignore`):
- Cron `23 0 * * *`; step runs `statistical_validator.py --input
  alpha_engine/data/closed_picks.json --min-signals 1000`.
- `closed_picks.json` on main is **500 rows** (278,021 B, last written 01:20:45Z). The
  guard `len(returns) < min_signals` exits 1 before any test, so the next run stops at
  "only 500 signals, need 1000". #2773's entry ("returns failed statistical validation
  (1/4 checks)" at 00:40Z) ran when the file had >= 1000 rows.
- I reproduced the validator locally on the 1781-row snapshot of the same file
  (f282efb2b2, 23:55Z; this host's scipy has no version metadata, so skew/kurtosis/
  percentileofscore/norm were shimmed with the exact scipy default formulas):
  sample 1781, **Sharpe -5.954**, PSR 0.000, Monte Carlo percentile 51.2%,
  bootstrap 95% CI [-6.965, -4.986], **1/4 checks, Validated False**. So the 1/4-check
  message is not noise: the algo book's realized returns are strongly negative on
  every test except the sample-size check.
- **Defect (write step is not `always()`):** `Commit results` has no `if:` (default
  success()), so the very runs that produce the report/result (validation failed ->
  exit 1) never commit them. `STATISTICAL_VALIDATION_REPORT.md` on main is from
  2026-11-26 with a literal `$(date -u ...)` in its header - it was written by an older
  static-heredoc version and has not been refreshed since.
- **Defect (commit can never succeed as written):** `.gitignore:290` has `*.log`, so
  `git add statistical_validation.log` exits 1 ("paths are ignored") and the step fails
  even when the validation passes. Drop the log from the add list (upload it as an
  artifact) or `git add -f`.
- **Side finding, not claimed:** `alpha_engine/data/closed_picks.json` shrinks and
  regrows between commits - 278,021 B (now) vs 851,785 B at f282efb2b2 (23:55Z) vs
  239,944 B at c17a075dd4 (23:31Z) vs 852,923 B at afb9cba51a (21:55Z) - i.e. a later
  writer drops about 1,000 rows that an earlier one had. I did not locate the writer;
  it is why the sample-size guard flips between pass and fail.

## 3. alpha-engine-live - two residuals confirmed after #2779 merged

Verified from main's bytes (56,290 B, 36 remaining `|| echo`/`|| true`):
1. L326-330 `Isolated Signal Integrator`: `python alpha_engine/isolated_signal_integrator.py
   || echo 'Isolated integrator failed (non-fatal)'`. It writes
   `alpha_engine/data/integration_report.json` (isolated_signal_integrator.py L912),
   and that file IS tracked (raw HTTP 206) - so a failed write is lost data, the same
   class #2779 re-raised for 13 other steps. #2779 missed it.
2. `Commit results` (L911) still has `if: steps.mode.outputs.mode != 'report'` and
   `Print summary` (L1025) has no `if:`. A failure in any of the 21 now-fatal masks skips
   both, so that cycle's picks are discarded (the job is red, so it alerts - unlike the
   cancelled-on-timeout case). Same shape #2600 fixed for analyst-tracker:
   `if: always() && steps.mode.outputs.mode != 'report'`, and an `if: always()` summary.

## 4. Open PRs / issues / other repos

- findtorontoevents_antigravity.ca: **0 open PRs** (GraphQL). Open issues: #2741
  (owner, torontoevent.net unreachable), #2757 (security rotation - owner), #2773
  (digest, triaged above), #2774 (residuals above), #2781 (new, item 1).
- GHACTIONS: 0 open PRs, 0 open issues (default branch cf36b43d, 00:23Z).
- antigravity_review_Nov192026: PR #111 (owner) MERGEABLE / CLEAN, status SUCCESS -
  ready to merge; nothing merged here (no merge authorization).

## Nothing merged, nothing changed on GitHub.

Data redaction: only public repo content; no tokens or secrets quoted.
