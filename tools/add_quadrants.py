"""Add event_type + priority_quadrant to every corpus meta.json, then let build_index
pick them up. Values are derived from measured data, never typed by hand.

quadrant (from the usage exports):
  Q1 high failure + high runs   -> fix first
  Q2 low  failure + high runs   -> maintain / cost watch
  Q3 high failure + low  runs   -> intermittent, still real
  Q4 low  failure + low  runs   -> low value, consider retiring
  Q?  no usage data
Thresholds are explicit and printed, because "high" without a number is how a quadrant
table becomes decoration.
"""
import json
from pathlib import Path

REPO = Path(r"C:\Users\zerou\AppData\Local\Temp\opencode\ghactions\eltonaguiar\findtorontoevents_antigravity.ca")
FAIL_HIGH = 10.0     # percent
RUNS_HIGH = 100      # runs in the export window


def event_type(triggers):
    t = set(triggers or [])
    for name in ("schedule", "repository_dispatch", "workflow_run", "pull_request",
                 "push", "workflow_dispatch", "workflow_call"):
        if name in t:
            return name
    return "unknown"


def quadrant(cost):
    if not cost or cost.get("failure_pct") is None or not cost.get("runs"):
        return "Q?"
    hi_f = cost["failure_pct"] >= FAIL_HIGH
    hi_r = cost["runs"] >= RUNS_HIGH
    if hi_f and hi_r:
        return "Q1"
    if not hi_f and hi_r:
        return "Q2"
    if hi_f and not hi_r:
        return "Q3"
    return "Q4"


def main():
    counts = {"event_type": {}, "quadrant": {}}
    for p in sorted((REPO / "WORKFLOWS").glob("*/meta.json")):
        m = json.loads(p.read_text(encoding="utf-8"))
        m["event_type"] = event_type(m.get("triggers"))
        m["priority_quadrant"] = quadrant(m.get("cost"))
        p.write_text(json.dumps(m, indent=1) + "\n", encoding="utf-8")
        counts["event_type"][m["event_type"]] = counts["event_type"].get(m["event_type"], 0) + 1
        counts["quadrant"][m["priority_quadrant"]] = counts["quadrant"].get(m["priority_quadrant"], 0) + 1
    print(f"thresholds: failure >= {FAIL_HIGH}% = high, runs >= {RUNS_HIGH} = high")
    print("event_type:", dict(sorted(counts["event_type"].items(), key=lambda kv: -kv[1])))
    print("quadrant  :", dict(sorted(counts["quadrant"].items())))


if __name__ == "__main__":
    main()
