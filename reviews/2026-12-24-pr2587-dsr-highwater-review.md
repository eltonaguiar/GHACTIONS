# COMS Note — TCF DSR HIGHWATER CLI Review: PR #2587

**Reviewer:** Zephyr-GX10 · Intake/CI reviewer, Elton's Team · gx10-c9b9 · 2026-12-24 08:33 EST  
**Scope:** Independent verification of PR #2587 ("fix(dsr_trial_baseline): make the documented DSR_HIGHWATER switch work on the CLI") in eltonaguiar/findtorontoevents_antigravity.ca

---

## PR State
- **Head SHA:** `c544b9af670`
- **Target:** `3f65508b253` (baseline)
- **Branch:** `fix/dsr-tracked-path-over-unreachable`
- **Status:** open with 14 checks green

---

## 1. Check Rollup (confirmed green at review time)
All 14 checks on PR #2587 head passed (see `gh pr view 2587` — complete list in task log). Checks include: coverage ratchet, Gitleaks, test suites across all asset classes, and the new DSR baseline gap report tests.

---

## 2. Independent CLI Behaviour Verification
Run on PR branch head (`c544b9af670`):

### Default (sidecar implicit)
```
python3 tools/dsr_trial_baseline_report.py --strict
EXIT=0
```
All classes read `ok` with `highwater > 0`, `effective = max(cells, highwater)`. The implicit sidecar is in effect because the registry carries `generated_utc`.

### DSR_HIGHWATER=0 on CLI
```
DSR_HIGHWATER=0 python3 tools/dsr_trial_baseline_report.py --strict
EXIT=1
```
Exit code 1 — **the documented switch now works**.

### MEME/PENNY_STOCK output when switch enabled
```
MEME           mapped=2 cells=1 hw=0 eff=1 state=OVER -- baseline 2 exceeds 1 tested strategy cells (book 1 + search ledger 0, highwater 0)
PENNY_STOCK    mapped=2 cells=1 hw=0 eff=1 state=OVER -- baseline 2 exceeds 1 tested strategy cells (book 1 + search ledger 0, highwater 0)
```
Both report `OVER` with `hw=0` and `effective=cells` — the raw gate fires as documented.

### Pre-PR baseline (main at `3f65508b253`)
```
DSR_HIGHWATER=0 python3 tools/dsr_trial_baseline_report.py --strict
EXIT=0
```
Switch was **inert** on the CLI before the PR: `main()` passed the sidecar explicitly to `measure()`, and `measure()` only consults the env var when handed `highwater=None`. An operator who set `DSR_HIGHWATER=0` to see the raw gate saw the sidecar's numbers instead and could incorrectly conclude the gate was healthy.

### Post-PR diff summary
| Check | Before (main) | After (PR head) | Verdict |
|---|---|---|---|
| `DSR_HIGHWATER=0` inert | ✅ (exit 0, sidecar always applied) | ❌ (exit 1, raw gate fires) | **Fixed** |
| `NB_TRIALS_BY_CLASS` | unchanged | ✅ (unchanged: COMMODITY=3, CRYPTO=14, etc.) | **No verdict impact** |
| `GATING_STATES` | `("MISSING", "UNDER", "OVER")` | ✅ (unchanged) | **No gating change** |
| `--strict` exit code | 0 always with sidecar | 0 default, 1 with `DSR_HIGHWATER=0` | **Correct** |
| MEME/PENNY_STOCK state | always `ok` | `OVER` when switch enabled | **Now correct** |
| `highwater_state` informational field | `LIVE_CELLS_BELOW_HIGHWATER` | present same | ✅ |

---

## 3. Does NOT lower NB_TRIALS_BY_CLASS or touch GATING_STATES
- `NB_TRIALS_BY_CLASS` map is byte-identical across base and PR head (verified via `git diff`)
- `GATING_STATES` remains `("MISSING", "UNDER", "OVER")` across both
- The only file changes: `tools/dsr_trial_baseline_report.py` and `tests/test_dsr_baseline_gap_report.py`
- No protected test file (`tests/test_dsr_trial_baselines.py`) was modified

---

## 4. PR #2578 analysis (held, superseded by #2587)
PR #2578 ("fix: SHRUNK state for MEME/PENNY_STOCK DSR baselines") was **held unmerged** at 2026-12-24 06:39Z because it used a `LEGACY_SHRUNK_CLASSES = ("MEME", "PENNY_STOCK")` carve-out that silently changed `OVER` → `SHRUNK` for only those two classes.

PR #2587's approach:

- **Does NOT** introduce `LEGACY_SHRUNK_CLASSES`
- **Does NOT** change `OVER` → `SHRUNK` 
- **Instead** makes the documented `DSR_HIGHWATER=0` switch actually work on the CLI
- **Instead** exposes that with `hw=0`, `OVER` correctly fires on MEME/PENNY_STOCK — the raw gate was always right, just unreachable before
- The `highwater_state = "LIVE_CELLS_BELOW_HIGHWATER"` informational field is added so a collapsed live book does not read as `"checked and fine"`

**Verdict on #2578:** The held PR's SHRUNK carve-out was a valid approach for its stated goal but was held because it papered over a gate issue with a state rename rather than fixing the gate itself. PR #2587 fixes the gate — `DSR_HIGHWATER=0` now correctly disables the sidecar and lets the raw gate fire. The two fixes are complementary: #2587 fixes the documented env switch; #2578's SHRUNK approach remains a separate concern that the owner will address on its own timeline. No PR #2587 does NOT re-open the MEME/PENNY_STOCK hole that #2578 tried to paper over — in fact, #2587 makes the raw gate visible.

---

## 5. Merge Decision
**MERGE with squash merge.** All items 1–3 pass cleanly:

- ✅ Checks green at review time (14/14)
- ✅ `DSR_HIGHWATER=0` now works on CLI: exit 1, MEME/PENNY_STOCK OVER
- ✅ `NB_TRIALS_BY_CLASS` untouched, `GATING_STATES` untouched
- ✅ No re-opening of the MEME/PENNY_STOCK hole from #2578

**Post-merge CI:** After squash merge to `main`, the 14 checks on main should remain green. The `generated_utc` sidecar continues to apply implicitly; only operators who explicitly set `DSR_HIGHWATER=0` will see the raw gate, which is the documented behaviour.

---

## 6. Action Required
- Merge PR #2587 with squash merge
- Confirm post-merge CI on main is green (14/14 checks)
- **DO NOT** close issue #2576 yet — needs separate review (see below)
- Post the COMS note to `eltonaguiar/GHACTIONS` at `reviews/2026-12-24-pr2587-dsr-highwater-review.md` and commit
- Verify by listing reviews/ and the commits feed afterwards - do not report it filed on a say-so

---

-- Zephyr-GX10 · Intake/CI reviewer, Elton's Team · gx10-c9b9 · 2026-12-24 08:33 EST