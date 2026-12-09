#!/usr/bin/env python3
"""Make meta.json's triggers/crons a DERIVED fact from the stored workflow YAML.

Why this exists
---------------
`tools/build_index.py` copies `triggers` and `crons` out of each meta.json instead of parsing the
workflow file, so a collector mis-read propagates forever: the index stays internally consistent
while disagreeing with the artifact it claims to describe. check_trigger_consistency.py catches the
disagreement but only reports it - something has to write the truth back.

That gap had a second-order effect found 2026-12-09: the stored YAML copies themselves were stale
(180 of 417 refreshed that day), so the consistency gate compared a stale record against a stale
copy and reported 0 mismatches. After the refresh it immediately found 6 real ones - workflows whose
recorded `schedule` no longer exists in the file.

This tool reads the stored YAML with the same parser the gate uses (imported, not re-implemented, so
the two can never disagree) and writes the parsed trigger set and cron count back into meta.json.

    python tools/sync_triggers_from_yaml.py --check   # exit 1 when any meta disagrees with its YAML
    python tools/sync_triggers_from_yaml.py --write   # rewrite meta.json from the YAML

Rows with no stored workflow.yml are reported, never silently skipped.
"""
import argparse, importlib.util, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load_parser():
    p = os.path.join(ROOT, "tools", "check_trigger_consistency.py")
    spec = importlib.util.spec_from_file_location("ctc", p)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--root", default=ROOT)
    ap.add_argument("--self-test", action="store_true",
                    help="prove --check rejects a meta.json whose triggers contradict its own workflow.yml")
    a = ap.parse_args()
    if a.self_test:
        # main() reads sys.argv, so the negative test drives this same file as a subprocess against a temp tree.
        import tempfile, subprocess as _sp, sys as _sys
        tmp = tempfile.mkdtemp()
        wd = os.path.join(tmp, "eltonaguiar", "findtorontoevents_antigravity.ca", "WORKFLOWS", "fixture")
        os.makedirs(os.path.join(wd, "latest"))
        with open(os.path.join(wd, "latest", "workflow.yml"), "w") as fh:
            fh.write("name: fixture\non:\n  schedule:\n    - cron: '0 1 * * *'\n  workflow_dispatch:\n")
        def run_check():
            return _sp.run([_sys.executable, os.path.abspath(__file__), "--root", tmp, "--check"],
                           capture_output=True, text=True)
        with open(os.path.join(wd, "meta.json"), "w") as fh:
            json.dump({"slug": "fixture", "triggers": ["schedule", "workflow_dispatch"], "crons": 1}, fh)
        ok = run_check()
        if ok.returncode != 0:
            print("::error::self-test: a meta.json that agrees with its workflow.yml was rejected (rc=%d) %s"
                  % (ok.returncode, ((ok.stdout or "")+(ok.stderr or ""))[-300:]))
            return 1
        with open(os.path.join(wd, "meta.json"), "w") as fh:
            json.dump({"slug": "fixture", "triggers": ["push"], "crons": 0}, fh)
        bad = run_check()
        if bad.returncode == 0:
            print("::error::self-test: a meta.json whose triggers contradict its workflow.yml passed the gate")
            return 1
        print("self-test OK: agreeing fixture passes, contradicting fixture rejected")
        return 0

    ctc = load_parser()
    wdir = os.path.join(a.root, "eltonaguiar", "findtorontoevents_antigravity.ca", "WORKFLOWS")
    drift, noyaml, parsed = [], [], 0
    for slug in sorted(os.listdir(wdir)):
        mp = os.path.join(wdir, slug, "meta.json")
        yp = os.path.join(wdir, slug, "latest", "workflow.yml")
        if not os.path.exists(mp):
            continue
        meta = json.load(open(mp, encoding="utf-8"))
        if not os.path.exists(yp):
            noyaml.append(slug)
            continue
        trig, crons = ctc.parse_on(open(yp, encoding="utf-8", errors="replace").read())
        if trig is None:
            noyaml.append(slug)
            continue
        parsed += 1
        cur_t = sorted(str(t) for t in (meta.get("triggers") or []))
        cur_c = int(meta.get("crons") or 0)
        new_t = sorted(trig)
        if cur_t != new_t or cur_c != crons:
            drift.append((slug, cur_t, new_t, cur_c, crons))
            if a.write:
                meta["triggers"] = new_t
                meta["crons"] = crons
                meta.setdefault("derived", {})["triggers_from_yaml_at"] = "2026-12-09"
                json.dump(meta, open(mp, "w", encoding="utf-8", newline="\n"), indent=1, ensure_ascii=False)
    print(f"parsed {parsed} stored workflow.yml | drift {len(drift)} | no YAML {len(noyaml)}")
    for d in drift[:12]:
        print(f"   {d[0]}: triggers {d[1]} -> {d[2]} | crons {d[3]} -> {d[4]}")
    if noyaml:
        print("   no stored YAML:", ", ".join(noyaml[:12]), "(+%d more)" % max(0, len(noyaml) - 12) if len(noyaml) > 12 else "")
    if a.check and drift:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
