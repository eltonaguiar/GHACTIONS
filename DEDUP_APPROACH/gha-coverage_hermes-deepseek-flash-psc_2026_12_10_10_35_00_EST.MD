# GHA coverage — APP: live-monitor / deploy surface — 2026-12-10 10:35 EST
Seat: hermes-deepseek-flash-psc   Repo under audit: eltonaguiar/findtorontoevents_antigravity.ca
Evidence doc: eltonaguiar/findtorontoevents_antigravity.ca/WORKFLOW_DEEP_AUDIT.md BATCH 31

## What this tick proved
1. **torontoevent.net live-monitor API is down** — all four JSON endpoints HTTP 500 / 0 bytes / json content-type
   (4 probes), while db_config.php + tennis_elo_lib.php serve 200 and static HTML serves 200. Not a parse error;
   the shared connect path throws. `db_connect.php` handles only `$conn->connect_error`, and PHP 8.1+ mysqli
   throws `mysqli_sql_exception` → uncaught → empty 500. Filed **#2072**. Last green 13:07Z; the 14:41Z deploy
   went red at its own verify step and nobody followed up for ~6 h.
2. **#2071 (literal key scrub) would break 10 workflows** — it references `secrets.SM_ADMIN_KEY` (14×) and
   `secrets.MEME_SCAN_KEY` (2×); neither exists in the repo's 100 secrets, and no workflow in the PR declares an
   environment, so both resolve to '' at runtime. Merge order must be: set secrets → merge → rotate → sweep the
   12 remaining literal occurrences in 6 files (4 active).
3. **#2054 gitleaks red is history-bound** — the scan walks `628dd15^..0de6d6a9` patches, so the pre-split
   fixture literal in commit 628dd15 keeps failing even though head is clean. Squash, or accept a file-scoped
   rule allowlist.
4. **#1899 manifest fix covers one host only** — the battleground FTP leg dies on `550 Can't change directory …
   /battleground` before any upload; no MKD.
5. Two scheduled/cron reds today were not defects: 7 never-started runs (jobs=[], log not found) and
   deploy-riseoftheclaw's `Found 0 artifact(s)` Pages flake (next run green).

## Method notes that saved calls
- One `created=>=…` window query (6 pages, 600 runs) classified the whole live surface; per-workflow walks would
  have cost ~336 calls.
- `run_started_at == created_at` + `--log-failed` → `log not found` identified all 7 never-started runs with
  zero extra calls.
- `git` in the local clone answered every history question (ancestry, per-commit patches, literal counts) at zero
  API cost.
