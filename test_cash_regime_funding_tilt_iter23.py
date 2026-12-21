
import json, math, statistics, datetime, random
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
# BTC vol30 series
btc=closes["BTCUSDT"]
vol30=[]
for t in range(N):
    if t>=30:
        r=[btc[i]/btc[i-1]-1 for i in range(t-29,t+1)]
        vol30.append(statistics.pstdev(r))
    else: vol30.append(0.0)
def regime_on(name,t):
    if name=="none": return True
    if name=="btc_trend200":
        if t<200: return True
        return btc[t] > sum(btc[t-200:t])/200
    if name=="btc_mom20":
        if t<20: return True
        return btc[t]/btc[t-20]-1 > 0
    if name=="ew_mom20":
        if t<20: return True
        return sum(closes[s][t]/closes[s][t-20]-1 for s in syms)/len(syms) > 0
    if name=="btc_vol_low":
        if t<280: return True
        hist=sorted(vol30[t-250:t]); med=hist[len(hist)//2]
        return vol30[t] < med
    if name=="btc_trend200_and_vol_low":
        return regime_on("btc_trend200",t) and regime_on("btc_vol_low",t)
    raise ValueError(name)

def stats(r):
    if len(r)<2: return {"n":len(r),"sharpe_ann":0.0,"mean_daily":0.0,"vol_daily":0.0,"maxdd":0.0,"total_return":0.0}
    m=sum(r)/len(r); sd=statistics.pstdev(r)
    eq=1.0; peak=1.0; mdd=0.0
    for x in r: eq*=(1+x); peak=max(peak,eq); mdd=min(mdd, eq/peak-1)
    return {"n":len(r),"mean_daily":m,"vol_daily":sd,"sharpe_ann":(m/sd*math.sqrt(365) if sd>0 else 0.0),"total_return":eq-1,"maxdd":mdd}
def seg(r):
    s=int(len(r)*0.7); return {"full":stats(r),"IS":stats(r[:s]),"OOS":stats(r[s:])}

START=60
rebal=list(range(START,N-7,7))
idxs=[]
for st in rebal: idxs.extend(range(st,min(st+7,N-1)))
idx_pos={t:i for i,t in enumerate(idxs)}
split=int(len(idxs)*0.7)

def run(regime,fw=30,k=2):
    rets=[0.0]*len(idxs); prev={}; turn_tot=0.0; on_is=on_oos=n_is=n_oos=0
    for start in rebal:
        on=regime_on(regime,start)
        # count by segment (rebal start position)
        pos=idx_pos[start]
        if pos<split: n_is+=1; on_is+=on
        else: n_oos+=1; on_oos+=on
        w={}
        if on:
            scores={s: sum(fund_daily[s][start-fw:start])/fw for s in syms}
            ranked=sorted(syms,key=lambda s:scores[s])
            for s in ranked[:k]: w[s]=0.5/k
            for s in ranked[-k:]: w[s]=-0.5/k
        turn=sum(abs(w.get(s,0)-prev.get(s,0)) for s in set(w)|set(prev)); turn_tot+=turn; prev=w
        for t in range(start,min(start+7,N-1)):
            r=-COST*turn/7.0
            for s,wt in w.items():
                r += wt*(closes[s][t+1]/closes[s][t]-1)
            rets[idx_pos[t]]=r
    return rets, turn_tot/len(rebal), {"IS_on_frac":on_is/max(n_is,1),"OOS_on_frac":on_oos/max(n_oos,1)}

regimes=["none","btc_trend200","btc_mom20","ew_mom20","btc_vol_low","btc_trend200_and_vol_low"]
series={}; results={}
for reg in regimes:
    r,tn,on=run(reg); series[reg]=r
    results[reg]={"turnover_per_rebal":tn,"regime_on":on,"seg":seg(r)}
    # conditional on primary
base=series["none"]
# conditional primary by trend200 regime at day level
cond={}
for reg in regimes[1:]:
    on_r=[]; off_r=[]
    for start in rebal:
        on=regime_on(reg,start)
        for t in range(start,min(start+7,N-1)):
            (on_r if on else off_r).append(base[idx_pos[t]])
    cond[reg]={"on":stats(on_r),"off":stats(off_r)}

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

ew=[sum(closes[s][t+1]/closes[s][t]-1 for s in syms)/len(syms) for t in idxs]
all_raw=[series[r] for r in regimes]
all_exc=[[a-b for a,b in zip(series[r],ew)] for r in regimes]
dsr_out={}
for reg in regimes:
    dsr_out[reg]={"raw_Nestate29":dsr(all_raw,series[reg],N_override=29),"excessEW_Nestate29":dsr([[a-b for a,b in zip(x,ew)] for x in all_raw],[a-b for a,b in zip(series[reg],ew)],N_override=29)}

# bootstrap OOS diff filtered - none (paired daily, block? simple iid resample)
random.seed(23)
boot={}
for reg in regimes[1:]:
    diffs=[series[reg][i]-base[i] for i in range(split,len(idxs))]
    vals=[]
    for _ in range(2000):
        samp=[random.choice(diffs) for _ in diffs]
        vals.append(sum(samp)/len(samp)*10000)  # bp/day
    vals.sort()
    boot[reg]={"mean_diff_bp_day":sum(diffs)/len(diffs)*10000,"CI95_bp_day":[vals[50],vals[1949]],"p_le0":sum(1 for v in vals if v<=0)/len(vals)}

out={"generated":datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-5))).strftime("%Y-%m-%d %H:%M:%S EST"),
"test":"cash_regime_funding_tilt_iter23",
"definition":"Primary funding_tilt (fw30,k2,price-only,eq,weekly,dollar-neutral gross1,10bp,START60) identical harness to iter22; regimes evaluated at rebalance using only data <=start: btc_trend200 (BTC>SMA200 prior), btc_mom20, ew_mom20, btc_vol_low (BTC vol30 < trailing250d median vol30), and trend+vol. Off => cash flat that week (turnover charged on entry/exit). 6 variants tested; DSR N=29 estate sensitivity (24 pooled iter22 +5 new).",
"price_days":N,"price_range":[dates[0],dates[-1]],"results":results,"conditional_unfiltered_by_regime":cond,"EW_hold":seg(ew),"DSR_N29":dsr_out,"bootstrap_OOS_diff_vs_none":boot}
(LANE/"cash_regime_funding_tilt_iter23.json").write_text(json.dumps(out,indent=2))
for reg in regimes:
    s=results[reg]["seg"]
    print(reg, f"IS {s['IS']['sharpe_ann']:.3f} OOS {s['OOS']['sharpe_ann']:.3f} OOSmaxDD {s['OOS']['maxdd']:.3f} turn {results[reg]['turnover_per_rebal']:.3f} onOOS {results[reg]['regime_on']['OOS_on_frac']:.2f} DSRraw {dsr_out[reg]['raw_Nestate29']['DSR']:.3f} DSReXC {dsr_out[reg]['excessEW_Nestate29']['DSR']:.3f}", boot.get(reg,""))
print("EW OOS", out["EW_hold"]["OOS"]["sharpe_ann"])
print("cond trend200 on/off OOS-era full", cond["btc_trend200"])
