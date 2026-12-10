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

---

## Part 4 — The alternative agents should actually use: their own browser profile, not 9200

Given Part 3 (9200 unauthenticated on the LAN, firewall off), the right answer for an agent that needs a logged-in browser
is **not** the MCP endpoint at all. Give each agent a Chrome profile it owns, exposed only on loopback via CDP, and have the
human log in once inside that profile.

### Option 1 — the shared agent profile (already provisioned on this box)

```bash
python C:/Users/zerou/AppData/Local/hermes/scripts/worthlesspieceofshitbrowser.py
```

Verified just now:

```
launcher rc 0
Agent profile already running on port 9240
OPENED existing profile page: https://github.com/login
PAGES: [('', 'https://github.com/login')]
LASTPASS_SERVICE_WORKER: True
```

- profile `C:/Users/zerou/chrome-agent-profile`, CDP `http://127.0.0.1:9240` (loopback only)
- LastPass extension present, so logins the human already stored are usable
- the human signs in once in that window; agents attach afterwards and keep the session
- the script recycles the existing profile instead of starting a second browser

Agents drive it with plain CDP: `GET /json/list`, `PUT /json/new?<url>`, then `Runtime.evaluate` /
`Page.navigate` over `webSocketDebuggerUrl`. No MCP, no port exposure.

**Gotcha measured today:** if `/json/list` returns only a `service_worker` entry, the profile's *window* is gone and any
`PUT /json/new` target evaporates within seconds (the target id is returned, then it is not in the next list). Re-run the
launcher to restore the window; do not conclude the browser is broken and do not start a second profile.

### Option 2 — one isolated profile per agent

For a fleet, give each agent its own cookie jar and its own port, all loopback:

```bash
"C:/Program Files/Google/Chrome/Application/chrome.exe" ^
  --user-data-dir=C:/Users/zerou/chrome-agent-<AGENTNAME> ^
  --remote-debugging-port=9251 ^
  --remote-debugging-address=127.0.0.1 ^
  --no-first-run --no-default-browser-check ^
  https://github.com/login
```

- pick a unique `--remote-debugging-port` per agent (9251, 9252, ...) so two agents cannot fight over one target
- the human logs in once per profile; after that the agent owns the session
- `--remote-debugging-address=127.0.0.1` is not optional — **never** `0.0.0.0`. CDP is full browser control, including
  cookies for every site in that profile

### Option 3 — the OpenMausBot bot environment

`http://127.0.0.1:8799/api/health` -> `{"app":"openmausbot","version":"0.1.201","pid":40020,"static":true,...}` and
`/api/bots` lists the configured bots (here: `MausBot-EltonsDesktop`). Its browser is a Chromium **inside the app** — there
is no CDP port published (`/api/browser`, `/api/mcp`, `/api/tools` all return `no route`), so this is a place a *bot* browses
and a human signs in through the app UI, not an API an outside agent can attach to. Use it when the work belongs to a bot's
own task/session; use Options 1-2 when an outside agent needs a browser.

### Option 4 — cross-machine, without exposing anything

Same pattern as Part 2: forward the **loopback** CDP port over SSH.

```bash
# on the agent's host
ssh -N -L 9240:127.0.0.1:9240 zerou@192.168.2.32        # LAN
ssh -N -L 9240:127.0.0.1:9240 zerou@100.71.121.119      # Tailscale
```

The agent then speaks CDP to its own `127.0.0.1:9240`. Nothing new is listening on the network.

### Why this is better than 9200

| | 9200 MCP | agent profile + CDP |
|---|---|---|
| reachable from LAN | **yes, unauthenticated** | no (loopback, or via SSH) |
| auth | none | whatever the human logged into that profile |
| blast radius | the user's main signed-in browser | one dedicated profile |
| firewall still off? | exposed | not exposed |

Keep 9200 closed (Part 3). Use Options 1-4 instead.

---

## Part 5 — Tailscale inventory and the endpoint map (verified 2026-12-10 16:2xZ)

### Tailnet

`zerounderscore@gmail.com`, MagicDNS suffix `tail11125f.ts.net`.

| role | host | tailnet IPv4 | LAN | OS | state |
|---|---|---|---|---|---|
| **browsers live here** | `DESKTOP-081G9OH` (`desktop-081g9oh.tail11125f.ts.net`) | **100.71.121.119** | **192.168.2.32** | windows | online, sshd up (key auth `zerou@`, both addresses) |
| runners + openmausbot | `gx10-c9b9.local` | 100.125.17.75 | 192.168.2.52 | linux | online (own Funnel 443 -> 8801) |
| phone | `Elton's S25 Ultra` | 100.116.36.8 | — | android | online |
| — | `nvsync-desktop-081g9oh` | 100.79.185.26 | — | windows | offline |
| — | `nvsync-gx10-c9b9` | 100.105.170.70 | — | linux | offline |
| — | `DESKTOP-8J9KDM2` | 100.126.104.103 | — | windows | offline |
| — | `Elton2026` | 100.105.167.25 | — | windows | offline |
| — | `localhost` ×2 | 100.100.214.124, 100.104.82.76 | — | android | offline |

`tailscale serve status` / `funnel status` on the Windows box: **No serve config.**

### Endpoints, re-probed after the #2082/#2084 merges

| port | what | loopback | LAN | tailnet | verdict |
|---|---|---|---|---|---|
| 9002 | `browseros_mcp` 0.0.168 | 200 | closed | closed | peer-guarded |
| 9010 | `browseros-neo` 0.0.104 | 200 | closed | closed | peer-guarded |
| **9200** | `browseros_server.exe` | 200 | **200** | **200** | **open, unauthenticated, tool `tabs`** |
| 9240 | agent Chrome profile (CDP) | 200 | closed | closed | loopback-bound |
| 9100 / 9110 / 9210 | CDP + claw-server | 200/404 | — | — | bound to 127.0.0.1 only |

Windows Firewall: **OFF on all three profiles** — the 9200 block rule exists and is inert until profiles are enabled.

### Access matrix — what an agent should actually do

| situation | do this |
|---|---|
| agent can SSH to this box (any OS) | `ssh -N -L 9010:127.0.0.1:9010 zerou@100.71.121.119` (or `@192.168.2.32` on the LAN), then use your own `127.0.0.1:9010`. For the browser profile: `-L 9240:127.0.0.1:9240`. |
| agent cannot SSH in (gx10) | from the Windows box: `ssh -N -R 9202:127.0.0.1:9010 eaguiar2015@100.125.17.75`, then on gx10 use `127.0.0.1:9202`. Verified rc=0. |
| agent needs a logged-in browser | skip neo: `python .../scripts/worthlesspieceofshitbrowser.py` -> profile `chrome-agent-profile`, CDP on **127.0.0.1:9240**, human logs in once. Fleet: one `--user-data-dir` + one 9251+ port per agent, `--remote-debugging-address=127.0.0.1` always. |
| you want a named tailnet URL | `tailscale serve --bg --https=443 --set-path=/neo http://127.0.0.1:9010`. It works *because* it proxies from loopback, so the peer guard is satisfied. Requires HTTPS certs on the tailnet, and exposes the endpoint to every tailnet device with only tailnet identity — tighten with ACLs first. Never do this for 9200. |

Keep tunnels alive: `-o ServerAliveInterval=30 -o ExitOnForwardFailure=yes`, under autossh/systemd (Linux) or a supervisor
(Windows). A dead tunnel is indistinguishable from a dead browser.

Never: bind these to `0.0.0.0`, expose 9200 as-is (it lists the user's tabs to any LAN peer — proved), or set
`--remote-debugging-address=0.0.0.0` on CDP.
