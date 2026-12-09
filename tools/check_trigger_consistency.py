#!/usr/bin/env python3
"""Fail when INDEX.json's recorded triggers disagree with the stored workflow YAML.

Why this exists
---------------
`tools/build_index.py` does not parse YAML - it copies `triggers` and `crons` out of each
`WORKFLOWS/<slug>/meta.json` (build_index.py:40). The index therefore inherits whatever the
collector recorded, so a mis-read trigger is invisible: the index stays internally consistent
while disagreeing with the artifact it claims to describe.

Found in production: `ci-tests` - the largest cost item in the corpus (14,106 min / 8,567 wasted)
- was recorded as `['pull_request','push','workflow_dispatch']` with `crons: 0`, while the stored
YAML carries `cron: '17 */4 * * *'`. It was misfiled as non-scheduled.

Why the parser does not use PyYAML for this
-------------------------------------------
YAML 1.1 turns the bare key `on` into boolean True, and 31 stored files therefore carry the key as
`'on':` (quoted) - some toolchains re-serialize it as `true:`. A `^on:` regex silently finds no
block in those files and reports them as unparsable, which is how a trigger can be "missing" from
a record while being plainly present in the file. This parser accepts all three spellings.

Comment discipline: a commented-out `#   cron: ...` is not a cron. Comments are stripped before
counting, otherwise a disabled schedule inflates the count.

Cron comparison is limited to `active` rows, because for disabled/residue files `crons: 0` legitimately
means "nothing fires"; the trigger set is still compared everywhere, since that describes the file.

Exit 0 when every comparable row agrees; 1 with an ::error:: per mismatch. Rows with no stored YAML
or an unparsable `on:` block are reported as skipped, never as passing.
"""
import argparse, json, re, sys, pathlib

DEFAULT_ROOT = pathlib.Path(__file__).resolve().parent.parent


def paths(root):
    """Resolve (root, repo) for a corpus tree.

    --root exists so a self-test can point the check at a throwaway tree. Without it the only
    way to prove this gate catches a mismatch would be to corrupt the real corpus first, which
    is how a "gate" becomes a thing nobody dares run.
    """
    root = pathlib.Path(root).resolve()
    return root, root / "eltonaguiar" / "findtorontoevents_antigravity.ca"

ON_KEY = re.compile(r"""^\s*(?:'on'|"on"|on|'true'|"true"|true)\s*:""", re.I)


def load_index(repo):
    data = json.loads((repo / "INDEX.json").read_text(encoding="utf-8"))
    rows = data.get("workflows") if isinstance(data, dict) else data
    return rows or []


def strip_comment(line):
    """Drop a trailing comment that is not inside a quote."""
    out, q = [], None
    for ch in line:
        if q:
            if ch == q:
                q = None
            out.append(ch)
        elif ch in "'\"":
            q = ch
            out.append(ch)
        elif ch == "#":
            break
        else:
            out.append(ch)
    return "".join(out)


def parse_on(text):
    """Return (trigger set, cron count) or (None, None) when there is no `on:` block."""
    lines = text.splitlines()
    start = None
    for i, line in enumerate(lines):
        if ON_KEY.match(line):
            start = i
            break
    if start is None:
        return None, None
    block = []
    for line in lines[start + 1:]:
        if not line.strip():
            block.append("")
            continue
        # 2026-12-09: a comment line is not a key. The block was ending on any column-0 line, so a
        # comment placed between `on:` and `schedule:` made a scheduled workflow parse as having no
        # triggers at all - which is exactly what happened to tv-paper-tpsl-watchdog after a note was
        # inserted above its schedule. Comments are legal YAML anywhere inside a block.
        if line.lstrip().startswith("#"):
            continue
        # a top-level key ends the block
        if not line[0].isspace():
            break
        block.append(line)
    clean = "\n".join(strip_comment(l) for l in block)
    trig = set()
    for m in re.finditer(r"^  ([A-Za-z_][\w-]*)\s*:", clean, re.M):
        trig.add(m.group(1))
    head = strip_comment(lines[start])
    m = re.match(r"""^\s*['"]?(?:on|true)['"]?\s*:\s*\[([^\]]*)\]""", head, re.I)
    if m:
        trig |= {t.strip().strip("'\"") for t in m.group(1).split(",") if t.strip()}
    else:
        m = re.match(r"""^\s*['"]?(?:on|true)['"]?\s*:\s*['"]?([A-Za-z_][\w-]*)['"]?\s*$""", head, re.I)
        if m:
            trig.add(m.group(1))
    crons = len(re.findall(r"^\s*-?\s*cron\s*:", clean, re.M))
    return trig, crons


