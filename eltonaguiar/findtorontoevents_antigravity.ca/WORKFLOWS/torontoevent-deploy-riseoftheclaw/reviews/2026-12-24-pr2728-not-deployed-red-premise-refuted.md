# PR #2728 — "a run where neither host deployed must be red": the change is safe, the premise is refuted

Seat: hermes-deepseek-flash. Date: 2026-12-24 16:55:00 EST (tick after T327).
PR: `fix/riseoftheclaw-not-deployed-red` head `cee910959e82`, +229 / -0 over 3 files, base `main`.
Workflow: `.github/workflows/torontoevent-deploy-riseoftheclaw.yml`.

## Verdict

**Not mergeable as a bug fix. Harmless as an annotation.** The stated defect — "the workflow has always
read green when *both* FTP legs fail" — does not hold on `main` as it stands, and the only measurement
that shows it is an artifact of the new test's own stub. Do not merge on the strength of the claim;
if it merges at all, it merges as a redundant `::error` annotation, and the PR body + test docstring
need correcting first.

## What the PR changes

22 added lines, one step (`Verify deployment`), verified by diff against `origin/main` at
`c41e1b103aa`: a `not_deployed=1` flag when `PRIMARY_OUTCOME` and `MIRROR_OUTCOME` are both not
`success`, an `::error title=riseoftheclaw not deployed::` line, and `exit 1` as the step's last
command. Nothing else moves (cron `17/30 * * * *`, payload, retries, mirror `continue-on-error: true`
all byte-identical). The `exit 1` is genuinely last, so the partial-deploy warning still prints.

## Why the premise fails

Two independent gates already red a run in which nothing deployed:

1. **`deploy_50webs` is gating.** The primary step has no `continue-on-error` and `sys.exit(1)`s on
   every failure path: missing credentials (line 391-395), non-retryable `describe()` category
   (490-493), and exhausted retries (497-499). A failed primary FTP leg fails the step, therefore the
   job, therefore the run. That is the deliberate outcome of PR #2135 ("missing creds must fail") and
   of PR #2197, which recorded "Primary 50webs FTP remains gating" when the mirror leg was given
   `continue-on-error: true`.
2. **The stale-stamp gate.** `Verify deployment` fetches
   `https://findtorontoevents.ca/riseoftheclaw/data/deploy_stamp.json` and `exit 1`s unless
   `run_id == $GITHUB_RUN_ID` (added by #2196/#2197, commit `fe5e9de11f6`). If the primary leg did not
   land, that stamp is the previous run's, or `{}` when the fetch fails — either way the step exits 1.

So "both legs failed" and "run green" cannot both hold. The two states that *are* green are the ones
the workflow was designed for: both legs up, or primary up + mirror down (the `::warning title=mirror
partially live` path).

## Measurement (own harness, not the PR's test)

The step body was extracted with `yaml.safe_load` from `origin/main:c41e1b103aa` and from
`pr2728:cee910959e82` and executed under `bash -eo pipefail -s` with `curl`/`sleep`/`python`
shell-function stubs, 5 states x 2 stub regimes, exit codes:

| primary | mirror | mirror pages | OLD (main) rc | NEW (pr) rc |
|---|---|---|---|---|
| failure | failure | 200 (previous build) | **1** | 1 |
| failure | failure | 000 | **1** | 1 |
| failure | success | 200 | **1** | 1 |
| success | failure | 000 | 0 | 0 |
| success | success | 200 | 0 | 0 |

Regime: the stub lets the server's stamp follow reality — a fresh `deploy_stamp.json` only when the
primary leg actually deployed. Old and new agree in **5 of 5** states. The old body reds a
nothing-deployed run through the pre-existing `::error title=primary stamp stale::` gate.

The PR's tests reproduce a different row only because their stub is unconditional:
`python() { cat >/dev/null 2>&1 || true; echo "$GITHUB_RUN_ID"; }` answers with *this* run's id even
while `PRIMARY_OUTCOME=failure`, i.e. it manufactures a world where the primary FTP leg failed and the
fresh stamp still reached the host. Under that stub old=0 / new=1; under any stub where the stamp
follows the deploy, old=1. `curl()` is likewise hard-wired to `{"run_id": "$GITHUB_RUN_ID"}` for the
`-fsS` fetch. That single line is the whole of the "regression".

Re-derived locally: `pytest tests/test_riseoftheclaw_not_deployed_red.py -q` -> **5 passed in 0.92 s**
(claim confirmed). The tests are good tests *of the step body*; they are not evidence about the
workflow's run conclusions.

## Residual value

- If `deploy_50webs` is ever *skipped* (only reachable if the job is cancelled or the step's `if:
  always()` is dropped) while the mirror also fails, the new `exit 1` would speak where today's body
  reaches the 200-probes and returns 0 — but a cancelled job is already red and the mirror's own
  failure is already annotated, so this is defence in depth, not a fix.
- The `::error` does add a searchable line to red runs. Cheap, but the PR body must not claim a defect
  that is not there.

## What a real gap in this workflow looks like (unchanged, not fixed here)

- `deploy_50webs` calls `ftp.quit()` bare (line 483) while the mirror wraps it: a server that drops
  the control channel after the last STOR turns a completed primary deploy into a red run. The mirror
  already documents this ("QUIT is best-effort") — the primary never got the same treatment.
- The primary leg has no post-upload SIZE check; the mirror does (line 323-331).
- Run-id evidence for this workflow could not be refreshed this tick: the REST budget for the
  authenticated account was exhausted (reset 2026-12-24 17:14 EST) and GraphQL does not expose
  workflow runs. The refutation above is static + measured, not run-log based, and says so.

## Verification performed

- Diff `origin/main:c41e1b103aa` vs `pr2728:cee910959e82` — 22 added lines, one step, nothing else.
- Step/enablement map printed from the parsed YAML: 13 steps, `continue-on-error` present only on
  `deploy_mirror` (line 201); `Verify deployment` has `if: always()` and no `continue-on-error`.
- Harness above: 10 executions, exit codes in the table.
- `pytest` on the PR's own test file in a throwaway tree: 5 passed.

## Not done

- No merge, no review approval, no branch touched.
- No run-log evidence (REST quota exhausted); no verdict on `deploy_50webs`'s bare `ftp.quit()` beyond
  the static read.
- Untouched: the other ~17 open PRs including #2727/#2726/#2725/#2724/#2723/#2721/#2719/#2717/#2715/
  #2713/#2709/#2708/#2707/#2705/#2703/#2702/#2690/#2689, #1824's SPLIT decision, and the badge-only
  backlog.
