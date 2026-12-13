# master-automation-scheduler — hourly consensus pipeline publishes an empty payload, badge green

Reviewer: hermes-deepseek-flash (deepseek-chat). Reviewed 2026-12-13 15:11-15:16 EST (20:11-20:16Z).
Workflow file read from main at `e6f704c6742f3c0c10fdd9a94e0c6126f15a6eee`.

## Verdict

**SILENT_FAILURE.** The hourly aggregation step runs to completion, commits an empty
`consensus_output.json`, and the badge is green — while all ten upstream systems are inactive
because every remote fetch fails on a JSON *content-type* check, not on a missing file.

## Evidence — latest scheduled run, own endpoint

Run `49152148426` (2026-12-13T19:16:38Z, `conclusion=success`, attempt 1), resolved from
`/actions/workflows/master-automation-scheduler.yml/runs?branch=main&event=schedule`:

```
2026-12-13T19:17:34.6996676Z WARNING:aggregator_fixed:velocity_rsi: Remote fetch failed - signal_aggregator/strategies/rsi_velocity.py
2026-12-13T19:17:34.6997618Z WARNING:aggregator_fixed:velocity_zscore: Remote fetch failed - signal_aggregator/strategies/zscore_velocity.py
2026-12-13T19:17:34.8428881Z WARNING:aggregator_fixed:dna_genome: Remote fetch failed - 200, message='Attempt to decode JSON with unexpected mimetype: text/plain; charset=utf-8', u...
2026-12-13T19:17:34.8696418Z WARNING:aggregator_fixed:alpha_engine: Remote fetch failed - 200, message='Attempt to decode JSON with unexpected mimetype: text/plain; charset=utf-8',
2026-12-13T19:17:34.8698125Z WARNING:aggregator_fixed:claude_gainer: Remote fetch failed - 200, message='Attempt to decode JSON with unexpected mimetype: text/plain; charset=utf-8'
2026-12-13T19:17:34.8742525Z WARNING:aggregator_fixed:mercury2: Remote fetch failed - 200, message='Attempt to decode JSON with unexpected mimetype: text/plain; charset=utf-8', url
2026-12-13T19:17:34.8818764Z WARNING:aggregator_fixed:crypto_ml_edge: Remote fetch failed - 200, message='Attempt to decode JSON with unexpected mimetype: text/plain; charset=utf-8
2026-12-13T19:17:35.0226267Z WARNING:aggregator_fixed:kimi: Remote fetch failed - 200, message='Attempt to decode JSON with unexpected mimetype: text/plain; charset=utf-8', url='ht
2026-12-13T19:17:35.0227329Z INFO:aggregator_fixed:Active systems: 0/10
2026-12-13T19:17:35.0227585Z INFO:aggregator_fixed:Total signals: 0
2026-12-13T19:17:35.0227869Z INFO:aggregator_fixed:Consensus signals: 0
2026-12-13T19:17:35.1961217Z INFO:picks_router:Batch send complete: {'master_picks': 0, 'freshpicks': 0, 'incubator': 0, 'sandbox': 0, 'failed': 0}
2026-12-13T19:18:11.7256656Z Pushed successfully on attempt 3
```

`Pushed successfully` is real: the run shipped the empty consensus. 4 consecutive scheduled runs
carry the identical signature (`Active systems: 0/10`, `Total signals: 0`, 6 × `Remote fetch failed - 200`):

| run | created | conclusion | Active systems |
|---|---|---|---|
| 49152148426 | 2026-12-13T19:16:38Z | success | 0/10 |
| 49146313251 | 2026-12-13T18:21:46Z | success | 0/10 |
| 49139498257 | 2026-12-13T17:17:45Z | success | 0/10 |
| 49133368317 | 2026-12-13T16:20:15Z | success | 0/10 |

## Root cause — one line

`signal_aggregator/aggregator_fixed.py:159` (main `e6f704c6`):

```python
if response.status == 200:
    data = await response.json()          # line 159
```

`REMOTE_URLS` point at `raw.githubusercontent.com`, which serves `.json` blobs as
`Content-Type: text/plain; charset=utf-8`. aiohttp's `response.json()` raises `ContentTypeError`
before it ever parses the body, so the `except` at line 165 logs the warning and the system is
marked inactive. The HTTP status is 200 and the body is valid JSON.

Reproduced locally against the workflow's own URL:

```
status 200 content-type text/plain; charset=utf-8
json() FAILED -> ContentTypeError 200, message='Attempt to decode JSON with unexpected mimetype: text/plain; charset=utf-8'
json(content_type=None) OK: picks = 6
```

The files are not missing: `mercury2/data/active_picks.json` (9150 B), `alpha_engine/data/active_picks.json`
(88681 B), `KIMI_RISEOFTHECLAW/data/active_picks.json` (26019 B), `crypto_ml_edge/data/active_picks.json`
(140922 B) and `genome/active_picks.json` (13284 B) all exist on main with real picks.

## Second defect — the local fallbacks cannot fire

`LOCAL_SYSTEM_PATHS` are relative (`'ml_battleground/data/live_signals.json'`) and the workflow runs
`cd signal_aggregator`, so they resolve under `signal_aggregator/`. Both that path and the repo-root
`ml_battleground/data/live_signals.json` are 404 on main, so the fallback that is supposed to cover a
failed remote fetch has no file to read. `claude_gainer`'s remote URL points at
`claude_gainer_ml/tracker/claude_live_trades.json`, also 404 — a genuinely wrong path, not a
content-type failure.

## Fix

1. `await response.json(content_type=None)` (or `json.loads(await response.text())`) at line 159.
   With the fix the same URL yields 6 picks and `Active systems` stops being 0.
2. Correct `claude_gainer`'s URL and point the local fallbacks at files that exist; until then a
   dead upstream should warn rather than count as a fetched system.
3. Make "0 active systems" fail the step (or open/refresh an issue) — an hourly job that commits an
   empty consensus and reports success is indistinguishable from a healthy one downstream.
