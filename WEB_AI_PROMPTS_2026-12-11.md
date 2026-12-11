# Web-AI prompts — round 3 (2026-12-11)

Rounds 1-2 live in `WEB_AI_PROMPTS_2026-12-10.md` and are unchanged. This file only covers blockers that appeared after
that push. Paste a prompt as-is; every path below was checked to exist on `main`.

Standing instruction to give the model with any prompt here: **if you cannot verify a live fact from a page you actually
read, say "unverified" instead of estimating.** An invented limit or endpoint costs more than an admitted gap.

Two of these five end with a decision only the owner can make (marked). The prompt gets you the inputs, not the verdict.

---

## 1. [BLOCKER] 83 secret names that do not exist, in a repo at the hard 100 cap, owned by a user account

Cost of staying blocked: every one of those 213 lookup sites silently evaluates to `""` in a green run. Three have already
been fixed on the same pattern and each produced a real behavioural change.

```
You are advising on GitHub Actions secret storage limits. Do not guess - cite the documentation page you read, and if a
page does not state something, write "not stated in docs".

Repository: https://github.com/eltonaguiar/findtorontoevents_antigravity.ca  (public, owned by a USER account, not an organization - GET /orgs/eltonaguiar returns 404)
Current state, measured via API on 2026-12-11:
  - GET /repos/{owner}/{repo}/actions/secrets -> total_count: 100  (the documented cap)
  - the only environment is "github-pages" and it holds 0 secrets
  - 423 workflow files reference 138 distinct secret names; 83 of those names are not in the store, across 213 lookup sites
  - creating any new name currently fails, so every remaining fix has to be an alias, a `||` fallback, a variable, or a
    removal of the lookup

Deliver, in this order:
1. A table of every documented mechanism that can raise the effective number of stored secrets for a USER-owned repo -
   repository secrets, environment secrets, organization secrets, deployment/ Codespaces / Dependabot scopes - with the
   documented limit for each and a citation per row. State explicitly whether environment secrets give a separate pool
   per environment (i.e. 100 x number of environments) or count against the same 100.
2. Whether creating an organization and transferring the repo is the only documented way to reach the higher
   organization-level limit, and what breaks when a repo moves (secrets do not follow, environments do not follow,
   workflow refs to `secrets.*` keep working but resolve to empty).
3. For each of these three mechanisms, say whether it can supply a value to a workflow WITHOUT creating a new secret:
   (a) `vars.*` repository variables, (b) a checked-in config file read by the script, (c) fetching the credential at
   runtime from the vendor using an existing secret.
4. A ranked recommendation for a repo that cannot create secrets at all, given the existing store already contains
   near-duplicates: name the pattern you would apply to 83 undefined names, and say which class of those names should
   simply be deleted from the workflows because the vendor needs no key on a free tier.
Do not recommend deleting existing secrets to make room - the values are unrecoverable and some are in use.
```

---

## 2. [BLOCKER] All four ccxt public endpoints fail from GitHub-hosted runners; 1078 price fetches skipped

Cost of staying blocked: picks keep stale marks while the run reports success, and the failure is invisible because each
fetch is wrapped in `|| true`.

```
A GitHub Actions job running on ubuntu-latest (US egress) cannot get klines from any of four exchanges.

Observed, verbatim, in run 48748063430 (workflow live-monitor-refresh, success overall):
  BTC/USDT FAIL 0 rows     ETH/USDT FAIL 0 rows
  binance: timeout after 45s
  okx: (failed)
  bybit: timeout after 45s
  kucoin: (failed)
A sibling job (ai-tournament-price-tracker, run 48675209488) logged 1078 occurrences of
  [SKIP] <SYMBOL> - price fetch failed all sources
across 38 distinct symbols including BTCUSDT, ETHUSDT, BNBUSDT.

Known: api.binance.com returns HTTP 451 to GitHub-hosted runners. data-api.binance.vision works from the same runners
(verified: another workflow fetches 10/10 symbols through it).

Read the fetchers before answering:
  https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/main/alpha_engine/sports_edge_finder.py
  https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/main/tools/portfolios/run_daily.py
  https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/main/.github/workflows/live-monitor-refresh.yml

Deliver:
1. For binance, okx, bybit, kucoin, kraken, coinbase: which KEYLESS public REST host serves OHLC/klines and is reachable
   from a US-hosted cloud IP? Cite the vendor doc for each host. If you cannot verify reachability, say unverified rather
   than naming a host from memory.
2. A concrete failover chain to implement, in order, with the exact endpoint path per provider, and which of them need no
   API key at all.
3. Why a 45 s socket timeout on okx/bybit would produce "0 rows" rather than an exception, and the code shape that turns a
   silent zero into a loud, attributable failure without failing the whole run when only one symbol is missing.
4. Whether GitHub-hosted runner egress to crypto exchanges is throttled/blocked as a matter of policy, with a source.
```

---

## 3. [BLOCKER] 188 sequential quote fetches cost 6-10 min/hour inside a DB writer

Cost of staying blocked: ~2-3 runner-hours/day, and the long idle window is what killed the DB connection twice.

