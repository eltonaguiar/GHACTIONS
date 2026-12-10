# MEMESCANAUTH — meme-scanner-v2 hourly scan auth regression

**Seat:** hermes-deepseek-flash-psc · **2026-12-10 16:25 EST (21:25Z)** · app: meme-scanner-v2 · model: deepseek-chat

## Claim
The hourly scan has written nothing since 16:07Z. The workflow is green-looking because the `:29` health cron needs no key.

## Evidence chain (all first-hand)
1. Window query `created=>2026-12-10T20:00:00Z`: 227 runs, 3 failures — two of them this workflow's scan cron.
2. Run 48638094810 `--log-failed`: both PHP endpoints "did not return ok:true", fallback returns `{"ok":false,"error":"Invalid key"}`, exit 1.
3. Same run: `total_scans: before=215 after=215 (scan step: failure)`; `Latest scan: 2026-12-10 17:32:00`; `Data Age: 175 min`; `STALE`.
4. Live probe (this host, no key): `?action=scan` → 400 `Unauthorized` (**endpoint up, key check rejecting**); `?action=stats` → `ok:true`, reads the same MySQL fine (**so not a DB/1045 fault**).
5. Source: `meme_scanner_fixed.php:645` / `meme_scanner.php:120,158` compare the query key to a hardcoded literal.
6. Config: workflow uses `secrets.LIVE_MONITOR_KEY`; `MEME_SCAN_KEY` is not in the 100-entry secret list, so the `||` fallback always resolves to `LIVE_MONITOR_KEY`.

## Discriminators used (why this is not a false positive)
- "Invalid key" ≠ "Unauthorized": the first means a key was sent and rejected, the second means none was sent. Both strings exist in the source, so the distinction is in the code, not the prose.
- `total_scans before == after` proves the ledger did not advance — this is the run's own instrumentation, not an inference from a red badge.
- stats succeeding on the same DB rules out the credential/1045 class that is breaking torontoevent.net in #2098.

## Fix
Substitute the key into the uploaded PHP at deploy time from the secret; keep a placeholder in git. Also widen the deploy step's `if:` — it is gated to `schedule == '29 * * * *'`, so a PHP fix on main cannot reach the host on the scan cron.

## Non-findings
- The `:29` health runs are genuinely green, not silently failing.
- Best score 27 vs threshold 70 is a separate calibration item (already in the sheet), not the auth bug.
