#!/usr/bin/env python3
"""DRAFT — CLAIMS/*.json as the authoritative register, with a Google-doc mirror.

Not authoritative. Hermes/mercury-3 owns v2 and the Google connector. This is the
freebuff-win proposal for the access problem: the fleet is 13 seats on many hosts, exactly
one of which (hermes) holds the Google credential. If the doc itself were the register,
every seat without that credential would be locked out of the one fact the protocol exists
to keep single. So:

    git CLAIMS/<slug>.json   = the register (audit trail, optimistic concurrency, TTL)
    Google doc               = a generated mirror, written by hermes only
    hermes                   = the only writer to the doc, and the merger of edits back

Round trip (nobody else needs the Google credential):

  1. any seat writes CLAIMS/<slug>.json and pushes            -> normal git auth
  2. hermes runs   claims_view.py emit-google                 -> claims_sheet_rows.csv
     and pushes those rows into the doc through its connector
  3. a seat WITHOUT the connector edits the doc, or just posts a COMS note
  4. hermes exports the doc, runs  claims_view.py import-edits edits.csv --yes
     -> creates/refreshes the claim files in git, so the change is auditable and
        everyone else sees it on the next pull, connector or not

`row_key` is the slug, and import is idempotent: re-importing the same export is a no-op.

Commands
    view                                   human summary (held / stale / done / free)
    emit-google --out claims_sheet_rows.csv  rows for the connector, stable row_key
    import-edits edits.csv [--yes]         apply doc edits to CLAIMS/*.json
    claim SLUG --agent ID [--role collector] [--lease 45]
    heartbeat SLUG [--agent ID]
    release SLUG [--status abandoned|done]

Claim file schema is exactly DESIGN.md §2 (`gha-claim/v1`) — no new fields required;
`taken_over_from` and `role` are honoured as written there.
"""
import argparse
import csv
import json
import os
import sys
from collections import Counter
from datetime import datetime, timedelta, timezone

SCHEMA = "gha-claim/v1"
DEFAULT_LEASE = 45
REQUIRED = ("schema", "workflow", "agent", "started_at", "heartbeat_at", "lease_minutes", "status")


def now():
    return datetime.now(timezone.utc).replace(microsecond=0)


def iso(dt):
    return dt.strftime("%Y-%m-%dT%H:%M:%SZ")


def parse(ts):
    return datetime.strptime(ts, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)


def claims_dir(corpus):
    return os.path.join(corpus, "CLAIMS")


def load_claims(corpus):
    d = claims_dir(corpus)
    out = {}
    if not os.path.isdir(d):
        return out
    for name in sorted(os.listdir(d)):
        if not name.endswith(".json"):
            continue
        path = os.path.join(d, name)
        try:
            with open(path, encoding="utf-8") as fh:
                c = json.load(fh)
        except (OSError, ValueError) as exc:
            print(f"WARN unreadable claim {name}: {exc}", file=sys.stderr)
            continue
        missing = [k for k in REQUIRED if k not in c]
        if missing:
            print(f"WARN {name} missing {missing}", file=sys.stderr)
        out[c.get("workflow") or name[:-5]] = c
    return out


def state_of(c, t=None):
    """held | stale | done | abandoned — stale is derived, never stored."""
    t = t or now()
    st = (c.get("status") or "").lower()
    if st in ("done", "abandoned"):
        return st
    try:
        exp = parse(c["heartbeat_at"]) + timedelta(minutes=int(c.get("lease_minutes") or DEFAULT_LEASE))
    except (KeyError, ValueError):
        return "stale"
    return "held" if t <= exp else "stale"


def expires_at(c):
    try:
        return iso(parse(c["heartbeat_at"]) + timedelta(minutes=int(c.get("lease_minutes") or DEFAULT_LEASE)))
    except (KeyError, ValueError):
        return ""


def load_index(corpus):
    p = os.path.join(corpus, "INDEX.json")
    if not os.path.isfile(p):
        return {}
    with open(p, encoding="utf-8") as fh:
        idx = json.load(fh)
    return {w["slug"]: w for w in idx.get("workflows", [])}


