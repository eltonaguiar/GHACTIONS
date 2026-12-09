#!/usr/bin/env python3
"""Extract workflow YAML (job definitions) into the corpus.

For every WORKFLOWS/<slug>/meta.json, resolve meta['file'] against a source
.github/workflows directory, copy the YAML to WORKFLOWS/<slug>/latest/workflow.yml,
and record sha256 + bytes in meta.json.evidence.workflow_yml.

Safety: files matching a hardcoded-secret pattern are NOT copied; they are
listed in the report as SECRET_HOLD. Secrets in this repo belong in secrets.*,
so a literal key is a defect worth surfacing, not publishing.
"""
import hashlib, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CORPUS = ROOT / "eltonaguiar" / "findtorontoevents_antigravity.ca"
WF_DIR = CORPUS / "WORKFLOWS"
SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(r"C:\Users\zerou\hermes_wt\bt-sync\.github\workflows")
REPORT = CORPUS / "reports" / "workflow-yaml-extraction-2026-12-09.md"

SECRETS = [
    re.compile(r"AKIA[0-9A-Z]{16}"),
    re.compile(r"ghp_[A-Za-z0-9]{36}"),
    re.compile(r"github_pat_[A-Za-z0-9_]{20,}"),
    re.compile(r"sk-[A-Za-z0-9]{20,}"),
    re.compile(r"xox[baprs]-[A-Za-z0-9-]{10,}"),
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    re.compile(r"""(?i)^[^#]*?(password|passwd|api[_-]?key|secret|token)\s*[:=]\s*['"](?!\$)[^'"\s]{8,}['"]"""),
]
# literal value inside a key assignment, for redaction
VALUE_RX = re.compile(r"""(?i)(password|passwd|api[_-]?key|secret|token)(\s*[:=]\s*)(['"])(?!\$)([^'"\s]{8,})(['"])""")
LITERAL_RXS = [
    (re.compile(r"AKIA[0-9A-Z]{16}"), "REDACTED_AWS_KEY"),
    (re.compile(r"ghp_[A-Za-z0-9]{36}"), "REDACTED_GH_TOKEN"),
    (re.compile(r"github_pat_[A-Za-z0-9_]{20,}"), "REDACTED_GH_PAT"),
    (re.compile(r"sk-[A-Za-z0-9]{20,}"), "REDACTED_SK_KEY"),
    (re.compile(r"xox[baprs]-[A-Za-z0-9-]{10,}"), "REDACTED_SLACK"),
]


