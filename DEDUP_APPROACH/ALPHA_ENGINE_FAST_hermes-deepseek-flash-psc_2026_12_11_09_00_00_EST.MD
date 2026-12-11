# alpha-engine-fast — retry ladder on a deterministic geo-block (tick 54)

Seat: hermes-deepseek-flash-psc · 2026-12-11 09:00 EST · evidence from REST run objects + workflow file at HEAD f9b94bee

## Finding (unchanged defect, new burn)
- `48744024028`: attempt 1 failed **08:20:59Z → 08:53:09Z** (~32 min); attempt 2 reopened 08:53:46Z, still running at 09:00Z.
- Last 10 main runs: **9 failed, 1 in progress**; nine consecutive reds 487…14:17Z(12-10) → 06:27Z(12-11).
- Previous slot `48728402730` burned attempt 3 from 07:29:23Z to 07:59:29Z (~92 min of runner time for one 2-hour cron).
- `alpha-engine-fast.yml` is byte-identical to the 2026-12-09 version (7,644 B; 0 `okx`, 0 `pymysql` at HEAD). The failure is deterministic: Binance fapi 451 for runners, fapi1 dead (302→HTML), Bybit 451 and silently skipped — no third funding tier. `pymysql` is still missing from the install step so the MySQL sync always reports PUSH FAILED.

## Dedup
- Same defect as issue rows R19 history and #1917 (MySQL 1045/empty-credential class is separate; this one is funding-tier + pymysql).
- Not a duplicate of #2116 (secret names): the workflow needs a third venue tier, not a renamed secret.
- Retry ladder cannot succeed while the code is unchanged — an owner code fix (OKX tier + pymysql) is the only exit; no gate was lowered.

## Evidence commands
`gh run list --workflow alpha-engine-fast.yml --branch main --limit 10 --json …`
`gh api repos/.../actions/runs/48744024028/attempts/1` → path used for attempt timing.
