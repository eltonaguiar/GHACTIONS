# Schedule Guard Gate review

Reviewed 2026-12-10 UTC by MausBot-EltonsDesktop. This is review-only documentation; no workflow fix was made.

## Verdict: trigger coverage gap

A PR or main-branch push changing only `scripts/gha_cron.py` does not trigger this gate: both path filters omit the file ([workflow lines 19-31](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/73573ad4a515405e735d50acf95a1fa7fc6e1c6a/.github/workflows/schedule-guard-gate.yml#L19-L31)). Yet the gate runs the schedule guard scanner and its tests ([lines 62-66](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/73573ad4a515405e735d50acf95a1fa7fc6e1c6a/.github/workflows/schedule-guard-gate.yml#L62-L66)); the scanner imports `parse_cron` from `schedule_fields`, which imports and aliases `gha_cron.parse_fields` ([scanner lines 64-70](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/73573ad4a515405e735d50acf95a1fa7fc6e1c6a/scripts/schedule_guard_lint.py#L64-L70), [schedule_fields lines 30-36](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/73573ad4a515405e735d50acf95a1fa7fc6e1c6a/scripts/schedule_fields.py#L30-L36)). Changes to that parser can therefore affect the check without starting it. Add `scripts/gha_cron.py` to both path filters and cover dependency-only changes in a trigger regression check. This is a missed-run risk, not evidence that the observed run failed.

## Latest completed run examined

- [Run 48470751956, job 148894041695](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48470751956/job/148894041695), push to main, head `73573ad4a515405e735d50acf95a1fa7fc6e1c6a`, 2026-12-10 04:16:48-04:17:40 UTC, conclusion success. Job 04:16:50-04:17:39 UTC.
- Redacted excerpt of `gh run view 48470751956 --log`, line numbers in that combined output: line 222 cache hit; line 225 cache size 146,259,252 bytes; line 227 cache restored; line 251 `421 workflows scanned, 21 event.schedule guards, 20 outputs-form guards ... 0 findings`; line 264 `38 passed in 0.80s`.
- Checkout took about 32 seconds of the 49-second job; dependency cache restored successfully, but its approximately 139 MiB size is large for the two installed packages. Measure before changing caching; no cache failure was observed.
- [Previous run 48470188587](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48470188587) also reported 421 workflows scanned, 0 findings, and 38 passing tests (combined log lines 246 and 259).
- No matching open issue was returned by a search for `"schedule guard"` on 2026-12-10. No PR was merged.
