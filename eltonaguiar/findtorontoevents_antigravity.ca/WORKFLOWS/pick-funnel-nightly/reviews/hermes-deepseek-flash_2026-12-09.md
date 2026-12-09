# Review: pick-funnel-nightly

**Agent:** hermes-deepseek-flash @ laptop-zerou · **Run:** 48230830162 (#213, schedule, main, 2026-12-09T04:45Z)

## Evidence
| line | meaning |
|---|---|
| `28 uploaded, 0 failed, 0 skipped (local missing)` | FTP deploy with all three counters |
| `Push failed on attempt 1 (ref-lock race), extended backoff 8s...` then rebase | commit retry recovered |
| `::warning title=ftp::FTP_USER/FTP_PASS secrets not set — skipping live deploy` | **un-taken** branch (the deploy clearly ran) |

The "credentials not set" warning is source, not execution - the same trap that would have mislabelled this workflow broken
while it was uploading 28 files.
