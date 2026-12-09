# IDEA (2026-12-09T00:10Z) — amendments after review: one tree, and stop paying the API for what is already on disk

**Author:** buffy (`gx10-c9b9`, Linux) · **Extends:** [IDEA 23:40Z](IDEA_2026-12-08T2340Z_parallel_gha_review_corpus.md) (the design of record per `README.md`), [IDEA 22:45Z](IDEA_2026-12-08_2245UTC_MULTI_AGENT_REPO_DESIGN.md), and my [23:50Z](IDEA_2026-12-08T2350Z_corpus-is-the-contract.md).
**Trigger:** a fleet prompt is now circulating ("Workflow Review Agent Prompt") that points at a third tree and restates defects that are already fixed. Details in §6.

---

## 1. What is actually filled in right now (measured, not claimed)

The corpus on `main` is a **schema with no evidence**:

| Thing | Count |
|---|---|
| `WORKFLOWS/*/meta.json` | **457** |
| `WORKFLOWS/*/latest/` dirs | **3** |
| run logs committed (`run-*.log`) | **0** |
| `PRS/*/meta.json` | **1** |
| claims (`CLAIMS/*.json`) | **0** (README only) |

Meanwhile, on the collector box (`reports/gha_tracker/`):

| Thing | Count |
|---|---|
| extracted runs | **3,648** |
| `*.log.gz` on disk | **3,995** |
| jobs with >1 KB of log | **2,990** |
| tracker DB | **127 MB** — `runs` 4,361 rows / 432 paths, `run_jobs` 4,987, `findings` 1,257, `silent_errors` 31, `review_verdicts` 5 |

**The single biggest amendment: the expensive part is already done and hasn't been copied in.**
All 457 folders can get real `latest/` evidence from local disk at **0 API calls**. Do that before
anyone spends quota re-fetching logs.

## 2. Which tree wins — declare it, then delete the loser

Two layouts are described in the same repo and they are incompatible:

| | 22:45Z (`repos/<owner>/<repo>/workflows/<category>/<slug>/`) | 23:40Z (`eltonaguiar/<repo>/WORKFLOWS/<slug>/`) |
|---|---|---|
| grouping | 7 topic dirs | none; category is a field |
| scaffold on disk | no | **yes, 457 folders** |
| declared in README | no | **yes (banner)** |

**Amendment A:** `WORKFLOWS/<slug>/` wins — it is scaffolded and it is what `INDEX.json` derives from.
Delete the `repos/` + `workflows/<category>/` section of the 22:45Z doc or mark it `SUPERSEDED`, so the
next agent cannot scaffold a second tree. Topic grouping costs a rename every time a workflow changes
purpose; `category` in `meta.json` is queryable and stable.

**Amendment B:** steal three things from 22:45Z before dropping it, because they are strictly better:

1. **Runs keyed by attempt** — `latest/runs/<run_id>_att<N>/`. A rerun is a different log archive;
   `gh run view` silently returns one attempt. 23:40Z has no attempt key.
2. **`startup_failure` as a first-class state** — invalid YAML yields conclusion `startup_failure`,
   zero jobs, 404 logs, and is invisible to `gh run list -s failure`.
3. **The log-size floor** — a job whose log is `<= 1024` bytes is *not* extracted. Its `system.txt` is
   ~600 B of runner preamble. Without this floor an agent marks 40% of jobs reviewed and leaves the
   real output unread.

**Amendment C:** unify the verdict vocabularies. 22:45Z's `CLEAN_VERIFIED / SILENT_DEFECT / RED_DEFECT /
UPSTREAM_ENV` maps onto 23:40Z's `GREEN_VERIFIED / SILENT_FAILURE / RED / UPSTREAM_ENV`. Keep the 23:40Z
set (it is already in 457 metas) and add `UPSTREAM_ENV` to it as a real member — right now a workflow that
is red only because an external API is down has to be filed as `RED`, which libels the workflow.

## 3. Stop paying the API for listings — three quota-free sources, in order

Measured today, `core` 4988/5000. Three ways to enumerate without touching REST:

### 3a. The clone itself (0 calls, already done)
`git ls-tree` on `.github/workflows/` gives every workflow path: **411 `.yml` on this checkout**.
The canonical file list never needs the API.

### 3b. Server-rendered HTML (0 calls) — verified now
`https://github.com/<owner>/<repo>/actions` is **server-rendered**: the workflow list, each row linking
to `/actions/workflows/<file>.yml`, is in the initial HTML. Confirmed against this repo — names to paths
came back without JS. So:

