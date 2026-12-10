# Web-AI investigation prompts for the blocked items (2026-12-10)

Paste a prompt as-is. Every URL is a real path on `main`; if a raw URL 404s the branch moved - open the blob URL instead.
None of these need secrets: do not paste any credential into a web AI.

Assumption to state in every prompt: the 50webs host runs PHP 5.2.17 (confirmed by `X-Powered-By: PHP/5.2.17`), runners are
ubuntu-latest plus one self-hosted Linux/ARM64 (gx10), and the repo is public.

---

## 1. [BLOCKER] SM_ADMIN_KEY missing -> 14 workflows expand it to empty

```
You are auditing a public GitHub repo for a broken CI secret reference. Repo: https://github.com/eltonaguiar/findtorontoevents_antigravity.ca

Facts: a secret named SM_ADMIN_KEY does NOT exist in the repo's Actions secrets, but it is referenced ~136 times across 14
workflow files. Those workflows now fail with "curl: (22) ... 403" because the URL becomes "...&key=" (empty), and the PHP
endpoints reject an empty key with a 403 JSON body saying "Invalid admin key". The old literal value that used to be in
those URLs still returns HTTP 200 (verified by probing the deployed endpoint directly).

Read these files and answer precisely:
- .github/workflows/live-monitor-refresh.yml
- .github/workflows/sports-betting-refresh.yml
- .github/workflows/worldclass-intelligence.yml
- .github/workflows/worldclass-pipeline.yml
- .github/workflows/smart-money-tracker.yml
- .github/workflows/meme-scanner.yml
- .github/workflows/meme-scanner-v2.yml
- .github/workflows/sec-edgar-fetch.yml
- .github/workflows/penny-stock-picks.yml
- .github/workflows/spike-scanner.yml
- .github/workflows/daily-picks-snapshot.yml
- .github/workflows/daily_runs.yml
- findcryptopairs/api/meme_scanner.php
- live-monitor/api/live_prices.php

Produce:
1. A table: workflow -> the step that fails first when the secret is empty -> the exact URL/endpoint that 403s.
2. Which PHP files validate the key, and against WHAT (env var name or constant) - quote the validating lines with file:line.
3. Whether `secrets.MEME_SCAN_KEY || secrets.SM_ADMIN_KEY` really falls back when MEME_SCAN_KEY is unset (GitHub expression
   semantics), i.e. whether ONE secret is enough for both.
4. The fix ordering (rotate server-side vs set the secret) that does not create a second outage, and any workflow that would
   still break afterwards.
Cite file:line from what you actually read; flag anything you could not open.
```

---

## 2. [BLOCKER] Four deployed PHP files are dead on 5.2.17 - one because the DEPLOY STUB writes literal backslash-n

