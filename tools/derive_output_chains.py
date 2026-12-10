#!/usr/bin/env python3
"""Derive an output chain for each workflow: what it commits, and who reads those files.

Why this exists
---------------
`output_chain` is the corpus's answer to "where does the output go?". Measured 2026-12-10: only 23 of 460 rows had one -
5% coverage - because the field has to be written by hand and the gate only demands it for non-green verdicts.

This tool derives a *candidate* chain mechanically and writes it to a SEPARATE key, `output_chain_auto`, so a curated
`output_chain` is never overwritten. It reads the stored workflow.yml (which is now kept current by
refresh_workflow_yaml.py), extracts concrete data paths from `git add`, and counts code files that reference each path's
basename - excluding docs (.md/.html) and the writer's own workflow file.

The derived state is deliberately not the curated vocabulary (orphaned/empty-producer/uncommitted/dropped/partial-api);
it emits `wired`, `writer_only`, `uncommitted`, `none` and leaves interpretation to a human. A number that came from a
grep is not the same evidence as a number that came from reading the script - see the 2026-12-10 correction where a
"0 readers, orphaned" claim turned out to be a self-reading state file.

Usage:
    python tools/derive_output_chains.py --source /path/to/clone [--limit N] [--write] [--json]
"""
import argparse
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CORP = os.path.join(ROOT, "eltonaguiar", "findtorontoevents_antigravity.ca", "WORKFLOWS")
DATA_EXT = (".json", ".csv", ".jsonl", ".db", ".parquet", ".txt")
CODE_GLOB = ("*.py", "*.php", "*.js")


def git(source, *args, timeout=120):
    return subprocess.run(["git", "-C", source] + list(args), capture_output=True, text=True, timeout=timeout)


def crons_per_day(text):
    """Comments stripped first: a commented cron is not a schedule (2026-12-10 method fix)."""
    total = 0
    for line in text.split("\n"):
        line = re.sub(r"(^|\s)#.*$", "", line)
        m = re.search(r"cron:\s*['\"]?([0-9*/,?\s-]+?)['\"]?\s*$", line)
        if not m:
            continue
        f = m.group(1).split()
        if len(f) != 5:
            continue

        def fields(spec, maxv):
            n = 0
            for part in spec.split(","):
                step = 1
                rng = part
                if "/" in part:
                    rng, st = part.split("/")
                    step = int(st)
                if rng == "*":
                    lo, hi = 0, maxv
                elif "-" in rng:
                    lo, hi = [int(x) for x in rng.split("-")]
                else:
                    lo = hi = int(rng)
                n += len(range(lo, hi + 1, step))
            return n

        total += fields(f[0], 59) * fields(f[1], 23)
    return total


def added_paths(text):
    out = set()
    for m in re.finditer(r"git add (?:-f )?([^\n]+)", text):
        for tok in m.group(1).split():
            tok = tok.strip("'\"`")
            if tok.endswith(DATA_EXT) and "*" not in tok and not tok.startswith("-"):
                out.add(tok)
    return out


def readers(source, basename, timeout=60):
    r = git(source, "grep", "-l", basename, "origin/main", "--", *CODE_GLOB, timeout=timeout)
    if r.returncode not in (0, 1):
        return None, []
    files = [l.split(":", 2)[-1] for l in r.stdout.splitlines() if l.strip()]
    return len(files), files[:6]


def derive(workflow_yml, source):
    paths = sorted(added_paths(workflow_yml))
    if not paths:
        return {"derived_state": "none", "writes": [], "note": "no concrete data path in any 'git add'"}
    present, missing, total_readers, detail = [], [], 0, {}
    for p in paths:
        size = git(source, "cat-file", "-s", "origin/main:" + p, timeout=30)
        if size.returncode != 0:
            missing.append(p)
            continue
        present.append(p)
        n, files = readers(source, os.path.basename(p))
        if n is not None:
            total_readers += n
            detail[p] = {"non_writer_readers": n, "sample": files}
    if not present:
        state = "uncommitted"
    elif total_readers == 0:
        state = "writer_only"
    else:
        state = "wired"
    return {"derived_state": state, "writes": present, "missing_on_main": missing,
            "non_writer_readers": total_readers, "per_path": detail}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", required=True, help="clone of the reviewed repo at origin/main")
    ap.add_argument("--limit", type=int, default=0, help="only the N busiest by expected runs/day")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()

    rows = []
    for slug in sorted(os.listdir(CORP)):
        meta = os.path.join(CORP, slug, "meta.json")
        wf = os.path.join(CORP, slug, "latest", "workflow.yml")
        if not os.path.exists(meta):
            continue
        yml = open(wf, encoding="utf-8", errors="replace").read() if os.path.exists(wf) else ""
        rows.append((crons_per_day(yml), slug, meta, yml))
    rows.sort(reverse=True)
    if a.limit:
        rows = rows[: a.limit]

    out = {}
    for per_day, slug, meta, yml in rows:
        if not yml.strip():
            continue
        d = derive(yml, a.source)
        d["runs_per_day"] = per_day
        d["measured_utc"] = "2026-12-10"
        d["method"] = "git add paths in the stored workflow.yml; readers = git grep of each basename in *.py/*.php/*.js on origin/main"
        out[slug] = d
        if a.write:
            m = json.load(open(meta, encoding="utf-8"))
            m["output_chain_auto"] = d
            with open(meta, "w", encoding="utf-8", newline="\n") as f:
                json.dump(m, f, indent=1, ensure_ascii=False)
                f.write("\n")
    if a.json:
        print(json.dumps(out, indent=1)[:6000])
    else:
        states = {}
        for d in out.values():
            states[d["derived_state"]] = states.get(d["derived_state"], 0) + 1
        print(f"derived {len(out)} chains (limit={a.limit or 'all'})")
        print("derived_state:", json.dumps(states))
        for slug, d in sorted(out.items(), key=lambda kv: -kv[1]["runs_per_day"])[:12]:
            print(f"  {d['runs_per_day']:5.0f}/day  {slug[:40]:42} {d['derived_state']:12} writes={len(d['writes'])} readers={d.get('non_writer_readers')}")


if __name__ == "__main__":
    main()
