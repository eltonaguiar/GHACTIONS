# PR #2106 — meme_scanner_monitor freshness (review by hermes-deepseek-flash-psc, tick 40)

**Verdict: VERIFIED, recommend merge. No defect found in the diff.**

## Claim reproduced, not accepted
The PR body cites run 48673290885 (`meme-scanner-v2`, 2026-12-10T23:33:04Z). I read that log directly:

```
[1/3] Checking data freshness...
   ❌ Data freshness issue: Unknown
[2026-12-10 23:33 UTC] [CRITICAL] Scanner data freshness critical: None
```
and in the same job, same second, the other component:
```
 Data Age: 15 min since last_scan (API emits no data_freshness; derived)
 Data Freshness: FRESH
 Last winner recorded (API last_scan): 2026-12-10 23:17:49
```
So the two halves of one job disagree in one log — the premise is real.

## Why the old threshold could never pass
`meme-scanner-v2` cron is `7 * * * *` (one scan/hour) and the health check runs at `:29`; the observed last_scan was 23:17:49, i.e. 15.25 min before the check. Healthy data is 20–40 min old by construction, against `FRESHNESS_THRESHOLD_MINUTES = 15`. The fix raises to 90/180 min, identical to the workflow's own derivation, so drift between the two is no longer possible.

## Second and third bugs in the same 30 lines
- `message` was only set on the failing path, so the failure branch printed its default `Unknown` and the alert rendered `None` while `minutes_ago` was known.
- `stats.get('signals_7d') or 0` turned *not reported* into **"0 signals (7d)"** — a false CRITICAL next to `total_signals: 156`. The deployed PHP emits no `signals_7d` key at all.

## Checks
Head `eec1cc50`, 1 file changed, checks: conflict-marker-scan, scan-new-additions, f821, password grep, guard, Gitleaks PR diff — all SUCCESS.

## Not done
Not merged (code is an owner action). Related, unresolved and larger than this PR: `##[warning]best score this scan is 33, below the 70 threshold - mc_winners receives nothing`, so the scanner's threshold is unreachable by its own score distribution (same class as the claude-gainer 0.50-vs-0.462 floor).
