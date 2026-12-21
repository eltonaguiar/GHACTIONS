
import json, math, statistics, datetime
from pathlib import Path
from statistics import NormalDist
LANE=Path(__file__).parent
data=json.loads((LANE/"daily_ohlcv.json").read_text())
syms=data["symbols"]
closes={s:[b["close"] for b in data["ohlcv"][s]] for s in syms}
dates=[b["date"] for b in data["ohlcv"][syms[0]]]
N=len(dates); COST=0.001; START=60; TARGET_ANN_VOL=0.30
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

def rsi_series(vals, period):
    # Wilder RSI, causal: out[t] uses closes[0..t] only
    out=[None]*len(vals)
    gains=[]; losses=[]
    for t in range(1,len(vals)):
        d=vals[t]-vals[t-1]
        gains.append(max(d,0.0)); losses.append(max(-d,0.0))
        if t==period:
            ag=sum(gains)/period; al=sum(losses)/period
        elif t>period:
            ag=(ag*(period-1)+gains[-1])/period; al=(al*(period-1)+losses[-1])/period
        else:
            continue
        out[t]=100.0 if al==0 else 100-100/(1+ag/al)
    return out

def vt_scale(s,t):
    # trailing 20d realized vol from returns ending t (known at close t), target 30% ann, clip [0.25,1.5]
    rets=[closes[s][i]/closes[s][i-1]-1 for i in range(t-19,t+1)]
    sd=statistics.pstdev(rets)
    if sd<=0: return 1.0
    return min(1.5,max(0.25,(TARGET_ANN_VOL/math.sqrt(365))/sd))

idxs=list(range(START,N-1))
def run(period, lo, hi):
    rsi={s:rsi_series(closes[s],period) for s in syms}
    pos={s:0 for s in syms}; prev_w={s:0.0 for s in syms}
    rets=[]; turn_tot=0.0; changes=0; side_pnl={-1:0.0,0:0.0,1:0.0}; side_days={-1:0,0:0,1:0}
    for t in idxs:
        for s in syms:
            r=rsi[s][t]
            if r is None: continue
            if pos[s]==0:
                if r<lo:
                    if pos[s]!=1: changes+=1
                    pos[s]=1
                elif r>hi:
                    if pos[s]!=-1: changes+=1
                    pos[s]=-1
            elif pos[s]==1 and r>=50:
                pos[s]=0; changes+=1
            elif pos[s]==-1 and r<=50:
                pos[s]=0; changes+=1
        w={s: pos[s]*vt_scale(s,t)/len(syms) for s in syms}
        turn=sum(abs(w[s]-prev_w[s]) for s in syms); turn_tot+=turn; prev_w=w
        r=-COST*turn; gross=0.0
        for s in syms:
            if w[s]!=0:
                c=w[s]*(closes[s][t+1]/closes[s][t]-1); gross+=c
                sg=1 if pos[s]>0 else -1
                side_pnl[sg]+=c; side_days[sg]+=1
        rets.append(r+gross)
    return rets, turn_tot/len(idxs), changes, side_pnl, side_days

configs=[(7,30,70),(14,30,70),(7,20,80),(14,20,80)]
primary=(14,30,70)
series={}; results={}; sides={}
for cfg in configs:
    r,tn,tr,sp,sdays = run(*cfg); series[cfg]=r; sides[cfg]={"pnl_by_side":{str(k):v for k,v in sp.items()},"symbol_days_by_side":{str(k):v for k,v in sdays.items()}}
    results[str(cfg)]={"turnover_per_day":tn,"position_changes":tr,"seg":seg(r)}
    print(cfg, f"IS {results[str(cfg)]['seg']['IS']['sharpe_ann']:.3f} OOS {results[str(cfg)]['seg']['OOS']['sharpe_ann']:.3f} OOSdd {results[str(cfg)]['seg']['OOS']['maxdd']:.3f} turn/day {tn:.4f} trades {tr}")

