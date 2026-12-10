# Q7's 27 swallowed gates: six were compensated, 21 remain

## What Q7 actually measures

`continue-on-error: true` **or** `|| true` / `|| :` inside a step whose name looks like a gate (verify / check / validate /
gate / assert). It is a name-and-substring rule, so it cannot tell a compensated swallow from an abandoned one.

## The six that were compensated

`deals-refresh.yml`'s six verification steps keep `RESULT=$(curl …) || true`. After PR #1871 removed every
`continue-on-error` and `|| echo`, Q7 still flagged all six - correctly by its rule, wrongly by its meaning: if curl fails,
`RESULT` is empty, the following `python3 -c` raises on `json.load("")` and the step exits 1.

Removing that `|| true` would be worse. Under `set -e`, a transient network failure would abort the step *before* the error
message that names which endpoint failed.

## What shipped (PR #1874)

An inline acknowledgement the rule honours:

```yaml
run: |
  # gate-compensated: curl || true is network-only; an empty or non-JSON body fails json.load and exits 1
  RESULT=$(curl -s …) || true
  echo "$RESULT" | python3 -c "import json,sys; json.load(sys.stdin)"
```

- Acknowledged steps move to `acknowledged_gate_steps`; the report grows **`q7_acknowledged`** so they are *counted*, never
  silently subtracted. A rule where a comment deletes a finding would be the "gate that cannot fail" problem wearing a
  different hat.
- Self-test pins both directions: an unacknowledged swallow still fires; an acknowledged one is silent and counted.

## Numbers

| | before | after |
|---|---|---|
| Q7 findings | 27 | **21** |
| acknowledged | - | **6** |
| blocking violations | 34 | **28** |
| aggregate score | 96.7 | **96.9** |

Validated on `main`, run **`48465451033`**: `Q7: PASS`, both new Q7 pins PASS,
`--check (baseline): 0 NEW blocking violation(s) of 28 total`. The baseline was tightened 34 -> 28 only after that check
proved it masks nothing.

## The remaining 21, as the worklist

| workflow | swallowed gate steps |
|---|---|
| `A/B Analysis + Zero-PnL Audit` | 2 - "Verify all Tier-2 winners DB vs dashboard PF/WR", "Run CT=F friction-adjusted ROR MC + DSR gate" |
| `Daily Picks Snapshot` | 3 - crypto picks, momentum picks, recent wins |
| `Meta-Strategy Permutation Engine` | 2 - autopoietic health check, forward test matches |
| `Sports Betting Odds Refresh & Auto-Settle` | 2 - active sports, credit usage |
| `Cross-System Signal Aggregator` | 1 - forward-test top picks |
| `Daily Miracle DayTrades Scan` | 1 - verify miracle dashboard |
| `DB Sync` | 1 - verify export script deployed |
| `Deploy Battleground / FindCryptoPairs to FTP` | 1 each - verify URLs |
| `Live Trading Monitor` | 1 - check circuit breakers |
| `Meme Coin Scanner v2` | 1 - health check |
| `Multi-Asset Copytrader Scanner v2` | 1 - quality monitor |
| `Pick Data Quality Gate` | 1 - run pick-data-quality gate |
| `SEC EDGAR` | 1 - conviction picks |
| `[torontoevent.net] Deploy Live Monitor APIs / Rise of the Claw` | 1 each - verify endpoints / deployment |

Each needs the `deals-refresh` treatment: read what the step asserts, remove the mask, and validate with a run — not a
blanket removal, because several of those steps may be failing today and would turn their workflow red the moment the mask
goes.

## The two most valuable, by name

- **`Pick Data Quality Gate` → "Run pick-data-quality gate"** — this is the gate the corpus already carries as MASKED with
  `missing_provenance_pct 89.62` against a cap of 30. Its own name says it should block.
- **`A/B Analysis + Zero-PnL Audit` → "Run CT=F friction-adjusted ROR MC + DSR gate"** — a DSR gate that cannot fail is the
  statistical-backstop version of the same problem.
