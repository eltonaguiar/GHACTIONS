#!/usr/bin/env python3
"""Derive each workflow's purpose (and each of its jobs' purpose) from the
workflow YAML we already store, so the inventory page can explain a row
instead of only grading it.

Source of truth: eltonaguiar/<repo>/WORKFLOWS/<slug>/latest/workflow.yml (+ meta.json).

2026-12-10: this used to read WORKFLOWS/<slug>/workflow.yml - the legacy root copy. There are TWO copies of
every workflow YAML, and tools/refresh_workflow_yaml.py only maintains `latest/`. Measured today: 443 slugs
have both copies and **298 of them differ** (67%); meme-scanner-v2's root copy still advertises the retired
176-runs/day crons while `latest/` carries the current 48/day. So this builder was generating the published
purpose/job data from a file that disagrees with main for two thirds of the repo, while the freshness gate
reported "421 current / 0 stale" about the other copy. Read `latest/`, fall back to the root copy only when
no `latest/` exists (4 slugs), and say which was used in `derived_from`.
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


# --------------------------------------------------------------- cron phrasing
_DAY_NAMES = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
_MONTH_NAMES = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
                "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def _field_values(spec, lo, hi, names=None):
    """Expand one cron field into the set of values it matches."""
    out = set()
    for part in str(spec).split(","):
        part = part.strip()
        if not part:
            continue
        step = 1
        if "/" in part:
            part, _, step_s = part.partition("/")
            step = int(step_s)
        if part in ("*", "?"):
            a, b = lo, hi
        elif "-" in part:
            a_s, _, b_s = part.partition("-")
            a, b = int(a_s), int(b_s)
        else:
            v = int(part)
            a = b = v
        if names and a == b and 0 <= a < len(names):
            out.add(a)
        for v in range(a, b + 1, step):
            out.add(v)
    return out


def _ord(n):
    return "%d%s" % (n, "th" if 10 <= n % 100 <= 20 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th"))


def cron_explain(expr):
    """Turn a cron line into (phrase, detail, runs_per_day).

    Handles both GitHub's 5-field and 6-field (leading seconds) forms by
    simulating a week of minutes instead of guessing at the phrase grammar -
    the counts and example times come from the same walk the runner does.
    """
    expr = " ".join(str(expr).split())
    fields = expr.split(" ")
    if len(fields) not in (5, 6):
        return {"expr": expr, "phrase": "unrecognised cron (%d fields)" % len(fields),
                "detail": "", "per_day": None, "times": []}
    if len(fields) == 5:
        sec_spec, min_spec, hour_spec, dom_spec, mon_spec, dow_spec = "0", *fields
    else:
        sec_spec, min_spec, hour_spec, dom_spec, mon_spec, dow_spec = fields
    try:
        secs = sorted(_field_values(sec_spec, 0, 59))
        mins = _field_values(min_spec, 0, 59)
        hours = _field_values(hour_spec, 0, 23)
        doms = _field_values(dom_spec, 1, 31)
        mons = _field_values(mon_spec, 1, 12)
        dows = _field_values(dow_spec, 0, 6)
    except (ValueError, TypeError):
        return {"expr": expr, "phrase": "unrecognised cron", "detail": "", "per_day": None, "times": []}

    # ---- phrase -------------------------------------------------------
    all_min = min_spec in ("*", "*/1")
    all_hour = hour_spec in ("*", "*/1")
    all_dom = dom_spec in ("*", "*/1")
    all_mon = mon_spec in ("*", "*/1")
    all_dow = dow_spec in ("*", "*/1")
    sec_txt = ""
    if not (sec_spec == "0" or sec_spec == ""):
        if len(secs) == 1:
            sec_txt = ":%02d" % secs[0]
        else:
            sec_txt = " (seconds %s)" % ", ".join(str(x) for x in secs[:6])

    # how often, ignoring the calendar
    if all_min and all_hour:
        cadence = "every minute" if sec_txt else "every minute"
    elif all_hour and not all_min:
        if min_spec.startswith("*/"):
            cadence = "every %s minutes" % min_spec[2:]
        elif "/" in min_spec and "-" in min_spec:
            cadence = "every %s minutes" % min_spec.split("/")[1]
        elif len(mins) == 1:
            cadence = "every hour"
        else:
            cadence = "%d times an hour" % len(mins)
    elif hour_spec.startswith("*/") and not all_hour:
        cadence = "every %s hours" % hour_spec[2:]
    elif len(hours) == 1 and len(mins) == 1:
        cadence = "once a day"
    elif len(hours) == 1:
        cadence = "%d times a day" % len(mins)
    elif len(mins) == 1:
        cadence = "%d times a day (every %d h)" % (len(hours), max(1, 24 // len(hours)))
    else:
        cadence = "%d times a day" % (len(hours) * len(mins))

    # when, as a clock time
    if all_min and all_hour:
        when = ("at second%s %s" % ("s" if len(secs) > 1 else "", ", ".join(str(x) for x in secs[:6]))) if sec_txt else ""
    elif len(hours) == 1 and len(mins) == 1:
        when = "at %02d:%02d%s" % (sorted(hours)[0], sorted(mins)[0], sec_txt)
    elif len(hours) == 1:
        when = "at %02d:%s%s" % (sorted(hours)[0],
                                 "/".join("%02d" % m for m in sorted(mins)[:6]), sec_txt)
    elif "/" in min_spec and "-" in min_spec:
        when = "starting at :%02d%s" % (sorted(mins)[0], sec_txt)
    elif len(mins) == 1:
        when = "at :%02d%s" % (sorted(mins)[0], sec_txt)
    elif len(mins) <= 6:
        when = "at " + ", ".join(":%02d" % m for m in sorted(mins))
    else:
        when = ""

    # calendar qualifier
    cal = ""
    if not all_dow:
        if dows == set(range(0, 5)):
            cal = "Sun–Thu"
        elif dows == set(range(1, 6)):
            cal = "Mon–Fri"
        elif dows == {0, 6}:
            cal = "on weekends"
        elif len(dows) <= 3:
            cal = "on " + "/".join(_DAY_NAMES[d] for d in sorted(dows))
        else:
            cal = "%d days a week" % len(dows)
    if not all_dom:
        if len(doms) == 1:
            cal = (cal + "; " if cal else "") + "on the %s of the month" % _ord(next(iter(doms)))
        elif len(doms) <= 4:
            cal = (cal + "; " if cal else "") + "on the " + ", ".join(_ord(d) for d in sorted(doms))
    if not all_mon:
        names = ", ".join(_MONTH_NAMES[m - 1] for m in sorted(mons)) if len(mons) <= 4 else "%d months" % len(mons)
        cal = (cal + "; " if cal else "") + "in " + names

    phrase = cadence
    if when:
        phrase += " " + when
    if cal:
        phrase += ", " + cal
    phrase = phrase[0].upper() + phrase[1:] if phrase else phrase

    # ---- simulate a week for the honest counts and example times -------
    import datetime as _dt
    start = _dt.datetime(2026, 1, 5, 0, 0, 0)  # a Monday, UTC
    times, total = [], 0
    per_day_hits = {}
    for day in range(7):
        day_start = start + _dt.timedelta(days=day)
        weekday = (day_start.weekday() + 1) % 7          # cron: 0 = Sunday
        day_ok = (weekday in dows)
        count = 0
        for hour in sorted(hours):
            for minute in sorted(mins):
                if (minute not in mins) or (hour not in hours):
                    continue
                if not day_ok:
                    continue
                count += max(len(secs), 1)
                if len(times) < 8:
                    for sec in secs[:2] if len(secs) > 1 else secs:
                        times.append("%02d:%02d:%02d" % (hour, minute, sec))
        per_day_hits[day] = count
        total += count
    total = sum(per_day_hits.values())
    seen, uniq = set(), []
    for t in times:
        if t not in seen:
            seen.add(t)
            uniq.append(t)
    per_day = total / 7.0
    if total and per_day < 1:
        rate = "%d runs/week" % total
    elif total % 7 == 0:
        n = total // 7
        rate = "%d run%s/day" % (n, "" if n == 1 else "s")
    else:
        rate = "%.1f runs/day" % per_day
    return {"expr": expr, "phrase": phrase,
            "detail": "UTC; %s; e.g. %s" % (rate, ", ".join(uniq[:4]) or "—"),
            "per_day": round(per_day, 2), "times": uniq}


def build_one(slug, row):
    # Prefer the maintained copy. The root-level workflow.yml is a legacy duplicate that
    # refresh_workflow_yaml.py does not touch; on 2026-12-10 298 of 443 slugs disagreed with it.
    wf_path = os.path.join(WORKFLOWS, slug, "latest", "workflow.yml")
    _wf_source = "latest/workflow.yml"
    if not os.path.exists(wf_path):
        wf_path = os.path.join(WORKFLOWS, slug, "workflow.yml")
        _wf_source = "workflow.yml (legacy root copy - no latest/ present)"
    if not os.path.exists(wf_path):
        return {"slug": slug, "name": row.get("file") or slug,
                "purpose": "workflow YAML not captured for this entry (residue or removed file).",
                "purpose_source": "absent", "triggers": row.get("triggers") or [],
                "crons": [], "cron_explained": [], "jobs": []}
    raw = open(wf_path, encoding="utf-8", errors="replace").read()
    try:
        doc = yaml.safe_load(raw) or {}
    except Exception as exc:  # a broken YAML still gets a row, flagged
        return {"slug": slug, "name": row.get("file") or slug,
                "purpose": "workflow YAML did not parse: " + str(exc)[:160],
                "purpose_source": "parse_error", "triggers": row.get("triggers") or [],
                "crons": [], "cron_explained": [], "jobs": []}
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
        "cron_explained": [cron_explain(c) for c in crons],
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
        "derived_from": ("WORKFLOWS/<slug>/latest/workflow.yml + meta.json (falls back to the legacy root "
                         "copy when no latest/ exists; see tools/build_purpose.py)"),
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
