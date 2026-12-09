#!/usr/bin/env python3
"""Measure the evidence layer: how many review documents actually meet the corpus rubric.

Why this exists
---------------
The corpus's own rule is: *"A verdict cites a run id and a log line."* On 2026-12-09 the tree held
**433** review documents and the landing page reported **86 review stubs**. Measuring them against the
rule gave a different picture:

  433 review documents
  404 cite a run id
  418 state a verdict
    3 contain a quoted log excerpt (a fenced block or a blockquote)
    2 meet the rubric (verdict + run id + cited excerpt)

So "86 stubs" understated by roughly 5x, and the 402 GREEN_VERIFIED verdicts on the page rest on
documents that, by the corpus's own standard, are not evidence. A count without a definition is not a
number, so every one of these is defined here and re-measured from the tree.

Definitions:
  review_doc          the newest WORKFLOWS/<slug>/reviews/*.md, one per slug
  cites_run_id        an integer of 10-12 digits anywhere in the document
  states_verdict      one of the corpus verdict words
  quotes_log          a fenced block (```) or a blockquote line (>) - an actual excerpt, not the word "log"
  meets_rubric        states_verdict AND cites_run_id AND quotes_log
"""
import argparse, datetime, json, os, re, statistics, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from corpus_files import tracked_files

DEFAULT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VERDICTS = ("GREEN_VERIFIED", "PROVISIONAL_GREEN", "SILENT_FAILURE", "RED", "BY_DESIGN",
            "NEVER_RAN", "COST_DEFECT", "SKIPPED", "UNVERIFIABLE")
RUNID = re.compile(r"\b(\d{10,12})\b")
QUOTE = re.compile(r"```|^\s*>\s*\S", re.M)


def measure(root):
    repo = os.path.join(root, "eltonaguiar", "findtorontoevents_antigravity.ca")
    files = tracked_files(root, repo)
    by_slug = {}
    for f in files:
        parts = f.split("/")
        if len(parts) > 2 and parts[0] == "WORKFLOWS" and parts[2] == "reviews" and f.endswith(".md"):
            by_slug.setdefault(parts[1], []).append(f)
    all_slugs = sorted({f.split("/")[1] for f in files if f.startswith("WORKFLOWS/") and len(f.split("/")) > 2})
    docs = []
    no_review = []
    for slug in all_slugs:
        mds = sorted(by_slug.get(slug, []))
        if not mds:
            no_review.append(slug)
            continue
        p = os.path.join(repo, mds[-1])
        t = open(p, encoding="utf-8", errors="replace").read()
        docs.append({
            "slug": slug,
            "bytes": len(t.encode("utf-8")),
            "cites_run_id": bool(RUNID.search(t)),
            "states_verdict": any(v in t for v in VERDICTS),
            "quotes_log": bool(QUOTE.search(t)),
        })
    for d in docs:
        d["meets_rubric"] = d["cites_run_id"] and d["states_verdict"] and d["quotes_log"]
    sizes = [d["bytes"] for d in docs] or [0]
    return {
        "schema": "corpus-reviews/v1",
        "generated_at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "basis": "newest TRACKED WORKFLOWS/<slug>/reviews/*.md per slug (git ls-files, via tools/corpus_files.py, so a working tree with untracked dirs cannot inflate it); quotes_log means a fenced block or a blockquote, not the word 'log'",
        "review_docs": len(docs),
        "slugs_without_review": len(no_review),
        "cites_run_id": sum(d["cites_run_id"] for d in docs),
        "states_verdict": sum(d["states_verdict"] for d in docs),
        "quotes_log": sum(d["quotes_log"] for d in docs),
        "meets_rubric": sum(d["meets_rubric"] for d in docs),
        "median_bytes": int(statistics.median(sizes)),
        "max_bytes": max(sizes),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--root", default=DEFAULT_ROOT)
    a = ap.parse_args()
    root = os.path.abspath(a.root)
    got = measure(root)
    out = os.path.join(root, "data", "reviews.json")
    if a.write:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8", newline="\n") as fh:
            json.dump(got, fh, indent=1, sort_keys=True)
            fh.write("\n")
        print("reviews measured: " + json.dumps({k: got[k] for k in ("review_docs", "cites_run_id", "states_verdict", "quotes_log", "meets_rubric")}))
        return 0
    if a.check:
        if not os.path.exists(out):
            print("::error::data/reviews.json missing - run tools/count_reviews.py --write")
            return 1
        old = json.load(open(out, encoding="utf-8"))
        VOLATILE = {"schema", "generated_at", "basis"}
        diff = {k: (old.get(k), got[k]) for k in got if k not in VOLATILE and old.get(k) != got[k]}
        if diff:
            print("::error::data/reviews.json is stale: " + ", ".join(f"{k} recorded {v[0]} measured {v[1]}" for k, v in diff.items()))
            return 1
        print("reviews: " + json.dumps({k: got[k] for k in ("review_docs", "quotes_log", "meets_rubric")}) + " - agrees with the tree")
        return 0
    print(json.dumps(got, indent=1, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
