# Solved: `--autostash` was committing the whole working tree on every lost push race — 2026-12-09 (wakeup 72)

Closing the question I left open at wakeup 71. The 46 MB sidecar is committed by the exploration workflow.
The line is `.github/scripts/safe_commit_push.sh` **L426**:

```bash
_run_capped "${GIT_PULL_TIMEOUT}" git pull --rebase --autostash --no-recurse-submodules origin "$TARGET_BRANCH"
```

## The chain
1. A regen's push is rejected (`fetch first`) — routine, because `main` takes a commit every **10 s**.
2. The helper's retry path pulls with **`--autostash`**, which stashes local changes, rebases, then **pops
   the stash back into the INDEX**.
3. In the regenerated tree, every file `strategy_hub.py` just wrote is modified, so the pop restores *all*
   of them as **staged** — `all_trades.json`, `all_trades.csv`, `trade_log.csv`, `pbo_cscv.json`,
   `class_benchmarks/*.csv`.
4. The function then stages the declared `files_to_add` (L408) and commits with
   `git diff --cached --quiet || git commit -m "$commit_msg"` (**L463**) — which commits **everything
   staged**, not just the declared files.

The `files_to_add` contract is bypassed, and only on the runs that lost a race.

## It explains the intermittency exactly
Of the last 8 commits touching `all_trades.json`, only three carry the exploration message:
`b40a1cd0` (12-09 06:14), `6c1ab587` (12-08 00:02), `761af36f` (12-07 07:21). The rest arrived through
deliberate `hub:`/`ledger:` commits. Three of eight is what a race-dependent path looks like — not what a
constant path or a rogue producer looks like.

And it is a feedback loop: contention → rejected push → autostash → **~100 MB whole-tree commit** → the
next push is even less likely to win → more retries. That is why the hub has not moved in 18 hours while
every gate keeps passing.

## The fix — `23ae50560467`
A mixed reset before re-staging, so the declared list is the only thing that survives:

```bash
git reset -q 2>/dev/null || true      # drop the autostash-pop staging
for f in "${files_to_add[@]}"; do git add "$f" ...; done
```

Verified: `bash -n` clean, readback byte-for-byte, `git reset -q` present once, **no `git add -A`
anywhere** (5 `git add` lines, all targeting explicit paths), LF preserved, 27,259 B.

## The risk I am taking, stated plainly
`safe_commit_push.sh` is shared by the repo's ~31 auto-committing workflows. Before this change, any
workflow that *relied* on the autostash side effect to commit extra files will now commit only what it
declares. I believe that is the intended contract — `files_to_add=("$@")` is the function's parameter and
the index-only path already behaves this way — but if some workflow expected the whole-tree behaviour, it
will now log `No changes after pull — already up to date` where it previously committed. That is the
signature to grep for in the next few hours.

## Live state
`48252801810` (head `2b45eea5`, the first run with `3665a5f4` + `af5b8925` + `d7ab8998`) is in
`Run exploration` at 11 min. It has an **older** copy of the helper in its checkout, so `23ae50560467`
cannot help it; the run after this one is the first that can.
Hub still `76170434` (2026-12-08T13:44:55Z).
