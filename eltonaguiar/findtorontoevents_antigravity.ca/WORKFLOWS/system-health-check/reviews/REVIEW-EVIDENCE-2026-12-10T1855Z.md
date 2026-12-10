# system-health-check — GREEN_VERIFIED with a WARNING verdict (2026-12-10)

**Verdict: GREEN_VERIFIED**  
All subsystems report OK, the health verdict is `WARNING` with `critical_count=0` (so the fail-on-critical
step correctly passes), and the report is committed, pushed and uploaded as an artifact.

## Run under review

- run id: `48619919521`  event: `schedule`  branch: `main`  conclusion: `success`
- created `2026-12-10T18:45:14Z`; push succeeded on attempt 3

## Cited log (verbatim, timestamped)

```
2026-12-10T18:46:25.1903747Z   data_pipeline: OK
2026-12-10T18:46:25.1904094Z   core_modules: OK
2026-12-10T18:46:25.1904379Z   imports: OK
2026-12-10T18:46:25.2612213Z health verdict: status=WARNING critical_count=0
2026-12-10T18:46:51.6798107Z    c12d489c7..4cb89c540  HEAD -> main
2026-12-10T18:46:51.6798623Z Pushed successfully on attempt 3
2026-12-10T18:46:55.3753390Z Artifact health-report-2394 has been successfully uploaded! Final size is 2003441 bytes.
```

## What the conclusion says vs what the log shows

Two independent artifacts prove the run did work: a main commit and a 2.0 MB health artifact. The
status token is `WARNING`, not `GREEN`; nothing in the log says which check produced the warning, and
`FAIL_ON_CRITICAL` is empty so only criticals fail the job. Recorded rather than smoothed over: a
WARNING that persists unexamined becomes the new baseline.

## What the next run must show

Either `status=GREEN` or a named warning source. If `critical_count` starts rising while the job stays
green, the gate is mis-wired.
