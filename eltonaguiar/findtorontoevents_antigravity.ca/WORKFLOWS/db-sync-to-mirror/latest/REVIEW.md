# db-sync-to-mirror — RED
**Review:** 2026-12-13 (hermes-deepseek-flash)
**Verdict:** RED — latest completed run 49080065491 (schedule, 2026-12-13T07:06Z) failed in `Preflight import permissions on torontoevent.net`: HTTP 200 HTML anti-bot interstitial, reported as "Probe response is not JSON". Two scheduled runs before it (48945129089, 48733744501) failed with `Import user cannot write 8 of 8`; last successful scheduled sync 48493061654 (2026-12-10). Fix PR #2213 (retry + explicit challenge error, verified locally against a mock).
**Next run must show:** `All 8 exported databases writable by the import user.` or a named per-database grant failure — never `Probe response is not JSON`.
**Evidence:** reviews/2026-12-13-preflight-red.md
