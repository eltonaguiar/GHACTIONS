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
        # Measure the slug, not one arbitrarily chosen file. A slug's evidence is the
        # union of its review documents: adding a stub (__SUSPECT.md, REVIEW-LONGRUN-*.md)
        # must not REDUCE what the corpus is said to hold. The previous newest-wins rule
        # did exactly that -- 312 -> 304 verdicts across 128 slugs -- and --check then
        # reported it as "the corpus has FEWER items", i.e. as though documents had been
        # deleted. Sizes still come from the newest document so the size series stays
        # comparable with the recorded figures.
        # 2026-12-10: a TRACKED file can be absent from the working tree -- `git ls-files` lists
        # the index, not the disk. This repo's corpus is shared by several agents in one working
        # tree, so an unstaged deletion by a peer (`git status` showed " D") reached this tool and
        # crashed it with FileNotFoundError, taking down the whole gate. Name the file and carry
        # on: the missing document contributes nothing, and the warning says so rather than
        # silently under-counting.
        texts = {}
        _missing = []
        for n in mds:
            fp = os.path.join(repo, n)
            if not os.path.exists(fp):
                _missing.append(n)
                continue
            texts[n] = open(fp, encoding="utf-8", errors="replace").read()
        if _missing:
            print(f"::warning::count_reviews::tracked review file(s) missing from the working tree "
                  f"and therefore not measured: {', '.join(_missing)}")
        if not texts:
            no_review.append(slug)
            continue
        mds = [n for n in mds if n in texts]
        newest = texts[mds[-1]]
        p = os.path.join(repo, mds[-1])
        t = newest
        _verdict = any(any(v in s for v in VERDICTS) for s in texts.values())
        _quotes = any(QUOTE.search(s) for s in texts.values())
        _runid = any(RUNID.search(s) for s in texts.values())
        _rubric = any(
            any(v in s for v in VERDICTS) and QUOTE.search(s) and RUNID.search(s)
            for s in texts.values())
        docs.append({
            "slug": slug,
            "bytes": len(newest.encode("utf-8")),
            "cites_run_id": bool(_runid),
            "states_verdict": bool(_verdict),
            "quotes_log": bool(_quotes),
            "meets_rubric": bool(_rubric),
        })
    # meets_rubric is already decided per slug above: ONE document must carry verdict +
    # run id + excerpt. Recomputing it as the AND of the three union flags would accept a
    # slug whose verdict, run id and quote come from three different files -- the opposite
    # of what "a verdict cites a run id and a log line" means.
    sizes = [d["bytes"] for d in docs] or [0]
    return {
        "schema": "corpus-reviews/v1",
        "generated_at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "basis": "the UNION of TRACKED WORKFLOWS/<slug>/reviews/*.md per slug (git ls-files, via tools/corpus_files.py, so a working tree with untracked dirs cannot inflate it). Not the newest file: adding a stub must not reduce what the corpus holds, and meets_rubric still needs ONE document to carry verdict + run id + excerpt. quotes_log means a fenced block or a blockquote, not the word 'log'. 2026-12-10: the basis string said 'newest' while the code already unioned.",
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
        # Sizes describe the documents; they are not evidence. An edit that trims a review
        # by one byte moved median_bytes 1125 -> 1124 and failed this gate as "lost
        # evidence", which is not what a shrink means. Counts still fail hard.
        SIZE_KEYS = {"median_bytes", "max_bytes"}
        # slugs_without_review is an INVERSE metric: fewer slugs without a review is
        # more evidence, not less. Treated as a normal counter it failed the gate on
        # 2027-01-02 with "recorded 18 now 17" while review_docs went 461 -> 463 --
        # growth misreported as loss. For inverse keys the loss direction is a RISE.
        INVERSE_KEYS = {"slugs_without_review"}
        diffs = {k: (old.get(k), got[k]) for k in got if k not in VOLATILE and old.get(k) != got[k]}
        shrink = {k: v for k, v in diffs.items()
                  if k not in SIZE_KEYS and isinstance(v[0], (int, float))
                  and (v[1] > v[0] if k in INVERSE_KEYS else v[1] < v[0])}
        grow = {k: v for k, v in diffs.items() if k not in shrink}
        if shrink:
            # Fewer logs/reviews/rows than the published figure = evidence was lost. That is the defect.
            print("::error::the corpus has FEWER items than the published figures: "
                  + ", ".join(f"{k} recorded {v[0]} now {v[1]}"
                               + (" (inverse metric: higher is worse)" if k in INVERSE_KEYS else "")
                               for k, v in shrink.items()))
            print("::error::if the loss is real, re-run with --write to publish it; if not, restore the files")
            return 1
        if grow:
            # Growth is the corpus working as intended (peers add reviews and logs continuously). Failing here
            # made the gate red every few minutes, which trains everyone to ignore red. Warn and keep going;
            # --write is how the page catches up, and the page-literals check keeps the page honest meanwhile.
            print("::warning::the corpus has more items than the published figures: "
                  + ", ".join(f"{k} recorded {v[0]} now {v[1]}" for k, v in grow.items())
                  + " - run this tool with --write to publish the new counts")
        print(json.dumps({k: got[k] for k in sorted(got) if k not in VOLATILE}, sort_keys=True)[:200])
        return 0
    print(json.dumps(got, indent=1, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
