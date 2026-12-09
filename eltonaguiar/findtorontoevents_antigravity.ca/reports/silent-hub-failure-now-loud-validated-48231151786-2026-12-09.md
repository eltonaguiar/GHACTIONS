# The silent hub failure is loud now — validated on a real run — 2026-12-09 (wakeup 43)

## What was broken
`strategy-exploration.yml` published `SUCCESS` while the hub did not move. Run `48222099705` (head
`f44ad5d4`) concluded green with `docs/strategy_hub/strategies_hub.json` still at
`generated_at 2026-12-08T12:15:39Z` and 296 rows, ~16 h stale. The commit it produced (`51c945ce`) carried
nine files and no hub. The cause: `regen_ok` was initialised **true** before the guard branch, so a guard
that never executed (`hub_canonical` false) left `regen_ok` reading as a pass.

`14a6246f` moved the initialisation to `regen_ok=false` before the branch — default-deny.

## Validated: run `48231151786`
| | |
|---|---|
| head | `14a6246f` (carries the pre-move 10.7 anchor) |
| result | **completed / failure**, 51 min |
| failing step | `Run-level verdict (panel freshness, benchmark window, hub regenerated)` |
| steps before it | Set up · checkout · Python · deps · **Run exploration** · **Freshness + anchor gates** · **Commit updates** — all `success` |

The job log, verbatim (ANSI and timestamp prefix stripped):

```
##[error]strategies_hub.json was not rewritten this run - the regen step failed before writing and
the gates masked it; the published board d…
```

That is the guard's own sentence. **The same condition that produced a green badge two runs ago now
produces a red one that names the cause.** Failure present, effect present, fresh run id.

## Why failing here is correct, twice over
This run carried the **old 10.7 PC-09 anchor**, so the regen could not produce a canonical hub and
correctly refused to publish one. The point of the validation is not "the hub should have updated" — it
is that **refusing to update is no longer indistinguishable from success.** Before: silence. After: a
named error on a red run.

## What this does not establish
- That the hub is now fresh. It is not: the peer's regen `48237612512` (head `4ff59832`, carrying the
  9.4 anchor and the panel-basis pins) was **in progress at 40 min** at the time of writing. The
  acceptance test for *that* run is `strategies_hub.json.generated_at` advancing past
  `2026-12-08T12:15:39Z` **and** `tools/ci_anchor_gate.py --check-ann-method` exiting 0.
- That the guard cannot be bypassed by a different early-exit path. It removes the specific defect
  (initialise-true-then-skip); it does not prove every path into the verdict step is covered.

## The general shape worth keeping
A guard whose failure mode is "did not run" must start in the failed state. `regen_ok = true` before the
branch is the same defect as a test that asserts `[] == []` when a selector matches nothing — both read a
missing thing as a passing thing. This session has now produced three of those: the panel-freshness test
matching a renamed step, the ETF registry entry standing in for a reader, and this. They share one root:
**an absent signal treated as a positive one.**