ew=[sum(closes[s][t+1]/closes[s][t]-1 for s in syms)/len(syms) for t in idxs]
is_best=max(configs, key=lambda c: seg(series[c])["IS"]["sharpe_ann"])
all_raw=[series[c] for c in configs]
all_exc=[[a-b for a,b in zip(series[c],ew)] for c in configs]
exc_p=[a-b for a,b in zip(series[primary],ew)]
exc_best=[a-b for a,b in zip(series[is_best],ew)]
# Estate N: 38 after iter24 + 4 new rsi trials = 42
dsr_out={
 "raw_primary_N42estate": dsr(all_raw, series[primary], N_override=42),
 "excessEW_primary_N42estate": dsr(all_exc, exc_p, N_override=42),
 "raw_ISbest_N42estate": dsr(all_raw, series[is_best], N_override=42),
 "excessEW_ISbest_N42estate": dsr(all_exc, exc_best, N_override=42),
 "raw_primary_N4family": dsr(all_raw, series[primary]),
}
oos=series[primary][int(len(idxs)*0.7):]; ew_oos=ew[int(len(idxs)*0.7):]
diff=[a-b for a,b in zip(oos,ew_oos)]; m=sum(diff)/len(diff); sd=statistics.pstdev(diff)
tpaired=m/(sd/math.sqrt(len(diff))) if sd>0 else 0.0
# cost sensitivity for primary at 0/20bp handled via turnover approx: report gross-ish via seg at 0 cost recompute not done; note turnover
out={"generated":datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-5))).strftime("%Y-%m-%d %H:%M:%S EST"),
"test":"rsi_mr_vt_real_harness_iter25",
"definition":"Real-data RSI mean-reversion + vol-target (rsi_mr_vt) harness, definition fixed before running (placeholder family had no published rule in lane): per-symbol Wilder RSI(period) causal; flat->long if RSI<lo, flat->short if RSI>hi, exit to flat when RSI crosses back through 50; position decided at close t earns t->t+1; vol-target scale = clip((0.30/sqrt(365))/trailing20d realized vol,0.25,1.5) using data through t only; weight=pos*scale/8; 10bp/unit turnover; START=60; 70/30 split, IS-selection then single OOS read. Grid period{7,14} x thresholds{(30,70),(20,80)}=4 trials; predeclared primary (14,30,70). DSR estate N=42 (38 through iter24 +4 new), raw and excess-vs-EW. No published rsi_mr_vt rule exists in lane files, so this is a lane-defined representative, not a reproduction of discover.py placeholder members=30.",
"price_days":N,"price_range":[dates[0],dates[-1]],
"primary_config":str(primary),"primary":seg(series[primary]),"excess_vs_EW_primary":seg(exc_p),
"EW_hold":seg(ew),"IS_best_config":str(is_best),"IS_best":seg(series[is_best]),"excess_vs_EW_ISbest":seg(exc_best),
"all_configs":{str(c):{"IS":v["seg"]["IS"]["sharpe_ann"],"OOS":v["seg"]["OOS"]["sharpe_ann"],"full":v["seg"]["full"]["sharpe_ann"],"OOS_maxdd":v["seg"]["OOS"]["maxdd"],"turnover_per_day":v["turnover_per_day"],"position_changes":v["position_changes"]} for c,v in results.items()},
"sides_primary":sides[primary],
"DSR":dsr_out,"paired_OOS_primary_minus_EW":{"mean_daily":m,"t":tpaired,"n":len(diff)}}
out["verdict"]=f"primary OOS {out['primary']['OOS']['sharpe_ann']:.3f} vs EW {out['EW_hold']['OOS']['sharpe_ann']:.3f}; IS-best {is_best} OOS {out['IS_best']['OOS']['sharpe_ann']:.3f}; DSR excess primary {dsr_out['excessEW_primary_N42estate']['DSR']:.3f} raw {dsr_out['raw_primary_N42estate']['DSR']:.3f} (N=42)"
(LANE/"rsi_mr_vt_real_iter25.json").write_text(json.dumps(out,indent=2))
print(json.dumps({"primary_IS":out["primary"]["IS"]["sharpe_ann"],"primary_OOS":out["primary"]["OOS"]["sharpe_ann"],"primary_OOSdd":out["primary"]["OOS"]["maxdd"],"EW_OOS":out["EW_hold"]["OOS"]["sharpe_ann"],"IS_best":str(is_best),"IS_best_OOS":out["IS_best"]["OOS"]["sharpe_ann"],"DSR":{k:round(v["DSR"],3) for k,v in dsr_out.items()},"paired_t_primary_vs_EW_OOS":round(tpaired,3),"sides_primary":sides[primary],"verdict":out["verdict"]},indent=2))
