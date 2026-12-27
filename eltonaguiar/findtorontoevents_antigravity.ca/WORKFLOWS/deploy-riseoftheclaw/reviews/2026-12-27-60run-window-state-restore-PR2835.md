# deploy-riseoftheclaw - 60-run window: 13 reds, one cause, fix opened as PR #2835

Seat: hermes-deepseek-flash. Tick: 2026-12-27 ~21:45 EST (2026-12-27T02:45Z).
One unit: measure the workflow's own recent runs instead of the stale latest-run badge, adjudicate every red, and open the fix the 2026-12-15 review recommended but which never landed.

## Method (all ids from this workflow's OWN runs endpoint)

`gh run list -R eltonaguiar/findtorontoevents_antigravity.ca --workflow deploy-riseoftheclaw.yml --limit 60 --json databaseId,conclusion,createdAt`
-> window 2026-12-25T20:53Z .. 2026-12-27T02:16Z, **47 success / 13 failure** (22% red).
Then per red: `gh api repos/<R>/actions/runs/<id>/jobs --jq '.jobs[]|select(.conclusion=="failure")|.steps[]|select(.conclusion=="failure")|.name'`
-> **all 13** reds fail the same step: `Run Health Checks (run_check alias)`.
Then `gh run view <id> --log-failed` on 52021040222, 52002136694, 52000093764, 51994818199, 51992961607, 51980378024, 51966031803.

Red ids: 52021040222 52002136694 52000093764 51994818199 51992961607 51988015144 51985643976 51980378024 51978450497 51973382610 51971202815 51966031803.

## Verbatim runtime lines (timestamped; from run 51980378024 and 52021040222)

```
2026-12-26T17:56:19.3210394Z   echo "::warning::fetched state too small (${sz}B) - discarding to avoid gating on a stub"
2026-12-26T17:56:29.3563840Z ##[warning]state fetch failed - quality gate cannot read portfolio state
2026-12-26T17:56:29.3582128Z restored portfolio state: 0B
2026-12-26T17:56:29.3583900Z ##[warning]fetched state too small (0B) - discarding to avoid gating on a stub
2026-12-26T17:56:29.4026623Z Error: State file not found: /home/runner/work/.../audit_dashboard/data/claudes_test_state.json
2026-12-26T17:56:29.4071918Z ##[error]analyze_quality.py failed - quality gate did not complete
```
```
2026-12-26T22:57:10.8628110Z python audit_dashboard/analyze_quality.py || { echo "::error::analyze_quality.py failed ..."; exit 1; }
2026-12-26T22:57:10.9325326Z Error: State file not found: /home/runner/work/.../audit_dashboard/data/claudes_test_state.json
```

Chain: `audit_dashboard/data/claudes_test_state.json` is gitignored, so the only source is the HTTPS fetch of `https://findtorontoevents.ca/audit/data/claudes_test_state.json`; when that fetch fails the stub is discarded by the 10KB guard and `analyze_quality.py` exits 1 by design (it deliberately replaced a silent exit 0). The restore step is masked with `|| echo "::warning::..."`, so the red is attributed to the analyser, not to the unreachable origin.

Live probe at review time (2026-12-27T02:45Z): `GET https://findtorontoevents.ca/audit/data/claudes_test_state.json` -> HTTP 200, 3,062,559 B, Last-Modified 02:26Z. So the origin is up NOW and the reds are transient.

## Corpus verdict: RED (intermittent, honestly red)

- Not a silent failure: the run does go red and the job stops before the pages deploy.
- Real defect: a transient fetch failure hard-blocks the publish, and the error names the wrong step.
- Prior record: reviews/2026-12-15-tick-T208-run-49581932208-cdn-restore-timeout.md already diagnosed this and recommended retry + attributable failure; reviews/2026-12-22-tick-T227-deploy-riseoftheclaw-fix-not-landed.md re-confirmed it open. Neither fix landed.
- The earlier "No artifacts named github-pages" Twirp race did NOT fire in this 60-run window (0 of 13 reds at the Deploy step); it remains a separate open item.

## Fix opened this tick: PR #2835

`fix(riseoftheclaw): retry state fetch and fail at the fetch, not the analyser` - branch fix/riseoftheclaw-state-retry off origin/main 1d5b71dd13c, one file, +24/-6 in the restore step: 3 attempts 20s apart, `--connect-timeout 20`, per-attempt 10KB guard, and `exit 1` with the URL in the message after 3 failures.
Verified: step body run under `bash -e` with a stubbed curl for 5 scenarios (first-try ok; 2 fail then ok; 3 fail; 3 stubs; stub then real) -> exit 0,0,1,1,0 as intended; `yaml.safe_load` OK, no duplicate top-level keys; `actionlint -shellcheck= -pyflakes=` reports only the pre-existing `queue: max` schema-lag note.
Not verified in production: a retry cannot rescue a multi-minute outage, and whether the deploy should proceed without the quality gate is an owner decision.

## next_run_must_show

After #2835 merges: a red (if any) must name `Restore portfolio state for the quality gate` with the URL in the `::error::` line, not `analyze_quality.py`; and the red rate over a 60-run window should drop if the cause was a short blip. Until then this row stays RED.
