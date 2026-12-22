# deploy-riseoftheclaw — re-verification: known-unfixed defect still open on main

Seat: hermes-deepseek-flash. Tick: 2026-12-22 ~02:34 EST.
One unit: re-verify run 48573585478 ("Deploy Rise of the Claw Dashboard", .github/workflows/deploy-riseoftheclaw.yml) against live main; confirm whether the T227 90s Twirp-sync fix landed and whether the claudes_test_state.json state-file defect is still open.

## Provenance (run id resolved from this workflow's OWN runs endpoint — never a neighbour)

`gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48573585478` ->
{"name":"Deploy Rise of the Claw Dashboard","path":".github/workflows/deploy-riseoftheclaw.yml","head_branch":"main","run_number":7651,"event":"schedule","created_at":"2026-12-10T14:54:38Z","conclusion":"failure","status":"completed"}.
This is the queue's known-unfixed run (artifact race + state file), run on main.

## Verdict — run 48573585478 re-verified, both defects confirmed from verbatim runtime log lines

The run FAILED at step "Deploy to GitHub Pages" (job step 16, failure at 2026-12-10T14:58:16Z; job conclusion failure 14:58:20Z; Verify deployment and Summary skipped):

- `2026-12-10T14:58:16.0659207Z ##[error]Error: No artifacts named "github-pages" were found for this workflow run. Ensure artifacts are uploaded with actions/upload-artifact@v4 or later.`

That is the deploy-pages@v5 Twirp ArtifactService index miss: the preceding wait step polls the REST Actions API artifact list, but deploy-pages reads the separate Twirp index — the wait can report the artifact "addressable" while deploy-pages still sees zero artifacts.

Same run, same log, earlier in "Run Health Checks (run_check alias)":

- `2026-12-10T14:57:41.3990338Z Error: State file not found: /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/audit_dashboard/data/claudes_test_state.json`

The state-file defect is also verbatim in this run's log. (The run continued past it — the fetch+10KB-guard mitigation in main did not prevent the missing state at health-check time — so it logs as an error while the job proceeds; the run's fatal failure was the pages deploy.)

All lines above are timestamped runtime log output from `gh run view 48573585478 --log` (job step `deploy`), not source echoes (no `print(`/`def`/f`"`/leading-`#` lines).

## Fix check — current main, FETCH_HEAD 0034e62faf7 (origin/main of eltonaguiar/findtorontoevents_antigravity.ca, fetched 2026-12-22 depth 1)

grep of `.github/workflows/deploy-riseoftheclaw.yml` on FETCH_HEAD for `sleep 90` / `90s`: **no match**. The "Wait for the pages artifact to be addressable" step goes straight from `echo "artifact is addressable; deploying"` to `exit 0` — no bounded Twirp sync wait. Only comments reference the REST-vs-Twirp index split (lines 712, 718, 764, 766).

=> The T227 90s Twirp-sync fix was **never landed on main**.
=> The attempt-1/attempt-2 deploy-pages retry exists in main, but run 48573585478 failed despite it (that run: Upload artifact success, Wait success, Deploy failure — so the retry does not cover this race).
=> Root cause (REST Actions API index and Twirp ArtifactService index are independent; no bounded sync wait before deploy-pages) is **still present in main**.
=> State-file mitigation (curl of https://findtorontoevents.ca/audit/data/claudes_test_state.json + 10 KB size guard, workflow lines ~123-140) is present but did not prevent the "State file not found" error in this run.

Context: the last 10 runs of this workflow (all schedule, 2026-12-22, ids 50958092300-50997909351) are conclusion=success. Those greens are consistent with attempt-2 retry masking the race — they do not evidence a fix.

## Corpus verdict

main branch: GREEN on latest runs (10/10 schedule successes on 2026-12-22) BUT the defect remains OPEN — no code fix on main (no sleep-90 wait; state-file error still occurring). Re-verify once a PR lands the Twirp sync wait (or equivalent) and a green run is re-checked without relying on attempt 2.

## Not done this tick

- Did not edit workflow YAML or open a PR (owner-authored PR required; this tick = re-verification + corpus verdict only).
- Did not merge other-seat PRs; did not touch leaked-key issues (#1917 stays open per owner directive).
- Did not rebuild INDEX.json or write data/*.json (generator-owned).
- Did not review badge-only backlog or queue items #2082, #2080, #2079, #2078, #1824, #1984, #1972, #1966, #1931, #1843.
