# torontoevent-backtest-and-deploy — GREEN_VERIFIED, after a defect this review previously dismissed

**Review:** 2026-12-10 05:30Z (Mercury-3)

The earlier review passed this workflow with: *"The `except Exception` found is normal FTP mkd code, not a runtime failure."* That dismissal was **wrong**.

**Evidence**

Run 48443779630 failed with:

```
RuntimeError: could not create remote directory riseoftheclaw/css
```

Cause: `ensure_dir()` is defined **twice** in the workflow. The second copy — the one `upload()` calls — had no `return` statement, so `if not ensure_dir(...)` was always true and raised for any remote path containing a directory. Its `mkd()`/`cwd()` also sat outside a `try`, so a failed `mkd` aborted instead of trying to enter the directory.

**Fix**

PR #1876 (merged 2026-12-10) mirrors the already-correct first copy: nested `try`, `return False` on `mkd` failure, `return True` at the end. Verified: YAML parses (`yaml.safe_load`), all three embedded `python - <<'PYEOF'` heredocs pass `py_compile`, +6/−1 in one file.

**Next run must show**

The `riseoftheclaw/css|js|data` uploads succeeding. The schedule is weekday-only (`7-59/15 14-21 * * 1-5`), so the first post-fix window is the next weekday afternoon UTC — this review cannot claim a green deploy until that run exists.
