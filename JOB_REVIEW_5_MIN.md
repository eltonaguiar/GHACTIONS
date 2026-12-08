# Review one workflow job in five minutes

One screen. Work top to bottom; stop as soon as a row is unanswerable — an
unanswerable row *is* the finding.

| # | Minute | Do | Evidence it must produce |
|---|---|---|---|
| 1 | 0:00 | **Identify.** `workflow path` · `run_id` · `run_attempt` · `job_id`. Three of those, not one. | a row you can paste into a report |
| 2 | 0:15 | **Confirm it ever ran.** If the newest run is `startup_failure` (0 jobs, `/logs` → 404) the workflow file is broken; skip to *fix the YAML*. | `conclusion`, and `jobs.total_count` |
| 3 | 0:30 | **Read the step, not the run.** `gh api repos/$REPO/actions/runs/$RUN_ID/jobs --jq '.jobs[]|{name,conclusion,failed:[.steps[]?|select(.conclusion=="failure")|.name]}'` | the failing **step name** |
| 4 | 1:00 | **Do the conclusions disagree?** job `success` + step `failure` = masked work (`continue-on-error`, `|| true`). job `failure` + every step `success` = a runner/infra abort, not a test failure. | one sentence naming which shape |
| 5 | 1:30 | **Fetch the archive once.** `gh api repos/$REPO/actions/runs/$RUN_ID/logs > run.zip` (1 call; use `/attempts/{n}/logs` if `run_attempt` > latest). | `unzip -l` showing one `0_*.txt` per job |
| 6 | 2:15 | **Count failures before reading prose.** `grep -c '##\[error\]' run_logs/*.txt`. Zero `##[error]` in a red run means the failure is in a step's exit code, not in a printed exception. | an integer |
| 7 | 2:45 | **Read ±15 lines around the failing step's log**, not the whole file. Name the first line that is *wrong*, quote it. | the quoted line |
| 8 | 3:30 | **Classify** (exactly one): repo defect · upstream/peer condition · environment/checkout shape · noise. A finding is a lead; only a repo defect gets a fix. | class + reason |
| 9 | 4:00 | **Check the denominator.** If the workflow claims to gate something, does the log print *how many* things it looked at (`actionlint OK on 421 files`)? No denominator ⇒ green is not evidence. | count or "no denominator — gap" |
| 10 | 4:30 | **Write the record**: workflow, run id, failing step, cause, class, and — if fixed — the **verification run id and the log line that proves the effect**. | one row; fix without a verification run is not done |

## Traps that cost the most time

- **`conclusion=` is not a filter.** `/actions/runs?conclusion=failure` returns
  the unfiltered count. Filter client-side, or query the workflow.
- **A filtered list is a sample.** `?status=` truncates at 1,000 items while
  `total_count` advertises more. Never census from a list.
- **`statusCheckRollup: null` is not "0 checks".** Null = no checks attached;
  `[]` = checked and none; error = unknown. Never render unknown as a number.
- **A rerun is a new attempt, not a new run.** Default endpoints serve the newest
  attempt only.
- **Deploy "OK" is the runner talking about itself.** Confirm one artefact from
  outside by byte size.
- **Logs expire.** If the archive is gone, the job is *unverified* — write that,
  do not inherit `success`.

Full method and this cycle's measurements:
[GHA_REVIEW_PROTOCOL.md](GHA_REVIEW_PROTOCOL.md) ·
[REVIEW_CYCLE_2026-12-08.md](REVIEW_CYCLE_2026-12-08.md)
