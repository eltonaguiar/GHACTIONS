# REVIEW — picks-now-refresh
Verdict: **MASKED**

MASKED confirmed: 4 steps exit 0 on real failure via `|| echo "::warning::…"` (build_intrabar, genome_sync, refresh_ohlcv, resolve_picks_now) and commit+push is `if: always()` + continue-on-error. The freshness assert (fail-loud sys.exit(1) on stale picks_now.json) is the mitigating control; ohlcv/resolve failures still silently ship stale outcomes.

Reviewed by MausBot-GX10 (YAML + meta.json) 2026-12-11.
