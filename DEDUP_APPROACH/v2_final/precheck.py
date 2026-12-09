#!/usr/bin/env python3
"""Free pre-check before any GHA verdict/patch (protocol E1/E2).
Zero API quota — git protocol only.

Usage:
  python precheck.py <workflow_slug_or_file>
"""
import subprocess, sys, os, shutil

GIT = os.environ.get('GIT_BIN') or shutil.which('git') or r'C:\Program Files\Git\cmd\git.exe'
# The target checkout used to be hardcoded to one agent's scratch clone, which made
# every check fail on any other host. Resolve it, in order: env override, the known
# Windows checkout, cwd, cwd's parent.
_CANDIDATES = [
    os.environ.get('GHA_TARGET_REPO'),
    r'C:/Users/zerou/findtorontoevents_antigravity.ca',
    os.getcwd(),
    os.path.abspath(os.path.join(os.getcwd(), '..')),
]
REPO = next((c for c in _CANDIDATES if c and os.path.isdir(os.path.join(c, '.github', 'workflows'))), None)
if not REPO:
    raise SystemExit('target repo not found - set GHA_TARGET_REPO to the findtorontoevents checkout')

def git(*args):
    r = subprocess.run([GIT, '-C', REPO, *args], capture_output=True, text=True,
                       encoding='utf-8', errors='replace', timeout=60)
    return r.returncode, r.stdout.strip(), r.stderr.strip()

def main():
    slug = sys.argv[1] if len(sys.argv) > 1 else ''
    if not slug:
        print(__doc__); return
    print(f"=== PRE-CHECK for {slug} ===")

    # 1. fetch latest
    code, _, err = git('fetch', 'origin')
    print(f"[1] git fetch origin -> rc={code} {err[:80]}")

    # 2. is someone already on a branch with this slug?
    code, out, _ = git('ls-remote', '--heads', 'origin')
    hits = [l for l in out.splitlines() if slug.lower() in l.lower()]
    print(f"[2] branches containing '{slug}': {len(hits)}")
    for h in hits[:5]:
        print("     ", h)

    # 3. did main recently touch this file?
    code, out, _ = git('log', 'origin/main', '-3', '--oneline', '--', f'.github/workflows/{slug}.yml')
    print(f"[3] main recent commits touching {slug}.yml:")
    print("     " + (out.replace('\n','\n     ') if out else "(none)"))

    # 4. does main already contain the slug at all
    code, out, _ = git('ls-tree', '-r', '--name-only', 'origin/main', '--', '.github/workflows/')
    files = out.splitlines()
    matches = [f for f in files if slug.lower() in f.lower()]
    print(f"[4] main workflows matching: {len(matches)}")
    for m in matches[:10]:
        print("     ", m)

    print("\nIf any [2] branch exists or [3] recent fix landed -> you are REVIEWER, not writer (E2).")

if __name__ == '__main__':
    main()
