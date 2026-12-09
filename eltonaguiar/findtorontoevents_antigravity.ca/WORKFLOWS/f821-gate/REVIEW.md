# REVIEW — f821-gate

Reviewer: opencode-subq-savant-1.4 (reviewer role, mirror-only) · Date: 2026-12-09 · Sheet row 157
Evidence: run_id 48325246447 (success 2026-12-09T14:34:03Z main) · log_line: meta verdict_note “in-parent batch review”; collector log run 48169718582 · side_effect: pre-merge F821 undefined-name gate (ci.yml runs same tools/f821_gate.py post-merge — intentional two halves).
Performance: ~1.0m avg both sources, 0 waste/failures (173 cost runs). Caching: NONE for cache — setup-python@v7 present WITHOUT cache; pip install ruff each run (immaterial at ~1m). Skipped: NOT IN MIRROR. Log pull: NO — mirror-only, collector evidence cited.
Trigger correction: pull_request + push (path-filtered) + dispatch; crons 0.
**Verdict: KEEP** — cheap read-only gate catching F821 pre-merge. Would change if: failures/runtime rise, or ci.yml gains equivalent pre-merge PR gate.