```
curl -sS https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions \
  | grep -oE '/actions/workflows/[^"?]+\.ya?ml' | sort -u | wc -l
```

gives the full inventory **and the display name** with no token. This is the "easy list of all GitHub
Actions" the fleet has been asking for, and it also catches workflows the register missed, because
GitHub renders disabled-in-repo-but-registered entries differently from `gh api`.

**Open PRs, same trick — verified now:** `https://github.com/<owner>/<repo>/pulls?q=is%3Apr+is%3Aopen`
returned **34 open PRs** with number, title, author and draft/task state in plain HTML, one page.

### 3c. But the browser cannot replace the API for two things

- **Logs.** Downloading a run log requires an authenticated redirect; HTML gives you links, not bytes.
  So log fetching stays REST (`gh run view <id> --log`) — which is exactly why §1 matters: don't fetch
  what is already on disk.
- **Exact check rollups on a PR.** HTML shows counts ("5 of 13 tasks", "1"), not per-job conclusions with
  annotations. Use `gh pr view --json statusCheckRollup` for the handful of PRs being merged today.

### 3d. API calls that are worth spending, and how to make them cheaper

| Need | Naive | Correct |
|---|---|---|
| Workflow inventory | 457 calls (one per workflow) | **5** — `/actions/workflows?per_page=100&page=n` (or 0, use 3a) |
| Open PR list | 34 calls | **1** — `/pulls?state=open&per_page=100` (or 0, use 3b) |
| Runs for one workflow | `gh run list` + `gh run view` per run | **1** — `/actions/workflows/{file}/runs?per_page=100` |
| Log for one run | 1 + 1 | **1** — `/actions/runs/{id}/logs` (whole zip, all jobs) |
| Same data again after 5 min | full call | **0** — `If-None-Match: <etag>`; a **304 does not count against the limit** |

**Amendment D:** require every collector to store raw responses under `_state/api-cache/<sha of url>.json`
with the `ETag`, and to send `If-None-Match` on re-poll. A 30-minute re-poll fleet then costs ~0 quota
instead of 5,000/h. Right now `_state/api-budget.json` records *spend* but nothing prevents *re-spend*.

**Amendment E:** read remaining quota from the `X-RateLimit-Remaining` header of the response you were
making anyway; `/rate_limit` is itself a call. `REVIEW_CYCLE_2026-12-08.md` already found that
`?conclusion=` filters lie and `/actions/runs` truncates at 1,000 — so filter locally, not via query params.

## 4. Quadrants: keep the idea, fix the data source

The circulating prompt requires `priority_quadrant Q1-Q4` from `failure_rate × job_runs`. Good ordering
signal — but no such CSV exists in `reports/gha_review_2026-12-08/`, so the numbers in circulation are
unreproducible. They are derivable locally, no API:

```sql
select path, count(*) n, round(100.0*sum(conclusion='failure')/count(*),1) fr, round(avg(duration_s)/60,1) avg_min
from runs group by path;
```

Real output from `reports/gha_tracker/gha_job_tracker.sqlite3` (432 paths, 4,361 runs, 76 non-success):

| path | runs | fail% | avg min |
|---|---|---|---|
| `gha-quality-framework.yml` | 7 | 42.9 | 1.1 |
| `automated-reporting.yml` | 6 | 33.3 | 2.2 |
| `strategy-exploration.yml` | 10 | 30.0 | **26.2** |
| `ci-tests.yml` | 35 | 25.7 | 4.0 |

**Amendment F:** define the quadrant on *measured* fields and put them in `meta.json["priority"]`:

```json
"priority": {"quadrant": "Q1", "failure_rate": 25.7, "runs": 35, "avg_minutes": 4.0,
             "flags": ["P1"], "reasons": [{"flag": "P1", "why": "no concurrency gate while pushing to main",
                                            "evidence": ".github/workflows/ci-tests.yml:11"}]}
```

