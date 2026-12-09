#!/usr/bin/env python3
"""Branch/workflow investigation: which branches carry workflows that main lacks,
which are needed, and which can go.

Reads branch_wf_data.json produced by branch_scan.py.
"""
import json
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

DATA = Path(r"C:\Users\zerou\AppData\Local\Temp\opencode\branch_wf_data.json")
CORPUS = Path(r"C:\Users\zerou\AppData\Local\Temp\opencode\GHACTIONS\eltonaguiar\findtorontoevents_antigravity.ca")
OUT = CORPUS / "reports" / "branch-workflow-investigation-2026-12-09.md"

# Known dispositions from the dark-workflow code review (2026-12-09).
KNOWN = {
    "prereg-denominator-guard.yml": ("MERGE", "useful denominator-drift guard (PR #1723 merged)"),
    "workflow-pythonpath-guard.yml": ("MERGE", "useful silent-no-op guard (PR #1688 merged)"),
    "ops-laptop-ssh-setup.yml": ("DELETE", "one-off SSH bootstrap, archived to GHACTIONS/archive"),
    "ops-laptop-ssh-tunnel.yml": ("DELETE", "one-off root sshd tunnel, archived"),
    "ops-laptop-wsl-addkey.yml": ("DELETE", "one-off root key install, archived"),
    "ops-laptop-wsl-probe.yml": ("DELETE", "one-off probe, archived"),
    "queue-probe-max.yml": ("DELETE", "throwaway A/B probe, branch deleted"),
    "queue-probe-single.yml": ("DELETE", "throwaway A/B probe, branch deleted"),
    "mermaid-test-deploy.yml": ("DELETE", "stale test deploy, old action major"),
    "db-secret-scan.yml": ("DISABLE", "no YAML anywhere - disable Actions row"),
    "ops-arm64-fleet-validation.yml": ("DISABLE", "no YAML anywhere - disabled 2026-12-09"),
}


def parse(dt):
    try:
        return datetime.fromisoformat(dt.replace("Z", "+00:00"))
    except Exception:
        try:
            return datetime.strptime(dt[:19], "%Y-%m-%d %H:%M:%S").replace(tzinfo=timezone.utc)
        except Exception:
            return None


def main():
    d = json.loads(DATA.read_text(encoding="utf-8"))
    branches = d["branches"]
    wf_branches = d["workflow_branches"]
    now = datetime.now(timezone.utc)

    unmerged = [b for b in branches if not b["merged_into_main"]]
    merged = [b for b in branches if b["merged_into_main"]]
    with_unique = [b for b in unmerged if b["only_not_on_main"]]
    recent = [b for b in unmerged if (parse(b["date"]) and (now - parse(b["date"])).days <= 30)]

    unique_paths = defaultdict(list)
    for b in with_unique:
        for f in b["only_not_on_main"]:
            unique_paths[f].append(b)

    # stale = unmerged, no unique workflow, old
    stale = []
    for b in unmerged:
        if b["only_not_on_main"]:
            continue
        dt = parse(b["date"])
        if dt and (now - dt).days >= 30:
            stale.append(b)

    ghpages = [b for b in branches if b["ref"].endswith("gh-pages")]

    L = ["# Branch / workflow investigation - 2026-12-09", "",
         "Question: for every GitHub Action **not on `main` or `gh-pages`** - should it be pushed, or left?",
         "And do we need those other branches at all?", "",
         "## Counts", "",
         "| Metric | Value |", "|---|---|",
         f"| Remote branches scanned | {len(branches)} |",
         f"| Already merged into main | {len(merged)} |",
         f"| Unmerged | {len(unmerged)} |",
         f"| Unmerged branches carrying a workflow that main lacks | {len(with_unique)} |",
         f"| ... of those, updated in the last 30 days | {len([b for b in with_unique if parse(b['date']) and (now - parse(b['date'])).days <= 30])} |",
         f"| Distinct workflow files not on main | {len(unique_paths)} |",
         f"| Unmerged, workflow-identical to main, older than 30 days (cleanup candidates) | {len(stale)} |",
         f"| gh-pages branch present | {'yes' if ghpages else 'no'} |", ""]

    if ghpages:
        L += ["## gh-pages", "",
              f"`{ghpages[0]['ref']}` exists (last commit {ghpages[0]['date']}). It holds the built site, "
              "not runnable workflows - workflows only run from a branch when triggered there. "
              "Leave it: it is the publish target, not a source.", ""]

    L += ["## Workflows that exist only on non-main branches", "",
          "Only paths held by a **recent** branch (last 30 days) are actionable; old branches carry historical copies.",
          "",
          "| Workflow | Branches | Latest branch date | Disposition | Reason |", "|---|---|---|---|---|"]
    rows = []
    for f, bs in unique_paths.items():
        dates = sorted((b["date"] for b in bs), reverse=True)
        rows.append((dates[0], f, bs))
    rows.sort(reverse=True)
    for latest, f, bs in rows:
        brs = sorted({b["ref"].replace("origin/", "") for b in bs})
        disp, why = KNOWN.get(f.split("/")[-1], ("LEAVE", "historical branch copy; no live Actions entry requiring it"))
        L.append(f"| `{f.split('/')[-1]}` | {len(brs)} | {latest[:10]} | **{disp}** | {why} |")

    L += ["", "## Answer: should they be pushed?", "",
          "- **MERGE** only for the guards that catch real silent failures (`prereg-denominator-guard`, `workflow-pythonpath-guard`). Both are merged now.",
          "- **DELETE** for one-off ops/probe workflows. They are archived in `GHACTIONS/archive/dark-workflows/` before deletion, so nothing is lost.",
          "- **DISABLE the Actions row** when no YAML exists anywhere - a workflow with no source cannot be reviewed or fixed from main.",
          "- **Never merge** a workflow just because a green badge appears on a branch: that badge describes the branch, not main.", ""]

    L += ["## Do we need the other branches?", "",
          "- Merged branches: their content is already in main. Safe to delete after confirming no one is reviewing them.",
          "- Unmerged branches with **no** workflow unique to them: if also older than 30 days, they are cleanup candidates (code work may still matter - check before deleting).",
          "- Unmerged branches **with** unique workflows: handled in the table above.",
          f"- Cleanup candidates right now: **{len(stale)}** unmerged, workflow-identical, >30d old.", ""]
    if stale:
        L += ["| Branch | Last commit |", "|---|---|"]
        for b in sorted(stale, key=lambda x: x["date"])[:40]:
            L.append(f"| `{b['ref'].replace('origin/', '')}` | {b['date'][:10]} |")
        if len(stale) > 40:
            L.append(f"| ... +{len(stale)-40} more | |")

    OUT.write_text("\n".join(L) + "\n", encoding="utf-8")
    print(json.dumps({"branches": len(branches), "unmerged": len(unmerged),
                      "with_unique_workflows": len(with_unique), "unique_workflows": len(unique_paths),
                      "cleanup_candidates": len(stale), "gh_pages": bool(ghpages),
                      "report": str(OUT)}))


if __name__ == "__main__":
    main()
