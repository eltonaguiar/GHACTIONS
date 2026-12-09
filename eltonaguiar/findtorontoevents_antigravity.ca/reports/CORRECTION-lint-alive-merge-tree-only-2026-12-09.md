# CORRECTION to wakeup 20: the lint is alive; the failures are merge-tree only — 2026-12-09 (wakeup 21)

## What I got wrong
In wakeup 20 I wrote that `workflow-lint` "has been dead for 37 runs" and that the 22 push failures
were "branches duplicating on their own". **Both claims are wrong**, and the evidence is the push/PR
split on the *same* branches:

| branch | push | pull_request |
|---|---|---|
| `chore/fred-csv-ci-latency-probe` | **success** 04:58:11 | **failure** 04:58:15 |
| `ci/gate-discord-notifiers` | **success** 04:16:22 | **failure** 04:16:33 |
| `fix/actionlint-queue-exemptions` | success 04:23:17 | **success** 04:23:50 |
| `main` | **success** 05:04:06 | - |

`workflow-lint` last 25 runs: **10 success, 13 failure, 2 cancelled**; most recent success **05:04:06 on
main**. The gate is working. It fails only where the *merge tree* is invalid.

I also checked every open branch's own `.github/actionlint.yaml` with a duplicate-detecting loader:
**all clean** (main 122 lines, PR heads 116-126 lines, two branches already gone). So there are **no
branch-local duplicates at all** - the 22 push failures in my earlier window were older runs on branches
that have since been corrected.

## The actual live defect
`pull_request` failures only, and only for branches **and** main both adding the same two keys:

- a peer landed `fix/actionlint-queue-exemptions` (push green 04:23:17, PR green 04:23:50), which put
  the two `queue` exemptions into main;
- other branches had independently added the same two entries to fix the same red gate;
- merging either side is fine, merging **both** produces
  `mapping key ".github/workflows/deploy-battleground-ftp.yml" already defined` in the merge tree.

Affected open PRs: **#1648, #1664, #1727, #1731, #1732, #1736, #1739**.

## My guard does not prevent this
`bd1bce6c` (test_the_config_has_no_duplicate_mapping_keys) loads the branch's own file. Since **every
branch file is clean**, that test passes everywhere and **cannot** see a merge-tree duplicate. It is a
correct, cheap guard against a *different* failure mode (someone duplicating inside one file), and it is
not a fix for what is red today. Validation run `48233178754` will pass, and that is expected.

**No branch-local test can catch this class.** The only fixes are:
1. **Per PR: rebase and drop the redundant copy** of the two entries (keep main's).
2. **Systemic: one owner for `actionlint.yaml`.** A second PR adding the same exemption re-creates the
   collision on the next merge - the failure is not in either branch, it is in the fact that two people
   fixed the same red gate in parallel.

## Corrected summary of the failure pile
Of the last 100 failed runs: 37 actionlint + 20 startup (`jobs=0`). The startup ones remain real and are
already fixed on main (`now-scanner.yml`, `master-picks-health.yml` each carried a duplicate top-level
key that GitHub rejects before creating a job). The actionlint ones are **13 of the last 25 runs on 7
PRs**, not a dead gate.
