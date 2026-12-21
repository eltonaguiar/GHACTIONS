
import json, math, statistics, datetime
from pathlib import Path
from collections import defaultdict
LANE=Path(__file__).parent
data=json.loads((LANE/"daily_ohlcv.json").read_text())
fund_raw=json.loads((LANE/"funding_rates_iter18.json").read_text())
syms=data["symbols"]
closes={s:[b["close"] for b in data["ohlcv"][s]] for s in syms}
dates=[b["date"] for b in data["ohlcv"][syms[0]]]
N=len(dates)
fund_daily={}
for s in syms:
    by=defaultdict(float)
    for e in fund_raw[s]:
        dt=datetime.datetime.fromtimestamp(e["fundingTime"]/1000, datetime.timezone.utc).strftime("%Y-%m-%d")
        by[dt]+=float(e["fundingRate"])
    fund_daily[s]=[by.get(dt,0.0) for dt in dates]

def backtest(fund_win=30, k=2, include_carry=True):
    rets=[]; idxs=[]
    for start in range(30,N-7,7):
        scores={s: sum(fund_daily[s][start-fund_win:start])/fund_win for s in syms}
        ranked=sorted(syms, key=lambda s: scores[s])
        longs=ranked[:k]; shorts=ranked[-k:]
        for t in range(start, min(start+7,N-1)):
            r=0.0
            for s in longs:
                pr=closes[s][t+1]/closes[s][t]-1
                r+=(pr+(-fund_daily[s][t+1] if include_carry else 0))/(2*k)
            for s in shorts:
                pr=closes[s][t+1]/closes[s][t]-1
                r+=((-pr)+(fund_daily[s][t+1] if include_carry else 0))/(2*k)
            rets.append(r); idxs.append(t)
    return rets, idxs

def ew_returns(idxs):
    return [sum(closes[s][t+1]/closes[s][t]-1 for s in syms)/len(syms) for t in idxs]

def sharpe(r):
    if len(r)<10: return 0.0
    sd=statistics.pstdev(r); m=sum(r)/len(r)
    return m/sd*math.sqrt(365) if sd>0 else 0.0
def stats(r):
    m=sum(r)/len(r); sd=statistics.pstdev(r) if len(r)>1 else 0
    skew=sum(((x-m)/sd)**3 for x in r)/len(r) if sd>0 else 0
    kurt=sum(((x-m)/sd)**4 for x in r)/len(r) if sd>0 else 0
    # maxDD on cumulative
    eq=1.0; peak=1.0; mdd=0.0
    for x in r:
        eq*=(1+x); peak=max(peak,eq); mdd=min(mdd, eq/peak-1)
    return {"n":len(r),"mean_daily":m,"vol_daily":sd,"sharpe_ann":sharpe(r),"skew":skew,"kurt":kurt,"total_return":math.prod([1+x for x in r])-1,"maxdd":mdd}

def norm_cdf(x): return 0.5*(1+math.erf(x/math.sqrt(2)))
def norm_ppf(p):
    import math as m
    a=[-3.969683028665376e+01,2.209460984245205e+02,-2.759285984469534e+02,1.383577518672690e+02,-3.066479806614716e+01,2.506628277459239e+00]
    b=[-5.447609879822406e+01,1.615858368580409e+02,-1.556989798598866e+02,6.680131188771972e+01,-1.328068155288572e+01]
    c=[-7.784894002430293e-03,-3.223964580411365e-01,-2.400758277161838e+00,-2.549732539343734e+00,4.374664141464968e+00,2.938163982698783e+00]
    d=[7.784695709041462e-03,3.224671290700398e-01,2.445134137142996e+00,3.754408661907416e+00]
    plow=0.02425; phigh=1-plow
    if p<plow:
        q=m.sqrt(-2*m.log(p)); return (((((c[0]*q+c[1])*q+c[2])*q+c[3])*q+c[4])*q+c[5])/((((d[0]*q+d[1])*q+d[2])*q+d[3])*q+1)
    if p>phigh:
        q=m.sqrt(-2*m.log(1-p)); return -(((((c[0]*q+c[1])*q+c[2])*q+c[3])*q+c[4])*q+c[5])/((((d[0]*q+d[1])*q+d[2])*q+d[3])*q+1)
    q=p-0.5; r=q*q
    return (((((a[0]*r+a[1])*r+a[2])*r+a[3])*r+a[4])*r+a[5])*q/(((((b[0]*r+b[1])*r+b[2])*r+b[3])*r+b[4])*r+1)

