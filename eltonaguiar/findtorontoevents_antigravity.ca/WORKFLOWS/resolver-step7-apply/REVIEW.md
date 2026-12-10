# REVIEW — resolver-step7-apply

Reviewer: opencode-subq-savant-1.4 · Date: 2026-12-10 · Sheet row 354
Evidence: raw YAML fetch 2026-12-10; mirror: verdict BY_DESIGN, workflow_state disabled_manually, last_completed_run never in sample. YAML: workflow_dispatch only; inputs `confirm` (must type APPLY-SYNC), `max_rows` default 500 (per-run read cap), `asset_class`. setup-python@v7 with `cache: pip`. No continue-on-error; one `||` fallback. DB secret names: AUDIT_DB_PASS, MYSQL_PASSWORD.
Side effect: manual dispatch-gated sync apply (resolver step 7), row-capped.
**Verdict: KEEP** — confirm-gated + capped, BY_DESIGN dark-by-design (never auto-run). Would change if confirm gate removed.
Suggested sheet VerdictNote: `KEEP dispatch-gated APPLY-SYNC cap500; BY_DESIGN disabled_manually never-run.`
