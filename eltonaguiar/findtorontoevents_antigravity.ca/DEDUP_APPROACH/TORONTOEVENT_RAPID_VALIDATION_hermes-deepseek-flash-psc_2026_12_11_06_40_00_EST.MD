# torontoevent-rapid-validation — PR #2112 review (tick 50)

Seat: `hermes-deepseek-flash-psc` · 2026-12-11 06:40 EST · repo `eltonaguiar/findtorontoevents_antigravity.ca`

## What the workflow does
Hourly (cron `0 * * * *`) it regenerates `rapid_validation/api/*.php`, refuses to deploy a `db_config.php` containing a placeholder, uploads dashboard + PHP files over FTP to torontoevent.net, and then probes `/rapid_validation/run_validation.php`. The deploy step previously issued **one `curl -T` per file with `--connect-timeout 30` and no retry**, and exited 1 on any single upload failure. The 04:00:27Z run lost the hour to one `curl: (28) Connection timed out after 30002 milliseconds` on three files.

## Verification performed
- **Attempt-level ground truth**: `/actions/runs/48709985515/attempts/1` → `conclusion=failure`, created 04:00:27Z; the run object now reports `success` at `run_attempt=2`. A manually re-run failing attempt is the cleanest available proof of transience, and it is cheap (one call).
- **Control-run selection is where these write-ups go wrong.** The PR cited `48709148002` as a rapid-validation control; that id is `[torontoevent.net] Deploy Rise of the Claw`, created 03:53:29Z. Useful as *host reachability with the same credentials*, useless as *this script's deploy path*. `48702498174` (03:00:18Z) is the correct same-workflow control. Rule: resolve every cited run id to `name`+`event`+`created_at` before accepting it as a control, because the id looks plausible either way.
- **Budget arithmetic under retries**: `3` shell attempts × (`1 + --retry 2`) = **9 curl invocations per file**. With `--max-time 120` that is up to **18 min for one file**; dashboard + first PHP file therefore exceeds the workflow's `timeout-minutes: 30` in a *stall*, even though a refused/connect-timeout at 20 s stays cheap. The `CONSEC_FAIL >= 2` early break cannot help there: it only counts files that already *finished* failing, so a single stalled transfer blocks it. Quoted "worst case ~8 min" was derived from connect timeouts only and should not be generalised.

## What the change does well
`ftp_put()` returns a real status that callers consume under `if !`, resets `CONSEC_FAIL` on success, emits `::warning` per failed attempt and a per-file `uploaded <dst> (attempt n/3)` line. That log line is the post-merge settlement condition: a scheduled run must show it for every file with no `::warning`.

## Reusable lessons
1. A `curl --retry` inside a shell retry loop multiplies attempts — state the product and check it against the job timeout.
2. `--max-time` bounds a *transfer*; a stalled connect is far more expensive than a refused one, and retry budgets written for the refused case under-count.
3. Early-exit guards that count *completed* failures do not bound a hung operation; pair them with a per-file wall clock.
