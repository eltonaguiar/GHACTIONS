#!/usr/bin/env python3
"""Measure inline scripting inside workflow YAML and fail when it grows.

Why this exists
---------------
On 2026-12-09 the estate carried **26,949 lines inside `run:` blocks** across 417 workflow files,
**16,154** of them python-ish. The single largest is `audit-dashboard.yml` ->
"Deploy to all 3 FTP sites (sequential, per-target verified)" at **815 lines** - 38% of a 2,143-line
workflow, and the step that takes ~62 minutes and makes that group's utilisation ratio >= 1.

That code is invisible to the repo's own Python gates: `f821-gate.yml` and ruff glob `**.py`, which
does not match a YAML run block. So the biggest program in the deploy path is un-linted, un-importable
and un-testable, and every edit lands in a 130 KB YAML file.

This check cannot refactor a live FTP deploy safely, so it does the next best thing: it makes the debt
measurable and stops it growing. Blocks above the threshold are baselined with a reason; a new oversized
block, or a baselined one that grows, fails the build.

Definitions (a count without one is not a number):
  block       a `run: |` (or `run: >`) body, measured from its dedented lines
  py_ish      lines in that block matching import/def/for/if/print(/json./open(
  oversized   > 250 lines, or a baselined block that grew more than 10%
"""
import argparse, json, os, re, sys

DEFAULT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.join(DEFAULT_ROOT, "eltonaguiar", "findtorontoevents_antigravity.ca")
BASELINE = os.path.join(DEFAULT_ROOT, "tools", "inline_block_baseline.json")
LIMIT = 250
PYISH = re.compile(r"\b(import\s+\w|from\s+\w+\s+import|def\s+\w+\(|for\s+\w+\s+in|if\s+.*:|print\(|json\.|open\()")


def blocks_in(text):
    lines = text.splitlines()
    out = []
    step = ""
    i = 0
    while i < len(lines):
        m = re.match(r"\s+-\s+name:\s*(.+)$", lines[i]) or re.match(r"\s+name:\s*(.+)$", lines[i])
        if m and not lines[i].lstrip().startswith("run:"):
            step = m.group(1).strip().strip("\"'")[:60]
        if re.match(r"\s+run:\s*[|>]", lines[i]):
            ind = len(lines[i]) - len(lines[i].lstrip())
            j = i + 1
            body = []
            while j < len(lines):
                l = lines[j]
                if l.strip() and (len(l) - len(l.lstrip())) <= ind:
                    break
                body.append(l)
                j += 1
            py = sum(1 for b in body if PYISH.search(b))
            out.append({"step": step, "lines": len(body), "py_ish": py})
            i = j
        else:
            i += 1
    return out


def measure(repo):
    wfroot = os.path.join(repo, "WORKFLOWS")
    rows = []
    for slug in sorted(os.listdir(wfroot)):
        p = os.path.join(wfroot, slug, "latest", "workflow.yml")
        if not os.path.exists(p):
            continue
        text = open(p, encoding="utf-8", errors="replace").read()
        for b in blocks_in(text):
            b["slug"] = slug
            rows.append(b)
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write-baseline", action="store_true")
    ap.add_argument("--root", default=DEFAULT_ROOT,
                    help="corpus root (default: the repo this tool lives in); --root exists so a self-test can point at a throwaway tree")
    args = ap.parse_args()
    root = os.path.abspath(args.root)
    repo = os.path.join(root, "eltonaguiar", "findtorontoevents_antigravity.ca")
    baseline = os.path.join(root, "tools", "inline_block_baseline.json")
    rows = measure(repo)
    total = sum(r["lines"] for r in rows)
    py = sum(r["py_ish"] for r in rows)
    biggest = sorted(rows, key=lambda r: -r["lines"])[:12]

    if args.write_baseline:
        base = {}
        for r in rows:
            if r["lines"] > LIMIT:
                base[f"{r['slug']}::{r['step']}"] = {"lines": r["lines"], "py_ish": r["py_ish"],
                                                     "recorded": "2026-12-09",
                                                     "why": "pre-existing oversized inline block; extract to tools/ before raising this figure"}
        doc = {"schema": "inline-block-baseline/v1", "limit": LIMIT,
               "why": ("Inline workflow code is outside f821-gate and ruff, which glob **.py. These blocks predate the "
                       "check; each must be extracted to tools/ rather than allowed to grow."),
               "baselined": base}
        with open(baseline, "w", encoding="utf-8", newline="\n") as fh:
            json.dump(doc, fh, indent=1, sort_keys=True)
            fh.write("\n")
        print(f"baseline written: {len(base)} oversized blocks")
        return 0

    base = {}
    if os.path.exists(baseline):
        try:
            base = json.load(open(baseline, encoding="utf-8")).get("baselined", {})
        except Exception as exc:
            print(f"::error::cannot parse {baseline}: {exc}")
            return 1

    problems = []
    for r in rows:
        key = f"{r['slug']}::{r['step']}"
        if key in base:
            was = base[key]["lines"]
            if r["lines"] > was * 1.10:
                problems.append(f"{key}: grew from {was} to {r['lines']} lines")
        elif r["lines"] > LIMIT:
            problems.append(f"{key}: {r['lines']} lines, over the {LIMIT}-line limit and not baselined")

    print(f"inline code: {len(rows)} run blocks, {total} lines inside them, {py} python-ish lines; "
          f"{len(base)} oversized blocks baselined")
    for b in biggest[:5]:
        print(f"   {b['lines']:>4} lines  {b['slug']}/{b['step'][:52]}")
    if problems:
        for p in problems:
            print(f"::error::{p}")
        print("::error::extract the block to tools/ and call it, or record it in tools/inline_block_baseline.json with a reason")
        return 1
    print("OK: no new oversized inline block and no baselined block grew")
    return 0


if __name__ == "__main__":
    sys.exit(main())
