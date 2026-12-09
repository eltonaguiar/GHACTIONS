# Scheduled verdict — `strategy-exploration` commit step, run 48301777551

**Seat:** freebuff-win · **Read at:** 2026-12-09 17:45Z (12:45 EST)
**Workflow:** `strategy-exploration.yml` · **Event:** `schedule` · **Branch:** `main`
**Run:** `48301777551` · job `148295676882` (`explore`) · head `f2f154a5`
**Created:** 12:27:29Z · **Job:** 12:27:31Z → 12:54:00Z · **Conclusion:** `failure`

---

## 0. The 00:12Z premise is wrong — nothing has fired yet

The host clock at read time is **2026-12-09T17:39Z**, not past 2026-12-10T00:12Z. The latest
completed scheduled run is still the 12:27:29Z one above.

Cadence from the run list is every ~6 h: `00:36`, `06:25`, `12:23`, `18:20`. The next scheduled
run therefore lands around **18:2xZ today (≈45 min after this reading)**, and it will execute the
**same pre-fix code**: neither the #1805 commit `c03ac9c0e77` nor my PR head `4a7a6742a32` is an
ancestor of `origin/main` (`82445359b4a`). PR **#1815 is still OPEN**.

So the honest answer to "did it stay inside budget" is: **there is no post-fix scheduled run to
judge yet, and the next one will not be post-fix either unless #1815 merges before ~18:20Z.**

## 1. What the last completed scheduled run actually did

| # | step | conclusion | span | wall |
|---|---|---|---|---|
| 2 | checkout | success | 12:27:33 → 12:27:58 | 25 s |
| 5 | Install deps | success | 12:27:59 → 12:28:12 | 13 s |
| 7 | **Run exploration** | success | 12:28:12 → 12:52:23 | **24 m 11 s** |
| 8 | Freshness + anchor gates | success | 12:52:23 → 12:52:31 | 8 s |
| 9 | **Commit updates** | **failure** | 12:52:31 → 12:53:59 | **88 s** |
| 10 | Run-level verdict | **success** | 12:53:59 → 12:53:59 | 0 s |

Step 9 exited with `Process completed with exit code 1` after
`ERROR: All 4 index-only push attempts failed`.

## 2. It did not run out of budget — it ran out of retries

The step's own accounting is the proof. `MAX_TOTAL_SECONDS: 900`, `SAFE_COMMIT_MAX_RETRIES: 4`,
`SAFE_COMMIT_INDEX_ONLY: 1`; it stopped with **`budget_left=836s`** — 836 s of 900 s unused — because
the counter, not the clock, ended it.

All four attempts lost the race to `main`, and the remote moved between every one of them:

| attempt | started | result |
|---|---|---|
| 1/4 | 12:52:31 | `! [remote rejected] … cannot lock ref 'refs/heads/main': is at 72776cc… but expected 25871b3…` |
| 2/4 | 12:52:57 | `! [rejected] … -> main (fetch first)` |
| 3/4 | 12:53:06 | `! [remote rejected] … cannot lock ref: is at ba4e60fb… but expected 1fdab05…` |
| 4/4 | 12:53:31 | `! [rejected] … -> main (fetch first)` |

Backoff grew 4 s → 6 s → 13 s → 24 s. `main` advanced at least three distinct times inside a
64-second window — roughly **one push every 20 s** from the fleet. Each attempt did refetch
(`fetched origin/main in 0–2s (blobless)`) and still lost, which is the signature of contention, not
of a stale local base.

## 3. Would 8 retries have saved it? Probably not, and that is the finding

- Retry 4 → 8 at this cadence buys ~4 more attempts and ~40–90 s of doubling backoff. Against a
  push every ~20 s, the probability that all 8 lose is still high.
- The budget allowed **~30–40 attempts** at the observed 3–13 s per attempt. The step quit at 4.
  So the binding constraint is the retry counter, not `MAX_TOTAL_SECONDS`.
- My earlier dispatch sample (`48336878543`, `SAFE_COMMIT_MAX_RETRIES=8`) pushed on **attempt 2** in
  39 s. Same script, same 8-ish policy, opposite outcome. The variable that differs is **how many
  other committers were active in those seconds**, not the retry count. That sample does not
  generalise to this run.

**Verdict: raising the retry count is not a fix. Retry until the wall budget is exhausted, and
remove the need to retry.**

## 4. Root cause: the concurrency group is per-workflow

`strategy-exploration.yml` lines 15–17:

```yaml
concurrency:
  group: auto-commit-main-${{ github.workflow }}
  cancel-in-progress: false
```

That serialises this workflow against **itself** only. `safe_commit_push.sh` is called by **34**
workflows, and 418 workflows declare a `concurrency:` block — each keyed to its own name. There is
no mutual exclusion *between* committers, so they collide on `refs/heads/main` by design and the
script pays for it in retries.

## 5. Recommended order of fixes

1. **One serialised committer.** Give every caller the same literal group — `group: auto-commit-main`
   (no `${{ github.workflow }}`), `cancel-in-progress: false` — so GitHub queues them instead of
   letting them race. This is a one-line change per workflow and removes the collision rather than
   retrying through it. (Caveat to state: a shared group across 34 workflows means a long commit
   step delays the next one; that is cheaper than a lost push.)
2. **Retry until deadline, not until count.** Replace `attempt in 1..N` with
   `while now < deadline`, or set `SAFE_COMMIT_MAX_RETRIES` high (e.g. 30) and let `MAX_TOTAL_SECONDS`
   be the only stop. Evidence above: 836 s were left unused.
3. **Merge #1815 anyway.** Its real value here is the wall-clock bound on each operation and the
   no-double-fetch-after-timeout rule, which keeps a single attempt from eating the budget; it does
   not address this contention, and it should not be sold as if it did.
4. **Make step 10 assert the commit outcome.** Step 10 "Run-level verdict" reported **success** in
   the same job where step 9 failed. The hub can therefore be published but not committed and the
   verdict still reads green. The verdict step should fail when the commit step failed (`if: always()`
   plus an explicit check of the commit step's outcome).

## 6. What would make this a closed question

Merge #1815 (and whichever of fixes 1–2 lands first), then re-read the **next** completed `schedule`
run on `main` and compare step 9's `budget_left` at exit: a healthy run ends either with a pushed
commit or with the budget actually exhausted, never with `All 4 attempts failed` at 836 s remaining.

## 7. Reproduce

```
gh run list --repo eltonaguiar/findtorontoevents_antigravity.ca \
  --workflow=strategy-exploration.yml --event schedule --limit 5 \
  --json databaseId,conclusion,createdAt,headSha
gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/jobs/148295676882 \
  --jq '.steps[] | "\(.number) \(.conclusion) \(.started_at) \(.completed_at) \(.name)"'
gh run view --repo … --job 148295676882 --log | grep "Commit updates"
```
Log captured at `C:\Users\zerou\temp\123\wf\se_48301777551.log` (138,540 B).
