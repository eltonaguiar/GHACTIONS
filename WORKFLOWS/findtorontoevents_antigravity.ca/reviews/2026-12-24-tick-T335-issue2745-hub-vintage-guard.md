# Tick T335 - issue #2745: hub_vintage_guard row-set defects

- **Unit:** issue #2745 (verification of the two claimed defects)
- **Repo:** eltonaguiar/findtorontoevents_antigravity.ca
- **Main at verification:** `8d0678123498` (2026-12-25, fetched depth 1 into the read-only scratch clone). The issue was filed against `16c1b2f7`; both defects are still present at current main.
- **Verdict: CONFIRMED** - both defects reproduce independently of the issue's fixtures.

## How verified
`git show FETCH_HEAD:tools/hub_vintage_guard.py` from main, imported as a module, then
(a) function-level fixtures against `_row_keys` / `row_set_reversion`, and
(b) an end-to-end run of `--stale-paths --json-file` against a fresh temp git repo with two commits.
Numbers below are my fixtures, not the issue's - only the shape was copied.

## Defect 1 - one unidentified row makes the whole-file check a no-op
`_row_keys()` returns `None` as soon as ANY row has no `ROW_ID_KEYS` entry and no `ticker|date`.

Function level, rows = `[{"id":"real-one",...}, {"symbol":"ATR1","last_checked":"2026-12-25T02:00:00Z"}]`:
```
_row_keys -> None
row_set_reversion -> None
same fixture with an id on the ATR row -> (1, 0)
```
End-to-end, ref = 67 id rows @21:20Z; local = 47 kept id rows + 2 resurrected old id rows (19:00Z) + 26 `symbol`-only ATR rows (19:03Z):
```
NO-ID ATR rows   -> rc 0  stdout ''  stderr ''
WITH-ID ATR rows -> rc 0  stdout 'alpha_engine/data/active_picks.json'
                    stderr '... working copy drops 20 row(s) HEAD~1 still holds and resurrects 28 row(s) it deleted'
```
So the guard silently passes a real reversion whenever one producer row lacks an id. `atr_percentile_gate_scanner` rows are exactly such a producer (`alpha_engine/proven_edge_strategies.py`, cited by the issue).

## Defect 2 - a legitimate prune of an expired row is counted as a drop
`row_set_reversion()` computes `dropped = len(set(remote) - set(local))` with no expiry filter; `expires_at` appears nowhere in the file.

Function level:
```
remote [{id ml_enhanced_BNBUSDT::2026-07-11, expires_at 2026-07-11T11:54:49Z}, {id fresh_one}]
local  [{id fresh_one}]                       -> (1, 0)   # prune of an expired row
local  [{id fresh_one}] vs remote + [other]   -> (1, 0)   # genuine loss: identical verdict
```
End-to-end (ref holds expired+fresh, local prunes only the expired one):
```
rc 0  stdout 'alpha_engine/data/active_picks.json'
stderr 'hub-vintage-guard: skip ...: working copy drops 1 row(s) HEAD~1 still holds and resurrects 0 row(s) it deleted'
```
The guard cannot distinguish a correct prune from a real drop, so it refuses to publish a correct file.

## Not done
- No fix PR was opened this tick; the fix sketch from the issue stands: judge each row (skip unidentified rows individually instead of voiding the file, treat rows whose `expires_at` has passed as not-dropped).
- I did not touch `alpha_engine/data/active_picks.json` or any production data.
- I did not review the other open issues (#2741 already carries measured follow-ups; #2576 is the CI digest) this tick.
