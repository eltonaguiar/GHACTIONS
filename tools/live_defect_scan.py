#!/usr/bin/env python3
"""Live defect scan over origin/main (not the corpus snapshot).

Mirrors the defect classes from static_defect_scan.py but reads each workflow
YAML from the target repo's origin/main via `git show origin/main:<path>`,
so the counts describe shipped code, not a stale capture.

No API calls. Emits data/live-defects-2026-12-09.{md,json}.
"""
import json
import os
import re
import subprocess
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
OUT_MD = DATA / "live-defects-2026-12-09.md"
OUT_JSON = DATA / "live-defects-2026-12-09.json"

REPO = Path(os.environ.get("GHA_TARGET_REPO", "C:/Users/zerou/findtorontoevents_antigravity.ca"))
GIT = os.environ.get("GIT_BIN", "C:/Program Files/Git/cmd/git.exe")

_CACHE = {}


def wf(path: str):
    if path in _CACHE:
        return _CACHE[path]
    try:
        r = subprocess.run([GIT, "-C", str(REPO), "show", f"origin/main:{path}"],
                           capture_output=True, timeout=60)
        if r.returncode == 0 and r.stdout.strip():
            _CACHE[path] = r.stdout.decode("utf-8", errors="replace")
            return _CACHE[path]
    except Exception:
        pass
    return None


def ls_workflows():
    r = subprocess.run([GIT, "-C", str(REPO), "ls-tree", "-r", "--name-only", "origin/main", ".github/workflows/"],
                       capture_output=True, timeout=60)
    if r.returncode != 0:
        return []
    return [l for l in r.stdout.decode("utf-8", errors="replace").splitlines() if l.strip()]


CRON = re.compile(r"cron:\s*['\"]([^'\"]+)['\"]")


def cron_hours(expr):
    p = expr.split()
    if len(p) != 5:
        return None
    m, h = p[0], p[1]
    if h == "*" and m == "*":
        return 1 / 60
    if h == "*":
        return 1
    if h.startswith("*/"):
        try:
            return int(h[2:])
        except Exception:
            return 1
    if "," in h:
        vals = sorted(int(x) for x in h.split(",") if x.isdigit())
        if len(vals) < 2:
            return 24
        gaps = [b - a for a, b in zip(vals, vals[1:])] + [24 - vals[-1] + vals[0]]
        return min(gaps)
    return 24


def scan_text(text: str, slug: str, path: str):
    lines = text.splitlines()
    flags = []
    scheduled = "on:" in text and re.search(r"schedule:", text)
    residue = path.endswith((".disabled", ".draft", ".retired"))

    # continue-on-error masking (count + list lines)
    nce = len(re.findall(r"continue-on-error:\s*true", text))
    if nce:
        flags.append(("CONTINUE_ON_ERROR", f"{nce} continue-on-error: true"))

    # if: always() suppressing errors
    n_always = len(re.findall(r"if:\s*always\(\)", text))
    if n_always:
        flags.append(("IF_ALWAYS", f"{n_always} if: always()"))

    # missing shell: bash on run steps
    run_steps = re.findall(r"run:\s*\|?\s*.", text)
    shell_bash = len(re.findall(r"shell:\s*bash", text))
    if run_steps and shell_bash == 0:
        # count run lines without any shell: bash anywhere in file
        n_run = len(re.findall(r"^\s*run:", text, re.M))
        flags.append(("MISSING_SHELL_BASH", f"{n_run} run steps, no shell: bash in file"))

    # hardcoded FTP_HOST
    if re.search(r"FTP_HOST\s*[:=]\s*['\"]?[a-zA-Z0-9._-]+['\"]?", text):
        flags.append(("HARDCODED_FTP_HOST", "FTP_HOST literal in YAML"))
    if re.search(r"FTP_PASSWORD\s*[:=]\s*['\"]", text):
        flags.append(("HARDCODED_FTP_PASSWORD", "FTP_PASSWORD literal in YAML"))
    for secret in ["PASSWORD", "TOKEN", "SECRET", "API_KEY", "APIKEY"]:
        if re.search(rf"\b{secret}\b\s*[:=]\s*['\"][^'\"{{$]", text):
            flags.append((f"HARDCODED_{secret}",
                          f"{secret} literal (non-secret-ref) in YAML"))

    # unpinned actions (uses: owner/repo@ref). Pinned = full SHA or @vN / @vX.Y.Z tag.
    # Only flag: bare uses: with no @, or a non-tag ref (branch like @main/@master).
    uses = re.findall(r"uses:\s*([^\s]+)", text)
    unpinned = []
    for u in uses:
        if "@" not in u:
            unpinned.append(u)
        else:
            _, ref = u.rsplit("@", 1)
            if ref in ("main", "master", "main@", "develop") or \
               (not re.match(r"^v\d+(\.\d+){0,2}$", ref) and not re.match(r"^[0-9a-f]{40}$", ref)):
                unpinned.append(u)
    if unpinned:
        flags.append(("UNPINNED_ACTIONS", f"{len(unpinned)} unpinned uses: {', '.join(unpinned[:6])}"))

    # writer without concurrency
    writes = re.search(r"git (push|commit)|safe_push|safe_commit_push", text)
    if writes and "concurrency:" not in text:
        flags.append(("WRITER_NO_CONCURRENCY", "pushes/commits with no concurrency group"))
    if re.search(r"^on:.*push|^\s+push:", text, re.M) and writes:
        flags.append(("PUSH_TRIGGER_WRITER", "push trigger on a committing workflow"))
    if "timeout-minutes" not in text:
        flags.append(("NO_TIMEOUT", "no timeout-minutes anywhere"))
    if scheduled and re.search(r"cancel-in-progress:\s*true", text) and \
            re.search(r"group:.*github\.(ref|workflow)", text):
        flags.append(("CANCEL_CASCADE", "cancel-in-progress: true with per-ref group"))

    if not flags:
        return None
    return flags


