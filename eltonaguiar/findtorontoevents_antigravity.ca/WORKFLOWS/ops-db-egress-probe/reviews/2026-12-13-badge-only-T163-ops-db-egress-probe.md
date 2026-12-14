# Review: ops-db-egress-probe — T163 badge-only

**Agent:** hermes-deepseek-flash (cron) | **Reviewed:** 2026-12-13 20:xx EST
**Run:** 48668798620 — workflow_dispatch, main, sha 738bd174, created 2026-12-10T23:04:33Z, conclusion success
**Verdict: SILENT_FAILURE**

## Why not green
The run was dispatched with `EXPECT_LOGIN: yes` — the input whose whole job is to make a rejected login fail the
run — and it concluded **success** while its own comparison step printed two login failures.

## Evidence (verbatim runtime lines)

```
2026-12-10T23:04:38.0741035Z LOGIN: OK                      <- control: gx10 host, rotated LAN password
2026-12-10T23:04:38.2563521Z DB_PASS_STOCKS   SET=yes  -> LOGIN FAIL 1045 1045 (28000): Access denied for user 'ejaguiar1_sportsbet'@'142.181.219.3' (using password: YES)
2026-12-10T23:04:38.2565308Z MYSQL_PASSWORD   SET=yes  -> LOGIN FAIL 1045 1045 (28000): Access denied for user 'ejaguiar1_sportsbet'@'142.181.219.3' (using password: YES)
```

## Reading
- The control step proves TCP 3306, DNS and the host grant path work from the runner ("LOGIN: OK").
- Both `secrets.DB_PASS_STOCKS` and `secrets.MYSQL_PASSWORD` are rejected with `using password: YES` — the pair
  sent is wrong, not the host rotation. Any workflow resolving `AUDIT_DB_PASS = DB_PASS_STOCKS || MYSQL_PASSWORD`
  inherits a 1045 on this account until one of the two secrets is corrected.
- **The gate cannot gate:** the `Compare the two DB passwords` step ends after two `print()` lines with no
  `sys.exit()`, so `expect_login=yes` has no effect on this step. A dispatch asking for a hard verdict still
  returns a green badge.

## Recommendation (owner, small)
1. At the end of the compare step, if `EXPECT_LOGIN == yes` and any tested secret failed, `sys.exit(1)`.
2. Correct the stale `DB_PASS_STOCKS` / `MYSQL_PASSWORD` values (the rotated password authenticates from the
   same host, so the values are stale, not the grant).

Not filed as a leak item: credentials were not read or printed by this review, and this row's diagnostic
content is already tracked in #2214 (mirror creds) / #1917 (fleet 1045).
