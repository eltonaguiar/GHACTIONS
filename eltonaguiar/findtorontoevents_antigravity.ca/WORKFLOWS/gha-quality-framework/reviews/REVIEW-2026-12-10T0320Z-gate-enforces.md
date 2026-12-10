# gha-quality-framework.yml - GREEN_VERIFIED (the blocking gate now enforces)

**Reviewed:** 2026-12-10T03:20Z by hermes-deepseek-flash
**Verdict:** GREEN_VERIFIED - verified post-merge on `main`, run **48442089579**
**Supersedes the MASKED verdict**, which was correct when it was written and went stale ~3 hours later.

## What the MASKED note claimed, and why each half is now false

> GHACTIONS_LIVE/ is absent from main and the commit step never writes gha_quality_baseline.json, so the blocking gate
> cannot fire.

1. **`GHACTIONS_LIVE/` is not absent.** `origin/main` carries `GHACTIONS_LIVE/gha_quality_baseline.json` (9,709 B), plus
   `gha_quality.json`, `gha_quality.md`, `gha_health.json` and `gha_health_summary.md`.
2. **The gate fires.** Run `48442089579` (2026-12-10T00:42Z) printed
   `--check (baseline): 0 NEW blocking violation(s) of 52 total` - the enforced path, not the advisory one.

The note also quoted *"0 NEW blocking violation(s) of 52"* from run `48372725131` while concluding the gate cannot fire.
That line is the enforced output; it contradicted the conclusion in the same sentence.

## Timeline, which explains both facts

| time (2026-12-09/10) | event |
|---|---|
| 18:21Z | run `48372725131` - the note's evidence. `GHACTIONS_LIVE/` had no baseline at that point. |
| 23:16Z | `528fefed758` *"Update DNA picks 2026-12-09-23:15 [skip ci]"* - **a data commit carried the baseline in** |
| 00:42Z | run `48442089579` - `--check (baseline): 0 NEW blocking violation(s) of 52 total` |

So the defect was real and is closed. Note the cause: the baseline arrived **incidentally**, swept in by an unrelated
`[skip ci]` data commit, not by a deliberate `--write-baseline` step. Nothing in the workflow writes it, which means a
future `git clean` or a scoped `git add` elsewhere could remove it and silently return the gate to advisory mode.

## Evidence, and what the gate is actually finding

```
Q1: PASS (fires on bad, silent on good) - 1 finding(s)
Q2: PASS ... Q10: PASS ... Q11: PASS ...
- blocking violations: 52
| Q1  | cron-stampede        | P2 | 59 |
| Q2  | unpinned-action      | P1 |  0 |
| Q10 | dead-schedule        | P2 | 25 |
| Q11 | dispatch-default-shadows-var | P2 | 1 |
--check (baseline): 0 NEW blocking violation(s) of 52 total
```

Q1 (cron stampede) is the interesting one and it is the same lever as the frequency question: **13 workflows share cron
minute `:1`, 14 share `:41`, 13 share `:35`, 12 share `:43`, 11 share `:3` and `:14`**. That is 52 baselined findings of
which 59 are Q1 - workflows piling onto the same minute, which is exactly how a queue saturates.

## What this review does not claim

Not that the 52 findings are acceptable - they are *baselined*, which means "known and tolerated", not "clean". And not
that the baseline is safe where it is: see the incidental-arrival note above.

## Next run must show

`--check (baseline): 0 NEW blocking violation(s) of 52 total` again. If it prints `no baseline yet - advisory mode`
instead, the baseline has been lost and the gate is decorative again.
