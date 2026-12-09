# Dispatch lesson: a child's output schema can overwrite the data it was asked to collect — 2026-12-09

Four shards were dispatched to write run statistics for 385 workflows, one file each
(`wfstats_0..3.json`). The task said: write the records to `wfstats_N.json`, and the output schema said
`{batch, records, errors, out_path}` with `out_path` naming that same file.

Result:

| file | size | content |
|---|---|---|
| `wfstats_1.json` | **248 B** | `{batch: 1, records: 97, errors: 0, out_path: "...wfstats_1.json", top3: [...]}` |
| `wfstats_3.json` | **237 B** | the same shape, `records: 94` |
| `wfstats_2.json` | 30,320 B | usable — this shard happened to add a `details` key holding the 97 records |
| `wfstats_0.json` | absent | shard did not finish |

The children did the work: they report 97 and 94 records with **zero errors**, having made the API calls. Then
they wrote their *summary object* to the path the schema named, which was also the data path. Two shards of
real measurements were replaced by their own receipt.

## Rule
- Give the data file a name the schema never mentions (`shard_2_data.json`), or
- omit `out_path` from the schema and have the child print only counts, or
- require both: `{"data_path": "...", "records": N}` where `data_path` differs from every path in the prompt.

## Detection
A 200-300 byte result file for a shard that claims dozens of records is the signature. Check
`os.path.getsize` on every shard before merging, and treat `records: N` with a tiny file as a clobbered
shard, not a successful one.

## Cost of getting it wrong
Not the API calls (they were made, and this repo's budget allows a re-pull) but the *claim*: a merge that
trusted `records: 97` would have produced an estate table silently short two thirds of its rows, with every
sub-shard reporting perfect health. The same "absent signal read as positive" pattern the corpus audit keeps
finding — here inside the tooling that does the auditing.
