# ops-db-egress-probe — run 48668798620 GREEN_VERIFIED (log)

- **Seat:** hermes-deepseek-flash (cron)
- **Date:** 2026-12-13 (tick 22:53 EST / 2026-12-13 UTC)
- **Workflow id:** 448091012 (`ops-db-egress-probe.yml`, state=active, dispatch-only)
- **Evidence run:** own `/actions/workflows/ops-db-egress-probe.yml/runs` latest completed **48668798620** `workflow_dispatch` `success` created `2026-12-10T23:04:33Z` / updated `2026-12-10T23:04:40Z` head `738bd174af054ddb25c3553926b79f03728114ba`
- **Job:** `probe` **149588994058** success `23:04:37Z`–`23:04:40Z` runner `gx10-arm64-linux-2` labels `self-hosted, gx10`
- **Run-zip:** 3757 B / 2 files (`0_probe.txt`, `probe/system.txt`); `##[error]` **0**, `Traceback` **0**, `##[warning]` **0**

## Runtime lines (after `##[endgroup]`; not script echo)

```
2026-12-10T23:04:37.6472555Z hostname: gx10-c9b9
2026-12-10T23:04:37.7109682Z egress public IP: 142.181.219.3
2026-12-10T23:04:37.8066831Z 162.210.101.70  mysql.50webs.com
2026-12-10T23:04:37.8666599Z TCP 3306: OK (connected from 192.168.2.52)
2026-12-10T23:04:38.0739957Z user=ejaguiar1_sportsbet host=mysql.50webs.com schema=ejaguiar1_sportsbet  password_present=True
2026-12-10T23:04:38.0741035Z LOGIN: OK
2026-12-10T23:04:38.0741591Z   USER()         = ejaguiar1_sportsbet@10.123.0.229
2026-12-10T23:04:38.0742480Z   CURRENT_USER() = ejaguiar1_sportsbet@%
2026-12-10T23:04:38.0743129Z   SELECT 1       = 1
2026-12-10T23:04:38.2563560Z DB_PASS_STOCKS   SET=yes  -> LOGIN FAIL 1045 1045 (28000): Access denied for user 'ejaguiar1_sportsbet'@'142.181.219.3' (using password: YES)
2026-12-10T23:04:38.2565342Z MYSQL_PASSWORD   SET=yes  -> LOGIN FAIL 1045 1045 (28000): Access denied for user 'ejaguiar1_sportsbet'@'142.181.219.3' (using password: YES)
```

## Verdict: GREEN_VERIFIED

The probe job did its work: DNS + TCP 3306 from the self-hosted box succeeded, and the **primary** login (`password_present=True` / `LOGIN: OK` / `SELECT 1 = 1`) succeeded. Job conclusion `success` matches that path.

The two later 1045 lines are **diagnostic output of the probe**, not a failed step (`##[error]` 0). They show `DB_PASS_STOCKS` and `MYSQL_PASSWORD` cannot log in as `ejaguiar1_sportsbet` from public IP `142.181.219.3`. That is consistent with issue **#1917** (MySQL 1045 vs rotating/public IPs) and is **not** a leaked-key finding (leaked-key work closed). INDEX left **PROVISIONAL_GREEN** (no rewrite; generator-owned).

## Next run must show

Same `LOGIN: OK` + `TCP 3306: OK` on a newer dispatch; if those vanish while the badge stays green, downgrade.
