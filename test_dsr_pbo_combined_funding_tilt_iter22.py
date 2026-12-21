
import json, math, itertools, statistics, datetime
from pathlib import Path
from collections import defaultdict
from statistics import NormalDist
LANE=Path(__file__).parent
data=json.loads((LANE/"daily_ohlcv.json").read_text())
fund_raw=json.loads((LANE/"funding_rates_iter16.json").read_text())
syms=data["symbols"]
closes={s:[b["close"] for b in data["ohlcv"][s]] for s in syms}
dates=[b["date"] for b in data["ohlcv"][syms[0]]]
N=len(dates); COST=0.001
_nd=NormalDist()
fund_daily={}
for s in syms:
    by=defaultdict(float)
    for e in fund_raw[s]:
        dt=datetime.datetime.fromtimestamp(e["fundingTime"]/1000, datetime.timezone.utc).strftime("%Y-%m-%d")
        by[dt]+=float(e["fundingRate"])
    fund_daily[s]=[by.get(dt,0.0) for dt in dates]
# coverage check
cov={s: sum(1 for x in fund_daily[s] if x!=0.0) for s in syms}
print("funding nonzero days", cov, "price days", N, dates[0], dates[-1])

def stats(r):
    if len(r)<2: return {"n":len(r),"sharpe_ann":0.0,"mean_daily":0.0,"vol_daily":0.0,"maxdd":0.0,"total_return":0.0}
    m=sum(r)/len(r); sd=statistics.pstdev(r)
    eq=1.0; peak=1.0; mdd=0.0
    for x in r: eq*=(1+x); peak=max(peak,eq); mdd=min(mdd, eq/peak-1)
    return {"n":len(r),"mean_daily":m,"vol_daily":sd,"sharpe_ann":(m/sd*math.sqrt(365) if sd>0 else 0.0),"total_return":eq-1,"maxdd":mdd}
def seg(r):
    s=int(len(r)*0.7); return {"full":stats(r),"IS":stats(r[:s]),"OOS":stats(r[s:])}
def tvol(s,t,vw):
    rets=[closes[s][i]/closes[s][i-1]-1 for i in range(t-vw,t)]
    sd=statistics.pstdev(rets) if len(rets)>1 else 0.0
    return sd if sd>0 else 1e-9

START=60
rebal=list(range(START,N-7,7))
idxs=[]
for st in rebal: idxs.extend(range(st,min(st+7,N-1)))
idx_pos={t:i for i,t in enumerate(idxs)}

def run(fw,k,carry,vol_win):
    rets=[0.0]*len(idxs); prev={}; turn_tot=0.0
    for start in rebal:
        scores={s: sum(fund_daily[s][start-fw:start])/fw for s in syms}
        ranked=sorted(syms,key=lambda s:scores[s])
        longs=ranked[:k]; shorts=ranked[-k:]
        w={}
        if vol_win is None:
            for s in longs: w[s]=0.5/k
            for s in shorts: w[s]=-0.5/k
        else:
            wl={s:1.0/tvol(s,start,vol_win) for s in longs}; sl=sum(wl.values())
            ws={s:1.0/tvol(s,start,vol_win) for s in shorts}; ss=sum(ws.values())
            for s in longs: w[s]=0.5*wl[s]/sl
            for s in shorts: w[s]=-0.5*ws[s]/ss
        turn=sum(abs(w.get(s,0)-prev.get(s,0)) for s in set(w)|set(prev)); turn_tot+=turn; prev=w
        for t in range(start,min(start+7,N-1)):
            r=-COST*turn/7.0
            for s,wt in w.items():
                pr=closes[s][t+1]/closes[s][t]-1
                c = (-wt*fund_daily[s][t+1]) if (carry and wt>0) else (( -wt*fund_daily[s][t+1]) if carry else 0.0)
                # long: pnl wt*(pr - fund); short wt<0: wt*(pr - fund) = -|wt|*pr + |wt|*fund correct
                r += wt*pr + (wt*(-fund_daily[s][t+1]) if carry else 0.0)
            rets[idx_pos[t]]=r
    return rets, turn_tot/len(rebal)

