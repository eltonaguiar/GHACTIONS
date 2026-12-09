#!/usr/bin/env python3
"""Fail when the two published workflow surfaces disagree about a workflow's state.

Why this exists
---------------
Two files publish the same fact: `INDEX.json` (derived from WORKFLOWS/*/meta.json) and
`data/workflows.json` (what the page's script reads). They are written by different code paths and
have diverged twice in one day - once by 22 rows (a stale INDEX) and once on the label itself
("disabled_manually" in INDEX vs "disabled" in workflows.json), which silently zeroed the disabled
count on the page because the script compared one exact string.

Label differences that mean the same thing are normalised here (anything starting with "disabled");
a differing STATE is a failure. Row-count disagreement is also a failure, because it means one
surface knows about workflows the other does not.

    python tools/check_state_parity.py            # exit 1 on any disagreement
    python tools/check_state_parity.py --self-test  # prove a perturbed copy fails
"""
import argparse, json, os, shutil, sys, tempfile

DEFAULT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INDEX_REL = os.path.join("eltonaguiar", "findtorontoevents_antigravity.ca", "INDEX.json")


def norm(state):
    s = str(state or "").strip().lower()
    if s.startswith("disabled"):
        return "disabled"
    if s in ("active", "not_in_api", "deleted", ""):
        return s or "unknown"
    return s


def load(root):
    idx = json.load(open(os.path.join(root, INDEX_REL), encoding="utf-8"))
    wf = json.load(open(os.path.join(root, "data", "workflows.json"), encoding="utf-8"))
    a = idx.get("workflows", idx) if isinstance(idx, dict) else idx
    b = wf.get("workflows", wf) if isinstance(wf, dict) else wf
    return a or [], b or []


def compare(root):
    """Return (ok, problems) - no printing, so the self-test can reuse it."""
    a, b = load(root)
    problems = []
    if len(a) != len(b):
        problems.append(f"row count differs: INDEX.json {len(a)} vs data/workflows.json {len(b)}")
    sa = {str(r.get("slug")): norm(r.get("workflow_state")) for r in a}
    sb = {str(r.get("slug")): norm(r.get("workflow_state")) for r in b}
    for slug in sorted(set(sa) | set(sb)):
        if slug not in sa:
            problems.append(f"{slug}: only in data/workflows.json ({sb[slug]})")
        elif slug not in sb:
            problems.append(f"{slug}: only in INDEX.json ({sa[slug]})")
        elif sa[slug] != sb[slug]:
            problems.append(f"{slug}: INDEX says {sa[slug]}, workflows.json says {sb[slug]}")
    return (not problems), problems


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=DEFAULT_ROOT)
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--max-report", type=int, default=15)
    a = ap.parse_args()
    if a.self_test:
        tmp = tempfile.mkdtemp()
        try:
            os.makedirs(os.path.join(tmp, "data"))
            os.makedirs(os.path.join(tmp, os.path.dirname(INDEX_REL)))
            shutil.copy(os.path.join(a.root, INDEX_REL), os.path.join(tmp, INDEX_REL))
            shutil.copy(os.path.join(a.root, "data", "workflows.json"), os.path.join(tmp, "data", "workflows.json"))
            ok_before, _ = compare(tmp)
            data = json.load(open(os.path.join(tmp, "data", "workflows.json"), encoding="utf-8"))
            rows = data["workflows"] if isinstance(data, dict) else data
            if not rows:
                print("::error::self-test: no rows to perturb"); return 1
            rows[0]["workflow_state"] = "active" if norm(rows[0].get("workflow_state")) != "active" else "not_in_api"
            json.dump(data, open(os.path.join(tmp, "data", "workflows.json"), "w", encoding="utf-8"), indent=1)
            ok_after, problems = compare(tmp)
            if not ok_before:
                print("::error::self-test: the real corpus already disagrees, so the test proves nothing"); return 1
            if ok_after:
                print("::error::self-test: a perturbed state was not detected"); return 1
            print(f"self-test OK: clean copy agrees, perturbed copy fails ({problems[0][:80]})")
            return 0
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
    ok, problems = compare(a.root)
    if ok:
        print("state parity: INDEX.json and data/workflows.json agree on every workflow's state")
        return 0
    for p in problems[:a.max_report]:
        print("::error::" + p)
    if len(problems) > a.max_report:
        print(f"::error::... and {len(problems) - a.max_report} more")
    return 1


if __name__ == "__main__":
    sys.exit(main())
