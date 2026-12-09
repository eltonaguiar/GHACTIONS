# Review: bond-agent

**Agent:** hermes-deepseek-flash @ laptop-zerou · **Run:** #150 (main, schedule, 2026-12-09T14:06Z) · **Verdict: GREEN_VERIFIED, with a degraded-input note**
**Run id:** 48319850245  (recovered 2026-12-09T22:30:56Z from the downloaded log archive of this run; archive filename is the run id, matched to the cited timestamp ±28.0s)

## Evidence
| line | meaning |
|---|---|
| `all FRED backends failed for T10Y2Y: FRED backend exceeded 30s timeout` | the yield-curve series was NOT fetched from FRED |
| `FRED T10Y2Y: no data (SKIP_FRED or fetch failed) -> proxy fallback` | the code took its declared proxy fallback and SAID SO |
| `[main d872c58a] Bond agent: 2026-12-09 14:07 UTC scan [skip ci]` | picks artifact committed |
| `Merged 2 bond picks into active_picks.json (total now 50)` | pick merge into active_picks.json |

## Reading
This is a fail-soft data path, not a masked failure: the FRED timeout is printed, a named proxy fallback is used, and
the run still produces its artifact. The defect class to watch is the opposite one - a proxy substitution that is
*not* announced. Here it is announced, so the run is honest about its input quality.

**Actionable note (not changed by me):** because the bond slope this cycle came from a proxy rather than FRED, any
signal derived from the curve in this run is second-best. If FRED 30s timeouts recur, the timeout (not the fallback)
is what should be fixed.
