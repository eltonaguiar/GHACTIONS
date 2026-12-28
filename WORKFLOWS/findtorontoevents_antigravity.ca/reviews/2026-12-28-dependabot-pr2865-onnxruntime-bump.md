# Dependabot PR #2865 review — onnxruntime 1.16.0 → 1.32.0

- Date: 2026-12-28
- Repo: eltonaguiar/findtorontoevents_antigravity.ca
- PR: #2865 "deps(pip): bump onnxruntime from 1.16.0 to 1.32.0"
- Base: main, head: dependabot/pip/onnxruntime-1.32.0
- Verdict: **APPROVE** (LOW risk in CI; MEDIUM-LOW for the live consumer)
- Merge: owner's call; this seat did not merge.

## What the PR changes

Single file, single line (`gh pr diff 2865`):

```
trading_system/requirements.txt
- onnxruntime==1.16.0
+ onnxruntime==1.32.0
```

## Why green CI proves nothing here

PR checks at review time: `guard` pass, `Gitleaks PR diff scan` pass,
`Gitleaks tree + recent commits scan` skipped. No tests run for this PR, so
the check marks only say the path guard and secret scan accepted the diff.

## Independent checks (all run against current main, FETCH_HEAD of a depth-1 fetch)

1. **No Python code imports onnxruntime.**
   `git grep -n -E '^\s*(import|from)\s+onnxruntime' FETCH_HEAD -- '*.py'` → no
   matches. The only code-adjacent mention is a docstring upgrade-path comment
   in `alpha_engine/pattern_cnn_lite.py:11` ("Add onnxruntime to CI pip install"),
   i.e. a hypothetical future use, not a live import. Other mentions are docs,
   a research markdown file, a WIRED_IN inventory, and the
   `KIMI_CLAW_RESEARCH_FEB162026/trading_system/requirements.txt` copy.
2. **No workflow installs this requirements file.**
   `git grep -n 'trading_system/requirements' FETCH_HEAD -- .` matches only
   docs/memory/inventory files, never `.github/workflows` (same finding as
   `updates/2026-12-12-security-dependency-bumps.md`).
3. **The one real consumer is Dockerised on Python 3.11.**
   `trading_system/docker/Dockerfile.base` is `python:3.11-slim` (builder and
   runtime stages).
4. **onnxruntime 1.32.0 still supports Python 3.11.**
   PyPI metadata: `requires_python >=3.11`, classifiers 3.11/3.12/3.13/3.14
   (1.16.0 had no `requires_python` floor). A
   `onnxruntime-1.32.0-cp311-cp311-manylinux_2_28_x86_64.whl` exists on PyPI,
   so the 3.11-slim image has a matching wheel (Debian bookworm glibc 2.36 >
   manylinux_2_28).

## Caveat

1.16.0 → 1.32.0 spans 16 minor releases; API/behavior changes are possible for
the live trading process even though nothing in this repo imports the package.
Recommended before deploy: `pip install -r trading_system/requirements.txt` in
a Python 3.11 venv and run the trading system's own smoke test.

## Not done

- No merge (owner's call).
- Other open dependabot PRs (#2868, #2867, #2866, #2864, #2863) not reviewed in this tick.
