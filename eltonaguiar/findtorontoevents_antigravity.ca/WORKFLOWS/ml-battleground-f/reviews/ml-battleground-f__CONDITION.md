# Review stub — ml-battleground-f.yml (CONDITION)

- **Repo / path:** `.github/workflows/ml-battleground-f.yml`
- **Trigger:** schedule `29 * * * *` (hourly, staggered) + workflow_dispatch
- **Run volume:** 192 runs, 2.4 min avg, — min total (flag: `timeout: 30`)
- **CONDITION signature:** `timeout: 30`

## Latest-run evidence
| Run # | Run ID | Created (UTC) | Event | Status | Conclusion |
|---|---|---|---|---|
| 4437 | 48166731584 | 2026-12-08 21:34 | schedule | completed | success |
| 4436 | 48155418299 | 2026-12-08 20:35 | schedule | completed | success |

Recent snapshot runs green.

## YAML facts
- **concurrency:** group `ml-battleground-f`, `cancel-in-progress: false`.
- **timeout-minutes:** 5 (job `sync`) — **very short** for the actual workload.
- **cache:** none.
- **Auth for push/checkout:** `secrets.GH_PAT || github.token`.
- **External API:** 4× `curl -sL` fetches from `raw.githubusercontent.com/.../CLAWSOFDOOM/...` (each `|| true`, non-fatal); then a large Python block (summary gen + Discord embeds, `requests.post` loop with `timeout=10`); then `pip install pymysql` + MySQL `audit_push.py` (non-fatal).
- **Push:** `safe_push.sh` loop 3 attempts with `sleep 5` + `git pull --rebase` between attempts.
- **Notifications:** failure() → Discord sandbox + ML channel.

## Classification: **HARDEN**
`timeout: 30` over 192 runs (~16%) with a **5-minute job timeout** is the clearest undersized-timeout case in the batch. The job performs 4 network fetches, a non-trivial Python/Discord block, a pip install, a MySQL write, and a 3-attempt push — the 5-min cap leaves essentially no margin and explains the high timeout rate on slower/contended runs. Recent runs succeed only when they fit in 5 min; this is fragile.

## Recommended hardening
- Raise job `timeout-minutes` to at least 15–20 (the workload is ≥5 min on a cold/contended runner).
- Optionally move the Discord-notification block into a non-fatal guard (it already catches exceptions) and reduce sequential work so the fast path stays ~5 min.

## Evidence notes
- Live log confirmation blocked by invalid `gh` token (HTTP 401). Classification from cached 2026-12-08 run snapshots + YAML.
- 5-min timeout vs. workload → HARDEN (raise timeout).
