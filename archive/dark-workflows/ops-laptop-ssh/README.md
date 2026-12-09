# Archived: ops/laptop-ssh workflows (2026-12-09)

These four workflows were **live in GitHub Actions but never on `main`** — they lived
only on the local branch `ops/laptop-ssh`. They are archived here before that branch is
deleted, so the commands are not lost.

| File | Commit it was taken from | Purpose |
|---|---|---|
| `ops-laptop-ssh-setup.yml` | `d267966f` | Install/start OpenSSH Server on the laptop, authorise a desktop key, firewall rule |
| `ops-laptop-ssh-tunnel.yml` | `8062201e` | Install sshd inside WSL, `PermitRootLogin yes`, reverse tunnel to gx10 |
| `ops-laptop-wsl-addkey.yml` | `d40bb896` | Append desktop key to WSL `/root/.ssh/authorized_keys` |
| `ops-laptop-wsl-probe.yml` | `82ef8760` | Read-only probe: sudo, ssh tooling, reachability, keys |

## Why archived, not merged

- One-off operator bootstrap. `ops-laptop-ssh-setup.yml` says in its own header:
  *"Delete this file once the laptop answers on port 22."*
- They run on a self-hosted Windows laptop runner and enable root SSH inside WSL.
- They contain **public** keys and base64 command payloads only — no private key, token,
  or password is present in any file.
- Nothing here belongs on `main`. This folder is a cold backup, not a deployment target.

## If you ever need to re-run one

Copy the file to a scratch branch, restore the self-hosted runner label
(`laptop-zerou-win` / `laptop-zerou-wsl`), and dispatch manually. Do not merge to `main`.

Source branch `ops/laptop-ssh` was local-only (never pushed to `origin`).
