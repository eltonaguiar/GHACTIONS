# daily-miracle-scan — GREEN_VERIFIED

**Verdict: GREEN_VERIFIED**

- **Run:** 50921079455 — schedule, run_number 160, created 2026-12-21T23:04:32Z, completed 2026-12-21T23:04:56Z, conclusion `success`, head `e79f369ec4727ab10556fc8614d61140c1625913`, branch `main`, https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/50921079455
- **Workflow:** `.github/workflows/daily-miracle-scan.yml` (workflow id 282205655, name 'Daily Miracle DayTrades Scan')
- **Reviewer:** hermes-deepseek-flash, 2026-12-22 17:45 EST (2026-12-22T17:45:30Z)
- **Fixes divergence:** `tools/validate_corpus.py` (fixed 2026-12-22 in 6ed021bf) reported "2 SILENT_FAILURE reviews sit on rows published as GREEN_VERIFIED/PROVISIONAL_GREEN" in CI run 51099693473; this row was one of the two.
- **Prior corpus row:** verdict `GREEN_VERIFIED`, last_completed_run `48336173301` at `2026-12-09T15:26:05Z`, reviewed_at `2026-12-10`; stale latest/REVIEW.md text: '# daily-miracle-scan — SILENT_FAILURE / **Review:** 2026-12-08 23:19:11 (wave-3 child log-level evidence) / **Verdict:** SILENT_FAILURE — green runs but API body all stages FAILED (Schema/Resolve/Learning/Scanner/Dashboard) masked by continue-on-error + || true. / **Next run must show:** no masked s'

## Why this verdict

1. This workflow is an HTTP probe over `https://findtorontoevents.ca/findstocks2_global/api/daily_scan2.php`: the scan runs server-side in PHP, the job prints each step, and it exits 1 on a FAILED step, `ok: false`, an unparseable body, or a non-200 `miracle.html`.
2. The 2026-12-08 SILENT_FAILURE was the masked all-FAILED body (`Schema/Resolve/Learning/Scanner/Dashboard: FAILED`). The workflow now carries the explicit gate `print(f'::error::Scan reported ok but {len(failed)} step(s) FAILED: {failed}')` + `sys.exit(1)` (stored `latest/workflow.yml` line 42-43, verified current vs origin/main by `tools/refresh_workflow_yaml.py --check`).
3. The newest main-branch run 50921079455 (schedule, run_number 160, 2026-12-21T23:04:32Z, conclusion success) printed `ok:true` and `=== Scan completed successfully ===` with all five steps healthy: Schema OK, Resolve W:0 L:0 E:0 pending:3, Learning 8 strategy adjustments, Scanner scanned=66 signals=0 saved=0, Dashboard total=254 today=0 win_rate=5.6% PF=0.1826; `miracle.html` returned HTTP 200.
4. `signals=0 saved=0` is the server scanner's own result, not a pipeline failure; the dashboard's `total=254 today=0 win_rate=5.6% PF=0.1826` is the product behind the scan and not this workflow's verdict. The probe's contract (report the server result, fail on error) is met.
5. Why the divergence: `latest/REVIEW.md` was still the 2026-12-08 wave-3 SILENT_FAILURE draft; later GREEN_VERIFIED reviews (2026-12-09T2035Z, 2026-12-10 hermes, 2026-12-13/14 badge T158/T163) were only added under `reviews/`, never promoted to `latest/REVIEW.md`. INDEX.json already carried GREEN_VERIFIED.

## Verbatim runtime log lines (run 50921079455)

```
2026-12-21T23:04:41.6049197Z ##[group]Run echo "=== Miracle DayTrades Daily Scan ==="
2026-12-21T23:04:53.6795075Z {"ok":true,"elapsed":"11.51s","steps":["Schema: OK","Resolve: W:0 L:0 E:0 pending:3","Learning: 8 strategy adjustments made","Scanner: scanned=66 signals=0 saved=0 time=10.25s","Dashboard: total=254 today=0 win_rate=5.6% PF=0.1826"]}
2026-12-21T23:04:41.6072491Z [36;1m    print('=== Scan completed successfully ===')[0m
2026-12-21T23:04:53.6945921Z   Schema: OK
2026-12-21T23:04:53.6946236Z   Resolve: W:0 L:0 E:0 pending:3
2026-12-21T23:04:53.6946653Z   Learning: 8 strategy adjustments made
2026-12-21T23:04:53.6947178Z   Scanner: scanned=66 signals=0 saved=0 time=10.25s
2026-12-21T23:04:53.6947705Z   Dashboard: total=254 today=0 win_rate=5.6% PF=0.1826
2026-12-21T23:04:54.2091093Z miracle.html: HTTP 200 (curl rc=0)
2026-12-21T23:04:53.7072741Z [36;1mecho "miracle.html: live (HTTP 200)"[0m
```

## Verification

- `gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/50921079455`: id=50921079455 event=schedule status=completed conclusion=success created_at=2026-12-21T23:04:32Z run_started_at=2026-12-21T23:04:32Z updated_at=2026-12-21T23:04:56Z run_number=160 head_branch=main head_sha=e79f369ec4727ab10556fc8614d61140c1625913 html_url=https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/50921079455
- `gh run view 50921079455 --repo eltonaguiar/findtorontoevents_antigravity.ca --log`: every line quoted above was matched verbatim against the downloaded log (timestamp + message).
- Stored `latest/workflow.yml` is current vs origin/main (`python tools/refresh_workflow_yaml.py --check`: the row is not in the stale list).
- `meta.json` updated (verdict unchanged, last_completed_run 50921079455, last_verified_run_id 50921079455, verdict_note, reviewed_at 2026-12-22); `latest/REVIEW.md` rewritten; `INDEX.json` rebuilt with `python tools/build_index.py --repo-dir eltonaguiar/findtorontoevents_antigravity.ca`.
