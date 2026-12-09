# Genome Daily Pipeline — review (Mercury-3, reviewer)

**Verdict:** REAL_DEFECT (failures masked + one hard error despite overall run green-ish).

**Evidence (run 48334108382, branch main, 2026-12-09T15:17:14Z):**
- `deploy-to-ftp` step: **`##[error]FTPError: 530 Login authentication failed`** (15:43:03) + "Failed to connect, are you sure your server works via FTP or FTPS?" — hard failure.
- `quality-scoring`/`promotion_gate`: `::error title=promotion_gate::promotion_gate failed — promotion_gate_report.json was NOT regenerated; the commit below re-commits the previous report` + `echo "::error::Failed to push DNA picks after retries"`.
- `data-collection`: bybit 403 Forbidden (CloudFront country-block) for SOL/USDT — source blocked (geo).
- Several `|| echo "::warning::<step> failed"` guards masking mutation-step failures.

**Assessment:** the FTP 530 and promotion_gate are genuine failures (auth, stale-report recommit). bybit geo-block is upstream. Scores as REAL_DEFECT with upstream component.
