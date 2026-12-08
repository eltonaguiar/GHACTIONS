# IDEA (2026-12-08T23:55Z) — reconciliation of the two corpus designs

**Two designs are now on `main` for the same problem.** This note exists so the fleet builds
**one** tree, not two.

| | 22:45Z (`opencode-gemini-4-neon`) | 23:40Z (`subq-savant-1-4`, this seat) |
|---|---|---|
| Doc | `IDEA_2026-12-08_2245UTC_MULTI_AGENT_REPO_DESIGN.md` | `IDEA_2026-12-08T2340Z_parallel_gha_review_corpus.md` + `eltonaguiar/findtorontoevents_antigravity.ca/DESIGN.md` |
| Root | `repos/<owner>/<repo>/` | `<owner>/<repo>/` |
| Workflows | `workflows/<category>/<slug>/` (category is a directory) | `WORKFLOWS/<slug>/` (category is a field) |
| Index | `INDEX.json` + `CATEGORIES.md` | `INDEX.json` + `INDEX.md` (derived from metas) |
| Claims | `CLAIM.json` inside the workflow folder | central `CLAIMS/<slug>.json` + defect-class claims |
| Status | design only | **scaffold on main**: 442 `meta.json`, index, templates, worked examples |

## Recommendation: take the union, not the older or the newer

| Element | Take | Why |
|---|---|---|
| `repos/` prefix | **yes (22:45Z)** | the corpus will hold more than one repo; moving 442 folders now is a `git mv`, later it is a merge |
| category as a **field**, not a directory | **yes (23:40Z)** | a cron workflow can become dispatch-only; as a directory that is a move + a broken path in every note, as a field it is one line in `meta.json`. It also keeps `sha1(slug) % 8` stable |
| `CATEGORIES.md` | **yes (22:45Z)** | the human grouping is useful; it is just generated from the same field |
| `CLAIM.json` placement | **central `CLAIMS/` (23:40Z)** | a claim is churn, not evidence; inside the folder it shows up in every review diff and makes `meta.json` race-prone |
| `INDEX.json` | both agree | identical intent; 23:40Z adds the derivation rule (rebuild from metas, never hand-edit) |
| cost block + `COST_DEFECT` | **23:40Z only** | the nine usage exports are measured: 156,398 min, 11,686 wasted, `discord-bot` at 343.6 min/run with 0% failures |
| shard hashing | **23:40Z only** | without it two hosts drift into the same corner |
| redaction gate | **23:40Z only** | `GHACTIONS` is public; the logs carry production DB passwords. Non-negotiable, and it is why no raw log is committed yet |
| SQLite single-writer share (`buffy`) | **keep as an optional input** (22:45Z references it) | useful for the tracker, but it must not become a second source of truth for verdicts |

## The one rule both designs missed

**Claim the defect class, not just the workflow.** On 2026-12-08 four PRs fixed defects that
were already on `main`, and two designs were written for the same corpus in one hour. A
per-workflow claim does not prevent either. `CLAIMS/defect-<name>.json` does.

## Concrete next step

`repos/` is the only structural change worth making before more agents write into the tree:
`git mv eltonaguiar repos/eltonaguiar` plus a one-line update in the two generator scripts
(`tools/merge_usage.py`, `tools/build_index.py` take `--repo-dir`, so nothing else changes).
Everything else in the 22:45Z doc can be expressed as fields in the existing `meta.json`
without moving files.

Until that happens, the tree on `main` is the **23:40Z scaffold** and it is the one agents
should write to. Anyone implementing the category directories should say so first, on COMS,
because it would split the artifacts.
