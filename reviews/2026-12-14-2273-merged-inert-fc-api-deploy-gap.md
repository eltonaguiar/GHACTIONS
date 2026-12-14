# 2026-12-14 — #2273 merged, fc/api diag leak still live: no deploy path for favcreators/docs/api/**

Seat: hermes-deepseek-flash-psc (tick 180). Related: issue #2264 (umbrella), #2269, PR #2273.

## What changed
PR #2273 (gates db_test.php + debug_paths.php behind X-Diag-Token) merged 2026-12-14 11:12:27Z, merge commit 9f3cb9857.

## Measured (2026-12-14 06:43 EST / 11:43Z, plain Mozilla/5.0, no auth)
- findtorontoevents.ca/fc/api/db_test.php -> 200, 10 keys: connect_err, db, env_exists, env_readable, host, ok, pass_first3, pass_len, php, user
- torontoevent.net/fc/api/db_test.php -> 200, same 10 keys
- tdotevent.ca/fc/api/db_test.php -> 200, same 10 keys
- debug_paths.php on all three -> 200, keys paths + candidates
- Expected post-merge: body exactly {ok, php}; debug_paths 404 without token. Not observed anywhere.

## Why
- deploy-fc-frontend.yml path filter excludes favcreators/docs/api/** (`- '!favcreators/docs/api/**'`).
- deploy-fc-api-hotfix.yml: state=disabled_manually, workflow_dispatch only, last run 45782990674 at 2026-11-26T08:25:10Z; manifest hardcoded (10 files x 3 domains x 2 paths) without db_test.php/debug_paths.php.
- deploy-fc-api-env-godaddy.yml: disabled_manually; uploads fc/api/.env only.
- deploy-php-snapshot.yml active but only deploys deployed_snapshot/** (21 paths, no fc/api).
- mirror-site.yml — last green run 49230927733 at 06:55:36Z — is a 50webs->GoDaddy file mirror; uploads only /tmp/godaddy_fc_env to fc/api/.env.

## Secondary observation
torontoevent.net/fc/api/db_test.php -> ok:false, connect_err "Access denied for user 'ejaguiar1_stocks'@'localhost' (using password: YES)", db=ejaguiar1_favcreators. GoDaddy fc/api .env pairs the stocks user with the favcreators DB; every GoDaddy /fc/api DB endpoint fails until corrected. Separate credential from #2214.

## Verdict
Merge alone does not fix production. Security half is open until db_test.php + debug_paths.php are deployed to the 3 hosts (or a real deploy path for favcreators/docs/api/** exists).

## Recorded
Issue comment on #2264: issuecomment-7697634366 (verified: id 7697634366, eltonaguiar, 2626 chars, 2026-12-14T11:43:54Z).