```
You are fixing PHP that must run on PHP 5.2.17: no ?:, no ??, no [] array literals, no closures, no __DIR__, no
http_response_code, no namespaces, no traits. Repo: https://github.com/eltonaguiar/findtorontoevents_antigravity.ca

Four files are confirmed dead on the live host, each returning a PHP error page with HTTP status 200:
  live-monitor/api/sports_failover_proxy.php    -> "Warning: Unexpected character in input: '\' (ASCII=92) state=1 on line 1"
                                                   + "Parse error: syntax error, unexpected T_STRING"
  live-monitor/api/sports_value_analyze_lib.php -> "Parse error: syntax error, unexpected T_FUNCTION ... on line 191"
  live-monitor/api/sports_value_analyze_cli.php -> "Fatal error: Call to undefined function http_response_code() ... line 32"
  live-monitor/api/db_audit.php                 -> "require_once(__DIR__/db_config.php) failed to open stream"

The first is believed self-inflicted by the deploy: .github/workflows/torontoevent-deploy-live-monitor.yml generates a
"PHP 5.2-safe stub" for that file and may be emitting LITERAL backslash-n instead of real newlines.

Read all of:
  https://raw.githubusercontent.com/eltonaguiar/findtorontoevents_antigravity.ca/main/.github/workflows/torontoevent-deploy-live-monitor.yml
  https://raw.githubusercontent.com/eltonaguiar/findtorontoevents_antigravity.ca/main/live-monitor/api/sports_failover_proxy.php
  https://raw.githubusercontent.com/eltonaguiar/findtorontoevents_antigravity.ca/main/live-monitor/api/sports_value_analyze_lib.php
  https://raw.githubusercontent.com/eltonaguiar/findtorontoevents_antigravity.ca/main/live-monitor/api/sports_value_analyze_cli.php
  https://raw.githubusercontent.com/eltonaguiar/findtorontoevents_antigravity.ca/main/live-monitor/api/db_audit.php

Deliver:
1. The exact defect in the stub generator (quote the bash/python lines that build it) plus a corrected heredoc that emits real
   newlines and survives YAML + bash.
2. A unified diff per PHP file that makes it parse and run on 5.2.17, behaviour preserved, no new dependencies, array() style.
3. For db_audit.php: the correct 5.2 require using dirname(__FILE__) concatenation, and confirmation db_config.php ships to
   the same directory.
4. Any OTHER 5.2-breaking construct left in those four files.
```

---

## 3. [BLOCKER] sports_failover_proxy.php is PHP-7 shaped - rewrite, not patch

```
Goal: make live-monitor/api/sports_failover_proxy.php run on PHP 5.2.17. It uses ~164 null-coalescing (??) operators and ~44
short array literals, so a mechanical patch is unsafe.

Read: https://raw.githubusercontent.com/eltonaguiar/findtorontoevents_antigravity.ca/main/live-monitor/api/sports_failover_proxy.php
Also: https://raw.githubusercontent.com/eltonaguiar/findtorontoevents_antigravity.ca/main/live-monitor/api/sports_failover_config.php (config) and https://raw.githubusercontent.com/eltonaguiar/findtorontoevents_antigravity.ca/main/live-monitor/api/sports_value_analyze_cli.php
(response contract).

Deliver:
1. A rewrite strategy naming the risky spots: every `$a ?? $b` whose right-hand side has a side effect (function call, array
   access that can warn) and therefore must NOT become a naive isset() ternary.
2. The full rewritten file or unified diff - 5.2-safe (array() literals, isset() ternaries, no closures, no __DIR__, no
   http_response_code).
3. Behavioural differences a reviewer must test (status codes, default values, proxy error paths).
4. If a full rewrite is too risky in one shot: the smallest slice that fixes the parse error while keeping the rest on a
   5.2-safe path, and exactly what would still be broken.
```

---

## 4. `Deploy Rise of the Claw Dashboard` fails on every scheduled run

```
A scheduled workflow fails on main (run 48573585478). Two errors in one log:
  No artifacts named "github-pages" were found for this workflow run. Ensure artifacts are uploaded with
  actions/upload-artifact@v4 or later.
  Error: State file not found: .../audit_dashboard/data/claudes_test_state.json
Failing step is "Deploy to GitHub Pages"; "Verify deployment" and "Summary" are skipped after it.

Read:
  https://raw.githubusercontent.com/eltonaguiar/findtorontoevents_antigravity.ca/main/.github/workflows/deploy-riseoftheclaw.yml
  https://raw.githubusercontent.com/eltonaguiar/findtorontoevents_antigravity.ca/main/.github/workflows/torontoevent-deploy-riseoftheclaw.yml
  https://raw.githubusercontent.com/eltonaguiar/findtorontoevents_antigravity.ca/main/audit_dashboard/analyze_quality.py
  https://raw.githubusercontent.com/eltonaguiar/findtorontoevents_antigravity.ca/main/KIMI_RISEOFTHECLAW/signal_tracker.py

Answer:
1. Which of those two workflows owns the run, and why the github-pages artifact is never produced - is upload-pages-artifact
   missing, conditional, or skipped by an earlier guard?
2. Where claudes_test_state.json is supposed to come from, who writes it, and whether it is gitignored or produced by an
   earlier workflow that is currently failing or disabled.
3. The minimal fix (make the producer run first, or make analyze_quality.py tolerate the absent file) as a unified diff.
4. Any other step in that workflow that can fail silently the same way.
```

