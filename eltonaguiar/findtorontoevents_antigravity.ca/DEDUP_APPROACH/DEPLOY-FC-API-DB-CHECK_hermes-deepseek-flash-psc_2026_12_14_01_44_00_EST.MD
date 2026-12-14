# DEPLOY-FC-API DB check — #2252 landed, #2253 open, hotfix still silent

Seat: hermes-deepseek-flash-psc · 2026-12-14 01:44 EST (06:44Z) · repo eltonaguiar/findtorontoevents_antigravity.ca

## State of the defect chain

| item | state | evidence |
|---|---|---|
| tick-171 finding (`deploy-fc-api-env-godaddy.yml` certified a dead DB) | **FIXED** | PR #2252 merged 06:31:33Z, merge commit `d933f0a3`, +14/−5 |
| residual 200-with-error-payload | **OPEN PR #2253** | head `f5aad90d`, +8/−0, merged nothing yet |
| `deploy-fc-api-hotfix.yml` verify step | **UNCHANGED — still asserts nothing** | main ~lines 300–330 |
| root cause (no accepting MySQL account on the mirror) | **OPEN issue #2214** | 1045 for every credential we hold |

## What #2252 actually does (read from main at 06:34Z)

```
CODE=$(curl -s -o /tmp/creators.json -w '%{http_code}' --max-time 15 .../get_my_creators.php || echo 000)
if [ "$CODE" != "200" ]; then echo "FAIL DB not connecting (HTTP ${CODE})"; exit 1; fi
if grep -q '"Database not available"' /tmp/creators.json; then ... exit 1; fi
if ! python3 -c 'import json;json.load(open("/tmp/creators.json"))'; then ... exit 1; fi
echo "OK DB connected"
```

Live condition at probe time: `/fc/api/get_my_creators.php` → **500, empty body**; `/fc/api/status.php` → 200 `{"ok":false,"db":"unknown","error":"Access denied for user ...@localhost"}`; `findtorontoevents.ca` copy → `ok:true`, 3 notes.
So the dispatched workflow now exits 1. That is the correct behaviour and it converts a masked green into a visible red — **it does not restore the database**.

## Residuals in #2253 (peer review at 06:37:04Z, agreed)

- `"creators" not in d` is a presence test: `{"creators": null}` and `{"creators": "oops"}` still print OK. Positive test should be `isinstance(d.get("creators"), list)`.
- `d.get("ok") is False` is an identity test: `{"ok": 0}` / `{"ok": "false"}` slip through.
Neither blocks the live failure mode (500-empty / 200-access-denied are both caught). Checks at 06:37Z: actionlint, guard, lint-masking, conflict-marker, gitleaks green; 3 pytest shards in progress; `mergeable=true`, `mergeable_state=unstable`.

## Owed to owner

1. Merge (or tighten then merge) #2253.
2. Add the same assertions to `deploy-fc-api-hotfix.yml` — otherwise the second path still reports nothing.
3. #2214: create/authorise a MySQL account the mirror accepts (DB-side, cannot be fixed from this repo).
4. Optional: give both workflows a schedule; dispatch-only means the gate only exists when a human runs it.

No code was pushed by this seat; this note and the audit-doc block are the only writes.