def event_type_rule(row, trig):
    """The recorded primary event must actually be one of the triggers the YAML declares.

    `event_type` is the corpus's *primary* trigger label (ci-tests is `push` even though it also has a cron), so it
    cannot be derived mechanically from the trigger set - but it must be a member of that set. On 2026-12-09 three
    rows declared `event_type: schedule` while their stored YAML had the cron commented out and only workflow_dispatch
    live (`algorithm-competition-refresh`, `torontoevent-algorithm-refresh` commented theirs; `poc-picks-checkpoint`
    retired two dated crons). The trigger comparison above passed the whole time because it never looked at
    event_type - the corpus counted three retired crons as live scheduled work for as long as nobody summed the column.

    Returns (et, sorted(trig)) on a contradiction, else None. Empty / unknown labels are not judged: "unknown" is an
    admission of ignorance, and failing it would push agents to invent a value.
    """
    et = str(row.get("event_type") or "").strip()
    if not et or et == "unknown":
        return None
    if et not in trig:
        return (et, sorted(trig))
    return None


def _self_test():
    ok = [
        ({"event_type": "schedule"}, {"schedule", "workflow_dispatch"}),
        ({"event_type": "push"}, {"push", "schedule"}),
        ({"event_type": "unknown"}, {"workflow_dispatch"}),
        ({}, {"workflow_dispatch"}),
    ]
    bad = [
        ({"event_type": "schedule"}, {"workflow_dispatch"}),
        ({"event_type": "workflow_run"}, {"push"}),
    ]
    for row, trig in ok:
        if event_type_rule(row, trig) is not None:
            print(f"::error::self-test: {row} against {sorted(trig)} should be accepted")
            return 1
    for row, trig in bad:
        if event_type_rule(row, trig) is None:
            print(f"::error::self-test: {row} against {sorted(trig)} should be rejected")
            return 1
    print("self-test OK: a primary event absent from the YAML triggers is rejected; unknown and absent labels are not judged")
    return 0


def main():
    ap = argparse.ArgumentParser(description="INDEX triggers vs stored workflow YAML")
    ap.add_argument("--root", default=str(DEFAULT_ROOT),
                    help="corpus root (default: the repo this tool lives in)")
    ap.add_argument("--self-test", action="store_true", help="prove the event_type rule rejects a contradiction")
    args = ap.parse_args()
    if args.self_test:
        return _self_test()
    _, repo = paths(args.root)
    rows = load_index(repo)
    mismatches, skipped, checked = [], [], 0
    for row in rows:
        slug = row.get("slug")
        wf = repo / "WORKFLOWS" / slug / "latest" / "workflow.yml"
        if not wf.exists():
            skipped.append((slug, "no stored workflow.yml"))
            continue
        trig, crons = parse_on(wf.read_text(encoding="utf-8", errors="replace"))
        if trig is None:
            skipped.append((slug, "no parsable on: block"))
            continue
        checked += 1
        raw = row.get("triggers")
        idx_set = set(raw) if isinstance(raw, list) else ({raw} if raw else set())
        if idx_set != trig:
            mismatches.append((slug, sorted(idx_set), sorted(trig), "triggers"))
            continue
        bad_et = event_type_rule(row, trig)
        if bad_et:
            mismatches.append((slug, f"event_type={bad_et[0]}", f"triggers={bad_et[1]}", "event_type"))
            continue
        if str(row.get("workflow_state") or "").lower() == "active":
            n = row.get("crons")
            if isinstance(n, int) and n != crons:
                mismatches.append((slug, f"crons={n}", f"crons={crons}", "crons"))
    print(f"trigger consistency: {checked} rows compared, {len(mismatches)} mismatch(es), "
          f"{len(skipped)} skipped")
    for slug, a, b, kind in mismatches:
        print(f"::error:: {slug}: INDEX {kind} {a} != YAML {b}")
    for slug, why in skipped[:10]:
        print(f"   skipped {slug}: {why}")
    if skipped:
        print(f"   ({len(skipped)} skipped total - not counted as passing)")
    return 1 if mismatches else 0


if __name__ == "__main__":
    sys.exit(main())
