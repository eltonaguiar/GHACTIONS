# Refining wakeup 45: 83 of 140 are self-declared "markers only" — and what the other 57 are — 2026-12-09 (wakeup 46)

## Correction first
In wakeup 45 I sampled five reviews and reported that two cited no log line. **That was my regex, not the
reviews.** Measured across the population, **140 of 140 `SILENT_FAILURE` reviews cite a log line**, and 112 of
140 also cite a run id. The five-sample impression was an artefact of the pattern I used to detect a cited
line; the population measurement is the one to trust.

## The split that matters
The 140 `SILENT_FAILURE` reviews are not one claim. They carry their own confidence grade, and the grade
tracks whether the review is asserting a defect or flagging a marker:

| | n | confidence | on rows published GREEN_VERIFIED |
|---|---|---|---|
| self-described **"markers only"**, and asks *"confirm the step depends on the failing call"* | **83** | **all MEDIUM** | – |
| **asserts without that caveat** | **57** | **all HIGH** | **38** |

Class mix of the 57 HIGH-asserting reviews: **`module_not_found` 35**, `missing_file` 17, `traceback` 2,
`http_401_403` 1, `timeout` 1, `rate_limited` 1.

So the actionable set is **38 workflows**, not 124, and the dominant defect class is a missing Python module.

## The strongest single instance: `audit-dashboard`
Its HIGH-confidence evidence review (run `48128876395`, conclusion **success**, duration **6615 s = 110 min**)
quotes:

```
[WARNING] combined_confidence: DXY regime fetch failed (No module named 'yfinance') — gate disabled
[gatekeeper] ab_router import failed — A/B disabled: ModuleNotFoundError("No module named 'ml_gatekeeper'")
audit_dashboard/data/dashboard_data.json: cannot read ...
```

This is the workflow that builds the dashboard the whole project reads, and it is the most expensive thing
in the repo (74.3 min average, 110.2 min max, 76 runs, 27.27% failure). It concluded **success** while **two
gates that decide what appears were disabled** — the DXY regime gate and the A/B router.

By the corpus's own definition that is a `SILENT_FAILURE`, not a green run. The index publishes it
`GREEN_VERIFIED`; the review says otherwise; and the review's own text says it is a mechanical first pass.

## What I did NOT conclude
The obvious reading — "the workflow is missing a dependency" — is **wrong**, and I checked before writing it:

| check | result |
|---|---|
| `yfinance` in `requirements.txt` | **yes** |
| `PYTHONPATH` in the workflow | **set**, `${{ github.workspace }}` |
| `ml_gatekeeper/` in the repo | **exists**, with `__init__.py` |

So the import failures are **runtime**, not declaration. Two mechanisms are plausible and neither is proven:
1. the install steps are wrapped as `pip install … -q 2>/dev/null || true`, so a failed install continues
   silently and the feature degrades — the exact "masked step" shape the corpus exists to catch;
2. the failing imports happen in a subprocess that does not inherit `PYTHONPATH`, so the package is present
   and still not importable from there.

Distinguishing them needs the surrounding log context of that run, not one quoted line. I did not change the
workflow's dependencies: that would alter gate behaviour — which picks appear on the dashboard — on an
unproven root cause.

## What this changes about wakeup 45
- The gap is real but smaller and better characterised: **38** HIGH-confidence silent failures published as
  green, mostly `module_not_found`.
- The review layer is **better** than I credited: every one of the 140 silent-failure reviews cites a log
  line; the uncertainty is declared rather than hidden, with MEDIUM for markers and HIGH for assertions.
- The right next move is not blanket promotion but: take the 38 HIGH set, confirm each `module_not_found`
  against its workflow's install step, and promote only what holds up. That is a bounded, checkable task.