ew=[sum(closes[s][t+1]/closes[s][t]-1 for s in syms)/len(syms) for t in idxs]

def dsr(trial_series, obs, N_override=None):
    td=[]
    for r in trial_series:
        sd=statistics.pstdev(r); td.append(sum(r)/len(r)/sd if sd>0 else 0.0)
    Ntr=N_override or len(td)
    V=sum((x-sum(td)/len(td))**2 for x in td)/max(len(td)-1,1)
    T=len(obs); e=0.5772156649
    sr0=math.sqrt(V)*((1-_nd.inv_cdf(1/Ntr))*e + _nd.inv_cdf(1-1/Ntr)*math.sqrt(1-e**2)) if V>0 else 0.0
    sd=statistics.pstdev(obs); m=sum(obs)/len(obs); sr=m/sd if sd>0 else 0.0
    skew=sum(((x-m)/sd)**3 for x in obs)/len(obs) if sd>0 else 0.0
    kurt=sum(((x-m)/sd)**4 for x in obs)/len(obs) if sd>0 else 0.0
    denom=math.sqrt(1-skew*sr+((kurt-1)/4)*sr**2) if sr!=0 else 1.0
    if denom<=0 or math.isnan(denom): denom=1.0
    val=0.5*(1+math.erf(((sr-sr0)*math.sqrt(T-1)/denom)/math.sqrt(2)))
    return {"N_trials":Ntr,"T":T,"sr_daily_obs":sr,"sr0_daily":sr0,"V_daily_var":V,"skew":skew,"kurt":kurt,"DSR":val,"verdict":"PROVEN" if val>0.95 else "NOT_PROVEN"}

configs=[]
for fw in (7,30):
    for k in (1,2,3):
        for carry in (False,True):
            for vw in (None,30):
                configs.append((fw,k,carry,vw))
series={}; results={}
for cfg in configs:
    r,tn=run(*cfg); series[cfg]=r
    results[str(cfg)]={"turnover_per_rebal":tn,"seg":seg(r)}

primary=(30,2,False,None)
primary_carry=(30,2,True,None)
exc={c:[a-b for a,b in zip(series[c],ew)] for c in configs}
all_raw=[series[c] for c in configs]; all_exc=[exc[c] for c in configs]
dsr_out={
 "raw_primary_priceonly_N24": dsr(all_raw, series[primary]),
 "raw_primary_carry_N24": dsr(all_raw, series[primary_carry]),
 "excessEW_primary_priceonly_N24": dsr(all_exc, exc[primary]),
 "excessEW_primary_carry_N24": dsr(all_exc, exc[primary_carry]),
 "raw_primary_priceonly_N60_sensitivity": dsr(all_raw, series[primary], N_override=60),
 "excessEW_primary_priceonly_N60_sensitivity": dsr(all_exc, exc[primary], N_override=60),
 "raw_best_IS_N24": dsr(all_raw, series[max(configs,key=lambda c: seg(series[c])["IS"]["sharpe_ann"])]),
}

