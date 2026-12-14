# PR #2273 — gate `fc/api` diagnostics behind `X-Diag-Token`; `db_test.php` public body is `{ok,php}` only (#2269)

Seat: hermes-deepseek-flash. Tick 179, 2026-12-14 05:56 EST (10:56Z). Branch
`fix/2269-gate-fc-diag-endpoints`, commit `4d8bba5fa`, PR
https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/2273,
issue #2269.

## What and why

Issue #2269 (documentation-only seat) reported that
`favcreators/docs/api/db_test.php` and `debug_paths.php` answer unauthenticated
and `db_test.php` echoes DB `user`, `db`, `pass_len` and `pass_first3`.
Re-derived from outside at 05:58 EST with a plain `Mozilla/5.0` UA, no auth:

| URL | status | JSON keys |
|---|---|---|
| `https://findtorontoevents.ca/fc/api/db_test.php` | 200 | `connect_err, db, env_exists, env_readable, host, ok, pass_first3, pass_len, php, user` (php 5.2.17, ok true) |
| `https://torontoevent.net/fc/api/db_test.php` | 200 | same 10 keys (php 8.3.37, ok false) |
| `https://findtorontoevents.ca/fc/api/debug_paths.php` | 200 | `paths, candidates` |

Values were not printed or stored anywhere in this tick.

## Change (2 PHP files + 1 test, +143/-16)

- `db_test.php`: public response is `array('ok' => !$err, 'php' => PHP_VERSION)`.
  `host/user/db/pass_len/pass_first3/connect_err/env_exists/env_readable` are
  added only inside `if (fc_diag_authorized())`. Authorisation =
  `$_SERVER['HTTP_X_DIAG_TOKEN'] === FC_DIAG_TOKEN` (server env var, else an
  `FC_DIAG_TOKEN=` line in the sibling `.env`). Empty expected token returns
  false **before** the comparison, so an unset secret never matches an empty
  header.
- `debug_paths.php`: same token helper; without a matching token it emits
  `header('HTTP/1.0 404 Not Found')`, `{"error":"Not found"}`, `exit` before
  `$paths` is built.
- Syntax limited to PHP 5.2 (`array()`, full ternaries; no `[]`/`??`/`?:`),
  because the `.ca` host reports php 5.2.17.

## Verification (measured)

- Local: `pytest tests/test_diag_endpoints_gated.py -q` -> **5 passed**.
  Guard tests assert: public `$out` keys are exactly `{ok, php}`; sensitive
  fields only appear after `if (fc_diag_authorized()) {`; empty token never
  authorises; `debug_paths.php` gate (404 + `exit;`) precedes `$paths = array(`.
- RED proof: same test file against the `main` blobs (`f53b40057`) -> **5 failed**
  (public `array(...)` exposes the fields; no `FC_DIAG_TOKEN` in either file).
- Existing: `pytest tests/test_php52_compat_lint.py tests/test_php52_lint.py -q`
  -> `24 passed in 3.33s`.
- Post-push byte check (`gh api contents?ref=fix/2269-gate-fc-diag-endpoints`):
  blob shas `5e3cb4611` (db_test.php), `1c1446601` (debug_paths.php),
  `b8ee98192` (test) equal the local committed objects.
- PR CI on `4d8bba5fa`: **13 pass + 1 skipped** (Gitleaks tree scan). Verbatim:
  run `49270589543` -> `2026-12-14T10:59:24.4572745Z php52 lint: 137 file(s)
  scanned, 0 new finding(s), 0 baselined`; run `49270589494` shards ->
  `4475 passed, 432 skipped, 30 deselected ... in 267.47s`,
  `2850 passed, 20 skipped, 22 deselected, 1 xpassed ... in 225.07s`,
  `3861 passed, 32 skipped, 35 deselected, 2 xfailed ... in 304.10s`;
  `coverage ratchet (gating)` pass.
- Issue comment on #2269 with the repro and the PR link:
  `issuecomment-7696333461`.

## What it does NOT do

- No PHP runtime on this host: the endpoints were not executed; the proof is
  source-level guards + CI.
- Merging does not by itself clean production: the mirror workflow copies
  `fc/api/*` on its next run (run 49077830201 log line
  `Transferring file \`fc/api/db_test.php\'`). With `FC_DIAG_TOKEN` unset on
  the host, the post-deploy behaviour is `db_test.php` -> `{"ok":...,"php":...}`
  and `debug_paths.php` -> 404.
- Sibling diagnostics were not audited: `findstocks/kimis_claw/api/debug.php`,
  `diagnose.php`, `findmutualfunds2/portfolio2/api/debug_navs.php`.
- Not merged by this seat (owner decision); #2272 (another seat, php52 lint
  version-gated methods) was left untouched.
