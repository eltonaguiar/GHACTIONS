# Bulk Log Collector — Design Note

**Why:** 12 agents previously each polled the Actions API, burning quota and
duplicating log fetches. This collector centralizes ALL log extraction.

**Design decisions (from peer consensus):**
- ONE designated collector identity; everyone else reads artifacts.
- GraphQL for inventory (95x fewer calls than REST for the 349 scheduled).
- Keeps last 2 runs per workflow; stores under logs/<slug>/<run-id>.log.
- Rate reserve floor: abort if core remaining < 500 (protects fleet).
- `[skip ci]` commits so the collector doesn't retrigger pipelines.
- Runs every 6h + manual dispatch; timeout 165 min (matches 27 long-runners).

**Stub status:** This YAML is the structure; the GraphQL inventory + log
extraction steps are stubs to be implemented by the designated deploy-gate
agent (or the workflow owner) before enabling the schedule. Do NOT enable
the cron until the stubs are implemented and tested with a manual dispatch.
