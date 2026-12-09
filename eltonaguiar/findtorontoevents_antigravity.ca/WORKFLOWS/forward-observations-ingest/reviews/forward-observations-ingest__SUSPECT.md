# Review stub - forward-observations-ingest.yml (SUSPECT)

**State:** RECOVERED - latest schedule run green. Historical `404` (2) is the read-endpoint/cohort cache signature the YAML was explicitly hardened against (WAF 412 / 404 on the 50webs host). The workflow is heavily documented and self-healing.

## Trigger / schedule
- `on`: schedule cron `'41 */6 * * *'` (every 6h) + `workflow_dispatch`.

## YAML facts
- Concurrency: `group: forward-observations-ingest`, `cancel-in-progress: false`.
- `timeout-minutes: 20`.
- Permissions: `contents: write`.
- Checkout `ref: main`, `fetch-depth: 1`; setup-python 3.11; pip `pymysql`.
- Uses `FORWARD_READ_URL` (`.../_fwd_read_tmp.php`) + `DB_SCRIPT_TOKEN`; DB password not used from runner (host-level ACL).
- Steps: deploy read endpoint via lftp (injects token/password, fails closed on placeholder), ping endpoint (must be 200), warm server-side cohort cache (`continue-on-error: true`, WAF 412 mitigation), ingest honest cohort (limit 50, 404/412-safe paging), commit ledger (data-only, `[skip ci]`, retry x3), forward-growth watchdog (B3), summarize health (asserts ledger non-empty).

## Cost / reliability (ledger)
- 48 runs, 55 total min, ~1.1 min avg; historical `404:2`. Latest green.

## Evidence - current status
- Latest schedule run `48200028339` `success` 2026-12-09T00:53:23Z.
- Cached triage lists no current failing step; the `404:2` aligns with the documented read-endpoint/cohort cache path that uses `continue-on-error` + fallback.

## Root cause / disposition
- The `404` signature maps to the read endpoint/cohort cache being cold or the 50webs host serving 404 before the paged ingest can read (the YAML's own comments: "HTTP 412: denied by modsecurity" for large responses; DEFAULT_LIMIT reduced 4000→50). The guard steps (`continue-on-error`, cold-cache fallback to live query, commit moved above the watchdog) are the fix.
- This is one of the best-documented and most self-hardened workflows in the set; the commit-above-watchdog ordering fixes the historical "ingest SUCCESS → watchdog FAILURE → commit SKIPPED" data-loss class.
- **Disposition: KEEP.** Green. No change required. The only residual risk is the WAF/cache path returning 404 again; the fallbacks make it non-fatal by design.
