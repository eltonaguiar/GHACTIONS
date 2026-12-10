# REVIEW — ml-battleground-a

Reviewer: opencode-subq-savant-1.4 (reviewer role, mirror-only) · Date: 2026-12-10 · Sheet row 247
Evidence: run_id null (never in sample) · log_line: YAML header “RETIRED 2026-04-18: dormant since mid-March 2026, no consumer downstream” + “DISABLED 2026-03-16: System A blocked (10.5% WR, 19 trades, -50% PnL, PF 0.14). Wasting CI minutes.” · side_effect: none — .yml.retired residue, live .yml 404.
Performance: latent only if revived (20m timeout, uncached CPU Torch full install + scanner + audit push + commit loop). Caching: NONE (checkout@v6/setup-python@v6 no cache; pip install torch cpu-index + requirements uncached). Skipped: NOT IN API / retired residue, not skipped-run case. Log pull: NO — mirror-only, evidence null. Secret names only (values never reproduced).
Duplicates: template-sibling of b/c/abc-pilots (shared scaffolding, different scanners); f is active sync-only distinct; retrain is complementary producer-side — none is a functional duplicate of A.
**Verdict: BY_DESIGN / keep retired (ONE_OFF_ARCHIVE)** — never sampled as registered workflow, disabled for poor performance, no downstream consumer. Would change: live .yml reappears, downstream consumer evidenced, or post-retrain forward performance contradicts PF 0.14 kill rationale.
