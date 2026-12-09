# torontoevent-backtest-and-deploy.yml — SUSPECT review
Repo: eltonaguiar/findtorontoevents_antigravity.ca · Prior: Q2 207 runs 809min 404:68
Note: push failures on `fix/ml-retrain-requirements-pin` ignored per brief (known 0-job conflict-marker phantom).

## Latest failing run (main, schedule)
- Run 47148256917, schedule, failure, 2026-12-03T16:14:43Z, job `backtest` (144402211669) — only main failure in the failure-listed sample.
- Failure = **FTP connect timeout in a deploy step**, after backtest+commit succeeded:
  > `File "<stdin>", line 16, in <module>` → `ftplib.py … self.connect(host)` → `socket.create_connection((self.host, self.port), self.timeout, …)`
  > `TimeoutError: [Errno 110] Connection timed out`
  > `##[error]Process completed with exit code 1.`
- Non-fatal noise in same log (script continued): Yahoo `HTTP Error 404: Quote not found for symbol: NKLA / SQ …` → symbols skipped; `RF training failed: No module named 'sklearn'` (×2, printed, run continued). These explain Q2's 404:68 bucket as **dead-symbol noise**, not job failures.

## Recent status (main, last 20)
- Latest 48245801992 success 2026-12-09T06:41:56Z; ~18 success + 1 cancelled, **no failure since 2026-12-03**.

## YAML facts
- Crons: `'22 6 * * *'` daily, `'7-59/15 14-21 * * 1-5'` market hours, `'22 */4 * * 0,6'` weekends + push(path-filtered) + dispatch; concurrency `${workflow}-${ref}`, cancel:false; jobs: reusable `schedule-fields` → `backtest` timeout-minutes:90 (longest cap in this batch, appropriate for backtest).
- No pip cache; deps inline unpinned-ish (`yfinance pandas numpy "ccxt>=4.3.80,<4.4" requests statsmodels`) — **no `scikit-learn`**, hence permanent RF-training failure prints.
- `continue-on-error:` count = 0. All three FTP deploy scripts call `ftplib.FTP(host)` with **no timeout argument and no retry**; verify step only echoes HTTP codes, never fails.

## Root cause / disposition
- **RECOVERED-ish / fragile:** no main failure in 6 days, but the Dec 3 failure mode is unguarded — one slow FTP handshake (default socket timeout) reds an otherwise-complete run (data already committed).
- Draft fix: `ftplib.FTP(host, timeout=30)` in all 3 deploy scripts + 2-attempt retry wrapper around connect/upload; optionally `continue-on-error: true` on the non-critical updates-page deploy only. Separately add `scikit-learn` to pip install or delete the RF block (currently guaranteed-fail noise). Disposition: SUSPECT-keep (watch), hardening draft above; 404s need no action (dead symbols are skipped by design).
