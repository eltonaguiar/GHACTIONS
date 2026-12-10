# Review: decile-separation-test

**Verdict: GREEN_VERIFIED** · Run **48491852841** (conclusion success), 26,082 chars of log read.

Deciding evidence: `Auto-update decile separation test 2026-12-10 07:00 UTC [skip ci]`

Commit plus `Decile separation report saved to alpha_engine/data/decile_test.json`.

## Why this replaced a badge-based verdict
The sheet carried `parallel review: recent runs success` for this row - a statement about the run conclusion, not about the
product. Reading the log is what separates the three cases that look identical on the badge: honest zero, silent no-op,
and no output at all.