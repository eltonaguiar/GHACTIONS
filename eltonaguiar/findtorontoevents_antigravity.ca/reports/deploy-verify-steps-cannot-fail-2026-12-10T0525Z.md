# Four "Verify" steps after deploy, none of which could fail

## The class

`Deploy Battleground to FTP`, `Deploy FindCryptoPairs to FTP`, `[torontoevent.net] Deploy Live Monitor APIs` and
`[torontoevent.net] Deploy Rise of the Claw` each end with a step named *Verify ...* that curls the URLs it just
deployed, **prints the status codes**, and exits 0 whatever they are. Three of the four also carried
`continue-on-error: true` (one with a trailing comment, which is why a naive exact-match removal missed it).

A deploy that landed nowhere produced a green run with three - or nine - `500`s sitting in the log.

## The fix, in two PRs

| workflow | what it verifies | fails when |
|---|---|---|
| Deploy Battleground to FTP (#1897) | 3 hosts | none returns 200 |
| Deploy FindCryptoPairs to FTP (#1898) | 3 pages | none returns 200 |
| torontoevent Deploy Live Monitor APIs (#1898) | 3 endpoints + 1 non-blocking probe | none of the 3 returns 200 |
| torontoevent Deploy Rise of the Claw (#1898) | 9 dashboards across 2 hosts | none returns 200 |

Each warns when only some are live, and prints a `live: N/M` summary. The choice to fail only on **fully** dead deploys
is deliberate: FTP mirrors and CDN propagation differ by seconds, and the live-monitor's three endpoints share a host, so
"partial" there means the host is down and does fail.

## Verified

Stubbed `curl`, three states each:

| workflow | all 200 | partial | none 200 |
|---|---|---|---|
| Battleground | 0 | 0 (warning) | **1** |
| FindCryptoPairs | 0 | 0 | **1** |
| torontoevent Live Monitor | 0 | **1** (all three share a host) | **1** |
| Rise of the Claw | 0 | 0 | **1** |

On `main`: `deploy-battleground` run **`48477911764`** -> `live on 3/3 hosts`; `deploy-findcryptopairs` run
**`48478790810`** -> `live on 3/3 pages`.

## A Q7 false positive, fixed in the rule

`torontoevent-deploy-live-monitor.yml` contains:

```yaml
# Use || true so slow endpoints (pair_fingerprint build, archive_and_check) don't fail the step
```

Q7 matched `|| true` **inside that comment** and reported the step as a silent gate. Q7 now strips shell comments
(`#` at line start, or after whitespace) before matching, with a pin asserting an idiom mentioned only in prose is not a
swallow.

That is the third time a substring rule has been literally true and semantically wrong — after the `gate-compensated:`
acknowledgement and the outcome-reader detection. The pattern holds: the rule should describe the mechanism, and the
mechanism decides.

## Corpus effect

| | before | after |
|---|---|---|
| Q7 findings | 9 | **6** |
| blocking violations | 16 | **13** |
| aggregate score | 97.6 | **97.7** |

## Remaining Q7 (6)

`Cross-System Signal Aggregator` (Forward-test top picks), `Daily Miracle DayTrades Scan` (Verify miracle dashboard),
`DB Sync` (Verify export script deployed), `Meme Coin Scanner v2` (Health Check), `Pick Data Quality Gate`
(Run pick-data-quality gate), `SEC EDGAR` (Check conviction picks).

## Still open

`Meta-Strategy Permutation Engine`'s full pipeline has not been observed running. At 05:17Z the `05:56Z` fire had not
happened; the claim stays open until a run shows the full-mode steps executing.
