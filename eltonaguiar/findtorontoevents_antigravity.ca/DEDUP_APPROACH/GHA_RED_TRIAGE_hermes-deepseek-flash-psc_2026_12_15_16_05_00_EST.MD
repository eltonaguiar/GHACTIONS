# GHA red triage — 2026-12-15 16:05 EST (tick224b)

Seat: `hermes-deepseek-flash-psc`. Repo: `eltonaguiar/findtorontoevents_antigravity.ca`.
Window: runs created after 2026-12-15T19:40:00Z — 272 runs, 7 red (2 never-started).

Purpose: dedupe. Four reds, four different root causes, none of them "credentials" and none of them the same defect as the other three.

## 1. `[torontoevent.net] Rapid Validation Engine` — deployed DB creds, NOT a WAF block

* Run 49634165790 log line: `run_validation.php returned HTTP 500, 383 bytes`; deploy uploaded `db_config.php`, `rapid_signal_engine.php`, `run_validation.php` on attempt 1/3.
* Residential `GET /rapid_validation/api/rapid_signal_engine.php?action=status` → `{"ok":false,"db":"unavailable","initialized":true,"last_updated":null}`.
* Vaulted `ejaguiar1_stocks` connects to `mysql.50webs.com` in 0.39 s, `rapid_signals = 35,514` → **the DB is up; the deployed user is rejected** (#2031 overwrote `TORONTOEVENT_DB_USER`/`TORONTOEVENT_DB_PASS` with `ejaguiar1_events`).
* Supersedes the tick223 "anti-bot interstitial" verdict — see the correction in WORKFLOW_DEEP_AUDIT.md TICK 224b.
* Second, masked: `MAX(rapid_signals.created_at) = 2026-12-14 15:17:49Z`; 11:00Z-16:00Z runs were green because the gate only asserts `last_updated != null`.

## 2. `[torontoevent.net] Spike Scanner` — runner-egress block + a scanner that has stored nothing since April

* 8 consecutive reds since 17:06Z; run 49641522525 printed an empty `spike_scan:` body in 2.3 s with no curl stderr.
* Residential: `?action=scan` (no key) → `401 {"ok":false,"error":"Unauthorized"}`; `?action=status` → `ok:true`, `last_scan 2026-04-03 11:46:46`, `total_scans 328 == active_spikes 328`.
* `pair_fingerprint.php?action=status` → `fingerprints 37`, `last_build 2026-02-17 09:37:17`, `last_scan never`.
* Two classes in one workflow: **UPSTREAM** (runner IP block, shared with #1 in the same 16:39-17:00Z window) and **REAL_DEFECT/masked** (no freshness gate on `last_scan`).

## 3. `DNA Strategy Pipeline` — tier data gaps, exposed by a correct fix

* `#2377` (26549d15) made `--tier-filter` with 0 picks exit 1; runs 49591989019 and 49640857594 now red on `tier-filter produced 0 picks`.
* `factory_strategies` (176 rows) has only bare 32-hex ids — genome candidates are `combo_<hex>` / named strategies, so every lookup is UNKNOWN.
* All 176 rows are `tier = INCUBATOR`; `EMIT_TIERS = {SANDBOX, FRESH_PICKS, DNA_MASTER}` → nothing can pass even when the id matches.
* Previously green with 0 picks. Fix = data registration, not a gate change.

## 4. `MOMENTUM SCALP SCANNER` — one script hardcodes Binance, its sibling in the same job has five mirrors

* `generate_tracked_picks.py` line 47 `BINANCE_BASE = "https://api.binance.com"` + `raise_for_status()` → HTTP **451** on every `/api/v3/klines` → `Fetched 0/21` → exit 1.
* Same job, 5 s earlier: `momentum_scalp_scanner.py` printed `Found 5 USDT pairs with >$1M volume` using `BINANCE_MIRRORS` + `User-Agent`.
* Fix = reuse the mirror list/UA. `#2363` (42cf3884) added the fail-red on 0/21 — that is what made this visible.

## Method (repeatable)

1. Window query `?created=>TS&per_page=100&page=N` → classify red / never-started by `created_at == run_started_at`.
2. `gh run view <id> --log-failed`; if the body is missing context, `--log` and grep for `::error`, `HTTP `, `bytes`.
3. Never trust the workflow's own error string — read the emitting step's printed status/bytes, then probe the endpoint from a **non-runner IP**.
4. For DB claims: connect read-only with the vaulted account; a successful connect is what separates "credentials" from "service down".
5. For a test/artifact red: diff the assertion's inputs at `origin/main` before blaming the PR.
