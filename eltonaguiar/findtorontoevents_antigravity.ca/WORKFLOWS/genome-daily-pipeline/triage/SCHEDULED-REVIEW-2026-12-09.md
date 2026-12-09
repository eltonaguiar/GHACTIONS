# Scheduled review - genome-daily-pipeline

- **Event:** schedule · **Quadrant:** Q3 · **Verdict:** `GREEN_VERIFIED`
- **Runs / fail% / avg:** 75 / 13.04 / 26.0 min
- **Last run:** 48219928807 · 2026-12-09T03:50:23Z · branch `main` · conclusion `success`
- **Code (workflow.yml):** held
- **Logs held:** 49 · **sweep severity:** SUSPECT
- **Top signatures:** http_401_403:36, rate_limited:12, failed_step:9, file_not_found:9, timeout:2
- **Longest measured job:** 30.2 min
- **Static defect codes:** HIGH_FAIL, PUSH_TRIGGER_WRITER, CONTINUE_ON_ERROR
- **Flags:** LOG_SUSPECT, MASKED_STEPS, LONG_RUN

## Next action
**REVIEW - masked steps (continue-on-error); surface the real failure**
