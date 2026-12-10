# All 7 RED verdicts re-checked against the live API: 6 were stale, 1 was a zero-job run

The page listed 7 RED workflows. Re-read against `GET /actions/workflows/{file}/runs?per_page=3` at 2026-12-10T01:15Z, only
one of them describes current behaviour.

| workflow | verdict was | latest runs (UTC) | now |
|---|---|---|---|
| `crypto-intraday-sim` | RED | 00:40 success · 23:41 success · 23:15 success | **PROVISIONAL_GREEN** |
| `deploy-php-snapshot` | RED | 22:03 success · 14:59 failure · 14:58 success | **PROVISIONAL_GREEN** |
| `hc-parity` | RED | 23:27 success · 10:45 failure · 09:57 success | **PROVISIONAL_GREEN** |
| `ml-battleground-retrain` | RED | 13:07 success · 10:46 failure · 09:28 success | **PROVISIONAL_GREEN** |
| `obi-snapshot` | RED | 01:00 success · 23:42 success · 22:41 success | **PROVISIONAL_GREEN** |
| `torontoevent-deploy-riseoftheclaw` | RED | 00:49 success · 23:52 success · 23:23 success | **PROVISIONAL_GREEN** |
| `sign-coherence-gate` | RED | 10:46 **failure (0 jobs)** · 08:57 **failure (0 jobs)** · 04:43 success | **GREEN_VERIFIED** |

Each correction carries the run id that justifies it and the warning that the recovery was **not** reviewed - a later
success is evidence that the workflow runs, not that the defect is fixed. That is why six became PROVISIONAL_GREEN
("last run concluded success; not a review") rather than GREEN_VERIFIED.

Two of the six have no failure in their sampled window at all (all three latest runs succeeded), so their RED was already
stale when it was written; the note says so instead of citing a run that no longer exists.

## The one that was real: `sign-coherence-gate`, a third zero-job instance

Both failures returned **`total_count: 0` jobs**. The cause is in the file itself, not the job:

```
$ git show 73ce5df93d:.github/workflows/sign-coherence-gate.yml
...
  line 48: <<<<<<< HEAD
  line 49: <<<<<<< HEAD
  line 51: =======
  line 53: >>>>>>> 2ee496ca9b7dd054473e203a6ca2376cfbab3f2f
  line 54: =======
  line 56: >>>>>>> origin/main
  line 63: <<<<<<< HEAD
  ...
  line 71: >>>>>>> origin/main
```

Nested conflict markers - two `<<<<<<< HEAD` in a row, then two closers - at both `73ce5df9` and `ce4e7c97`, 6,567 bytes
each. `yaml.safe_load` fails at line 49. GitHub created the run, parsed nothing, executed nothing.

Main now carries 6,201 bytes and parses. Validated by dispatch, **run `48447745569`, conclusion success**, with the side
effect the workflow exists to produce:

```
Found 0 sign-flips
Full report written to reports/sign_coherence_2026-12-10.json
##[notice]scan exit 0 — 0=clean, 1=flips found; both feed the gate decision
[main 305c42dd] audit: sign-coherence nightly snapshot [skip ci]
```

Note the shape: it succeeded on **schedule** (04:43) and failed only on **push** - the broken file reached main during a
push window and every push-triggered run in that window produced zero jobs.

## The class, with its third instance now

| instance | workflow | symptom | source commit |
|---|---|---|---|
| 1 | `money-ready-registry-gate` | 2 runs, 0 jobs | nested markers, repaired 2026-12-09 |
| 2 | `master-picks-health` | "GitHub refused to start any job" | duplicate `PYTHONPATH` key, recorded in the file's own comment |
| 3 | `sign-coherence-gate` | 2 runs, 0 jobs | nested markers at `73ce5df9` / `ce4e7c97`, repaired before 01:20Z |

All three came through the same route: a merge step wrote markers or a duplicate key into `.github/workflows/`, GitHub
silently declined to run the file, and no log-based method could see it because **a run with no jobs has no logs**.
`tools/check_workflow_runnability.py` names zero-job runs from stored snapshots; these two were live and not yet in a
snapshot, which is the remaining gap - the check needs to run against the API, not only the corpus.
