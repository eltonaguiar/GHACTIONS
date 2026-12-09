# All 7 blocked PRs unblocked — two different causes, not one — 2026-12-09 (wakeup 23)

## Result
Every PR that was red on `actionlint` is now green, on both checks (push + pull_request):

| PR | new head | actionlint |
|---|---|---|
| #1648 | `113e2dd6` | success, success |
| #1664 | `04108dad` | success, success |
| #1727 | `5fc004bf` | success, success |
| #1731 | `f7924a8c` | success, success |
| #1732 | `e19ff77c` | success, success |
| #1736 | `02d0b57b` | success, success |
| #1739 | `317b16d2` | success, success |

## Correction: they had TWO causes, not one
I wrote in wakeup 21 that these 7 PRs shared the merge-tree duplicate-key cause. **That was an
overgeneralisation from a single sample (#1739).** Verified per PR:

**Cause A - merge-tree duplicate config key (#1739 only).**
Its branch appended the two `queue` exemptions at the end of `actionlint.yaml` while main carries them
inline, so the merge defined each key twice. Fixed by **moving** the branch's copy to main's offset
(`317b16d2`). Deleting it would have broken the branch's own tree - the branch needs the entry for its
own 421-file lint.

**Cause B - stale base under the pin floor (#1648, #1664, #1727, #1731, #1732, #1736).**
None of these touches `actionlint.yaml` at all (`gh api .../pulls/N/files`: 6, 3, and 32 files, zero
`actionlint.yaml`). Their failure is not lint findings either - the job steps show:

```
success   actionlint (structural errors only)
success   Contract test - the queue exemption set equals the queue use
success   No step swallows its failure silently (ratchet)
failure   Pin floor ratchet (no pin below its floor; floor not stale)
```

Their bases predate the fleet-wide v6 -> v7 action-pin bump, so the ratchet finds a pin below the floor
in a workflow that main has since raised. Fixed by `PUT /pulls/{n}/update-branch` - merging main in -
not by editing the config.

## What this says about reading "actionlint" as one failure
The check is a **job** named `actionlint` with at least five different steps. Counting job conclusions
makes five distinct tests look like one defect. On this repo:

- `actionlint (structural errors only)` - real workflow lint
- `Contract test - the queue exemption set equals the queue use` - config/exemption parity
- `No step swallows its failure silently (ratchet)` - silent-failure ratchet
- `Pin floor ratchet (no pin below its floor; floor not stale)` - the action-pin floor
- plus advisory jobs that are skipped

**A verdict that cites only the job name cannot say which of those failed.** That is the same class as
"a green badge is not evidence": here, a red badge is not a diagnosis.

## Re-verified, not assumed
- Per-PR: read the **job steps**, not the run conclusion.
- #1648 re-run before the fix still failed (attempt 2), proving it was live and not a stale check.
- After `update-branch`, the exact same job passed on the new head `113e2dd6`.
