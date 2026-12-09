# ci-tests: 60.73% red for one false positive and one stale artifact — 2026-12-09 (wakeup 84)

## Why this was the top of the worklist
`ci-tests` is the estate's largest waste line by a wide margin: **849 runs in the 7-day window, 60.73% failing,
14,106 total minutes** (~16 min/run across both matrix legs). The corpus page says "`ci-tests` is ~55% of waste" but
had no cause. It now does.

## The two failures, read from run 48243881228 (06:27Z, head `43d94599`)
Both matrix legs, 3.11 and 3.12, fail at the same step — `Run all tests (gating — known-drift quarantined)` — with
**exactly two** failing tests:

```
FAILED tests/test_holdout_power.py::test_committed_holdout_power_artifact_is_current
FAILED tests/test_panel_filename_guard.py::test_repository_is_clean
```

### 1. `test_repository_is_clean` — a false positive on a documented design (fixed)
`tests/test_panel_filename_guard.py:82`:

```
E   assert ['alpha_engin...e("=", "_"  )] == []
E     Left contains one more item: 'alpha_engine/fu_multi_trend.py:101 cache = os.path.join(CACHE,
      "%s_1d.csv" % sym.replace("=", "_"))'
```

The pattern really is there, but the file says why it is safe (docstring L41-43):

> Panels under `data/cache/hub_scan` are preferred … NQ=F and GC=F have no published panel, so their closes are
> fetched from yfinance and cached under `data/cache/fu_multi_trend` — **that cache is deliberately NOT in
> hub_scan, so a fetch here cannot change a published panel's first bar** (`tools/class_panel_pins.json`).

`CACHE = os.path.join(ROOT, "data", "cache", "fu_multi_trend")` (L67). `=` is only load-bearing in the *published*
panel filenames; a name built under a private cache directory cannot alias one. The guard's own documented escape is
the inline marker `# panel-filename-ok: <why>`, so the **code is unchanged** and the reason is recorded at the site.

**Verified with the guard's own scanner** (`tools/check_panel_filename_resolution.py`, the module the failing test
imports), on both versions of the file:

| file | `scan_file` result |
|---|---|
| before | `VIOLATION` at line 101, reason empty |
| after | exempt at line 101, reason `CACHE is data/cache/fu_multi_trend, deliberately outside …` |

Landed as `398cf2fc33e2`. Readback: marker present, `sym.replace("=", "_")` intact, 14,392 B.

### 2. `test_committed_holdout_power_artifact_is_current` — a stale artifact (not fixed)
A dict comparison, `assert mine == theirs`, differing only in
`real_candidates.C1.blocked_requirements` ("min_t on the 30% holdout (exit-date split): t 1.635 < 2.24 on 42…").
The committed report no longer matches what `tools/holdout_power_report.py` recomputes from current hub data. The
fix is to regenerate the artifact and commit it — a data commit, not a code change, and it needs a checkout with
the hub trade data, so it is **not** attempted from here. It is now the *only* obstacle to a green `ci-tests`.

## What this means for the estate
A single false positive plus a stale JSON kept the busiest gating workflow in the repo red on ~6 of every 10 runs,
for however long both have been true. Every PR in the window carried a red `ci-tests` check that was not reporting
a defect. That is the cost of a gate that is *correct in principle* (it caught a real class of bug) but has no
escape hatch in use where the design was deliberate.

**Follow-ups this creates:**
- Regenerate `test_holdout_power`'s artifact; that should be the last thing standing between `ci-tests` and green.
- Any other caller building a filename with `sym.replace("=", "_")` under a *private* cache should carry the same
  marker rather than trip the gate — the allowlist (`tools/panel_filename_allowlist.txt`) exists for whole files.
- `ci-tests` at ~16 min/run × 849 runs is still the largest minute consumer; with the failures gone, the failure
  minutes go with them, but the passing runs are the remaining cost.
