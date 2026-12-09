# The lint cancellation was by design, and my "no verdict" claim was wrong — 2026-12-09 (wakeup 52)

## What I claimed (wakeup 49)
`workflow-lint` cancelled the run for my `validation-gates` commit, and I wrote:

> "a workflow edit made immediately before another agent's push can land with **no lint verdict and nobody
> notices**" — framing `cancel-in-progress: true` as a monitoring gap.

## What the file says
```
concurrency:
  group: workflow-lint-${{ github.ref }}
  # Read-only lint: seconds long and path-filtered, so newest-commit-wins is the
  # right intent on every event. Push runs are now superseded too; they used to
  # queue behind each other.
  cancel-in-progress: true
```

The decision is documented and the reasoning holds: lint reads a **whole tree**, so when run *B* supersedes
run *A*, *B*'s tree already contains *A*'s change — the verdict is delivered, once, on the accumulated state.

That is exactly what happened here. `118d0993` (validation-gates) was cancelled; the superseding run on
`4cb704ab` — which contains `118d0993` — **succeeded**. Validation-gates was linted, by the next run.

## So the fix I was about to make was wrong
I had checked `tests/test_concurrency_queue_policy.py` and was preparing to argue that every push needs its
own lint run. Making `workflow-lint` queue instead of cancel would have added pending runs to the busiest
concurrency group in the repo — `github.ref` on main, shared by every push — to buy **coverage that already
exists**.

`queue: max` exists in this repo for groups where a dropped run is lost work. Lint is not one of them: a
dropped lint run's work is redone by the next one, on a superset tree.

## What remains true
The **dispatch** I ran (`48245262179`) was still useful — it produced an explicit, attributable verdict for
`validation-gates` rather than relying on the inference that the next run covered it. But it was
convenience, not a fix, and I should have said so at the time.

## Count
Five of my own statements corrected this loop: the ETF wiring inference, the stale loop attachment, the
"38 HIGH silent failures" figure, `transaction_costs` reported open after it was fixed, and now this
cancellation framed as a gap. Every one came from asserting a mechanism I had not read to the end.
