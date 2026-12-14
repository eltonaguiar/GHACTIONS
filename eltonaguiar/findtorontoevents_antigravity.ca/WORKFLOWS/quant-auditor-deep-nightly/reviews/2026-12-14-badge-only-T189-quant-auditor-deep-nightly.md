# badge-only T189 - `quant-auditor-deep-nightly`

- run: [49232265309](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49232265309)
- event: schedule created `2026-12-14T07:05:17Z` (conclusion: success)
- **Verdict:** SILENT_FAILURE
- cited (runtime log line, verbatim): `2026-12-14T07:05:58.9288754Z   "summary": "claude CLI not available in this runner — placeholder result.",`
- supporting: `2026-12-14T07:05:59.0669389Z verdict: INSUFFICIENT_DATA | claims: 0 | log entries: 0`
- supporting: `2026-12-14T07:05:59.5210298Z [main 7901ffb9] chore(audit): quant-auditor-deep nightly 2026-12-14 [skip ci]`
- supporting: `2026-12-14T07:06:05.2556577Z Pushed successfully on attempt 1`
- supporting: `2026-12-14T07:06:05.2569212Z ##[warning]quant-auditor push failed after 5 rebase-retry attempts (concurrent main update) — will retry next run`
- note: Cron `40 6 * * *`, 209 runs total. `command -v claude` fails on the runner, so the Run step writes a hardcoded placeholder result.json (verdict INSUFFICIENT_DATA, claims 0, log 0) and `exit 0`; the schema validator accepts it and the commit step commits reports/quant_auditor_deep/<date>.{json,md}. All 179 committed report pairs (2026-06-10..2026-12-14) are uniform placeholders (146 B md / 310 B json) with 0 claims. Two mask bugs: the real-agent line ends `|| echo "::warning::deep agent exited non-zero"`; and `_pushed` is never set to 1 so the push-failure warning fires on every run even after 'Pushed successfully on attempt 1'.
- run id resolved from this workflow's own `quant-auditor-deep-nightly.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 15:12 EST
