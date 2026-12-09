#!/usr/bin/env python3
"""Derive each workflow's purpose (and each of its jobs' purpose) from the
workflow YAML we already store, so the inventory page can explain a row
instead of only grading it.

Source of truth: eltonaguiar/<repo>/WORKFLOWS/<slug>/workflow.yml (+ meta.json).
Output: data/purpose.json  -- derived, never hand-edited.

A purpose is taken from, in order:
  1. the comment block at the top of the workflow file (the human-written why),
  2. the job's own leading comment block (indented under `jobs:`),
  3. the job's `name:` plus up to three step names.
Nothing here is invented: when a file carries no prose, the purpose says so
and lists the mechanical facts (triggers, job count, steps) instead.
"""
from __future__ import annotations

import json
import os
import re
import sys

try:
    import yaml
except ImportError:  # pragma: no cover - CI image carries PyYAML
    sys.exit("PyYAML is required: pip install pyyaml")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CORPUS = os.path.join(ROOT, "eltonaguiar", "findtorontoevents_antigravity.ca")
WORKFLOWS = os.path.join(CORPUS, "WORKFLOWS")
OUT = os.path.join(ROOT, "data", "purpose.json")
INDEX = os.path.join(ROOT, "data", "workflows.json")
MAX_PURPOSE = 600


_PUNCT = (".", "!", "?", ":", ";", ")")


def clean(lines):
    """Join a comment block into one sentence-run, keeping the boundaries the
    author wrote. Comment markers are stripped wherever they appear (`#`,
    `##`, `# #`), because workflows indent their job comments two levels."""
    parts = []
    for line in lines:
        piece = re.sub(r"^[\s#]+", "", line).strip()
        piece = re.sub(r"^#+\s*", "", piece).strip()
        if piece:
            parts.append(piece)
    out = ""
    for piece in parts:
        if not out:
            out = piece
        elif out.endswith(_PUNCT):
            out += " " + piece
        else:
            out += ". " + piece
    out = re.sub(r"\s+", " ", out).strip()
    return out[:MAX_PURPOSE]


_BOILERPLATE = re.compile(
    r"^(checkout|set up python|setup python|install dependencies|install deps|"
    r"cache pip|cache|upload|download|list results|show summary|"
    r"download all results|download targets|upload results|upload targets|"
    r"uses actions/(checkout|setup-python|cache|upload-artifact|download-artifact))", re.I)
_SCRIPT = re.compile(r"[\w./-]+\.(?:py|sh)\b")


def commands_of(job):
    """Scripts the job actually invokes - the honest answer when it has no prose."""
    found = []
    for step in job.get("steps") or []:
        if not isinstance(step, dict):
            continue
        blob = " ".join(str(step.get(k) or "") for k in ("run", "with"))
        for hit in _SCRIPT.findall(blob):
            name = os.path.basename(hit)
            if name and name not in found:
                found.append(name)
    return found[:3]


def header_comment(raw):
    """The comment block above `name:` / `on:` / `jobs:`."""
    lines = []
    for line in raw.splitlines():
        if line.startswith("#"):
            lines.append(line)
        elif line.strip() == "" and not lines:
            continue
        else:
            break
    return clean(lines)


def job_comment(raw, job_id):
    """Comment block immediately above `  <job_id>:` (indented two spaces)."""
    pattern = re.compile(r"^\s{0,4}" + re.escape(job_id) + r"\s*:\s*(#.*)?$")
    lines = raw.splitlines()
    for i, line in enumerate(lines):
        if pattern.match(line):
            block = []
            j = i - 1
            while j >= 0 and lines[j].strip().startswith("#"):
                block.insert(0, lines[j])
                j -= 1
            return clean(block)
    return ""


def step_label(step):
    if not isinstance(step, dict):
        return ""
    if step.get("name"):
        return str(step["name"])
    if step.get("uses"):
        return "uses " + str(step["uses"]).split("@")[0]
    run = str(step.get("run") or "").strip().splitlines()
    if run:
        first = run[0].strip()
        return first[:60] + ("…" if len(first) > 60 else "")
    return ""


def triggers_of(doc):
    on = doc.get("on", doc.get(True, doc.get("'on'")))
    if isinstance(on, str):
        on = {on: {}}
    if isinstance(on, list):
        on = {k: {} for k in on}
    if not isinstance(on, dict):
        return [], []
    crons = []
    sched = on.get("schedule")
    if isinstance(sched, list):
        for s in sched:
            if isinstance(s, dict) and s.get("cron"):
                crons.append(str(s["cron"]))
    elif isinstance(sched, dict) and sched.get("cron"):
        crons = [str(sched["cron"])]
    return sorted(on.keys()), crons