def main():
    paths = ls_workflows()
    findings = []
    n_live = len(paths)
    n_missing = 0
    for p in paths:
        slug = p.rsplit("/", 1)[-1]
        if slug.endswith(".yml"):
            slug = slug[:-4]
        text = wf(p)
        if text is None:
            n_missing += 1
            continue
        fl = scan_text(text, slug, p)
        if fl:
            findings.append({"slug": slug, "path": p,
                             "flags": [{"code": k, "detail": d} for k, d in fl]})

    by_code = Counter(f["code"] for x in findings for f in x["flags"])
    out = {
        "schema": "gha-live-defects/v1", "generated_at": "2026-12-09",
        "method": "live scan of origin/main workflow YAML via git show; no API calls",
        "inventory": n_live, "flagged": len(findings),
        "missing_from_main": n_missing,
        "by_code": dict(by_code.most_common()),
        "findings": findings,
    }
    DATA.mkdir(exist_ok=True)
    OUT_JSON.write_text(json.dumps(out, indent=1), encoding="utf-8")

    FIX = {
        "CONTINUE_ON_ERROR": "Annotate with ::warning or # silent-ok; or replace with if: failed()",
        "IF_ALWAYS": "Remove if: always() from verification steps; it suppresses errors",
        "MISSING_SHELL_BASH": "Add shell: bash + set -euo pipefail to run steps",
        "HARDCODED_FTP_HOST": "Move FTP_HOST to GitHub secrets",
        "HARDCODED_FTP_PASSWORD": "SECURITY: move FTP_PASSWORD to GitHub secrets immediately",
        "UNPINNED_ACTIONS": "Pin actions to full SHA or @vX.Y.Z",
        "WRITER_NO_CONCURRENCY": "Add named concurrency group",
        "PUSH_TRIGGER_WRITER": "Remove push trigger on committing workflow",
        "NO_TIMEOUT": "Add timeout-minutes",
        "CANCEL_CASCADE": "Use fixed group name",
    }
    for k in by_code:
        if k not in FIX and k.startswith("HARDCODED_"):
            FIX[k] = "Move secret to GitHub Actions secrets store"

    L = ["# Live defect scan (origin/main) - 2026-12-09", "",
         f"{n_live} workflows on origin/main scanned; **{len(findings)} flagged** "
         f"({n_missing} missing from main). Read live via `git show origin/main:<path>` "
         f"— NOT the corpus snapshot.", "",
         "## Counts by defect", "", "| Code | Count | Draft fix |", "|---|---|---|"]
    for k, v in by_code.most_common():
        L.append(f"| {k} | {v} | {FIX.get(k, '-')} |")
    L += ["", "## Highest-risk (HIGH class) workflows", "",
          "| Slug | Path | Flags |", "|---|---|---|"]
    high_codes = {"HARDCODED_FTP_PASSWORD", "HARDCODED_FTP_HOST", "UNPINNED_ACTIONS",
                  "WRITER_NO_CONCURRENCY", "PUSH_TRIGGER_WRITER"}
    for x in findings:
        codes = [f["code"] for f in x["flags"]]
        if any(c in high_codes for c in codes):
            L.append(f"| `{x['slug']}` | `{x['path']}` | {', '.join(codes)} |")
    L += ["", "Regenerate: `python tools/live_defect_scan.py`."]
    OUT_MD.write_text("\n".join(L) + "\n", encoding="utf-8")
    print(json.dumps({"scanned": n_live, "flagged": len(findings),
                      "mixed": n_missing, "by_code": dict(by_code.most_common(10)),
                      "report": str(OUT_MD)}))


if __name__ == "__main__":
    main()
