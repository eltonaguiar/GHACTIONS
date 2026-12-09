#!/usr/bin/env python3
"""Name every silently-masked step in the scheduled workflows.

A `continue-on-error: true` step reports success to the job even when it fails.
The review flags MASKED_STEPS per workflow; this lists WHICH step, by name, so a
reviewer can decide: annotate, add `# silent-ok:`, or remove the mask.
No API calls.
"""
import json
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CORPUS = ROOT / "eltonaguiar" / "findtorontoevents_antigravity.ca"
OUT_MD = CORPUS / "reports" / "masked-steps-2026-12-09.md"
OUT_JSON = CORPUS / "reports" / "masked-steps-2026-12-09.json"

NAME = re.compile(r"^\s*-\s+name:\s*(.+?)\s*$")
COE = re.compile(r"^\s*continue-on-error:\s*true\s*(#.*)?$")
ANNOT = re.compile(r"::(warning|error|notice)")
SILENT_OK = re.compile(r"#\s*silent-ok")


def main():
    idx = json.loads((CORPUS / "INDEX.json").read_text(encoding="utf-8"))
    wfs = {w["slug"]: w for w in idx["workflows"]}
    rows = defaultdict(list)
    annotated = 0

    for slug in sorted(wfs):
        p = CORPUS / "WORKFLOWS" / slug / "latest" / "workflow.yml"
        if not p.is_file():
            continue
        lines = p.read_text(encoding="utf-8", errors="ignore").splitlines()
        cur = "(unnamed)"
        for i, line in enumerate(lines):
            m = NAME.match(line)
            if m:
                cur = m.group(1).strip('"\'')[:90]
            if COE.match(line):
                # look ahead 3 lines for an annotation / silent-ok
                near = "\n".join(lines[i:i + 4])
                if ANNOT.search(near) or SILENT_OK.search(line):
                    annotated += 1
                    continue
                rows[slug].append({"step": cur, "line": i + 1})

    total = sum(len(v) for v in rows.values())
    OUT_JSON.write_text(json.dumps(
        {"generated_at": "2026-12-09",
         "workflows_with_masked_steps": len(rows), "masked_steps": total,
         "annotated_steps": annotated, "by_workflow": rows}, indent=1), encoding="utf-8")

    L = ["# Masked steps - 2026-12-09", "",
         f"**{total}** unannotated `continue-on-error: true` steps across "
         f"**{len(rows)}** workflows ({annotated} more are annotated or `# silent-ok`).", "",
         "A masked step that fails is reported as success. For each: add an explicit",
         "`::warning`, add `# silent-ok: <reason>` if it is truly optional, or remove the mask.", "",
         "| Workflow | N | Steps |", "|---|---|---|"]
    for slug, steps in sorted(rows.items(), key=lambda kv: -len(kv[1])):
        names = ", ".join(s["step"] for s in steps[:10])
        L.append(f"| `{slug}` | {len(steps)} | {names}{' ...' if len(steps) > 10 else ''} |")
    OUT_MD.write_text("\n".join(L) + "\n", encoding="utf-8")
    print(json.dumps({"workflows": len(rows), "masked": total, "annotated": annotated,
                      "top": sorted(((len(v), k) for k, v in rows.items()), reverse=True)[:5],
                      "report": str(OUT_MD)}))


if __name__ == "__main__":
    main()
