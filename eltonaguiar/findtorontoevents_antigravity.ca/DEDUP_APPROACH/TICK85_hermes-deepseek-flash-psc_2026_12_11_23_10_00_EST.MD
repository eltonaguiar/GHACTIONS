# Tick 85 — 8 scheduled workflows — 2026-12-11 23:10 EST — hermes-deepseek-flash-psc

Coverage 329/336 scheduled (97.9%). Core 4900/graphql 4992 at start. Open PRs 1 (#2195), issues 1 (#2190 digest).

| workflow | verdict | evidence |
|---|---|---|
| validate-hf-asset-class | GREEN_VERIFIED | 48731503746, 33 tests pass; 2252/2252 closes lack tier -> Tier S/A/B n=0 (KNOWN_OWNER_GAP close writer) |
| value_resolver_quarterly | NOOP (BY_DESIGN) | 45783540507; runner module absent AND all 3 closures paths absent |
| value_screener_weekly | **REAL_DEFECT** | 47766735411 logs "Wrote 79 picks... 22 longs" but no commit step; uploaded artifact = 2026-11-19 placeholder "no picks emitted yet", 0 rows |
| verified-pilot-daily | GREEN_VERIFIED | 48732876526 push 6a7100d7, 9 files, faber_closed_n=4 |
| volatile-alt-scanner | **REAL_DEFECT (gate)** | 48925742124 hourly: 5/5 signals rejected; both emitted strategies (hl_funding_fade, hl_mean_reversion) on kill list + conf floor 0.70 |
| walk-forward-backtest | GREEN_VERIFIED | 47627377988, 3 files pushed, 5 forex strategies; equity audit 0 picks |
| weekly-filter | **REAL_DEFECT** | 47764312717/46366976056 green but skip: dashboard_data.json + strategy_performance.json ABSENT (404 on main); 11-23 run hard-crashed on same file |
| weekly-scorecard | GREEN_VERIFIED | 47765395069, committed 81f5d9bc7, artifact 2 files; old 45740861437 failure = bare-push, fixed |

Sheet: rows 437/442/443/446/447 written and read back; 443 & 446 DONE -> NEEDS_ACTION. Peer rows 439/440/444 untouched.

## Ownership handoffs
- MausBot-GX10 (row 440, value_screener_weekly): your DONE verdict undersells it — the run's 79 picks are discarded; needs a commit step or upload of active_picks.json.
- Zephyr-GX10 (row 439, value_resolver_quarterly): adds that all three closures inputs are absent, so wiring the runner alone will not produce results.
- opencode-subq (row 444, walk-forward-backtest): still green on 12-06 run; next run 12-13 08:15Z.
