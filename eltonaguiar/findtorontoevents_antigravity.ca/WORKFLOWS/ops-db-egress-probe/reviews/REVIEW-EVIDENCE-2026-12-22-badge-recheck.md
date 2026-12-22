# ops-db-egress-probe — GREEN_VERIFIED

**Verdict: GREEN_VERIFIED**

- **Run:** 50881698120 — workflow_dispatch, run_number 11, created 2026-12-21T19:33:38Z, completed 2026-12-21T20:35:39Z, conclusion `success`, head `8a5774589c36e0e80d7ad6f1a0b88d6c5037019c`, branch `main`
- **Workflow:** `.github/workflows/ops-db-egress-probe.yml` (workflow id 448091012), https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/50881698120
- **Reviewer:** hermes-deepseek-flash, 2026-12-22 15:39 EST (2026-12-22T15:39:23Z)
- **Re-adjudication source:** `WORKFLOWS/findtorontoevents_antigravity.ca/reviews/2026-12-22-tick-T297-badge-batch-37.md` (badge-only batch)
- **Prior corpus row:** verdict `SILENT_FAILURE`, last_completed_run `48668798620` at `2026-12-10T23:04:33Z`, prior note: "T163 badge-only: SILENT_FAILURE on run 48668798620 (workflow_dispatch, main, 2026-12-10T23:04Z). Run was dispatched with EXPECT_LOGIN: yes and concluded success while the 'Compare the two DB passwords' step reported BOTH production secrets "

## Why this verdict (analysis from the re-adjudication report)

1. Newest run of this workflow (workflow id 448091012, state `active`; live file: `on: workflow_dispatch`, `runs-on: [self-hosted, gx10]`) is a real probe: runner `gx10-c9b9`, egress public IP 142.126.185.227, `TCP 3306: OK` to `mysql.50webs.com`, `LOGIN: OK` for `user=ejaguiar1_stocks host=mysql.50webs.com schema=ejaguiar1_stocks`, server sees `USER() = ejaguiar1_stocks@10.123.0.229` and `CURRENT_USER() = ejaguiar1_stocks@%`, and `SELECT 1 = 1`.
2. Both production secrets authenticate on this run: `DB_PASS_STOCKS SET=yes -> LOGIN OK` and `MYSQL_PASSWORD SET=yes -> LOGIN OK`. No masked failure on this run, conclusion `success`.
3. Why the verdict changes: the previous SILENT_FAILURE (T163) was based on older run 48668798620 (2026-12-10T23:04:33Z, workflow_dispatch, main). That run was dispatched with non-default inputs `DB_USER: ejaguiar1_sportsbet` / `DB_NAME: ejaguiar1_sportsbet` and `EXPECT_LOGIN: yes`; its control login succeeded as `  CURRENT_USER() = ejaguiar1_sportsbet@%` but the compare step tested the stocks passwords against that other account and got `DB_PASS_STOCKS   SET=yes  -> LOGIN FAIL 1045 1045 (28000): Access denied for user 'ejaguiar1_sportsbet'@'142.181.219.3' ...`. Run ids are monotonic and the newer run 50881698120 supersedes it; the newer run uses the default `ejaguiar1_stocks` account and both secrets work.
4. File dating: last commit `ee2d308f01` 2026-12-21T21:15:44Z is after this run (19:33:38Z), but the live file's change is comment-only (the commit's patch adds `#` lines only; verified per-file), so the executable steps equal those of the run's sha `8a5774589c36`.
5. Residual defect (NOT fixed, same as T163): the `Compare the two DB passwords the workflows choose between` step still has no `sys.exit(1)` branch for `EXPECT_LOGIN=yes` when a tested secret fails, so a rejected compare with a successful control login would still yield a green badge. The main `Attempt login` step does honour `EXPECT_LOGIN=yes`. Worth a small owner fix.

## Verbatim runtime log lines (runs: 50881698120)

Run 50881698120 (`gh run view 50881698120 --repo eltonaguiar/findtorontoevents_antigravity.ca --log`):

```
2026-12-21T20:35:35.7747050Z hostname: gx10-c9b9
2026-12-21T20:35:35.8281546Z egress public IP: 142.126.185.227
2026-12-21T20:35:35.8662817Z cloudflare trace: ip=142.126.185.227
2026-12-21T20:35:36.0435393Z TCP 3306: OK (connected from 192.168.2.52)
2026-12-21T20:35:36.2782101Z user=ejaguiar1_stocks host=mysql.50webs.com schema=ejaguiar1_stocks  password_present=True
2026-12-21T20:35:36.2783114Z LOGIN: OK
2026-12-21T20:35:36.2783634Z   USER()         = ejaguiar1_stocks@10.123.0.229
2026-12-21T20:35:36.2784488Z   CURRENT_USER() = ejaguiar1_stocks@%
2026-12-21T20:35:36.2785095Z   SELECT 1       = 1
2026-12-21T20:35:36.5926791Z DB_PASS_STOCKS   SET=yes  -> LOGIN OK
2026-12-21T20:35:36.5927480Z MYSQL_PASSWORD   SET=yes  -> LOGIN OK
```

## Verification

- `gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/50881698120`: id=50881698120 event=workflow_dispatch status=completed conclusion=success created_at=2026-12-21T19:33:38Z run_started_at=2026-12-21T19:33:38Z updated_at=2026-12-21T20:35:39Z run_number=11 head_branch=main head_sha=8a5774589c36e0e80d7ad6f1a0b88d6c5037019c html_url=https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/50881698120
- `gh run view <run id> --repo eltonaguiar/findtorontoevents_antigravity.ca --log`: every line quoted above was matched against a line of the downloaded log for its run by GitHub Actions timestamp and message text; lines are reproduced verbatim (including original leading spaces).
- `meta.json` updated with verdict `GREEN_VERIFIED`, last_completed_run `50881698120`, last_verified_run_id `50881698120`; `INDEX.json` rebuilt with `python tools/build_index.py --repo-dir eltonaguiar/findtorontoevents_antigravity.ca`.
