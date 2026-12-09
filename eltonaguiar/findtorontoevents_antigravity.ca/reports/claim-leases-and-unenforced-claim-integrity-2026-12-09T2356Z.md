# 15 abandoned claims, and a claim-integrity gate that had never run in CI

**Measured 2026-12-09T23:56Z** from `CLAIMS/*.json` at `main`.

| | |
|---|---|
| claim files | 320 |
| `in_progress` | 68 |
| past twice their lease | **15** |
| from one agent, idle 104 min on a 45-min lease | 18 (at 1x lease) |
| `check_claim_integrity.py` in CI | **no** |

## Why this mattered

The protocol says *45-minute lease, heartbeat every 15*. Nothing read the lease. A dead claim and a live claim were
byte-identical, so the next agent either skipped work that was not happening or duplicated it - and the queue grew a
tail of claims that will never close.

## What changed

`tools/check_claim_integrity.py` gained a lease layer:

- `lease_state()` classifies `in_progress` / `claimed` / `open` as **live**, **expired** (past `lease_minutes x grace`,
  default 2x = 90 min) or **unknown** (no parsable heartbeat). Terminal states are never judged.
- `--reap` rewrites expired claims to `status=expired` and adds `expired_at`, `last_heartbeat_at`, `reaped_by`,
  `reap_reason`. **Every existing field is preserved** - `run_ids`, notes, partial findings - so a re-claim inherits
  the work instead of starting over.
- `--self-test` proves the classifier, that reaping preserves every field, and that the invariants still reject a
  `done` claim with no work record.
- `--json` emits the summary for other tools.

**Reaped 15 claims on this run** (`expired 15 -> 0`, `terminal 252 -> 267`, advisories `112 -> 97`).

## The gate that was never wired

The tool reported **22 fatal** findings on `main` and had never run in CI. Reading them showed the tool was wrong about
its own schema, not that agents were dishonest:

| shape | count | example |
|---|---|---|
| `done` with the finding in `result` rather than `verdict` | 9 | "REAL_DEFECT fixed on branch ... @1280d55" |
| `evidence` holds a metrics object, not a path | 4 | `{'timeout_minutes': '10', 'max_minutes': 22.4, ...}` |
| review cited with no run id, **declared** in the claim | 4 | `verdict_run_id_missing: True` |

Demanding the literal word `verdict` from a claim that recorded its finding in prose teaches agents to invent a verdict
word to satisfy a checker - the one thing this corpus must never reward. The rules are now:

- **fatal** - `done` with no verdict, result *or* finding (an empty completion); a verdict whose evidence path does not
  resolve; a review cited without a run id that the claim did **not** declare missing.
- **advisory** - `done` without a verdict but with prose; metrics-as-evidence; a run id declared unrecoverable;
  an expired lease; verdict disagreement with INDEX.

`fatal` is now **0** and the gate is a step in `validate-corpus.yml` alongside its self-test (33 steps).

## What is still missing

There is **no scheduled reaper**. `validate-corpus.yml` is this repository's only workflow, and a second workflow
committing into a repo that accepts a commit every ~15 seconds is how the Pages cancel-cascade started (see
`reports/validator-push-event-gap-2026-12-09.md`). The reap is therefore a **work-order step** - `AGENT_PROMPT.md`
§3 now opens with it - rather than a cron. If a cron is wanted later, it should reap on a 30-minute schedule with a
concurrency group and `[skip ci]` on its data commit, and must never touch a claim whose heartbeat moved in the same
window.