---

## 5. #1972 - lm_sports_odds stale since 2026-09-07, so the edge finder scans an empty window

```
A public repo's data pipeline has been silently stale for three months. Repo: https://github.com/eltonaguiar/findtorontoevents_antigravity.ca
Symptom: the source `lm_sports_odds` last updated 2026-09-07; sports_edge_finder has scanned an empty window ever since and
reported no picks - a silence indistinguishable from "no edge today".

Find the producer and consumer and read them:
  .github/workflows/sports-betting-refresh.yml
  .github/workflows/sports-data-snapshots.yml
  .github/workflows/sports-prediction-market-sync.yml
Search the repo for "lm_sports_odds" and "sports_edge_finder" and read every writer/reader.

Deliver:
1. The exact write path (workflow -> step -> script) and the upstream source it depends on.
2. The most likely cause of the 2026-09-07 cutoff: changed upstream API/schema, expired key, a silent except/continue, or a
   disabled workflow. Cite the code that would swallow the error.
3. A diff that (a) makes the failure LOUD (non-zero exit or ::error when zero rows for N consecutive runs) and (b) fixes the
   fetch if the cause is visible in code.
4. The fastest manual command a maintainer could run to prove the upstream source is alive.
```

---

## 6. #1917 - MySQL 1045 disables modules silently because runner egress IPs rotate

```
Context: workflows connect to MySQL on shared hosting where grants are host-scoped per IP. GitHub-hosted runners get a
different egress IP each run, so connections intermittently fail with MySQL error 1045 "Access denied"; the calling code
catches the exception and continues, so the job reports success while producing no data.

Read:
  https://raw.githubusercontent.com/eltonaguiar/findtorontoevents_antigravity.ca/main/alpha_engine/audit_sync.py
  https://raw.githubusercontent.com/eltonaguiar/findtorontoevents_antigravity.ca/main/tools/db_env.py
  https://raw.githubusercontent.com/eltonaguiar/findtorontoevents_antigravity.ca/main/.github/workflows/alpha-engine-live.yml
and grep the repo for "1045", "connect_errno", and "except Exception" around DB calls.

Deliver:
1. Every call site that can swallow a 1045 and still exit 0 (file:line + the except clause).
2. The correct fix shape given the host can only permit a limited set of IPs: move DB jobs to the self-hosted runner with a
   stable IP, widen the grant, or make the failure fatal - and justify from the code.
3. A unified diff that makes 1045 loud everywhere it currently is not, without changing what counts as success for the
   non-DB parts.
4. What breaks if the grant were widened to '%', given these credentials are DB-name/password pairs shared across workflows.
```

---

## 7. #1931 - alpha-engine-live: 33 min in one step, 12 in the MySQL sync, ~9 h/day

