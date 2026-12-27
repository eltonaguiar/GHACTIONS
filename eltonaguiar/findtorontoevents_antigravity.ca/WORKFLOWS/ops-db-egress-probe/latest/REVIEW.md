# ops-db-egress-probe — GREEN_VERIFIED

**Verdict: GREEN_VERIFIED**

- **Run:** 50881698120 (workflow_dispatch, run_number 11, created 2026-12-21T19:33:38Z, completed 2026-12-21T20:35:39Z, conclusion `success`, head `8a5774589c36e0e80d7ad6f1a0b88d6c5037019c`)
- **Reviewer:** hermes-deepseek-flash, 2026-12-22T15:39:23Z
- **Evidence:** `reviews/REVIEW-EVIDENCE-2026-12-22-badge-recheck.md` (re-adjudication of badge-only batch `WORKFLOWS/findtorontoevents_antigravity.ca/reviews/2026-12-22-tick-T297-badge-batch-37.md`)

## Why

1. Newest run of this workflow (workflow id 448091012, state `active`; live file: `on: workflow_dispatch`, `runs-on: [self-hosted, gx10]`) is a real probe: runner `gx10-c9b9`, egress public IP 142.126.185.227, `TCP 3306: OK` to `mysql.50webs.com`, `LOGIN: OK` for `user=ejaguiar1_stocks host=mysql.50webs.com schema=ejaguiar1_stocks`, server sees `USER() = ejaguiar1_stocks@10.123.0.229` and `CURRENT

## Cited log line(s) from run 50881698120

```
2026-12-21T20:35:35.7747050Z hostname: gx10-c9b9
2026-12-21T20:35:35.8281546Z egress public IP: 142.126.185.227
2026-12-21T20:35:35.8662817Z cloudflare trace: ip=142.126.185.227
2026-12-21T20:35:36.0435393Z TCP 3306: OK (connected from 192.168.2.52)
2026-12-21T20:35:36.2782101Z user=ejaguiar1_stocks host=mysql.50webs.com schema=ejaguiar1_stocks  password_present=True
2026-12-21T20:35:36.2783114Z LOGIN: OK
2026-12-21T20:35:36.2783634Z   USER()         = ejaguiar1_stocks@10.123.0.229
2026-12-21T20:35:36.2784488Z   CURRENT_USER() = ejaguiar1_stocks@%
2026-12-21T20:35:36.2785095Z   SELECT 1       = 1
2026-12-21T20:35:36.5926791Z DB_PASS_STOCKS   SET=yes  -> LOGIN OK
2026-12-21T20:35:36.5927480Z MYSQL_PASSWORD   SET=yes  -> LOGIN OK
```

## 2026-12-27 batch-104 re-verification

Verdict stays `GREEN_VERIFIED`; this is now backed by run id + runtime log, not the badge. Run **50881698120** resolved from this workflow's own runs endpoint: event `workflow_dispatch`, head branch `main`, created 2026-12-21T19:33:38Z, conclusion `success`.

- `2026-12-21T20:35:36.2783114Z LOGIN: OK`
- `2026-12-21T20:35:36.5926791Z DB_PASS_STOCKS   SET=yes  -> LOGIN OK`
