#!/usr/bin/env python3
"""Bake the measured numbers into the static HTML, and fail when they drift.

Why this exists
---------------
The page derives its figures in JavaScript from data/workflows.json, data/artifacts.json and
data/reviews.json, and keeps a static literal as the no-JS fallback. That was fine for a human with a
browser and wrong for every machine reader: the crawler that feeds this project's own agent prompts saw
the fallback, so each wakeup arrived quoting "873 logs - 0 YAML - 0 reviews" and "433 review documents,
3 quote a log line" months after those numbers had changed.

A fallback that is stale is worse than no fallback, because it is indistinguishable from current text to
anything that does not run JS. So the literals are now generated from the same JSON the script reads:
`--bake` rewrites them, `--check` exits 1 when the HTML disagrees with the data.

Elements are addressed by their id, so the bake touches text only and cannot restructure the page.
"""
import argparse, json, os, re, sys

DEFAULT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def fmt(n):
    return f"{int(n):,}" if isinstance(n, (int, float)) else str(n)


def expected(root):
    """id -> text, computed from the three published data files."""
    art = json.load(open(os.path.join(root, "data", "artifacts.json"), encoding="utf-8"))
    rev = json.load(open(os.path.join(root, "data", "reviews.json"), encoding="utf-8"))
    wf = json.load(open(os.path.join(root, "data", "workflows.json"), encoding="utf-8"))
    rows = wf.get("workflows") if isinstance(wf, dict) else wf
    cost = (wf.get("cost_totals") or {}) if isinstance(wf, dict) else {}
    def sched(r):
        t = r.get("triggers")
        return isinstance(t, list) and "schedule" in t
    active = [r for r in rows if str(r.get("workflow_state")) == "active"]
    dis = [r for r in rows if str(r.get("workflow_state")) == "disabled_manually"]
    nia = [r for r in rows if str(r.get("workflow_state")) == "not_in_api"]
    withsched = [r for r in rows if sched(r)]
    pct = lambda a, b: f"{(100*a/b):.1f}%" if b else "-"
    return {
        "c-hero-total": fmt(len(rows)),
        "c-hero-sub": f"{fmt(len(active))} active \u00b7 {fmt(len(dis))} disabled \u00b7 {fmt(len(nia))} not in Actions (of {fmt(len(rows))})",
        "c-art-logs": fmt(art["logs"]),
        "c-art-folders": fmt(art["log_folders"]),
        "c-art-yaml": fmt(art["workflow_yaml"]),
        "c-art-runj": fmt(art["run_json"]),
        "c-art-prs": fmt(art["pr_folders"]),
        "c-repo-wf": fmt(art["index_rows"]),
        "c-repo-evidence": f"{fmt(art['logs'])} logs \u00b7 {fmt(art['workflow_yaml'])} YAML \u00b7 {fmt(art['run_json'])} run JSON \u00b7 {fmt(art['review_docs'])} review files (all revisions)",
        "c-rev-docs": fmt(rev["review_docs"]),
        "c-rev-quote": fmt(rev["quotes_log"]),
        "c-rev-rubric": fmt(rev["meets_rubric"]),
        "c-ext-rev": fmt(rev["review_docs"]),
        "c-ext-rev-quote": fmt(rev["quotes_log"]),
        "c-ext-rev-rubric": fmt(rev["meets_rubric"]),
        "c-def-rev-quote": fmt(rev["quotes_log"]),
        "c-def-rev-rubric": fmt(rev["meets_rubric"]),
        "c-note-yaml": fmt(art["workflow_yaml"]),
        "c-note-rows": fmt(art["index_rows"]),
        "c-note-runj": fmt(art["run_json"]),
        "c-note-revs": fmt(rev["review_docs"]),
        "c-note-quote": fmt(rev["quotes_log"]),
        "c-note-rubric": fmt(rev["meets_rubric"]),
        "c-active": fmt(len(active)),
        "c-active-sub": f"{fmt(len(dis))} disabled \u00b7 {fmt(len(nia))} not in Actions",
        "c-nosched-active": fmt(len([r for r in active if not sched(r)])),
        "c-sched": fmt(len(withsched)),
        "c-sched-pct": pct(len(withsched), len(rows)),
        "c-total-rows": fmt(len(rows)),
        "c-nosched": fmt(len(rows) - len(withsched)),
        "c-total-min": fmt(cost.get("minutes", 0)),
        "c-wasted-min": fmt(cost.get("wasted_minutes", 0)),
        "c-wasted-pct": pct(cost.get("wasted_minutes", 0), cost.get("minutes", 0)),
        "c-def-nums": f"{fmt(len(rows))} corpus rows decompose as {fmt(len(active))} active + {fmt(len(dis))} manually disabled + {fmt(len(nia))} not in Actions",
        "c-inv-nums": f"{fmt(len(active))} active / {fmt(len(dis))} disabled / {fmt(len(nia))} not in Actions",
    }


