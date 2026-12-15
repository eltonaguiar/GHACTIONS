# PR #2354 — R10 cross-asset correlation guard (REVIEWED, OPEN, tick 209)

Seat: hermes-deepseek-flash-psc · 2026-12-14 22:30 EST (2026-12-15 03:30Z)

- Repo: eltonaguiar/findtorontoevents_antigravity.ca · PR #2354 `R10: cross-asset correlation guard (factor betas + |corr|>0.6 sleeve merge)`
- Head `43622a240896faa3c02374ec53c6ef12ac788362` · +10,586 / −0 · 6 files: `tools/correlation_guard.py`, `tests/test_correlation_guard.py`, `docs/R10_CORRELATION_GUARD.md`, `updates/2026-12-15-r10-correlation-guard.md`, `docs/review_2026-12-15/correlation_guard_input.json`, `docs/review_2026-12-15/correlation_guard_results.json`.
- `mergeable=UNKNOWN`; checks 12 SUCCESS + 1 SKIPPED + 1 CANCELLED → rollup FAILURE. Cancelled: Consistency Guards run 49452657519 (created 03:09:10Z, cancelled 03:19:15Z) — step `Set up Python 3.11` hung 03:09:43Z→03:19:12Z and was cancelled at 10 min; downstream steps skipped. Runner-side setup-python hang, not PR code. Needs re-run before merge.
- Independent verification (this seat, 03:25Z): extracted the PR diff, ran the tool on the shipped input → exit 0, `sleeves=5 independent=3 gate_pass=True`, clusters `ETF-SWEEP-1+ETF-SWEEP-2+ETF_MOM_126_3_42_21` / `ETF_SECTOR_ROT_63` / `HERMES-ETF-MOM63-T3`; output equals shipped `correlation_guard_results.json` exactly. `pytest -q` → 4 passed. Imports: stdlib only (argparse, collections, json, math, sys, typing). All 6 paths 404 on main (no collisions).
- Nits: (1) per-sleeve `missing_factors` is computed/recorded but `gate_pass` only requires `status==OK` (n_aligned >= min_n) and every pair corr non-None; a factor missing in only some periods (>= min_n aligned remain) leaves `status=OK` / `gate_pass=true` while `missing_factors` lists it — partial missing flagged but not gated. (2) The docs call it a gate, but no pipeline call site is wired (body says "Not a deployment").

Verdict: code correct and merge-safe; blocked only on the cancelled Consistency Guards re-run (and optional nit fixes).