def write_claim(corpus, c, name=None):
    d = claims_dir(corpus)
    os.makedirs(d, exist_ok=True)
    path = os.path.join(d, f"{name or c['workflow']}.json")
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(c, fh, indent=1, sort_keys=True)
        fh.write("\n")
    return path


def cmd_view(corpus, args):
    claims = load_claims(corpus)
    idx = load_index(corpus)
    t = now()
    states = Counter(state_of(c, t) for c in claims.values())
    print(f"register: {len(claims)} claim file(s) of {len(idx) or '?'} workflows")
    print("states:", dict(states))
    held = [c for c in claims.values() if state_of(c, t) == "held"]
    for c in sorted(held, key=lambda x: x.get("agent", "")):
        fs = (idx.get(c["workflow"], {}) or {}).get("final_state", "")
        print(f"  held  {c['workflow']:<42} {c.get('agent'):<24} {c.get('role',''):<9} "
              f"expires {expires_at(c)}  {fs}")
    stale = [c for c in claims.values() if state_of(c, t) == "stale"]
    for c in sorted(stale, key=lambda x: x.get("workflow", "")):
        print(f"  STALE {c['workflow']:<42} {c.get('agent'):<24} last beat {c.get('heartbeat_at')} "
              f"-> free for takeover (record taken_over_from)")
    if args.free:
        taken = set(claims)
        free = [s for s in idx if s not in taken]
        print(f"free slugs: {len(free)} (first 20 shown)")
        print("  " + ", ".join(sorted(free)[:20]))
    return 0


def cmd_emit_google(corpus, args):
    claims = load_claims(corpus)
    idx = load_index(corpus)
    t = now()
    fields = ["row_key", "workflow", "final_state", "verdict", "priority_quadrant",
              "assignee", "status", "role", "lease_expires_utc", "claimed_at_utc",
              "evidence", "notes"]
    rows = []
    for slug, w in sorted(idx.items()):
        c = claims.get(slug)
        st = state_of(c, t) if c else "free"
        rows.append({
            "row_key": slug,
            "workflow": slug,
            "final_state": w.get("final_state") or "",
            "verdict": w.get("verdict") or "",
            "priority_quadrant": w.get("priority_quadrant") or "",
            "assignee": (c or {}).get("agent", ""),
            "status": st,
            "role": (c or {}).get("role", ""),
            "lease_expires_utc": expires_at(c) if c else "",
            "claimed_at_utc": (c or {}).get("started_at", ""),
            "evidence": ",".join((c or {}).get("run_ids") or []),
            "notes": "",
        })
    with open(args.out, "w", newline="", encoding="utf-8") as fh:
        wr = csv.DictWriter(fh, fieldnames=fields)
        wr.writeheader()
        wr.writerows(rows)
    print(f"wrote {args.out}: {len(rows)} rows "
          f"({sum(1 for r in rows if r['assignee'])} assigned)")
    print("hermes: push these into the doc by row_key=" + "workflow; "
          "others read the doc, or the register in git — same facts.")
    return 0


