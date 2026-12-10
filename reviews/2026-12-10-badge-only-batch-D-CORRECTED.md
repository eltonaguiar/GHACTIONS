# Badge-only greens, batch D — re-adjudicated against the run logs (2026-12-10)

A delegated reviewer (model `auto`) graded 8 badge-only green scheduled workflows. **Six of the eight verdicts did not survive
verification.** Every row below was re-checked by pulling the run log and quoting a runtime line (timestamped, not Python
source echoed into the log).

| workflow | delegated verdict | VERIFIED verdict | deciding runtime line | run |
|---|---|---|---|---|
| `audit3-ledger` | GREEN_VERIFIED | **PARTIAL_PUBLISH** | `::warning title=audit3::FTP credentials absent — page committed but not deployed` | 48547958143 |
| `deploy-battleground-ftp` | SILENT_FAILURE | **GREEN_VERIFIED** | `##[warning]skipped 26 unchanged file(s) on findtorontoevents.ca` (all 26 unchanged on BOTH hosts -> idempotent no-op, nothing to upload) | 48576653651 |
| `deploy-findcryptopairs-ftp` | GREEN_VERIFIED | **GREEN_VERIFIED** (run id unverified) | `findtorontoevents.ca/findcryptopairs/ deployed (6 HTML, 5 API)` | 48547564616 |
| `dna_strategy_pipeline` | SILENT_FAILURE | **GREEN_VERIFIED** | `Auto-registration complete: {'registered': 60, ...}` + `Results saved: genome/results/evolved_population_20261210_124201.json` + `Artifact ... 2188 files, Uploaded bytes 7246189` | 48548131877 |
| `dxy-state-update` | INSUFFICIENT_EVIDENCE | **GREEN_VERIFIED** | `[dxy-state-updater] DXY=104.949 SMA20=104.193 5d=-0.09% -> trend=NEUTRAL` / `[main a046fdc5] chore: dxy-state-update [skip ci]` / `Pushed successfully on attempt 1` | 48561925286 |
| `dynamic-universe` | PARTIAL_PUBLISH | **GREEN_VERIFIED** | `[main 4320d33b] Dynamic universe update: 50 dynamic + 120 core = 170 total [skip ci]` then `Push failed on attempt 1, backing off 4s...` -> **`Pushed successfully on attempt 2`** | 48566746522 |
| `edge-decay-check` | INSUFFICIENT_EVIDENCE | **GREEN_VERIFIED** | `Wrote audit_trail/data/edge_decay_report.json` + `Artifact edge-decay-report ... Final size is 311 bytes` | **48494559613** (delegated reported 48561925286, which is dxy's run) |
| `edge-stability-daily` | INSUFFICIENT_EVIDENCE | **GREEN_VERIFIED** | `INDEX_STOCK verdict=MIXED n=442 PF=1.19 WR=43.9% Sharpe=0.05 -> edge_stability_INDEX_STOCK.json` / `[main 2ce69bfc] chore(edge-stability): daily refresh` / `Pushed successfully on attempt 1` | 48449200123 |

## The four failure modes this batch produced

1. **Wrong run id reused across workflows.** `edge-decay-check` was adjudicated from `48561925286`, which is
   `dxy-state-update`'s run — so its "deciding line" belonged to a different workflow entirely. Always resolve the run id
   from the workflow's OWN runs endpoint, never from a neighbouring workflow in the same batch.
2. **Quoting echoed source as log evidence.** `deploy-battleground-ftp`'s quoted line came from the Python script printed
   into the log (`print("findtorontoevents.ca FTP credentials not set, skipping")`, `ftp.storbinary(...)`), not from what the
   job did. Rule: a deciding line must be a timestamped runtime line that is not `print(`/`def`/`#`/`f"`.
3. **Treating a retry as a failure.** `dynamic-universe` logged `Push failed on attempt 1` and then
   `Pushed successfully on attempt 2` seven seconds later. A retry message is not a verdict; the terminal line is.
4. **Treating a commit line as the product.** `dxy-state-update` and `edge-stability-daily` both had real work plus a commit
   and were still graded INSUFFICIENT_EVIDENCE.

## Consequences

- These 8 rows are corrected here; the tracking sheet should carry the VERIFIED column, not the delegated one.
- Do not use the `auto` route for log adjudication. It is fine for enumeration and file classification; on this task it was
  **2/8 correct**, and its errors were not random — they were the three documented traps (source-echo, retry, inherited id)
  plus a fabricated run id.
