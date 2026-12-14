# badge-only T180 — full-suite-timing

- workflow file: `.github/workflows/full-suite-timing.yml` (id 445117792)
- run: 49257653508 (schedule), created 2026-12-14T09:45:52Z
- verdict: **SILENT_FAILURE**

```
2026-12-14T09:47:21.3162047Z | pytest summary | `10 skipped, 1 error in 15.41s` |
```

SILENT_FAILURE: green badge (job continue-on-error: true) while measurement exited 3 (no measurement). Log: collection aborted yes (1 error); environment ModuleNotFoundError in tests/test_incubator_gate_contract.py: "No module named incubator.shared_infra; incubator is not a package"; [timing] exit code 2, wall clock 17.3 s, failures=1. Same abort 49094043933 (10 skipped, 1 error in 16.84s) and 48959067634 (14.99s). Last good measurement 48756721915 (2026-12-11 09:43Z): 12 failed, 10585 passed, 484 skipped, 2 xfailed, 1 xpassed in 301.60s (5m05s). Test file + incubator/shared_infra added same day 2026-12-11T19:52:29Z in 22e31de5 (#2180). Consistency guards sees the same 1 collection error (11270 collected / 1 error) but tolerates it and still runs 147 selected. Local collect at HEAD 3995f45a collects 13 tests, so CI path/import shadowing. Issue #2296 filed.