def build_one(slug, row):
    wf_path = os.path.join(WORKFLOWS, slug, "workflow.yml")
    if not os.path.exists(wf_path):
        return {"slug": slug, "name": row.get("file") or slug,
                "purpose": "workflow YAML not captured for this entry (residue or removed file).",
                "purpose_source": "absent", "triggers": row.get("triggers") or [],
                "crons": [], "jobs": []}
    raw = open(wf_path, encoding="utf-8", errors="replace").read()
    try:
        doc = yaml.safe_load(raw) or {}
    except Exception as exc:  # a broken YAML still gets a row, flagged
        return {"slug": slug, "name": row.get("file") or slug,
                "purpose": "workflow YAML did not parse: " + str(exc)[:160],
                "purpose_source": "parse_error", "triggers": row.get("triggers") or [],
                "crons": [], "jobs": []}
    if not isinstance(doc, dict):
        doc = {}
    name = doc.get("name") or row.get("file") or slug
    trig, crons = triggers_of(doc)
    purpose = header_comment(raw)
    source = "header_comment"
    jobs_doc = doc.get("jobs") if isinstance(doc.get("jobs"), dict) else {}
    jobs, details = [], []
    for job_id, job in jobs_doc.items():
        job = job if isinstance(job, dict) else {}
        steps = job.get("steps") if isinstance(job.get("steps"), list) else []
        labels = [s for s in (step_label(s) for s in steps) if s]
        purpose_j = job_comment(raw, str(job_id))
        src = "comment" if purpose_j else ""
        cmds = commands_of(job)
        substantive = [l for l in labels if not _BOILERPLATE.match(l)][:3]
        detail = "; ".join(substantive) if substantive else ""
        if cmds:
            detail = ("runs " + ", ".join(cmds)) + (" — " + detail if detail else "")
        if not purpose_j:
            if job.get("name"):
                purpose_j = "%s — %d step%s%s" % (
                    job["name"], len(steps), "" if len(steps) == 1 else "s",
                    (": " + detail) if detail else "")
                src = "job_name"
            elif detail:
                purpose_j = "%d step%s: %s" % (len(steps), "" if len(steps) == 1 else "s", detail)
                src = "steps"
            else:
                purpose_j = "no steps captured"
                src = "empty"
        runs_on = job.get("runs-on")
        if isinstance(runs_on, list):
            runs_on = ", ".join(str(x) for x in runs_on)
        if detail and len(details) < 2:
            details.append(("%s: %s" % (job_id, detail)) if len(jobs_doc) > 1 else detail)
        jobs.append({
            "id": str(job_id),
            "name": str(job.get("name") or job_id),
            "runs_on": str(runs_on) if runs_on else "",
            "steps": len(steps),
            "step_labels": labels[:6],
            "purpose": purpose_j[:MAX_PURPOSE],
            "purpose_source": src,
        })
    if not purpose:
        bits = [("%d job%s" % (len(jobs), "" if len(jobs) == 1 else "s")) if jobs else "no jobs",
                "triggered by " + ", ".join(trig) if trig else "no trigger captured"]
        if crons:
            bits.append("cron " + ", ".join(crons[:2]))
        purpose = "%s — %s." % (name, "; ".join(bits))
        if details:
            purpose += " " + "; ".join(details) + "."
        source = "derived"
    lr = (row.get("last_completed_run") or {})
    return {
        "slug": slug,
        "name": str(name),
        "purpose": purpose,
        "purpose_source": source,
        "triggers": trig or (row.get("triggers") or []),
        "crons": crons,
        "jobs": jobs,
        "last_run": {"at": lr.get("at"), "conclusion": lr.get("conclusion"), "id": lr.get("id")},
    }


def main():
    index = json.load(open(INDEX, encoding="utf-8"))
    rows = index.get("workflows") or []
    out = {}
    for row in rows:
        slug = row.get("slug")
        if not slug:
            continue
        out[slug] = build_one(slug, row)
    payload = {
        "schema": "gha-purpose/v1",
        "derived_from": "WORKFLOWS/<slug>/workflow.yml + meta.json (see tools/build_purpose.py)",
        "count": len(out),
        "workflows": out,
    }
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(payload, fh, indent=1, sort_keys=True)
        fh.write("\n")
    srcs = {}
    for v in out.values():
        srcs[v["purpose_source"]] = srcs.get(v["purpose_source"], 0) + 1
    jobs = sum(len(v["jobs"]) for v in out.values())
    print("wrote %s: %d workflows, %d jobs, purpose sources %s"
          % (os.path.relpath(OUT, ROOT), len(out), jobs, srcs))


if __name__ == "__main__":
    main()
