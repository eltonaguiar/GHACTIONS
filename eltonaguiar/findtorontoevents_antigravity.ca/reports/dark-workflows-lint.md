# Dark-workflow lint — Actions vs corpus

Repo: `eltonaguiar/findtorontoevents_antigravity.ca`  
Live workflows: **435**  
Corpus entries: **455**  
Dark ACTIVE (live, no corpus entry): **0**  
Dark but disabled (parked): **0**  
GitHub-managed dynamic (ignored): **4**  
Corpus-only (residue/renamed): **24**

## PASS

Every active non-dynamic workflow has a corpus entry.

## Ignored (not YAML)

- `dynamic/copilot-swe-agent/copilot`
- `dynamic/dependabot/dependabot-updates`
- `dynamic/dependabot/update-graph`
- `dynamic/pages/pages-build-deployment`

Exit code is 1 when `dark` is non-empty, so this can gate CI.
