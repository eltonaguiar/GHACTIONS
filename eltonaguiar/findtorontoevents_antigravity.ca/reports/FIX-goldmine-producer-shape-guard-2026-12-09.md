# Producer guard for the goldmine shape change — 2026-12-09 (wakeup 27)

## Producer located
`kimi-goldmine-collector.yml` ("KIMI Goldmine Data Collection", crons `8 13,15,17,19 * * 1-5` and
`8 */2 * * *`) writes the file that broke /audit:

```yaml
- name: Collect Stock Picks
  run: |
    if ! curl -fsS "https://findtorontoevents.ca/findstocks/alpha/latest_picks.json" \
      -o data/goldmine/stock_picks.json; then
      echo '{"picks":[]}' > data/goldmine/stock_picks.json
    fi
    python3 -c "... json.loads(t) if not t.startswith('<') else ..."   # PARSE ONLY
```

It curls the live feed **straight into** the consumer's file and validated only that the bytes parse.
At 02:22:31Z the feed returned a bare list of 19 picks; the parse passed, the shape change was
committed, and `audit_trail/dashboard_generator.py::collect_all_picks` died on
`AttributeError: 'list' object has no attribute 'get'`.

## Guard landed (`7e68f604`)
The parse-only one-liner becomes a block that records the top-level type and row count on every run,
and warns when the payload is not the object form:

```
if isinstance(d, dict): print('goldmine stock picks: object, %d rows, keys=%s' ...)
elif isinstance(d, list): print('::warning title=goldmine-shape::stock_picks.json is a bare LIST ...')
else: print('::error ...'); raise SystemExit(1)
```

Deliberately **non-blocking** for the list case: an upstream schema change should be *seen*, not
swallowed and not allowed to stop data collection.

## Validation, and its limit - stated rather than glossed
- Dispatched run **48236420827** on head `7e68f604`: **completed / success**, and the
  "Collect Stock Picks" step concluded **success**, so the YAML and the heredoc are valid as GitHub
  parsed them (the `run: |` block scalar strips the common indent, so the `PY` terminator does sit at
  column 0).
- **UNVERIFIED: that the shape line prints.** This run's job log is not retrievable - the jobs API
  returns **0 bytes** and `gh run view --log` returns a partial stream that does not contain the step
  at all. I can prove the step ran and succeeded; I cannot prove what it printed, and I am not going
  to claim the guard works from a green badge alone. That is exactly the "a green badge is not
  evidence" rule applied to my own change.
- Next scheduled run (every 2h) will produce a fetchable log; the check is a single grep for
  `goldmine stock picks:`.

## Status of the two longer validations
- `48231151786` (hub default-deny, head `14a6246f`): now **attempt 2**. Attempt 1 ran 04:47 -> ~05:27
  (40 min) and was superseded - the job ceiling is 120 min, so it did not time out; something re-ran
  it. Attempt 2 starts the clock again, which is why an "elapsed" read can go *down* between cycles.
- `48236155786` (audit payload tolerance, head `e8419d1b`): in progress. Acceptance is a published
  `generated_at` later than `2026-12-09T01:25:03Z` and a green "Verify deploy freshness".
