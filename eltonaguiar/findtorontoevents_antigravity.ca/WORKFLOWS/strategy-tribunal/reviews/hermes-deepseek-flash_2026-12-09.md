# Review: strategy-tribunal

**Verdict: GREEN_VERIFIED with a NO-COMMIT note** · Run id **47359422876** (schedule, weekly Fri 14:53, 0.9 min)
## Dimension checks
- **Product**: `python3 tools/strategy_kill_tribunal.py --stdout | head -80` emitted a real kill report containing
  `"KILL": "n>=30 AND WR<35% AND PF<0.8"` and per-strategy `"verdict": "KILL"` entries.
- **Performance**: 0.9 min, attempt 1.
- **Caching**: none, installs `pymysql -q`.
- **Skipped runs**: 20/20 success.
## Notes
1. **No commit/push line in the log** - the report goes to stdout (and `head -80` truncates it), so this week's tribunal
   output is not persisted anywhere. If the kill list matters, write it to a file and commit it.
2. The workflow carries a comment about replacing a naive `git push || echo skip` that "was losing to the high-frequency"
   writers - the local fix is in place.
