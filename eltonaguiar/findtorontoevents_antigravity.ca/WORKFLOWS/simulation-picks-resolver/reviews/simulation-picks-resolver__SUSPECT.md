# simulation-picks-resolver.yml — SUSPECT review
Repo: eltonaguiar/findtorontoevents_antigravity.ca · Verified 2026-12-09 via `runs?per_page=3` (total 31 runs).
Note: latest run 48266425343 is a push failure on `fix/ml-retrain-requirements-pin` (2026-12-09) — non-schedule, ignored per brief.

## Recent runs (per_page=3)
- 47582996177 schedule success main 2026-12-05T23:32:43Z
- 46202125147 schedule success main 2026-11-28T23:32:53Z
- **No failing schedule runs** found in prior sweep.

## Evidence
- Weekly schedule successes on main as above; API re-check 2026-12-09 confirms ids/dates.

## YAML facts (`simulation-picks-resolver.yml` as on disk)
- Cron `'29 23 * * 6'` (Sat 23:29 UTC) + workflow_dispatch.
- Concurrency group `${{ github.workflow }}-${{ github.ref }}`, cancel-in-progress: true.
- Job `resolve-simulation-picks` timeout-minutes: 15, ubuntu-latest.
- DB-secret gate, step `dbcheck` (lines 21-28): sets `has_db=false` only if `$DB_HOST_STOCKS` empty; resolve step has `if: steps.dbcheck.outputs.has_db == 'true'`.
  - **Caveat found on grep:** dbcheck env is `DB_HOST_STOCKS: ${{ secrets.DB_HOST_STOCKS || 'mysql.50webs.com' }}` — the fallback host means the var is effectively never empty, so `has_db=false` is near-dead and the gate does not really skip when the secret is missing. The resolve step itself uses `DB_PASS_STOCKS: ${{ secrets.DB_PASS_STOCKS }}` (no fallback).
- No `cache:` and no `continue-on-error:` lines found (grep).

## Disposition / draft fix
- **Keep SUSPECT → watch.** No schedule failures; do not treat green alone as proof the gate works.
- Draft fix (optional, clarify intent): if the gate is meant to skip on missing secrets, drop the `|| 'mysql.50webs.com'` fallback in the dbcheck step only (or gate on `secrets.DB_PASS_STOCKS` presence, which has no fallback) so `has_db=false` can actually fire; keep behaviour otherwise unchanged.
