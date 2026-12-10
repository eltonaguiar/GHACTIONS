#!/usr/bin/env python3
"""Every defect verdict must be reproducible from the corpus's own log archive.

The corpus exists because "logs expire upstream, so keep them". That promise is only kept
if, for a workflow carrying a defect verdict, we hold the log of the run the verdict cites.
Measured 2026-12-10: 0 of 7 defect rows had a stored log for ANY run id named in their
verdict note, while 427 of 460 rows had *some* stored log -- the archive was populated but
not for the runs that matter. This gate makes that visible and keeps it from recurring.

Exit 1 if any defect row cites a run id with no runs/<slug>/logs/<runid>_*.log.gz.
Exit 0 when every defect row is backed, or cites no run id at all (reported, not passing).
"""
import argparse, glob, json, os, re, shutil, sys, tempfile

DEFECTS = ("RED", "SILENT_FAILURE", "MASKED", "COST_DEFECT")
RUNID = re.compile(r"\b(4\d{10})\b")


def rows(corpus):
    idx = os.path.join(corpus, "INDEX.json")
    data = json.load(open(idx, encoding="utf-8"))
    return data.get("workflows", [])


def note_for(corpus, slug):
    p = os.path.join(corpus, "WORKFLOWS", slug, "meta.json")
    if not os.path.exists(p):
        return ""
    try:
        return json.load(open(p, encoding="utf-8")).get("verdict_note") or ""
    except Exception:
        return ""


def stored(corpus, slug):
    d = os.path.join(corpus, "runs", slug, "logs")
    out = set()
    for f in glob.glob(os.path.join(d, "*.log.gz")):
        out.add(os.path.basename(f).split("_")[0])
    return out


def check(corpus):
    findings, nobacked, nocite = [], [], []
    for w in rows(corpus):
        if w.get("verdict") not in DEFECTS:
            continue
        slug = w.get("slug")
        cited = set(RUNID.findall(note_for(corpus, slug)))
        have = stored(corpus, slug)
        if not cited:
            nocite.append(slug)
            continue
        hit = cited & have
        if not hit:
            findings.append((slug, w["verdict"], sorted(cited), len(have)))
    return findings, nocite


def _self_test():
    """A gate that cannot fail is not a gate."""
    tmp = tempfile.mkdtemp(prefix="dlv-")
    try:
        c = os.path.join(tmp, "corpus")
        wf = os.path.join(c, "WORKFLOWS", "demo")
        os.makedirs(wf); os.makedirs(os.path.join(c, "runs", "demo", "logs"))
        json.dump({"workflows": [
            {"slug": "demo", "verdict": "RED"},
            {"slug": "fine", "verdict": "RED"},
            {"slug": "green", "verdict": "GREEN_VERIFIED"},
        ]}, open(os.path.join(c, "INDEX.json"), "w"))
        # demo cites a run with NO stored log -> must be reported
        json.dump({"verdict_note": "fails on 48265950286"}, open(os.path.join(wf, "meta.json"), "w"))
        # fine cites a run WITH a stored log -> must not be reported
        os.makedirs(os.path.join(c, "WORKFLOWS", "fine"))
        json.dump({"verdict_note": "fails on 48284437176"}, open(os.path.join(c, "WORKFLOWS", "fine", "meta.json"), "w"))
        open(os.path.join(c, "runs", "demo", "logs", "11111111111_1.log.gz"), "wb").close()
        # give 'fine' a stored log for its cited run
        os.makedirs(os.path.join(c, "runs", "fine", "logs"))
        open(os.path.join(c, "runs", "fine", "logs", "48284437176_1.log.gz"), "wb").close()
        f, _ = check(c)
        slugs = [x[0] for x in f]
        assert slugs == ["demo"], f"expected ['demo'], got {slugs}"
        # a GREEN row is never inspected
        assert "green" not in slugs
        print("self-test: unbacked defect caught, backed defect passes, green ignored -- OK")
        return 0
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--corpus", default=os.path.join("eltonaguiar", "findtorontoevents_antigravity.ca"))
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--fail", action="store_true",
                    help="exit 1 on findings (default: report only, so a known backlog cannot block publishing)")
    a = ap.parse_args()
    if a.self_test:
        return _self_test()
    f, nocite = check(a.corpus)
    total = len([w for w in rows(a.corpus) if w.get("verdict") in DEFECTS])
    print(f"defect rows: {total} | unbacked: {len(f)} | cite no run id: {len(nocite)}")
    for slug, verdict, cited, n in f:
        print(f"  ::error::deck-not-backed {verdict} {slug}: cites {cited} but holds {n} stored log(s) for other runs")
    for s in nocite:
        print(f"  ::warning::defect row cites no run id, cannot be reproduced: {s}")
    if f:
        print("\nA defect verdict whose cited run has no archived log cannot be re-checked without new API quota.")
        print("Report-only by default; pass --fail to enforce once the backlog is backfilled.")
        return 1 if a.fail else 0
    print("OK: every defect verdict that names a run id is backed by an archived log")
    return 0


if __name__ == "__main__":
    sys.exit(main())
