
import json, math, statistics, datetime
from pathlib import Path
from statistics import NormalDist
LANE=Path(__file__).parent
data=json.loads((LANE/"daily_ohlcv.json").read_text())
syms=data["symbols"]
closes={s:[b["close"] for b in data["ohlcv"][s]] for s in syms}
highs={s:[b["high"] for b in data["ohlcv"][s]] for s in syms}
lows={s:[b["low"] for b in data["ohlcv"][s]] for s in syms}
dates=[b["date"] for b in data["ohlcv"][syms[0]]]
N=len(dates); COST=0.001
_nd=NormalDist()
def stats(r):
    if len(r)<2: return {"n":len(r),"sharpe_ann":0.0,"mean_daily":0.0,"vol_daily":0.0,"maxdd":0.0,"total_return":0.0}
    m=sum(r)/len(r); sd=statistics.pstdev(r)
    eq=1.0; peak=1.0; mdd=0.0
    for x in r: eq*=(1+x); peak=max(peak,eq); mdd=min(mdd, eq/peak-1)
    return {"n":len(r),"mean_daily":m,"vol_daily":sd,"sharpe_ann":(m/sd*math.sqrt(365) if sd>0 else 0.0),"total_return":eq-1,"maxdd":mdd}
def seg(r):
    s=int(len(r)*0.7); return {"full":stats(r),"IS":stats(r[:s]),"OOS":stats(r[s:])}
def dsr(trial_series, obs, N_override=None):
    td=[]
    for r in trial_series:
        sd=statistics.pstdev(r); td.append(sum(r)/len(r)/sd if sd>0 else 0.0)
    Ntr=N_override or len(td); V=sum((x-sum(td)/len(td))**2 for x in td)/max(len(td)-1,1); T=len(obs); e=0.5772156649
    sr0=math.sqrt(V)*((1-_nd.inv_cdf(1/Ntr))*e + _nd.inv_cdf(1-1/Ntr)*math.sqrt(1-e**2)) if V>0 else 0.0
    sd=statistics.pstdev(obs); m=sum(obs)/len(obs); sr=m/sd if sd>0 else 0.0
    skew=sum(((x-m)/sd)**3 for x in obs)/len(obs) if sd>0 else 0.0; kurt=sum(((x-m)/sd)**4 for x in obs)/len(obs) if sd>0 else 0.0
    denom=math.sqrt(1-skew*sr+((kurt-1)/4)*sr**2) if sr!=0 else 1.0
    if denom<=0 or math.isnan(denom): denom=1.0
    val=0.5*(1+math.erf(((sr-sr0)*math.sqrt(T-1)/denom)/math.sqrt(2)))
    return {"N_trials":Ntr,"T":T,"sr_daily_obs":sr,"sr0_daily":sr0,"DSR":val,"verdict":"PROVEN" if val>0.95 else "NOT_PROVEN"}

START=60
idxs=list(range(START,N-1))

def run(entry, exitw):
    # per-symbol position state 0/+1/-1, decided from close/high/low up to day t, earns t->t+1
    pos={s:0 for s in syms}
    prev_w={s:0.0 for s in syms}
    rets=[]; turn_tot=0.0; trades=0
    for t in idxs:
        # update positions using today's data for NEXT bar (computed at close t)
        for s in syms:
            if t>=entry:
                prior_high=max(highs[s][t-entry:t])  # strictly prior, excludes t
                prior_low=min(lows[s][t-entry:t])
                if closes[s][t] > prior_high:
                    if pos[s]!=1: trades+=1
                    pos[s]=1
                elif closes[s][t] < prior_low:
                    if pos[s]!=-1: trades+=1
                    pos[s]=-1
                elif t>=exitw:
                    eh=max(highs[s][t-exitw:t]); el=min(lows[s][t-exitw:t])
                    # exit intra-channel extremes: close below exit low if long, above exit high if short
                    if pos[s]==1 and closes[s][t] < el:
                        pos[s]=0; trades+=1
                    elif pos[s]==-1 and closes[s][t] > eh:
                        pos[s]=0; trades+=1
        w={s: pos[s]/len(syms) for s in syms}
        turn=sum(abs(w[s]-prev_w[s]) for s in syms); turn_tot+=turn; prev_w=w
        r=-COST*turn
        active=0
        for s in syms:
            if w[s]!=0:
                active+=1
                r += w[s]*(closes[s][t+1]/closes[s][t]-1)
        rets.append(r)
    return rets, turn_tot/len(idxs), trades

