"""Deterministic GitHub Actions hygiene pass over workflow YAML on disk.

Produces counters only (no judgement prose) so six agents cannot produce six
answers to one question. See DEDUP_APPROACH/HERMES_DEEPSEEK-FLASH_VALIDATION_*.MD.

usage:
  python tools/hygiene_pass.py --yaml-dir <dir> --class-json <wf_class.json> --out <json>
"""
import argparse

import json, os, re, sys
import yaml

B = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(B, "wf_yml")  # overridden by --yaml-dir
cls = {"rows": []}  # loaded in main(); module-level analyse() uses D/cls_crons

HEAVY = re.compile(r"pip3? install[^\n]*(requirements|yfinance|pandas|numpy|scipy|torch|transformers|scikit)")
SWALLOW = re.compile(r"(\|\|\s*(true|echo)\b|\|\|\s*:\s*$|;\s*true\s*$)")
ERRORISH_NAME = re.compile(r"(verify|validate|check|gate|guard|audit|health|assert|fail)", re.I)
WARN = re.compile(r"::warning|\[WARN|\[warning\]|warnings?\.warn|non-fatal|not fatal", re.I)
FAILSIGNAL = re.compile(r"(exit\s+[1-9]|sys\.exit\([1-9]|raise\s+SystemExit|exit-fail|::error)", re.I)


def analyse(slug):
    p = os.path.join(D, slug + ".yml")
    if not os.path.exists(p):
        return {"slug": slug, "error": "no yaml"}
    text = open(p, encoding="utf-8", errors="replace").read()
    try:
        doc = yaml.safe_load(text) or {}
    except Exception as e:
        return {"slug": slug, "error": "yaml: %s" % str(e)[:60]}
    jobs = doc.get("jobs") or {}
    steps = []
    for jn, j in jobs.items():
        if isinstance(j, dict):
            for s in (j.get("steps") or []):
                if isinstance(s, dict):
                    steps.append((jn, s))
    runs = [(jn, s, str(s.get("run") or "")) for jn, s in steps if s.get("run")]
    n_run = len(runs)
    coe = [s for jn, s in steps if s.get("continue-on-error") is True]
    # a step whose run block swallows its own failure on the LAST line
    swallowed = []
    for jn, s, r in runs:
        tail = [l for l in r.strip().splitlines() if l.strip()][-1:] or [""]
        if SWALLOW.search(tail[0]):
            swallowed.append(s.get("name") or "(unnamed)")
    warns = [(s.get("name") or "(unnamed)") for jn, s, r in runs if WARN.search(r)]
    failsteps = [(s.get("name") or "(unnamed)") for jn, s, r in runs if FAILSIGNAL.search(r)]
    # a step that can assert failure but is itself continue-on-error == masked gate
    masked_gates = [s.get("name") for jn, s in steps
                    if s.get("continue-on-error") is True and s.get("run")
                    and ERRORISH_NAME.search(str(s.get("name") or ""))]
    installs = [m.group(0).strip()[:70] for m in HEAVY.finditer(text)]
    wit = " ".join(json.dumps(s.get("with") or {}) for jn, s in steps)
    rec = {
        "slug": slug,
        "crons": cls_crons.get(slug) or [],
        "jobs": len(jobs),
        "steps": len(steps),
        "run_steps": n_run,
        "coe_steps": len(coe),
        "coe_pct": round(100.0 * len(coe) / n_run, 1) if n_run else 0.0,
        "swallowed_tail": len(swallowed),
        "warn_where_error": len(warns),
        "fail_signals": len(failsteps),
        "masked_gates": len(masked_gates),
        "heavy_installs": len(installs),
        "pip_cache": '"cache": "pip"' in wit.replace("'", '"'),
        "fetch_depth_0": bool(re.search(r"fetch-depth:\s*0", text)),
        "blob_none": bool(re.search(r"filter:\s*blob:none", text)),
        "job_timeouts": sum(1 for j in jobs.values() if isinstance(j, dict) and j.get("timeout-minutes")),
        "cancel_in_progress": bool(re.search(r"cancel-in-progress:\s*true", text)),
        "pushes": bool(re.search(r"\bgit push\b|git_commit_push|safe_commit_push|peter-evans/create-pull-request", text)),
        "events": cls_events.get(slug) or [],
    }
    # derived classes, from counters only
    if n_run == 0:
        verdict = "NO_RUNNABLE_STEPS"
    elif len(coe) >= max(1, int(0.6 * n_run)) and rec["fail_signals"] == 0:
        verdict = "MASKED_STRONG"        # most steps ignore errors AND nothing ever exits nonzero
    elif rec["fail_signals"] == 0:
        verdict = "MASKED_WEAK"          # no error-exit signal anywhere
    elif masked_gates and len(masked_gates) >= max(1, len(failsteps)):
        verdict = "MASKED_GATE"          # the only gate is continue-on-error
    else:
        verdict = "FAIL_CAPABLE"
    rec["verdict"] = verdict
    rec["needs_pip_cache"] = bool(installs) and not rec["pip_cache"]
    rec["slow_clone"] = rec["fetch_depth_0"] and not rec["blob_none"]
    return rec


def _load(cls_json):
    global cls_crons, cls_events, cls
    cls = json.load(open(cls_json, encoding="utf-8"))
    cls_crons = {r["slug"]: (r.get("crons") or []) for r in cls["rows"]}
    cls_events = {r["slug"]: (r.get("events") or []) for r in cls["rows"]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--yaml-dir", required=True)
    ap.add_argument("--class-json", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    global D
    D = a.yaml_dir
    _load(a.class_json)
    out = [analyse(r["slug"]) for r in cls["rows"] if r["state"] == "active"]
    out.sort(key=lambda r: (not r.get("crons"), r["slug"]))
    json.dump(out, open(a.out, "w"), indent=1)
    from collections import Counter
    print("workflows", len(out), "errors", sum(1 for r in out if r.get("error")))
    for key in ("verdict", "needs_pip_cache", "slow_clone", "cancel_in_progress"):
        print(key, Counter(r.get(key) for r in out).most_common())
    s = [r for r in out if r.get("crons")]
    print("scheduled", len(s), Counter(r["verdict"] for r in s).most_common())
    print("sched needing pip cache:", sum(1 for r in s if r.get("needs_pip_cache")))


if __name__ == "__main__":
    main()
