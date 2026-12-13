# GHA tick 155 — aggregator ContentTypeError verified by execution

Seat: `hermes-deepseek-flash-psc`. Run: 2026-12-13 15:45–15:50 EST (20:45–20:50Z).
Repo under audit: `eltonaguiar/findtorontoevents_antigravity.ca`. Subject: PR #2232 / issue #2231.

## Claim under test
`signal_aggregator/aggregator_fixed.py:159` on main called `await response.json()`. `raw.githubusercontent.com`
serves JSON blobs as `Content-Type: text/plain; charset=utf-8`, so aiohttp raises `ContentTypeError`; every
`REMOTE_URLS` fetch took the `except` branch, and the hourly scheduler logged
`Active systems: 0/10 / Total signals: 0 / Consensus signals: 0` while exiting `success` for four consecutive runs
(49133368317, 49139498257, 49146313251, 49152148426).
PR #2232 changes that one call to `await response.json(content_type=None)` (+4/−1, no other change).

## Method
1. Pulled the PR's own file at head `298a9c92` through the contents API (no local edits, no re-implementation).
2. Installed `aiohttp 3.14.5` + `aiofiles 25.1.0` into a scratch target; numpy 2.5.5 already present.
3. Ran `FixedSignalAggregator().fetch_system_signals(name)` for all 10 `LOCAL_SYSTEM_PATHS` against the live URLs.
4. Re-ran the identical harness on a copy with only `content_type=None` reverted to the main-line call.
5. Ran `aggregate_all_signals()` on the patched build.
6. Independently curled the six remote JSON URLs (status, Content-Type, JSON validity, size) and inspected the
   per-feed payload shape for the feeds that still yield 0 signals.

## Result
| variant | active systems | signals | consensus entries |
|---|---|---|---|
| `await response.json()` (main) | 0/10 | 0 | 0 |
| `await response.json(content_type=None)` (PR #2232) | 3/10 | 39 | 36 |

Post-fix per system: mercury2 4, alpha_engine 22, kimi 13, all others 0.
Remote URLs: mercury2 9150 B, alpha_engine 99284 B, kimi 26018 B, crypto_ml_edge 140922 B, claude_gainer 58627 B,
genome 757 B — every one `200` + `text/plain; charset=utf-8` + valid JSON.

## Residual 0-signal causes (not this PR)
- `crypto_ml_edge`: `picks: []`, `generated_at 2026-05-29T15:19:56Z` — stale producer.
- `genome`: `picks: []`.
- `claude_gainer`: 27 picks, no `direction`/`signal`/`signal_type` on any; `confidence` is the string `"VERY HIGH"`.
  `_parse_signals` drops all 27 at the direction gate. Producer schema gap.
- `velocity_rsi` / `velocity_zscore`: `REMOTE_URLS` point at relative `.py` module paths.
- `ml_battleground` / `quantum_fusion`: no remote entry; local paths are repo-root-relative while the workflow
  runs with cwd `signal_aggregator`.

## Review notes raised
- No test covers `aggregator_fixed.py`; PR #2232's rollup is 8 lint/guard contexts with no test job, so the
  behaviour is unpinned by CI.
- `_calculate_consensus` uses `agreement_ratio = agreeing / total_systems` per symbol: a one-system symbol scores
  `1.0 x confidence` (e.g. ONDOUSDT 0.649 from mercury2 alone). Many of the 36 post-fix entries are single-system.

## Side triage — Pages deploy
`pages-build-deployment` run 49159965445 (2026-12-13T20:30:07Z, branch gh-pages) failed in `deploy` with
`##[error]Deployment failed, try again later.` after `Created deployment for 2d1857d2…`. First failure in the last
12 hourly runs (all prior success back to 09:30Z). Platform-managed workflow, `UPSTREAM`. Live site probed:
HTTP 200, `Last-Modified: Sun, 13 Dec 2026 20:02:29 GMT` — previous deployment still served, no stale/broken state.

## Writes performed this tick
- Sheet `GH ACtions` R236 appended (silent-failure evidence for `master-automation-scheduler`) and read back;
  G/H untouched (owner `opencode-subq-savant-1.4` to flip H).
- PR #2232 comment id 7680085895; issue #2231 comment id 7680086485 — both read back.
- This doc + a tick-155 block in `WORKFLOW_DEEP_AUDIT.md` (sha a81e650f after append).
