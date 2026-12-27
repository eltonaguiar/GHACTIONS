# mirror-site: PR #2840 (empty .env guard + verify fail-loud) - reviewed, APPROVED IN SUBSTANCE

Date: 2026-12-27 04:45:00 EST · repo `eltonaguiar/findtorontoevents_antigravity.ca`
PR: #2840 `fix(mirror-site): refuse to deploy an empty fc/api/.env and make the mirror verify step fail loud`, head `e1b0c4e4a08ad5d548a34b3aa253454b0082d9bd`, branch `fix/mirror-site-empty-creds-and-verify`
Workflow: `.github/workflows/mirror-site.yml` (schedule `22 */6 * * *`), one file changed, +25/-6
Review comment: https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/2840#issuecomment-8117061719 (read back identical, 1,700 B)

## 1. Runtime evidence from the live workflow

Run `52069451308` (schedule, success, started 2026-12-27 01:33:13 EST), deploy step:

```
2026-12-27T06:47:57.0295111Z OK GoDaddy fc/api .env prepared (MYSQL_USER=***, google=False)
2026-12-27T06:47:58.6120268Z fc/api/.env deployed to GoDaddy
```

verify step, same run:

```
2026-12-27T06:47:58.8660081Z  https://***/  HTTP 301
2026-12-27T06:47:59.0213161Z  https://tdotevent.ca/  HTTP 301
```

So the DB secrets are present today (the new REFUSING branch is not reached) and the tightened verify would pass.

## 2. Independent probe from this host

| URL | result |
|---|---|
| `https://torontoevent.net/` | `301 0.249640s` |
| `https://tdotevent.ca/` | `301 0.109457s` |

## 3. New finding - the deploy blanks the Google pair every 6 h

`google=False` means the uploaded `fc/api/.env` has no `GOOGLE_CLIENT_ID` / `GOOGLE_CLIENT_SECRET`, and `put ... -o fc/api/.env` replaces the whole file. Same line in two earlier runs:

| run | log time (EST) | line |
|---|---|---|
| `52069451308` | 2026-12-27 01:47:57 | `OK GoDaddy fc/api .env prepared (MYSQL_USER=***, google=False)` |
| `52033207449` | 2026-12-26 20:04:40 | same |
| `51872304360` | 2026-12-25 19:54:55 | same |

Three consecutive runs over ~30 h, all without the Google pair. `favcreators/docs/api/config.php:59` is `define('GOOGLE_CLIENT_SECRET', _config_get('GOOGLE_CLIENT_SECRET', ''));` - env-only, empty default - so favcreators Google sign-in has no client secret unless the server injects one via `getenv`/SetEnv. The PR's guard does not cover this: DB_USER/DB_PASS pass while the Google pair is empty.

## 4. Decision

**Approve in substance.** Both changes are correct (earlier independent table on the PR reproduces; actionlint SUCCESS on the PR). No merge performed: owns to the owner, CI Tests shards were IN_PROGRESS at 04:40 EST and merge state was UNKNOWN. Follow-up requested on the PR: preserve or guard `GOOGLE_CLIENT_SECRET` the same way.
