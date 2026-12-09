# Dark workflows — code review & disposition (2026-12-09)

11 workflows are live in GitHub Actions but have no YAML on `main`. I pulled each
file from the branch that carries it (or the commit that added it) and read it.

Two have **no recoverable code at all** (`db-secret-scan`, `ops-arm64-fleet-validation`):
not in any local/remote branch history and not in GitHub code search. They are
registered in Actions but the YAML is gone — disable or delete them in the UI.

| # | Workflow | Source branch | What the code does | Useful? | Disposition |
|---|---|---|---|---|---|
| 1 | `prereg-denominator-guard.yml` | `fix/family-trials-binding` | Asserts the declared Bonferroni denominator equals the computed one per family, and runs the binding tests. Prevents a silent 2.58→2.50 threshold drift that loosens every z_fade bar. | **Yes — high** | **Merge to main** |
| 2 | `workflow-pythonpath-guard.yml` | `fix/workflow-pythonpath-v2` | Sub-second guard that a `python path/to/script.py` call puts the repo root on `sys.path`, so a step cannot silently no-op while green. Catches the exact class of bug that hit `master-picks-health`. | **Yes — high** | **Merge to main** |
| 3 | `ops-laptop-ssh-setup.yml` | `ops/laptop-ssh` | One-off operator bootstrap: installs/starts OpenSSH on the laptop via its self-hosted runner, authorises a desktop key, sets firewall. File comment says *"Delete this file once the laptop answers on port 22."* | **No — one-off, done** | **Delete** |
| 4 | `ops-laptop-ssh-tunnel.yml` | `ops/laptop-ssh` | Installs sshd inside WSL, sets `PermitRootLogin yes`, starts a reverse tunnel to gx10. Contains base64-encoded shell. | **No — and risky** | **Delete** |
| 5 | `ops-laptop-wsl-addkey.yml` | `ops/laptop-ssh` | Appends a desktop key into WSL `/root/.ssh/authorized_keys` (base64 payload). | **No — done, root access** | **Delete** |
| 6 | `ops-laptop-wsl-probe.yml` | `ops/laptop-ssh` | Read-only probe: host, sudo capability, ssh tooling, TCP reachability to desktop/gx10, key visibility. | No — diagnostic used once | **Delete** |
| 7 | `queue-probe-max.yml` | `probe/queue-ab-20261208` | Throwaway A/B probe: `queue: max`, sleeps 180 s. Comment: *"Not for merging."* | No — experiment artifact | **Delete branch** |
| 8 | `queue-probe-single.yml` | `probe/queue-ab-20261208` | Same probe with the `single` default. | No — experiment artifact | **Delete branch** |
| 9 | `mermaid-test-deploy.yml` | `swarmmethodquality-v4` | Deploys `docs/mermaid_tests` to GH Pages on push to a `wiring` branch using `peaceiris/actions-gh-pages@v3` (old major). | No — stale test, old action | **Delete** |
| 10 | `db-secret-scan.yml` | **no code found** | Unknown. Not in git history or code search. | Unknown | **Disable or delete in UI** |
| 11 | `ops-arm64-fleet-validation.yml` | **no code found** | Unknown. Not in git history or code search. | Unknown | **Disable or delete in UI** |

## Security notes

- The `ops-laptop-*` trio runs on a **self-hosted Windows laptop runner** and turns on
  root SSH inside WSL (`PermitRootLogin yes`, password auth off, key installed). That is a
  deliberate operator setup, not something that belongs on `main`. Keeping the branch alive
  keeps the workflow dispatchable by anyone with write access to that branch.
- They embed **public** keys only — no private key or token is in the YAML. The base64
  payloads are commands, not secrets.
- `mermaid-test-deploy` uses `peaceiris/actions-gh-pages@v3`; if it is ever revived, upgrade
  the action and scope the `github_token` permissions.

## Recommended actions

1. **Merge** `prereg-denominator-guard` and `workflow-pythonpath-guard` — both are cheap,
   deterministic gates that catch silent failures. They are the only two worth keeping.
2. **Delete** the four `ops-laptop-*` workflows and the whole `ops/laptop-ssh` branch once
   SSH access is confirmed (the file itself says to delete it).
3. **Delete** the `probe/queue-ab-20261208` branch; the A/B question is answered and both
   workflows sleep 180 s per run.
4. **Delete** `mermaid-test-deploy` (stale branch-only test, old action major).
5. **Disable or delete** `db-secret-scan` and `ops-arm64-fleet-validation` in the Actions UI —
   no YAML exists anywhere, so they can never be reviewed from `main`.
6. Add the **Actions-with-no-YAML-on-main lint** so this cannot recur silently.

Total: **2 keep/merge, 8 delete, 2 disable-or-delete.**

## Actions taken (2026-12-09)

- **Archived** the four `ops/laptop-ssh` workflows to
  `GHACTIONS/archive/dark-workflows/ops-laptop-ssh/` with provenance and a warning not to
  merge — public keys only, no secrets.
- **Deleted** remote branch `probe/queue-ab-20261208` (throwaway A/B; 3 files, sleeps 180 s/run).
- **Deleted** local branch `ops/laptop-ssh` (never pushed to origin; workflows archived first).
- **Left** `swarmmethodquality-v4` in place. Its skills (`gha-runtime-qa`, `consult-webchat`,
  `consult-multi`) already exist on `main`, so the only unique file is the stale
  `mermaid-test-deploy.yml`. It is a 9,726-commit divergent branch, not a throwaway — deletion
  should be a deliberate owner decision, not an automated one.
- **Not deleted**: the two guard branches (`fix/family-trials-binding`,
  `fix/workflow-pythonpath-v2`) — they hold the two keepers.

## Still to do (blocked / owner action)

**1. Disable the 6 still-active delete-candidates.**
`mermaid-test-deploy` and `db-secret-scan` are already `disabled_manually`. These six are
still `active` with no YAML on `main`:

| id | workflow |
|---|---|
| 431352262 | ops-arm64-fleet-validation |
| 431323891 | ops-laptop-ssh-setup |
| 431343689 | ops-laptop-ssh-tunnel |
| 431344930 | ops-laptop-wsl-addkey |
| 431340497 | ops-laptop-wsl-probe |
| 445570241 | queue-probe-max |
| 445570237 | queue-probe-single |

The two keepers (`prereg-denominator-guard` 445436597, `workflow-pythonpath-guard`
446234736) are **not** in the disable list. REST quota was 0 until 20:42 EST, so a one-off
automation (`tools/disable_dark_workflows.ps1`) is scheduled for 20:43 EST to run:

```
gh workflow disable <id> --repo eltonaguiar/findtorontoevents_antigravity.ca
```

**2. Merge the two guards.** Do **not** cherry-pick only the YAML — their dependencies are
not on `main`:

| Workflow | Missing dependency on `main` |
|---|---|
| `prereg-denominator-guard.yml` | `tests/test_prereg_family_trials_binding.py` |
| `workflow-pythonpath-guard.yml` | `tools/check_workflow_pythonpath.py`, `tests/test_workflow_pythonpath.py` |

The clean move is to open a PR **from the existing branches** (`fix/family-trials-binding`,
`fix/workflow-pythonpath-v2`) so the authors and dependency files travel with the workflow.
Copying just the YAML would produce a red workflow on `main`.

**3. Run the new gate.** `python tools/check_dark_workflows.py` exits 1 on any live
workflow with no corpus entry; output at `reports/dark-workflows-lint.md` (currently
11 dark → exit 1, as expected). Wire it to a weekly schedule once the dark set is cleared.
