# badge-only T190 - `secret-rotation-check`

- run: [49235906469](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49235906469)
- event: schedule created `2026-12-14T07:31:13Z` (conclusion: success)
- **Verdict:** GREEN_VERIFIED
- cited (runtime log line, verbatim): `2026-12-14T07:31:20.1024234Z | `GH_PAT` | eltonaguiar | 2027-01-04 | 21 | **ok** |`
- supporting: `2026-12-14T07:31:20.1024985Z - today: `2026-12-14``
- supporting: `2026-12-14T07:31:20.1025648Z - verdict: **all credentials inside their declared expiry**`
- supporting: `2026-12-14T07:31:21.7267154Z Artifact secret-rotation-check has been successfully uploaded! Final size is 511 bytes. Artifact ID is 16727425740`
- note: Cron `13 7 * * *`, 7 runs total. Registry docs/secret_rotation_registry.json tracks 1 credential (GH_PAT, owner eltonaguiar, declared expiry 2027-01-04): 21 days left, status ok, verdict 'all credentials inside their declared expiry'. Fails closed (exit 2) on unreadable registry and opens a sticky [security] issue when inside warn_days. Note the registry covers only GH_PAT — the 10 DB passwords rotated 2026-12-10 are not in it.
- run id resolved from this workflow's own `secret-rotation-check.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 15:40 EST
