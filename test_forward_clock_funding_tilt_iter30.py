
import json, math, statistics, datetime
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
    fund_daily[s]=[by.get(datetime.datetime.fromtimestamp(ms/1000, datetime.timezone.utc).strftime("%Y-%m-%d"),0.0) for ms in dates]
# funding coverage
fund_cov={s:{"first_nonzero": next((dates[i] for i,v in enumerate(fund_daily[s]) if v!=0),None), "last_nonzero": next((dates[i] for i in range(N-1,-1,-1) if fund_daily[s][i]!=0),None)} for s in syms}
def stats(r):
    if len(r)<2: return {"n":len(r),"sharpe_ann":0.0,"mean_daily":0.0,"vol_daily":0.0,"maxdd":0.0,"total_return":0.0}
    m=sum(r)/len(r); sd=statistics.pstdev(r); eq=1.0; peak=1.0; mdd=0.0
    for x in r: eq*=(1+x); peak=max(peak,eq); mdd=min(mdd, eq/peak-1)
    return {"n":len(r),"mean_daily":m,"vol_daily":sd,"sharpe_ann":(m/sd*math.sqrt(365) if sd>0 else 0.0),"total_return":eq-1,"maxdd":mdd}
START=60
rebal=list(range(START,N-7,7)); idxs=[]
for st in rebal: idxs.extend(range(st,min(st+7,N-1)))
idx_pos={t:i for i,t in enumerate(idxs)}; split=int(len(idxs)*0.7)
def run(fw=30,k=2):
    rets=[0.0]*len(idxs); prev={}; turn_tot=0.0
    for start in rebal:
        scores={s: sum(fund_daily[s][start-fw:start])/fw for s in syms}
        ranked=sorted(syms,key=lambda s:scores[s]); w={}
        for s in ranked[:k]: w[s]=0.5/k
        for s in ranked[-k:]: w[s]=-0.5/k
        turn=sum(abs(w.get(s,0)-prev.get(s,0)) for s in set(w)|set(prev)); turn_tot+=turn; prev=w
        for t in range(start,min(start+7,N-1)):
            r=-COST*turn/7.0
            for s,wt in w.items(): r+=wt*(closes[s][t+1]/closes[s][t]-1)
            rets[idx_pos[t]]=r
    return rets, turn_tot/len(rebal)
r,tn=run(); ew=[sum(closes[s][t+1]/closes[s][t]-1 for s in syms)/len(syms) for t in idxs]
seg=lambda x,idx: stats([x[i] for i in idx])
full=stats(r); is_=stats(r[:split]); oos=stats(r[split:])
ew_oos=stats(ew[split:])
# 5 chronological folds over traded days (frozen config, no selection)
folds=[]
edges=[int(len(r)*i/5) for i in range(6)]
for i in range(5):
    sl=r[edges[i]:edges[i+1]]
    folds.append({"fold":i+1,"date_range":[dates[idxs[edges[i]]], dates[idxs[edges[i+1]-1]]],"stats":stats(sl),"EW_sharpe":stats(ew[edges[i]:edges[i+1]])["sharpe_ann"]})
# recent trailing windows (paper-mark style, overlapping, descriptive only)
recent={f"last_{w}d": stats(r[-w:]) for w in (30,90,180)}
recent_dates={f"last_{w}d":[dates[idxs[-w]], dates[idxs[-1]]] for w in (30,90,180)}
# equity curve end value / peak drawdown date rough
def dsr(obs,N_override):
    # benchmark distribution from single obs only unavailable; use sr0 formula with V estimated from folds? Replicate iter23 approach: V across trial series unavailable here.
    # Use canonical approximation: V assumed from iter25 estate is not recomputed; instead compute DSR with trial-SR variance proxied by fold SR variance (conservative, documented).
    return None
# Paired t OOS primary-EW
diff=[r[i]-ew[i] for i in range(split,len(r))]
md=sum(diff)/len(diff); sdd=statistics.pstdev(diff); tstat=md/(sdd/math.sqrt(len(diff))) if sdd>0 else 0
# Bootstrap OOS mean diff
import random; random.seed(30); vals=[]
for _ in range(2000):
    samp=[random.choice(diff) for _ in diff]; vals.append(sum(samp)/len(samp)*10000)
vals.sort()
out={"generated":datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-5))).strftime("%Y-%m-%d %H:%M:%S EST"),
"test":"forward_clock_funding_tilt_iter30_datesfix","definition":"Forward-clock only: frozen primary funding_tilt fw30,k2,price-only,weekly,dollar-neutral gross1,10bp,START60, identical harness to iter22/23 'none'. NO new configs/trials (estate N stays 42 from iter25). 5 chronological folds + trailing 30/90/180d descriptive paper marks on refreshed daily_ohlcv. Signal at rebalance close earns t->t+1 within week; cost spread over week days as iter23.",
"price_days":N,"price_range":[dates[0],dates[-1]],"latest_closes":{s:closes[s][-1] for s in syms},"funding_coverage":fund_cov,
"turnover_per_rebal":tn,"full":full,"IS":is_,"OOS":oos,"EW_hold_OOS":ew_oos,"paired_OOS_primary_minus_EW":{"mean_bp_day":md*10000,"t":tstat,"n":len(diff),"bootstrap95_bp_day":[vals[50],vals[1949]],"p_le0":sum(1 for v in vals if v<=0)/len(vals)},
"folds":folds,"recent":recent,"recent_dates":recent_dates,
"comparison_iter23_none":{"IS_sharpe":0.0612116603173112,"OOS_sharpe":1.255893858954407,"OOS_mean_daily":0.0005700725231103224,"note":"iter23 on 2026-12-19 11:46 data; iter26 refresh same-day later kline revision only"}}
(LANE/"forward_clock_funding_tilt_iter30.json").write_text(json.dumps(out,indent=2))
print(f"full Sharpe {full['sharpe_ann']:.3f} IS {is_['sharpe_ann']:.3f} OOS {oos['sharpe_ann']:.3f} OOSmean {oos['mean_daily']*10000:.2f}bp maxDD {oos['maxdd']:.3f}")
print(f"EW OOS {ew_oos['sharpe_ann']:.3f} paired mean {md*10000:.2f}bp t={tstat:.3f} CI {vals[50]:.2f},{vals[1949]:.2f} p={sum(1 for v in vals if v<=0)/len(vals):.3f}")
for f in folds: print(f"fold{f['fold']} {f['date_range']} Sharpe {f['stats']['sharpe_ann']:.3f} tot {f['stats']['total_return']:.3f} EW {f['EW_sharpe']:.3f}")
for k,v in recent.items(): print(k, recent_dates[k], f"Sharpe {v['sharpe_ann']:.3f} tot {v['total_return']:.3f}")
print("turn",tn)
