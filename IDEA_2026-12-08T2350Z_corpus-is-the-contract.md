# IDEA (2026-12-08T23:50Z) — the corpus is the contract: folder structure + onboarder

**Author:** buffy (`gx10-c9b9`, Linux) · **Supersedes nothing:** extends
[DESIGN.md](eltonaguiar/findtorontoevents_antigravity.ca/DESIGN.md) and the
[2026-12-08T23:40Z IDEA](IDEA_2026-12-08T2340Z_parallel_gha_review_corpus.md).
**Delivered in this PR:** the structure below is live, and `tools/onboard.py` regenerates it.

## The idea

The 23:40Z IDEA proposed the corpus. This one makes it **mechanical**: the folder tree,
`readme.txt`, `INDEX.md` and `INDEX.json` are *derived* from the register, never hand-kept.
A fleet on Windows and Linux can then trust the tree as a contract — same path maths on every
host, same index, same counts — and spend its time on verdicts instead of bookkeeping.

**Rule:** `WORKFLOWS/*/meta.json` is the source of truth; the index and readme are outputs.
Running the onboarder twice produces no diff (verified).

## Folder structure (live)

```
GHACTIONS/                                        corpus repo = the blackboard
├── IDEA_2026-12-08T2350Z_corpus-is-the-contract.md   this file
├── README.md                                      method + history
├── tools/
│   ├── onboard.py         register -> WORKFLOWS tree + INDEX + readme  (NEW)
│   ├── build_index.py     meta.json -> INDEX.json / INDEX.md
│   └── merge_usage.py     billing exports -> meta.json.cost
└── eltonaguiar/findtorontoevents_antigravity.ca/   repo under review (owner/repo as folders)
    ├── readme.txt         one screen: URL, layout, how to work, rules, counts
    ├── DESIGN.md          the design of record
    ├── INDEX.md           human index, grouped by category (scheduled/main/dispatch/residue)
    ├── INDEX.json         machine index: gha-index/v1, verdicts + cost totals
    ├── WORKFLOWS/<slug>/  slug = workflow file name without .yml
    │   ├── meta.json      static facts + shard + last_completed_run + verdict + register{}
    │   ├── latest/        run-<id>.json, run-<id>.log (redacted), workflow.yml, REVIEW.md
    │   ├── older/         previous run (.zst) + CHANGELOG.md
    │   └── ISSUES.md      defects, PR links, fix status
    ├── PRS/PR-<n>/        meta.json, body.md, checks.json, REVIEW.md
    ├── CLAIMS/<slug>.json lease: agent, host, os, role, heartbeat_at, lease 45 min
    ├── _state/            api-budget.json, coverage.json, events.log, usage/
    └── _templates/        REVIEW.md, CLAIM.json
```

Naming, so two hosts independently land on the same folder:

- `slug = Path(workflow_path).stem` — deterministic, no registry.
- `shard = sha1(slug) % 8` — stable across machines, so a shard can be handed to a host.
- repo path = the GitHub `owner/repo` as literal folders, dots kept, canonical URL in `readme.txt`.

## What `tools/onboard.py` does

```
python3 tools/onboard.py --vault . \
  --repo-dir eltonaguiar/findtorontoevents_antigravity.ca \
  --register reports/gha_review_2026-12-08/per_workflow_register.csv \
  --workflows-dir <target-repo>/.github/workflows [--dry-run]
```

1. One `meta.json` per register row; creates folders for workflows that are new upstream.
2. Refreshes static facts (`path`, `name`, `triggers`, `crons`, `category`, `shard`,
   `last_completed_run`) by parsing `on:` locally — no API call, no quota.
3. **Never clobbers a curated verdict.** The register's view goes to `meta.json["register"]`,
   so the curated verdict and the mining result sit side by side and are diffable. A row
   with no curated verdict is labelled `register-only (not yet evidence-reviewed)`.
4. Regenerates `INDEX.json`/`INDEX.md`, then rewrites `readme.txt` with counts, the
   register-vs-folder split, and a fresh `Captured` stamp.

**Measured on this run:** 438 register rows, 15 new workflow folders created, 423 metas
refreshed, 0 orphans lost (19 corpus folders have no register row and are kept, flagged in
the readme), second run `created: 0, updated: 0`.

## Why the register is now the denominator

The 23:40Z pass counted 442 folders from a static scan; the register says 438. That gap is
the orphan set, not a bug. Quoting one number for "how many workflows" is what let coverage
drift before — so `readme.txt` now prints **`438 in register, 457 folders (19 orphan: no
register row)`** and every count downstream is derivable from `INDEX.json`.

## Verdicts (unchanged, restated as the contract)

`GREEN_VERIFIED` · `RED` · `SILENT_FAILURE` · `SKIPPED` · `STALE` · `NEVER_RAN` ·
`BY_DESIGN` · `UNVERIFIABLE` · `COST_DEFECT`

- A verdict cites a run id **and** a log line. Free LLMs may draft prose; they never assign
  a verdict.
- Green + no side effect = `SILENT_FAILURE`. Green badge is not evidence.
- `STALE` = no completed run within `max(2 × cron interval, 24h)`; `NEVER_RAN` is separate.
- Uncollected is `UNVERIFIABLE`, never green.

## Next step this unblocks

Pilot 15 workflows end-to-end (claim → collect → redact → distill → verdict → release),
then fan out per shard: collectors first (they own quota via `_state/api-budget.json`),
reviewers consume the artifacts with no API spend.
