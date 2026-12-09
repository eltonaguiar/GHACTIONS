#!/usr/bin/env python3
"""Name and classify every silently-masked step.

A `continue-on-error: true` step reports success to the job even when it fails.
Not every mask is equal: masking a fetch is usually fine, masking a step that
commits, pushes or writes the DB hides a real defect (the class this corpus
exists to find). Classifies each masked step's block as writer / deploy /
notify / fetch / other. No API calls.
"""
import json
import os
import re
import subprocess
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CORPUS = ROOT / "eltonaguiar" / "findtorontoevents_antigravity.ca"
OUT_MD = CORPUS / "reports" / "masked-steps-2026-12-09.md"
OUT_JSON = CORPUS / "reports" / "masked-steps-2026-12-09.json"
# The corpus WORKFLOWS/<slug>/latest/workflow.yml is a SNAPSHOT and drifts from the
# live tree (audit-dashboard: 35 masks in the snapshot vs 8 on origin/main). Read the
# workflow YAML from the target repo's origin/main so the counts describe shipped code.
REPO = Path(os.environ.get("GHA_TARGET_REPO", "C:/Users/zerou/findtorontoevents_antigravity.ca"))
# A bare "git" on this host resolves to a packaged binary that raises WinError 5. Use a real one.
GIT = os.environ.get("GIT_BIN", "C:/Program Files/Git/cmd/git.exe")
_CACHE = {}


def workflow_lines(path: str):
    """YAML lines for .github/workflows/<file>, live (origin/main) first, snapshot second."""
    if path in _CACHE:
        return _CACHE[path]
    try:
        r = subprocess.run([GIT, "-C", str(REPO), "show", f"origin/main:{path}"],
                           capture_output=True, text=True, encoding="utf-8",
                           errors="replace", timeout=60)
        if r.returncode == 0 and r.stdout.strip():
            _CACHE[path] = (r.stdout.splitlines(), "origin/main")
            return _CACHE[path]
    except Exception:
        pass
    return None, None

STEP = re.compile(r"^(\s*)-\s+(?:name|run|uses|id):")
NAME = re.compile(r"^\s*-\s+name:\s*(.+?)\s*$")
COE = re.compile(r"^\s*continue-on-error:\s*true\s*(#.*)?$")
ANNOT = re.compile(r"::(warning|error|notice)")
SILENT_OK = re.compile(r"#\s*silent-ok")

CLASSES = [
    ("writer", re.compile(r"git (add|commit|push|tag)|safe_push|safe_commit_push|mysql\.connector|pymysql|"
                          r"\bINSERT\b|\bUPDATE\b|\.to_sql|json\.dump|open\([^)]*['\"][wa]|Path\([^)]*\)\.write|"
                          r"write_text|to_csv|to_json", re.I)),
    ("deploy", re.compile(r"\bftp\b|ftplib|deploy|rsync|\bscp\b|gh-pages|pages", re.I)),
    ("notify", re.compile(r"discord|webhook|slack|telegram", re.I)),
    ("fetch", re.compile(r"curl|wget|yfinance|requests\.|urllib|gh api|http", re.I)),
]

RISK = {"writer": "HIGH", "deploy": "HIGH", "notify": "LOW", "fetch": "LOW", "other": "MED"}


def classify(block: str) -> str:
    for name, rx in CLASSES:
        if rx.search(block):
            return name
    return "other"


def main():
    idx = json.loads((CORPUS / "INDEX.json").read_text(encoding="utf-8"))
    wfs = {w["slug"]: w for w in idx["workflows"]}
    rows = defaultdict(list)
    annotated = 0
    live = 0
    snapshot = 0

    for slug in sorted(wfs):
        path = wfs[slug].get("path") or f".github/workflows/{slug}.yml"
        lines, source = workflow_lines(path)
        if lines is None:
            p = CORPUS / "WORKFLOWS" / slug / "latest" / "workflow.yml"
            if not p.is_file():
                continue
            lines = p.read_text(encoding="utf-8", errors="ignore").splitlines()
            snapshot += 1
        else:
            live += 1
        # step blocks
        starts = [i for i, l in enumerate(lines) if STEP.match(l)]
        starts.append(len(lines))
        for a, b in zip(starts, starts[1:]):
            block = lines[a:b]
            if not any(COE.match(l) for l in block):
                continue
            name = "(unnamed)"
            for l in block:
                m = NAME.match(l)
                if m:
                    name = m.group(1).strip('"\'')[:90]
                    break
            joined = "\n".join(block)
            if ANNOT.search(joined) or any(SILENT_OK.search(l) for l in block):
                annotated += 1
                continue
            cls = classify(joined)
            rows[slug].append({"step": name, "line": a + 1, "class": cls, "risk": RISK[cls]})

    total = sum(len(v) for v in rows.values())
    by_class = defaultdict(int)
    for v in rows.values():
        for s in v:
            by_class[s["class"]] += 1
    high = [(slug, s) for slug, v in rows.items() for s in v if s["risk"] == "HIGH"]

    OUT_JSON.write_text(json.dumps(
        {"generated_at": "2026-12-09",
         "workflows_with_masked_steps": len(rows), "masked_steps": total,
         "annotated_steps": annotated, "by_class": dict(by_class),
         "yaml_source": {"origin/main": live, "corpus_snapshot": snapshot},
         "high_risk_count": len(high), "by_workflow": rows}, indent=1), encoding="utf-8")

    L = ["# Masked steps - 2026-12-09", "",
         f"**{total}** unannotated `continue-on-error: true` steps across **{len(rows)}** workflows "
         f"({annotated} more are annotated or `# silent-ok`). "
         f"YAML read from origin/main for {live} workflows ({snapshot} snapshot fallbacks).", "",
         "| Class | Count | Risk |", "|---|---|---|"]
    for k, v in sorted(by_class.items(), key=lambda kv: -kv[1]):
        L.append(f"| {k} | {v} | {RISK[k]} |")
    L += ["", "A masked **writer/deploy** hides a real defect. A masked fetch/notify is usually fine.",
          "", "## HIGH risk first (writer / deploy)", "",
          "| Workflow | Step | Line | Class |", "|---|---|---|---|"]
    for slug, s in high[:60]:
        L.append(f"| `{slug}` | {s['step']} | {s['line']} | {s['class']} |")
    if len(high) > 60:
        L.append(f"| ... +{len(high)-60} more in JSON | | | |")
    L += ["", "## All workflows", "", "| Workflow | N | HIGH | Classes |", "|---|---|---|---|"]
    for slug, steps in sorted(rows.items(), key=lambda kv: -sum(1 for s in kv[1] if s["risk"] == "HIGH")):
        nhigh = sum(1 for s in steps if s["risk"] == "HIGH")
        cls = ", ".join(sorted({s["class"] for s in steps}))
        L.append(f"| `{slug}` | {len(steps)} | {nhigh} | {cls} |")
    OUT_MD.write_text("\n".join(L) + "\n", encoding="utf-8")
    print(json.dumps({"workflows": len(rows), "masked": total, "annotated": annotated,
                      "by_class": dict(by_class), "high_risk": len(high),
                      "top_high": [(s, x["step"]) for s, x in high[:5]],
                      "report": str(OUT_MD)}))


if __name__ == "__main__":
    main()
