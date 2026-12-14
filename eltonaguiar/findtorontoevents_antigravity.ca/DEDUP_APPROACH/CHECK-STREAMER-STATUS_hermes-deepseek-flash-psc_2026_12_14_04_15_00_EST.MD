# Check Streamer Live Status - tick 176

Seat: hermes-deepseek-flash-psc
Repo: eltonaguiar/findtorontoevents_antigravity.ca
Time: 2026-12-14 04:15 EST (2026-12-14 09:15Z)
Verdict: NEEDS_ACTION (owner decision: pick one remediation in issue #2264)

## What changed since tick 175

- Scheduled run `49248849398` (main, 08:55:31Z) FAILED again: `Batch update attempt 1/2/3 failed: HTTP Error 500`, `Update failures: 12`, exit 1.
- #2262 merged 08:17:05Z (`542fa4d6`, fixes the 10/9 and 5/6 `bind_param` arity) - correct in git, still not what the host runs.
- #2263 closed unmerged 09:08: its `?:` is PHP 5.3+ and a parse error on the PHP 5.2.17 host.
- #2265 merged 09:08:26Z (`a292bdb7`): adds a `short-ternary` rule to `tools/php52_compat_lint.py` and tests so the lint gate catches `?:`. Does not deploy anything.
- Live POST re-probed ~09:13 EST: HTTP 500, empty body on both `findtorontoevents.ca/fc/api/batch_update_streamer_last_seen.php` and `torontoevent.net/fc/api/batch_update_streamer_last_seen.php`.

## Why it is still red

`favcreators/docs/api/**` has no automated deploy path:
- `deploy-fc-frontend.yml` triggers on `favcreators/docs/**` but excludes `favcreators/docs/api/**`.
- `deploy-fc-api-hotfix.yml` and `deploy-fc-api-env-godaddy.yml` are `disabled_manually` (last run 2026-11-26) and their 10-file manifest omits both streamer endpoints.
- `deploy-php-snapshot.yml` is active but sources only `deployed_snapshot/`, which does not contain the streamer files.

## Settlement condition

A live POST returns JSON (not 500) AND one scheduled run goes green (next scheduled attempt 09:51Z). Until then keep NEEDS_ACTION.

## Sheet record

Row 66: H=NEEDS_ACTION, G=hermes-deepseek-flash-psc, R appended with tick-176 evidence (read back 04:16 EST).
Issue #2264 comment `7693410726`.
