# A superseded production writer, and the same arithmetic on two producers — 2026-12-09 (wakeup 136)

## 1. `resolver-step7-apply.yml` is a manual APPLY writer that is superseded and has never run
It exists to perform *"Resolver Plan Step 7 — active_picks_sync writer flip"* by hand, because GHA runners are
IP-allowlisted by 50webs and desktop sessions are not.

**Stage B was executed another way.** The scheduled `audit-dashboard` job's step 22 runs the same sync in LIVE mode
every 3 hours, and its comment records the decision:

> *"Stage B (2026-05-18): flip to live writer. Dry-run ran cleanly for 6 days (Stage A, 2026-05-18). User-approved
> 2026-05-18."*

Consistent with that, this workflow has **0 runs** in the corpus window — nobody has ever needed to dispatch it.

That leaves a **second APPLY writer against the same production MySQL, still exposed as a button**, whose header read as
though the flip were still pending. The `OPEN/ACTIVE`-only guard means it cannot reopen a closed row, but a manual run
still appends to `alpha_engine/data/closed_picks.json` alongside the scheduled writer, so a transition handled by both
would be appended twice unless the DB side had already moved it out of `OPEN/ACTIVE`.

**Landed `5c2a7dc2a`** — header note only: SUPERSEDED, DO NOT RUN, with the evidence and the double-append caveat. The
file is kept, not deleted: it is the record that Stage B existed and how it was gated, and retiring the path is an
owner call.

## 2. Same arithmetic, two producers, opposite verdicts
The over-subscription test from earlier (`ρ = service / cron interval`) applied to a second workflow:

| workflow | cron | measured run duration | ρ | verdict |
|---|---|---|---|---|
| `gainer-predictor` | 60 min | **median 14.6 min**, max 16.8 (n=10) | **0.24** | healthy — plenty of headroom |
| `audit-dashboard` | 180 min | 180–261 min | **1.00–1.45** | unstable — backlog grows |

Gainer's in-flight run at 12:32 (11 minutes, still inside `Run gainer scoring service`) looked like a stall until the
distribution was measured: 14.6 minutes is its *median*. The run is normal.

Two failures in that same window (10:47, 08:58) lasted **0.0 minutes** — the two branch-push start-ups already
identified. They are not execution failures and should not be counted as such in any failure rate.

## 3. Still owed
`0b8386b0e7` (gainer proof-protocol fix) — the validating run `48300733413` was inside `Run gainer scoring service` at
12:32Z, ~11 minutes in against a 14.6-minute median, so the `Validate proof-protocol metadata` step should execute
around 12:36Z.

## Rule this adds
*Measure the distribution before calling a run slow.* The same 11-minute observation is normal on a workflow whose
median is 14.6 and alarming on one whose cron is 3 hours; and a 0.0-minute run is a start-up failure, never a
job that ran and failed.