def dsr_for(series_list, obs):
    # series_list: list of daily return series (same length); obs series
    trial_daily=[]
    for r in series_list:
        sd=statistics.pstdev(r); m=sum(r)/len(r)
        trial_daily.append(m/sd if sd>0 else 0)
    V=sum((x-sum(trial_daily)/len(trial_daily))**2 for x in trial_daily)/max(len(trial_daily)-1,1)
    Ntr=len(trial_daily); T=len(obs); e=0.5772156649
    sr0=math.sqrt(V)*((1-norm_ppf(1/Ntr))*e + norm_ppf(1-1/Ntr)*math.sqrt(1-e**2)) if V>0 else 0.0
    sd=statistics.pstdev(obs); m=sum(obs)/len(obs); sr=m/sd if sd>0 else 0
    skew=sum(((x-m)/sd)**3 for x in obs)/len(obs) if sd>0 else 0
    kurt=sum(((x-m)/sd)**4 for x in obs)/len(obs) if sd>0 else 0
    denom=math.sqrt(1-skew*sr+((kurt-1)/4)*sr**2) if sr!=0 else 1
    # guard denom
    if denom<=0 or math.isnan(denom): denom=1.0
    dsr=norm_cdf((sr-sr0)*math.sqrt(T-1)/denom)
    return {"N_trials":Ntr,"T":T,"sr_daily_obs":sr,"sr0_daily":sr0,"V_daily_var":V,"skew":skew,"kurt":kurt,"DSR":dsr,"verdict":"PROVEN" if dsr>0.95 else "NOT_PROVEN"}

configs=[(fw,k,carry) for fw in (7,30) for k in (1,2,3) for carry in (True,False)]
series={}; idx_ref=None; results={}
for cfg in configs:
    r,idx=backtest(*cfg); series[cfg]=r
    if idx_ref is None: idx_ref=idx
    assert idx==idx_ref
    split=int(len(r)*0.7)
    results[str(cfg)]={"full":stats(r),"IS":stats(r[:split]),"OOS":stats(r[split:])}
ew=ew_returns(idx_ref); split=int(len(ew)*0.7)
ew_stats={"full":stats(ew),"IS":stats(ew[:split]),"OOS":stats(ew[split:])}

# Primary decomposition
r_carry=series[(30,2,True)]; r_price=series[(30,2,False)]
carry_only=[a-b for a,b in zip(r_carry,r_price)]
def seg(r): 
    s=int(len(r)*0.7); return {"full":stats(r),"IS":stats(r[:s]),"OOS":stats(r[s:])}
primary={"with_carry":seg(r_carry),"price_only":seg(r_price),"carry_only_component":seg(carry_only)}
# Excess vs EW: primary with carry and price-only minus EW (daily aligned)
exc_carry=[a-b for a,b in zip(r_carry,ew)]
exc_price=[a-b for a,b in zip(r_price,ew)]
primary["excess_vs_EW_with_carry"]=seg(exc_carry)
primary["excess_vs_EW_price_only"]=seg(exc_price)
primary["EW_hold"]=ew_stats

# DSR raw and excess for primary both variants, trials=12 configs respective variant
all_series=[series[c] for c in configs]
all_exc=[[a-b for a,b in zip(series[c],ew)] for c in configs]
dsr={
 "raw_with_carry_primary30_2": dsr_for(all_series, r_carry),
 "raw_price_only_primary30_2": dsr_for(all_series, r_price),
 "excess_vs_EW_with_carry_primary30_2": dsr_for(all_exc, exc_carry),
 "excess_vs_EW_price_only_primary30_2": dsr_for(all_exc, exc_price),
 "carry_only_component": dsr_for([[a-b for a,b in zip(series[c], series[(c[0],c[1],False)])] for c in configs if c[2]], carry_only),
}
out={
 "generated": datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-5))).strftime("%Y-%m-%d %H:%M:%S EST"),
 "test":"funding_tilt_price_only_vs_carry_iter18",
 "definition":"weekly rebalance, 30d trailing mean daily funding (primary), long lowest-funding top2 / short highest top2, dollar-neutral. Price-only excludes funding PnL; with-carry adds long-pays/short-receives. No trading costs (matches iter16 isolation). Excess = daily strat minus EW 8-symbol hold on same days. DSR Bailey-Lopez de Prado, N=12 trials, SR0 from cross-trial daily-Sharpe variance.",
 "primary_config":{"fund_win_days":30,"top_k":2},
 "primary":primary,
 "DSR":dsr,
 "all_configs":results,
 "best_OOS_raw": max(results.items(), key=lambda kv: kv[1]["OOS"]["sharpe_ann"]),
 "carry_share_OOS_mean": (primary["carry_only_component"]["OOS"]["mean_daily"]/primary["with_carry"]["OOS"]["mean_daily"] if primary["with_carry"]["OOS"]["mean_daily"]!=0 else None),
}
(LANE/"funding_tilt_carry_isolation_iter18.json").write_text(json.dumps(out,indent=1))
print(json.dumps({"primary_OOS":{k:{kk:vv["sharpe_ann"] for kk,vv in v.items()} if isinstance(v,dict) and "sharpe_ann" in v else {kk:vv["sharpe_ann"] for kk,vv in v.items()} for k,v in primary.items()}, "DSR":{k:(round(v["DSR"],4), round(v["sr_daily_obs"],4), round(v["sr0_daily"],4)) for k,v in dsr.items()}, "best_OOS_raw":out["best_OOS_raw"][0]}, indent=1))
print("carry_share_OOS_mean", out["carry_share_OOS_mean"])
