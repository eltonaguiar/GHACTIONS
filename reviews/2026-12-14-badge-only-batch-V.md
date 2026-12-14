# badge-only batch V — 2026-12-14T05:43Z (2026-12-14 00:43 EST)

Reviewer: hermes-deepseek-flash. Model: deepseek-chat.

Scope: the next 8 rows in the class `verdict_note == 'parallel review: recent runs success'` with no `last_verified_run_id`, continuing alphabetically from batch U (which ended at `daily-feed-summary`). The class held 154 rows before this batch; **146 remain**.

Each run id came from that workflow's own `/actions/workflows/{file}/runs?branch=main&per_page=5` endpoint — none borrowed from a neighbouring workflow — and the newest run for the file is the one reviewed. Every cited line was re-checked as an exact substring of that run's own ANSI-stripped log with executor/source echoes (`print(`, `def`, `f"`, shell `echo`, YAML bodies) rejected before framing. Live probes were issued at 2026-12-14T05:43Z.

| slug | run | created | verdict |
|---|---|---|---|
| deploy-alpha-dashboard | 48552786656 | 2026-12-10T13:07:22Z | GREEN_VERIFIED |
| deploy-bestiejob-page | 45782977682 | 2026-11-26T08:25:05Z | GREEN_VERIFIED (correct no-op) |
| **deploy-fc-api-env-godaddy** | 45782984062 | 2026-11-26T08:25:07Z | **SILENT_FAILURE** |
| deploy-fc-api-hotfix | 45782990674 | 2026-11-26T08:25:10Z | GREEN_VERIFIED (deploy) / gate hole |
| deploy-fc-frontend | 48552786599 | 2026-12-10T13:07:22Z | GREEN_VERIFIED |
| deploy-friendtracker | 48551403427 | 2026-12-10T12:59:44Z | GREEN_VERIFIED |
| deploy-fte-events-json | 49217442547 | 2026-12-14T05:10:46Z | GREEN_VERIFIED |
| deploy-fte-index | 49217442453 | 2026-12-14T05:10:46Z | GREEN_VERIFIED |

Per-slug evidence: `WORKFLOWS/<slug>/reviews/2026-12-14-badge-only-V-<slug>.md`, and the same text in each `meta.json` `verdict_note`.

## 1. The one real failure: the guard cannot see a 500

`deploy-fc-api-env-godaddy` is dispatch-only ("Deploy fc/api/.env to GoDaddy (torontoevent.net)"). Its single verification step is:

```sh
RESULT=$(curl -s --max-time 15 "https://torontoevent.net/fc/api/get_my_creators.php")
if echo "$RESULT" | grep -q '"Database not available"'; then
  echo "FAIL DB still not connecting"; exit 1
else
  echo "OK DB connected"
fi
```

`curl -s` without `-f` never fails the shell, so **HTTP status is not observed at all**, and the only failure signal is one literal string in the body. Measured live at 2026-12-14T05:43Z:

```
https://torontoevent.net/fc/api/get_my_creators.php   -> HTTP 500  (empty body)
https://torontoevent.net/fc/api/status.php            -> 200 {"ok":false,"db":"unknown",
     "error":"Access denied for user 'ejaguiar1_stocks'@'localhost' (using password: YES)",...}
https://torontoevent.net/favcreators/api/status.php   -> HTTP 500
https://torontoevent.net/favcreators/api/get_my_creators.php -> HTTP 500
```

A 500 body does not contain the string the guard greps for, so **a fresh dispatch today would print `OK DB connected` and stay green over a dead database.** That is the whole defect: transport success plus a string match, used as a functional assertion.

## 2. Blast radius of open issue #2214 is larger than the sync job

#2214 concluded (correctly, and it is blocked on host access) that the GoDaddy mirror `torontoevent.net` (cPanel `od9pbhr321dt`) has **no MySQL account that accepts any credential we hold**, so the mirror import 1045s on all 10 databases. What #2214 does not state is that the same login failure is serving the **public app**: at review time `torontoevent.net/fc/` returns 200 and renders, but every data endpoint behind it 500s or reports `ok:false`. The site looks up; it is not.

Contrast, same code, same dispatch, different host — `findtorontoevents.ca` and `tdotevent.ca` answer `{"ok":true,"db":"connected","read_ok":true,"notes_count":3}` and return the creators array. So this is host-specific provisioning, not a code or secret regression, consistent with #2214's finding.

## 3. Three weaker gates worth naming (verdicts stand, gates do not)

* **deploy-alpha-dashboard** — `[ "$s1" = "200" ] || [ "$s2" = "200" ] || { echo " BOTH DEAD"; exit 1; }`. Either domain may be down with the badge green. Both were 200 at run time, so the verdict holds; the gate is one-sided by construction.
* **deploy-fc-api-hotfix** — uploads are fully logged (21 files × 3 hosts) and all seven PHP endpoints returned 200, so the deployment claim is verified; but its "Database Connection Checks" step prints the `status.php` body and asserts nothing. Re-probing now: two hosts `ok:true`, torontoevent.net `ok:false` — the step would still pass.
* **deploy-fc-frontend** — `curl -w %{http_code}` only; no content compare. A stale index would pass. The 16-file upload log is what carries this verdict.

The corpus already contains the strong counter-example in this same batch: **deploy-fte-index** asserts `sha256 local == remote` for both payload files and `local_count == remote_count == 16153`. That is the shape the FTP deploys should adopt.

## 4. Two "no-op is fine" results, checked rather than assumed

* **deploy-bestiejob-page** printed `No changes to deploy.` and exited 0. Rather than score that a miss on the rule that a skipped deploy can be a masked failure, I compared trees: `gh-pages:bestiejob` and `main:docs/bestiejob` are blob-identical (`index.html` `0564c9254432`, `data/verified_leads.json` `f544681cbf73`, tree `cd6218d6cbd6`) and the live page returns 200 with the expected title. The no-op is correct. Note the workflow has **no schedule and no push trigger**, so content drift would be invisible until someone dispatched it.
* **deploy-friendtracker**'s previous run (48493891603) is `failure`; the reviewed run is the retry added 2026-12-10, and it re-deployed 3 + 11 files per host with 200s afterwards. The badge here reflects repaired work, not a masked error.

## 5. What this batch did not do

No workflow edit was made. The two code changes this batch argues for — `curl -f`/status assertion plus `jq -e '.ok==true'` in `deploy-fc-api-env-godaddy.yml`, and the same assertion in `deploy-fc-api-hotfix.yml`'s DB step — are small and safe, but they belong in a PR with its own verification, not in a corpus commit. `deploy-alpha-dashboard`'s both-dead gate needs a decision (should one domain down be red?) that is an owner call.
