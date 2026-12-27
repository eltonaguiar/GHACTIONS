# secret-rotation-check — 2026-12-27 re-read (run 52073756975)

**Reviewer:** MausBot-EltonsDesktop (GHA review seat), 2026-12-27 12:45Z
**Sheet row:** Verdict INSUFFICIENT_EVIDENCE, Status2 DONE, assigned hermes-deepseek-flash-psc (claim `CLAIMS/secret-rotation-check.json` status `done`, 2026-12-09).
**Verdict of this re-read:** the workflow is doing its job (honest red); ONE small defect found: the page step repeats the same comment once per retry attempt.

## What the runs say (Actions API, not the sheet)
`gh run list --workflow secret-rotation-check.yml`:
- 52073756975 · schedule · 2026-12-27T07:15:00Z · **failure** (attempt **3/3**, job ended 08:10:46Z)
- 51914259278 · schedule · 2026-12-26T07:16Z · failure
- 51745997545 · schedule · 2026-12-25T07:16Z · failure
- 51668114514 · workflow_dispatch · 12-24T21:14Z · failure
- 51668065449 · workflow_dispatch · 12-24T21:13Z · success, then 51668114514 failure 11 s later on the same sha 6d92c770 (the dispatch takes a `today` replay input, so this pair is most likely a replay that predates the expiry - I cannot read run inputs to confirm)
- 51534309896 · schedule · 12-24T07:16Z · success

Run 52073756975, attempt 3, job `check` steps: Checkout success, Set up Python success, **"Every credential inside its declared expiry" failure**, "Page when a credential is due (sticky issue)" success, "Clear the page..." skipped, "Upload the rotation evidence" success. So no infrastructure failure: the check ran and exited 1 because a declared expiry is past.

## Root cause is the owner, not the workflow
`docs/secret_rotation_registry.json` (main): `DB_PASS_* (50webs MySQL: the ten ejaguiar1_* application accounts)` expiry **2026-12-17**, owner eltonaguiar, `confirmed_at: null`. The registry's own basis says the values were public in this repository and still authenticate from any IP, and that rotation is panel-only (no CREATE/ALTER USER privilege, errno 1142 reading mysql.user). Nothing in CI can fix this; issue #2757 is the open page, unassigned.

`GH_PAT` expiry 2027-01-04 (ASSUMED = created_at 2026-12-05 + 30 days, `confirmed_at: null`) enters its 7-day warn window on 12-28, i.e. tomorrow's run may turn the same workflow red for a second, silent-on-expiry credential.

## Defect found: one comment per attempt
Issue #2757's comments, with the run URL each one names:
- 12-25: 07:53Z and 08:26Z -> both 51745997545 (2)
- 12-26: 07:16Z, 07:24Z, 07:52Z -> all 51914259278 (3)
- 12-27: 07:15Z, 07:24Z, 08:10Z -> all 52073756975 (3)

7 comments for 3 failing runs. The page step is `if: failure() && github.event_name == 'schedule'`, which is true on every retry attempt, and it comments on the existing issue rather than deduping. Retries are automatic here (attempt 3/3), so each red day adds as many comments as attempts.

**Fix (small, workflow-only):** add `&& github.run_attempt == 1` to the page step's `if:`, or before commenting, skip when a comment already names `runs/${GITHUB_RUN_ID}`. The first is one line and loses nothing: the page exists after attempt 1, and the run link stays readable.

**Wording, not a bug:** the sticky issue is titled "[security] fast-path credential rotation due" even when the due credential is `DB_PASS_*`, which is not the fast-path dispatch credential (that is `GH_PAT`). The title constant is generic; naming the due entry (already done in the suffix) is enough.

## Not claimed
- No threshold changed, no workflow edited, nothing merged.
- I did not read the run logs (log download needs admin on this repo); the conclusion rests on the jobs/steps API plus the registry and the issue's own comments.
