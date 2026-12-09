#!/usr/bin/env python3
"""Collect latest-run job logs into the corpus (authenticated gh token).

Usage:
  python tools/collect_logs.py --missing          # workflows with no *.log.gz
  python tools/collect_logs.py --all              # every workflow with a run id
  python tools/collect_logs.py --limit 20 --all
  python tools/collect_logs.py --dry-run --missing

Cost: 2 API calls per workflow (jobs + log zip). Stops at RATE_FLOOR.
Redaction happens before writing; a log that still looks secret after
redaction is stored as hash + summary only.
"""
import argparse, gzip, hashlib, io, json, re, subprocess, sys, time, urllib.error, urllib.request, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CORPUS = ROOT / "eltonaguiar" / "findtorontoevents_antigravity.ca"
WF = CORPUS / "WORKFLOWS"
RUNS = CORPUS / "runs"
BUDGET = CORPUS / "_state" / "api-budget.json"
OWNER, REPO = "eltonaguiar", "findtorontoevents_antigravity.ca"
RATE_FLOOR = 200
MAX_JOB_BYTES = 10 * 1024 * 1024

REDACT = [
    (re.compile(r"(https?://)[^/\s:@]+:[^/\s@]+@"), r"\1REDACTED:REDACTED@"),
    (re.compile(r"(?i)\b(bearer)\s+[A-Za-z0-9\-._~+/]+=*"), r"\1 REDACTED"),
    (re.compile(r"(?i)\b(password|passwd|pwd|secret|token|api[_-]?key|apikey|access[_-]?key)\b(\s*[=:]\s*)\S+"), r"\1\2REDACTED"),
    (re.compile(r"(?i)\b([A-Z0-9_]*(?:PASS|PASSWD|PASSWORD|SECRET|TOKEN|API_KEY|APIKEY|ACCESS_KEY)[A-Z0-9_]*)\s*[=:]\s*([\"']?)[^\s\"']+\2"), r"\1=REDACTED"),
    (re.compile(r"AKIA[0-9A-Z]{16}"), "REDACTED_AWS"),
    (re.compile(r"gh[pousr]_[A-Za-z0-9]{20,}"), "REDACTED_GH"),
    (re.compile(r"github_pat_[A-Za-z0-9_]{20,}"), "REDACTED_GH"),
    (re.compile(r"sk-[A-Za-z0-9]{20,}"), "REDACTED_SK"),
    (re.compile(r"xox[baprs]-[A-Za-z0-9-]{10,}"), "REDACTED_SLACK"),
    (re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----[\s\S]*?-----END [A-Z ]*PRIVATE KEY-----"), "REDACTED_PRIVATE_KEY"),
]
STILL_SECRET = re.compile(
    r"(AKIA[0-9A-Z]{16}|gh[pousr]_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9]{20,}|-----BEGIN [A-Z ]*PRIVATE KEY-----|(?i)\b(password|secret|token|api[_-]?key)\b\s*[=:]\s*(?!REDACTED)[^\s'\"]{8,})".replace("(?i)", ""),
    re.IGNORECASE,
)


def token():
    return subprocess.check_output(["gh", "auth", "token"], text=True).strip()


def api(tok, path, raw=False):
    url = f"https://api.github.com/repos/{OWNER}/{REPO}{path}"
    req = urllib.request.Request(url, headers={
        "Authorization": "Bearer " + tok,
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "gha-corpus-collector",
    })
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read() if raw else json.loads(r.read().decode())


def remaining(tok):
    try:
        return json.loads(api(tok, "/../rate_limit")) if False else json.loads(
            urllib.request.urlopen(urllib.request.Request(
                "https://api.github.com/rate_limit",
                headers={"Authorization": "Bearer " + tok, "User-Agent": "gha-corpus-collector"}
            ), timeout=30).read().decode())["resources"]["core"]["remaining"]
    except Exception:
        return 9999


def redact(text):
    n = 0
    for rx, repl in REDACT:
        text, k = rx.subn(repl, text)
        n += k
    return text, n


def gz(data: bytes):
    buf = io.BytesIO()
    with gzip.GzipFile(fileobj=buf, mode="wb", mtime=0) as f:
        f.write(data)
    return buf.getvalue()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--missing", action="store_true")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    if not (a.missing or a.all):
        a.missing = True

    tok = token()
    metas = sorted(WF.glob("*/meta.json"))
    targets = []
    for mp in metas:
        slug = mp.parent.name
        has_logs = any(True for _ in (RUNS / slug).rglob("*.log.gz")) if (RUNS / slug).is_dir() else False
        if a.missing and has_logs:
            continue
        try:
            m = json.loads(mp.read_text(encoding="utf-8"))
        except Exception:
            continue
        rid = (m.get("last_completed_run") or {}).get("id")
        if not rid:
            continue
        targets.append((slug, mp, m, rid, has_logs))
    if a.limit:
        targets = targets[: a.limit]

    print(f"targets={len(targets)} mode={'all' if a.all else 'missing'} quota={remaining(tok)}")
    if a.dry_run:
        for t in targets[:20]:
            print(" -", t[0], t[3])
        return

    done = skipped = failed = 0
    redacted_total = 0
    for slug, mp, m, rid, has_logs in targets:
        if remaining(tok) <= RATE_FLOOR:
            print(f"STOP: rate floor {RATE_FLOOR} reached")
            break
        try:
            jobs = []
            page = 1
            while True:
                j = api(tok, f"/actions/runs/{rid}/jobs?per_page=100&page={page}")
                jobs.extend(j.get("jobs", []))
                if len(j.get("jobs", [])) < 100:
                    break
                page += 1
            blob = api(tok, f"/actions/runs/{rid}/logs", raw=True)
            z = zipfile.ZipFile(io.BytesIO(blob))
        except urllib.error.HTTPError as e:
            if e.code in (404, 410):
                skipped += 1
                print(f"SKIP {slug} run {rid}: HTTP {e.code} (expired/missing)")
                continue
            failed += 1
            print(f"FAIL {slug} run {rid}: HTTP {e.code}")
            continue
        except Exception as e:
            failed += 1
            print(f"FAIL {slug}: {e}")
            continue

        d = RUNS / slug / "logs"
        d.mkdir(parents=True, exist_ok=True)
        wrote = 0
        for name in z.namelist():
            if name.endswith("/system.txt") or "/" in name:
                continue
            mm = re.match(r"^(\d+)_(.*)\.txt$", name)
            if not mm:
                continue
            idx = int(mm.group(1))
            job = jobs[idx] if idx < len(jobs) else None
            jid = (job or {}).get("id") or idx
            raw = z.read(name)[:MAX_JOB_BYTES]
            txt, nred = redact(raw.decode("utf-8", errors="ignore"))
            redacted_total += nred
            if STILL_SECRET.search(txt):
                # unredactable: hash + summary only
                (d / f"{rid}_{jid}.log.sha256").write_text(hashlib.sha256(raw).hexdigest(), encoding="utf-8")
                continue
            out = d / f"{rid}_{jid}.log.gz"
            out.write_bytes(gz(txt.encode("utf-8")))
            wrote += 1

        # run/job metadata (no extra API)
        (RUNS / slug / f"run_{rid}.json").write_text(json.dumps({
            "run_id": rid, "conclusion": (m.get("last_completed_run") or {}).get("conclusion"),
            "at": (m.get("last_completed_run") or {}).get("at"),
            "branch": (m.get("last_completed_run") or {}).get("branch"),
        }, indent=1), encoding="utf-8")
        (RUNS / slug / f"jobs_{rid}.json").write_text(json.dumps(jobs, indent=1), encoding="utf-8")

        ev = m.setdefault("evidence", {})
        ev["log"] = {"run_id": rid, "files": wrote, "path": f"runs/{slug}/logs/"}
        ev["run_json"] = {"run_id": rid, "jobs": len(jobs), "path": f"runs/{slug}/jobs_{rid}.json"}
        mp.write_text(json.dumps(m, indent=1), encoding="utf-8")
        done += 1
        if done % 10 == 0:
            print(f"  {done}/{len(targets)} quota={remaining(tok)}")

    try:
        b = json.loads(BUDGET.read_text(encoding="utf-8")) if BUDGET.exists() else {}
        b.setdefault("resources", {})["core"] = {"limit": 5000, "remaining": remaining(tok)}
        b["captured_at"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        BUDGET.write_text(json.dumps(b, indent=1), encoding="utf-8")
    except Exception:
        pass

    print(json.dumps({"done": done, "skipped": skipped, "failed": failed,
                      "redactions": redacted_total, "quota_remaining": remaining(tok)}))


if __name__ == "__main__":
    main()