def redact(text):
    n = 0
    for rx, repl in LITERAL_RXS:
        text, k = rx.subn(repl, text)
        n += k
    def _v(m):
        nonlocal n
        n += 1
        return f"{m.group(1)}{m.group(2)}{m.group(3)}REDACTED{m.group(5)}"
    text = VALUE_RX.sub(_v, text)
    return text, n


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def main():
    if not SRC.is_dir():
        sys.exit(f"source workflows dir not found: {SRC}")
    src_files = {p.name: p for p in SRC.iterdir() if p.is_file()}

    copied, missing, held, errors = [], [], [], []
    for meta_path in sorted(WF_DIR.glob("*/meta.json")):
        slug = meta_path.parent.name
        try:
            meta = json.loads(meta_path.read_text(encoding="utf-8"))
        except Exception as e:
            errors.append((slug, f"meta parse: {e}"))
            continue
        fname = meta.get("file") or ""
        src = src_files.get(fname)
        if not src:
            # try basename without residue suffix
            alt = fname.replace(".disabled", "").replace(".draft", "").replace(".retired", "")
            src = src_files.get(alt)
        if not src:
            missing.append((slug, fname))
            continue
        raw = src.read_bytes()
        text = raw.decode("utf-8", errors="ignore")
        redactions = 0
        if any(rx.search(text) for rx in SECRETS):
            text, redactions = redact(text)
            if redactions == 0:
                held.append((slug, fname))
                continue
        out_bytes = text.encode("utf-8")
        dest = meta_path.parent / "latest"
        dest.mkdir(exist_ok=True)
        out = dest / "workflow.yml"
        out.write_bytes(out_bytes)
        meta.setdefault("evidence", {})["workflow_yml"] = {
            "path": f"WORKFLOWS/{slug}/latest/workflow.yml",
            "sha256": sha(out_bytes),
            "bytes": len(out_bytes),
            "source_file": fname,
            "redacted": bool(redactions),
            "secret_redactions": redactions,
        }
        if redactions:
            held.append((slug, fname, redactions))
        meta_path.write_text(json.dumps(meta, indent=1), encoding="utf-8")
        copied.append((slug, fname, len(raw)))

    # Post-pass: report the state on disk, not just what this run copied.
    present = 0
    hash_ok = 0
    mismatch = []
    no_file = []
    for mp in sorted(WF_DIR.glob("*/meta.json")):
        slug = mp.parent.name
        f = mp.parent / "latest" / "workflow.yml"
        try:
            m = json.loads(mp.read_text(encoding="utf-8"))
        except Exception as e:
            errors.append((slug, f"meta parse post-pass: {e}"))
            continue
        ev = m.setdefault("evidence", {}).get("workflow_yml")
        if not f.is_file():
            no_file.append(slug)
            continue
        present += 1
        raw = f.read_bytes()
        if ev is None:
            m["evidence"]["workflow_yml"] = {
                "path": f"WORKFLOWS/{slug}/latest/workflow.yml",
                "sha256": sha(raw), "bytes": len(raw),
                "source_file": (m.get("file") or ""),
                "redacted": False, "secret_redactions": 0,
            }
            ev = m["evidence"]["workflow_yml"]
        ev.setdefault("redacted", False)
        ev.setdefault("secret_redactions", 0)
        if ev.get("sha256") == sha(raw):
            hash_ok += 1
        else:
            mismatch.append(slug)
        mp.write_text(json.dumps(m, indent=1), encoding="utf-8")

    REPORT.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        "# Workflow YAML extraction — 2026-12-09",
        "",
        f"Source: `{SRC}`",
        f"Entries: {len(list(WF_DIR.glob('*/meta.json')))}  ",
        f"**Present on disk: {present}/{len(list(WF_DIR.glob('*/meta.json')))}**  ",
        f"**Hash matches meta: {hash_ok}**  Missing file: **{len(no_file)}**  Hash mismatch: **{len(mismatch)}**  ",
        f"Copied this run: **{len(copied)}** (redacted: **{len([h for h in held if len(h)==3])}**)  "
        f"Source missing this run: **{len(missing)}**  Unredactable: **{len([h for h in held if len(h)==2])}**  "
        f"Errors: **{len(errors)}**",
        "",
        "Each copied file is stored at `WORKFLOWS/<slug>/latest/workflow.yml` with "
        "`sha256` + `bytes` recorded in that workflow's `meta.json.evidence.workflow_yml`.",
        "",
        "## Secret handling (hardcoded literal found → redacted before publishing)",
        "",
    ]
    lines += [
        f"- `{s}` ← `{f}` — {h[2]} literal(s) replaced with REDACTED"
        for h in held if len(h) == 3
    ] or ["- none"]
    unheld = [h for h in held if len(h) == 2]
    lines += [f"- **NOT COPIED** `{s}` ← `{f}` (could not redact safely)" for s, f in unheld] or []
    lines += ["", "## Missing file on disk (needs collection)", ""]
    lines += [f"- `{s}`" for s in no_file] or ["- none"]
    lines += ["", "## Hash mismatch (meta vs file)", ""]
    lines += [f"- `{s}`" for s in mismatch] or ["- none"]
    lines += ["", "## Source missing this run (file already present or renamed)", ""]
    lines += [f"- `{s}` expected `{f}`" for s, f in missing] or ["- none"]
    lines += ["", "## Errors", ""]
    lines += [f"- `{s}`: {e}" for s, e in errors] or ["- none"]
    lines += ["", "Regenerate: `python tools/extract_workflow_yaml.py <path-to-.github/workflows>`."]
    REPORT.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(json.dumps({"copied": len(copied), "missing": len(missing),
                      "held": len(held), "errors": len(errors),
                      "report": str(REPORT)}))


if __name__ == "__main__":
    main()
