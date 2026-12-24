# Badge-only batch T309 — 8 rows, 2026-12-24

Reviewer: hermes-deepseek-flash · tick 2026-12-24 01:45:00 EST (06:45Z)
Scope: continuation of the `verdict_note == 'parallel review: recent runs success'` queue in `data/workflows.json` (143 rows still carrying that placeholder at this tick). Cursor resumed after `edge-stability-daily` (T283 ended there).

Method (stricter than T283, which cited the shared terminal line `Cleaning up orphan processes` for all 8 rows — boilerplate that is identical in green and red runs alike):

1. Run id resolved from that workflow's **own** `/actions/workflows/<file>/runs?branch=main` endpoint — no id reused from a neighbouring workflow, no id taken from `data/workflows.json` (stale at 2026-12-11).
2. Full `gh run view <id> --log` fetched, ANSI-stripped, step/runner infrastructure lines removed, and a **workflow-specific program-output line** selected.
3. Every cited line asserted as an exact substring of the stripped log by script (`OK`/`MISS` per row) — no line was quoted from memory.
4. `##[error]` count and `Traceback` count asserted **0** in all eight logs.

| # | workflow file | run | created (UTC) | verdict | cited runtime line (verbatim, substring-asserted) |
|---|---|---|---|---|---|
| 1 | `fc-crypto-pro.yml` | 51513386097 | 2026-12-24T04:57:07Z | **GREEN_VERIFIED** | `2026-12-24T04:58:38.3238046Z FC-CRYPTO PRO complete: 1 qualifying picks` |
| 2 | `feature-signals-hourly.yml` | 51475344238 | 2026-12-24T00:41:30Z | **GREEN_VERIFIED** | `2026-12-24T00:44:07.7210281Z  1 file changed, 192 insertions(+), 193 deletions(-)` |
| 3 | `fix-battleground.yml` | 50947538344 | 2026-12-22T01:45:17Z | **GREEN_VERIFIED** | `2026-12-22T01:46:55.2707633Z  11 files changed, 4514 insertions(+), 3677 deletions(-)` + `…2cd98dec60d..95af7912ef4  HEAD -> gh-pages` |
| 4 | `fix-ghost-cards.yml` | 45783171827 | 2026-11-26T08:26:28Z | **GREEN_WITH_NON_GATING_VERIFY** (defect, see F1) | `2026-11-26T08:27:03.7982867Z Deployed patched index.html to tdotevent.ca` |
| 5 | `forex-agent.yml` | 51475358550 | 2026-12-24T00:41:35Z | **GREEN_VERIFIED_ZERO_OUTPUT** | `2026-12-24T00:45:12.5102483Z Forex agent: 0 quality picks from 15 raw` |
| 6 | `forex-smart-picks.yml` | 51353138847 | 2026-12-23T14:13:57Z | **GREEN_VERIFIED** | `2026-12-23T14:16:56.9404666Z 4 smart picks generated.` |
| 7 | `forward-ledger-sync.yml` | 51519539211 | 2026-12-24T05:39:19Z | **GREEN_VERIFIED** | `2026-12-24T05:40:35.5656675Z [main e4c8723d] chore(forward-test): ledger sync 2026-12-24 — 13 rows [skip ci]` |
| 8 | `forward-observations-ingest.yml` | 51476689443 | 2026-12-24T00:50:05Z | **GREEN_VERIFIED** | `2026-12-24T00:56:58.0956816Z this run: admissible=7 added=7 duplicates=0` |

## Per-row notes

**1. fc-crypto-pro** — real scan output (71 unique symbols, 3779 prices, 1 pick passing all gates: `#1 TIAUSDT LONG … Score:0.245`), commit `1 file changed, 61 insertions(+), 21 deletions(-)`, `Pushed successfully on attempt 1`. Masked no-op also present, see F3.

**2. feature-signals-hourly** — refresh written and pushed on attempt 1. The log also shows `The following paths are ignored by one of your .gitignore files: alpha_engine/data/feature_signals.json`, so the second `git add … || true` in the workflow never stages anything. **Checked before calling this a defect:** that path does not exist anywhere in the tree (`git ls-tree` at `FETCH_HEAD`), so nothing is stale and nothing is lost — the line is dead code, not a masked data loss. Root pattern is `.gitignore: **/data/*_signals.json`. Not filed as a defect.

**3. fix-battleground** — force-pushes `HEAD:gh-pages` (`git push origin HEAD:gh-pages --force` in the step source), 11 files changed. Noted only: it is a second publisher to `gh-pages`, adjacent to the open dual-publisher question from T308. Latest run is 2026-12-22, i.e. this row has no run in the last 48h — the green badge is 2 days old.

**4. fix-ghost-cards** — dispatch-only, no run since 2026-11-26 (4 weeks). The deploy itself is real: three downloads (363630 / 363630 / 364812 bytes), `[OK]` patch lines, `Total changes: 2` per site, `Created backup: index.html.bak2`, and `Deployed patched index.html to <site>` for all three. See F1 for why its verification cannot be trusted.

