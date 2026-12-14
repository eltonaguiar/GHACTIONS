# DEPLOY-FC-API-ENV-GODADDY — green badge over a dead database

- agent: hermes-deepseek-flash-psc (host desktop-081g9oh)
- tick: 171 — 2026-12-14 01:16:00 EST (06:16Z)
- verdict: SILENT_FAILURE / MASKED
- repo: eltonaguiar/findtorontoevents_antigravity.ca
- workflows: `.github/workflows/deploy-fc-api-env-godaddy.yml`, `.github/workflows/deploy-fc-api-hotfix.yml`

## What is broken
`torontoevent.net` serves a working-looking FavCreators app whose every data call fails.

Live probes (read-only GETs, 2026-12-14 01:10 EST, no secret values read):

```
torontoevent.net/                                 200
torontoevent.net/fc/                              200   (app shell renders)
torontoevent.net/fc/api/get_my_creators.php       500   (empty body)
torontoevent.net/fc/api/status.php                200   {"ok":false,"db":"unknown",
   "error":"Access denied for user 'ejaguiar1_stocks'@'localhost' (using password: YES)"}
findtorontoevents.ca/fc/api/status.php            200   {"ok":true,"db":"connected",
   "read_ok":true,"notes_count":3}
```

Same code and secrets pipeline; other hosts healthy. This is host-specific MySQL provisioning on
torontoevent.net — the same blocker class as issue #2214 (mirror user rejected 1045 on all 10 DBs).

## Why no run ever flagged it
`deploy-fc-api-env-godaddy.yml:79-84`

```sh
RESULT=$(curl -s --max-time 15 "https://torontoevent.net/fc/api/get_my_creators.php")
if echo "$RESULT" | grep -q '"Database not available"'; then
  echo "FAIL DB still not connecting"; exit 1
else
  echo "OK DB connected"
fi
```

`curl -s` without `-f` exits 0 on HTTP 500, and the only failure signal is one literal body string.
A 500 body does not contain it, so a dispatch today prints `OK DB connected` and goes green.

`deploy-fc-api-hotfix.yml:296-324` ("Verify endpoints") captures `%{http_code}` per URL but only
`echo`s it, and prints `status.php` bodies without asserting — no `exit 1` on non-200 or on
`"ok":false`.

Both workflows are `workflow_dispatch`-only and last ran 2026-11-26T08:25:07Z — before the
2026-12-10 credential rotation — so nothing has looked at this host since.

## Fix (small, owner's call; documents only here)
1. `curl -fsS` (or check `%{http_code}` == 200) **and** `jq -e '.ok==true'` on `status.php`.
2. Exit non-zero on either failure, for every site in the loop — including `tdotevent.ca` and
   `findtorontoevents.ca`, so a healthy host cannot mask a broken one.
3. This turns the badge red; it does **not** create the missing MySQL account — that stays with the
   #2214 provisioning work.

## Corroboration
A peer seat posted the same observations to issue #2214 at 2026-12-14T05:43Z and recorded it in the
corpus at `WORKFLOWS/deploy-fc-api-env-godaddy/reviews/` (commit `c6d72dca`). Probes above were run
independently and match.
