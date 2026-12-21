
import json, math, statistics
from pathlib import Path
LANE=Path(__file__).parent
data=json.loads((LANE/"daily_ohlcv.json").read_text())
syms=data["symbols"]
closes={s:[b["close"] for b in data["ohlcv"][s]] for s in syms}
dates=[b["date"] for b in data["ohlcv"][syms[0]]]
N=len(dates)
COST=0.0010  # 10bp per unit turnover (one-way, per leg change)

def sharpe(r):
    if len(r)<10: return 0.0
    sd=statistics.pstdev(r)
    return (sum(r)/len(r))/sd*math.sqrt(365) if sd>0 else 0.0
def stats(r):
    if not r: return {"n":0}
    m=sum(r)/len(r); sd=statistics.pstdev(r) if len(r)>1 else 0
    eq=1.0; peak=1.0; mdd=0.0
    for x in r:
        eq*=(1+x); peak=max(peak,eq); mdd=min(mdd, eq/peak-1)
    return {"n":len(r),"mean_daily":m,"vol_daily":sd,"sharpe_ann":sharpe(r),"total_return":eq-1,"max_dd":mdd}

def run(filtered=False, lookback=30, k=2):
    rets=[]; idxs=[]; regime_on=0; total_reb=0; prev_weights={s:0.0 for s in syms}
    for start in range(lookback+1, N-7, 7):
        # regime: equal-weight universe trailing lookback return using closes up to start-1 (shifted, no lookahead)
        mom_univ = sum(closes[s][start-1]/closes[s][start-1-lookback]-1 for s in syms)/len(syms)
        on = (mom_univ>0) if filtered else True
        total_reb+=1; regime_on+= 1 if on else 0
        weights={s:0.0 for s in syms}
        if on:
            scores={}
            for s in syms:
                rets_lb=[closes[s][t]/closes[s][t-1]-1 for t in range(start-lookback, start)]
                sd=statistics.pstdev(rets_lb[-lookback:]) if len(rets_lb)>=lookback else 0
                mom=closes[s][start-1]/closes[s][start-1-lookback]-1
                scores[s]= mom/sd if sd>0 else 0.0
            ranked=sorted(syms, key=lambda s: scores[s], reverse=True)
            longs=ranked[:k]; shorts=ranked[-k:]
            for s in longs: weights[s]=1/(2*k)
            for s in shorts: weights[s]=-1/(2*k)
        turnover=sum(abs(weights[s]-prev_weights[s]) for s in syms)
        # charge cost on first day of holding period
        for j,t in enumerate(range(start, min(start+7,N-1))):
            r=sum(weights[s]*(closes[s][t+1]/closes[s][t]-1) for s in syms)
            if j==0: r-= COST*turnover
            rets.append(r); idxs.append(t)
        prev_weights=dict(weights)
    split=int(len(rets)*0.7)
    return {"full":stats(rets),"IS":stats(rets[:split]),"OOS":stats(rets[split:]),
            "regime_on_pct_of_rebalances": regime_on/total_reb if total_reb else 0,
            "rebalances": total_reb, "last_regime_on": bool(on),
            "split_idx": split, "series": rets}

unfiltered=run(False)
filtered=run(True)
# Also report regime split of filtered/unfiltered by construction: filtered is flat when off, so OOS delta is the test.
# Half-sample stability for filtered
def halves(r):
    h=len(r)//2; return stats(r[:h])["sharpe_ann"], stats(r[h:])["sharpe_ann"]

# Turnover-matched control: randomly drop entire weekly blocks of unfiltered until turnover ~ filtered turnover proxy:
# reported only as exposure fraction (filtered trades regime_on fraction of weeks). Use deterministic seed, 200 draws, compare OOS Sharpe distribution.
import random
rng=random.Random(42)
# reconstruct weekly blocks of unfiltered (7d each, last may vary) from series: blocks are consecutive 7 except tail
blocks=[]
rets=unfiltered["series"]
i=0
while i < len(rets):
    blocks.append(rets[i:i+7]); i+=7
on_frac=filtered["regime_on_pct_of_rebalances"]
control_oos=[]
for trial in range(200):
    chosen=[]
    for b in blocks:
        if rng.random() < on_frac: chosen.extend(b)
    split=int(len(chosen)*0.7)
    control_oos.append(sharpe(chosen[split:]))
control_oos_sorted=sorted(control_oos)
pct = sum(1 for x in control_oos if x < filtered["OOS"]["sharpe_ann"])/len(control_oos) if control_oos else 0

result={
 "hypothesis":"cash_regime_filter_on_vol_scaled_momentum_30d",
 "timestamp_note":"see ITERATION_LOG iteration 17",
 "lookback_days":30,"top_k":2,"cost_one_way_bps":10,
 "regime_definition":"EW universe trailing 30d return >0 at rebalance (data <=t-1), else flat cash at 0%",
 "unfiltered_vol_scaled":{k:v for k,v in unfiltered.items() if k!="series"},
 "filtered_vol_scaled":{k:v for k,v in filtered.items() if k!="series"},
 "filtered_halves_sharpe": halves(filtered["series"]),
 "unfiltered_halves_sharpe": halves(unfiltered["series"]),
 "turnover_matched_control":{"on_frac":on_frac,"n_draws":200,"oos_sharpe_median":control_oos_sorted[len(control_oos_sorted)//2] if control_oos_sorted else None,
   "oos_sharpe_p05":control_oos_sorted[int(0.05*len(control_oos_sorted))] if control_oos_sorted else None,
   "filtered_oos_percentile":pct},
 "verdict_note":"judge on OOS delta vs unfiltered and vs turnover-matched control; IS-only gain = reject"
}
# verdict logic pre-registered in script
fo=filtered["OOS"]["sharpe_ann"]; uo=unfiltered["OOS"]["sharpe_ann"]
if fo>uo and fo>0 and pct>=0.95: v="PASS_CANDIDATE"
elif fo>uo: v="OOS_IMPROVES_BUT_NOT_ABOVE_TURNOVER_MATCHED_CONTROL_or_thin"
else: v="DEGRADED_NO_EDGE"
result["verdict"]=v
result["oos_delta_filtered_minus_unfiltered"]=fo-uo
(LANE/"cash_regime_vol_scaled_iter17.json").write_text(json.dumps(result,indent=2))
print(json.dumps(result,indent=2))
