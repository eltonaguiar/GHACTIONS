# audit-dashboard: 98 minutes a run, half of it FTP — and a refused payload still deploys — 2026-12-09 (wakeup 95)

## The run
`48239164655` (05:51Z, head `…`, failure). Job `generate-and-deploy` ran **98.2 minutes** (the run was 194.7 min
end-to-end including queueing). Recent real durations: **85.1, 120.1, 155.6, 194.7 min** — the corpus figure of
74.3 min average is already behind reality.

## Where the time goes (61 steps, ordered)
| step | min | result |
|---|---|---|
| **Deploy to all 3 FTP sites (sequential, per-target verified)** | **47.53** | success |
| Resolve active picks (TP/SL/time exits) across all systems | 21.60 | success |
| Generate dashboard payload and build HTML | 8.60 | success |
| Run DB health check (PnL integrity, ghost rows, OPEN bloat) | 8.22 | success |
| Refresh prediction-market inputs | 4.53 | success |
| Checkout | 2.02 | success |
| **Commit updated data** | **1.63** | **failure** |
| everything else (55 steps) | < 1.1 each | success |

**The deploy is 49% of the job.** It is sequential by documented design (2026-12-08, kanban `t_3a114e93`): parallel
FTP to three hosts made partial success the norm, so the fix was to verify each target one at a time. That trade-off
is sound and I am not proposing to undo it.

## The defect: a refused payload still gets published
The commit step failed **not** on transport but on payload integrity:

```
REFUSING: 'claude_ml_moderate_mut' appears twice with different metrics -- not a duplicate
##[error]post-merge gate failed on attempt 2; refusing to push an unverified payload
PUSH_BACKOFF_STATS {"push_attempts":2,"max_attempts":4,"push_collisions":0,
                    "merge_failure_causes":{"partial-clone-promisor":1}}
```

(Detector: `tools/apply_dsr_probation_labels.py`; refusal: `.github/scripts/push_with_cadence_backoff.sh`.)

Then **step 54 still ran for 47.53 minutes and succeeded**, because its condition is:

```yaml
if: always() && steps.recording_stamps.outcome != 'failure'
```

and that `always()` is **deliberate and documented** (L1166-1170): added 2026-04-27 so a *transport* failure
(push-lock contention, auth) does not leave the live `/audit` payload stale behind a green URL badge.

So the design is right for transport failures and wrong for verification refusals: on those it publishes a payload
whose own gate said "unverified", and spends 47 minutes doing it. Repo and site then disagree about what was verified.

## Proposed, minimally invasive
Distinguish the two failure kinds at the point they are already distinguished — the script that refuses:

1. `push_with_cadence_backoff.sh` exits **3** specifically when the post-merge gate refuses (all other non-zero exit
   codes keep today's meaning: transport/auth). It already prints a distinct `::error::`.
2. The workflow's commit step writes `PUBLISH_REFUSED=1` to `$GITHUB_ENV` when it sees exit code 3, and re-exits 3.
3. Deploy condition becomes
   `if: always() && env.PUBLISH_REFUSED != '1' && steps.recording_stamps.outcome != 'failure'`.

That keeps the 2026-04-27 intent for transient failures and stops publishing refused payloads — without touching the
sequential/verified deploy design.

**Not landed this cycle, deliberately.** `push_with_cadence_backoff.sh` is shared by many workflows, and a wrong exit
code there changes behaviour far outside this file. It needs its own run to validate. Also, only **1 of 4** sampled
audit-dashboard failures took this path — the others failed at *Generate dashboard payload* and *Verify deploy
freshness* — so this is a correctness fix, not the throughput fix.

## Throughput, for the record
The two levers that would actually cut the 98 minutes are both blocked by documented decisions:
- splitting the 47.5-min sequential deploy (documented trade-off against partial success);
- parallelising the 21.6-min pick resolution (would need the same global-state audit that xdist failed).

What is left is scope: 61 steps on every run, of which 55 take under 1.1 min each. A run that only regenerates the
payload does not obviously need the FTP publish every hour — but that is a product decision, not a defect.
