#!/usr/bin/env python3
"""Refresh the inventory's live metadata from the GitHub Actions API.

What it updates, and what it deliberately does not:

  updates  workflow_state   (active | disabled | deleted-from-API)
           last_completed_run {at, conclusion, id}  <- newest completed run
           refreshed_at on the payload root
  keeps    verdict / verdict_note / evidence / claimed_by / cost
           — those are review judgements and a usage-export window, not
             something a run listing can recompute.

Sources, in order: a live `gh api` call, or a cached --workflows/--runs JSON file
(written by an earlier pass, so a refresh can be resumed when the API quota runs
out). Every write is derived: re-run it, never hand-edit the JSON.

    python tools/refresh_meta.py --live
    python tools/refresh_meta.py --workflows <api_pages.json> --runs <runs.json>
    python tools/refresh_meta.py --live --limit 20        # smoke test
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data", "workflows.json")
CORPUS = os.path.join(ROOT, "eltonaguiar", "findtorontoevents_antigravity.ca", "WORKFLOWS")
REPO = "eltonaguiar/findtorontoevents_antigravity.ca"


GH_CANDIDATES = [
    r"C:\Program Files\GitHub CLI\gh.exe",
    r"C:\Program Files\GitHub CLI\gh.EXE",
]


def _token():
    for name in ("GH_TOKEN", "GITHUB_TOKEN"):
        val = os.environ.get(name)
        if val:
            return val.strip()
    import shutil
    exe = shutil.which("gh")
    for cand in ([exe] if exe else []) + GH_CANDIDATES:
        if cand and os.path.exists(cand):
            try:
                res = subprocess.run([cand, "auth", "token"], capture_output=True, text=True,
                                     timeout=60, creationflags=0x08000000)
                if res.returncode == 0 and res.stdout.strip():
                    return res.stdout.strip()
            except OSError:
                continue
    raise RuntimeError("no GitHub token: set GH_TOKEN or make `gh auth token` work")


def gh_json(path):
    """GET api.github.com/<path> with the gh token.

    urllib instead of `gh api`: this script is also run detached (background),
    and a detached child on this host dies with WinError 5 when it tries to
    spawn the gh shim, which made a whole pass look like a quota failure.
    """
    import urllib.error
    import urllib.request
    url = "https://api.github.com/" + path.lstrip("/")
    req = urllib.request.Request(url, headers={
        "Authorization": "Bearer " + _token(),
        "Accept": "application/vnd.github+json",
        "User-Agent": "gha-inventory-refresh",
        "X-GitHub-Api-Version": "2022-11-28",
    })
    try:
        with urllib.request.urlopen(req, timeout=60) as fh:
            return json.loads(fh.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", "replace")[:200]
        raise RuntimeError("HTTP %s on %s: %s" % (exc.code, path, body))
    except ValueError as exc:
        raise RuntimeError("bad JSON on %s: %s" % (path, exc))


def fetch_workflows():
    out, page = [], 1
    while True:
        d = gh_json("repos/%s/actions/workflows?per_page=100&page=%d" % (REPO, page))
        batch = d.get("workflows", [])
        out += batch
        if len(batch) < 100:
            return out
        page += 1


def latest_run(workflow_id):
    """Newest completed run ON MAIN.

    A branch run must never stand in for the live state: eq-forward-tracker's
    "latest" stamp in the corpus came from fix/gha-scheduled-failures-20261208
    and read as a failure of the scheduled workflow when main was fine.
    """
    d = gh_json("repos/%s/actions/workflows/%s/runs?branch=main&per_page=5"
                % (REPO, workflow_id))
    for run in d.get("workflow_runs", []):
        if run.get("status") == "completed" and run.get("head_branch") == "main":
            return run
    return None


def slug_of(path):
    return os.path.basename(path).rsplit(".", 1)[0]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--live", action="store_true", help="query the API per workflow")
    ap.add_argument("--workflows", help="cached actions/workflows JSON")
    ap.add_argument("--runs", help="cached actions/runs JSON (bulk recent runs)")
    ap.add_argument("--limit", type=int, default=0, help="stop after N workflows (smoke test)")
    args = ap.parse_args()

    if args.workflows:
        wfs = json.load(open(args.workflows, encoding="utf-8"))
    elif args.live:
        wfs = fetch_workflows()
    else:
        sys.exit("need --live or --workflows")

    runs_by_wf = {}
    if args.runs:
        for run in json.load(open(args.runs, encoding="utf-8")):
            wid = run.get("workflow_id")
            if (wid and wid not in runs_by_wf and run.get("status") == "completed"
                    and run.get("head_branch") == "main"):
                runs_by_wf[wid] = run

    raw = open(DATA, encoding="utf-8").read()
    if "<<<<<<<" in raw or ">>>>>>>" in raw:
        sys.exit("refusing to run: data/workflows.json has merge-conflict markers")
    payload = json.loads(raw)
    rows = payload["workflows"]
    by_file = {r.get("file"): r for r in rows if r.get("file")}

    updated = state_changed = missing = seen = 0
    errors = []
    todo = wfs[: args.limit] if args.limit else wfs
    for wf in todo:
        seen += 1
        path, wid, state = wf.get("path"), wf.get("id"), wf.get("state")
        row = by_file.get(os.path.basename(path))
        if not row:
            missing += 1
            continue
        if state:
            mapped = "active" if state == "active" else "disabled"
            if row.get("workflow_state") != mapped:
                row["workflow_state"] = mapped
                state_changed += 1
        run = runs_by_wf.get(wid)
        if run is None and args.live:
            try:
                run = latest_run(wid)
            except RuntimeError as exc:
                errors.append(str(exc))
                break          # quota or network: stop cleanly, keep what we have
        if not run:
            continue
        stamp = {
            "id": run.get("id"),
            "at": run.get("run_started_at") or run.get("created_at") or run.get("updated_at"),  # 2026-12-10: was updated_at, which is a metadata touch - battle_test run 27452766767 ran 2026-06-13 but carried
            # updated_at 2026-12-06, so a six-month-old workflow read as "ran last week".
            "conclusion": run.get("conclusion"),
            "branch": run.get("head_branch"),
        }
        prev = (row.get("last_completed_run") or {})
        if (prev.get("id") != stamp["id"] or prev.get("conclusion") != stamp["conclusion"]
                or (prev.get("branch") or "main") != "main"):
            row["last_completed_run"] = stamp
            updated += 1
        meta_path = os.path.join(CORPUS, row["slug"], "meta.json")
        if os.path.exists(meta_path):
            try:
                with open(meta_path, encoding="utf-8") as fh:
                    meta = json.load(fh)          # refuse to rewrite a broken file
                if meta.get("last_completed_run", {}).get("id") != stamp["id"]:
                    meta["last_completed_run"] = stamp
                    tmp = meta_path + ".tmp"
                    with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
                        json.dump(meta, fh, indent=1, sort_keys=True)
                        fh.write("\n")
                    os.replace(tmp, meta_path)    # atomic: no half-written meta
                    json.load(open(meta_path, encoding="utf-8"))   # parses after write
            except (OSError, ValueError) as exc:
                errors.append("meta %s: %s" % (row["slug"], exc))

    payload["refreshed_at"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
    payload["refresh_source"] = "gh api actions/workflows + per-workflow latest run"
    json.dump(payload, open(DATA, "w", encoding="utf-8", newline="\n"), indent=1, sort_keys=True)
    states = {}
    for r in rows:
        states[r.get("workflow_state", "?")] = states.get(r.get("workflow_state", "?"), 0) + 1
    print("workflows seen %d | rows updated %d | state changed %d | not in inventory %d"
          % (seen, updated, state_changed, missing))
    print("states now: %s" % states)
    print("errors: %d %s" % (len(errors), errors[:2]))


if __name__ == "__main__":
    main()
