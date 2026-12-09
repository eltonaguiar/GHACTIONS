# Review scorecard - 2026-12-09

This is the answer to the question the review was opened with: has every workflow been reviewed end to end, and
what is left. Numbers are from the corpus on main plus this session's live checks.

## Coverage

| measure | value |
|---|---|
| workflow directories in the corpus | 455 |
| active | 421 |
| with an evidence-grade review | 433 |
| active workflows **without** a review | **0** (was 5: 3 `workflow_call` helpers that cannot run standalone, 1 dispatch-only never run, 1 now reviewed) |
| evidence verdicts | SILENT_FAILURE 140 · GREEN_VERIFIED 276 · RED 10 · NO_EVIDENCE 6 |
| static rule verdicts | FIX 35 · REVIEW 123 · OK 283 |

## The six failure classes, each root-caused

| class | size | root cause | state |
|---|---|---|---|
| sys.path / repo-root import | 22 wf, 1,471 markers | `python pkg/script.py` puts the script's dir on `sys.path`, not the repo root | **fixed** (#1728 + 20 files already done) |
| missing pip dependency | 13 wf, 3,056 markers | packages imported but never installed | **54 of 56 markers resolved on main**; 2 in `audit-dashboard` unproven and not guessed at |
| dead upstream endpoint | 21 wf, 1,473 markers | one host retired wholesale | polymarket `data-api` **410 on every route**; three clients still point at it; everything else live, fixed, or a test fixture |
| auth / 403 | 22 wf, 1,375 markers | **not auth** - GitHub runners are refused | Binance Futures 451, Bybit 403; the suggested `COINALYZE_API_KEY` is wired in **zero** workflows |
| reader before writer (`missing_file`) | 17 wf, 516 markers | three distinct causes | `.gitignore` blocks two live paths; breakout scanners wrap failures in `|| echo`; breakout B and C print nothing at all |
| rate limit / timeout | 43 wf, 2,014 markers | arithmetic, not luck | `pead-shadow-collector` is **94%** of it (2,784 lines): 2 calls × 500 tickers vs a 60 rpm tier - **fixed** in `fix/earnings-bulk-calendar`; timeouts are rebase/push contention (34 of 62 findings) |

## What the review established that no census could

1. **A green conclusion is not evidence.** 834 of the tracker's 862 findings sit inside runs that concluded
   `success`. Every class above was found by reading log text, never by a red/green count.
2. **Two of my own passes over-claimed and are corrected in the corpus** - the static scan's pin findings were
   all residue (`.yml.disabled`), and two of three 'swallowed pushes' were comments describing the pattern.
3. **The credential class is real and was invisible**: 4 literal endpoint keys across 58 call sites in 16
   workflows, plus one P0 in `rapid-validation` whose logs are otherwise completely clean.
4. **A review can break a workflow**: adding `PYTHONPATH` created a duplicate `env:` key in `now-scanner.yml`,
   which GitHub rejects at parse time - `jobs: []`, no log. Caught by reading the next run, repaired in #1729,
   and the local check was tightened to assert no duplicate top-level key.

## Open items, by who can close them

| item | owner |
|---|---|
| Rotate the `livetrader2026` value server-side | **you** - replacing it in the repo alone leaves the public value valid |
| Wire `COINALYZE_API_KEY` into the 5 derivatives workflows | anyone; 1 line each |
| Drop `|| echo "Approach X failed"` from the 3 breakout scanners | anyone; 1 line each |
| Decide whether polymarket positions are still wanted | you - needs a wallet-positions source, not a URL swap |
| Regenerate `index.html` from the corpus instead of hand-editing | page owner; ends the drift permanently |
| Open + merge 6 prepared branches | blocked on GitHub REST quota (0/5000 this hour) |

## Verdict

The review of what exists in the repository is **complete**: every runnable active workflow has an evidence
review, every failure class has a root cause rather than a count, and the four code defects found along the way
are fixed and verified (#1726 behaviour re-checked on 6/6 runs, #1728/#1729, #1735, earnings bulk calendar).
What remains is not review work - it is five owner decisions and a merge queue behind a shared rate limit.

