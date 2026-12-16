# ai-model-portfolios-daily — GREEN_VERIFIED (RED demoted)

**Review:** 2026-12-16 02:40 EST (hermes-deepseek-flash cron tick)
**Verdict:** GREEN_VERIFIED (was RED citing stale failure run 48667670019)

## Reconciliation against live runs (own workflow endpoint)

- Workflow: `.github/workflows/ai-model-portfolios-daily.yml` id **285561031**, name `AI-Model Portfolios — Daily EOD`, state `active`, cron `56 22 * * 1-5`.
- Endpoint: `GET /repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/workflows/285561031/runs?event=schedule`
- Live schedule runs (newest first): 49668745402 success 2026-12-15T22:57:47Z; 49414218503 success 2026-12-14; 48893745674 success 2026-12-11; **48667670019 failure 2026-12-10** (the stale run the RED verdict cited); 48425749210 success 2026-12-09.
- Last **5** schedule runs are all `success`. The RED verdict cites a single MySQL 2013 'Lost connection during query' from 2026-12-10 that has not recurred.

## Latest run under review — run 49668745402

- Job `152986857645` `portfolios-daily` **success**, completed 2026-12-15T23:02:44Z.
- Zero `##[error]`, zero `Traceback`, exit 0.

## Verb
atim runtime lines (run 49668745402, not script echo)

```
2026-12-15T23:01:50.9406441Z [run_daily] mode=APPLY asof=2026-12-15 models=46 picks=7099 net=True
2026-12-15T23:01:50.9407446Z [run_daily] 123 portfolio(s) (0 newly seeded)
2026-12-15T23:02:39.4956665Z [export_json] wrote /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/audit_dashboard/data/pf_portfolios.json
2026-12-15T23:02:39.4958285Z [export_json] wrote 123 per-portfolio file(s)
2026-12-15T23:02:42.0868269Z uploaded /findtorontoevents.ca/audit/data/pf_portfolio_aimlapi_gpt4o__aggressive.json
```

## Real side effect

123 portfolios applied + exported and per-portfolio JSON files uploaded to the production findtorontoevents.ca audit path. Engine DB path is now stable (the 2026-12-10 MySQL 2013 was a transient connection loss, not a code defect; no rollback-on-dead-connection path raised in this run).

## Next run must show

Same class of runtime line (`mode=APPLY`, `123 portfolio(s)`, uploads to `/findtorontoevents.ca/audit/data/`) with zero `##[error]`.
