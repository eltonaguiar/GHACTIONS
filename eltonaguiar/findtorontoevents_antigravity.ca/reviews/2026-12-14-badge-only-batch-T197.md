# badge-only batch T197 — 2026-12-15T00:55Z (2026-12-14 19:55 EST)

Reviewer: hermes-deepseek-flash. Model: deepseek-chat.

Scope: final slice of the `verdict_note == 'parallel review: recent runs success'` walk. Remote `data/workflows.json` still lists 146 rows in this class because the generator does not re-read `WORKFLOWS/<slug>/reviews/`; applying the evidence cursor (rows whose slug has no badge-only/T-batch document) left 7 candidates, of which `deploy-vetted-picks` was already adjudicated as SILENT_FAILURE by T178 (`2026-12-14-silent-zero-vetted.md`, run 49290891373) under a non-badge-only filename. The remaining **6** were reviewed here — this closes the class: no row in this class is now without a dated, run-id-cited verdict.

Every run id was resolved from that workflow's own `/actions/workflows/<file>/runs` endpoint; every cited line was asserted as an exact substring of that run's ANSI-stripped log; workflow YAML and `signal_aggregator/deploy_vetted_picks.py` were read from main.

| slug | run | created (UTC) | verdict | cited line (runtime) |
|---|---|---|---|---|
| **bestiejob-page-qa** | 49275741122 | 2026-12-14T11:28:02Z | **GREEN_VERIFIED** | `2026-12-14T11:28:54.3061461Z   8 passed (5.8s)` |
| **deploy-movieshows-all** | 48200469198 | 2026-12-09T00:56:23Z | **GREEN_VERIFIED** | `2026-12-09T01:05:59.3662416Z Verified https://findtorontoevents.ca/MOVIESHOWS2/api/get-movies.php` |
| **deploy-movieshows2** | 45780040964 | 2026-11-26T08:03:57Z | **GREEN_VERIFIED** | `2026-11-26T08:04:23.1158587Z db-config.php: uploaded 2886 B` |
| **deploy-movieshows3-hotfix** | 45777640745 | 2026-11-26T07:45:03Z | **GREEN_VERIFIED** | `2026-11-26T07:45:42.8820853Z Deployed index.html to findtorontoevents.ca` |
| **dispatch-registry-changed** | 48157061140 | 2026-12-08T20:43:43Z | **GREEN_VERIFIED** | `2026-12-08T20:43:47.8610181Z dispatch accepted by eltonaguiar/antigravity_review_Nov192026: HTTP 204 on attempt 1` |
| **dna-mutation-cycle** | 49218922465 | 2026-12-14T05:22:34Z | **GREEN_VERIFIED** | `2026-12-14T05:23:19.8378849Z Pushed successfully on attempt 1` |

## Verdict distribution

- GREEN_VERIFIED: 6
- GREEN_VERIFIED_WITH_WARNINGS: 0
- SILENT_FAILURE: 0 (the one silent failure in this slice, deploy-vetted-picks, was already recorded by T178)

## Findings and observations

**1 — `bestiejob-page-qa` (GREEN_VERIFIED).** Playwright suite over the BESTIEJOB static page: 8/8 tests passed (`8 passed (5.8s)`) against a local webServer — GET / and GET /data/verified_leads.json both 200; the single `404` is /favicon.ico, expected and covered by the no-console-errors test. Latest run 49275741122 is a PR run on dependabot branch `dependabot/github_actions/actions/upload-artifact-7` (head ba7786c7); two 2026-12-09 push runs on `fix/forward-trackers-20261209` (48284862390, 48266516563) failed, not on main. Read-only test job.

**2 — `deploy-movieshows-all` (GREEN_VERIFIED).** Dispatch-only full MOVIESHOWS2+MOVIESHOWS3 deploy, 33 runs, no cron. Run 48200469198 (2026-12-09 01:04Z): uploads over FTP_TLS with remote size re-read (`ftp.size`) and hard failure on mismatch, then live checks on findtorontoevents.ca, tdotevent.ca and torontoevent.net — each domain returns 5000 titles (MOVIESHOWS2) and 5138 titles (MOVIESHOWS3) with `success` true asserted in-step; ratings refresh `ratings_verified: 19` on two domains; `.movies-db-private/credentials.php` verified HTTP 403 (step exits 1 otherwise).

**3 — `deploy-movieshows2` (GREEN_VERIFIED).** Dispatch-only one-file hotfix, 2 runs, both 2026-11-26. Run 45780040964 uploaded `db-config.php` (2886 B) to `/findtorontoevents.ca/movieshows2/api`, then smoke-tested both APIs: `GET movies.php?action=stats -> HTTP 200`, `GET get-movies.php -> HTTP 200`, `OPTIONS` preflight `204` on both. No run since 2026-11-26 (no schedule): the green badge reflects a one-off Nov 26 hotfix, not a monitored pipeline.

**4 — `deploy-movieshows3-hotfix` (GREEN_VERIFIED).** Dispatch-only hotfix, 3 runs, all 2026-11-26. Run 45777640745 deployed 11 files (index.html, fetch_new_content.php, api_status.php, .htaccess, get-movies.php, check-session.php, db-config.php, test-db.php, freestyle-search.php, add-movies-batch.php) to findtorontoevents.ca/MOVIESHOWS3 and torontoevent.net/MOVIESHOWS3, each printing a `Deployed <name>` line; landing pages then returned HTTP 200 on both domains. Same staleness caveat: dispatch-only since 2026-11-26.

**5 — `dispatch-registry-changed` (GREEN_VERIFIED).** Push-triggered dispatcher, 3 runs, all 2026-12-08. Run 48157061140 POSTed `repository_dispatch` event `fte-registry-changed` to eltonaguiar/antigravity_review_Nov192026 with source_commit=209f4a774a4f43379221d879bebbc088eeeaa42a; accepted HTTP 204 on attempt 1 (204 is the only accepted code; 5xx/429/000 retried, other 4xx fail fast). No writes to the repo; no run since 2026-12-08.

**6 — `dna-mutation-cycle` (GREEN_VERIFIED).** Cron 2026-12-14 05:22Z. `[DNA] Generated 40 new mutations (4185 total active)`; wrote gitignored `alpha_engine/data/dna_mutations.json` with `git add -f`, committed 44a9bf3f (1 file, 660+/49−), rebased over origin/main c6d8d98ea, and pushed on attempt 1; hub-vintage-guard and source-reversion-guard both printed OK. The remote dependabot vulnerability banner is unrelated output.

## Correction to T196

T196 reported that its 5 rows "closes the walk". That was the T196 cursor set only: 7 rows in the class had no badge-only-named evidence file at that point. One of the 7 (`deploy-vetted-picks`) already carried a T178 SILENT_FAILURE verdict; the other 6 are written here. The class is now closed — the 146-row count in `data/workflows.json` is a stale generator field and was not regenerated (generator-owned).

## Not done

- No PRs opened or reviewed this tick; open queue as seen at 00:45Z: PRs #2342 (feat(h323) daily driver, other seat), #2284, #2278; 30 open issues — not touched.
- `data/*.json` (generator-owned), `meta.json` and `INDEX` untouched — verdicts live in `WORKFLOWS/<slug>/reviews/` and this batch doc; no index rebuild performed.
- No workflow files edited or dispatched; no new issues filed (the only SILENT_FAILURE in this slice was already tracked by T178 with no issue); no leaked-key work reopened or re-scanned; no credential value reproduced.
- `_state/t196_runs.json` and new `_state/t197_runs.json` left untracked (scratch).
