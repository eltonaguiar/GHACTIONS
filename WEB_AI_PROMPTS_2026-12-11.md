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

---

# Round 4 — 2026-12-11 (appended after the fixes below landed)

What changed since round 3, so you do not re-diagnose it: the two dead `fapi1`/`fapi2` futures hosts are retired (they
answer HTTP 202 with `text/html`); the hygiene check no longer counts comments as secret references; `analyst-tracker` no
longer swallows a failed `git add`. The prompts below are the decisions that remain, each with fresh measurements.

Same standing instruction: **if you cannot verify a live fact from a page you actually read, write "unverified" instead of
estimating.** Two confident platform claims in this project were disproved by a single run log.

## 9. [OWNER DECISION] Classify 78 undefined secret names without wiring a key to the wrong vendor

```
A public repo is at the hard GitHub cap of 100 secrets, so no new secret names can be created (deleting an
existing one destroys a value that cannot be recovered). 78 secret names referenced by workflows do not exist.

Measured 2026-12-11 over 423 workflow files, counting `secrets.NAME` only inside ${{ }}:
  comment-only sites            5 sites /  4 names
  live, but has a || fallback  71 sites / 12 names
  live, NO fallback           120 sites / 78 names
Top of the list by site count: COINGECKO_API_KEY (8), CRYPTOCOMPARE_API_KEY (4), ASTERDEX_API_KEY (4),
ASTERDEX_API_SECRET (4), BINANCE_API_KEY (3), CRYPTOPANIC_API_KEY (3), FC_API_ENV_EXTRAS (3),
GOOGLE_SECRET_CLIENTID (3), GOOGLE_SERCRET_CLOUD (3).

Important trap I already hit: name-similarity matching is dangerous here. COINGECKO_API_KEY scores 0.74 against
TIINGO_API_KEY and 0.67 against INCEPTION_API_KEY; wiring that would attribute one vendor's credential to
another vendor's endpoint and produce a silent 401 instead of a silent empty string.

Deliver:
1. A decision table with one row per name, columns: name / site count / is it a credential or plain config
   (host, user, database name) / does the calling script treat empty as "feature disabled" (reason from the
   code if you can read it) / recommended action. Allowed actions ONLY: (a) alias to a NAMED existing secret,
   (b) move to a per-environment secret, (c) plain configuration -> repository variable or checked-in config,
   (d) delete the lookup because the vendor endpoint needs no key, (e) leave and make the step fail visibly.
   If a row needs information you do not have, put "unverified" rather than a guess.
2. Verify with documentation: for a repository owned by a USER (not an organization), are environment secrets a
   SEPARATE pool from repository secrets, and is the limit 100 per environment? Cite the page. Also state what
   happens to `secrets.NAME` in a job that does NOT declare `environment:` - does it see environment secrets at
   all?
3. The cheapest correct wiring for the case "one existing secret already holds this value under a different
   name", expressed as the exact `${{ }}` expression, and whether `||` chains are safe when both names may be
   absent.
4. Which of the 78 you would delete outright, with the reason (vendor free tier needs no key, or the feature was
   abandoned), and which must be made to FAIL loudly because the credential is mandatory.

Repo: https://github.com/eltonaguiar/findtorontoevents_antigravity.ca
Workflows: https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/tree/main/.github/workflows
Tracking issue: https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/issues/2116
```

## 10. [OWNER DECISION] Where should analyst-tracker keep its sqlite state?

