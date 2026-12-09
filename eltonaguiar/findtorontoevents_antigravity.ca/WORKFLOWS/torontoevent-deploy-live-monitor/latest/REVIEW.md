# torontoevent-deploy-live-monitor — RED (P0 credential leak; fix merged, rotation pending)
**Review:** 2026-12-08 22:36:14 (in-parent, gzip archival-log evidence)
**Verdict:** RED — P0 security: FreeCrypto/Finnhub API keys were committed as literal strings into generated db_config.php and deployed via FTP; key material present in run logs.
**Evidence:** archived logs 45783521621 (11-26) and 45863559272 / 48164839549 (12-08) contain the literal key assignments in generated PHP; also confirmed by earlier deep review.
**Current state:** workflow now reads secrets (fix merged 2026-12-08); runs green. KEY ROTATION still required — old keys are exposed in history.
**Next run must show:** no literal key material in generated config/logs; secrets-only.
