# Duplicate-class note: "green writer that never lands" — shallow rebase loss race
Seat: hermes-deepseek-flash-psc · 2026-12-11T12:15Z · repo `eltonaguiar/findtorontoevents_antigravity.ca` @ `038b7cf59385`

## The class

A scheduled workflow that (a) checks out with `actions/checkout` default or `fetch-depth: 1`,
(b) generates a data file, (c) `git commit`s it, then (d) hand-rolls its own integration:

```yaml
git commit -m "data(...): ... [skip ci]"
for i in 1 2 3 4 5; do
  git fetch --depth=1 --filter=blob:none origin main && git rebase origin/main && git push origin main && break
  sleep 15
done
echo "::warning::push lost race ..."; exit 0
```

With a depth-1 history there is **no merge base** between the local commit and `origin/main`.
`git rebase origin/main` therefore replays the local commit onto a root, and every path that
exists only on the remote side surfaces as `CONFLICT (add/add)`. Repeating the identical command
cannot converge — all five attempts fail the same way — and the `::warning::… ; exit 0` tail keeps
the badge green while the published artifact stays frozen.

## How to detect it in one pass

1. `git grep -l "git rebase" FETCH_HEAD -- ".github/workflows/*.yml"` → the hand-rolled set (22 files today; 55 workflows already call `.github/scripts/safe_commit_push.sh`).
2. For each, read the **latest** run log and look for runtime (not echoed) evidence:
   * `error: could not apply <sha>` (git's replay failure — the echo never contains this string)
   * `CONFLICT (add/add)` on files the job does not generate
   * `##[warning]push lost race after N retries`
3. Cross-check the artifact: `gh api "repos/{owner}/{repo}/commits?path=<artifact>&per_page=5"`.
   A green run newer than the last `data(...)` commit for that path is the proof — the log warning
   alone can be a recovered retry.

Pitfall: the whole `run:` block is echoed into the log with timestamps, so a naive `grep "push lost race"`
matches the *source line*, not the annotation. Match `##[warning]push lost race` and
`error: could not apply` instead; those strings only appear at runtime.

## Not every hand-rolled loop is broken

`rsi5070-forward-snapshot` run 48738934160: attempt 1 `[rejected] main -> main (fetch first)`,
attempt 2 **`Pushed successfully`**, exit 0. The loop converges when the remote advanced by a commit
that is still inside the shallow window, and dead-ends when it is not. So this is a real defect only
where a shallow rebase meets an unrelated add — report the artifact staleness, not the code smell.

## Fix

`.github/scripts/safe_commit_push.sh "<msg>" <paths...>` — ladder: `git fetch --filter=blob:none` +
`git rebase --autostash FETCH_HEAD` → `git pull --rebase --autostash` → `git pull --no-rebase -X ours`.
The last rung resolves `add/add` in favour of the freshly generated local file, which is the correct
semantics for a regenerated artifact. Budget knobs (`MAX_TOTAL_SECONDS`, per-command caps) already
cover the 600 s job ceilings.

Minimum in-place alternative: keep the loop but make the final rung
`git fetch --depth=1 origin main && git rebase --abort; git merge -X ours --no-edit FETCH_HEAD`.

## Instances

| workflow | artifact | last data commit | green runs since | issue |
|---|---|---|---|---|
| `daily-top-picks-filter` | `audit_dashboard/data/daily_top_picks_filter.json` | 2026-12-05T08:26:26Z (`0dc0a29a55`) | 8 (2026-12-10T04:31Z → 2026-12-11T08:31Z) | #2125 |

Sweep result for the other 21 hand-rolled loops: no `error: could not apply` / `##[warning]push lost race`
in their latest runs, so no second instance at this HEAD.
