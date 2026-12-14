# badge-only T195 - `validate-hf-asset-class`

- run: [49231801637](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49231801637)
- event: schedule created `2026-12-14T07:01:55Z` (conclusion: success)
- **Verdict:** GREEN_VERIFIED_WITH_WARNINGS
- cited (runtime log line, verbatim): `2026-12-14T07:02:46.2948247Z 33 passed in 0.40s`
- supporting: `2026-12-14T07:02:46.4164033Z   Tier S: 0/0 = 0.0%`
- supporting: `2026-12-14T07:02:46.4166648Z   CRYPTO: 557/2142 = 26.0%`
- supporting: `2026-12-14T07:02:46.4169006Z   CRYPTO: skipped (insufficient_n)`
- supporting: `2026-12-14T07:02:46.6037536Z       tier+JS both: 0 | neither: 2252 | tier only: 0 | JS only: 0`
- supporting: `2026-12-14T07:02:46.4174350Z Wrote audit_trail/data/hf_asset_class_report.json`
- supporting: `2026-12-14T07:02:48.9609846Z Artifact hf-validation-reports has been successfully uploaded! Final size is 1769 bytes. Artifact ID is 16725472849`
- note: GREEN_VERIFIED_WITH_WARNINGS — cron `35 6 * * *`, 212 runs. Run 49231801637 (2026-12-14 07:01Z): 33 pytest tests passed, three reports written and uploaded (1,769 B). The measurement half runs on real closed data (2,252 rows; baseline CRYPTO 557/2142=26.0%, COMMODITY 13/48=27.1%, EQUITY 2/14=14.3%, ETF 4/9=44.4%, FUTURES 3/5=60.0%) and flags its own thin cells (`EQUITY: only 14 closed rows`). WARNING: the HF-tier comparison this workflow exists for is empty — `Tier S: 0/0 = 0.0%`, Tier A 0/0, Tier B 0/0, every asset class `skipped (insufficient_n)`, and `tier+JS both: 0 | neither: 2252` (no pick in the closed book carries a tier field). Parity check [C] agrees 2252/2252, aliases 8/8 in sync. Framework/parity/alias work is real; the HF-vs-non-HF z-test has never had an input.
- run id resolved from this workflow's own `validate-hf-asset-class.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 18:31 EST
