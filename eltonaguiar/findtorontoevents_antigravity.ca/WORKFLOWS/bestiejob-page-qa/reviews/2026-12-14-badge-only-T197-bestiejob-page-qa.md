# badge-only T197 - `bestiejob-page-qa`

- run: [49275741122](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49275741122)
- event: pull_request created `2026-12-14T11:28:02Z` (conclusion: success)
- **Verdict:** GREEN_VERIFIED
- cited (runtime log line, verbatim): `2026-12-14T11:28:54.3061461Z   8 passed (5.8s)`
- supporting: `2026-12-14T11:28:51.9864667Z   ✓  1 [chromium] › tests/bestiejob-page.spec.ts:10:7 › BESTIEJOB GitHub Pages › loads with correct title and header (1.2s)`
- supporting: `2026-12-14T11:28:52.2604271Z   ✓  2 [chromium] › tests/bestiejob-page.spec.ts:16:7 › BESTIEJOB GitHub Pages › renders every published lead from the JSON feed (247ms)`
- supporting: `2026-12-14T11:28:54.0179007Z   ✓  7 [chromium] › tests/bestiejob-page.spec.ts:81:7 › BESTIEJOB GitHub Pages › no console errors or uncaught page errors (220ms)`
- supporting: `2026-12-14T11:28:54.2299183Z   ✓  8 [chromium] › tests/bestiejob-page.spec.ts:90:7 › BESTIEJOB GitHub Pages › mobile viewport renders without horizontal page overflow (197ms)`
- note: GREEN_VERIFIED — Playwright suite over the BESTIEJOB static page: all 8 tests passed (8 passed (5.8s)) against a local webServer (GET / -> HTTP 200, GET /data/verified_leads.json -> HTTP 200; one 404 for /favicon.ico is expected and covered by the no-console-errors test). Latest run 49275741122 is a PR run on dependabot branch dependabot/github_actions/actions/upload-artifact-7 (head ba7786c7), i.e. the workflow is also a PR gate for the page; two push runs on fix/forward-trackers-20261209 (48284862390, 48266516563) failed earlier on 2026-12-09, not on main. Read-only test job, no writes expected.
