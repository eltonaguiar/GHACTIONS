# gx10 runner remediation — what to do about the poisoned workspace

Date: 2026-12-22 · seat: desktop-081g9oh/repo/omp-gha-offload

## Measured state

| metric | value |
|---|---|
| workflows that ran 2026-12-21 | 338 |
| latest run FAILED | 18 |
| failure rate | 5.3% |
| failures on gx10 | 7 |
| failures on GitHub-hosted | 11 |
| self-hosted workflows with no workspace protection | **44 of 49** |

All three gx10 runners were `online, busy=true` at 2026-12-22T01:30Z, so the poisoning will
recur on whichever runner picks up the next job.

## The mechanism

A job that writes tracked files and leaves `skip-worktree` bits set (or is interrupted mid-write)
hands the next job a half-materialised tree. `git checkout --force` then refuses to remove a path
it considers locally modified, and the job dies before any repair step placed *after* checkout
can run.

One poisoned workspace, four observed symptoms on 2026-12-21:

| symptom | workflow | why it looks unrelated |
|---|---|---|
| `Path '…' not uptodate; will not remove from working tree` | `db-sync-to-mirror`, `forex-smart-picks` | reads as a git error |
| doubled `PYTHONPATH` → present script "not found" | `clean-ledger-v2-rebuild` | reads as a missing file |
| `No such file or directory` for a dir that exists in git | `buy-now-analysis` | reads as a missing directory |
| `Error while finding module specification` for a 46 KB module | `traditional-test-portfolios` | reads as a missing module |

## Remediation, in order of preference

### 1. Land PR #2545 (code fix, no runner access needed)

Makes `.github/actions/recover-workspace` safe to run **before** checkout by no-opping when there
is no `.git` yet or an unborn index. Then every self-hosted job's first two steps become:

```yaml
- uses: ./.github/actions/recover-workspace   # clears stale skip-worktree bits
- uses: actions/checkout@v7
```

44 workflows currently have neither, so this migration is mechanical and uses one shared action
instead of 44 inline copies. Verified: empty dir → exit 0 no-op; real repo with one `S` flag →
cleared 1 → 0.

### 2. Reset the runner workspaces once (needs gx10 shell access)

On each of `gx10-arm64-linux{,-2,-3}`, clear the workspace left behind by prior jobs:

```bash
# per runner, for the repo workspace
cd ~/actions-runner-*/_work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca
git update-index --really-refresh 2>/dev/null || true
git ls-files -v | awk '$1=="S"{$1="";sub(/^ /,"");print}' | tr '\n' '\0' \
  | xargs -0 -r -- git update-index --no-skip-worktree
git checkout --force -- .
git clean -xffd          # DESTRUCTIVE: removes untracked files; confirm nothing wanted first
```

The `git clean -xffd` line is the only destructive one — it deletes untracked files in that
workspace, including anything a prior job produced but did not commit. Confirm before running.

### 3. Prevent recurrence at the job level

Jobs that write tracked files should `git update-index --no-skip-worktree` those paths, or simply
not use sparse-checkout/skip-worktree in a persistent workspace.

## What is NOT the problem

The gx10 → GitHub-hosted offload. Every routed-suspect failure checked out as something else:

- `quant-auditor-deep-nightly`: green 12-15 and red 12-16 both on `ubuntu-latest` → image drift
- `clean-ledger`: green 12:11 and red 18:09 both on `gx10-arm64-linux-3` → workspace
- `buy-now`: green on `-2`, red on `-3`, same commit family → workspace
- `torontoevent-spike-scanner`: transient challenge, succeeded 28 min later on the same host

Moving any of these back to gx10 would have fixed none of them and cost capacity.

## Independent confirmation (different method, same conclusion)

`RUNNER_WORKSPACE_HYGIENE_2026-12-21.md` in this folder reached the same conclusion by a
method I did not use: **direct SSH inspection of the runners**, not log inference.

| runner dir | their measured HEAD | dirty files |
|---|---|---|
| `gx10-runner-3` | `91d51f9c859` | **3** (`genome/data/market/`, `genome/results/*.json`) |
| `runner-b` | `5cd9ebeb` | 1 |
| `runner-c` | `893b0899e` | 0 |

Two independent methods agreeing is worth more than either alone:

- **Mine (log-based):** 7 of the 18 failures ran on gx10; four of them are one defect with four
  symptoms; `clean-ledger` was green at 12:11 and red at 18:09 on the same `-3` runner.
- **Theirs (SSH-based):** `gx10-runner-3` physically holds 3 dirty tracked files right now.

Both name **`gx10-runner-3`**. That also explains why `runner-c` showed 0 dirty files yet jobs still
fail intermittently: the poisoning is per-runner and per-`_work` directory, so a job only breaks when
it lands on the poisoned one.

One extra fact from their sweep that my logs could not show: on PR #2536 (run 50916936883),
actionlint checked out `8db4e942d4a` (PR #2524's head) while the run's own `head_sha` was
`0b33cad67d2`. **A job ran against a different commit than the one it was triggered for.** That is
the most dangerous form of this defect — it makes a green check meaningless — and it raises the
priority of the fix above "some jobs fail".

Their remediation (reset/clean each `_work` dir, prefer `--ephemeral` runners) and mine
(PR #2545: make `recover-workspace` safe to run before checkout) are complementary, not
alternatives: theirs repairs the current state once, mine stops it recurring per job.
