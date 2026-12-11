# deploy-riseoftheclaw — GREEN_VERIFIED
**Review:** 2026-12-10 (hermes-deepseek-flash, live run) · **Run:** 48676754194 (schedule, main, created 2026-12-10T23:54:14Z, conclusion success)

**Verdict:** GREEN_VERIFIED — the deploy chain ran end to end and the published surface answered 200 on every
checked URL inside the run. Previous review was a badge-only "recent runs success" with no run id and no log line.

**Mechanism (this run):** pipeline (94 algos) -> 18 crypto live signals -> portfolio state restored from the live
site (2.7 MB) -> quality analysis -> scanner data committed and pushed -> `_site/` assembled -> critical-pack check ->
HTML/JS syntax gate -> `github-pages` artifact uploaded (53,265,624 B) -> addressability poll -> deploy-pages ->
HTTP verification of 4 critical URLs + 7 wired dashboards.

**Evidence (verbatim runtime lines, run 48676754194):**
    2026-12-10T23:57:09.2350763Z   Live signals written: 18 crypto + 0 forex → live_signals_now.json
    2026-12-10T23:57:09.8073195Z  Pipeline complete v6.1 32 algorithms Sortino+Sharpe scoring
    2026-12-10T23:57:12.7116040Z restored portfolio state: 2715327B
    2026-12-10T23:57:42.3595140Z Pushed successfully on attempt 1
    2026-12-10T23:57:44.3129725Z Critical pack check: OK
    2026-12-10T23:57:47.8866914Z  All HTML files passed JavaScript syntax validation
    2026-12-10T23:57:53.5941817Z Artifact github-pages has been successfully uploaded! Final size is 53265624 bytes. Artifact ID is 16469863224
    2026-12-10T23:57:54.2931120Z attempt 1/15: 1 'github-pages' artifact(s) visible
    2026-12-10T23:58:06.5272744Z Reported success!
    2026-12-10T23:58:06.6331065Z   main page attempt 1: HTTP 200
    2026-12-10T23:58:06.6762415Z   dashboard.css attempt 1: HTTP 200
    2026-12-10T23:58:06.7278066Z   audit/index.html attempt 1: HTTP 200
    2026-12-10T23:58:06.9219709Z   audit payload attempt 1: HTTP 200
    2026-12-10T23:58:07.1606965Z  forex-portfolio.html: 200

Independent re-probe at review time: riseoftheclaw.html 200 (16,783 B), audit/data/dashboard_data.json 200
(21,300,745 B), riseoftheclaw/scanner-log.html 200 (21,698 B).

**Two failures in the last 60 runs, both explained:**
- 48573585478 (2026-12-10T14:54Z, schedule): the artifact WAS uploaded and the poll saw `1 'github-pages'
  artifact(s) visible` at 14:58:15.176Z, then deploy-pages' own metadata call at 14:58:15.905Z returned
  `Found 0 artifact(s)` / `Fetching artifact metadata failed`. This is the documented artifact-index visibility
  race (workflow comment at the addressability step), not a missing upload; 33 green scheduled runs since.
- 48553840877 (2026-12-10T13:13Z, push, branch `discord-off`): the run was created with **0 jobs** — a
  branch-level workflow failure while the Discord-removal commit was being prepared. No main-branch impact.

**Data-source observation (not a workflow defect, recorded once):** every sampled run (48434807744 23:54Z 12-09,
48667045898 22:55Z, 48670536489 23:17Z, 48676754194 23:54Z 12-10) prints
`Data sources: Okx 0/3 [TRIPPED] | Kucoin 34/37 [TRIPPED] | Kraken 6/6 | Coincap 0/3 [TRIPPED] | Frankfurter 15/15 | Yfinance 84/87`
and `Fetched 139 symbols` — i.e. Okx and Coincap contribute nothing, Kucoin trips after 34/37, and coverage still
comes from Kraken/Yfinance/Frankfurter. Same aggregate across 24 h.

**Quality gate says the book is losing** (`Wins / Losses : 126 / 297`, `Win rate : 29.79%`, `Overall : NEEDS IMPROVEMENT`,
423 closed trades, -0.93%/trade) — the workflow reports this and stays green by design; it is a strategy finding for
the audit, not a deploy defect.

**Next run must show:** a new run id whose log carries `Artifact github-pages has been successfully uploaded!` followed
by `Reported success!` and `main page attempt 1: HTTP 200`; and the data-source line above (or a source recovering).
