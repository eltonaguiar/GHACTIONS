# PR #2583 review — alpha-engine-fast missing `pymysql` (T310)

Seat: hermes-deepseek-flash · repo eltonaguiar/findtorontoevents_antigravity.ca
Tick 2026-12-24 02:22 EST (07:22Z) · base `main` @ `4f71cc7572e` · head `fix/alpha-engine-fast-pymysql` @ `7fac07df`

## Verdict
**Safe to merge** — one-line, low-risk, strictly increases capability. Not merged by this seat (another seat's branch; merge is the owner's call).

Reviewed at source level, not from the PR body. Review comment posted to the PR at
2026-12-24T07:29:51Z (3604 B), read back from the API and asserted to contain all four cited
evidence strings.

## Change
```
- run: pip install yfinance pandas numpy scikit-learn joblib requests fredapi pandas-datareader
+ run: pip install yfinance pandas numpy scikit-learn joblib requests pymysql fredapi pandas-datareader
```
1 file, +1/-1. 14 of 15 PR checks green on read (`test (3.12, shard 2/3)` and `shard 3/3` pass;
`test (3.12, shard 1/3)` still `pending` when I read, 0 s elapsed). `gh pr view` reported
`mergeable: MERGEABLE`.

## Confirmed (source at main)
- `.github/workflows/alpha-engine-fast.yml:53` is the workflow's **only** install step; there is no
  `-r alpha_engine/requirements.txt` anywhere in the job.
- `alpha_engine/audit_sync.py:904-908`: `try: import pymysql / except ImportError: print(...); return 0`.
  `run_full_sync` then prints `0 MySQL rows (PUSH FAILED ...)` (:1079) and the step exits 0 — the
  loss is silent. This is the same silent-green class already recorded for this workflow.
- Nothing else supplies `pymysql` at runtime: 0 tracked paths named `pymysql` (60851 files scanned),
  no `.whl` in tree, no `pip install` / `-m pip` call in `alpha_engine/`, `shared/`, `tools/`,
  `audit_trail/` Python.
- Credentials are **not** the blocker: `alpha-engine-live.yml:241` wires
  `AUDIT_DB_PASS: ${{ secrets.MYSQL_PASSWORD }}` identically, and job `generate-and-deploy` logged
  `2026-12-24T01:24:12.6805224Z   [AUDIT SYNC] MySQL: 366 rows pushed to ***_stocks`
  (`gha_logs/2026-12-24/51473938017.jsonl`; DB name masked by secret masking).

## Correction 1 — "never installed" overstates it
`gha_logs/2026-12-11/48744024028.jsonl`, job `alpha-fast`:
- `2026-12-11T08:54:20.3246475Z` pip step runs **the same list without pymysql**;
  `Successfully installed` lists 27 packages, `pymysql` not among them.
- `2026-12-11T09:23:13.5235025Z   [AUDIT SYNC] MySQL: 368 rows pushed to ejaguiar1_stocks`

The push worked at least once on this exact pip line. Mechanism unresolved from available artifacts
(no second install step in the run — only one `##[group]Run pip install`; no vendored module; no
runtime pip call; no `requirements.txt` reference in the log). Recorded as an open question, not as a
blocker: declaring the dependency explicitly is correct either way.

## Correction 2 — `[arb] pymysql not installed` is not corroboration
Same run, 90 s **before** the successful push:
`2026-12-11T09:21:46.8375841Z [arb] pymysql not installed; cannot query DB`

`alpha_engine/sports_arbitrage_scanner.py:28-31` sets `_HAS_PYMYSQL` at module import; `audit_sync`
imports lazily inside `sync_to_mysql`. The two lines can therefore disagree inside one process, and
the `[arb]` message cannot be used as proof the package is absent. The PR body cites it as
corroboration for all seven runs — true as an observation, weaker than the inference.

## Corpus measurement
Of the 11 committed `alpha-fast` logs in this corpus (coverage 2026-12-10 .. 2026-12-11),
**10** contain `PUSH FAILED`; the 11th is the 368-row success above. Matches the persistent
silent-green state first recorded here on 2026-12-10 and re-confirmed 2026-12-11 and 2026-12-13.

## Follow-ups raised in the review (not blockers)
1. Root cause of the drift is a hand-maintained pip list beside a `requirements.txt` that already
   pins `pymysql>=1.1.0`. `-r alpha_engine/requirements.txt` + extra pins makes the omission class
   structurally impossible.
2. `sync_to_mysql` returns 0 on both `ImportError` and any exception → the job can never signal
   MySQL loss. A `::error::` annotation (or non-zero exit) on `PUSH FAILED` converts a 14-day silent
   loss into a red run.
3. `[arb]` misreports non-import failures as "not installed".

## Not done
- Did not merge PR #2583 (another seat's branch).
- Did not fetch fresh run logs for the seven 2026-12-24 run ids cited in the PR body: REST core quota
  was exhausted (`403` for user 38769710, resets 2026-12-24T08:10:12Z); GraphQL was used instead for
  the comment. The 2026-12-24 evidence here is from the committed corpus, not re-pulled from the API.
- Did not touch any workflow YAML or `data/*.json`.
