#!/usr/bin/env python3
"""Assert the three claim invariants the corpus depends on.

Run from the repo root:  python tools/check_claim_integrity.py [--repo <path>]
Exits 1 on any violation so it can gate CI.

Invariants (each was broken on 2026-12-09, which is why this exists):
  1. every claim with status=done has a verdict
  2. every such verdict has an `evidence` path that resolves inside the repo
  3. every cited review cites a run id (a verdict without a run is unfalsifiable)

Advisory (reported, never fatal):
  - claims whose verdict disagrees with INDEX.json
  - claims for slugs absent from INDEX.json
  - slugs claimed by more than one agent
"""
import argparse, glob, json, os, re, sys

RUN_ID = re.compile(r"\b4\d{10}\b")   # GitHub run ids are 11 digits (48xxxxxxxxx)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=os.path.join("eltonaguiar", "findtorontoevents_antigravity.ca"))
    ap.add_argument("--quiet", action="store_true")
    a = ap.parse_args()
    root = a.repo
    index_path = os.path.join(root, "INDEX.json")
    idx = json.load(open(index_path, encoding="utf-8"))
    rows = idx if isinstance(idx, list) else idx["workflows"]
    by = {r["slug"]: r for r in rows}

    fatal, advisory = [], []
    claims = {}
    for f in glob.glob(os.path.join(root, "CLAIMS", "*.json")):
        slug = os.path.basename(f)[:-5]
        try:
            claims[slug] = json.load(open(f, encoding="utf-8"))
        except Exception as e:
            fatal.append(f"CLAIMS/{slug}.json does not parse: {e}")

    agents = {}
    for slug, c in claims.items():
        agents.setdefault(slug, set()).add(c.get("agent"))
        if slug not in by:
            advisory.append(f"{slug}: claim exists but slug is not in INDEX.json")
        if c.get("status") != "done":
            continue
        v = c.get("verdict")
        if not v:
            fatal.append(f"{slug}: status=done with no verdict")
        ev = c.get("evidence")
        if not ev:
            fatal.append(f"{slug}: status=done with no evidence path")
        else:
            p = os.path.join(root, str(ev).replace("\\", "/"))
            if not os.path.exists(p):
                fatal.append(f"{slug}: evidence path does not resolve: {ev}")
            else:
                t = open(p, encoding="utf-8", errors="replace").read()
                if not RUN_ID.search(t):
                    fatal.append(f"{slug}: cited review contains no run id: {ev}")
        iv = (by.get(slug) or {}).get("verdict")
        if iv and v and iv != v:
            advisory.append(f"{slug}: claim verdict {v} != INDEX verdict {iv}")

    for slug, s in agents.items():
        if len(s) > 1:
            advisory.append(f"{slug}: claimed by {sorted(s)}")

    if not a.quiet:
        print(f"claims={len(claims)} fatal={len(fatal)} advisory={len(advisory)}")
        for m in fatal[:80]:
            print("FATAL  ", m)
        for m in advisory[:80]:
            print("advisory", m)
        if len(fatal) > 80:
            print(f"... {len(fatal) - 80} more fatal")
    return 1 if fatal else 0

if __name__ == "__main__":
    sys.exit(main())
