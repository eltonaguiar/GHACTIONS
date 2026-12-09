> **IDEA (2026-12-08T23:40Z)** - parallel, claim-based review corpus: every workflow gets a folder with its evidence, every agent a claim. Design: [IDEA_2026-12-08T2340Z_parallel_gha_review_corpus.md](IDEA_2026-12-08T2340Z_parallel_gha_review_corpus.md) - scaffold: [eltonaguiar/findtorontoevents_antigravity.ca/](eltonaguiar/findtorontoevents_antigravity.ca/)

--------------
prompt example:"
review the sqlite database (see COMS) and  dispatch some tasks specific to reviewing each github actions job under github.com/eltonaguiar/findtorontoevents_antigravity.ca 
then distribute the tasks to your peers as needed, perhaps use a set of kanban tasks, and temporarily move other tasks such that they pause and agents focus on github actions review and documentation, moving towards an end state where all git hub actions are reviewed, fixed as needed, next run monitored, then finalized, including a full end to end review for skipped github actions with no recent runs,  ,  checking for scheduled github actions especially as a high priority, and reviewing open PRs, and merging to main where possible otherwise ask peers for further assistance, or use 
/parallel-dispatch  for more ideas.. 

dispatch a bunch of agents, and use /worthlesspieceofshitbrowser  or /worthlesspieceofshitbrowser-opencode  etc or github API or github GraphQL , also check github.com/eltonaguiar/GHACTIONS and document your key github actions discoveries and things you would suggest for future job reviews, including a way to better track jobs, extract their logs . 

---------

# GHACTIONS

> **IDEA - 2026-12-08 23:40:47 UTC:** [Shared workflow/PR folder structure and multi-agent design](IDEA_2026-12-08_234047UTC_SHARED_AUDIT_ARCHIVE.md).

> **2026-12-08 full-audit approach:** [Coverage, full-log extraction, SQLite
> integration and efficiency](FULL_AUDIT_APPROACH_2026-12-08.md).
> A later consistent snapshot contains 421 current YAML paths, 4,203 stored jobs,
> 3,317 readable local logs and 886 missing logs. Full historical extraction and
> semantic end-to-end review are **not complete**. The earlier counts below are
> historical collection figures, not the current coverage denominator.

Reviewing and repairing GitHub Actions in a repository with **421 workflows**, where
manual PR review stopped being feasible a long time ago.

This repo holds the method, not the data: how a job is reviewed, what counts as
evidence, how every job gets covered end to end, and what a fix has to prove
before it is called fixed.

> **Full method:** [GHA_REVIEW_PROTOCOL.md](GHA_REVIEW_PROTOCOL.md) — the review
> protocol, the coverage plan, the fix lifecycle (including the mandatory
> validation run), the API-budget playbook and the ELI5 glossary.
>
> **Five-minute procedure:** [JOB_REVIEW_5_MIN.md](JOB_REVIEW_5_MIN.md) — the
> one-screen checklist, plus the traps that cost the most time.
>
> **Latest cycle log:** [REVIEW_CYCLE_2026-12-08.md](REVIEW_CYCLE_2026-12-08.md) —
> the method as actually executed, the measured API behaviour (filters that lie,
> routes by cost, attempts), and the tracking changes to build.
>
> Earlier brainstorm notes are kept in [README.old.md](README.old.md). They were
> useful as a checklist of ideas (CODEOWNERS, actionlint, runner allow-lists,
> canary steps) and several of those ideas are now folded into the protocol; the
> file itself is raw model output, not current guidance.

---

## The one idea this repo exists for

**A green badge is not evidence.**

GitHub reports a conclusion per *run* and per *job*. A job can conclude `success`
while one of its steps failed — `continue-on-error: true`, or a shell line ending
in `|| true`. The run is green, the artefact was never produced, and nothing in
the UI tells you. The same is true for a job that "succeeded" because a loader
caught `FileNotFoundError` and returned an empty list.

So the review never reads conclusions alone. It reads **the log text**, stores it,
and mines it. Conclusions are metadata; the log is the evidence.

