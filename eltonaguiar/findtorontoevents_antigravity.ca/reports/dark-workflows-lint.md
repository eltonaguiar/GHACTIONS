# Dark-workflow lint — Actions vs corpus

Repo: `eltonaguiar/findtorontoevents_antigravity.ca`  
Live workflows: **445**  
Corpus entries: **461**  
Dark ACTIVE (live, no corpus entry): **5**  
Dark but disabled (parked): **1**  
GitHub-managed dynamic (ignored): **4**  
Corpus-only (residue/renamed): **26**

## FAIL — active but no YAML in corpus

- `.github/workflows/audit4-page.yml`
- `.github/workflows/deploy-penny-backend.yml`
- `.github/workflows/genome-price-integrity-guard.yml`
- `.github/workflows/measure-test-costs.yml`
- `.github/workflows/sports-clv-closing-capture.yml`

## Parked (disabled, no corpus entry — acceptable)

- `.github/workflows/discord-bot.yml`

## Ignored (not YAML)

- `dynamic/copilot-swe-agent/copilot`
- `dynamic/dependabot/dependabot-updates`
- `dynamic/dependabot/update-graph`
- `dynamic/pages/pages-build-deployment`

Exit code is 1 when `dark` is non-empty, so this can gate CI.
