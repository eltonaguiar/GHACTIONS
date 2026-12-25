# Tick T336 - PR #2751: hub_vintage_guard row identity + expiry fix

- **Unit:** PR #2751 (`fix(guard): row-set check survives id-less rows; expired rows and rolling publishers are not reversions (#2745)`)
- **Repo:** eltonaguiar/findtorontoevents_antigravity.ca
- **Head reviewed:** `3ecc67c933d4` on `fix/hub-vintage-guard-row-identity-expiry`, base main `8d0678123498`
- **Decision: APPROVE / merge recommended.** Both defects verified at T335 are fixed; no regression found. I did not merge it (owner's PR, not my seat).

## How verified (my own fixtures, not the PR's)
Head and main copies of `tools/hub_vintage_guard.py` fetched via `gh api contents?ref=`, each placed in a fresh temp git repo next to `alpha_engine/{active_picks_store,prune_active_picks}.py` (the guard imports them relative to its own `tools/` parent), then run end-to-end as `--stale-paths --ref origin/main --json-file <path>` against a committed origin/main blob and a modified working copy.

| scenario | main guard | PR head |
|---|---|---|
| A: 5 ATR-like id-less rows (symbol/strategy/source_system/entry_price/direction), local drops 2 live | rc 0, empty (no-op) | flags `drops 2 row(s)` |
| B: remote 10 rows, 3 with `expires_at` in the past, local prunes exactly those 3 | flags `drops 3 row(s)` | rc 0, empty |
| C: rolling publisher, local replaces 5 rows @3h with 5 rows @0h | flags `drops 5 row(s)` | rc 0, empty |
| D: stale overlay, remote rows newer than everything local holds | flags (marker vintage) | flags (marker vintage) - genuine reversion still refused |

Real data (blobs fetched at the refs named in the PR body):
```
incident 51f8bef9671c: local=51f8bef9671c^ remote=51f8bef9671c
  main  row_set_reversion -> None        (_row_keys: None / None)
  head  row_set_reversion -> (28, 39)    (_row_keys: 58 / 93)
prune c2eddcc936: local=13bc2b98da remote=c2eddcc936
  main  row_set_reversion -> (8, 0)
  head  row_set_reversion -> None
```
Both headline numbers reproduce exactly.

Tests: `tests/test_hub_vintage_guard.py` at head against head guard in a scaffold: **15 passed** (42s, pytest 9.2.0, Python 3.14). Same tests against the merged main guard: **5 failed, 10 passed** - the 5 new tests do pin the defects (matches the PR's mutation claim).

PR CI (own runs): all checks SUCCESS (test shards 1-3/3, guard x2, gitleaks PR diff, coverage ratchet, f821, conflict-marker-scan...); `Gitleaks tree + recent commits scan` SKIPPED. `mergeable` MERGEABLE at review time.

## Residual observations (non-blocking, none introduced by this PR)
- A file with no stamp fields at all is still never row-set judged: `row_set_reversion` returns None when `remote_newest` is None. Fixture: remote 4 id rows, local keeps 2 + adds 1, no stamps anywhere -> rc 0, empty. Same on main; unchanged by the PR.
- A file where no row has an id or composite field is still a no-op (documented in `_index_rows`).
- `_row_is_superseded` falls back to `local_horizon` for a stamp field the added rows do not carry. A dropped row older than an UNCHANGED row can therefore be treated as superseded: remote `[x last_checked -3h, y last_checked now]`, local `[y, z created_at -4h]` -> rc 0, empty; drop `y` from both sides and the same case flags `drops 1`. Main flags it. Corner case of the new heuristic, worth a follow-up test rather than a reject.

## Not done
- Did not merge #2751, did not push to its branch, did not touch `active_picks.json`.
- Did not review PR #2750 or #2749, nor issues #2741 / #2576 this tick.
