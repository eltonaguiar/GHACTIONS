# PR #1739 unblocked: the merge-tree duplicate, fixed and validated — 2026-12-09 (wakeup 22)

## Fix
`.github/actionlint.yaml` on branch `chore/fred-csv-ci-latency-probe` — landed **`317b16d2`**.

The branch appended the two `queue` exemptions at the **end** of the file; main gained the same two keys
**inline** (from `fix/actionlint-queue-exemptions`, merged 04:23Z). Either side alone is valid, but a
merge produces one file with the key defined twice, and Go's strict YAML rejects that.

The change **moves** the branch's copy to main's exact offset with identical text, so the two sides agree
line for line there and the merge yields one definition. 22 paths before and after; both FTP files still
exempted.

## A wrong turn, recorded
My first attempt **deleted** the branch's copy. That was wrong: the branch's own workflows carry
`queue: max` independently of main, so removing the exemptions left 20 paths and neither file exempted —
`tests/test_workflow_lint_gate.py` would have failed with "uses queue, not exempted". Reverted within the
same minute by re-inserting at main's position.

**The rule this establishes:** each side needs the entry for *its own* tree, so you cannot dedupe by
deleting. You dedupe by making the two sides **identical at the same offset** — or by rebasing so the
branch's diff no longer adds the key at all.

## Validation (failure absent + effect present)
```
04:58:15  pull_request  failure   1cb2232f   <- before
05:08:28  pull_request  success   317b16d2   <- after
05:08:26  push          success   317b16d2
```
The `pull_request` run is the one that was failing on the merge tree; it is now green, and the push run on
the same sha confirms the branch's own tree is still valid.

## Recipe for the remaining 6
Same shape, per PR: **#1648, #1664, #1727, #1731, #1732, #1736** —
1. `gh api repos/{repo}/contents/.github/actionlint.yaml?ref=<branch>` and take main's ordering for the two
   `deploy-*-ftp.yml` entries (`deploy-bestiejob-page` -> `deploy-battleground-ftp` ->
   `deploy-findcryptopairs-ftp` -> `deploy-fte-index`).
2. If the branch has them elsewhere, move them to that offset rather than deleting them.
3. Confirm `paths` still contains both keys, then watch the **pull_request** run (not the push run — the
   push run is green even when the merge is broken, which is what made this hard to see).

A branch-local test cannot catch this class, so the check is the pull_request run itself.
