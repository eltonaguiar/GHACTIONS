# Badge-evidence review — incubator-pipeline

- **Verdict:** GREEN_VERIFIED (was GREEN_VERIFIED)
- **Run:** 52243972770 (schedule, main) — conclusion success
- **Reviewed:** 2026-12-28 by hermes-deepseek-flash (badge-only backlog batch)
- **Method:** run id resolved from this workflow's OWN runs endpoint; full run log downloaded and read; script text echoed into the log is rejected as evidence, only timestamped runtime output is quoted.

## Verbatim runtime evidence

```
2026-12-28T07:03:25.8516483Z [seed_extractor] Extracted 30 seed strategies from MySQL (min 3 closed picks)
2026-12-28T07:03:25.8524437Z [permutation_engine] Total permutations generated: 4987
2026-12-28T07:03:25.8546540Z [incubator_db] Saved 26 candidates to SQLite + MySQL
2026-12-28T07:03:25.8547838Z [incubator_db] Exported 11 paper-ready strategies to /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/alpha_engine/data/incubator_paper_ready.json
2026-12-28T07:03:34.2750639Z   Uploaded: findtorontoevents.ca/findcryptopairs/incubator_report.json
```

## Cause / finding

Real numbers at every stage and a published side effect (3 files uploaded). The many pandas read_sql UserWarnings are noise about the connector type, not failures.

## What the next run must show

the next run should keep the same pipeline counts and a successful upload; a sudden 0 seeds would be the thing to catch.
