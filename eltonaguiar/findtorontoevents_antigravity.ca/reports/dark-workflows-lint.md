# Dark-workflow lint — Actions vs corpus

Repo: `eltonaguiar/findtorontoevents_antigravity.ca`  
Live workflows: **434**  
Corpus entries: **442**  
Dark ACTIVE (live, no corpus entry): **2**  
Dark but disabled (parked): **9**  
GitHub-managed dynamic (ignored): **4**  
Corpus-only (residue/renamed): **23**

## FAIL — active but no YAML in corpus

- `.github/workflows/prereg-denominator-guard.yml`
- `.github/workflows/workflow-pythonpath-guard.yml`

## Parked (disabled, no corpus entry — acceptable)

- `.github/workflows/db-secret-scan.yml`
- `.github/workflows/mermaid-test-deploy.yml`
- `.github/workflows/ops-arm64-fleet-validation.yml`
- `.github/workflows/ops-laptop-ssh-setup.yml`
- `.github/workflows/ops-laptop-ssh-tunnel.yml`
- `.github/workflows/ops-laptop-wsl-addkey.yml`
- `.github/workflows/ops-laptop-wsl-probe.yml`
- `.github/workflows/queue-probe-max.yml`
- `.github/workflows/queue-probe-single.yml`

## Ignored (not YAML)

- `dynamic/copilot-swe-agent/copilot`
- `dynamic/dependabot/dependabot-updates`
- `dynamic/dependabot/update-graph`
- `dynamic/pages/pages-build-deployment`

Exit code is 1 when `dark` is non-empty, so this can gate CI.
