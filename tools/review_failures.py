#!/usr/bin/env python3
"""Generate evidence-grade review stubs for FAIL/SUSPECT workflows.

Reads reports/schedule-sweep-*.json + retained logs. Cites one redacted log
line per finding, names the mechanism, and states what the next run must show.
No API calls.
"""
import gzip, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CORPUS = ROOT / "eltonaguiar" / "findtorontoevents_antigravity.ca"
WF = CORPUS / "WORKFLOWS"
RUNS = CORPUS / "runs"
SWEEP = CORPUS / "reports" / "schedule-sweep-2026-12-09.json"
WORKLIST = CORPUS / "reports" / "fail-worklist-2026-12-09.md"

REDACT = [
    (re.compile(r"(https?://)[^/\s:@]+:[^/\s@]+@"), r"\1REDACTED:REDACTED@"),
    (re.compile(r"(?i)\b(bearer)\s+[A-Za-z0-9\-._~+/]+=*"), r"\1 REDACTED"),
    (re.compile(r"(?i)\b(password|passwd|pwd|secret|token|api[_-]?key|apikey|access[_-]?key)\b(\s*[=:]\s*)\S+"), r"\1\2REDACTED"),
    (re.compile(r"AKIA[0-9A-Z]{16}"), "REDACTED_AWS"),
    (re.compile(r"gh[pousr]_[A-Za-z0-9]{20,}"), "REDACTED_GH"),
    (re.compile(r"sk-[A-Za-z0-9]{20,}"), "REDACTED_SK"),
    (re.compile(r"([?&](?:key|token|apikey|api_key)=)[^&\s]+", re.I), r"\1REDACTED"),
]

PAT = [
    ("traceback", re.compile(r"Traceback \(most recent call last\)", re.I)),
    ("module_not_found", re.compile(r"ModuleNotFoundError|ImportError: cannot import", re.I)),
    ("file_not_found", re.compile(r"FileNotFoundError|No such file or directory", re.I)),
    ("db_error", re.compile(r"OperationalError|Access denied for user|Lost connection to MySQL", re.I)),
    ("failed_step", re.compile(r"##\[error\]|Process completed with exit code [1-9]")),
    ("http_404", re.compile(r"(?i)(\bHTTP[^\n]{0,12}\b404\b|\bstatus(?:[_ ]?code)?\s*[=:]\s*404\b|Client Error: 404|404 Not Found|Not Found \(404\)|\b404\b[^\n]{0,20}\bNot Found\b)")),
    ("http_401_403", re.compile(r"(?i)(\bHTTP[^\n]{0,12}\b(?:401|403)\b|\bstatus(?:[_ ]?code)?\s*[=:]\s*(?:401|403)\b|Client Error: (?:401|403)|Unauthorized|Forbidden)")),
    ("rate_limited", re.compile(r"rate.?limit|429 Too Many", re.I)),
    ("timeout", re.compile(r"timed? ?out|TimeoutError", re.I)),
    ("permission", re.compile(r"Permission denied", re.I)),
]
EXC = re.compile(r"\b([A-Za-z_][A-Za-z0-9_.]*(?:Error|Exception|Exit))\b")


def redact(s):
    for rx, repl in REDACT:
        s = rx.sub(repl, s)
    return s.strip()


def first_evidence(slug):
    """Return (kind, redacted_line, logfile) for the first failure-shaped line."""
    d = RUNS / slug
    if not d.is_dir():
        return None
    logs = sorted(d.rglob("*.log.gz"))
    # prefer the newest run id
    logs.sort(key=lambda p: p.name, reverse=True)
    for lg in logs:
        try:
            with gzip.open(lg, "rt", errors="ignore") as f:
                for line in f:
                    line = line.rstrip("\n")
                    if len(line) > 400:
                        line = line[:400] + " …"
                    low = line.lower()
                    # git plumbing noise is not a failure, even if a branch name contains 404
                    if any(t in low for t in ("[new branch]", "-> origin/", "-> upstream/", "from https://", "remote: ")) \
                       and not any(t in low for t in ("error", "fail", "traceback")):
                        continue
                    for kind, rx in PAT:
                        if rx.search(line):
                            if not line.strip():
                                continue
                            return kind, redact(line), f"runs/{slug}/{lg.relative_to(d)}"
        except Exception:
            continue
    return None


def main():
    sweep = json.loads(SWEEP.read_text(encoding="utf-8"))
    targets = [w for w in sweep["workflows"] if w["severity"] in ("FAIL", "SUSPECT")]
    written = []
    for w in targets:
        slug = w["slug"]
        ev = first_evidence(slug)
        kind, line, src = ev if ev else ("none", "no failure-shaped line found", "—")
        exc = EXC.search(line)
        mech = exc.group(1) if exc else kind
        verdict = "RED" if w["severity"] == "FAIL" else "SUSPECT"
        d = WF / slug / "reviews"
        d.mkdir(parents=True, exist_ok=True)
        out = d / "REVIEW-2026-12-09.md"
        body = f"""# Review — {slug}

- **Date:** 2026-12-09
- **Verdict:** `{verdict}` ({w['severity']})
- **Event:** {w.get('event_type')} · **Quadrant:** {w.get('quadrant')} · **Runs:** {w.get('runs')} · **Fail%:** {w.get('failure_pct')}
- **Logs held:** {w.get('logs')}

## Mechanism
Signature class `{kind}`; nearest exception token: `{mech}`.

## Evidence (redacted)
`{src}`
```
{line}
```

## What the next run must show
- No new `{kind}` hit in this workflow's log.
- The step that produced the cited line completes without `##[error]`.

## Status
OPEN — this is a mechanical first pass. A human/agent review must confirm the
mechanism against the workflow YAML (`latest/workflow.yml`) before a fix is proposed.
"""
        out.write_text(body, encoding="utf-8")
        written.append((verdict, slug, kind, src))

    WORKLIST.parent.mkdir(parents=True, exist_ok=True)
    lines = ["# FAIL / SUSPECT worklist — 2026-12-09", "",
             f"Generated from the log sweep. {sum(1 for x in written if x[0]=='RED')} RED, "
             f"{sum(1 for x in written if x[0]=='SUSPECT')} SUSPECT. One review file per workflow.",
             "", "| Verdict | Workflow | Signature | Evidence file |", "|---|---|---|---|"]
    for v, slug, kind, src in sorted(written):
        lines.append(f"| {v} | `{slug}` | {kind} | `{src}` |")
    WORKLIST.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps({"reviews": len(written), "worklist": str(WORKLIST)}))


if __name__ == "__main__":
    main()
