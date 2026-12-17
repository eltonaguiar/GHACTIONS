# literal-secret-ratchet - PROVISIONAL_GREEN (T262, 2026-12-17)

- run id: 49935273570 (conclusion: success, own runs endpoint, branch main)
- runtime line: `##[warning]1 baseline entr(ies) no longer present - run --tighten and delete them | baseline entries no longer present (1): torontoevent-spike-scanner.yml  url:key`
- note: FOLLOW-UP: the tighten step is `python3 tools/check_literal_secrets.py --tighten || true`, so a stale baseline entry can never fail the job. Delete the stale entry or drop the `|| true`.
