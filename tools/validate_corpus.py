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
RUN_ID = re.compile(r"\b48\d{9}\b")


def walk(root):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for name in filenames:
            yield os.path.join(dirpath, name)


def check(root, verbose=False):
    bad_json, markers, scanned = [], [], 0
    for path in walk(root):
        rel = os.path.relpath(path, root)
        if rel.endswith(".json"):
            scanned += 1
            try:
                with open(path, encoding="utf-8") as fh:
                    json.load(fh)
            except Exception as exc:  # noqa: BLE001 - any parse failure is the finding
                bad_json.append((rel, str(exc)[:200]))
        if rel.endswith(TEXT_EXT):
            try:
                with open(path, encoding="utf-8", errors="replace") as fh:
                    text = fh.read()
            except OSError:
                continue
            if rel.endswith(".json"):
                if ANY_MARKER.search(text) or BARE_SEP.search(text):
                    markers.append(rel)
            elif LINE_MARKER.search(text) or BARE_SEP.search(text):
                markers.append(rel)
    return scanned, bad_json, markers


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


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("root", nargs="?", default=".")
    ap.add_argument("--verbose", action="store_true")
    args = ap.parse_args(argv)

    root = os.path.abspath(args.root)
    if not os.path.isdir(root):
        print("not a directory: %s" % root, file=sys.stderr)
        return 2

    scanned, bad_json, markers = check(root, args.verbose)
    print("json files scanned: %d" % scanned)
    print("invalid json: %d" % len(bad_json))
    for rel, err in bad_json:
        print("  INVALID %s: %s" % (rel, err))
    print("files with conflict markers: %d" % len(markers))
    for rel in markers:
        print("  MARKER %s" % rel)

    missing = green_verified_without_run_id(root)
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

    if bad_json or markers:
        print("\nFAILED: corpus corruption detected", file=sys.stderr)
        return 1
    print("\nOK: corpus is internally consistent")
    return 0


if __name__ == "__main__":
    sys.exit(main())
