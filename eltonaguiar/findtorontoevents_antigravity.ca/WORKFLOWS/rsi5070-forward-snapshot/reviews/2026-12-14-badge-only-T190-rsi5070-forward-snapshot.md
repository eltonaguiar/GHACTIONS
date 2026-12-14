# badge-only T190 - `rsi5070-forward-snapshot`

- run: [49238867299](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49238867299)
- event: schedule created `2026-12-14T07:51:53Z` (conclusion: success)
- **Verdict:** GREEN_VERIFIED_WITH_WARNINGS
- cited (runtime log line, verbatim): `2026-12-14T07:55:59.3303442Z wrote /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/audit_dashboard/data/entry_conditions_forward.json (3852 stamped / 4000 cohort)`
- supporting: `2026-12-14T07:55:16.3791025Z   verdict: 'CONDITIONAL TRACKING EXCEPTION — forward-shadow only, NEVER sized. net PF 1.0691949647595052 (CI-LB 0.8791) on n=458 honest intrabar trades, IS/OOS 1.037/1.097, top-symbol AVAXUSDT 5.0%. Below the promotion bar (net CI-`
- supporting: `2026-12-14T07:55:59.3930066Z   crypto_rsi5070_us: n=458 wr=42.6 net_pf=1.069 verdict_note='n>=100 reached — re-run R1/R2/R3 before any sizing decision'`
- supporting: `2026-12-14T07:56:00.4682915Z error: failed to push some refs to 'https://github.com/eltonaguiar/findtorontoevents_antigravity.ca'`
- supporting: `2026-12-14T07:56:06.5150716Z Pushed successfully on attempt 3`
- note: Cron `*/?` schedule (1 cron), 181 runs total. Snapshot recomputed and stamped 3,852 of the 4,000-event cohort; n=458/150, schema OK, verdict stays CONDITIONAL TRACKING EXCEPTION (forward-shadow only, never sized). Two `git push` rejections (07:56:00, 07:56:03) then 'Pushed successfully on attempt 3' — the retry loop recovered within the run. Minor: setup-python cache save warning ('Failed to save: Unable to reserve cache...').
- run id resolved from this workflow's own `rsi5070-forward-snapshot.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 15:40 EST