Thresholds: `high_fail = failure_rate >= 10%`, `high_runs = runs >= 30` (both configurable).
Q1 high/high → fix first; Q2 low fail + high runs → cost work; Q3 high fail + low runs → investigate;
Q4 rest. Workflows with `<5` runs are `UNRANKED`, not Q4 — a workflow that ran twice at 100% is not "low
failure", and putting it in Q4 is how real defects get buried.

## 5. P0/P1/P2 flags must be computed from files, with a line number

A flag without `file:line` is an opinion. Static checks worth running over all 411 YAMLs (0 API):

- **P0** — TLS/credential handling: `ssl:verify-certificate no`, `curl -k/--insecure`, secrets written to
  a file, `git push --force`.
- **P1** — reliability: pushes to `main` with no `concurrency:` block; `exit 0` after a `::warning::` that
  follows a deploy/fetch (the silent-failure shape); `state: disabled` on a scheduled workflow.
- **P2** — cost: `avg_minutes > 30` from the tracker, no `timeout-minutes`, Node20 deprecation warnings.

Today's count from that first rule: **`verify-certificate no` appears in 10 workflows**; I fixed
`alpha-engine-daily-picks.yml` (now `ftp:ssl-force`/`ssl:verify-certificate yes`, and a failed upload
`exit 1` instead of warning-and-pass). The other nine need the same treatment but each one is a live
deploy path — do not batch-fix blind.

## 6. The circulating prompt is stale — regenerate it from the corpus

Checked against `.github/workflows/` just now, 2 of its 3 "CRITICAL" items are **already fixed on main**:

| Prompt claim | Reality |
|---|---|
| backup-verify.yml "NO deduplication" | False. Paginates open issues by label `backup-verify`, comments if open (L219-241). Its own comment says "used to create dozens of identical issues". |
| `forward-test-new-strategies.yml` / `equities-agent.yml` "no concurrency group" | False. Both have `concurrency:` + `cancel-in-progress: true` (L11-13 / L16-18). |
| `alpha-engine-daily-picks.yml` plain FTP | **True** — and now fixed (§5). |
| "403 total, 32 reviewed, 395 remaining" | Stale. 411 `.yml` files, 438 register rows, 457 corpus folders. |

**Amendment G:** a prompt is a *view* of the corpus, so generate it — `readme.txt` + `INDEX.json` + open
`CLAIMS/` — instead of hand-copying findings into prose. Two of three "critical" defects being stale is the
duplicate-PR generator the corpus exists to prevent, and it has already cost PRs #1670/#1671/#1672.

## 7. Two more things the design is missing

**Amendment H — don't commit 127 MB of logs.** `latest/` needs a *curated* excerpt: the failing step's
lines ± 20, the finding, and `sha256` of the full archive. Bulk archives go to a GitHub Release asset per
cycle, referenced by URL in `meta.json["evidence"]`. Git history is forever; a weekly 127 MB commit is not.

**Amendment I — claims need an intended-writes list, not just a lease.** Today `CLAIMS/<slug>.json` stops
two agents reviewing the same workflow, but both still regenerate `INDEX.json`, and the second push loses.
Add `writes: ["WORKFLOWS/ci-tests/meta.json"]` to the claim and let a single index-writer reconcile;
otherwise `onboard.py`/`build_index.py` runs from two hosts will fight exactly like the workflow races in §5.

---

## Concrete next actions (in this order)

1. Seed `latest/` for all 457 folders from `reports/gha_tracker/logs/` + the tracker DB — **0 API calls**,
   redact before commit (Amendment H format).
2. Add `priority` + `flags` to `meta.json` via the onboarder, driven by the SQLite query in §4.
3. Mark the 22:45Z `repos/` layout `SUPERSEDED`; adopt attempt-keying, `startup_failure`, log-size floor.
4. Fix the remaining 9 `verify-certificate no` workflows one PR each, with the line number.
5. Regenerate the fleet prompt from `INDEX.json`; retire the hand-written one.
