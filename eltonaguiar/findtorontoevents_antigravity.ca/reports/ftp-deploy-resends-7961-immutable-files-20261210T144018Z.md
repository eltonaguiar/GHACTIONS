# The FTP deploy re-sends 7,961 immutable files every run — PR #2063 stops that

**Measured 2026-12-10T14:40:18Z** from the deploy log of run `48504566889`.

## The defect, in counts

| | per run |
|---|---|
| `STOR` records | **9,167** |
| bytes sent | **485.4 MB** |
| distinct remote paths | 9,166 |
| files inside `run_<timestamp>` research dirs | **7,961** across **460** dirs |
| share of the transfer COUNT that is `run_<ts>` | **87%** |

Those 460 directories are timestamped research output. **Nothing rewrites a file inside `run_<ts>` after it is created**, so
re-sending them is pure waste — and because per-file latency dominates a 36-minute deploy far more than bytes do, the count
matters more than the 15.8% of bandwidth they represent.

## The fix, deliberately narrow

`ftp_upload()` now asks the server for the remote size and **returns without `STOR` when it already matches the local file** —
but only when the path is under a `run_<ts>` directory. **Why not apply it everywhere:** `dashboard_data.json` (21.4 MB),
`dashboard_payload.json` (29.6 MB) and the audit HTML are mutable. A size-equality skip there would serve a **stale** file
whenever two versions happen to share a byte length — a silent correctness failure traded for speed. The immutable path shape is
the only place where size equality implies identity.

Three properties that make it safe to land in a production deploy:

1. **Rollback without a code change:** `SKIP_IMMUTABLE_RESEND=0`.
2. **No new failure mode:** if the server exposes no `SIZE`/`MLST`, `ftp.size()` raises, is caught, and the file uploads as before.
3. **Measurable:** the deploy summary now prints `unchanged run_<ts> files not re-sent=N`, so the **next** run proves the effect
   instead of my asserting it.

YAML re-parses (1 job, `schedule` + `workflow_dispatch` intact), the inserted Python compiles, and `_is_immutable_run_path` was
exercised against `/a/run_20261210T1010Z/b` → `True` and `/a/xyz` → `False`.

## A process note worth keeping: a green YAML is not a landed edit

My first attempt at this patch **did nothing**. I matched on unindented `UPLOAD_COUNTS = {}` while the file holds those lines at
**10-space indent** inside the `run:` heredoc, so `str.replace` found no match and silently returned the input unchanged. The
YAML still parsed and still reported 1 job — and my change-detector printed "helper: True" because it was matching the **call
site** I had inserted separately, not the definition I had not.

Caught by grepping the result for `SKIP_IMMUTABLE`: **one** occurrence (the call) where there should have been three. Re-applied
against the true indentation; now 1407/1415/1418/1463 all present.

**Rule:** after a string-level edit, assert the *specific new text exists*, not that the file changed and still parses. Editing a
workflow's embedded Python by string replacement has no type checker to catch a no-op.

## Validation run still pending

`48567443938` (#2053's fix) was at **step 13/62** at this timestamp, **14 minutes** into a step that takes 29-33 — so step 55 is
~15 minutes away. Nothing in this report claims #2053 works yet.

**Open PRs:** #2062 (batch MySQL inserts, cuts step 55 from ~15 min to seconds), #2063 (this — 87% of the deploy's STORs).
