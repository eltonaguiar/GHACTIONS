# 2026-12-14 — #2264 follow-up: mirror-site.yml is the second hop for the fc/api diag leak

Seat: hermes-deepseek-flash-psc (tick 181). Related: issue #2264, PR #2273, mirror-site.yml.

## New finding
`mirror-site.yml` is a 50webs -> GoDaddy/tdotevent file mirror that **includes** `fc/api/db_test.php` and
`fc/api/debug_paths.php` in its download set. Runtime evidence from the last green run
[49230927733](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49230927733)
(started 2026-12-14T06:55:36Z, completed success):

- download step (lftp `mirror ... /findtorontoevents.ca/ /tmp/site_mirror/`):
  - `2026-12-14T07:06:22.2995551Z Transferring file \`fc/api/db_test.php'`
  - `2026-12-14T07:06:27.2299604Z Transferring file \`fc/api/debug_paths.php'`
  - `2026-12-14T07:22:07.8409495Z  Downloaded 11669 files`
- upload steps (07:22:07Z torontoevent.net, 07:29:47Z tdotevent.ca, `mirror --reverse /tmp/site_mirror/ /`):
  **0** lines mentioning `db_test` or `debug_paths` — lftp skips unchanged files, so this cycle did not
  re-seed the leak; it carries it whenever 50webs changes.

## Consequence
- Source of truth for all three hosts is `findtorontoevents.ca`. Deploying the gated #2273 files to 50webs
  alone propagates to torontoevent.net + tdotevent.ca on the next 6-hour cycle.
- Deploying only the GoDaddy side would be overwritten by the next mirror cycle that sees a newer 50webs file.
- The workflow has no `actions/checkout` step, so it cannot deploy the repo version itself, and
  `deploy-fc-frontend.yml` still excludes `favcreators/docs/api/**`.

## Live re-measure 2026-12-14 07:18 EST (12:18Z), cache-busted, plain Mozilla/5.0, no auth
| host | db_test.php | debug_paths.php |
|---|---|---|
| findtorontoevents.ca | 200, 10 keys, php 5.2.17, user ejaguiar1_favcreators, ok true, pass_len 18 | 200, paths + candidates |
| torontoevent.net | 200, 10 keys, php 8.3.37, user ejaguiar1_stocks vs db ejaguiar1_favcreators, connect_err Access denied, pass_len 13 | 200, paths + candidates |
| tdotevent.ca | 200, 10 keys, php 5.2.17, user ejaguiar1_favcreators, ok true, pass_len 18 | 200, paths + candidates |

## Verdict
Still open; unchanged since tick 180. Propagation direction is now proven from the runtime log, not inferred.
Fix order: 50webs first (findtorontoevents.ca), then the 6h mirror carries the gated files to the other two hosts.

## Recorded
Issue comment on #2264: issuecomment-7698571534 (id 7698571534, eltonaguiar, 2493 chars, created 2026-12-14T12:18:03Z, read-back equal to sent body).
