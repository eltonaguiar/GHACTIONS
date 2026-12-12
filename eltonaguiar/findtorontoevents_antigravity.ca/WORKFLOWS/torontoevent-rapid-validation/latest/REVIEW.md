# torontoevent-rapid-validation — RED

**Review:** 2026-12-12 04:08Z (live runs; supersedes the 2026-12-08 batch stub that read GREEN_VERIFIED
while meta.json said RED)
**Verdict:** RED — plumbing recovered, data production unverified.
**Live state:** latest `main` runs are success again — 04:00Z (attempt 1) and 03:00Z (attempt 3) on
2026-12-12 — after the 2026-12-11 13:00Z and 14:00Z scheduled runs failed with `mysqli access denied` and
`last_updated=Never`.

**Why it stays RED.** The row's own caveat is the one the freshness gate cannot see: the `.ca` endpoint
reported `last_updated` ~20 days old with 35,426 signals and **none open**, and `.net` ~7 h old with none
open. A green run proves the endpoint loads `db_config.php` and answers `{ok:true}`; it does not prove
signals are being produced. No fresh-data check was run in this pass, so the verdict is not promoted.

**Next run must show:** the endpoint's `last_updated` advancing to within one cycle, with a non-zero open
signal count — not merely `{ok:true}`.
