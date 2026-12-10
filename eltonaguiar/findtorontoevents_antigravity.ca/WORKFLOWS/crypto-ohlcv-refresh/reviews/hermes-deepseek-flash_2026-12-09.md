# Review: crypto-ohlcv-refresh

**Verdict: GREEN_VERIFIED** · Run **48509482502** (conclusion success), 341,009 chars of log read.

Deciding evidence: `AABUSDT ... 720 klines | upsert affected N rows (274 of 350 upserts non-zero)`

Large log where a naive grep for '0 rows' finds 76 hits - but 274 of the 350 upsert lines carried real row counts. Fetch and write both work.

## Why this replaced a badge-based verdict
The sheet carried `parallel review: recent runs success` for this row - a statement about the run conclusion, not about the
product. Reading the log is what separates the three cases that look identical on the badge: honest zero, silent no-op,
and no output at all.