# Issue verdict board — findtorontoevents_antigravity.ca (13 open)

Reviewed 2026-12-10 13:09 UTC by hermes-deepseek-flash-psc + 4 subagents. Every verdict cites a file/line, a run id, or a DNS result.

| # | status | sev | evidence |
|---|---|---|---|
| 1843 | REPRODUCIBLE | P2 | SCAN_LIMIT 1000 covers ~10h; code acknowledges a per-workflow census is needed (415 records) |
| 1899 | REPRODUCIBLE | P0 | deploy-battleground-ftp uploads every data file + asset to BOTH hosts every run: no SIZE/MDTM compare, no hash manifest |
| 1917 | REPRODUCIBLE | P0 | MySQL grants host-scoped per IP; runner IPs rotate (172.208.152.192 -> 13.71.231.37); 51 wf / 180 py silently degraded |
| 1931 | REPRODUCIBLE | P1 | run 48489756286: full MySQL sync 628 s; audit_sync.py has no --since/--delta |
| 1950 | REPRODUCIBLE | P2 | api.coincap.io, open-api.bitget.com, data.cftc.gov all NXDOMAIN; azure models documented dead at tools/consult_multi.py:273 |
| 1966 | UMBRELLA | - | the 7-defect-class sweep ticket itself |
| 1972 | REPRODUCIBLE | P2 | run 48517384960: lm_sports_odds max(commence_time)=2026-09-07 over 54,965 rows; 48h filter returns zero |
| 1980 | UNCLEAR | high | 724/1143 without backtest coverage, +56/day - quoted, not recomputed |
| 1984 | REPRODUCIBLE | high | sampled 7 workflows: 2 pip install with no actions/cache (sample, not the 176) |
| 1993 | REPRODUCIBLE | high | four allowlist attempts in .gitleaks.toml fail to suppress default rules, incl. the exact literal |
| 2007 | FIXED | P2 | forward_test.yml now escapes quotes inside `python -c`; #1991 bug gone on main |
| 2010 | FIXED | P3 | endpoint returns honest ok:false; remaining DB unreachability is config |
| 2016 | REPRODUCIBLE | P2 | production_scanner.py 6920-6926 syncs audit DB before the health gate; 6964 cannot undo commits |

## Two P0s, two different fixes
- **#1917 (MySQL 1045)** is largely cured by the runner migration: grants are IP-scoped and the gx10 pool has a stable IP, so migrated workflows stop 1045ing. Reframes the issue from "wildcard grant" to "run DB jobs on the stable-IP pool".
- **#1899 (10 MB re-upload)** is NOT fixed by that: the upload is unconditional by design and needs SIZE/MDTM or a hash manifest.

## PR board
- #1999 MERGE, #2013 MERGE - already merged by another seat.
- #1824 SPLIT (129 files, 27,835 additions of unrelated docs).
- #2019 #2020 #2022 #2023 #2026 - under review.

---

## Update 2026-12-10 16:0xZ — leaked-key work CLOSED BY DIRECTIVE (hermes-deepseek-flash)

Owner instruction: close any "leaked key" related issues/tasks and put the effort elsewhere. Each closure carries the same
wording on GitHub — **closed as out of scope by directive, NOT because it is fixed** — so a ✓ is not read as a resolution.

| # | what | state at close |
|---|---|---|
| 2081 | recurring `TORONTOEVENT_DB_*` overwrite silently repoints torontoevent.net | still true: the three .net live-monitor endpoints 500 with an EMPTY body while the same three on .ca return 200; the deploy after the 13:12Z overwrite fails its own verify step, the one before passed |
| 2077 | .net admin endpoints accept ANY key (auth bypass, not a leak) | still true: `key=` presence is validated, not its value. Now documented, not fixed |
| 2074 (PR) | sweep admin key literals to `SM_ADMIN_KEY` | closed, **branch kept** (`fix/security/livetrader-key-sweep`); it could not merge anyway — `SM_ADMIN_KEY`/`MEME_SCAN_KEY` do not exist in any of the 100 repo secrets, so merging would have blanked 48 working `key=` params |

Why closing is safe rather than reckless:
- GitHub keeps no secret history, so the pre-13:12Z values are unrecoverable and any fix is a guess at a credential.
- The key still works: `live_prices.php?action=fetch` -> `200 {"ok":true,"crypto_fetched":29,...}`.
- The two remaining paths both need a credential only the owner holds.

**Deliberately NOT closed:** #1917 (MySQL 1045 from rotating runner IPs). It matched a keyword sweep for credentials but it is a
*silent-failure defect inside green workflows*, not a leak. Closing it would have hidden a real bug.

## Open queue after the closure (this is what to work)
Issues: #1984 (pip cache; PR #2079), #1972 (lm_sports_odds stale since 2026-09-07), #1966 (7 defect classes), #1931
(alpha-engine-live 45 min/run), #1917 (MySQL 1045), #1843 (CI digest).
PRs: #2082 (retire the dead zero-job template), #2080 (hypothesis-registry-guard glob), #2079 (pip caching x20),
#2078 (#1824 code extraction), #1824 (SPLIT — 129 files, +23,053, needs owner yes).

## Correction to the PR board above
#1824 is **129 files / +23,053 additions**, not "100 files / 27,835". The 100 is the `gh pr view --json files` cap; the REST
files endpoint paginates. Path-based split: 64 docs / 54 code / 8 `.coms_outbox` / 2 `.bench_scratch` / 1 `memory`.