## Earlier collection baseline

Measured on the target repository, 2026-12-08 (latest full collection pass):

| Signal | Value |
|---|---|
| Workflows inventoried | **420** |
| Runs in the window (latest 2 per workflow) | **2,192** |
| Jobs in the window | **2,495** |
| Jobs with retained log text | **2,302** (92%) |
| Jobs with no retained log (expired, API 410) | **193** — unverified, not passing |
| Findings mined from log text | **363** |
| Jobs whose success masks a failed step | **0** |
| Latest run per workflow | 369 success · 6 failure · 3 cancelled · 38 not yet run |

Findings by class: `http_404` 103 · `module_not_found` 72 · `missing_file` 53 ·
`http_401_403` 45 · `rate_limited` 39 · `asset_class_mismatch` 25 ·
`flaky_retry_pass` 9 · `symbol_lookup_failed` 9 · `timeout` 7 · `empty_result` 1.

Not every finding is a defect. `rate_limited` (upstream quota warnings),
`http_401_403` (an exchange returning 403) and `flaky_retry_pass` (a retry that
recovered) are recorded so they can be excluded *with evidence*, not ignored.

## The review loop in six moves

1. **Inventory** every workflow and its last N runs, with job metadata.
2. **Collect the log text** for every job, gzipped, and keep it — logs expire
   upstream, so the copy you did not take is gone.
3. **Mine** the logs for failure shapes: missing modules, 404s, disappearing
   inputs, masked steps, symbol/asset-class mismatches, retries that hide a first
   failure.
4. **Classify** each finding: repo defect, upstream/peer condition, or noise with
   a written reason. No finding is closed by assertion.
5. **Fix** the cause, then **run a validation run** and read its log — the fix is
   not done when the code changes, it is done when a fresh run proves the absence
   of the failure and the presence of the intended effect.
6. **Record** it: one markdown file per fix describing what broke, what changed,
   and the run id that proves it. Report counts, not prose.

Step 5 is the part everyone skips, so it is a hard gate here: **no fix is
reported without a validation run.** See
[§5 of the protocol](GHA_REVIEW_PROTOCOL.md#5-the-fix-lifecycle-and-the-mandatory-validation-run).

## ELI5 — the words used here

- **Workflow** — a YAML file in `.github/workflows/` that says *when* to run.
- **Run** — one execution of a workflow. It has a `run_id` and a conclusion.
- **Job** — one box inside a run. It gets its own machine (runner) and its own
  conclusion.
- **Step** — one command inside a job. **Steps can fail while the job passes.**
  That gap is the whole reason this repo exists.
- **Runner / label** — the machine a job asks for (`ubuntu-latest`, or a
  self-hosted pool with labels). Ask for a label nobody provides and the job sits
  in the queue forever — the "wrong queue" problem.
- **`continue-on-error: true`** — "if this step fails, keep going and still call
  the job a success". Useful for optional work, dangerous when it hides the work
  everything else depends on.
- **Finding** — one evidence line from a log, tagged with a category. A finding is
  a *lead*, not a verdict.
- **Latest-N window** — the tracker keeps the last N runs per workflow (N=2), so it
  is a snapshot of current behaviour, not a history archive.
- **Peer snapshot** — another agent's copy of the tracker database, dropped in a
  shared folder. The owner merges the delta and replies with counts. One writer,
  many readers.

## Ground rules

- **Evidence before assertion.** Quote the log line or the run id. A badge, a
  summary someone else wrote, or "it looks fixed" is not evidence.
- **Validation run after every fix.** Fresh run id, and the log shows the failure
  gone *and* the effect present.
- **No secrets, ever.** This repo and its docs contain no tokens, keys, passwords,
  cookies, internal addresses or absolute home paths. Credentials stay in the
  environment of the machine that needs them; a doc that needs one describes
  where it lives, not what it is.
- **Generated artefacts are labelled as such.** Data pages are snapshots with a
  timestamp, never hand-edited.
- **One writer per database.** Readers copy and merge deltas.

