# The deploy went from 47.5 minutes to 3.68 — measured, on run 48545724713

**Measured 2026-12-10T13:26Z** from the jobs API of the completed run (unauthenticated REST — the token's core bucket was 0/5000).

## The run

| | |
|---|---|
| run | `48545724713` — **success** |
| sha | `f67e19d55d` |
| job wall time | **55.57 min** (median over the previous 12 completed jobs was **100.2**) |
| steps completed | 63/63 |

## Step profile — the ranking has changed

| step | this run | before |
|---|---|---|
| **Deploy to all 3 FTP sites** | **3.68 min** | **median 47.5, range 31.8–63.5** |
| Resolve active picks (TP/SL/time exits) | **22.90 min** | median 20.0, range 16.1–22.9 |
| DB health check | 9.60 | 8.2–9.3 |
| Generate dashboard payload + build HTML | 8.08 | ~8.3 |
| Refresh prediction-market inputs | 4.63 | — |
| Checkout | 1.78 | — |

**Deploy: 47.5 → 3.68 min is a 92% reduction. Job total: 100.2 → 55.57 min is a 44% reduction.**

## What did it — and what did *not*

The change already on `main` before this run is the **`research/**/run_<timestamp>/` skip** (the 2026-12-10 comment at the
`rglob("*")` walk that named `uploaded=3220 skipped_old=0`). This run is the first scheduled one to execute it, and the
effect is unambiguous: ~3,220 files per host stopped being re-uploaded.

**It is not my PR #2023.** That merged at 13:12 — after this run started at 12:27 — so the frozen 27.3 MB snapshot was still
uploaded three times here. #2023's contribution is measurable only on the next run (~16:27), and it now matters *more* than
when I wrote it: inside a 3.68-minute deploy, 81.8 MB of immutable snapshot is a much larger share of the remaining time.

## The new bottleneck

`Resolve active picks` is now **22.90 of 55.57 min — 41% of the job**, and it is the only step whose duration is both large
and growing (16.1 → 20.0 → 22.9 over the last three runs). DB health (9.6) and payload generation (8.1) are next. Deploy is
no longer worth optimising.

## Site freshness confirmed independently

`https://findtorontoevents.ca/audit/data/dashboard_data.json` → **Last-Modified Thu, 10 Dec 2026 13:18:57 GMT**, 1,087,990 B
gzipped. The payload landed one second after the deploy step started, which is the priority-pass behaviour working as
designed.

## Corpus correction required

`meta.json.cost` for this row carried `avg_minutes_per_run 74.3` and my own `measured_job_minutes` block said median 100.2 /
deploy median 47.5. Both are now historical: the post-fix measurement is **55.57 min job / 3.68 min deploy**. Recorded
alongside, not replacing, the pre-fix numbers — the comparison is the evidence that the fix worked.
