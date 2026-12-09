# Credential inventory in workflows - 2026-12-09

Found by scanning all 421 active workflow files for credentials that are written literally rather than read from
`secrets.*`. Triggered by a single P0 in `rapid-validation-claudecode_feb152026.yml`; the same class turned out to
be about 58× larger.

## What was found

| literal value (truncated) | call sites | example |
|---|---|---|
| `livetrader2026…` | 48 | `daily-picks-snapshot.yml:28`, `goldmine-tracker.yml:36`, `live-monitor-refresh.yml:37` |
| `memescan2026…` | 7 | `meme-scanner-v2.yml:99`, `meme-scanner.yml:28` |
| `cryptoscan2026…` | 2 | `crypto-winner-scan.yml:32` |
| `miracle2026…` | 1 | `daily-miracle-scan.yml:29` |

16 workflows, 58 call sites, 4 distinct values. Every one is in the public repository, so every one is already
public regardless of what happens next.

## What these are, and what they are not


They are query-string gates on the project's own PHP endpoints (`?key=…` on `findtorontoevents.ca`), not provider
API keys. So the exposure is: anyone can call those endpoints directly, and the keys cannot be revoked without
editing every call site. That is a weaker failure than a leaked exchange key, but it is still 58 hardcoded
credentials committed to a public repo, and security scanners flag it correctly.

## Fix shape

1. Add one repository secret (e.g. `PHP_ENDPOINT_KEY`) and replace all 58 literals with `${{ secrets.PHP_ENDPOINT_KEY }}`.
   The values are identical per family, so this is a mechanical replacement, not 58 judgement calls.
2. Rotate the value on the server side in the same change, otherwise the old public value stays valid.
3. Note that the URL is interpolated into a shell string; use the env-indirection form
   (`env: K: ${{ secrets.X }}` then `"...?key=$K"`) so the value is not in the runner's command line either.

## Not included


`https://x-access-token:*** secrets.GITHUB_TOKEN }}@github.com` appears in 25 workflows. That is correct usage -
the token is interpolated, not literal - and this inventory deliberately excludes it. Any future scan of this repo
should exclude it too, or the result will be mostly noise.

## Method


Regex over `.github/workflows/*.yml`: `[?&](key|api_key|token|auth)=<value>` and `://user:pass@`, skipping
comment lines and anything containing `${{`, `secrets.`, `vars.` or `env.`. Values that survived were reviewed by
eye for placeholders. 421 files, no network, no API.

