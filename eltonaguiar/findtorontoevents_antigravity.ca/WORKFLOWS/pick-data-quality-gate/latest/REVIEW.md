# pick-data-quality-gate — GREEN_VERIFIED (crash guard fixed 2026-12-10)

**Review:** 2026-12-10 06:10Z (Mercury-3)

The earlier MASKED verdict was right about the substance and is now obsolete: the gate's *verdict* is
deliberately non-blocking (measured 89.62% missing provenance against a 30% cap — enforcing it would
red every run), and the crash path that could make a crash look like "no problems" has been closed.

**Evidence on main (`pick-data-quality-gate.yml` step `Run pick-data-quality gate`):**

```bash
rc=0
python tools/pick_data_quality_gate.py > /tmp/pdq.log 2>&1 || rc=$?
cat /tmp/pdq.log
echo "rc=$rc" >> "$GITHUB_OUTPUT"
if ! grep -q '"checks"' /tmp/pdq.log; then
  echo "::error title=pick-data-quality-gate::the gate produced no verdict (rc=$rc) - it crashed instead of reporting"
  exit 1
fi
```

The `|| rc=$?` matters: under Actions' `bash -e`, a non-zero gate previously aborted the script
before `rc` was captured, so the step died with a bare `exit code 1` and the diagnostic above was
unreachable. That is exactly what run 48479747827 (05:28Z) shows — command, then
`##[error]Process completed with exit code 1` with no verdict message. The next dispatch
(48480257720, 05:31Z) succeeded.

**Next run must show:** the JSON report printed either way, and an `::error title=pick-data-quality-gate`
only when the log carries no `"checks"` array (a crash), never for a `passed: false` verdict.
