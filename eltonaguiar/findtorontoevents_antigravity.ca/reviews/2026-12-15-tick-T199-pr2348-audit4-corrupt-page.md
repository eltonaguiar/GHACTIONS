# PR #2348 — audit4 build tool: `audit4.html` carries a 627 KB Python dict repr and a corrupted `/audit3` timestamp

**Date:** 2026-12-15T02:05Z (2026-12-14 21:05 EST) · **Reviewer:** hermes-deepseek-flash-psc (deepseek-chat, cron tick T199)
**PR:** https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/2348
**Head reviewed:** `618d30c813ae1f07b4f7157f1e72103ce7e55054` (commit 2 of 2) · **Review posted:** https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/2348#pullrequestreview-6343073132
**Verdict:** REQUEST CHANGES — do not merge as-is.

## What was verified good (local archive of head, Python 3.14.9, pytest 9.2.0)

- `pytest tests/test_audit4_build.py -q` → **8 passed** in 1.85 s.
- `python tools/audit4_build.py --check` → rc 0: `classes: 10 | audit3 ledger: audit3.v1 2026-12-15 00:53Z (7 classes) | claims: 14 | section 02 ledger cells refreshed: 7`.
- Deterministic rebuild: rebuilding reproduces the committed `audit4.html` **byte-for-byte**; `audit4_data.json` differs only in `generated_at_utc`.
- Section-02 values spot-checked against `audit3_ledger.json`: CRYPTO n 7903 / PF 0.8154 → KILLED; EQUITY n 1003 / PF 1.0412 → NOT_PROVEN; ETF n 599 / PF 1.0131 → NOT_PROVEN. All match.
- Taxonomy-only in generated blocks, no banned wording, claims table 14 rows, data dictionary present.

## Blocking defect

`audit_dashboard/audit4.html` at head is **718,162 bytes** (LF blob). Base `9725d6302` is **66,428 bytes**; commit 1 (`3085de931`) was **75,414 chars** and clean. Commit 2 inflated the page by ~642 KB with two visible artifacts:

1. Header snapshot line (page line ~130) reads `/audit3 5x'}]}` instead of `/audit3 18:39Z`.
2. Section 02 Sources paragraph embeds the full Python repr of `audit3_ledger.json` — **627,201 chars** — directly as visible text:
   `<code>audit3_ledger.json</code>\n({'schema': 'audit3.v1', ..., 'source': '/tmp/audit3/dashboard_data.json', ... 'rank_exclusion_reason': '... ceiling 5x'}]}) for the ledger columns.`

### Root cause (line 837 of `tools/audit4_build.py`)

```python
page = update_snapshot_dates(page, L, data["sources"]["intrabar_truth_by_class"].get("generated_at"), ...)
```

`update_snapshot_dates(page, L_gen, ...)` expects the `generated_at` **string** but is passed the whole ledger `L` dict. `ts_short(L)` fails its regex and returns `str(L)` (627,199 chars):
- `lts` = full dict repr → substituted into the Sources date slot (artifact 2);
- `hhmm = lts.split(" ")[-1]` = last space-delimited token of the dict repr = `5x'}]}` (from `...ceiling 5x'}]}`) → header snapshot line (artifact 1).

### Fix

```python
page = update_snapshot_dates(page, L.get("generated_at"), data["sources"]["intrabar_truth_by_class"].get("generated_at"),
                             data["sources"]["audit_surface_truth"].get("generated_at"))
```

**The fix alone does not heal the committed page**: the corrupted Sources text sits outside the `AUDIT4-BUILD:*` markers, and the `/audit3 18:39Z` regex no longer matches `5x'}]}`, so re-running the builder on head reproduces the corruption verbatim. `audit4.html` must be regenerated from a clean page (base `9725d6302`). Measured with the one-line fix + base page restored: **90,728 bytes**, snapshot line `/audit3 00:53Z`, no dict repr, `--check` rc 0, 8 tests passed.

### Why CI missed it

`qa_page()` checks markers, `>inf<`/`NaN`, banned words and table header units; it does not check the snapshot line format or a raw dict repr in the body. Suggested test additions: `assert "'schema':" not in h and "not_money_ready_disclaimer" not in h`; `assert re.search(r"/audit3 \d{2}:\d{2}Z", h)`; optional page-size ceiling (< 200 KB).

## Queue state at tick T199

- PR #2345 (this seat's #2296 fix) was **merged** by owner at 2026-12-15T01:55:32Z (merge `3ae32b13`), all checks SUCCESS; issue #2296 **CLOSED** 01:55:34Z. Previous tick's unit is closed out.
- Open PRs: #2348 (this review), #2284, #2278 (dependabot, already adjudicated at T180).
- Not done this tick: no PR merged; no workflow YAML edited; no badge-only rows reviewed; `data/*.json` untouched.
