# badge-only T180 — forward-observations-ingest

- workflow file: `.github/workflows/forward-observations-ingest.yml` (id 424166127)
- run: 49290290062 (schedule), created 2026-12-14T12:50:59Z
- verdict: **GREEN_VERIFIED**

```
2026-12-14T12:51:45.1900723Z this run: admissible=1 added=0 duplicates=1
```

Ledger rows=493 (H-119 440, H-2026-11-19-03 18, H-2026-11-19-06 1, -02 9, -01 3, -07 20, -05 2); script prints "1 of 1 admissible rows were already in the ledger - 0 new row(s) could have been written this run" — duplicates only, by design (assert n_admissible>0 passes). No commit expected.