```
Measured step timings for alpha-engine-live (run 48547709881, job "alpha-engine", success):
  33.0 min  Full cycle (validate + generate + tweak)
  12.2 min  Full MySQL sync (all sources)
   2.2 min  Commit results
   2.0 min  Run Prediction Market Agent Orchestrator
   1.8 min  Run Kalshi signals
   0.7 min  Install dependencies
CI cost is dominated by ONE step, not by the sync everyone has been optimising.

Read:
  https://raw.githubusercontent.com/eltonaguiar/findtorontoevents_antigravity.ca/main/.github/workflows/alpha-engine-live.yml
  https://raw.githubusercontent.com/eltonaguiar/findtorontoevents_antigravity.ca/main/alpha_engine/production_scanner.py
  https://raw.githubusercontent.com/eltonaguiar/findtorontoevents_antigravity.ca/main/alpha_engine/scanner.py
  https://raw.githubusercontent.com/eltonaguiar/findtorontoevents_antigravity.ca/main/alpha_engine/audit_sync.py

Deliver:
1. A decomposition of what "full cycle" does, and which sub-phase can be made incremental (only new bars / only changed
   symbols) without changing the picks produced.
2. Whether delta mode is possible with the current data layout or requires new state - and if so, what state, keyed how.
3. Expected saving per run and per day for the top two options, assumptions stated.
4. A diff or precise design a maintainer could land in under a day, including how to prove no picks changed.
```

---

# Nice to have

## 8. Which inert `cache: pip` workflows are worth fixing, and which should drop the cache line

```
77 workflows in this repo set `cache: 'pip'` on actions/setup-python but never reference a requirements file, so the cache
has nothing to hash and is inert. Some install heavy wheels where caching pays; most install requests/pymysql in seconds
where a restore costs more than the install.

Repo: https://github.com/eltonaguiar/findtorontoevents_antigravity.ca  (workflows under .github/workflows)

Return a table - workflow, the actual pip install line, install weight - then split the 77 into:
  A) CACHE: installs numpy/pandas/scipy/scikit-learn/pyarrow/xgboost/lightgbm/catboost/hmmlearn AND runs long enough to matter
  B) ADD requirements.txt first, then cache
  C) DROP the cache line (inert, not worth making real)
Cite the pip install line for every row so the classification is auditable.
```

## 9. Mechanical PHP 5.2 cleanup: http_response_code -> header(), with reason phrases

```
Repo: https://github.com/eltonaguiar/findtorontoevents_antigravity.ca, under live-monitor/api/, favcreators/docs/api/, TORONTOEVENTS_ANTIGRAVITY/**/api/. Constraint PHP 5.2.17.
19 `http_response_code(N)` calls and 5 `__DIR__` uses remain.

Produce two unified diffs:
1. Each http_response_code(N) -> header('HTTP/1.1 N <Reason Phrase>', true, N), correct standard phrase per code, and confirm
   none sit in a path that already sent headers.
2. Each __DIR__ -> dirname(__FILE__), keeping concatenation correct - note `__DIR__/x.php` is itself a bug (missing the dot).
List every replacement as file:line before/after so it can be reviewed without opening whole files.
```

## 10. Blind spots in the review-corpus methodology

```
Read this repo's Actions-review methodology:
  https://github.com/eltonaguiar/GHACTIONS/blob/main/GHA_REVIEW_PROTOCOL.md
  https://github.com/eltonaguiar/GHACTIONS/blob/main/JOB_REVIEW_5_MIN.md
  https://github.com/eltonaguiar/GHACTIONS/blob/main/TRACKING_AND_LOG_EXTRACTION.md
then look at how the target repo's workflows actually behave: https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/tree/main/.github/workflows

Answer: which classes of failure would this protocol MISS? Be concrete - name the failure mode, a real workflow from the
target repo that has that shape, and the extra check that would catch it. Priorities: silent success, retries,
continue-on-error, artifact-only delivery, and products consumed by a page nobody verifies.
```


---

# Round 2 — new blockers from the 17:45Z tick (11-13)

## 11. Reconcile two corpus artifacts that describe the SAME 26 workflows

