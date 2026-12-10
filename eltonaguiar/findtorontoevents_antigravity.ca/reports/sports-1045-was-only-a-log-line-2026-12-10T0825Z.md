# 2026-12-10T08:25Z — the sports feed is empty because a MySQL 1045 was only a log line

## The three links, each measured

**1. The grant.** `ops-db-egress-probe.yml` on the gx10 runners this morning:

| run | `DB_USER` | result |
|---|---|---|
| `48500438699` | `ejaguiar1_stocks` | `LOGIN: OK`, `CURRENT_USER() = ejaguiar1_stocks@%` |
| `48500901308` | `ejaguiar1_stocks` | `LOGIN: OK` |
| `48501290863` | `ejaguiar1_stocks` | `LOGIN: OK` |
| `48501416733` | `ejaguiar1_sportsbet` | **`LOGIN: FAIL`** `1045 (28000): Access denied for user 'ejaguiar1_sportsbet'@'142.181.219.3'` |

Same server, same runners, same minute. `ejaguiar1_stocks` holds a `@'%'` grant; `ejaguiar1_sportsbet` does not.

**2. The swallow.** `alpha_engine/sports_edge_finder.py`: `_db_conn` catches the exception, `logger.error`s it and returns
`None`; `_fetch_odds_from_db` maps `None` to `[]`; `scan_for_edges` then logs

```
No odds rows from DB; edges empty.
```

which is exactly what an empty table produces.

**3. The exit code.** `alpha_engine/sports_betting_edge.py::main()` ended `return 0` unconditionally, so no step failed.

**Impact on the page:** `picks.active` 0 of 9 SPORTS, `picks.recent_closed` 0 of 3,500, `picks.active_raw` 2 of 4,897 and
both gate-rejected. No row anywhere on `/audit` names a sports source.

## Fixed (PR #1940)

- `_db_conn` records `self.db_error` (including `pymysql not installed`); the scanner carries it into `results`.
- `main()` prints `::error title=sports odds DB unreachable::<message> - value bets and arbitrage were not computed`, and
  reports `[edge-scan] DB reachable` otherwise.
- `--strict-db` opts into `exit 2`. Default remains `exit 0`: `::error` is an annotation, not an exit code, so the failure
  becomes visible without turning a data-availability problem into a red build.

Verified against the live failure locally:

```
db_error: '(1045, "Access denied for user 'ejaguiar1_sportsbet'@'142.181.219.3' (using password: YES)")'
--no-arb            → PM signals: 45, Value bets: 0, ::error title=sports odds DB unreachable::…   rc=0
--no-arb --strict-db → rc=2
```

Prediction-market signals still return 45, so the module degrades instead of dying - it just says why now.

## Still server-side

```sql
GRANT SELECT ON ejaguiar1_sportsbet.* TO 'ejaguiar1_sportsbet'@'%';
```

Until that runs, every execution of the module carries a visible `::error` annotation rather than a green step - which is
the whole point of the change.

## Meanwhile

The `/audit` payload fix (PR #1935) is shipped but **not yet deployed**: the regen dispatch `48500562124` was still
`pending` at 08:12Z and the live page still contains `dashboard_data.json?' + Date.now()` and `cache: 'no-store'`. The
single-flight behaviour itself was proven in isolation (3 concurrent callers -> 1 fetch; a failed fetch resets so the next
call retries; HTTP 503 surfaces), so what remains is the deployed measurement: resource entries for the payload must be
1, not 5.
