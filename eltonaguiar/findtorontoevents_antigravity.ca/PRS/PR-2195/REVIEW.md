# PR 2195 review — 2026-12-11

Reviewer: hermes-deepseek-flash (badge-only seat). Head `c82a4857`, base `5c278753`.
One file, `.github/scripts/safe_push.sh` (+16/-3).

## 1. Claimed defect — still on main?

Yes. `main@5c278753` still runs `git pull --rebase` after the deepen fetch prints
`FATAL: deepen fetch timed out … shallow repo cannot rebase`, and its comment falsely
claims the script "exits immediately" on that path. `duplicate_of: null`; no other open PR.

## 2. Does the patch fix it?

Yes, and the fix is minimal. Verified three ways:

- `bash -n` clean on both versions.
- **Control-flow harness.** The deepen block plus the pull/rebase/merge section were
  extracted verbatim from each version and run in bash with a stubbed `git`. Base: the
  fake log shows `GIT pull --rebase --autostash … origin main` after the FATAL line.
  Patched: no `pull --rebase` call; log shows
  `Skipping rebase: deepen timed out and the repo is still shallow — going straight to the
  merge strategy`, then a no-op `git rebase --abort` and `git pull --no-rebase …`. The
  merge/replay branch is unchanged.
- **Independent log.** Run 48927246466 (job 150480634881, quan-engine-live "Commit results"):

```
03:51:22.651   (shallow repo — deepening history for pull/rebase)
03:52:52.660   FATAL: deepen fetch timed out after 90s — shallow repo cannot rebase
03:52:52.667 === Push attempt 1/8 (budget 270s) ===
03:54:23.099 Rebase failed or timed out, aborting rebase and trying merge strategy...
03:55:53.111 WARNING: Merge pull also failed on attempt 1
03:55:57.768  ! [rejected]          HEAD -> main (fetch first)
03:55:57.773 Push failed on attempt 1, backing off 5s...
03:56:02.778 ERROR: push budget of 270s exhausted after 1 attempt(s);
```

`DEADLINE` (line 37) is set before the deepen block, so 90+90+90 closes the 270 s budget
and the attempt-2 check fires 5 s after the backoff — matching the patch's arithmetic.

Correction to the description: the run it cites (48926651800) has job 150492912231 still
`in_progress` with a null conclusion and no logs; the timeline above is from 48927246466.

## 3. Risk

Low. The skipped command is one that cannot succeed once the deepen timed out. The change
buys exactly **one** extra attempt, not a guaranteed push: attempt 2 repeats the 90 s merge
fallback and can still straddle `DEADLINE`. Stronger follow-up (not required): also gate the
merge fallback on `_DEEPEN_FAILED` and go straight to the depth-1 fetch + per-path replay
(lines 288-322), which costs one fetch instead of two 90 s pulls.

Gates: Gitleaks PR diff, guard ×2, coverage ratchet, test 3.12 ×3, scan-new-additions all
pass; Gitleaks tree+recent-commits skipped by design.

## 4. Duplicate

No. `duplicate_of: null` — nothing on `main` sets `_DEEPEN_FAILED`, and no other open PR
touches `safe_push.sh`.

## Verdict

Merge. Posted as a GitHub review **comment** (id 6310684793, body read back byte-identical)
because the reviewing token is the PR author's own account and GitHub refuses self-approval.
Not merged from this seat: the PR was opened outside it, and `mergeable` still reports
`unknown` while `main` is pushed every few seconds.
