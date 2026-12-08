#!/usr/bin/env python3
"""Onboard / refresh a repo folder in the GHACTIONS review corpus.

Reads the per-workflow register produced by the review pass and makes the corpus
tree agree with it:

  - WORKFLOWS/<slug>/meta.json   static facts refreshed, curated fields preserved
  - WORKFLOWS/<slug>/            created when a workflow is new upstream
  - INDEX.json / INDEX.md        regenerated via tools/build_index.py
  - readme.txt                   counts + capture timestamp rewritten

Design rules (see the repo's DESIGN.md):
  * meta.json is the source of truth for the index, which is always derived.
  * A curated verdict is NEVER overwritten by a register verdict. The register's
    view lands in meta.json["register"] so both are visible and diffable.
  * The script is idempotent: running it twice produces no diff.

Usage:
    python3 tools/onboard.py --vault . --register <register.csv> \
        --workflows-dir <repo>/.github/workflows [--dry-run]

Register columns used: path,name,state,scheduled,crons,latest_conclusion,
latest_at,age_h,jobs,findings_total,findings,verdict,stale
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

SEVERITY_CURATED = {
    "RED", "SILENT_FAILURE", "COST_DEFECT", "STALE", "NEVER_RAN",
    "SKIPPED", "UNVERIFIABLE", "BY_DESIGN", "GREEN_VERIFIED",
}


def slug_for(path: str) -> str:
    """Stable, unique, deterministic: workflow file name without extension."""
    return Path(path).stem


def shard_for(slug: str, buckets: int = 8) -> int:
    """Stable shard assignment so two machines never review the same slug."""
    return int(hashlib.sha1(slug.encode()).hexdigest(), 16) % buckets


# --------------------------------------------------------------------- triggers
_ON_RE = re.compile(r"^on:\s*(.*)$", re.MULTILINE)
_ON_KEY_RE = re.compile(r"^\s{2}([a-z_]+):", re.MULTILINE)


def parse_triggers(yml_path: Path) -> tuple[list[str], int]:
    """Best-effort trigger + cron count without requiring PyYAML.

    Only the top-level `on:` block is inspected, so a `schedule:` string inside a
    step cannot be mistaken for a trigger.
    """
    try:
        text = yml_path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return [], 0

    crons = len(re.findall(r"^\s*-\s*cron:", text, re.MULTILINE))
    triggers: list[str] = []
    m = _ON_RE.search(text)
    if not m:
        return [], crons
    inline = m.group(1).strip()
    if inline.startswith("["):          # on: [push, pull_request]
        triggers = [t.strip().strip("'\"") for t in inline.strip("[]").split(",") if t.strip()]
        return triggers, crons

    # Block form: everything until the next top-level key.
    rest = text[m.end():]
    stop = re.search(r"^[A-Za-z_]", rest, re.MULTILINE)
    block = rest[: stop.start()] if stop else rest
    triggers = _ON_KEY_RE.findall(block)
    return triggers, crons


def categorize(triggers: list[str], crons: int) -> str:
    """The corpus taxonomy is trigger-based, not topic-based. Keep it stable."""
    if crons:
        return "scheduled"
    if "workflow_dispatch" in triggers:
        return "dispatch"
    if triggers:
        return "main"
    return "residue"


# ------------------------------------------------------------------------ write
def build_meta(row: dict, old: dict, workflows_dir: Path) -> dict:
    path = row["path"].strip()
    slug = slug_for(path)
    yml = workflows_dir / Path(path).name
    triggers, crons = parse_triggers(yml)
    if not triggers and row.get("scheduled") == "True":
        triggers, crons = ["schedule"], max(crons, 1)

    latest_at = row.get("latest_at") or None
    prev = old.get("last_completed_run") or {}
    # Keep a previously captured run id when the timestamp still matches.
    run_id = prev.get("id") if prev.get("at") == latest_at else None

    meta = dict(old)                       # preserve curated + unknown keys
    meta.update({
        "schema": "gha-workflow/v1",
        "slug": slug,
        "file": Path(path).name,
        "path": path,
        "category": categorize(triggers, crons),
        "shard": old.get("shard", shard_for(slug)),
        "kind": row.get("state") or old.get("kind") or "active",
        "triggers": triggers,
        "crons": crons,
        "runtime_verified": old.get("runtime_verified", bool(latest_at)),
        "last_completed_run": {
            "id": run_id,
            "conclusion": row.get("latest_conclusion") or None,
            "at": latest_at,
            "branch": prev.get("branch") if prev.get("at") == latest_at else None,
        },
    })

    # Register view, always recorded; curated verdict stays authoritative.
    meta["register"] = {
        "source": "per_workflow_register.csv",
        "state": row.get("state"),
        "scheduled": row.get("scheduled") == "True",
        "age_h": float(row["age_h"]) if row.get("age_h") else None,
        "jobs": int(row["jobs"]) if str(row.get("jobs", "")).isdigit() else None,
        "findings_total": int(row["findings_total"]) if str(row.get("findings_total", "")).isdigit() else None,
        "findings": json.loads(row["findings"]) if (row.get("findings") or "").strip().startswith("{") else {},
        "verdict": row.get("verdict") or None,
        "stale": row.get("stale") or None,
        "conclusion": row.get("latest_conclusion") or None,
    }

    if meta.get("verdict") not in SEVERITY_CURATED:
        # No curated verdict yet: adopt the register verdict as a starting point,
        # clearly labelled as unreviewed so nobody mistakes it for evidence.
        meta["verdict"] = row.get("verdict") or "UNVERIFIABLE"
        meta["verdict_note"] = "register-only (not yet evidence-reviewed)"
        meta["reviewed_at"] = meta.get("reviewed_at") or None
    meta.setdefault("evidence", {"log": None, "run_json": None, "workflow_yml": None})
    meta.setdefault("claimed_by", None)
    return meta


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--vault", required=True, help="corpus repo root (has tools/build_index.py)")
    ap.add_argument("--repo-dir", required=True, help="folder inside the corpus, e.g. eltonaguiar/<repo>")
    ap.add_argument("--register", required=True)
    ap.add_argument("--workflows-dir", required=True)
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()

    vault = Path(a.vault).resolve()
    repo_dir = (vault / a.repo_dir).resolve()
    wf_root = repo_dir / "WORKFLOWS"
    if not wf_root.exists():
        print(f"no WORKFLOWS/ under {repo_dir}", file=sys.stderr)
        return 2

    rows = list(csv.DictReader(open(a.register, encoding="utf-8")))
    seen, created, updated = set(), 0, 0
    for row in rows:
        if not row.get("path"):
            continue
        slug = slug_for(row["path"])
        seen.add(slug)
        d = wf_root / slug
        meta_path = d / "meta.json"
        old = json.loads(meta_path.read_text(encoding="utf-8")) if meta_path.exists() else {}
        meta = build_meta(row, old, Path(a.workflows_dir))
        if not d.exists():
            created += 1
        elif json.dumps(meta, sort_keys=True) != json.dumps(old, sort_keys=True):
            updated += 1
        if not a.dry_run:
            d.mkdir(parents=True, exist_ok=True)
            meta_path.write_text(json.dumps(meta, indent=1) + "\n", encoding="utf-8")

    # Orphans: folders in the corpus with no row in the register.
    orphans = sorted(p.parent.name for p in wf_root.glob("*/meta.json")) if not a.dry_run else []
    orphans = [o for o in orphans if o not in seen]

    if not a.dry_run:
        sys.path.insert(0, str(vault / "tools"))
        import importlib
        build_index = importlib.import_module("build_index")
        sys.argv = ["build_index", "--repo-dir", str(repo_dir)]
        build_index.main()
        write_readme(repo_dir, len(rows))

    print(json.dumps({
        "register_rows": len(rows),
        "created": created,
        "updated": updated,
        "orphans_no_register_row": orphans[:20],
        "orphan_count": len(orphans),
        "dry_run": a.dry_run,
    }, indent=1))
    return 0


def write_readme(repo_dir: Path, n: int) -> None:
    """readme.txt stays one screen: URL, layout, how to work, rules, counts."""
    index = json.loads((repo_dir / "INDEX.json").read_text(encoding="utf-8"))
    counts = index["counts"]
    verdicts = index["verdicts"]
    total = sum(counts.values())
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    head = (repo_dir / "readme.txt").read_text(encoding="utf-8").split("Current coverage:")[0]
    head = re.sub(r"Captured\s+:.*", f"Captured          : {stamp}", head)
    orphans = total - n
    head = re.sub(
        r"Workflows\s+:.*",
        f"Workflows        : {n} in register, {total} folders"
        f"{f' ({orphans} orphan: no register row)' if orphans > 0 else ''}"
        f" ({', '.join(f'{v} {k}' for k, v in sorted(counts.items()))})",
        head,
    )
    cov = ", ".join(f"{v} {k}" for k, v in sorted(verdicts.items(), key=lambda kv: -kv[1]))
    (repo_dir / "readme.txt").write_text(
        head + f"Current coverage: {cov} (from INDEX.json, {n} register rows).\n"
        "See _state/coverage.json - the corpus is done when every RED/SILENT_FAILURE has a fix PR\n"
        "or an accepted-risk note.\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    raise SystemExit(main())
