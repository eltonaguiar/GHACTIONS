# Review stub — baby-strat-forward-paper.yml (CONDITION)

- **Repo / path:** `.github/workflows/baby-strat-forward-paper.yml`
- **Trigger:** push (main, path-filtered), schedule `25 * * * *` (hourly), workflow_dispatch
- **Run volume:** 199 runs, 20.1 min avg, 4,009 min total
- **CONDITION signature:** `rate_limited: 36`, `401: 19`

## Latest-run evidence
| Run # | Run ID | Created (UTC) | Event | Status | Conclusion |
|---|---|---|---|---|
| 4337 | 48168663572 | 2026-12-08 21:44 | schedule | in_progress | (null at snapshot) |
| 4336 | 48165616314 | 2026-12-08 21:28 | schedule | completed | success |
| 4335 | 48164839480 | 2026-12-08 21:24 | schedule | completed | success |
| 4334 | 48154144931 | 2026-12-08 20:28 | schedule | completed | success |

Most recent completed snapshot runs green; the latest cached run was in-progress at snapshot time.

## YAML facts
- **concurrency:** group `baby-strat-forward-${{ github.event_name }}`, `cancel-in-progress: false`.
- **timeout-minutes:** 40 (job `forward-monitor`); step `Run incubator strategies` has its own `timeout-minutes: 10` + `continue-on-error: true`.
- **cache:** none.
- **Auth for push/checkout:** `secrets.GH_PAT || github.token`.
- **External API calls:** `fetch_and_populate_db.py` (market DB refresh), Chronos/Bolt/CCXT strategy scripts, `update_forward_matches.py`, `generate_baby_strats_dashboard.py`. These hit external data/forecast providers with **no retry/backoff** in the workflow.
- **Push:** `safe_push.sh` loop 3 attempts with exponential `sleep ${i}0` (10/20/30s) + `git rebase --abort`/stash fallback. Commit step also runs `assert_no_conflict_markers.sh`.

## Classification: **HARDEN**
`rate_limited: 36` (~18%) and `401: 19` (~10%) over 199 runs are a recurring, non-trivial signature — far above the rare-timeout threshold. The workflow is a heavy external-data consumer (market DB + forecast models + scorer APIs) and none of the fetching steps carry retry/backoff. The frequent 401s suggest an auth credential that was intermittently stale/expired (likely `GH_PAT` at push time, or an external feed key) — although the fact that recent runs are green indicates the failure window was transient/partially recovered.

## Recommended hardening
- Add retry-with-backoff (and per-call timeouts) around the Python fetch steps, especially `fetch_and_populate_db.py` and the incubator strategy runs (currently the only step with retry is the git push).
- Audit `GH_PAT` and the external data-feed keys; a 401 at push time points to the PAT (verify it is not near rotation), and 401s on feeds point to provider keys requiring refresh/rotation.
- Keep the step-level 10-min timeout/`continue-on-error` for incubator runs; consider making the non-critical forecast step resilient to rate-limit 429s specifically.

## Evidence notes
- Live log confirmation blocked by invalid `gh` token (HTTP 401). Classification from cached 2026-12-08 run snapshots + YAML.
- Signature counts are high enough to treat as a real recurring condition despite current green runs; hence HARDEN rather than CLEAN.
