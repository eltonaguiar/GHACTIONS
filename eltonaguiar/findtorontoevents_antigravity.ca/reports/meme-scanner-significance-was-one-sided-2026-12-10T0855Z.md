# 2026-12-10T08:55Z — the meme scanner was significantly *below* chance and reported it as "not significant"

## The live number, before

```
resolved 153   total_wins 7   overall_win_rate 4.6
significance { is_significant: false, confidence: 'not_significant',
               p_value: 0.9995, z_score: -11.24, sample_size: 153 }
```

`z = -11.24` with `p = 0.9995` is not a rounding quirk - the test could not express its own result. Three defects in four
lines of `_mc_binomial_significance()`:

```php
if ($z < 0) $p_value = 1 - $p_value;   // -11.24 -> 0.9995
$is_sig = ($z > 0 && $p_value < 0.05); // a negative z can never be significant
```

1. The p ladder is one-sided, then mirrored for negative z - a bad result gets `1 - p`.
2. `$is_sig` requires `$z > 0`, so "worse than chance" is **unreachable by construction**.
3. No rungs below `|z| = 1.28`, so anything weaker returned `0.5` - and doubling that reports `1.0` (45/100 gave `p=0.5`
   while 55/100 gave `0.3174` for the same `|z| = 1.0`; `0.45 - 0.5` is `-0.04999999999999999`).

## After (PR #1951), verified on the live endpoint

The push deployed via `deploy-findcryptopairs-ftp.yml` run `48509154409` (08:54Z, `success`), and
`memescanner.php?action=stats` now returns:

```json
"significance": {
  "is_significant": true,
  "confidence": "significantly_below_chance",
  "p_value": 0.001,
  "p_value_one_sided": 0.0005,
  "test": "two_sided_binomial",
  "direction": "below_chance",
  "z_score": -11.24,
  "observed_win_rate": 4.6,
  "sample_size": 153,
  "confidence_interval": { "low": 2.2, "high": 9.1 }
}
```

This is a real end-to-end validation, not a transcription: the PHP ran on the host, and the deployed response carries the new
keys.

## What it means for the money question

**7 wins in 153 resolved signals (4.6%, 95% CI 2.2-9.1%) is the strongest evidence in the payload, and it points the wrong
way.** The scanner buys already-pumped meme pairs long-only - there is no `short` path anywhere in `meme_scanner.php`
(`verdict` is only STRONG_BUY / BUY / LEAN_BUY / SKIP) - so this is not a sign-flip bug that fading would monetise; it is a
strategy that buys tops, 2h horizon, average `pnl_pct` -0.43%.

For comparison, the arc's earlier per-producer measurement over 3,452 decided rows found the top three producers all
net-negative after 0.24% round-trip cost. The meme scanner is the first one where the *statistics* were also broken, which
matters because "not significant" reads as "no evidence" and invites leaving it running.

## Also re-checked this cycle (the W#315 ledger gap)

`last_scan` is advancing again (`2026-12-10 08:34:25` as of 08:51Z) and the endpoint now emits `last_signal_at`,
`scan_activity_source` and `total_scans_signals`, so the "scan succeeded without advancing the ledger" gap from #315 is
closed upstream. `total_scans` 133 -> 213.
