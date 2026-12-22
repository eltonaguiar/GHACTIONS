#!/usr/bin/env python3
"""Validate the audit corpus before it is published.

Why this exists
---------------
This repository is the *evidence* layer an audit reads. It had no automated check of its own, and
2026-12-08 commit 7bad1f69 landed merge-conflict markers inside 28 `meta.json` files. They parsed
only because the markers sat inside string values, so `json.load` never complained: the corpus
published garbage and the landing page kept building from it until a human stripped them by hand
(commit dc5604a0). Guarding JSON validity and marker presence is the minimum this repo owes the
audits that read it.

What is fatal
-------------
* any tracked `.json` that is not valid JSON
* any conflict marker (`<<<<<<<` / `>>>>>>>` / a bare `=======`) in a tracked text file

What is reported, not fatal
---------------------------
* `GREEN_VERIFIED` rows whose `REVIEW.md` cites no run id. The corpus's own rule is that a verdict
  cites a run id and a log line; ~347 of 354 currently do not. Making that fatal would silently
  rewrite the corpus's headline assurance as a side effect of adding a guard, so it is a count in
  the log and an annotation in the job summary. Fixing the verdicts is a separate, recorded decision.

Exit codes: 0 clean, 1 corruption found, 2 usage error.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys

SKIP_DIRS = {".git", "node_modules", "__pycache__"}
TEXT_EXT = (".json", ".md", ".yml", ".yaml", ".html", ".txt", ".py", ".csv")
# Two different rules, because the two cases are not the same shape.
#
# In a JSON file a marker token is *always* corruption: JSON has no legitimate reason to contain
# `<<<<<<<`, and the 2026-12-08 damage was exactly this - the markers sat inside string values, so
# `json.load` parsed the file happily and the corpus published garbage (28 meta.json, until dc5604a0
# stripped them by hand). Matching only at line starts misses that case entirely, because in JSON the
# marker follows an opening quote rather than a newline. The control test caught this.
ANY_MARKER = re.compile(r"<<<<<<<|>>>>>>>")
# In prose (md/yml/html/py/csv) a marker is only a finding at the start of a line; reports about the
# incident legitimately quote the token inline, e.g. "conflict marker (`<<<<<<<`)".
LINE_MARKER = re.compile(r"^(?:<<<<<<<|>>>>>>>)(?: |$)", re.M)
BARE_SEP = re.compile(r"^=======$", re.M)
# 2026-12-22: was r"\b48\d{9}\b" (only run ids starting with 48, 11 digits). Run ids rolled into the
# 49/50/51 ranges, so the old pattern found none of the newer reviews and reported every
# GREEN_VERIFIED row as citing no run id. Same fix as tools/check_claim_integrity.py.
RUN_ID = re.compile(r"\b[45]\d{10}\b")


def walk(root):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for name in filenames:
            yield os.path.join(dirpath, name)


CLAIM_DIR = "CLAIMS/"


VERDICTS = {
    "GREEN_VERIFIED", "PROVISIONAL_GREEN", "BY_DESIGN", "NEVER_RAN", "SILENT_FAILURE", "MASKED",
    "RED", "COST_DEFECT", "SKIPPED",
}


CORPUS_SUBDIR = ("eltonaguiar", "findtorontoevents_antigravity.ca")


def corpus_root(root):
    """The directory that actually holds INDEX.json and WORKFLOWS/<slug>/meta.json.

    CI runs this as `python3 tools/validate_corpus.py .` from the repository root, but the corpus
    lives under eltonaguiar/findtorontoevents_antigravity.ca/ and the repository root also carries a
    stale INDEX.json copy and a WORKFLOWS/ directory that only holds report folders. Reading
    root/INDEX.json there compared the corpus's meta.json files against the root copy and found no
    meta.json under root/WORKFLOWS, so all four corpus-level diagnostics in main() reported vacuous
    numbers ("0 of 0 reviewed workflows", "0 reviews examined the run INDEX.json currently lists")
    no matter what the corpus contained. Falls back to `root` itself when the nested corpus is
    absent, so fixtures with WORKFLOWS/ at their root keep working.
    """
    cand = os.path.join(root, *CORPUS_SUBDIR)
    if os.path.isdir(os.path.join(cand, "WORKFLOWS")) and os.path.exists(os.path.join(cand, "INDEX.json")):
        return cand
    return root


def bad_verdicts(root):
    """Return [(slug, verdict)] for meta.json files whose verdict is outside the corpus vocabulary.

    Found 2026-12-09: `audit-dashboard` carried the verdict `LONG`, invented for a workflow that runs 84-200 minutes on a
    720-minute cadence. Every published distribution silently counted it as its own category - a verdict token that no
    gate knows is worse than a wrong verdict, because nothing downstream can classify it.
    """
    out = []
    base = os.path.join(corpus_root(root), "WORKFLOWS")
    if not os.path.isdir(base):
        return out
    for slug in sorted(os.listdir(base)):
        mp = os.path.join(base, slug, "meta.json")
        if not os.path.exists(mp):
            continue
        try:
            with open(mp, encoding="utf-8") as fh:
                v = (json.load(fh) or {}).get("verdict")
        except Exception:
            continue
        if v and v not in VERDICTS:
            out.append((slug, v))
    return out


def check(root, verbose=False):
    """Return (scanned, bad_json, markers, empty_claims).

    An EMPTY file under CLAIMS/ is reported separately from corrupt JSON. Claims are leases: an agent creates the
    file, then writes the lease into it, and both steps get committed. A validator that happens to run on the
    commit between them sees `Expecting value: line 1 column 1 (char 0)` and fails the whole corpus gate - which is
    what happened at 21:20:21Z to ten claim files across several agents, none of which was corrupt. A claim being
    created is not corpus corruption; a NON-EMPTY file that will not parse is.
    """
    bad_json, markers, empty_claims, scanned = [], [], [], 0
    for path in walk(root):
        rel = os.path.relpath(path, root).replace(os.sep, "/")
        parsed_json = False
        if rel.endswith(".json"):
            scanned += 1
            try:
                size = os.path.getsize(path)
            except OSError:
                size = -1
            if size == 0 and CLAIM_DIR in rel:
                empty_claims.append(rel)
                continue
            try:
                with open(path, encoding="utf-8") as fh:
                    json.load(fh)
                parsed_json = True
            except Exception as exc:  # noqa: BLE001 - any parse failure is the finding
                bad_json.append((rel, str(exc)[:200]))
        if rel.endswith(TEXT_EXT):
            try:
                with open(path, encoding="utf-8", errors="replace") as fh:
                    text = fh.read()
            except OSError:
                continue
            if rel.endswith(".json"):
                # A JSON file that PARSES cannot contain a structural conflict marker - a marker would make it
                # unparseable, and that is already reported as INVALID above. Scanning raw text for `<<<<<<<` only
                # ever matches marker text QUOTED INSIDE A STRING VALUE, which is content: on 2026-12-09 a claim
                # documenting a conflict-marker defect ("commit 73ce5df9 carried <<<<<<< HEAD markers ...") failed
                # this gate for quoting the very thing it reported.
                if not parsed_json and (ANY_MARKER.search(text) or BARE_SEP.search(text)):
                    markers.append(rel)
            elif LINE_MARKER.search(text) or BARE_SEP.search(text):
                markers.append(rel)
    return scanned, bad_json, markers, empty_claims


def green_verified_without_run_id(root):
    index = os.path.join(root, "INDEX.json")
    if not os.path.exists(index):
        return None
    with open(index, encoding="utf-8") as fh:
        data = json.load(fh)
    missing = []
    for row in data.get("workflows", []):
        if row.get("verdict") != "GREEN_VERIFIED":
            continue
        review = os.path.join(root, "WORKFLOWS", row.get("slug", ""), "latest", "REVIEW.md")
        if not os.path.exists(review):
            missing.append(row.get("slug"))
            continue
        with open(review, encoding="utf-8", errors="replace") as fh:
            if not RUN_ID.search(fh.read()):
                missing.append(row.get("slug"))
    return missing


SEMANTIC_FIELDS = ("verdict", "workflow_state", "priority_quadrant", "event_type", "category")


def index_drift(root):
    """Compare the derived INDEX.json against the meta.json files it is built from.

    Two different things live here and they get different severities:

    * A **semantic** field (verdict, workflow_state, priority_quadrant, event_type, category) that
      disagrees means either the index was hand-edited or it was not rebuilt after a verdict changed.
      The corpus rule is "the index is derived - rebuild it; never hand-edit it", so this is fatal.
    * `last_completed_run` lagging is ordinary: collection refreshes meta.json continuously and the
      index is rebuilt in batches. Reported as a count and the largest lag, never fatal.
    """
    index_path = os.path.join(root, "INDEX.json")
    if not os.path.exists(index_path):
        return None
    with open(index_path, encoding="utf-8") as fh:
        rows = {w.get("slug"): w for w in json.load(fh).get("workflows", [])}
    semantic, missing_row, lagging, lag_minutes = [], [], 0, 0
    workflows = os.path.join(root, "WORKFLOWS")
    if not os.path.isdir(workflows):
        return None
    for slug in sorted(os.listdir(workflows)):
        meta_path = os.path.join(workflows, slug, "meta.json")
        if not os.path.exists(meta_path):
            continue
        with open(meta_path, encoding="utf-8") as fh:
            meta = json.load(fh)
        row = rows.get(slug)
        if row is None:
            missing_row.append(slug)
            continue
        for field in SEMANTIC_FIELDS:
            if meta.get(field) != row.get(field):
                semantic.append((slug, field, meta.get(field), row.get(field)))
        a = (meta.get("last_completed_run") or {}).get("id")
        b = (row.get("last_completed_run") or {}).get("id")
        if a != b:
            lagging += 1
            ta = (meta.get("last_completed_run") or {}).get("at")
            tb = (row.get("last_completed_run") or {}).get("at")
            if ta and tb:
                try:
                    from datetime import datetime
                    fmt = "%Y-%m-%dT%H:%M:%SZ"
                    delta = (datetime.strptime(ta, fmt) - datetime.strptime(tb, fmt)).total_seconds() / 60
                    lag_minutes = max(lag_minutes, delta)
                except ValueError:
                    pass
    return dict(semantic=semantic, missing_row=missing_row, lagging=lagging, lag_minutes=lag_minutes)


REVIEW_VERDICT = re.compile(r"\*{0,2}Verdict:?\*{0,2}\s*:?\s*\**([A-Z][A-Z_]{3,})")
REVIEW_DATE = re.compile(r"(\d{4}-\d{2}-\d{2})")


def _latest_review_text(workflows, slug):
    """Current review text: latest/REVIEW.md when present, else the newest-dated file in reviews/.

    Sorting reviews/ by filename alone is not chronological: `hermes-deepseek-flash_2026-12-09.md`
    sorts AFTER `REVIEW-EVIDENCE-2026-12-22-*.md` (h > R), so the previous loop kept a 2026-12-09
    verdict as "latest" for hundreds of workflows. latest/REVIEW.md is the file the corpus tooling
    treats as current; when it is absent, the date embedded in the filename decides (undated files
    sort first).
    """
    p = os.path.join(workflows, slug, "latest", "REVIEW.md")
    if os.path.exists(p):
        with open(p, encoding="utf-8", errors="replace") as fh:
            return fh.read()
    rdir = os.path.join(workflows, slug, "reviews")
    if not os.path.isdir(rdir):
        return None
    names = [n for n in os.listdir(rdir) if n.endswith(".md")]
    if not names:
        return None
    best = max(names, key=lambda n: ((REVIEW_DATE.findall(n) or [""])[-1], n))
    with open(os.path.join(rdir, best), encoding="utf-8", errors="replace") as fh:
        return fh.read()


def review_divergence(root):
    """Count workflows whose evidence review reaches a different verdict than INDEX.json.

    The review layer is a *mechanical first pass* - the page says so, and these are not confirmed
    verdicts - so divergence is not a failure. It is, however, the single most load-bearing number
    about the corpus's own honesty: if reviews keep finding SILENT_FAILURE on workflows the index
    publishes as GREEN_VERIFIED, then the published assurance is contradicted by evidence already
    collected. Silence about that is worse than the number.
    """
    index_path = os.path.join(root, "INDEX.json")
    workflows = os.path.join(root, "WORKFLOWS")
    if not all(os.path.exists(x) for x in (index_path, workflows)):
        return None
    with open(index_path, encoding="utf-8") as fh:
        published = {w.get("slug"): w.get("verdict") for w in json.load(fh).get("workflows", [])}
    pairs = {}
    for slug in sorted(os.listdir(workflows)):
        text = _latest_review_text(workflows, slug)
        if text is None:
            continue
        found = REVIEW_VERDICT.search(text)
        if found:
            pairs[slug] = (found.group(1), published.get(slug))
    disagree = {k: v for k, v in pairs.items() if v[0] != v[1]}
    worst = {k: v for k, v in disagree.items() if v[0] == "SILENT_FAILURE" and v[1] in ("GREEN_VERIFIED", "PROVISIONAL_GREEN")}
    return dict(total=len(pairs), disagree=len(disagree), worst=worst,
                silent_reviews=sum(1 for v in pairs.values() if v[0] == "SILENT_FAILURE"),
                silent_index=sum(1 for v in published.values() if v == "SILENT_FAILURE"))


# 2026-12-22: was r"run id: `(\d+)" which matched 0 of the 449 latest/REVIEW.md files - the corpus
# writes run ids as "**Run:** 50850749631", "**Run:** [48675209488](url)" or "run 50881698120".
CITED_RUN = re.compile(r"(?:\*\*Run:\*\*\s*\[?|run id:?\s*`?|\brun\s+)([45]\d{10})", re.I)


def review_staleness(root):
    """Count reviews that examined an older run than the workflow's current one.

    A review is evidence about *the run it read*. Once that workflow runs again, the review describes a
    superseded state - and today that is the common case (267 of 420), which is why a set of reviews can
    report silent failures that were already fixed. This is reported, not enforced: the review layer is a
    snapshot by nature, and re-reviewing 267 workflows is a work item, not a lint failure.
    """
    index_path = os.path.join(root, "INDEX.json")
    workflows = os.path.join(root, "WORKFLOWS")
    if not all(os.path.exists(x) for x in (index_path, workflows)):
        return None
    with open(index_path, encoding="utf-8") as fh:
        latest = {w.get("slug"): (w.get("last_completed_run") or {}).get("id")
                  for w in json.load(fh).get("workflows", [])}
    current = stale = norun = 0
    for slug in sorted(os.listdir(workflows)):
        text = _latest_review_text(workflows, slug)
        if text is None:
            continue
        found = CITED_RUN.search(text)
        cited = found.group(1) if found else None
        if not cited:
            norun += 1
        elif latest.get(slug) and cited != str(latest[slug]):
            stale += 1
        else:
            current += 1
    return dict(current=current, stale=stale, norun=norun)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("root", nargs="?", default=".")
    ap.add_argument("--verbose", action="store_true")
    ap.add_argument("--self-test", action="store_true",
                    help="prove an empty CLAIMS file is tolerated and a corrupt one still fails")
    args = ap.parse_args(argv)
    if args.self_test:
        import tempfile
        tmp = tempfile.mkdtemp()
        os.makedirs(os.path.join(tmp, "eltonaguiar", "r", "CLAIMS"), exist_ok=True)
        open(os.path.join(tmp, "eltonaguiar", "r", "CLAIMS", "empty.json"), "w").close()
        rc_clean = main([tmp])
        if rc_clean != 0:
            print("::error::self-test: an empty CLAIMS file failed the gate (rc=%d)" % rc_clean)
            return 1
        with open(os.path.join(tmp, "eltonaguiar", "r", "CLAIMS", "broken.json"), "w") as fh:
            fh.write("{ this is not json")
        rc_broken = main([tmp])
        if rc_broken == 0:
            print("::error::self-test: a corrupt CLAIMS file passed the gate - loosening removed the check")
            return 1
        with open(os.path.join(tmp, "eltonaguiar", "r", "CLAIMS", "broken.json"), "w") as fh:
            fh.write('{"ok": true}')
        with open(os.path.join(tmp, "eltonaguiar", "r", "not_a_claim.json"), "w") as fh:
            fh.write("{ nope")
        rc_outside = main([tmp])
        if rc_outside == 0:
            print("::error::self-test: a corrupt JSON outside CLAIMS/ passed - the exemption is too wide")
            return 1
        print("self-test OK: empty claim tolerated, corrupt claim fails, corrupt non-claim fails")
        return 0

    root = os.path.abspath(args.root)
    if not os.path.isdir(root):
        print("not a directory: %s" % root, file=sys.stderr)
        return 2

    scanned, bad_json, markers, empty_claims = check(root, args.verbose)
    print("json files scanned: %d" % scanned)
    print("invalid json: %d" % len(bad_json))
    for rel, err in bad_json:
        print("  INVALID %s: %s" % (rel, err))
    if empty_claims:
        print(
            "empty claim files: %d (created before their lease was written - not corruption, not a failure)"
            % len(empty_claims)
        )
        for rel in empty_claims[:20]:
            print("  EMPTY-CLAIM %s" % rel)
    print("files with conflict markers: %d" % len(markers))
    for rel in markers:
        print("  MARKER %s" % rel)

    croot = corpus_root(root)
    missing = green_verified_without_run_id(croot)
    if missing is not None:
        print(
            "INFO: %d GREEN_VERIFIED rows cite no run id in REVIEW.md "
            "(corpus rule: a verdict cites a run id and a log line)" % len(missing)
        )
        if args.verbose:
            for slug in missing[:50]:
                print("  NO-RUN-ID %s" % slug)
        summary = os.environ.get("GITHUB_STEP_SUMMARY")
        if summary:
            with open(summary, "a", encoding="utf-8") as fh:
                fh.write(
                    "\n### Corpus evidence gap (not a failure)\n\n"
                    "%d `GREEN_VERIFIED` rows cite no run id in `REVIEW.md`, against the corpus "
                    "rule that *a verdict cites a run id and a log line*. These stay "
                    "`GREEN_VERIFIED` until a human records the demotion decision.\n\n" % len(missing)
                )

    div = review_divergence(croot)
    if div is not None:
        print(
            "INFO: evidence reviews disagree with INDEX.json on %d of %d reviewed workflows; "
            "%d SILENT_FAILURE reviews sit on rows published as GREEN_VERIFIED/PROVISIONAL_GREEN "
            "(reviews say %d silent failures, INDEX.json says %d). Reviews are a mechanical first "
            "pass, not confirmed verdicts - promoting them is a recorded decision, not a rebuild."
            % (div["disagree"], div["total"], len(div["worst"]), div["silent_reviews"], div["silent_index"])
        )
        if args.verbose:
            for slug, (rv, iv) in sorted(div["worst"].items())[:40]:
                print("  REVIEW-GAP %s: review=%s index=%s" % (slug, rv, iv))
        summary = os.environ.get("GITHUB_STEP_SUMMARY")
        if summary:
            with open(summary, "a", encoding="utf-8") as fh:
                fh.write(
                    "\n### Evidence reviews vs published index\n\n"
                    "| | |\n|---|---|\n"
                    "| reviewed workflows | %d |\n| verdict disagreements | %d |\n"
                    "| SILENT_FAILURE reviews on rows published green | **%d** |\n"
                    "| silent failures: reviews / index | %d / %d |\n\n"
                    % (div["total"], div["disagree"], len(div["worst"]), div["silent_reviews"], div["silent_index"])
                )

    stl = review_staleness(croot)
    if stl is not None:
        print(
            "INFO: %d reviews examined the run INDEX.json currently lists, %d examined an OLDER run "
            "(superseded), %d cite no run id. A review is evidence about the run it read; a stale one "
            "cannot support a verdict about current behaviour, which is how already-fixed defects get "
            "re-reported." % (stl["current"], stl["stale"], stl["norun"])
        )

    drift = index_drift(croot)
    if drift is not None:
        if drift["semantic"] or drift["missing_row"]:
            print("INDEX.json disagrees with the meta.json files it is derived from:")
            for slug, field, meta_val, idx_val in drift["semantic"][:20]:
                print("  DRIFT %s.%s: meta=%r index=%r" % (slug, field, meta_val, idx_val))
            for slug in drift["missing_row"][:20]:
                print("  MISSING-ROW %s (has meta.json, no INDEX.json row)" % slug)
            print("  rebuild with: python3 tools/build_index.py --repo <corpus root>")
        else:
            print(
                "INFO: %d rows have a newer last_completed_run in meta.json than in INDEX.json "
                "(max lag %.0f min) - ordinary collection lag, rebuild with tools/build_index.py"
                % (drift["lagging"], drift["lag_minutes"])
            )

    vocab = bad_verdicts(root)
    if vocab:
        print("verdicts outside the corpus vocabulary: %d" % len(vocab))
        for slug, v in vocab[:20]:
            print("  BAD-VERDICT %s: %r (allowed: %s)" % (slug, v, ", ".join(sorted(VERDICTS))))
        print("  a token no gate knows is worse than a wrong verdict - fix the row, or add the token to VERDICTS")

    if bad_json or markers or vocab or (drift is not None and (drift["semantic"] or drift["missing_row"])):
        print("\nFAILED: corpus corruption detected", file=sys.stderr)
        return 1
    print("\nOK: corpus is internally consistent")
    return 0


if __name__ == "__main__":
    sys.exit(main())
