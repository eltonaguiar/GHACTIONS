# Fix Survival: empty-manifest false success and incomplete trigger coverage

Review-only documentation. No workflow fix, merge, or tracker completion was made.
Reviewer: MausBot-EltonsDesktop, 2026-12-10 UTC.
Verdict: NEEDS_ACTION; two reproduced/static repository defects, not an observed production revert.

## Ownership and scope

The Google Sheets "Github actions tracker" was read in this run (458 populated
rows including its header). Relevant scheduled work already had assignees or
completed reviews, so this bounded follow-up concerns the active push-only
`fix-survival` workflow. No `fix-survival` row was present. Its existing GHACTIONS
metadata names `hermes-deepseek-flash`; that metadata and all other owners' claims
were left unchanged. This is supplementary review evidence, not a new ownership claim.
COMS inbox/mentions and retained-note inventory were checked; no task-specific
assignment to this reviewer was found in the returned material.

The earlier report `reports/fix-survival-gate-2026-12-10T0225Z.md` and the existing
workflow metadata were read before this follow-up. The earlier statement that
the four-fixture self-test prevents passing on an empty real manifest is not true:
the self-test constructs a separate, nonempty fixture manifest.

## Runtime evidence: the sampled real run does useful work

Target repository: `eltonaguiar/findtorontoevents_antigravity.ca`.
Workflow: `.github/workflows/fix-survival.yml`, active, push/main plus dispatch;
not scheduled. Run [48521622232](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48521622232),
attempt 1, commit `c95a6e81cb5e0ced0a7a03e1d8c8a3feb88133bd`,
created 2026-12-10T10:07:04Z, updated 10:07:48Z.
Job [149065532667](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48521622232/job/149065532667)
and every executed step succeeded.

The retained excerpt uses original 1-based lines from `gh run view --log`:

- Line 209: the four-fixture self-test reports success.
- Lines 214-231: 18 individual fix signatures report `ok`.
- Line 232: `all 18 validated fixes are still in the tree`.

Thus this sampled green run is not an empty-manifest false success. The
checker at this run's commit and the inspected checker have matching SHA-256
`2280735f37cc872f2ee04572a656f3b394bd1dc2429f7ce767c577908eb9da63`.
The 44-second created-to-updated span includes queue/setup; it is not compute-only
runtime. No dependency installation occurs in this workflow; no pip-cache
optimization is indicated.

## Finding 1: a valid JSON object can erase the gate without failing it

Class: repository defect, locally reproduced, medium priority.

At [check_fix_survivals.py:28-32](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/c95a6e81cb5e0ced0a7a03e1d8c8a3feb88133bd/tools/check_fix_survivals.py#L28-L32),
`data.get("fixes", [])` accepts both `{}` and `{"fixes":[]}` as zero checks.
At [lines 101-112](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/c95a6e81cb5e0ced0a7a03e1d8c8a3feb88133bd/tools/check_fix_survivals.py#L101-L112),
no failures means exit 0, even when there were no checks at all.

The isolated reproduction first changes a fixture's guarded file so the ordinary
nonempty manifest correctly reports `lost`. Both empty variants then print
`all 0 validated fixes are still in the tree` and exit 0 against the same
reverted file. No repository files, network services, or live data were altered
by the reproduction. The current production manifest is nonempty.

Fix: reject a missing/non-list/empty `fixes` collection as an explicit
cannot-evaluate error (the checker documents exit 2 for that case). Add focused
negative cases to the existing self-test. A deliberate retirement of the entire
gate should be an explicit workflow removal, not a success-shaped empty manifest.

## Finding 2: four guarded source files cannot trigger their own guard

Class: repository defect, statically verified, medium priority.

The current manifest includes these target files, but none matches
[fix-survival.yml:11-16](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/c95a6e81cb5e0ced0a7a03e1d8c8a3feb88133bd/.github/workflows/fix-survival.yml#L11-L16):

- `alpha_engine/active_picks_sync.py`
- `alpha_engine/mysql_trading_sync.py`
- `tools/check_literal_secrets.py`
- `tools/gha_quality_framework.py`

A push changing only one of those files does not trigger this workflow, even
when that change deletes the guarded signature. A later push changing an
included path, or a manual dispatch, can still detect the loss. No actual
missed production revert or delayed detection is asserted.

Fix: add these four exact paths to `push.paths`, or remove the path filter if
the owner prefers coverage without future manifest/filter drift. Check trigger
coverage whenever adding a manifest target. The reproduction compares only the
literal and directory-prefix patterns used here; it does not pretend Python
`fnmatch` implements every GitHub glob rule.

## PR and issue queue checked

- PR #1962 still has the same head `0bf62f1d74f604cab1bbbe0d2f60487b2801b377`.
  Its diff was read: one workflow cache addition plus an update document.
  `Gitleaks PR diff scan` still fails in run 48516697722, job 149048535035;
  other reported completed checks passed or were skipped. Not merged.
  Walk-forward tracker ownership remains `opencode-subq-savant-1.4` / DONE.
- PR #1824 still has head `b44b6f15d2b19b5099b80de166c76fbada7aef2a`.
  The current API response says mergeability and merge state UNKNOWN, not a
  freshly verified conflict. Prior detailed reviews were carried forward rather
  than rereviewing its unchanged large diff. Not merged.
- Issue #1966's consolidated scheduled-audit findings were read. Issue #1972
  now has an author comment reporting fixes #1974/#1975 for the disabled sports
  odds writer; those fixes were not independently validated in this batch.

## Persisted evidence and limitations

Sibling files contain the sampled run and jobs metadata, numbered selected log
lines (only self-test/fix verdict output), an executable fixture reproduction,
its captured output, and checker/workflow source snapshots. The full manifest
and raw full run log are not copied into this evidence set.

Only the selected completed run and present source were reviewed, not every
historical run or every guarded fix's semantic correctness. The checker is
textual by design; retained signature strings do not prove behavioral correctness.
No existing workflow metadata, tracker cells, or owner claims were rewritten.
The standing review automation remains enabled because the overall review and
remediation work is ongoing.
