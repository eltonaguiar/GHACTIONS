# Verify GHCOPILOT prospective paper monitor - 2027-01-01 (post-merge runtime confirmation)

- Run: 53201862012 (schedule, main, success, created 2027-01-01T21:24:20Z, head 2d2b32c0cd4ce750bb4db3a9d8bac07d70dbaecf), workflow 393407359, run number 1712
- Verdict: **GREEN_VERIFIED** (fix from PR #2924 observed at runtime)
- Evidence class: log-verified (quoted lines asserted as exact substrings of this run's log)

Ancestry: `gh api repos/.../compare/f84a6b632546278739107068033235e5b970caba...2d2b32c0cd4ce750bb4db3a9d8bac07d70dbaecf` -> `{"ahead":2,"behind":0,"status":"ahead"}`, so the merge commit f84a6b6 is contained in the head this run executed.

Prior state: run 53194702590 (and 19 consecutive scheduled runs before it) failed on 2027-01-01 with "Market data errors persisted; inspect public monitor" / exit code 1, because `market_bars()` treated an empty-but-valid Yahoo chart (NYSE holiday, `timestamp: []`, `chart.error = null`) as a provider failure.

```log
2027-01-01T21:25:57.5343097Z 31 passed in 1.07s
2027-01-01T21:26:00.0640504Z {"candidates": {"CRYPTO": "high_trust_momentum", "EQUITY": "smart_money_accumulation", "ETF": null, "BOND": null, "FOREX": null, "COMMODITY": null, "FUTURES": null}, "observations": 3, "errors": []}
2027-01-01T21:26:08.8446590Z Uploaded /audit/ghcopilot_paper.html
2027-01-01T21:26:08.8446975Z Uploaded /audit/data/ghcopilot_paper.json
```

## Mechanism

The merged `no_session_in_window()` reads the exchange calendar Yahoo already returns (`currentTradingPeriod.regular`) and returns `[]` for a closed session instead of raising; the monitor's JSON summary now reports `"errors": []` where every host previously carried a ValueError, the ledger step commits, and the deploy step uploads both the HTML and the JSON. The 31-test suite (28 existing + 3 new) passes in the run itself, not just on the branch.

## Not done

- No further repair: the 7-day pending-entry cancel and the per-host error text are unchanged by this tick.
- Did not write a corpus review entry for any other workflow this tick; the ~140 badge-only backlog rows were not worked.
