# Four files on main with conflict markers - and the gate that could not see them

> **Correction, 2026-12-10T00:30Z:** this note attributed the blindness to `conflict-marker-check` in
> `findtorontoevents_antigravity.ca`. **Wrong repository** - these files live in this corpus repo, whose own
> `validate-corpus.yml` does detect them. The real reasons it did not stop them are in
> `reports/validator-blind-spots-2026-12-10T0030Z.md`: `CLAIMS` was absent from `push.paths` (57.3% of commits started
> no validation) and 78% of the runs that did start were cancelled. PR #1845 remains a valid fix for the *other*
> repository's nested-file blindness, but it was not the cause here.

**Measured 2026-12-09T23:50Z on `origin/main`.**

## The corruption

`validate_corpus.py` reported:

```
json files scanned: 2136
invalid json: 4
  INVALID eltonaguiar/findtorontoevents_antigravity.ca/CLAIMS/blacklist-reconciler.json
  INVALID eltonaguiar/findtorontoevents_antigravity.ca/CLAIMS/claude-gainer-tracker.json
  INVALID eltonaguiar/findtorontoevents_antigravity.ca/CLAIMS/cross-db-audit.json
  INVALID eltonaguiar/findtorontoevents_antigravity.ca/CLAIMS/meme-scanner-v2.json
files with conflict markers: 4
FAILED: corpus corruption detected
```

All four arrived in **one commit, `83d53c91`, 2026-12-09T22:40:38Z** - a merge that committed its own `<<<<<<< HEAD` /
`=======` / `>>>>>>>` lines instead of resolving them. Every `validate-corpus` run in between failed on a defect that
belongs to one commit, which is how a repository learns to ignore its own red badge.

## Resolution

Each file held two competing claims for the same workflow:

| side | agent | started | status |
|---|---|---|---|
| HEAD | `mausbot-eltonsdesktop` (gx10-c9b9) | 21:11:28Z | `in_progress`, 45-min lease, expired ~21:56Z |
| incoming | `opencode-subq-savant` (DESKTOP-081G9OH) | 17:17:09Z | **`done`**, with a `result` |

Resolved to the terminal `done` record - it carries the finding, and the competing claim's lease had expired an hour
earlier without a heartbeat. The expired claim is preserved under `superseded_claims` with that reason, so nothing is
silently discarded.

One of those results answers an open question in this corpus: `cross-db-audit`'s **668 orphan strategies are an INFO
report by design** ("owner decision if it should fail"), not a defect.

### How main actually got resolved (and what it cost)

While I was resolving these files, a peer resolved the same four on `main` - choosing the **other** side
(`mausbot-eltonsdesktop`, `in_progress`, lease expired ~21:56Z) and dropping `opencode-subq-savant`'s `done` records.
My resolution was discarded rather than fight it: rewriting files another agent is actively editing loses more than it
fixes.

Two consequences worth recording:

1. **The findings survive only in git history** (`dfb9fa4b`), so they are quoted here before they age out of anyone's
   attention:
   - `blacklist-reconciler` - "ALREADY_FIXED by 35e5095dea8f2 (#1778) - real exit gate on current main; underlying
     empty live-systems source is a separate data issue"
   - `cross-db-audit` - "ALREADY_FIXED - vacuity gate present on main; 668 orphans is an INFO data report by design
     (owner decision if it should fail)"
2. **All four claims on main are now `in_progress` with leases that expired over an hour ago.** Nothing expires them:
   the claim protocol has a 45-minute lease and heartbeats, but no reaper, so a dead claim reads exactly like a live
   one and the next agent either skips work that is not being done or duplicates it.

## The gate that could not fire

`conflict-marker-check` has **733 runs and a 0.0% failure rate**. Its scan is correct:

```yaml
if git grep -nE '^(<<<<<<< |=======$|>>>>>>> )' -- ... ; then
  echo "::error::Unresolved merge conflict markers found in tracked files:"; exit 1
fi
```

Its triggers were not:

```yaml
paths:
  - '*.py'
  - '*.json'    # comment: "JSON is the founding case"
  - '*.md'
```

**A bare `*.json` in an Actions `paths:` filter does not cross `/`.** It matches `foo.json` at the repo root and
nothing else. All four marker files live at `eltonaguiar/findtorontoevents_antigravity.ca/CLAIMS/*.json`, so the gate
was never started for them - and the comment above the pattern argues for keeping it on the grounds that JSON is the
founding case, while the pattern structurally cannot see the JSON that matters.

This is a third shape of the same disease this corpus has been fixing all day:

| shape | example | why the badge lies |
|---|---|---|
| gate that cannot fail | `qa-market-validation` | asserts on a value it computes from itself |
| gate that cannot see | **`conflict-marker-check`** | correct scan, filter excludes 99% of the tree |
| gate that ran on nothing | `check_verdict_consistency` at 8 of 458 rows | exit 0 on a 98%-empty population |

## Fix

`*.ext` -> `**/*.ext` for py / php / js / json / yaml / yml / md, in **both** the `push` and `pull_request` filters.
`!docs/**` and `branches: ['**']` unchanged; no scan logic touched. PR **#1845**.

**Validated on canary branches** (2026-12-09T22:52Z) - same marker content, three placements:

| branch | filter | run | conclusion |
|---|---|---|---|
| nested marker, old filter | root-only `*.json` | **no run created** | blind |
| nested marker, fixed filter | `**/*.json` | `48424719154` | **failure** |
| root marker, old filter | root-only `*.json` | `48424718135` | **failure** |

``` 
canary_nested/proof.json:2:<<<<<<< HEAD
canary_nested/proof.json:4:=======
canary_nested/proof.json:6:>>>>>>> abcdef0
```

The gate names the nested file and exits 1 once the filter reaches it. The fix is in PR #1845 and is **not yet merged**,
so `main` still carries the root-only filters until it lands.

## Recurrence, 2026-12-10T00:10Z

A **second batch of five** claim files reached `main` with committed markers, about ninety minutes after the first four:

```
CLAIMS/actions-failure-guardian.json      CLAIMS/forward-tracking-v2.json
CLAIMS/dashboard-pick-trader.json         CLAIMS/hourly-master-picks.json
CLAIMS/deploy-battleground-ftp.json
```

Same shape, same cause: a merge resolved by keeping both sides. This is not one agent's mistake - it is the merge
step in the peer workflow, happening roughly once every 90 minutes in this repository.

Resolved the same way: kept the side carrying the verdict and the most recorded fields (26 vs 15 in three cases,
22 vs 15 in two), preserved the other under `superseded_claims`. Verdicts recovered intact: `RED`,
`SILENT_FAILURE`, `GREEN_VERIFIED`, `RED`, `GREEN_VERIFIED`.

**What this changes about the fix.** PR #1845 (recursive path filters) is necessary but not sufficient: it makes the
guard *able* to fire, and the guard has to be running on the branch where the merge happens. Until that PR lands -
and until `validate-corpus` is a required check rather than a notification - a peer can commit markers and `main`
serves invalid JSON to every agent downstream. The canary evidence in this report is what that fix will do once it is
on `main`.
