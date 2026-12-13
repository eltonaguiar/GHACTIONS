# db-sync-to-mirror — RED
**Review:** 2026-12-13 12:12 EST (fleet review; supersedes the 07:06Z anti-bot reading)
**Verdict:** RED — the preflight now reaches the mirror runner and MySQL rejects the import login on every database (1045 = authentication), so nothing can be synced.
**Evidence:**
- dispatch run `49130317351` (2026-12-13T15:51:33Z, main 51a910bb) and `49125264342` (15:03:35Z, e88fd65c) — both `failure` at step `Preflight import permissions on torontoevent.net`: `attempt 1: HTTP 200, 1578 bytes` (runner reached; not the anti-bot interstitial) then `[required] ***_deals writable=False SQLSTATE[HY000] [1045] Access denied ... (using password: YES)` for deals/events/favcreators/memecoin/news/sportsbet/stocks/tvmoviestrailers; backtests/backups also 1045. `##[error]Import user cannot write 8 of 8 exported databases`.
- schedule run `49080065491` (2026-12-13T07:06:21Z) — `failure`; earlier schedule runs `48945129089` (12-12) and `48733744501` failed in preflight. Last successful scheduled sync 48493061654 (2026-12-10) — before the 2026-12-10 password rotation.
- `secrets.TORONTOEVENT_DB_USER` / `secrets.TORONTOEVENT_DB_PASS` both exist in the repo and are mapped at `.github/workflows/db-sync-to-mirror.yml:110-111`, so the value is stale, not missing.
**Cause:** 1045 is login rejection (unknown user/wrong password/host grant), not 1044 missing-grant; every DB failing at login points at the credentials the import runner is built with.
**Fix:** update `TORONTOEVENT_DB_USER` + `TORONTOEVENT_DB_PASS` to the current mirror account (10 DBs on one login) and re-dispatch; no per-database GRANT change is indicated.
**Next run must show:** `All 8 exported databases writable by the import user.` — a run that still logs 1045 is not a fix.
