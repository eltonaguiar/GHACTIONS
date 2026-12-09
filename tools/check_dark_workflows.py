#!/usr/bin/env python3
"""Fail if GitHub Actions lists a workflow with no YAML in the corpus.

Usage:
  python tools/check_dark_workflows.py                 # live API (needs gh auth)
  python tools/check_dark_workflows.py --snapshot f.json  # offline pages snapshot
  python tools/check_dark_workflows.py --repo eltonaguiar/findtorontoevents_antigravity.ca

Exit 1 when a non-dynamic workflow is live but absent from the corpus index.
"""
import argparse, json, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CORPUS_INDEX = ROOT / "eltonaguiar" / "findtorontoevents_antigravity.ca" / "INDEX.json"
REPORT = ROOT / "eltonaguiar" / "findtorontoevents_antigravity.ca" / "reports" / "dark-workflows-lint.md"


def live_workflows(repo, snapshot=None):
    if snapshot:
        pages = json.loads(Path(snapshot).read_text(encoding="utf-8"))
        return [w for p in pages for w in p.get("workflows", [])]
    out = subprocess.run(
        ["gh", "api", f"repos/{repo}/actions/workflows?per_page=100", "--paginate", "--slurp"],
        capture_output=True, text=True, check=True).stdout
    pages = json.loads(out)
    return [w for p in pages for w in p.get("workflows", [])]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default="eltonaguiar/findtorontoevents_antigravity.ca")
    ap.add_argument("--snapshot")
    a = ap.parse_args()

    corpus = {w["path"] for w in json.loads(CORPUS_INDEX.read_text(encoding="utf-8"))["workflows"]}
    live = live_workflows(a.repo, a.snapshot)
    unknown = [w for w in live
               if not w["path"].startswith("dynamic/") and w["path"] not in corpus]
    # A disabled dark workflow is intentionally parked, not a gap. Only ACTIVE dark fails.
    dark = sorted(w["path"] for w in unknown if w.get("state") != "disabled_manually")
    parked = sorted(w["path"] for w in unknown if w.get("state") == "disabled_manually")
    dynamic = sorted(w["path"] for w in live if w["path"].startswith("dynamic/"))
    residue = sorted(p for p in corpus if p not in {w["path"] for w in live})

    lines = ["# Dark-workflow lint — Actions vs corpus", "",
             f"Repo: `{a.repo}`  ",
             f"Live workflows: **{len(live)}**  ",
             f"Corpus entries: **{len(corpus)}**  ",
             f"Dark ACTIVE (live, no corpus entry): **{len(dark)}**  ",
             f"Dark but disabled (parked): **{len(parked)}**  ",
             f"GitHub-managed dynamic (ignored): **{len(dynamic)}**  ",
             f"Corpus-only (residue/renamed): **{len(residue)}**", ""]
    if dark:
        lines += ["## FAIL — active but no YAML in corpus", ""]
        lines += [f"- `{p}`" for p in dark]
    else:
        lines += ["## PASS", "", "Every active non-dynamic workflow has a corpus entry."]
    if parked:
        lines += ["", "## Parked (disabled, no corpus entry — acceptable)", ""]
        lines += [f"- `{p}`" for p in parked]
    if dynamic:
        lines += ["", "## Ignored (not YAML)", ""] + [f"- `{p}`" for p in dynamic]
    lines += ["", "Exit code is 1 when `dark` is non-empty, so this can gate CI."]
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(json.dumps({"live": len(live), "corpus": len(corpus),
                      "dark": len(dark), "dynamic": len(dynamic),
                      "report": str(REPORT)}))
    sys.exit(1 if dark else 0)


if __name__ == "__main__":
    main()
