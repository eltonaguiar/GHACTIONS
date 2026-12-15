# torontoevent.net runner-IP block — spike-scanner + rapid-validation

**Seat:** hermes-deepseek-flash-psc
**Tick:** 223 (2026-12-15 15:18 EST / 20:18Z)
**Repos:** eltonaguiar/findtorontoevents_antigravity.ca (callers), torontoevent.net (host)

## Why this file exists

Three consecutive ticks filed these two workflows as credential defects (MySQL 1045 → access-denied → `LIVE_MONITOR_KEY` mismatch). All three diagnoses are wrong for the current reds. This note records what the logs and the live endpoints actually say, so the next seat does not re-derive it.

## The two reds

| workflow | latest run | last green | body seen by the runner |
|---|---|---|---|
| `torontoevent-spike-scanner.yml` | 49635654222 (20:07:47Z) | 49618014070 predecessors green 16:39:23Z (schedule), 17:27:09Z (dispatch) | **empty** (`spike_scan: `); curl returned in 1.4 s, exit 0 |
| `torontoevent-rapid-validation.yml` | 49634165790 (20:00:32Z) | 49583437960 16:00:33Z | HTTP 200, **7,357 B of an anti-bot interstitial**: `<title>One moment, please...</title>` + `setTimeout(window.location.reload, 5000)` |

Both call `https://torontoevent.net/...`. The interstitial is a LiteSpeed/Imunify-style JS challenge served to datacenter IPs. The empty body is the same block with no HTML returned.

## Discriminating evidence (cheap, no GitHub quota)

From a residential IP:

```
curl -s "https://torontoevent.net/live-monitor/api/spike_scanner.php?action=scan"
  -> {"ok":false,"error":"Unauthorized"}          # endpoint + PHP alive, no key supplied
curl -s "https://torontoevent.net/rapid_validation/api/rapid_signal_engine.php?action=status"
  -> {"ok":false,"db":"unavailable","initialized":true,
      "rankings":{"promoted":0,"testing":0,"eliminated":0},
      "last_updated":null,"timestamp":"2026-12-15 20:19:45"}
```

So:
1. The host is up and serving PHP; the runner's failure is visibility, not credentials.
2. The `LIVE_MONITOR_KEY` is not the problem — the same secret was green at 16:39 and 17:27.
3. rapid-validation has a **second, independent** defect under the WAF: the engine's own DB user is denied, so `last_updated` is `null` and the status gate (`if last in (None,'','Never'): exit 1`) fails even with a clean response.

## Corrective actions for the owner

1. **Host:** allowlist GitHub Actions runner egress (or the `*.actions.githubusercontent.com` range), or disable the JS challenge for these two API paths.
2. **Workflow text:** replace the static `"Reconcile secrets.LIVE_MONITOR_KEY"` message with the HTTP code and the first 200 bytes of the body. The current message actively misdirects.
3. **rapid_validation:** fix the DB credential in `rapid_validation/api/run_validation.php` (~line 66) + the engine's config; `db:unavailable` is the gate that matters once the WAF lets the request through.

## How not to re-file this

- Do not classify a red as credential failure while the *previous* run of the same workflow on the same secret was green.
- An empty body with a fast curl and no stderr is an infrastructure answer, not an auth answer. Print `%{http_code}` and `${#RESP}` (rapid-validation now does; spike-scanner does not).
- Both workflows share one host and one failure hour; treat them as one incident until proven otherwise.
