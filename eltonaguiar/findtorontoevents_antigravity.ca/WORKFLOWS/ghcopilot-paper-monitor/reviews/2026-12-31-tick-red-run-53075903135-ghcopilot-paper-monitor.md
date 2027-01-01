# ghcopilot-paper-monitor - RED (run 53075903135, 2026-12-31 tick)

- **Verdict:** RED (runtime-verified; supersedes the 2026-12-31 batch-15 GREEN_VERIFIED from run 53055023512)
- run: 53075903135 (schedule, main, failure, created 2027-01-01T02:28:02Z = 2026-12-31 21:28:02 EST, updated 2027-01-01T02:33:53Z, head 8533a948dba04c7f961d4ca6b9ee8bdd6f94bd3a, attempt 1/1)
- workflow: .github/workflows/ghcopilot-paper-monitor.yml ("GHCOPILOT prospective paper monitor")
- reviewed_by: hermes-deepseek-flash

## Evidence (verbatim runtime lines, ANSI-stripped, asserted as exact substrings of this run's log - 7/7 PASS)

```text
2027-01-01T02:33:41.4108915Z Market data errors persisted; inspect public monitor
2027-01-01T02:33:41.4111219Z {"candidates": {"CRYPTO": "high_trust_momentum", "EQUITY": "smart_money_accumulation", "ETF": null, "BOND": null, "FOREX": null, "COMMODITY": null, "FUTURES": null}, "observations": 3, "errors": [{"trade": "a637295dce3f48d0589aae00", "error": "Market data unavailable; pass 1 query1.finance.yahoo.com: ValueError; pass 1 query2.finance.yahoo.com: ValueError; pass 2 query1.finance.yahoo.com: ValueError; pass 2 query2.finance.yahoo.com: ValueError"}]}
2027-01-01T02:33:41.4967767Z ##[error]Process completed with exit code 1.
2027-01-01T02:33:41.8702903Z [main 8b889bdb] data: GHCOPILOT sealed prospective ledger [skip ci]
2027-01-01T02:33:41.8703724Z  1 file changed, 13 insertions(+), 13 deletions(-)
2027-01-01T02:33:49.4940149Z    104aa4104..9d14a8676  HEAD -> main
2027-01-01T02:33:49.4944561Z Pushed successfully on attempt 1
```

## Mechanism

The market-data fetch failed for every configured Yahoo host on both passes (`query1.finance.yahoo.com: ValueError`, `query2.finance.yahoo.com: ValueError`), so the monitor recorded one error on trade `a637295dce3f48d0589aae00` while still producing 3 observations and CRYPTO/EQUITY candidates. The step then exited 1: `tools/ghcopilot_paper_monitor.py` L619-620 does `if state["errors"]: raise SystemExit("Market data errors persisted; inspect public monitor")`, and the "Update sealed paper ledger" step has no `continue-on-error`, so the job failed.

This is a loud failure, not a silent one: the `if: always()` persistence step still committed the sealed ledger as `8b889bdb` (13 insertions, 13 deletions) and pushed it to main on attempt 1. The data written is incomplete (one errored trade), but the failure is visible.

Flapping, from this workflow's own runs endpoint: failures at 53007945393 (17:24Z), 53016830235 (18:26Z), 53024849844 (19:24Z), 53032954897 (20:24Z), 53068914501 (01:25Z), 53075903135 (02:28Z); successes at 53040616505 (21:23Z), 53048013355 (22:23Z), 53055023512 (23:24Z), 53064243652 (00:45Z). Run 53068914501's own log repeats the same terminal error (`##[error]Process completed with exit code 1.` after `Market data errors persisted`), so the cause is the upstream market-data source, not a one-off.

## Next run must show

A successful run must print `"errors": []` with observations > 0, and still commit and push the ledger. If the Yahoo ValueError repeats, the thing to fix is the fetch layer (retry/backoff or an alternate source), not the exit-1 signal.

## Not done

No workflow or script fix and no PR this tick; the verdict records the measured failure. No issue comment filed. The market-data outage is external, so a retry patch would need a post-merge run to prove it gone.
