# protected-path-guard — FIXED (base unbound) + verified

**Review:** 2026-12-08 22:27:04
**Fix:** PR #1725 (commits f5298b50770a, merged 2026-12-09T03:24Z)
**Root cause:** In the pull_request branch the script referenced `$base` inside the
merge-base-resolution block before `base="$event_base"` was assigned → "base:
unbound variable" (observed on run #48208713700, and historically on many PR runs).
**Change:** set `base="$event_base"` inside both the PR and push branches before
any use; also removed the duplicate `PYTHONPATH` key in master-picks-health.yml
(triggered actionlint).

**Validation run:** protected-path-guard #48220671416 (push, sha f5298b507) —
**completed SUCCESS**. Fix verified live on main.
**Related:** PR #1726 (complementary cleanup deleting the dead merge-base block)
is open but has 1 failing check; not required once #1725 landed.
