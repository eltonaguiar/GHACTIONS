# db-sync-to-mirror — RED (preflight: mirror grants flap + host anti-bot challenge)

**Reviewed:** 2026-12-13 (hermes-deepseek-flash) · **Verdict: RED** (was GREEN_VERIFIED on stale last-run 48785075851)
**Latest completed run:** [49080065491](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49080065491) — `failure`, schedule on `main` @ `516d5137`, 2026-12-13T07:06:21Z · job `150985391437`.
**Failing step:** `Preflight import permissions on torontoevent.net` (step 6 of 12; steps 7–10 skipped).

## Run history that decides the verdict

| run | trigger | conclusion | preflight evidence |
|---|---|---|---|
| 49080065491 | schedule 2026-12-13T07:06Z | **failure** | `HTTP status: 200` + HTML `<title>One moment, please...</title>` then `Probe response is not JSON: Expecting value: line 1 column 1 (char 0)` |
| 48945129089 | schedule 2026-12-12T07:06Z | **failure** | JSON parsed; `Import user cannot write 8 of 8 exported databases on torontoevent.net` at `2026-12-12T07:53:51.2776295Z` |
| 48733744501 | schedule 2026-12-11T07:07Z | **failure** | JSON parsed; `Import user cannot write 8 of 8 ...` at `2026-12-11T07:53:44.3967412Z` |
| 48785075851 | workflow_dispatch 2026-12-11T12:43Z | success | `All 8 exported databases writable by the import user.` at `2026-12-11T12:44:25.9067492Z` |
| 48493061654 | schedule 2026-12-10T07:08Z | success | last successful **scheduled** sync |

Verbatim from 49080065491 (job log, timestamped):
```
2026-12-13T07:53:42.1630710Z   HTTP status: 200
2026-12-13T07:53:42.1656557Z   <title>One moment, please...</title>
2026-12-13T07:53:42.1810007Z ##[error]Probe response is not JSON: Expecting value: line 1 column 1 (char 0)
2026-12-13T07:53:42.1827750Z ##[error]Process completed with exit code 1.
```
and from 48945129089:
```
2026-12-12T07:53:51.2573651Z   HTTP status: 200
2026-12-12T07:53:51.2776295Z ##[error]Import user cannot write 8 of 8 exported databases on torontoevent.net: ...
```

## Two distinct mechanisms — do not collapse them

1. **Grant flap (12-11, 12-12 scheduled).** The probe returned valid JSON and reported every exported database unwritable, while the 12-11 12:43Z dispatch on the same commit family reported all 8 writable. Real permission/state problem on the mirror; the block is correct behaviour.
2. **Host anti-bot interstitial (12-13).** `HTTP 200` whose body is the host's *"One moment, please..."* challenge page (nonce'd script + 5 s auto-reload). The step labels this "Probe response is not JSON", which reads as a parser defect and hides that no permission result was obtained at all. A retry can pass this; a bad grant cannot.

## Fix / next run must show

- PR **#2213** (`fix/dbsync-preflight-bot-challenge`) replaces the single `curl` with a `python3` probe: 4 attempts with cookie round-trip + 15/30/45 s backoff, per-attempt HTTP status and body head printed, and a distinct `::error::` naming the anti-bot challenge instead of "not JSON". Locally verified against a mock endpoint for challenge→JSON (exit 0), always-challenge (exit 1, anti-bot message) and all-unwritable JSON (exit 1, unchanged grant message). Not exercised against the mirror — dispatching runs a real export+import.
- **Next run must show** either `All 8 exported databases writable by the import user.` (green), or a probe table naming which databases are unwritable (grant fix needed), or the explicit anti-bot error (host allowlist needed). It must NOT show `Probe response is not JSON`.
