# A fix that landed and then wasn't there — 2026-12-09

**Finding.** On this repository a commit that is pushed and verified can be reverted by a
concurrent bot workflow within minutes, silently. Any claim that a change "landed" on
`findtorontoevents_antigravity.ca` has to be re-read from the tree well after the push, not at the
moment the push succeeds.

## What happened

| time (UTC) | event | evidence |
|---|---|---|
| 16:45 | `eff8696` removes `battleground/data/combo_metrics.json` from `meta-strategy.yml`'s `git add` | commit touched exactly that file |
| ~17:00 | a fresh sparse clone of main still showed the **fixed** file | `refresh_workflow_yaml.py --write` read it as current |
| 17:08 | main's blob for that path is the **pre-fix** content again | `contents?ref=main` → `f57b5c3e`, 10,225 B |
| 17:15 | the scheduled `meta-strategy` run commits `combo_metrics.json` again | run `48359427314`, commit `98333355` lists 3 files including it |
| 17:22 | re-applied through the contents API | blob `28fcc272`, 10,480 B |

`eff8696` remained an ancestor of `main` throughout, so the file was not reverted by a rebase or a
force-push — a later commit simply wrote an older copy of the file over the newer one. That is a
lost update.

## Why it is hard to attribute

`git log -- .github/workflows/meta-strategy.yml` inside a `--shallow-since=16:35` clone attributes
the change to a commit sitting on the shallow boundary, where `git show --name-only` reports **53,345
files** because the boundary commit looks like an initial import. The REST commits-by-path endpoint
disagreed with git and, separately, dropped a commit from its listing mid-session (a 16:21 commit
present at 17:11 was absent from the same query at 17:20, then present again). Neither source is
sufficient alone; both were used and they do not agree.

## Mechanisms present in the workflows

1. **Repo-wide staging.** 10 workflows still carry a repo-wide `git add -A` / `git add .` /
   `git commit -a` pattern (`master-automation-scheduler`, `multi-asset-scanner`, `alpha-quant-stack`,
   `signal-integrator` and others). Several already carry a peer's comment: *"Scoped, not `git add -A`:
   a bot commit built from a stale checkout"* — this failure mode is known and partially fixed.
2. **`git pull --rebase -X theirs`.** 8 workflows (10 occurrences) pull with this flag:
   `claudes-test-portfolios` (2), `luxalgo-signals` (2), `alpha-engine-etf`, `alpha-equity-breakout`,
   `audit-dashboard`, `dynamic-alpha-engine`, `multi-asset-scanner`, `sports-prediction-market-sync`.
   `-X theirs` resolves a conflict in favour of the *runner's* content, so a long job holding a stale
   copy can push that copy back over newer main. A 63–125 minute job such as `audit-dashboard` is
   precisely the shape that does this.
3. **`audit-dashboard` commits 53 files per run** and one of its runs (17:08) carried the pre-fix blob.

## The rule this produces

- Verify a landed fix by reading the **blob sha** from `contents?ref=main` at least 20–30 minutes
  after the push, not by the push's exit code, and not by `raw.githubusercontent.com` (which served a
  stale blob an hour after the push in this session).
- Prefer the **contents API** for small, high-value file edits: it writes against the current sha and
  cannot silently lose an update the way a stale working tree does. Both fixes in this session were
  re-landed that way.
- Do not remove `-X theirs` from those 8 workflows casually: without it, conflicts fail loudly, which
  turns a silent revert into a red run. That is usually the better failure, but it is a behaviour
  change across 8 live publishers and should be rolled out deliberately.

## Status at close

- `meta-strategy`: re-applied, blob `28fcc272`; durability to be confirmed by the 17:56 run's commit.
- `tools/apply_dsr_probation_labels.py`: diagnostic added (names the conflicting fields), blob
  `9f9627d882`, `build`/`lint`/`guard`/`f821` green.
