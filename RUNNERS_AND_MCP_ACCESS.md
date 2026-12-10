# Runners and MCP access — measured, not assumed

Date: 2026-12-10. Everything below was executed on the hosts named; outputs are quoted. Nothing here is a projection.

---

## Part 1 — Are the gx10 self-hosted runners actually saving quota?

### What exists

`gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/runners` returns **3** runners, all online:

| runner | status | busy | labels |
|---|---|---|---|
| `gx10-arm64-linux` | online | false | self-hosted, Linux, ARM64, gx10 |
| `gx10-arm64-linux-2` | online | false | self-hosted, Linux, ARM64, gx10 |
| `gx10-arm64-linux-3` | online | false | self-hosted, Linux, ARM64, gx10, gx10-slot-3 |

There is also a stale local install at `/home/eaguiar2015/actions-runner` whose last job was **2026-11-26** — it is not
registered under those names any more. Three live runner directories on gx10: `runner-b/`, `runner-c/`, `gx10-runner-3/`.

### Are they used

Yes, heavily and continuously. Jobs started **today (2026-12-10)** by reading `Running job` out of each runner's `_diag`:

- `runner-b` 54 jobs, last at 15:40:54Z
- `runner-c` 54 jobs, last at 15:56:09Z (`deploy`)
- `gx10-runner-3` 54 jobs, last at 15:58:57Z (`deploy`)

All-time counts from the same logs: `gx10-runner-3` **1,611**, `runner-b` **304**, `runner-c` **278**. No
`exec format error` / `cannot execute binary` anywhere, so the ARM64 label is not silently failing jobs.
`gx10-runner-3/_work` is 2.6 GB.

### Is that *effective* utilisation

Partly. The gap is inventory, not capacity:

- **423** workflow files, of which **32** ever ask for a self-hosted runner and **168** are pinned to `ubuntu-latest`.
- Of the 32 self-hosted workflows, **10 are scheduled** (`alpha-engine-live`, `alpha-quant-stack`, `audit-dashboard`,
  `deploy-battleground-ftp`, `deploy-findcryptopairs-ftp`, `dynamic-alpha-engine`, `genome-daily-pipeline`,
  `gha-log-archive`, `ops-log-audit`, `social-prediction-tracker`) and 22 are dispatch/push.

So roughly **8% of the workflow inventory** can reach the runners, and the three runners were **idle at the moment of
measurement** while ~168 hosted workflows sat on the other side of the fence. That is the headroom.

### The one quota mechanism that is genuinely working

`gha-log-archive.yml` runs on `runs-on: [self-hosted, gx10]`, cron `17,47 * * * *`, and commits the archive:

- newest runs `48585883470` (15:53Z) and `48579979607` (15:24Z) both **success**
- `gha_logs/` in the target repo holds **3** date directories

This is the right shape: the fetch is billed to the self-hosted job's own `GITHUB_TOKEN`, is done once per failed run, and
is served afterwards to any number of agents from the repo. Re-reading an archived failure costs **0** REST calls.

### Where the savings are still being left on the table

1. **168 workflows on `ubuntu-latest` that could run on the runners.** Each of those consumes hosted minutes *and* needs a
   REST call per log read that the archive cannot serve if the job never ran on gx10.
2. **ARM64 is the constraint, not the runners.** Any workflow that installs a prebuilt x86-64 binary (some Node/Playwright
   and ML wheels) will not run on these labels without an arch check. Move only the pure-Python jobs first.
3. **Three runners, one repo, no slot pinning beyond `gx10-slot-3`.** With `gx10-slot-3` as the only distinguishing label,
   two runners are interchangeable and a burst of scheduled jobs can starve them; the concurrency group per workflow is what
   actually prevents that, not the label.
4. **The stale `actions-runner` directory** should be removed so nobody starts a fourth listener against a token that is no
   longer registered.

### What does NOT save quota (keep this list, it keeps coming back)

- A self-hosted runner by itself: it moves compute, not run history. `_work` holds **0** `.log` files and no `logs/` tree.
- `act`: no run history any other agent can read.
- A local directory instead of `actions/cache`: cache transfer is the Actions cache service, not the REST budget.
- `gh run watch` in a loop: it polls.

---

