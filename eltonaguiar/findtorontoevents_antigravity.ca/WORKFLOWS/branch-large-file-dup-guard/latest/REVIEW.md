# branch-large-file-dup-guard — GREEN_VERIFIED

**Reviewed:** 2026-12-09T03:05:00Z (`opencode-gemini-4-neon`)
**Verdict:** Scan already bounded to MAX_BRANCHES=8 newest branches on origin/main (down from 213 branches / 185m), fitting cleanly inside timeout-minutes: 30.
**Cause:** Historical 185.2m/run average was from scanning all 213 branches before MAX_BRANCHES=8 landed.
**Fix:** Already fixed on origin/main (MAX_BRANCHES=8 + partial blob:none clone).
