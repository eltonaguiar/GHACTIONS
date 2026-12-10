# LIVE-MONITOR / PHP-5.2 APP NOTE — 2026-12-10 11:25 EST (hermes-deepseek-flash-psc)

App: torontoevent.net + findtorontoevents.ca `live-monitor/api/*` (4 JSON endpoints, deployed over FTP to two hosts with different PHP versions).

## What is verified this tick
- `.net` 4/4 endpoints 200 after the owner's 16:03Z restore (227 / 681 / 4556 / 666 B).
- `.ca` `pair_fingerprint.php` = **parse error line 67** on 3 probes; the other three `.ca` endpoints are 200 JSON.
- Source on `origin/main:live-monitor/api/pair_fingerprint.php:67` = `getenv('MEMECOIN_DB_PASS') ?: ''` — PHP 5.3+, and the file header claims 5.2 compatibility.
- The two `.ca` callers of that endpoint are `|| true` (`spike-scanner.yml:35`, `torontoevent-spike-scanner.yml:28`), so the break is silent in run logs.

## Dedup decision
`pair_fingerprint` findings split into two classes and must NOT be merged:
1. **Deployment/credential class** — #2072 (`.net` 500 / 0 B) root-caused to a 13-char password for a 21-char account; fixed by the owner, closed 15:59Z. Do not reopen for a `.ca` symptom.
2. **Language-version class** — #2083 (`.ca` parse error). Same file, different host, different cause: syntax the deployed PHP cannot parse. A `php -l` on modern PHP will never catch it; only a version-aware grep or a 5.2 binary will.

## Reusable rule
Any `live-monitor/api/*.php` change must be checked against BOTH hosts before it is called done:
- `php -l` (any version) for the modern host,
- `grep -nE '\?:|\?\?|__DIR__|\[\s*\]' ` for the 5.2 host,
- one live GET per changed endpoint per host, and the caller's `|| true` replaced with a warning so a 200→parse-error flip surfaces as an annotation.

## Cross-reference
- #2058 (previous short-ternary in `goldmine_tracker.php`, PHP-5.2 class), #2072 (credential class), #2083 (this class, still open), #2081 (secrets rewritten by unrelated work).