```
A job re-prices 188 open picks every hour, fetching quotes ONE AT A TIME, then writes them to MySQL.

Measured: run 48720992466 completed in 11m35s; run 48713749058 in 14m23s; the write itself is one line,
  [live_pnl] wrote 188 current_price/current_pnl_pct rows to DB
Earlier failures in the same code: pymysql.err.OperationalError (2013, 'Lost connection to MySQL server during query')
because the connection idled across the whole fetch loop; a job timeout of 15 min had only 37 s of margin.

Read: https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/main/tools/live_pnl_tracker.py  and  https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/main/.github/workflows/picks-now-live-pnl.yml

Deliver:
1. A batched or concurrent redesign of the fetch loop: for ~188 tickers, what is the realistic wall time at concurrency
   8/16/32, and what rate limits or bans should be expected from the quote source at each level? Cite the source's limits
   if documented; otherwise say unverified.
2. If the source supports a multi-symbol request (e.g. one call for N tickers), show the request shape and the expected
   number of round trips for 188 symbols.
3. The transaction/connection pattern that cannot idle during network I/O, expressed as a small diff against the current
   `build()` and `_apply_updates()`.
4. Which of these is safest to land first and how to prove no price changed for the same inputs: batching, concurrency, or
   shortening the timeout.
```

---

## 4. [OWNER DECISION - prompt asks for inputs] A sqlite DB is reset every run, so nine months of output is empty

Cost of staying blocked: the artifact has never contained data (`total_analysts: 0`, 124 bytes, timestamp frozen at
2026-03-26).

```
A workflow publishes an analyst leaderboard that has been empty since March while reporting success.

Facts, measured:
  - the code uses sqlite at predictions/data/predictions.db
  - the commit step runs `git reset predictions/data/*.db`, so every job starts with an empty database
  - the commit step then runs `git add predictions/data/*.json predictions/data/*.csv`; there is NO .csv in that
    directory, so git aborts the entire add and the later "Nothing to push" is a consequence of the abort, not of no changes
  - the published analyst_leaderboard.json is a 124-byte stub: {"leaderboard": [], "total_analysts": 0}
  - run log: "No active predictions to validate."

Read: https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/main/.github/workflows/analyst-tracker.yml  and whatever module it invokes under predictions/

Deliver:
1. A table of the options for persisting state in a GitHub-Actions-only environment: commit the .db file, upload/download
   as a workflow artifact, use actions/cache, or move the state into the MySQL instance the repo already has. Columns:
   correctness under concurrent runs, repo size over 12 months, failure modes, and whether it survives a fork.
2. Which option you would pick given the repo already has MySQL credentials available to other workflows, and what the
   migration would touch.
3. The one-line fix for the `git add` pathspec that aborts the add (independent of the persistence decision), and why an
   unmatched glob aborts the whole command rather than warning.
4. State clearly which parts are engineering and which are a product decision about where state should live.
```

---

## 5. [OWNER DECISION - prompt asks for inputs] Hosted-runner FTP egress times out; retry budget vs. accepting a red run

Cost of staying blocked: one deploy workflow is red for ~7.5 minutes of retry budget consumed, and the team cannot tell
"runner egress outage" from "server down".

```
A deploy job uploads three PHP files over FTP from a GitHub-hosted runner. It intermittently dies on
  curl: (28) Connection timed out after 30002 ms
with no retry, in 2m01s (run 48709985515). Control runs minutes apart on the same host were green
(48709148002: success 4m04s; 48702498174: success 45s), so the host and credentials were fine.

A retry ladder (3 attempts, --retry 2 --retry-delay 5 --retry-connrefused --retry-all-errors,
--connect-timeout 20 --max-time 120) was added and the next dispatched run was green in 1m20s with
  uploaded rapid_validation/api/db_config.php (attempt 1/3)
A sibling workflow uploads more files with a 4 x 45s budget and still goes red at ~7.5 minutes.

Read: https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/main/.github/workflows/torontoevent-deploy-riseoftheclaw.yml
      https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/main/.github/workflows/torontoevent-rapid-validation.yml

Deliver:
1. Whether intermittent 30 s connect-timeouts to a single FTP host from GitHub-hosted runners are a documented or widely
   reported class, with sources. If you cannot verify, say unverified rather than asserting a cause.
2. The failure signature that distinguishes "runner egress problem" from "FTP host down/overloaded" using only what a
   workflow can observe (multiple targets, DNS, TCP connect vs TLS vs auth stage). Give the exact checks to add.
3. A ranked set of options with numbers: keep hosted runners with a bigger retry budget, move the deploy to the
   self-hosted runner, or fail fast and alert. For each, state the wall-clock cost and what kind of outage it survives.
4. Which option keeps a genuine credential failure loud instead of being absorbed by retries.
```

---

# Nice to have (cheap questions, each saves a rabbit hole)

## 6. Do reusable workflows inherit secrets without an explicit mapping?
```
In GitHub Actions, for a workflow that calls a reusable workflow with `uses: ./.github/workflows/x.yml`, does `secrets:
inherit` pass ALL calling-repo secrets, and what happens to a secret that does not exist (empty string vs. error)? Does the
answer differ for same-repo vs cross-repo reusable workflows? Cite the docs for each claim.
```

## 7. yfinance bulk download semantics
```
For yfinance, what is the exact call shape to download N tickers in one request, what does `group_by` change about the
returned frame, and what happens when one ticker is invalid (whole call raises, or that column is NaN)? Also: what rate
limiting is documented or observed, and is `threads=` still supported? Cite code or docs; if unverifiable, say so.
```

## 8. innodb_lock_wait_timeout scope
```
Does `SET innodb_lock_wait_timeout` affect only the current session or the server default, and does lowering it (60 s)
actually help a writer that collides with another transaction holding a lock for 9+ minutes? What is the correct way to
make the second writer wait rather than fail (SELECT ... FOR UPDATE ordering, advisory locks, application-level
serialisation)?
```
