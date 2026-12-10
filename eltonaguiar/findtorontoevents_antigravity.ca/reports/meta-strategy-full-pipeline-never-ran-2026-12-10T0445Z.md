# `Meta-Strategy Permutation Engine`: the entire full pipeline has never run

Found by chasing a Q7 finding ("gate-shaped step swallows failure") into the two steps it named, and finding the
workflow's mode selector broken instead.

## The mechanism

Two schedules, one step that chooses which half of the file runs:

```yaml
on:
  schedule:
    - cron: '8 * * * *'            # hourly -> validate
    - cron: '56 5,11,17,23 * * *'  # 4x/day -> full
```

```bash
CRON="${{ github.event.schedule }}"
if [ "$CRON" = "0 5,11,17,23 * * *" ]; then   # the schedule used to fire at minute 0
  echo "mode=full"  >> $GITHUB_OUTPUT
else
  echo "mode=validate" >> $GITHUB_OUTPUT
fi
```

The cron was staggered from `0` to `56` (a deliberate anti-stampede change) and the comparison was left behind.
`"$CRON"` is `56 5,11,17,23 * * *`; the test can never match; **`mode` is always `validate`**.

## What has therefore never executed

Every step guarded by `steps.mode.outputs.mode == 'full'`:

| step | module |
|---|---|
| Run full permutation evaluation | `meta_strategy.permutation_engine` |
| Train ML meta-learner | `meta_strategy.ml_meta_learner` |
| Train meta-label filter (Lopez de Prado) | `meta_strategy.meta_label_filter` |
| Run elimination cycle | `meta_strategy.strategy_eliminator` |
| Update forward test matches (real price validation) | `incubator.validation.update_forward_matches` |
| Run unified performance loader | `meta_strategy.unified_loader` |
| Run evolutionary genome optimization | `meta_strategy.strategy_genome` |
| Run swarm consensus optimization | `meta_strategy.swarm_consensus` |
| Run nightmare stress tests | `meta_strategy.stress_test` |

**Evidence:** the last **12 runs** (10 hours, including a `23:56` burn of the 4x/day cron) all show the full-mode steps
`skipped`; and `git show origin/main~200:.github/workflows/meta-strategy.yml` carries the same `0 5,11,17,23` literal, so
the mismatch predates every run the API will show me.

The workflow is green every hour because the validate path succeeds:

```
AUTOPOIETIC MONITOR — Meta-Strategy Health Check
STATUS: REPAIRED — 1 anomalie(s) found
[CHATTERING] {"periods_checked": 10, "trade_count": 894075}
```

The green badge describes a third of the file.

## Fix

Match the hour field, not the whole string:

```bash
case "$CRON" in
  *"5,11,17,23"*) echo "mode=full"     >> $GITHUB_OUTPUT ;;
  *)              echo "mode=validate" >> $GITHUB_OUTPUT ;;
esac
```

Verified against four inputs: `56 5,11,17,23 * * *` -> **full**, `8 * * * *` -> **validate**, the old `0 5,11,17,23`
literal -> full, `workflow_dispatch` -> the dispatch input.

## Also unmasked: two gate-shaped steps

`python -m meta_strategy.autopoietic_monitor || true` and
`python -m incubator.validation.update_forward_matches || true` now exit non-zero on failure with an `::error` naming the
module. The first has **no `sys.exit` call anywhere in its 26 KB**, so `|| true` could only ever hide a crash; the run
after unmasking (**`48474018713`**) shows `Run autopoietic health check` **success**, so a healthy run is unaffected.

The other five `|| true` masks (`meta_label_filter`, `strategy_genome`, `swarm_consensus`, `stress_test`) sit in
full-mode steps that have not executed in months. Their current health is unknown; unmasking them blind would be a guess,
and if one is broken the first full run would stop committing. They are the follow-up once the full path has run a cycle.

## New rule: Q12b, the drift through a shell variable

Q12 caught `if: github.event.schedule == '<cron>'` but not the variable idiom, which is exactly what hid this. Q12 now
also resolves `VAR="${{ github.event.schedule }}"` and checks every cron-shaped literal compared against it.

**Proof on the real instance** - the new rule run against unmodified `origin/main`:

```
Q12  Meta-Strategy Permutation Engine  if: names a cron the file does not schedule: '0 5,11,17,23 * * *'
```

After the fix: **0 findings**. Blocking 21 -> 18, score 97.4 -> 97.5. Three self-test pins cover the rule (dangling `if:`
fires, variable comparison fires, matching reference silent).

## What is not proven

**The full pipeline has not been observed running.** The first opportunity is the next `05:56Z` fire. Mode selection is
verified against four inputs and the workflow still runs on the validate path (run `48474018713`, success). Saying "the
pipeline is fixed" before a full-path run would be precisely the claim this corpus exists to prevent.
