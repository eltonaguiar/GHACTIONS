import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
from fnmatch import fnmatchcase

base = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("survival", base / "check_fix_survivals.py")
checker = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checker)

with tempfile.TemporaryDirectory(prefix="maus-survival-review-") as directory:
    root = Path(directory)
    target = root / "guarded.py"
    target.write_text("original fix\n", encoding="utf-8")
    manifest = root / "manifest.json"
    entry = {"id": "fixture", "path": "guarded.py", "must_contain": ["original fix"]}
    manifest.write_text(json.dumps({"fixes": [entry]}), encoding="utf-8")
    target.write_text("reverted code\n", encoding="utf-8")
    print("Nonempty manifest, reverted fixture:", checker.check(str(root), str(manifest)))
    for label, payload in [("empty fixes", {"fixes": []}), ("missing fixes", {})]:
        manifest.write_text(json.dumps(payload), encoding="utf-8")
        result = subprocess.run(
            [sys.executable, str(base / "check_fix_survivals.py"),
             "--root", str(root), "--manifest", str(manifest)],
            text=True, capture_output=True, check=False,
        )
        print(f"{label}: exit={result.returncode}; stdout={result.stdout.strip()!r}")

patterns = [
    ".github/workflows/**", "tools/check_fix_survivals.py",
    "fixes/survival_manifest.json", "copy_trader_intel/**", "claude_gainer_ml/**",
]
targets = json.loads((base / "manifest-targets.json").read_text(encoding="utf-8"))
uncovered = sorted({path for path in targets
                    if not any(fnmatchcase(path, pattern) for pattern in patterns)})
print("Manifest target files outside push.paths:")
for path in uncovered:
    print(path)
print("Comparison scope: these literal/directory-prefix patterns only; not a general GitHub glob engine.")
