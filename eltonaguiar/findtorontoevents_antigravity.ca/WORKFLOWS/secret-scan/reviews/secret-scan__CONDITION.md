# Review stub — secret-scan.yml (CONDITION)

- **Repo / path:** `.github/workflows/secret-scan.yml`
- **Trigger:** pull_request(main), schedule `41 4 * * *` (daily), workflow_dispatch
- **Run volume:** 677 runs, 2.4 min avg, 1,627 min total
- **CONDITION signature:** `timeout: 122`, `rate_limited: 42`

## Latest-run evidence
| Run # | Run ID | Created (UTC) | Event | Status | Conclusion |
|---|---|---|---|---|
| 2266 | 48169719098 | 2026-12-08 21:50 | schedule | in_progress | (null at snapshot) |
| 2265 | 48168900004 | 2026-12-08 21:46 | schedule | in_progress | (null at snapshot) |
| 2264 | 48168762541 | 2026-12-08 21:45 | schedule | completed | success |
| 2263 | 48168590341 | 2026-12-08 21:44 | schedule | completed | success |

Most recent completed snapshot runs green.

## YAML facts
- **High volume context:** fires on every PR to main in addition to daily cron — this inflates the denominator (677 runs) and the absolute timeout count.
- **concurrency:** group `${{ github.workflow }}-${{ github.ref }}`, `cancel-in-progress: true` (storm-commit repo).
- **Two jobs:** `pr-secret-scan` (PR only) and `scheduled-secret-scan` (tree + recent 30 commits), both `timeout-minutes: 20`, `ubuntu-latest`.
- **Checkout:** `fetch-depth: 0`, `filter: blob:none` (partial clone to avoid ~19 GiB packfiles).
- **External API:** `gh api repos/gitleaks/gitleaks/releases/latest` (via `GH_TOKEN`=GITHUB_TOKEN) to resolve the gitleaks version at runtime, then `curl -sSLf` two release assets. **No retry**; a release-API hiccup fails the step.
- **Scan:** `gitleaks dir` (HEAD, `--exit-code 0`) + `gitleaks git --log-opts="-n 30 --no-merges"`.

## Classification: **HARDEN**
`timeout: 122` (~18% of runs) and `rate_limited: 42` (~6%) are material. The dominant cost driver is the huge-repo checkout/scan on hosted runners (history: removal of push trigger because `fetch-depth:0` took 10–18 min and blew a 10-min timeout on every bot push). The runtime `gh api releases/latest` call is an unnecessary live dependency that can 401/secondary-rate-limit under load, and the partial clone of a ~3.7 GiB repo remains the likely timeout source.

## Recommended hardening
- Pin the gitleaks binary/version (or cache it) instead of resolving `releases/latest` at runtime — removes a live API dependency and the rate-limit/401 exposure.
- Add retry-with-backoff on the release-API + `curl` downloads.
- Reduce checkout cost further if practical (e.g., shallow `--depth` on the scheduled job's commit scan, or restrict `--log-opts` window) to shrink the 20-min timeout pressure.
- Keep `cancel-in-progress: true` (correct for a PR-gated scanner).

## Evidence notes
- Live log confirmation blocked by invalid `gh` token (HTTP 401). Classification from cached 2026-12-08 run snapshots + YAML.
- High absolute timeout count + runtime API dependency → HARDEN.
