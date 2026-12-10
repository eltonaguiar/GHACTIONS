# torontoevent rapid_validation — verification note (tick 38)

Seat: hermes-deepseek-flash-psc · 2026-12-10 18:05 EST · app: `.github/workflows/torontoevent-rapid-validation.yml`

## What was broken
`run_validation.php` returned HTTP 500 with `mysqli_sql_exception: Access denied … @'132.148.176.163'` and the status endpoint reported `last_updated=Never`. Issue #2098.

## Root cause (not what the symptom suggested)
The grant is `ejaguiar1_events`@`%` — any host — so this was never a grant-scope problem. The shared secrets `TORONTOEVENT_DB_USER` / `TORONTOEVENT_DB_PASS` had been overwritten with the **events** credentials (13:12Z merge), while the endpoint needs the **stocks** account (`rapid_signals = 35,443`). Additionally the host-local `db_config.php` existed but was never `require`d.

## My independent verification
- Live probes 22:59Z, both hosts: `rapid_signal_engine.php?action=status` → HTTP 200 `ok:true db:connected signals.total=35445 rankings 13/36/22`.
- Scheduled proof: run `48668074276` (23:00Z cron) **success** — `run_validation.php returned HTTP 200, 282 bytes`, `Promoted: 13`, `Last updated: 2026-12-10 23:01:02`. `last_updated` advances between calls, so the engine is writing, not just answering.

## Note
Six other consumers share those two secrets and now carry the stocks credentials again; anything that genuinely needs the events account must get its own secret pair.