# PBO CSCV S=16 on raw daily Sharpe (annualisation cancels)
S=16; n=len(idxs); blocks=[list(range(b*n//S,(b+1)*n//S)) for b in range(S)]
combos=list(itertools.combinations(range(S),S//2))
def sharpe(r):
    if len(r)<2: return 0.0
    sd=statistics.pstdev(r); return (sum(r)/len(r)/sd if sd>0 else 0.0)
lambdas=[]; is_best_oos_rank=[]
for comb in combos:
    is_idx=[i for b in comb for i in blocks[b]]; oos_idx=[i for b in range(S) if b not in comb for i in blocks[b]]
    is_sc=[sharpe([series[c][i] for i in is_idx]) for c in configs]
    oos_sc=[sharpe([series[c][i] for i in oos_idx]) for c in configs]
    best=max(range(len(configs)),key=lambda i:is_sc[i])
    sorted_oos=sorted(oos_sc,reverse=True); rank=sorted_oos.index(oos_sc[best])+1
    omega=rank/(len(configs)+1); omega=min(max(omega,0.001),0.999)
    lambdas.append(math.log(omega/(1-omega)))
pbo=sum(1 for x in lambdas if x<0)/len(lambdas)

# IS-best config OOS read (single look after IS selection)
is_best=max(configs,key=lambda c: seg(series[c])["IS"]["sharpe_ann"])
oos_best=max(configs,key=lambda c: seg(series[c])["OOS"]["sharpe_ann"])
out={
 "generated": datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-5))).strftime("%Y-%m-%d %H:%M:%S EST"),
 "test":"dsr_pbo_combined_funding_tilt_iter22",
 "definition":"Pooled funding_tilt grid in ONE harness (weekly, trailing-funding rank long low/short high, dollar-neutral gross1, 10bp/unit turnover, start60, aligned idx days). Grid fw{7,30} x k{1,2,3} x carry{F,T} x vol{None,30} = 24 trials (iter16 12 + iter20 vol variants pooled honestly; overlapping re-tests in iters18/20 are not double-counted as new configs). Primary=(30,2,price-only,eq). DSR Bailey-Lopez de Prado raw and excess-vs-EW, N=24 plus N=60 estate sensitivity. PBO CSCV S=16, 12870 combos, on raw Sharpe.",
 "funding_coverage_nonzero_days":cov,"price_days":N,"price_range":[dates[0],dates[-1]],
 "primary":seg(series[primary]),"primary_carry":seg(series[primary_carry]),
 "excess_vs_EW_primary":seg(exc[primary]),"excess_vs_EW_primary_carry":seg(exc[primary_carry]),
 "EW_hold":seg(ew),
 "IS_best_config":str(is_best),"IS_best":seg(series[is_best]),
 "OOS_best_config_OOSpicked_not_verdict":str(oos_best),"OOS_best":seg(series[oos_best]),
 "all_configs":{str(c):{"IS":v["seg"]["IS"]["sharpe_ann"],"OOS":v["seg"]["OOS"]["sharpe_ann"],"full":v["seg"]["full"]["sharpe_ann"],"turnover":v["turnover_per_rebal"]} for c,v in results.items()},
 "DSR":dsr_out,
 "PBO_CSCV":{"S_blocks":S,"combos":len(combos),"PBO":pbo,"median_logit_omega":statistics.median(lambdas),"verdict":"OVERFIT_RISK" if pbo>0.5 else "OK"},
 "n_configs":len(configs),
}
out["verdict"]=f"PBO {pbo:.3f}; DSR excess primary {dsr_out['excessEW_primary_priceonly_N24']['DSR']:.3f} (N24), {dsr_out['raw_primary_priceonly_N24']['DSR']:.3f} raw — NOT_PROVEN if <0.95"
(LANE/"dsr_pbo_combined_funding_tilt_iter22.json").write_text(json.dumps(out,indent=2))
print(json.dumps({"primary_IS":out["primary"]["IS"]["sharpe_ann"],"primary_OOS":out["primary"]["OOS"]["sharpe_ann"],"primary_maxdd_OOS":out["primary"]["OOS"]["maxdd"],
"carry_OOS":out["primary_carry"]["OOS"]["sharpe_ann"],"exc_OOS":out["excess_vs_EW_primary"]["OOS"]["sharpe_ann"],"EW_OOS":out["EW_hold"]["OOS"]["sharpe_ann"],
"IS_best":out["IS_best_config"],"IS_best_OOS":out["IS_best"]["OOS"]["sharpe_ann"],"OOS_best_picked":out["OOS_best_config_OOSpicked_not_verdict"],"OOS_best_val":out["OOS_best"]["OOS"]["sharpe_ann"],
"DSR":{k:round(v["DSR"],3) for k,v in dsr_out.items()},"PBO":round(pbo,3),"verdict":out["verdict"]},indent=2))
