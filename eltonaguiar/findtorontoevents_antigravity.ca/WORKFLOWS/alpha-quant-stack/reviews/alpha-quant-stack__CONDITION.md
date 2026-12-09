# Review stub — alpha-quant-stack.yml (CONDITION)

- **Repo / path:** `.github/workflows/alpha-quant-stack.yml`
- **Trigger:** schedule `5,35 * * * *` (every 30 min) + workflow_dispatch(mode: scan/backtest)
- **Run volume:** 379 runs, 1.1 min avg, 402 min total
- **CONDITION signature:** `timeout: 54`

## Latest-run evidence
| Run # | Run ID | Created (UTC) | Event | Status | Conclusion |
|---|---|---|---|---|
| 7473 | 48167120666 | 2026-12-08 21:36 | schedule | completed | success |
| 7472 | 48162242401 | 2026-12-08 21:10 | schedule | completed | success |
| 7471 | 48155732451 | 2026-12-08 20:36 | schedule | completed | success |

Recent snapshot runs green.

## YAML facts
- **concurrency:** group `alpha-quant-stack`, `cancel-in-progress: false`.
- **timeout-minutes:** 15 (job `quant-stack`).
- **cache:** setup-python `cache: ''` — explicitly disabled due to self-hosted ARM64 cache-reservation errors ("Failed to save: Unable to reserve cache with key setup-python-Linux-arm64"); relies on warm on-disk pip cache.
- **Auth for push:** `TOKEN_FOR_PUSH: GH_PAT || github.token`; commit uses `safe_push.sh` (single call) with per-op 90s git timeout + shallow-deepen/merge fallback; comments reference the prior inline loop whose hang corrupted run 43799911205.
- **External API:** scan mode only runs a lightweight connectivity/debug path (loads `quant_stack_strategy`); `backtest` mode runs `--backtest --days 90` with yfinance data. No retry/backoff.

## Classification: **HARDEN** (with notable ambiguity)
`timeout: 54` over 379 runs (~14%) is high for a 1.1-min-average workflow, which is anomalous. Because scan mode performs almost no heavy work on the happy path, the most plausible explanations for the timeout rate are (a) `backtest`-mode runs (90-day yfinance backtest) exceeding 15 min, (b) self-hosted ARM64 pool contention/queue stalls counted at job start, or (c) an earlier, heavier version of the scan. Recent runs are green, so the condition is at least partially recovered — but 54 timeouts are too many to call benign.

## Recommended hardening
- Confirm the source of the timeouts (backtest-mode vs. runner-pool vs. checkout) before tuning; if backtest mode is the culprit, give it a separate, larger timeout (e.g., 30 min) or split it into its own workflow.
- If self-hosted pool contention is implicated, verify `ACTIONS_RUNNER_LABEL` capacity; consider a hosted fallback for the fast scan path.
- Do not re-enable `setup-python` cache until the ARM64 reservation conflict is resolved (the disabled-cache note documents a past failure mode).

## Evidence notes
- Live log confirmation blocked by invalid `gh` token (HTTP 401). Classification from cached 2026-12-08 run snapshots + YAML.
- High timeout rate + trivial scan path → HARDEN with explicit "investigate source first" caveat.