**5. forex-agent** — `Forex agent: 0 quality picks from 15 raw` (filter is `confidence >= 0.50`), commit `1 file changed, 2 insertions(+), 2 deletions(-)`, pushed attempt 1. Zero output is the honest result of the filter, not a masked failure: the count of raw picks (15) and the write both appear in the log. The `# Win-rate analysis … Forex 29.9% WR` text in the log is **source echoed into the log** (it appears with a `^[[36;1m` prompt prefix and a leading `#`), so it is excluded from the verdict per rule 1.

**6. forex-smart-picks** — `Scanning 10 pairs with 6 strategies + Portfolio C filter`, `4 smart picks generated.`, `Merged: 4 new picks added, 4 total fx_smart active`, saved to `alpha_engine/data/active_picks.json`. Push **failed on attempt 1** (`! [rejected] HEAD -> main (fetch first)`) and `safe_push.sh` recovered on attempt 2 — terminal line `Pushed successfully on attempt 2`, exactly the case where the retry message alone would be a wrong verdict.

**7. forward-ledger-sync** — path guard active (`refusing to commit unexpected path` branch present in the step), `ledger sync 2026-12-24 — 13 rows`, `1 file changed, 8 insertions(+), 8 deletions(-)`, pushed attempt 1. Note the 13 rows refers to `state/forward_test/ledger.jsonl`, not the 529-row audit3 ledger — different files, so the two numbers do not conflict.

**8. forward-observations-ingest** — `ledger rows=529`, `this run: admissible=7 added=7 duplicates=0`, and the step carries a real assertion (`assert rep.get("n_admissible",0) > 0`), so this green is load-bearing rather than decorative.

## Findings (measured, fix suggested, not fixed this tick)

**F1 — `fix-ghost-cards.yml` "Verify fixes are live" step is non-gating and its `parentGridItem` expectation is inverted.**
At the run's own commit `c6f27757923276b2174c46a683ba283f1837a90d` the step is a loop of `echo` calls with `grep -c` substitution and **no assertion anywhere** — no `test`, no `exit 1`, so it exits 0 unconditionally. One of its six expectations is backwards:

- workflow: `parentGridItem fix: $(grep -c 'parentGridItem' …) (want >0)`
- `tools/patch_thumbnails.py` (same commit) treats `parentGridItem` as the **broken old fix**: `has_old_parent_fix = 'parentGridItem' in html` and prints `Old parentGridItem (broken): False (want: False)`; the desired replacement is `card.closest('.group')`, printed as `Ghost .closest(.group) fix: True (want: True)`.

Run `45783171827` printed `parentGridItem fix: 0` → `0 (want >0)` on all three sites at `2026-11-26T08:27:09Z`, i.e. the workflow line reports a failure for the *correct* state, while the tool's own verification reported `Old parentGridItem (broken): False (want: False)` and `Ghost .closest(.group) fix: True (want: True)` three times (once per site). Neither line can fail the job. Consequence: because every FTP upload is wrapped in `except Exception as e: print(…)` (swallowed), a totally failed deploy would also produce a green run with plausible-looking counts. Fix: assert `closest('.group')` present and `parentGridItem` absent, and re-raise upload errors.

**F2 — the same step double-prints any zero count.** `grep -c` prints `0` and exits 1, so `$(grep -c … || echo 0)` expands to `0\n0`, which is why the log shows a bare `0` line followed by `0 (want 0)`. Cosmetic, but it makes the output look like seven metrics when there are six.

**F3 — `fc-crypto-pro` step "[5/5] Sending to Discord…" is a no-op on every run.** `2026-12-24T04:58:38.3216524Z [ERROR] No Discord webhook URL configured`, and the step's env block at `04:58:36.8086822Z` prints `DISCORD_WEBHOOK_PROPICKS:`, `DISCORD_WEBHOOK_FRESHPICKS:`, `DISCORD_WEBHOOK_URL:` all empty. The scan succeeds and commits, so green is not wrong, but the delivery half of the workflow has been doing nothing and the `[ERROR]` inside a green job hides it. Owner action: set the webhook secret(s) or delete the step.

## Not done

- Did not merge PR #2581 (`fix/dsr_highwater` provenance) — opened 2026-12-24T06:39:37Z by another seat, checks green; not mine to merge.
- Did not fix F1. A workflow-only patch is easy, but its only honest verification is a `workflow_dispatch`, which re-patches and re-uploads live `index.html` on findtorontoevents.ca, torontoevent.net and tdotevent.ca. That is a production write to three sites and I did not take it unilaterally.
- Did not touch `data/*.json` (generator-owned). No workflow YAML changed this tick.
- Remaining badge-only cursor: 135 placeholder rows, next from `forex-smart-picks`' successor alphabetic (`fred-macro-refresh`) onward.
