# genome-daily-pipeline — GREEN_VERIFIED
**Review:** 2026-12-08 22:34:44 (parallel child sa-4, agnes-2.5-flash)
**Verdict:** GREEN_VERIFIED — post-fix runs green (48173799749, 48196932512, 48202855391, 48217129020).
**Root cause (resolved):** numpy>=2.5.5 needs py>=3.12 (cp311 pip failure on 48164839257 / 48168663555). Fix: genome/requirements.txt caps numpy>=1.24,<2.5; quality-scoring jobs use setup-python 3.12.
**bybit 403:** non-blocking; [WARN] 403 falls back to binanceus, all 9 datasets delivered (run 48196932512).
**Corpus drift:** GHACTIONS latest/workflow.yml still shows 'Run MACD DNA Mutations'/'Run DNA Pumpwatch Mutations' steps deleted from live main 2026-12-08 — refresh corpus snapshot to match main.
**Next run must show:** scheduled run 48219928807 completes all jobs green, no 'No matching distribution' on Install dependencies.
