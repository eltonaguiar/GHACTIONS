# The 11 MASKED / SILENT_FAILURE rows: what is still masked on main, and the one fixed today

Re-read every defect verdict against current `main` (2026-12-10T01:40Z) by grepping each stored workflow for masking
constructs - `continue-on-error: true`, `|| true`, `|| echo`, `2>/dev/null`, `set +e`.

| workflow | verdict | masking lines on main | what they are |
|---|---|---|---|
| `claude-gainer-tracker` | SILENT_FAILURE | 16 → **fixed** | step 1 masked every crash as "No active picks" (see below) |
| `multi-asset-scanner` | MASKED | **10** (4 consecutive `continue-on-error: true`) | heaviest masking in the set |
| `meme-scanner-v2` | SILENT_FAILURE | 6 (3 `continue-on-error`, `|| true`) | |
| `worldclass-intelligence` | SILENT_FAILURE | 16 (2 `continue-on-error`, installs `|| true`) | |
| `pick-data-quality-gate` | MASKED | 2 (`continue-on-error` + documented `PICK_QUALITY_ENFORCE`) | known; fixing needs `backfill_provenance.py` first |
| `claude-gainer-ml-live` | MASKED | 2 | both are Discord notification `|| true` - not a data path |
| `blacklist-reconciler`, `cross-db-audit`, `gha-quality-framework`, `worldclass-pipeline` | SILENT/MASKED | **0** | masking is inside the script, or the verdict is stale |

## Fixed today: `claude-gainer-tracker`

Step 1 ran `python tp_sl_tracker.py || echo "No active picks to track"`. The script already prints
`[INFO] No active picks to track` and exits 0 on an empty book (`tp_sl_tracker.py:526-530`) - observed in run
`48441236402` at 00:37:36Z, with the `||` branch never taken.

So the `||` could only fire on a **crash** - import error, missing file, dead price API - and when it did, it printed the
reassuring message and the step exited **0**. A tracker that had stopped resolving picks (TP/SL never triggers, closed
book never grows, `claude_performance.json` never updates) looked identical to one with nothing to do, in the workflow
whose entire job is resolving picks.

PR **#1859** (merged `23c916020341`) removes the mask. Left alone deliberately: `cp ... 2>/dev/null || true` (files may
legitimately not exist) and the Discord notification `|| true` (notification, not data).

**Verified post-merge**, not asserted: run **`48451036604`** on main (sha `b0405717`), step 1 success:

```
[TRACK] 0 active picks / 0 total
[INFO] No active picks to track
```

Both lines are the script's; the `||` fallback no longer exists in the file. Any future crash now fails the step instead
of impersonating that message.

## The gate caught my own promotion

Promoting the row to GREEN_VERIFIED in INDEX while its `REVIEW-*` documents still said SILENT_FAILURE tripped
`check_verdict_consistency`:

```
::error::1 workflow(s) carry a GREEN_VERIFIED verdict while their own review documents state a defect verdict
claude-gainer-tracker   GREEN_VERIFIED   SILENT_FAILURE   pending=no   run ids cited: 3
```

The gate offers "verified post-merge" as the marker for this. My first validation run was on the **branch**, so writing
that marker would have been false - so I dispatched the workflow on `main` after the merge and cited **that** run instead.
Recorded because the shortcut was available and would have read identically in the corpus.

## Next candidates, in cost order

`multi-asset-scanner` (4 consecutive `continue-on-error: true`) and `meme-scanner-v2` (3 + `|| true`) are the largest
remaining masks on data paths. Neither is fixed here because removing a mask on a step that is currently failing turns
the workflow red, and each needs its failing step read first - the same work done for `claude-gainer-tracker` today.