configs=[(e,x) for e in (10,20,55) for x in (5,10,20)]
series={}; results={}
for cfg in configs:
    r,tn,tr = run(*cfg); series[cfg]=r
    results[str(cfg)]={"turnover_per_day":tn,"position_changes":tr,"seg":seg(r)}
    print(cfg, f"IS {results[str(cfg)]['seg']['IS']['sharpe_ann']:.3f} OOS {results[str(cfg)]['seg']['OOS']['sharpe_ann']:.3f} OOSdd {results[str(cfg)]['seg']['OOS']['maxdd']:.3f} turn/day {tn:.4f}")

primary=(20,10)
ew=[sum(closes[s][t+1]/closes[s][t]-1 for s in syms)/len(syms) for t in idxs]
is_best=max(configs, key=lambda c: seg(series[c])["IS"]["sharpe_ann"])
all_raw=[series[c] for c in configs]
all_exc=[[a-b for a,b in zip(series[c],ew)] for c in configs]
exc_p=[a-b for a,b in zip(series[primary],ew)]
exc_best=[a-b for a,b in zip(series[is_best],ew)]
# Estate N: 29 after iter23 + 9 new donchian trials = 38
dsr_out={
 "raw_primary_20_10_N38estate": dsr(all_raw, series[primary], N_override=38),
 "excessEW_primary_N38estate": dsr(all_exc, exc_p, N_override=38),
 "raw_ISbest_N38estate": dsr(all_raw, series[is_best], N_override=38),
 "excessEW_ISbest_N38estate": dsr(all_exc, exc_best, N_override=38),
 "raw_primary_N9family": dsr(all_raw, series[primary]),
}
# paired OOS diff primary vs EW
oos=series[primary][int(len(idxs)*0.7):]; ew_oos=ew[int(len(idxs)*0.7):]
diff=[a-b for a,b in zip(oos,ew_oos)]
m=sum(diff)/len(diff); sd=statistics.pstdev(diff)
tpaired=m/(sd/math.sqrt(len(diff))) if sd>0 else 0.0
out={"generated":datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-5))).strftime("%Y-%m-%d %H:%M:%S EST"),
"test":"donchian_real_harness_iter24",
"definition":"Real-data Donchian (first non-placeholder family harness): per-symbol state long/short/flat, entry on close beyond prior entry-window high/low (strictly prior bars, no lookahead), exit on close beyond opposite exit-window extreme; position decided at close t earns t->t+1 return; weight = position/8 per symbol; 10bp per unit turnover charged on weight change at decision day; START=60, daily, 70/30 chronological split, IS-selection then single OOS read. Grid entry{10,20,55} x exit{5,10,20}=9 trials; predeclared primary (20,10). DSR estate N=38 (29 prior through iter23 + 9 new), raw and excess-vs-EW-hold.",
"price_days":N,"price_range":[dates[0],dates[-1]],
"primary_config":str(primary),"primary":seg(series[primary]),"excess_vs_EW_primary":seg(exc_p),
"EW_hold":seg(ew),"IS_best_config":str(is_best),"IS_best":seg(series[is_best]),"excess_vs_EW_ISbest":seg(exc_best),
"all_configs":{str(c):{"IS":v["seg"]["IS"]["sharpe_ann"],"OOS":v["seg"]["OOS"]["sharpe_ann"],"full":v["seg"]["full"]["sharpe_ann"],"OOS_maxdd":v["seg"]["OOS"]["maxdd"],"turnover_per_day":v["turnover_per_day"],"position_changes":v["position_changes"]} for c,v in results.items()},
"DSR":dsr_out,"paired_OOS_primary_minus_EW":{"mean_daily":m,"t":tpaired,"n":len(diff)}}
out["verdict"]=f"primary OOS {out['primary']['OOS']['sharpe_ann']:.3f} vs EW {out['EW_hold']['OOS']['sharpe_ann']:.3f}; IS-best {is_best} OOS {out['IS_best']['OOS']['sharpe_ann']:.3f}; DSR excess primary {dsr_out['excessEW_primary_N38estate']['DSR']:.3f} raw {dsr_out['raw_primary_20_10_N38estate']['DSR']:.3f} (N=38)"
(LANE/"donchian_real_iter24.json").write_text(json.dumps(out,indent=2))
print(json.dumps({"primary_IS":out["primary"]["IS"]["sharpe_ann"],"primary_OOS":out["primary"]["OOS"]["sharpe_ann"],"primary_OOSdd":out["primary"]["OOS"]["maxdd"],"EW_OOS":out["EW_hold"]["OOS"]["sharpe_ann"],"IS_best":str(is_best),"IS_best_OOS":out["IS_best"]["OOS"]["sharpe_ann"],"DSR":{k:round(v["DSR"],3) for k,v in dsr_out.items()},"paired_t_primary_vs_EW_OOS":round(tpaired,3),"verdict":out["verdict"]},indent=2))