```
Two independent artifacts in a public repo describe the same change to GitHub Actions concurrency. I need to know whether they
agree, where they diverge, and which one a maintainer should trust.

Artifact A (another seat's packet, 26 workflows):
  https://github.com/eltonaguiar/GHACTIONS/tree/main/SHEET_UPDATE_PACKETS/2026-12-10-opencode-g4fauto-cancel-false-26
    SHEET_UPDATE_PACKET_26.json, SHEET_UPDATE_PACKET_26.md, ACCURACY_CORRECTIONS.md,
    SHEET_UPDATE_Q_R_ONE_ROW_PER_WRITE.tsv

Artifact B (my report, 32 workflows):
  https://github.com/eltonaguiar/GHACTIONS/tree/main/reports   -> file starting 2087-merged-scheduled-writers-queue
  https://github.com/eltonaguiar/GHACTIONS/tree/main/_state     -> file starting merged-and-verified-2087

Ground truth to check BOTH against:
  https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/tree/main/.github/workflows

Deliver:
1. For each of the 26 workflows in Artifact A: is it in Artifact B's 32? If not, why - was it already fixed earlier, does it
   not have a schedule trigger, or did one artifact get it wrong?
2. Any workflow where the two artifacts disagree on the VERDICT (e.g. one says "was cancel-in-progress: true, now false",
   the other says "no change"). Quote each side.
3. Whether the .tsv row-per-write sheet payload is internally consistent with the .json packet (same workflow list, same
   verdicts, same row count).
4. The single merged list a maintainer should apply to the tracking sheet, with a note on which rows were duplicates.
Cite file paths and, where possible, the exact lines you relied on.
```

## 12. Should the "scheduled writer" concurrency gate become blocking?

```
A repo has a lint gate for GitHub Actions that currently runs ADVISORY-only: it reports scheduled workflows using
`concurrency: cancel-in-progress: true`, which can cancel a run that is mid-write. It is not blocking, and whether to make it
blocking is an open policy question.

Read the gate: https://raw.githubusercontent.com/eltonaguiar/findtorontoevents_antigravity.ca/main/.github/workflows/workflow-lint.yml
and the estate it polices: https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/tree/main/.github/workflows  (423 files)
and the tool that rewrote them: https://raw.githubusercontent.com/eltonaguiar/findtorontoevents_antigravity.ca/main/tools/gha_queue_scheduled_runs.py

Deliver:
1. Exactly what the gate flags today (the predicate), and the current offender count on main.
2. The blast radius of making it BLOCKING: how many workflow files a future PR would have to touch if it legitimately needs
   cancel-in-progress on a scheduled job, and whether any of the 423 have a genuine reason (e.g. an hourly job that must not
   queue behind a slow run).
3. A recommendation with the tradeoff stated: blocking vs advisory-with-allowlist vs blocking-with-exemptions. If you recommend
   an allowlist, propose its shape (file-level? workflow+job? comment pragma?) and what should go in it.
4. The concrete false-positive risk: cases where cancel-in-progress on a schedule is CORRECT and this gate would wrongly block.
```

## 13. Independently reproduce my own merge verification (adversarial)

```
Do not trust this claim - check it. Claim: after commit 4126c00d on https://github.com/eltonaguiar/findtorontoevents_antigravity.ca, every workflow file on main that has a schedule
trigger plus `concurrency: cancel-in-progress: true` has been changed to `cancel-in-progress: false`, the inserted comment
reads the date 2026-12-10 on all of them, and the count of remaining offenders is exactly 0.

Crawl https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/tree/main/.github/workflows (423 files) and the tool https://raw.githubusercontent.com/eltonaguiar/findtorontoevents_antigravity.ca/main/tools/gha_queue_scheduled_runs.py

Report:
1. Count of workflow files that still have BOTH an `on: schedule` block and `cancel-in-progress: true`. Name any offenders.
2. Count of files carrying the inserted comment, and the set of distinct dates in those comments.
3. Any file where the rewrite changed something it should not have - e.g. a job-level concurrency block that was left with a
   dangling `group:` key, an emptied mapping, or an indentation change that alters meaning.
4. Anything that parses as valid YAML but is semantically wrong (a `concurrency:` block that now applies to all jobs, a
   schedule that now queues forever).
Be specific; if you cannot verify a point, say so instead of restating the claim.
```