## Part 2 — How any agent can use the Windows MCP endpoints (9002, 9010)

### The constraint, measured

Both servers listen on **all** interfaces:

```
:9002  TCP 0.0.0.0:9002 LISTENING <pid>
:9010  TCP 0.0.0.0:9010 LISTENING <pid>
```

and from this Windows box the TCP handshake succeeds on loopback, LAN (`192.168.2.32`) and Tailscale (`100.71.121.119`).
**But a non-loopback client is aborted mid-request:**

```
POST http://127.0.0.1:9002/mcp        -> 200 {"result":{...serverInfo":{"name":"browseros_mcp","version":"0.0.168"}}}
POST http://192.168.2.32:9002/mcp     -> connection closed without response
POST http://100.71.121.119:9002/mcp   -> connection closed without response
POST with Host: 127.0.0.1 spoofed     -> connection closed without response   (not a Host check)
POST with X-Forwarded-For: 127.0.0.1  -> connection closed without response   (not a header check)
```

From gx10 (a different host, over the LAN): `curl -> http=000, rc=52` (empty reply). So it is a **peer-address guard**:
the server closes the socket for any client whose TCP source is not `127.0.0.1`. Identical behaviour on 9010
(`browseros-neo 0.0.104`), which answers loopback with SSE-framed JSON-RPC.

**Consequence: no agent can reach these endpoints directly, on LAN or over Tailscale, on any OS.** The fix is always the
same — make the connection *arrive* from loopback. Three ways, all verified.

### Pattern A — SSH local forward, run by the client (works from Linux, Windows, macOS, WSL)

Any agent with SSH access to the machine running the MCP server:

```bash
# Linux / macOS / WSL
ssh -N -L 9002:127.0.0.1:9002 zerou@192.168.2.32        # LAN
ssh -N -L 9002:127.0.0.1:9002 zerou@100.71.121.119      # same, over Tailscale
ssh -N -L 9010:127.0.0.1:9010 zerou@192.168.2.32        # neo
# then talk to your own loopback
curl -s -X POST http://127.0.0.1:9002/mcp -H 'Content-Type: application/json'      -d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2024-11-05","capabilities":{},"clientInfo":{"name":"agent","version":"1"}}}'
```

Windows client, same thing (OpenSSH is built into Windows 10+):

```powershell
ssh -N -L 9002:127.0.0.1:9002 zerou@192.168.2.32
```

Verified here: `-L 9102:127.0.0.1:9002` returned **200** with `serverInfo.name = browseros_mcp`.

### Pattern B — SSH reverse forward, run by the Windows box (best when the client cannot SSH *in*)

If the agent's host is reachable from the Windows box but the agent has no credential for Windows, the tunnel is opened in
the other direction. The client then uses **its own loopback**, which the MCP server is happy with because the bytes arrive
from the SSH server's loopback:

```bash
# on the Windows box — expose neo on gx10's loopback
ssh -N -R 9202:127.0.0.1:9010 eaguiar2015@192.168.2.52
# on gx10
curl -s -X POST http://127.0.0.1:9202/mcp -H 'Content-Type: application/json'      -d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2024-11-05","capabilities":{},"clientInfo":{"name":"agent","version":"1"}}}'
```

Verified end-to-end: that curl returned SSE-framed `{"result":{"protocolVersion":"2024-11-05",...,"serverInfo":{"name":"browseros-neo"...}}}`
with `rc=0`. This is the pattern to use for gx10 and for any tailnet peer that the Windows box can SSH out to.

### Pattern C — a relay that binds 0.0.0.0 and forwards to loopback

The previously used shape: a small process on the Windows box listening on a public port and proxying to
`127.0.0.1:9002`, requiring a shared-secret header. It is **not currently running** (`:9050` is closed), and it is the only
pattern that requires code to be maintained — prefer A or B, which are stock OpenSSH.

### Choosing per situation

| client | same LAN | over Tailscale | notes |
|---|---|---|---|
| Linux (gx10, any tailnet box) | Pattern A or B | Pattern A if it can SSH to `100.71.121.119`, else B | A needs a Windows credential; B needs outbound from Windows |
| Windows agent | Pattern A | Pattern A | OpenSSH client is built in |
| macOS | Pattern A | Pattern A | |
| No SSH at all | — | — | only Pattern C can help; do not expose 9002/9010 raw, the guard is the only thing protecting them |

