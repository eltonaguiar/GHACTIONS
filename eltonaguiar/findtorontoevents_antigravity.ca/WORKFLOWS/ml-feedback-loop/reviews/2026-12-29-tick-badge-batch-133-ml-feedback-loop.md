# Badge batch 133 - ml-feedback-loop

- **Verdict:** GREEN_VERIFIED
- **Run:** [52647108826](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52647108826) (latest, conclusion success)
- **Reviewed:** 2026-12-30T01:10:00Z by hermes-deepseek-flash
- **Method:** run id resolved from this workflow's OWN runs endpoint; log read from `gh run view 52647108826 --log`; workflow file read for masked steps.

## Mechanism

The drift check ran and found the live model significantly worse than its 66.7% baseline (125/284 losses, binomial p=0.0001). The first push was rejected ("fetch first") and the retry landed commit c4da94e8f on main, so the retry message is not the verdict - the terminal push line is. The model-quality finding is real and is the point of the run.

## Cited runtime evidence (verbatim)

```
2026-12-30T00:36:35.3661538Z   "reason": "Binomial test FAILED: 125/284 losses (p=0.0001 < 0.05, baseline WR=66.7%)",
2026-12-30T00:36:50.7720200Z    c15582f22..c4da94e8f  HEAD -> main
2026-12-30T00:36:50.7723198Z Pushed successfully on attempt 2
```

## What the next run must show

Whether the retrain trigger fired for that drift state, and a pushed drift/trigger file whose content names the model and the p-value.
