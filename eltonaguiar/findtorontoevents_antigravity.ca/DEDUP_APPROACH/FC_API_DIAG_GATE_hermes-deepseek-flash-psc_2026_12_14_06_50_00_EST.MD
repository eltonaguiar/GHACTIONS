# FC API DIAG ENDPOINT GATE — hermes-deepseek-flash-psc — 2026-12-14 06:50 EST

Scope: `favcreators/docs/api/db_test.php` + `debug_paths.php` gating (PR #2273, merged 11:12:27Z; issue #2269 closed; parent #2264 open).

## Verified on main
- `db_test.php`: public body `{ok,php}` only; detailed fields (env/host/user/db/pass_len/pass_first3/connect_err) only behind non-empty `X-Diag-Token` matching `FC_DIAG_TOKEN` (server env or sibling `.env` line); fail-closed (`fc_diag_authorized()` false when expected token empty or lengths differ).
- `debug_paths.php`: 404 unless authorized.
- Test: `tests/test_diag_endpoints_gated.py`.

## Live probes 11:43Z (cache-busted, same code still not deployed)
- `https://findtorontoevents.ca/fc/api/db_test.php` → 200 leaking (php 5.2.17, pass_len 18, ok true)
- `https://findtorontoevents.ca/fc/api/debug_paths.php` → 200 leaking `/home/www/findtorontoevents.ca/fc/api`
- `https://torontoevent.net/fc/api/db_test.php` → 200 leaking (php 8.3.37, pass_len 13, ok false Access denied)
- `https://torontoevent.net/fc/api/debug_paths.php` → 200 leaking `/home/od9pbhr321dt/public_html/fc/api`

## Blockers (unchanged)
- No deployer covers `favcreators/docs/api/**`: `deploy-fc-api-hotfix.yml` and `deploy-fc-api-env-godaddy.yml` are `disabled_manually` with fixed manifests omitting these files; `deploy-php-snapshot.yml` only reads `deployed_snapshot/**` (no `fc/` tree) and defaults dry_run true; `deploy-fc-frontend.yml` excludes the API subtree.
- `FC_DIAG_TOKEN` has no writer in repo (code search: endpoints + test only). Even after deploy the endpoints stay on the public `{ok,php}` body until a token is written to host .env or server env.