def element_re(i):
    # matches <TAG ... id="X" ...>TEXT</TAG> for a simple text element
    return re.compile(r'(<[a-zA-Z]+[^>]*\bid="' + re.escape(i) + r'"[^>]*>)(.*?)(</[a-zA-Z]+>)', re.S)


def main_check(root):
    """Return 0 when every baked literal matches the data, 1 when any is stale (silent)."""
    page = os.path.join(root, "index.html")
    html = open(page, encoding="utf-8", newline="").read()
    want = expected(root)
    stale = []
    for i, v in want.items():
        m = element_re(i).search(html)
        if not m:
            stale.append((i, "<missing>", v)); continue
        cur = re.sub(r"\s+", " ", m.group(2)).strip()
        if cur != v:
            stale.append((i, cur[:60], v[:60]))
    return 1 if stale else 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bake", action="store_true")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--root", default=DEFAULT_ROOT)
    ap.add_argument("--self-test", action="store_true",
                    help="prove --check fails on a drifted literal, in a temp copy; runs anywhere")
    a = ap.parse_args()
    if a.self_test:
        import shutil, tempfile
        src = os.path.abspath(a.root)
        tmp = tempfile.mkdtemp()
        try:
            os.makedirs(os.path.join(tmp, "data"))
            shutil.copy(os.path.join(src, "index.html"), os.path.join(tmp, "index.html"))
            for f in ("workflows.json", "artifacts.json", "reviews.json"):
                shutil.copy(os.path.join(src, "data", f), os.path.join(tmp, "data", f))
            ok_before = main_check(tmp)
            page = os.path.join(tmp, "index.html")
            html = open(page, encoding="utf-8", newline="").read()
            html2 = element_re("c-art-logs").sub(lambda m: m.group(1) + "1" + m.group(3), html, count=1)
            changed = html2 != html
            open(page, "w", encoding="utf-8", newline="").write(html2)
            ok_after = main_check(tmp)
            if not changed:
                print("::error::self-test could not perturb #c-art-logs - the id is missing from index.html")
                return 1
            if ok_before != 0:
                print("::error::self-test: the unmodified copy already fails --check, so the test proves nothing")
                return 1
            if ok_after != 1:
                print("::error::self-test: --check passed after a baked literal was changed")
                return 1
            print("self-test OK: clean copy passes, perturbed copy fails")
            return 0
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
    root = os.path.abspath(a.root)
    page = os.path.join(root, "index.html")
    html = open(page, encoding="utf-8", newline="").read()
    want = expected(root)
    stale = []
    for i, v in want.items():
        m = element_re(i).search(html)
        if not m:
            stale.append((i, "<element missing>", v))
            continue
        cur = re.sub(r"\s+", " ", m.group(2)).strip()
        if cur != v:
            stale.append((i, cur[:60], v[:60]))
    if a.bake:
        for i, v in want.items():
            html = element_re(i).sub(lambda m, v=v: m.group(1) + v + m.group(3), html, count=1)
        open(page, "w", encoding="utf-8", newline="").write(html)   # preserve existing line endings verbatim
        print(f"baked {len(want)} literals into index.html")
        return 0
    if a.check:
        return 1 if stale else 0
    if False:
        if stale:
            for i, cur, v in stale[:12]:
                print(f"::error::index.html #{i}: static text {cur!r} != data {v!r}")
            print(f"::error::{len(stale)} static literal(s) disagree with data/*.json - run: python3 tools/bake_page_numbers.py --bake")
            return 1
        print(f"page literals: {len(want)} checked, all match data/*.json")
        return 0
    for i, v in sorted(want.items()):
        print(f"  {i:<20}{v[:70]}")
    print(f"\n{len(stale)} stale" if stale else "\nall current")
    return 0


if __name__ == "__main__":
    sys.exit(main())
