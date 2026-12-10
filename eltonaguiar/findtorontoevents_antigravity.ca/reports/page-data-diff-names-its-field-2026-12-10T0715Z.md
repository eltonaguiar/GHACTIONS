# `refresh_page_data.py --check`: "stale, 0 differences" was an unactionable verdict

## What broke

`Corpus validator` failed three times on `main` (06:40, 06:44, 06:45) with:

```
::error::data/workflows.json is stale against INDEX.json (0 difference(s)); run --write
```

A gate that says *stale* and names **zero** differences is worse than one that cannot fail: it blocks the deploy and gives
no lead.

## Cause

The file comparison is exact (`have == want`), but the human-readable diff walked a hardcoded key subset:

```python
for k in ("verdict", "category", "event_type", "priority_quadrant", "workflow_state"):
```

One peer edit had changed only `verdict_note` (`alpha-engine-live`, referencing #1918). Not in the list, so the exact
comparison failed while the named diff stayed empty.

## Fix

1. **Compare every key** (`set(r) | set(o)`), so a changed field is always named.
2. **Name the position**, not two long prefixes that look identical.
3. **Byte-offset fallback** when the exact comparison fails but no key differs, so the message can never again say
   "0 difference(s)".
4. Refreshed `data/workflows.json` from the current `INDEX.json` (the peer's note had not been rendered).

## Verified

| step | result |
|---|---|
| `--check` before refresh | rc 1, **names** `alpha-engine-live: verdict_note differs at char 240` |
| `--self-test` | rc 0 |
| `--write` then `--check` | rc 0, `460 rows match what INDEX.json generates` |
| full gate set (7 gates) | all rc 0 |

**Lesson:** a diff reporter with a hardcoded key list silently narrows what it can explain. Compare everything, then
summarise.
