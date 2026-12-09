# Review stub — ops-log-audit.yml (CONDITION)

- **Repo / path:** `.github/workflows/ops-log-audit.yml`
- **Trigger:** schedule `5-59/30 * * * *` (every 30 min) + push(ops/log-audit) + workflow_dispatch
- **Run volume:** 376 runs, 3.0 min avg, 1,130 min total
- **CONDITION signature:** `timeout: 77`

## Latest-run evidence
| Run # | Run ID | Created (UTC) | Event | Status | Conclusion |
|---|---|---|---|---|
| 608 | 48167558367 | 2026-12-08 21:38 | schedule | completed | success |
| 607 | 48162667252 | 2026-12-08 21:13 | schedule | completed | success |
| 606 | 48156089622 | 2026-12-08 20:38 | schedule | completed | success |

Recent snapshot runs green.

## YAML facts
- **Runs on:** `[self-hosted, gx10]` (hermes-desktop ownership).
- **timeout-minutes:** 25 (job `arm`), `strategy.fail-fast: false`, matrix `shard: [0,1,2]`.
- **API budget design:** documented to stay within GITHUB_TOKEN's 1,000 req/hr. Reads the repo-level runs feed: up to `MAX_PAGES=30` pages × 100 per shard, strided across 3 shards (~10 calls/shard, ~30/audit).
- **Per-call behavior:** each API GET uses `timeout=45s`; on `HTTPError` it prints `HTTP <code>` and `break`s — **no retry/backoff** on 403/5xx/secondary-rate-limit.
- **Permissions:** `actions: read`, `contents: read` (read-only audit).

## Classification: **HARDEN**
`timeout: 77` out of 376 runs (~20%) is a high, recurring rate for a 3.0-min-average workflow. The most plausible mechanism is the sequential, 45s-per-call API pagination: under GitHub API slowness or throttling, a shard's page loop (10+ sequential calls, each allowed 45s) can stretch well past the 25-min job timeout. The loop currently bails on the first HTTP error with no backoff/retry, so a throttled window is not absorbed. Self-hosted runner availability can also contribute, but the code-level design has a clear hardening gap.

## Recommended hardening
- Add per-call retry-with-backoff on non-2xx (403/429/5xx) instead of `break` (currently it just prints and stops).
- Consider lowering the per-call `timeout=45` (e.g., 20–30s) so a single stalled page can't dominate, and/or reduce `MAX_PAGES`.
- Optionally raise the job timeout to 30–35 min as a safety margin while these land; keep `fail-fast: false`.

## Evidence notes
- Live log confirmation blocked by invalid `gh` token (HTTP 401). Classification from cached 2026-12-08 run snapshots + YAML.
- High timeout incidence → HARDEN, even though the most recent cached run is green.
