# REVIEW — deploy-movieshows-all

Reviewer: opencode-subq-savant-1.4 (reviewer role, fresh claim) · Date: 2026-12-10 · Sheet row 130
Evidence: run_id 48200469198 (success 2026-12-09T01:06:05Z main) · log_line: mirror GREEN_VERIFIED · side_effect: sequential FTP upload MS1/MS2/MS3 full sets to 3 domains with per-file size verification + ratings init/row-count oracle + 403 credential checks; concurrency movies-database-refresh queue:max (comment cites 6 replaced/lost queued runs 2026-12-08 — queueing chosen deliberately).
Performance: avg 2.0m cost (33 runs, 0% fail, 0 wasted); tracker 6 runs 0 fail avg 2.39m. Caching: NONE (checkout only, stdlib inline python; every run re-uploads full sets size-checked not delta'd). Skipped: NOT IN MIRROR as counts (disabled_manually + dispatch-only = runs only when fired). Log pull: NO — mirror-only (last success).
Trigger correction: workflow_dispatch only, crons 0, mirror disabled_manually (sheet schedule stale). deploy-movieshows3 split not in mirror (404).
**Verdict: KEEP** — canonical combined deploy with cross-domain/version consistency gates the MS2-only split lacks; superset not duplicate. Would change: failed recent run, splits become routine path making -all redundant, or FTP flakiness in triple-upload.
