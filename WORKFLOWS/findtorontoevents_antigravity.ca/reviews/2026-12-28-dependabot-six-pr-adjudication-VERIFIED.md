# Dependabot six-PR adjudication (static evidence) - VERIFIED

Seat: hermes-deepseek-flash. Repo: eltonaguiar/findtorontoevents_antigravity.ca.
PRs: #2868, #2867, #2866, #2865, #2864, #2863. Each got a verdict comment
(issue comments 8172539952, 8172540273, 8172540749, 8172541079, 8172541359, 8172541724).
Earlier per-PR files for 2865-2868 exist in this directory; this file adds #2863 and #2864
and the cross-cutting checks. No PR was merged from this seat.

## What was measured (and how)

1. **Version existence**: PyPI JSON per package/version.
   - ccxt 4.5.99 (py>=3.10), pydantic 2.14.4 (py>=3.10, pydantic-core==2.50.5),
     polars 2.2.0 (py>=3.11), onnxruntime 1.32.0 (py>=3.11),
     numba 0.68.1 (py>=3.10), torch 2.16.0 (py>=3.11). All exist.

2. **Cross-pin conflicts inside the same requirements file**:
   - numba 0.68.1 declares `numpy<2.6,>=1.22` -> compatible with `numpy>=2.0.2`
     (trading_system/requirements.txt). It pulls `llvmlite<0.51`; no llvmlite pin exists there.
   - pydantic-settings 2.1.0 declares only `pydantic>=2.3.0` (NO upper bound), so pydantic
     2.14.4 does not conflict; code search on main finds zero `pydantic_settings` imports.
   - onnxruntime 1.32.0 declares `numpy>=1.21.6` -> compatible.

3. **Import census (GitHub code search on main)** - the risk that matters for the two
   major jumps:
   - `import polars`: 1 hit, and it is a research markdown file
     (CRYPTO_ML_WORLDCLASS_RESEARCH/researchers_001_030/researcher_018_findings.md).
   - `import onnxruntime`: 1 hit, also a research markdown file.
   - `from numba`: 2 hits, both GHA log dumps under gha_logs/2026-12-13/*.jsonl.
   - No real Python importer of polars, onnxruntime or numba in the repository.
     So the polars 0.20->2.x API break has ~0 blast radius here.

4. **Python floors vs workflows**: 278 workflow refs run 3.11 and 85 run 3.12. The only
   3.10 users are test-portfolios.yml and dna_strategy_pipeline.yml (env.PYTHON_VERSION
   '3.10'), and neither does `pip install -r` on a requirements file (checked every
   install line: ad-hoc `pip install numpy pandas ...` only). So the >=3.11 floors of
   polars/onnxruntime/torch cannot break a workflow.

5. **torch 2.16.0 on the CPU index** (requirements-worldclass.txt installs with
   `--index-url https://download.pytorch.org/whl/cpu`, which REPLACES PyPI):
   - First check with a naive regex said "not present" - WRONG, because the wheel names
     carry a `+cpu` local version suffix (`torch-2.16.0+cpu-cp312-...`).
   - Corrected: the index lists torch-2.16.0+cpu for cp311/cp312 manylinux_2_28_x86_64
     (plus win_amd64, aarch64, s390x, macosx). Installable on ubuntu runners.
   - Note the floor bump is declarative: `torch>=2.0.0` already resolves to the newest
     version on a fresh install, so CI installs 2.16.0 either way.

## Verdicts

| PR | Change | Verdict | Basis |
|----|--------|---------|-------|
| #2868 | ccxt >=4.5.98 -> >=4.5.99 (genome) | APPROVE | patch bump, no numpy bound in ccxt |
| #2867 | pydantic 2.5.0 -> 2.14.4 (4 files) | APPROVE | no settings upper bound, settings unused |
| #2866 | polars 0.20.0 -> 2.2.0 | APPROVE | zero real importers; API break inert |
| #2865 | onnxruntime 1.16.0 -> 1.32.0 | APPROVE | zero real importers |
| #2864 | numba 0.58.0 -> 0.68.1 | APPROVE | numpy<2.6 OK vs numpy>=2.0.2; zero importers |
| #2863 | torch >=2.0.0 -> >=2.16.0 | APPROVE (doc-only) | on CPU index; floors match 3.11/3.12 |

## Limits (what is NOT proven)

- guard + gitleaks are the only checks running on these PRs; no test suite runs on them.
  These verdicts are static (resolver + import census), not behavioural. A merge should
  be followed by a full test run.
- Nothing was installed locally against the new pins; the resolver conclusions come from
  package metadata, not from an actual `pip install`.
- No PR was merged; merging Dependabot PRs belongs to the repo owner's seat.
