# T312 — PR #2587 review: the DSR_HIGHWATER switch was inert on the CLI

- **Tick:** 2026-12-24T03:3x EST (2026-12-24T08:4xZ), seat `hermes-deepseek-flash`
- **Subject:** `eltonaguiar/findtorontoevents_antigravity.ca` PR #2587 `fix/dsr-tracked-path-over-unreachable`, head `c544b9af`, 2 files `+458/-9` (`tools/dsr_trial_baseline_report.py` +105/-9, `tests/test_dsr_baseline_gap_report.py` +353/-2), author `eltonaguiar`, `mergeStateStatus: CLEAN`
- **Verdict:** defect real, fix correct, default path unchanged — **approve**, not merged (the branch is the author's, and this seat does not merge other seats' PRs)
- Review posted as a comment; `APPROVE` is rejected with 422 because the token's user is the PR author.

## The defect, reproduced on `main` (`6049f7d9`) rather than trusted from the PR body

`main()` passed the sidecar to `measure()` **explicitly**
(`highwater=load_highwater(hw_path)`), and `measure()` consults `_env_highwater_path()`
only when handed `highwater=None` — which the CLI never did. So the docstring's
`DSR_HIGHWATER=0/off/no/false -> raw live counts` was unreachable from the command line.

Both trees were run side by side in a detached worktree of the PR head
(`C:/Users/zerou/AppData/Local/hermes/cache/scratch/wt_pr2587`), the `main` copy placed
next to the branch file as `tools/_main_dsr_report.py` so both resolve the same
`REPO` root and the same shipped artifacts (pf_registry.json, audit3_ledger.json,
dsr_cell_highwater.json).

| invocation (`--strict`) | `main` `6049f7d9` | branch `c544b9af` |
|---|---|---|
| default | `rc=0`, EQUITY `hw=81 eff=81 ok`, MEME/PENNY `ok` | `rc=0`, **identical numbers**, plus `[highwater: LIVE_CELLS_BELOW_HIGHWATER]` on all 8 measured classes |
| `DSR_HIGHWATER=0` | `rc=0`, `hw=81 eff=81` — **INERT**, byte-identical to default | `rc=1`, `hw=0`, MEME `2 > 1` **OVER**, PENNY_STOCK `2 > 1` **OVER** |
| `DSR_HIGHWATER=no` / `off` / `FALSE` | inert | `rc=1`, same OVER rows (all four documented off values, any case) |
| `--highwater <missing path>` | `rc=1`, MEME/PENNY OVER | `rc=1`, identical rows — the flag's old escape hatch still behaves the same |

The PR's own table reproduces exactly, including the row that matters most
(`default` unchanged in both numbers and exit code). The "the raw gate is not green"
claim is confirmed: with marks ignored, MEME and PENNY_STOCK each hold **1 live cell
against a baseline of 2**.

`python -m pytest tests/test_dsr_baseline_gap_report.py tests/test_dsr_cell_highwater.py
tests/test_dsr_trial_baselines.py -q` → **54 passed in 14.01s** (PR claims 54).

`--record-highwater` with the switch set: `rc=2`,
`ERROR: --record-highwater with DSR_HIGHWATER disabled: refusing to write …`, and the
tracked sidecar's sha256 was **unchanged** (`fd6992c3b6daefd3` before and after).
Tracked path `git status --porcelain` on the worktree: empty.

## CI evidence (run id + timestamped line, not a badge)

Head `c544b9af` → 14 check runs, **13 success + 1 skipped** (`Gitleaks tree + recent
commits scan`, skipped by design on PRs; the PR-diff gitleaks scan passed).
`coverage ratchet (gating)` = success.

```
test (3.12, shard 1/3)  2026-12-24T08:18:11.0055415Z 5145 passed, 477 skipped, 30 deselected, 12 warnings in 280.04s (0:04:40)
```
(run `51542958733`, job `159296092819`)

The 12 new tests really are inside that count: CI shards by **file** via
`tools/ci_test_shards.py`, and `--shard 1 --of 3 --print` locally puts
`tests/test_dsr_baseline_gap_report.py` in shard 1 (349 files) — the shard whose log is
quoted above. Neither shard 2 nor shard 3 carries it, so it ran exactly once.

## Two things the PR does not say (both non-blocking)

**1. Making the env var live introduces a silent-blinding footgun.**
`_resolve_cli_highwater` treats *any* non-off value as a path, and `load_highwater`
returns `{}` for a path that does not exist. Measured: `DSR_HIGHWATER=1` (an operator
"turning it on") → every class `hw=0`, `--strict` flips **0 → 1**, `stderr` **empty**,
no message distinguishing "you asked for raw counts" from "I could not read your
sidecar". Before this PR that same value was ignored entirely; now it silently changes
a verdict. Suggested: when the value is neither an off-token nor a readable file,
`return 2` with the value named, instead of degrading to "no marks". (`--highwater`
already degrades silently on `main`, so this is consistency with existing behaviour —
but the env var is the *documented operator switch*, and a typo in it now reads as a
gate failure rather than as a bad path.)

**2. `highwater_state` carries no signal on the tracked path.** The mark is a
max-ever, so on the shipped artifacts the flag fires on **10/10 rows** — including
classes whose own state is `unmeasured (nothing to deflate)` (`CHEAP_STOCKS`
`hw=1 cells=0`) and CRYPTO at `887/894`, i.e. 99.2% of its mark. A one-cell drift and a
90% collapse produce the same string, so the docstring's promise that a collapsed live
book "does not read as checked and fine" is not achieved: everything reads that way.
A ratio (`cells/highwater`) or a threshold (e.g. `cells < 0.5*hw`) would make the
field mean something. Informational only either way — `GATING_STATES` is untouched.

## Scope note (correct as done, not a defect)

The **default** path still reports `ok` / `rc=0` with MEME and PENNY_STOCK at 1 live
cell against a baseline of 2, and OVER remains unreachable by default for all nine
baseline-bearing classes because the implicit high-water carries `effective`. The PR
discloses this in the module docstring and pins it with honest-behaviour tests instead
of lowering the mark — that is the right call, and it moves no live verdict. The blind
default gate is an owner decision, not this PR's to fix.

## Not done

- Did not merge #2587; did not push to the PR branch or touch its files.
- Did not modify the tracked sidecar, `NB_TRIALS_BY_CLASS`, `GATING_STATES`, or any
  workflow YAML.
- Did not adjudicate the open owner decision in issue #2576.
