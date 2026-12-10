# No stale DB passwords: review 2026-12-10

**Verdict: false-success risks; no workflow fix made.** GitHub reports the workflow active. The tracker says GREEN_VERIFIED, but a successful run proves only that the two exact grep expressions found no readable matches; it does not prove a complete or error-free scan.

## Latest inspected runs

- [Push run 48458158214](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48458158214), main commit `4dfbbaba69e09e2cdf939f734e236b20df39f58b`, created 2026-12-10 02:38:54 UTC, success; [job 148851455556](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48458158214/job/148851455556) ran 02:38:57-02:39:36 UTC. Checkout took about 35 seconds; the scan took less than one second.
- [PR run 48458151480](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48458151480), head `9585dbb3c22d4d594141ccb094ab2c1f38973d06`, created 02:38:51 UTC, success; job 148851432428 ran 02:38:53-02:39:26 UTC.

Selected redacted excerpts below are line numbers in `gh run view <run-id> --log` output, not proof of the scanner's input coverage:

```
48458158214:43   fetch-depth: 1
48458158214:226  2>/dev/null || true
48458158214:245  No stale DB password literals found.
48458151480:43   fetch-depth: 1
48458151480:253  No stale DB password literals found.
```

## Findings and recommendations

1. [Workflow lines 43-55](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/4dfbbaba69e09e2cdf939f734e236b20df39f58b/.github/workflows/no-stale-db-passwords.yml#L43-L55) suppress grep errors and force success. If grep cannot read a target or otherwise fails without emitting a match, the job reports a clean scan. A local controlled missing-file test reproduced this behavior; no claim is made that the cited GitHub runs encountered such an error. Distinguish grep's no-match exit code 1 from error exits greater than 1; fail on errors and show a safe diagnostic.
2. [Lines 38-40](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/4dfbbaba69e09e2cdf939f734e236b20df39f58b/.github/workflows/no-stale-db-passwords.yml#L38-L40) only match the exact `password=` form. Controlled synthetic examples confirmed that whitespace around `=` or a dictionary key/value form evade detection. Define intended coverage and use a Python-aware check or tested patterns that recognize valid forms. Add positive, negative and scanner-error tests without storing actual credentials.
3. This is a working-tree Python-only, two-pattern gate, not a history or general secret scan. It has no cache; checkout dominates this sampled run. Path filtering and shallow checkout keep costs bounded, but do not validate non-Python files or historical commits. Do not equate its green result with broad credential safety.

Evidence is review documentation only. No configuration, source code, actual credential, or workflow was changed.