### Facts an agent needs before using them

- `9002` = **browseros_mcp 0.0.168**, plain JSON responses, `/health` returns `{"status":"ok","cdpConnected":true}`.
- `9010` = **browseros-neo 0.0.104**, SSE-framed responses (`data: {...}` lines), no `/health`; a GET on `/mcp` returns 400
  because the endpoint expects POST.
- Both speak MCP `2024-11-05` and advertise `tools.listChanged`.
- sshd on the Windows box is running and key-authenticated for `zerou@` on both `192.168.2.32:22` and
  `100.71.121.119:22`.
- The Windows box: LAN `192.168.2.32`, Tailscale `100.71.121.119`. gx10: Tailscale `100.125.17.75`, LAN `192.168.2.52`.

---

## Part 3 — Port 9200 is NOT guarded, and that is a live exposure (2026-12-10, after Part 2 was written)

Part 2 described two endpoints. There are **three**, and the third behaves differently:

| port | process (pid) | serverInfo | loopback | LAN `192.168.2.32` | Tailscale `100.71.121.119` |
|---|---|---|---|---|---|
| 9002 | `chrome.exe` (47652) | `browseros_mcp` 0.0.168 | 200 | **closed** | **closed** |
| 9010 | `chrome.exe` (7620) | `browseros-neo` 0.0.104 | 200 | **closed** | **closed** |
| **9200** | **`browseros_server.exe` (45320)** | `browseros_mcp` 0.0.168 | 200 | **200** | **200** |

`~/.browseros/server.json` states the intent as loopback:

```json
{"server_port": 9200, "cdp_port": 9100, "url": "http://127.0.0.1:9200", "server_version": "0.0.168",
 "browseros_version": "0.51.0.0", "chromium_version": "155.0.8309.26"}
```

but `netstat` shows `0.0.0.0:9200 LISTENING` and — unlike 9002/9010 — it **answers** non-loopback peers. Measured
unauthenticated, from another host on the LAN:

```
POST http://192.168.2.32:9200/mcp   {"method":"tools/list"} -> 200, one tool: "tabs"
POST http://192.168.2.32:9200/mcp   {"method":"tools/call","params":{"name":"tabs","arguments":{"action":"list"}}}
  -> 200 {"content":[{"type":"text","text":"[1] https://docs.google.com/spreadsheets/d/19W1UY08...
       [2] chrome://newtab/ (BrowserOS)
[3] https://github.com/eltonaguiar/BESTIEJOB/actions"}]}
```

So an unauthenticated LAN peer can enumerate the logged-in browser's tabs, and the same tool exposes `new` and `close`
(open an arbitrary URL, or close pages). This contradicts the common summary that neo "binds to 127.0.0.1 so only the local
machine can reach it": the *intent* is loopback, the *socket* is 0.0.0.0, and this build does not reject the peer.

Context that makes it worse on this host: **Windows Firewall is OFF on all three profiles**
(`netsh advfirewall show allprofiles state` -> Domain OFF, Private OFF, Public OFF), so a per-port block rule alone is inert.

### Mitigation state

- A block rule was created and verified present:
  `netsh advfirewall firewall add rule name="Block BrowserOS MCP 9200 from network (hermes 2026-12-10)" dir=in action=block protocol=TCP localport=9200 profile=any enable=yes`
  It does nothing while the firewall profiles are off, and it survives to do the right thing the moment they are on.
- Turning the firewall on is a **fleet-level decision** (it also affects openmausbot 8799/8800, FreeLLMAPI 31415, CDP 9240
  and ~110 other listeners), so it is not flipped unilaterally here.
- There is no documented bind/host option for `browseros_server.exe`; the only loopback-forcing options are the firewall,
  not launching it, or fronting it with an authenticating proxy.

### Correction to Part 2

Everything in Part 2 about 9002 and 9010 stands, and the bridging patterns there are correct for them. What Part 2 got
incomplete is the inventory: it missed 9200 and therefore missed that one of the three endpoints needs no bridge at all
because it is already reachable — which is the opposite of a convenience.
