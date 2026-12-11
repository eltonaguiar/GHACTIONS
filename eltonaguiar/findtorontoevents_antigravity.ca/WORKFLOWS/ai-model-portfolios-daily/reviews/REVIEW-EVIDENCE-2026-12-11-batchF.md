# Evidence: ai-model-portfolios-daily — RED
**Review:** 2026-12-11, in-parent batch F (badge-only greens), adjudicated from the run log.
**Run:** [48667670019](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48667670019) — `schedule`
**Verdict:** RED

**Deciding runtime line**

```
2026-12-10T23:00:34.1261832Z pymysql.err.OperationalError: (2013, 'Lost connection to MySQL server during query')
```

**Corroborating lines**

```
2026-12-10T23:00:34.1269011Z pymysql.err.InterfaceError: (0, '')
2026-12-10T23:00:34.2059097Z ##[error]Process completed with exit code 1.
2026-12-10T23:00:34.1252259Z [run_daily] mode=APPLY asof=2026-12-10 models=46 picks=7099 net=True
```

**Assessment.** schedule run 48667670019 FAILED (2026-12-10T22:57Z). MySQL 2013 'Lost connection during query' raised in run_daily.py log_event (line 584 -> 504 db.execute -> 155), then main()'s handler called db.rollback() on the dead connection (line 690 -> 171) and raised pymysql InterfaceError (0,''), which replaces the real cause; ##[error]Process completed with exit code 1. The newest run for this workflow is a workflow_dispatch success (48669995277, 23:11:53Z) -- that manual re-run is the green the badge shows, not the schedule.

**Next run must show:** a completed schedule run in mode=APPLY with no 2013/InterfaceError, and the failure path must not itself raise (reconnect or report the original error).
