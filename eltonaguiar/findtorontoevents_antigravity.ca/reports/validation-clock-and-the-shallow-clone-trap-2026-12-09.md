# Why a fix to /audit takes hours to prove — and the shallow-clone trap that nearly made me revert a good commit — 2026-12-09 (wakeup 121)

Two things learned this cycle. One is about the repo's validation clock; the other is about my own tooling, and it is
the more dangerous of the two.

## 1. The shallow clone lies about file history
I went to confirm `e2e59c6995` (the PnL-basis disclosure) and found this:

```
git cat-file -e e2e59c6995^:audit_dashboard/template.html   -> absent
git log --diff-filter=A -- audit_dashboard/template.html    -> e2e59c6995
git show e2e59c6995 -- template.html                        -> new file mode 100644, @@ -0,0 +1,19351 @@
```

By that reading my commit had **created** a 19,351-line file that did not exist before — which would have made the
generator read a stale build artifact as its own template. I was one step from reverting a correct commit.

It is false. `git rev-parse --is-shallow-repository` returns **true**: the clone is shallow, so `HEAD^` beyond the
graft is unresolvable and every path looks "added" at the boundary commit. The GitHub API settles it:

```
commits touching audit_dashboard/template.html:
  e2e59c6995  2026-12-09T11:17:38  feat(audit): render the PnL headline's own basis…
  1a2d8a94bd  2026-12-08T21:08:13  Gate recording-time stamps…
  0c354c521e  2026-12-08T12:08:48  fix(audit): render the excluded class mix…
  25984b207e  2026-12-08T07:23:44  …
```

Six real commits. The file is source (`.claude/skills/large-repo-read/SKILL.md`: *"`index.html` is 4MB+ (auto-generated).
Always work on `template.html` instead"*), and my commit edited it, as intended.

**Rule:** on a shallow clone, `--diff-filter=A`, `rev^:<path>` and "new file mode" are all unreliable. Any claim that a
commit added a file must be confirmed against `GET /repos/{r}/commits?path=<path>` before acting on it. Reverting on a
shallow-clone "add" would have been a self-inflicted regression.

## 2. The /audit validation clock is 1.5 to 4.5 hours, and it has no second attempt
`audit-dashboard.yml` triggers are exactly:

```yaml
on:
  schedule: [{cron: "10 */3 * * *"}]
  workflow_dispatch: {inputs: …}
```

**No push trigger.** So a change to `audit_dashboard/template.html` cannot reach the page until the next 3-hourly tick,
and the measured cost per attempt is:

| stage | measured |
|---|---|
| cron tick → run starts (queue) | 06:10 → 06:30 (**20 min**), 09:10 → 09:22 (**12 min**) |
| run duration | 06:30:17 → 10:51:07 = **4 h 21 m** wall clock; the other is still running at **148 min** |
| deploy + FTP to 3 sites | inside that window |

That is why my pending validations accumulate: `e2e59c6995` landed 11:17:39, and the next attempt is the **12:10Z**
tick. There is at most one shot every three hours, so a fix that needs two builds to verify takes most of a day.

Producer health in the same window, from the run list:

| run | event | started | outcome |
|---|---|---|---|
| 48284651326 | push | 10:46:54 | **failure, 0 jobs** (started and ended in the same second) |
| 48269989336 | schedule | 09:22:04 | **in progress**, 148 min at 11:50 |
| 48266413604 | push | 09:01:00 | **failure, 0 jobs** |
| 48244247771 | schedule | 06:30:17 | success, 4 h 21 m |

Of the last four runs, **exactly one produced a page**. The two "failures" have **zero jobs** — the signature of a
startup failure, not an execution failure; by the rule I set earlier ("failure + 0 jobs ≠ a red run") they should not be
counted as defect evidence. Both ran against shas from other workflows' branches (`ce4e7c97e` scikit pin, `73ce5df93`
etf-tracker pin), which is consistent with branch pushes at a time when the file still carried a push trigger that has
since been removed — removing it also stopped branch pushes from spawning 100-minute dashboard builds, which is a
sensible optimization someone else already made.

## Checked and rejected
I suspected `concurrency: queue: max` was an invented key that GitHub ignores — the repository's own
`scripts/concurrency_queue_lint.py` requires it, and if it were inert the estate would believe it can hold multiple
pending runs when it cannot. It is real: GitHub shipped `queue: max` on 2026-05-07 (up to 100 pending per group, and it
cannot be combined with `cancel-in-progress: true`, which is a validation error). No change needed.

## Cycle conclusion
Nothing to fix in the producer this cycle; the constraint is cadence, not code. `e2e59c6995` gets its one chance at
**12:10Z** and the check is `full ledger:` appearing on the live page (currently **0**; the 11:33:23Z payload was built
by the run that started 09:22, i.e. before the commit).
