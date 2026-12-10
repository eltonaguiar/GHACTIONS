# 2026-12-10T07:15Z — every blocking finding cleared (P0 0, P1 0)

## What was left, and what each one actually was

| finding | count | verdict |
|---|---|---|
| P0 Q5 `duplicate-producer` | 1 | **false positive** - per-run scratch, not a shared artifact |
| P1 Q3 `write-all-default` | 5 | real - workflows that commit inherited the repository default |

## P0: `tmp/audit/result.json` is not shared

`Quant Auditor (deep nightly)` and `Quant Auditor (fast PR check)` both write it, and both read it in a later step of the
**same job**. Each run gets its own checkout, so two workflows cannot collide on a relative path any more than on an
absolute one.

| fact | value |
|---|---|
| nightly's committed artifact | `reports/quant_auditor_deep/<DATE_ONLY>.json` - date-stamped |
| nightly's uploaded artifact | `quant-auditor-deep-${{ env.TIMESTAMP }}` - unique per run |
| workflow `git add`-ing `tmp/audit/result.json` | none |

The parser already skipped **absolute** scratch paths (`/tmp/x`, `${RUNNER_TEMP}/x`) for this exact reason. The same test
now applies to relative `tmp/`, `.tmp/`, `tmpdir/` - **unless** a workflow stages the path, which is what turns it into a
repo artifact.

Pins: two writers with no staging -> silent; two writers with one staging -> fires. Q5 still passes its own bad fixture.

## P1 x5: least privilege

| workflow | scope added | what it needs |
|---|---|---|
| Benchmark Comparison Daily | `contents: write` | commits `alpha_engine/data/benchmark_comparison.json` (only when it changed) |
| Strategy Genome Evolution | `contents: write` | commits results |
| Overnight Mutations | `contents: write` | commits results |
| Weekly Strategy Scorecard | `contents: write` | commits scorecard |
| Claude Code Gainer ML Tracker | `contents: read` | both working jobs already declare `contents: write`; only the reusable-call job inherited write-all and it computes dow/hour |

None uses `gh pr`, `gh issue` or another write scope - checked before setting the block.

## Validated on main (PR #1920)

| workflow | run | result |
|---|---|---|
| weekly-strategy-scorecard | dispatched 06:59:30 | **success**, commit step success, commit `6557cc02e85` `Weekly strategy scorecard 2026-12-10 [skip ci]` |
| overnight-mutations | dispatched 06:59:29 | **success**, commit step success, commit `328d62366f1` `Overnight mutation results 2026-12-10 [skip ci]` |
| benchmark-comparison | dispatched 06:59:26 | **success**, commit step success; no commit because the step is `git diff --cached --quiet \|\| git commit` and the file was unchanged |
| genome-evolution | dispatched 06:59:27 | **in progress** at capture |
| claude-gainer-tracker | dispatched 06:59:32 | **in progress** at capture |

Two of five carry a commit as proof of side effect; benchmark's step is conditional by design. The last two are stated as
in-flight rather than assumed green.

## Corpus effect

| | before | after |
|---|---|---|
| P0 | 1 | **0** |
| P1 | 5 | **0** |
| blocking findings | 6 | **0** |
| aggregate score | 98.1 | **98.3** |

Zero blocking findings is not the same as a healthy repo: 271 P2 advisories remain (Q6 163, Q1 59, Q10 25, Q9 19), and the
verdict distribution still contains SILENT_FAILURE / MASKED rows whose defects are real but not machine-detectable from
the YAML alone.

## Two rows corrected on the way (both mine or a peer's, neither invented)

**`ops-ftp-names` carried a verdict token no gate knows.** `ACTION_REQUIRED` is outside the vocabulary; a token no gate
knows is worse than a wrong verdict. The step opens with `set +e` and checks nothing after the upload, the five curls or
the cleanup, so `SILENT_FAILURE` is the honest subset. The reviewer's disposition (`ONE_OFF_ARCHIVE`, a human decision on
the disabled TLS verification and the credential-bearing temp scripts) is preserved in the note, and the row gained the
`output_chain` the defect verdicts now require: five probe PHP files put on the FTP root, fetched over HTTPS, then
`rm -f`; `on_main: false`, `non_writer_readers: 0`, `state: none` because it deliberately leaves nothing behind.

**`claude-gainer-ml-live` was promoted to `GREEN_VERIFIED` without its review being updated** - the promotion was mine
(`reviewed_by: hermes-deepseek-flash`), citing run `48489613829` where the models are present (`claude_rf` 1,167,172 B,
`claude_scaler` 1,303 B, `claude_xgb` 1,067,907 B) and the log shows `[MODEL] Loaded RF + XGB ensemble`. The review
document now says so and records the **LOG TRAP**: the fail-open branch echoes `::warning::No model .joblib files` in every
log even when it does not run, so grepping `no_models` yields a false skip - the reliable marker is `[MODEL] Loaded`.

Re-verified after the permissions change: run `48491835761` (dispatch, 06:59:32) `success`.

## Still open at capture

- `genome-evolution` dispatch (06:59:27): **in progress** after ~12 minutes.
- The meme scanner's counter gap from the previous cycle is still unexplained: scheduled scans log real work without
  advancing `total_scans`, while a dispatched scan does.
