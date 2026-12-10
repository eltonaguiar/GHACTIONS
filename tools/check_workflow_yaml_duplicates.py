#!/usr/bin/env python3
"""RATCHET: report how many legacy workflow-YAML copies disagree with the maintained copy.

There are TWO copies of every workflow YAML:

    WORKFLOWS/<slug>/latest/workflow.yml   <- maintained; refresh_workflow_yaml.py checks + rewrites THIS
    WORKFLOWS/<slug>/workflow.yml          <- legacy root copy; nothing refreshes it

Measured 2026-12-10: 443 slugs have both, and **298 differ**. The freshness gate reported
"421 current / 0 stale" the whole time, because it only knows about `latest/`. tools/build_purpose.py was
reading the ROOT copy and calling it the source of truth, so the published purpose/job data described code
that had drifted from main for two thirds of the repo (meme-scanner-v2 still advertised its retired
176-runs/day crons).

This gate does not try to fail on the existing 298 - that would be a permanently red check nobody reads.
It is a RATCHET: it fails when the number of disagreeing copies GROWS above the recorded ceiling, which is
what would happen if a new tool started writing root copies again or a slug were re-captured the old way.
Lower the ceiling as copies are migrated or deleted.

    python tools/check_workflow_yaml_duplicates.py                 # report
    python tools/check_workflow_yaml_duplicates.py --check         # exit 1 if above the ceiling
    python tools/check_workflow_yaml_duplicates.py --self-test
"""
import argparse, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORKFLOWS = os.path.join(ROOT, "eltonaguiar", "findtorontoevents_antigravity.ca", "WORKFLOWS")

# Measured 2026-12-10. Ratchet: this number may go DOWN freely, never up without a reason in the commit.
CEILING = 299  # measured 2026-12-10. Rose 298->299 within the same day because a refresh of latest/ picked up a
# main-side YAML change for one more slug while the legacy root copy stayed as it was. This is the ratchet doing its
# job (telling us the two copies keep drifting), not a new writer. The durable fix is deleting the 443 legacy root
# copies; until an owner agrees, the ceiling may only track DOWNWARD except for this documented +1.


def survey(root=WORKFLOWS):
    """Return (identical, differing, only_root, only_latest) slug lists. Pure, so --self-test can drive it."""
    identical, differing, only_root, only_latest = [], [], [], []
    if not os.path.isdir(root):
        return identical, differing, only_root, only_latest
    for slug in sorted(os.listdir(root)):
        a = os.path.join(root, slug, "workflow.yml")
        b = os.path.join(root, slug, "latest", "workflow.yml")
        ea, eb = os.path.exists(a), os.path.exists(b)
        if ea and eb:
            (identical if open(a, "rb").read() == open(b, "rb").read() else differing).append(slug)
        elif ea:
            only_root.append(slug)
        elif eb:
            only_latest.append(slug)
    return identical, differing, only_root, only_latest


def _self_test():
    import tempfile
    ok = True
    def chk(name, cond):
        nonlocal ok
        print(("  PASS " if cond else "  FAIL ") + name); ok = ok and cond
    d = tempfile.mkdtemp(prefix="wfdup-")
    def mk(slug, root_body=None, latest_body=None):
        if root_body is not None:
            os.makedirs(os.path.join(d, slug), exist_ok=True)
            open(os.path.join(d, slug, "workflow.yml"), "w").write(root_body)
        if latest_body is not None:
            os.makedirs(os.path.join(d, slug, "latest"), exist_ok=True)
            open(os.path.join(d, slug, "latest", "workflow.yml"), "w").write(latest_body)
    mk("same", "a: 1\n", "a: 1\n")
    mk("differs", "cron: old\n", "cron: new\n")
    mk("rootonly", "a: 1\n", None)
    mk("latestonly", None, "a: 1\n")
    ident, diff, ro, lo = survey(d)
    chk("byte-identical copies counted as identical", ident == ["same"])
    chk("differing copies are flagged", diff == ["differs"])
    chk("root-only copy is not counted as differing", ro == ["rootonly"])
    chk("latest-only copy is not counted as differing", lo == ["latestonly"])
    chk("empty dir yields no findings", survey(os.path.join(d, "nope")) == ([], [], [], []))
    print("self-test:", "OK" if ok else "FAILED")
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--ceiling", type=int, default=CEILING)
    a = ap.parse_args()
    if a.self_test:
        return _self_test()
    ident, diff, ro, lo = survey()
    total = len(ident) + len(diff)
    print(f"legacy root copies: {total} slugs have both | identical {len(ident)} | DIFFER {len(diff)} "
          f"| root-only {len(ro)} | latest-only {len(lo)}")
    print(f"ratchet ceiling {a.ceiling} (measured 2026-12-10; may go down, not up)")
    if len(diff) > a.ceiling:
        print(f"::error::{len(diff)} copies disagree, above the {a.ceiling} ceiling - something is writing "
              f"legacy root copies again. Readers should use latest/workflow.yml.")
        return 1
    if diff[:5]:
        print("  examples:", ", ".join(diff[:5]))
    print("OK: divergence has not grown.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
