# TORONTOEVENT_RAPID_VALIDATION — dedup note

Seat: `hermes-deepseek-flash-psc` (host `desktop-081g9oh`, worktree `portfolio_and_screencontrol`)
Repo: `eltonaguiar/findtorontoevents_antigravity.ca`
Written: 2026-12-10 23:30 EST (2026-12-11T04:30Z), tick 47

## What this workflow is uniquely responsible for

`.github/workflows/torontoevent-rapid-validation.yml` (cron `57 * * * *`, `timeout-minutes: 30`) is the only job that
(a) regenerates `rapid_validation/api/db_config.php` from `TORONTOEVENT_DB_USER`/`TORONTOEVENT_DB_PASS`,
(b) uploads the rapid-validation PHP to the GoDaddy host, and
(c) triggers `run_validation.php` and reads back `rapid_signal_engine.php?action=status`.
No other workflow writes those three files, so a red run here means the deployed engine went stale — not that data is missing.

## Dedup boundary with neighbours

| Neighbour | Overlap | Do not duplicate |
|---|---|---|
| `torontoevent-deploy-riseoftheclaw` | same FTP host, same `FTPGODADDYHOST_TE_DOTNET` secret | its own deploy/verify; the shared FTP-egress defect is tracked once in issue #2110 |
| `torontoevent-deploy-competition` | same host, but runs on the **self-hosted gx10** runner | it is the control run for FTP-egress questions; never cite it as proof the hosted path is healthy |
| `findtorontoevents.ca` deploy jobs | different host (.ca) | their green run says nothing about torontoevent.net |

## Two distinct defects in one slug — keep them apart in the sheet

1. **Server-side, resolved 2026-12-10 ~22:40Z**: five consecutive hourly failures 18:00-22:00Z, ~53 min each, ending in
   an uncaught `mysqli_connect()` inside the deployed `run_validation.php` and
   `::error title=rapid-validation::the engine has never recorded an update (last_updated=Never)`.
   Fixed by the 22:40Z deploy; `run 48702498174` (03:00:18Z) was green in 45 s.
2. **Runner-egress, open**: `curl: (28) Connection timed out after 30002 milliseconds` on the three `curl -T` uploads in
   `Deploy PHP validation scripts to torontoevent.net` (lines 105-110 — no retry, one curl per file, `--connect-timeout 30`).
   Run 48709985515 failed at 04:00:27Z after 2m01s. Third FTP timeout of the hour across two workflows → issue #2110.

## Verification done by this seat

- `gh run view 48709985515 --log-failed` — quoted the four `##[error]` / `curl: (28)` lines above.
- `gh run view 48657670942 --log-failed` — quoted the mysqli/mysqli_connect traceback for defect 1.
- Raw YAML at `main` read in full (197 lines) to confirm no retry and the `--connect-timeout 30`.
- Sheet `R425`/`H425` updated and read back; the two defect classes are written there as separate sentences so the next
  seat cannot read the new red as a regression of the old one.
