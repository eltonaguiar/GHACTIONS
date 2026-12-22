#!/usr/bin/env python3
"""Keep the stored workflow YAML equal to the workflow file on main.

Why this exists
---------------
The corpus stores each workflow's job code at WORKFLOWS/<slug>/latest/workflow.yml. Those copies were a
one-off capture, and by 2026-12-09 **180 of 417** had drifted from main - 43%. The consistency gates
could not see it, because check_trigger_consistency compares meta.json against the SAME stale copy: a
stale record beside a stale file reports agreement. After a refresh the gate immediately found 5 real
trigger drifts that had been invisible.

A sparse clone of main is cheap (`.github/workflows` only, ~400 files, 2 s with --filter=blob:none), so
this compares every stored copy against the real file and reports or rewrites the difference.

    python tools/refresh_workflow_yaml.py --check   # exit 1 when any stored copy is stale
    python tools/refresh_workflow_yaml.py --write   # refresh stale copies, update meta.evidence

--check is deliberately NOT wired into the push build: main changes constantly, so a push-triggered
staleness failure would flap. Run it from the daily schedule (report) or by hand before a review cycle.
"""
import argparse, hashlib, json, os, shutil, subprocess, sys, tempfile, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = "eltonaguiar/findtorontoevents_antigravity.ca"
WORKFLOWS = os.path.join("eltonaguiar", "findtorontoevents_antigravity.ca", "WORKFLOWS")


def git_exe():
    for cand in (os.environ.get("CORPUS_GIT"), "git", r"C:\Program Files\Git\cmd\git.exe"):
        if not cand:
            continue
        try:
            subprocess.run([cand, "--version"], capture_output=True, timeout=30, check=True)
            return cand
        except Exception:
            continue
    raise SystemExit("no usable git binary (set CORPUS_GIT)")


def sparse_clone(dest, git):
    if os.path.isdir(dest):
        shutil.rmtree(dest, ignore_errors=True)
    os.makedirs(dest, exist_ok=True)
    env = {k: v for k, v in os.environ.items() if k not in ("PYTHONPATH", "PYTHONHOME")}
    env["GIT_TERMINAL_PROMPT"] = "0"
    steps = [["init", "-q"],
             ["remote", "add", "origin", f"https://github.com/{REPO}.git"],
             # 2026-12-22: on a Windows host with global core.autocrlf=true the checkout turns
             # every LF into CRLF, so the bytes hashed into meta.evidence.workflow_yml
             # (sha256/bytes/git_blob_sha) described a file that does not exist on GitHub and
             # disagreed with the LF blob git actually commits. Force LF in the disposable clone.
             ["config", "core.autocrlf", "false"],
             ["config", "core.sparseCheckout", "true"],
             ["config", "extensions.partialClone", "origin"],
             ["fetch", "--depth", "1", "--filter=blob:none", "origin", "main"]]
    for s in steps:
        r = subprocess.run([git, "-C", dest] + s, capture_output=True, text=True, timeout=600, env=env)
        if r.returncode != 0:
            raise SystemExit(f"git {' '.join(s)}: {(r.stderr or '')[:200]}")
    open(os.path.join(dest, ".git", "info", "sparse-checkout"), "w").write(".github/workflows/*\n")
    r = subprocess.run([git, "-C", dest, "checkout", "-q", "main"], capture_output=True, text=True,
                       timeout=600, env=env)
    if r.returncode != 0:
        raise SystemExit(f"checkout: {(r.stderr or '')[:200]}")
    return os.path.join(dest, ".github", "workflows")


