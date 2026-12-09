# goldmine-tracker - CONDITION (schedule) - VERIFIED OFFLINE

Repo: eltonaguiar/findtorontoevents_antigravity.ca

## YAML facts (corrected)
Source: `C:\Users\zerou\AppData\Local\Temp\opencode\gha-review\.github\workflows\goldmine-tracker.yml`
- cron 3x daily '35 7/* 18/* 0' (L6-8), workflow_dispatch (L9); single job/step "Archive new picks & check outcomes" (L21).
- concurrency own group `${{ github.workflow }}-${{ github.ref }}` (L11-12), `cancel-in-progress: true` (L13).
- `timeout-minutes: 5` (L18), runs-on vars fallback (L17). No cache, no retry, coe=0 (anchored grep).
- Correction/addition: 5 fetch fallbacks `|| echo '{"ok":false,"error":"timeout..."}'` (L28,34,42,50,58) soft-swallow upstream fetch timeouts into ok:false JSON - likely source of corpus `timeout:` log tags.
- Cross-check `deep_dive_joined_2026-12-09.csv`: runs=24, failure_pct=0.0, avg=1.0m, max_timeout=5, coe=0, cache_pip=False, verdict GREEN_VERIFIED. Prior sweep tag: timeout:4/24.

## Run evidence
UNVERIFIED live: `gh api rate_limit` 2026-12-09T10:22Z remaining=0 (reset 10:44Z); no runs/logs fetched this pass. Offline proxies only (CSV above).

## Classification: HARDEN (unchanged)
Thinnest absolute cap in batch (5m) with no cache/retry and silent ok:false fetch fallbacks; 5x avg headroom evaporates on slow checkout/fetch spikes. Note correction to prior rationale: cron gaps ~8h >> 5m cap, so cancel:true cannot abort a cron run - only manual redispatch overlaps. Queue change is low-value; timeout+visibility are the real fixes.

## Draft fix
- `timeout-minutes: 5 -> 15`; keep cancel:true (or false, cosmetic here).
- Surface count of ok:false fetches in step summary; fail/warn if ALL sources ok:false (currently indistinguishable from healthy archive).
