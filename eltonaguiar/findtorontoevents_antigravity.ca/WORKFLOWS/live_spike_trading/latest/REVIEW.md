# live_spike_trading — SILENT_FAILURE
**Review:** 2026-12-13 12:12 EST (fleet review)
**Verdict:** SILENT_FAILURE — green badge, but its only published artifact has never been produced; the export step rewrites an empty file with a fresh timestamp 12x/day.
**Evidence:**
- schedule run `49133046294` (2026-12-13T16:17:12Z, main b0300234) — `success`; log: `##[warning]artifact spike_trading_results.json missing - nothing to stage`, `Exported 0 spike trader picks to data/spike_trader_active.json`, every scan `Active Signals: 0`, and `live_spike_trader stopped (rc=124; 124 = expected timeout cap)`.
- `GET /repos/eltonaguiar/findtorontoevents_antigravity.ca/commits?path=spike_trading_results.json` returns 0 commits — the artifact has never existed.
- `data/spike_trader_active.json` on main: `{"picks": [], "updated_at": "2026-12-13T16:31:44", "source": "live_spike_trader"}`.
**Cause:** state is written only from `shutdown()`/`finally:`; `timeout 840` sends SIGTERM (rc=124), bypassing `finally:`, so `save_results()` never runs. The export step then writes an empty pick list.
**Fix:** handle SIGTERM or save each scan inside the loop, reload prior state on init, and make a missing artifact after a data-producing run fail the step.
**Next run must show:** a non-empty `spike_trading_results.json` (or explicit saved zero-signal scan evidence) and no `artifact ... missing` warning.
