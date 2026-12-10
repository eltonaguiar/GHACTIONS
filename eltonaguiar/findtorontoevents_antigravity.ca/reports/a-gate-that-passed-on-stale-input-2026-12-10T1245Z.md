# The freshness gate was passing on stale input — 241 stale, not 0

**When:** 2026-12-10 ~12:40Z · **Affected:** `tools/refresh_workflow_yaml.py --check`, run as a corpus gate

## What happened

Since #342 I had been running the YAML-freshness gate with `WFY_SELFTEST_SRC` pointed at my local clone of the reviewed repo, to
avoid a network clone. That override is the tool's *self-test* hook — it substitutes a fixture tree. Its own comment says so:

> `WFY_SELFTEST_SRC` substitutes a fixture tree for the sparse clone so the negative path can run offline. Unset in normal use,
> where the clone is the only source of truth.

Pointed at a working clone, it makes the gate compare the corpus against **that clone**, not against GitHub. My clone had drifted:

```
local  origin/main : b00e74c19bee
GitHub main        : be5e81d632b0
```

So `--check` reported **`current 440 | stale 0`** while measuring an old tree. Re-run against the tool's real sparse clone:

```
stored workflow.yml: current 180 | stale 241 | no file on main 39
```

**241 stale of 421.** The corpus had been publishing "0 stale" for several cycles on the strength of a gate whose input was a
stale copy of the thing it was checking. That is the same defect class as a green badge over a failed step — one layer up, where
the subject is the gate's own input.

Concrete consequence: my cycle-#342 frequency table said `meme-scanner-v2` was **176 runs/day** from a stale snapshot, while live
main is **56/day** (`7 * * * *` + `28 */3 * * *` + `29 * * * *`, comment-stripped). I had already caught and "fixed" that once;
the stale gate let it come back unnoticed.

## Fixes

1. **The tool now refuses to be silent about it.** When the override is set it prints the source tree's HEAD sha and a warning
   that freshness is *not* verified against origin:
   ```
   ::warning::source tree supplied via WFY_SELFTEST_SRC at b00e74c19bee - freshness NOT verified against origin;
   re-run without the override to check against a fresh clone
   ```
2. **The gate runs against a real clone from now on** (2.4 s, so there was never a reason to fake it).
3. Refreshed the tree: `--write` updated 241 copies; `--check` then reported **current 421 | stale 0**.

## A race worth naming rather than chasing

Minutes later the same gate went red again. The reviewed repo is edited by a fleet — peers merged #2006 and #2008 while this
cycle was running — so a *fresh* clone can contain workflow edits that arrived after the refresh. On a repo with hundreds of
thousands of commits and constant merges, "0 stale" is a point-in-time claim with a real race window, not a stable property.

The corpus will therefore state it as: **stale = 0 at commit time T**, with T being the moment of the refresh, and will run
refresh → check → commit as one motion. A later red run is evidence that main moved, not that the published snapshot was wrong
when it was published.

## Verdict correction in the same cycle

While re-reading rows touched by that staleness I found `rapid-validation-CLAUDECODE_Feb152026` marked **GREEN_VERIFIED** with a
note whose last sentence reads *"So .ca stays RED but for a clear reason: the host cannot reach the DB."* The verdict contradicted
its own evidence, and `check_verdict_consistency.py` cannot see it because that gate compares INDEX against review **documents**,
not against `verdict_note`.

Probed both hosts directly at 12:31Z, no key sent:

| host | status | body |
|---|---|---|
| `findtorontoevents.ca/…/rapid_signal_engine.php?action=status` | 200 | `{"ok":false,"db":"unavailable","rankings":{"promoted":0,"testing":0,"eliminated":0},"signals":{"total":0,"closed":0},"last_updated":null}` |
| `torontoevent.net/…/rapid_signal_engine.php?action=status` | 200 | `{"ok":true,"db":"connected","rankings":{"promoted":12,"testing":18,"eliminated":16},"signals":{"total":12149,"closed":12149},"last_updated":"2026-12-10 05:12:24"}` |

The `.net` row stays green — that host genuinely works. The `.ca` row is now **RED**, matching its note and the live probe. The
peer's #2006/#2008 work is real and verified on `.net`; it does not make the `.ca` host's database reachable.

Two caveats are kept on the green row rather than folded away: `.net`'s `last_updated` was ~7 h older than the probe, and
`signals.total == signals.closed == 12,149` — green there means the pipeline *works*, not that it is *producing*.