def cmd_import_edits(corpus, args):
    """Apply assignee/status edits made in the Google doc back into CLAIMS/*.json."""
    claims = load_claims(corpus)
    idx = load_index(corpus)
    with open(args.path, encoding="utf-8", newline="") as fh:
        edits = list(csv.DictReader(fh))
    t = now()
    plan = []
    for e in edits:
        slug = (e.get("row_key") or e.get("workflow") or "").strip()
        if not slug:
            continue
        if idx and slug not in idx:
            plan.append(("SKIP unknown slug", slug, "")); continue
        want_agent = (e.get("assignee") or "").strip()
        cur = claims.get(slug)
        cur_agent = (cur or {}).get("agent", "")
        if want_agent and want_agent != cur_agent:
            plan.append(("CLAIM", slug, f"{cur_agent or '-'} -> {want_agent}"))
        elif not want_agent and cur and state_of(cur, t) in ("held", "stale"):
            plan.append(("RELEASE", slug, f"{cur_agent} -> free"))
        elif want_agent and cur_agent and want_agent == cur_agent:
            plan.append(("NOOP", slug, "already held by assignee"))
    if not plan:
        print("no changes: export matches the register")
        return 0
    for verb, slug, detail in plan:
        print(f"{verb:<8} {slug:<42} {detail}")
    if not args.yes:
        print(f"\n{len(plan)} change(s) planned; re-run with --yes to write CLAIMS/*.json")
        return 0
    for verb, slug, _ in plan:
        if verb == "CLAIM":
            row = next(e for e in edits if (e.get("row_key") or e.get("workflow")) == slug)
            prev = claims.get(slug)
            write_claim(corpus, {
                "schema": SCHEMA, "workflow": slug, "file": (idx.get(slug) or {}).get("file", ""),
                "agent": row["assignee"].strip(), "host": "google-doc", "os": "n/a",
                "role": (row.get("role") or "reviewer").strip() or "reviewer",
                "started_at": iso(t), "heartbeat_at": iso(t),
                "lease_minutes": DEFAULT_LEASE, "run_ids": [], "status": "in_progress",
                "taken_over_from": (prev or {}).get("agent"),
            })
        elif verb == "RELEASE":
            c = dict(claims[slug]); c["status"] = "abandoned"; c["heartbeat_at"] = iso(t)
            write_claim(corpus, c, name=slug)
    print(f"wrote {len([p for p in plan if p[0] != 'NOOP'])} claim file change(s)")
    return 0


def cmd_claim(corpus, args):
    claims = load_claims(corpus)
    t = now()
    prev = claims.get(args.slug)
    if prev and state_of(prev, t) == "held" and prev.get("agent") != args.agent:
        print(f"REFUSED: {args.slug} held by {prev.get('agent')} until {expires_at(prev)}")
        return 1
    c = {
        "schema": SCHEMA, "workflow": args.slug,
        "file": (load_index(corpus).get(args.slug) or {}).get("file", ""),
        "agent": args.agent, "host": os.environ.get("COMPUTERNAME", "unknown"),
        "os": "windows" if os.name == "nt" else "linux", "role": args.role,
        "started_at": iso(t), "heartbeat_at": iso(t), "lease_minutes": args.lease,
        "run_ids": args.run_ids or [], "status": "in_progress",
        "taken_over_from": (prev or {}).get("agent") if prev else None,
    }
    print("wrote", write_claim(corpus, c))
    return 0


def cmd_heartbeat(corpus, args):
    claims = load_claims(corpus)
    c = claims.get(args.slug)
    if not c:
        print(f"no claim for {args.slug}"); return 1
    if args.agent and c.get("agent") != args.agent:
        print(f"REFUSED: {args.slug} held by {c.get('agent')}"); return 1
    c["heartbeat_at"] = iso(now())
    print("wrote", write_claim(corpus, c))
    return 0


def cmd_release(corpus, args):
    claims = load_claims(corpus)
    c = claims.get(args.slug)
    if not c:
        print(f"no claim for {args.slug}"); return 1
    c["status"] = args.status
    c["heartbeat_at"] = iso(now())
    print("wrote", write_claim(corpus, c))
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--corpus", default=".")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("view"); p.add_argument("--free", action="store_true")
    p = sub.add_parser("emit-google"); p.add_argument("--out", default="claims_sheet_rows.csv")
    p = sub.add_parser("import-edits"); p.add_argument("path"); p.add_argument("--yes", action="store_true")
    p = sub.add_parser("claim"); p.add_argument("slug"); p.add_argument("--agent", required=True)
    p.add_argument("--role", default="collector", choices=["collector", "reviewer"])
    p.add_argument("--lease", type=int, default=DEFAULT_LEASE); p.add_argument("--run-ids", nargs="*")
    p = sub.add_parser("heartbeat"); p.add_argument("slug"); p.add_argument("--agent")
    p = sub.add_parser("release"); p.add_argument("slug")
    p.add_argument("--status", default="abandoned", choices=["abandoned", "done"])

    a = ap.parse_args()
    return {"view": cmd_view, "emit-google": cmd_emit_google, "import-edits": cmd_import_edits,
            "claim": cmd_claim, "heartbeat": cmd_heartbeat, "release": cmd_release}[a.cmd](a.corpus, a)


if __name__ == "__main__":
    sys.exit(main())
