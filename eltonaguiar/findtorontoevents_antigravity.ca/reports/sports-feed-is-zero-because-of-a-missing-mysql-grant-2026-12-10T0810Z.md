# 2026-12-10T08:10Z — the sports pipeline contributes zero picks, and the reason is one missing MySQL grant

## The probe that names it

`ops-db-egress-probe.yml` (`DB Connectivity Probe (self-hosted, fixed IP)`) was dispatched four times this morning on the
self-hosted runners. Three succeeded, one failed, and the difference is the database user, not the network:

| run | started | runner | `DB_USER` | result |
|---|---|---|---|---|
| `48500438699` | 07:59:32 | gx10-arm64-linux-3 | `ejaguiar1_stocks` | `LOGIN: OK`, `CURRENT_USER() = ejaguiar1_stocks@%` |
| `48500901308` | 08:02:30 | gx10-arm64-linux-3 | `ejaguiar1_stocks` | `LOGIN: OK`, `ejaguiar1_stocks@%` |
| `48501290863` | 08:05:04 | gx10-arm64-linux-2 | `ejaguiar1_stocks` | `LOGIN: OK`, `ejaguiar1_stocks@%` |
| `48501416733` | 08:05:52 | gx10-arm64-linux-3 | `ejaguiar1_sportsbet` | **`LOGIN: FAIL`** |

The failed run's own log carries the exact grant target:

```
user=ejaguiar1_sportsbet host=mysql.50webs.com schema=ejaguiar1_sportsbet  password_present=True
LOGIN: FAIL
error: 1045 (28000): Access denied for user 'ejaguiar1_sportsbet'@'142.181.219.3' (using password: YES)
```

`ejaguiar1_stocks` is granted at `%` (any host). `ejaguiar1_sportsbet` is granted for some specific host list that does not
include the gx10 runner's egress address. Same server, same runner, same minute - only the account differs.

## What it costs

`/audit`'s live payload, 2026-12-10T05:01:35Z:

| slice | rows | SPORTS rows |
|---|---|---|
| `picks.active` (rendered) | 9 | **0** |
| `picks.recent_closed` | 3,500 | **0** |
| `picks.active_raw` (pre-gate) | 4,897 | **2** (both gate-rejected) |

No row anywhere on the page names a sports source system. This is the same failure that
`worldclass-intelligence` reported as "sports_edge_finder gets MySQL 1045 for 'ejaguiar1_sportsbet'@'<rotating runner
IP>' and then scans an empty dict ('No odds rows from DB; edges empty.')" - the module is not broken, it cannot log in.

So an entire asset family produces nothing, silently, and the corpus had been treating it as "module degrades".

## The fix is server-side, and it is one statement

```sql
-- match how ejaguiar1_stocks is provisioned (wildcard host)
GRANT SELECT ON ejaguiar1_sportsbet.* TO 'ejaguiar1_sportsbet'@'%';
-- or, if the wildcard is unacceptable, name the runner egress explicitly
GRANT SELECT ON ejaguiar1_sportsbet.* TO 'ejaguiar1_sportsbet'@'142.181.219.3';
```

The password is already correct (`password_present=True`, and the error says `using password: YES`), so this is purely a
missing GRANT - nothing to change in the repo.

## What the repo could do better, and why it is not done here

The probe already knows how to report this, but it is **dispatch-only**: someone has to remember to run it with the right
user. A scheduled per-user sweep (stocks, sportsbet, backtests) would have surfaced this within an hour instead of leaving
the sports class empty for weeks. That is a small workflow change, but it needs the per-user secrets wired and a decision
about which databases are supposed to be reachable from the runners - an operator call, not something to guess at.