```
A workflow publishes an analyst leaderboard. It has been a 124-byte stub ({"leaderboard": [], "total_analysts": 0})
since 2026-03-26 while every run reported success.

Facts, measured:
  - the scrape job uses sqlite at predictions/data/predictions.db
  - the same job runs `git reset predictions/data/*.db predictions/data/*.db-journal`, so the DB is never committed
  - two separate jobs (scrape-analysts, validate-prices) must agree on state; the validation job cannot see the
    scrape job's database at all
  - the staging bug that hid this is fixed (an unmatched *.csv glob used to abort the whole git add); staging is
    now honest, persistence still does not exist
  - the repo already has MySQL credentials available to many other workflows

Read:
  https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/main/.github/workflows/analyst-tracker.yml

Deliver:
1. Options table for state in an Actions-only environment: commit the .db / upload+download as an artifact /
   actions/cache / move to the MySQL instance already in use. Columns: does it survive a fork, repo size growth
   over 12 months, behaviour under two concurrent runs, what happens on a cancelled run mid-write, and how a
   reviewer audits a state change.
2. Which you would choose given MySQL is already available, and the migration shape (tables, keys, idempotency) -
   not full code.
3. Whether "commit the sqlite file" is ever defensible for a public repo, and the specific failure it causes
   (binary diffs, merge conflicts, unbounded growth) with a source if one exists.
4. State plainly which parts are engineering and which are a product decision about where state should live.
```

## 11. [OWNER DECISION] FTP deploys from hosted runners: bigger retry budget, self-hosted, or fail fast?

```
A GitHub-hosted runner intermittently cannot open FTP connections to a GoDaddy/50webs host.

Measured:
  - one deploy died on `curl: (28) Connection timed out after 30002 ms` with no retry, in 2m01s (run 48709985515)
  - control runs minutes apart on the same host were green (4m04s and 45s), so the host and credentials were fine
  - after adding a retry ladder (3 attempts; curl --retry 2 --retry-delay 5 --retry-connrefused --retry-all-errors;
    --connect-timeout 20 --max-time 120) a dispatched run was green in 1m20s, logging
    "uploaded ... (attempt 1/3)"
  - a sibling workflow uses 4 x 45s and still consumes ~7.5 minutes before going red
  - a third deploy uses python ftplib with its own MAX_RETRIES loop, not curl

Deliver:
1. The real worst case for a nested budget: `curl --retry 2` inside a 3-attempt shell loop - how many transfer
   attempts can that produce, and is a single retry layer strictly better? Show the arithmetic.
2. The stage-specific diagnostics that separate DNS failure, TCP connect failure, FTP banner timeout, TLS
   handshake failure, authentication rejection and a passive data-channel timeout, using only what a workflow
   can observe. For each stage: the check, and whether it should be retried.
3. Which failures must NEVER be retried (bad credentials, certificate rejection, missing directory) and how to
   classify them from curl's exit code in a `case` statement.
4. Ranked options with wall-clock numbers: hosted runner with a bigger budget / self-hosted runner with a stable
   IP / fail fast and alert. For each: what outage it survives, and what it hides.
5. One specific security question for a PUBLIC repo: what are the risks of routing deploys to a self-hosted
   runner, and what isolation would make that acceptable? Cite GitHub's own warning.

Files:
  https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/main/.github/workflows/torontoevent-deploy-riseoftheclaw.yml
  https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/main/.github/workflows/torontoevent-rapid-validation.yml
```

## 12. [OWNER DECISION] Keep Binance in the failover chain at all from CI egress?

```
Two Binance futures hosts were retired today because they answer HTTP 202 with content-type text/html and an
empty body, i.e. a catch-all, not the API. The chain is now: fapi.binance.com, then Bybit linear tickers
(attributed in the log).

Contradictory evidence:
  - from a Canadian workstation: GET https://fapi.binance.com/fapi/v1/premiumIndex?symbol=BTCUSDT -> HTTP 200,
    application/json, 968 rows with lastFundingRate populated
  - the repo's own code comments record HTTP 451/403 from US-hosted GitHub runners
  - a sibling job logged 1078 x "[SKIP] <SYM> - price fetch failed all sources" across 38 symbols
  - api.binance.com/api/v3/klines returned 200 application/json from the workstation for all three spot hosts

Deliver:
1. From the vendor documentation: is HTTP 451 from US cloud egress to Binance's futures API documented policy,
   region licensing, or a WAF? Cite what Binance (or the licence terms for US persons) actually says. If it is
   not documented, say unverified - do not present a guess as policy.
2. Keyless futures funding-rate sources other than Binance and Bybit that are documented, with the exact
   endpoint that returns per-symbol funding rate plus next funding time. State reachability as unverified unless
   you can cite something.
3. The code contract you would implement at the provider layer: what a caller must receive when every provider
   fails (exception vs empty list), and how to avoid overwriting a good snapshot with a misleading empty one.
4. Whether treating 429 as retryable is correct, or whether Binance's documented behaviour makes backoff the
   only safe response. Cite it.

Files:
  https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/main/alpha_engine/funding_rate_arb.py
  https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/main/tools/portfolios/run_daily.py
```