def blob_sha(data):
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def _self_test():
    """Prove --check rejects a stored copy that disagrees with the source, and accepts one that matches.

    The gate compares the corpus's stored workflow.yml against a sparse clone of main. That clone is network I/O,
    which is why this gate had no negative test: the fixture path is injected through WFY_SELFTEST_SRC, and the
    test drives this file as a subprocess so module state is not shared with a real run.
    """
    import subprocess as _sp, sys as _sys
    tmp = tempfile.mkdtemp(prefix="wfy-self-")
    source = os.path.join(tmp, "source")
    corpus = os.path.join(tmp, "corpus")
    os.makedirs(os.path.join(source, ".github", "workflows"))
    os.makedirs(os.path.join(corpus, WORKFLOWS, "fixture", "latest"))
    with open(os.path.join(source, ".github", "workflows", "fixture.yml"), "w") as fh:
        fh.write("name: fixture\non: push\n")
    with open(os.path.join(corpus, WORKFLOWS, "fixture", "meta.json"), "w") as fh:
        json.dump({"slug": "fixture", "file": ".github/workflows/fixture.yml"}, fh)
    stored = os.path.join(corpus, WORKFLOWS, "fixture", "latest", "workflow.yml")

    def run():
        return _sp.run([_sys.executable, os.path.abspath(__file__), "--root", corpus, "--check"],
                       capture_output=True, text=True,
                       env=dict(os.environ, WFY_SELFTEST_SRC=source))

    with open(stored, "w") as fh:
        fh.write("name: fixture\non: schedule\n")   # disagrees with the source tree
    bad = run()
    if bad.returncode == 0:
        print("::error::self-test: a stored workflow.yml that disagrees with main passed --check")
        return 1
    with open(stored, "w") as fh:
        fh.write("name: fixture\non: push\n")       # matches the source tree
    ok = run()
    if ok.returncode != 0:
        print("::error::self-test: a matching stored copy was rejected (rc=%d) %s"
              % (ok.returncode, ((ok.stdout or "") + (ok.stderr or ""))[-300:]))
        return 1
    print("self-test OK: drifted copy rejected, matching copy accepted")
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--root", default=ROOT)
    ap.add_argument("--keep-clone", action="store_true")
    ap.add_argument("--self-test", action="store_true",
                    help="prove --check rejects a stored copy that disagrees with the source tree")
    a = ap.parse_args()
    if a.self_test:
        return _self_test()
    # WFY_SELFTEST_SRC substitutes a fixture tree for the sparse clone so the negative path can run offline.
    # Unset in normal use, where the clone is the only source of truth.
    override = os.environ.get("WFY_SELFTEST_SRC")
    git = git_exe()
    tmp = tempfile.mkdtemp(prefix="wfclone-")
    try:
        src = override or sparse_clone(os.path.join(tmp, "repo"), git)
        if override:
            # 2026-12-10: an override tree is only as fresh as the caller. Measured the failure this guards against:
            # with WFY_SELFTEST_SRC at a local clone whose origin/main was b00e74c while GitHub main was be5e81d,
            # --check reported "current 440 | stale 0" - a gate passing vacuously on stale input. Print the sha so
            # the result is visibly about that tree, not about origin.
            _sha = subprocess.run([git, "-C", src, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()[:12]
            print(f"::warning::source tree supplied via WFY_SELFTEST_SRC at {_sha} - freshness NOT verified against "
                  f"origin; re-run without the override to check against a fresh clone")
        same = stale = missing = 0
        refreshed = []
        synced_roots = []
        wdir = os.path.join(a.root, WORKFLOWS)
        for slug in sorted(os.listdir(wdir)):
            mp = os.path.join(wdir, slug, "meta.json")
            yp = os.path.join(wdir, slug, "latest", "workflow.yml")
            if not os.path.exists(mp):
                continue
            meta = json.load(open(mp, encoding="utf-8"))
            f = meta.get("file") or ""
            candidate = os.path.join(src, f) if f else None
            if not candidate or not os.path.exists(candidate):
                missing += 1
                # 2026-12-10: a row can outlive its file. Three rows (discord-heartbeat, discord-token-selftest,
                # kimi-fetch-movies) were GREEN_VERIFIED for workflow files that no longer exist on main - the same
                # shape as battle_test, whose .yml was retired. Name them instead of only counting them.
                if (meta.get("verdict") or "").startswith(("GREEN", "PROVISIONAL")):
                    print(f"::warning::{slug}: verdict {meta.get('verdict')} but {(meta.get('file') or 'its file')} "
                          f"is not on main - a green row for a workflow that cannot run")
                continue
            new = open(candidate, "rb").read()
            # 2026-12-10: keep the legacy root copy in step when one exists. Only latest/ was ever
            # rewritten, so every main-side change silently widened root/latest divergence
            # (298 -> 299 -> 305 inside one day) and the duplicates ratchet had to be re-baselined
            # every cycle - a ratchet that must be bumped is reporting the copies exist, not that
            # anyone wrote one. Readers prefer latest/; this keeps the leftovers honest.
            root_yp = os.path.join(wdir, slug, "workflow.yml")
            if a.write and os.path.exists(root_yp):
                if open(root_yp, "rb").read() != new:
                    open(root_yp, "wb").write(new)
                    synced_roots.append(slug)
            old = open(yp, "rb").read() if os.path.exists(yp) else b""
            if old == new:
                same += 1
                continue
            stale += 1
            refreshed.append(slug)
            if a.write:
                os.makedirs(os.path.dirname(yp), exist_ok=True)
                open(yp, "wb").write(new)
                meta.setdefault("evidence", {})["workflow_yml"] = {
                    "sha256": hashlib.sha256(new).hexdigest(),
                    "bytes": len(new),
                    "git_blob_sha": blob_sha(new),
                    "captured_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                    "source": "origin/main sparse clone (.github/workflows)",
                }
                json.dump(meta, open(mp, "w", encoding="utf-8", newline="\n"), indent=1, ensure_ascii=False)
        print(f"stored workflow.yml: current {same} | stale {stale} | no file on main {missing}")
        if refreshed:
            print("   stale:", ", ".join(refreshed[:10]), ("+%d more" % (len(refreshed) - 10)) if len(refreshed) > 10 else "")
        if a.write and stale:
            print("   refreshed", stale, "copies and their meta.evidence")
        if a.check and stale:
            return 1
        return 0
    finally:
        if not a.keep_clone:
            shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())
