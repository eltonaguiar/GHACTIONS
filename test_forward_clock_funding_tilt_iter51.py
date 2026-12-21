import json, math, statistics, datetime, random
from pathlib import Path
from collections import defaultdict
LANE=Path("C:/Users/zerou/diag/strategy_lane")
EST=datetime.timezone(datetime.timedelta(hours=-5))
data=json.loads((LANE/"daily_ohlcv.json").read_text())
fund_raw=json.loads((LANE/"funding_rates_iter16.json").read_text())
syms=list(data.keys())
closes={s:[float(b[4]) for b in data[s]] for s in syms}
import datetime as _dt
dates=[_dt.datetime.fromtimestamp(b[0]/1000, _dt.timezone.utc).strftime("%Y-%m-%d") for b in data[syms[0]]]
N=len(dates); COST=0.001
fund_daily={}
for s in syms:
    by=defaultdict(float)
    for e in fund_raw[s]:
        dt=datetime.datetime.fromtimestamp(e["fundingTime"]/1000, datetime.timezone.utc).strftime("%Y-%m-%d")
        by[dt]+=float(e["fundingRate"])
    fund_daily[s]=[by.get(d,0.0) for d in dates]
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
            rr=-COST*turn/7.0
            for s,wt in w.items(): rr+=wt*(closes[s][t+1]/closes[s][t]-1)
            rets[idx_pos[t]]=rr
    return rets, turn_tot/len(rebal)
rets,tn=run(); ew=[sum(closes[s][t+1]/closes[s][t]-1 for s in syms)/len(syms) for t in idxs]
full=stats(rets); is_=stats(rets[:split]); oos=stats(rets[split:])
ew_oos=stats(ew[split:])
folds=[]; edges=[int(len(rets)*i/5) for i in range(6)]
for i in range(5):
    sl=rets[edges[i]:edges[i+1]]
    folds.append({"fold":i+1,"date_range":[dates[idxs[edges[i]]], dates[idxs[edges[i+1]-1]]],"stats":stats(sl),"EW_sharpe":stats(ew[edges[i]:edges[i+1]])["sharpe_ann"]})
recent={f"last_{w}d": stats(rets[-w:]) for w in (30,90,180)}
recent_dates={f"last_{w}d":[dates[idxs[-w]], dates[idxs[-1]]] for w in (30,90,180)}
diff=[rets[i]-ew[i] for i in range(split,len(rets))]
md=sum(diff)/len(diff); sdd=statistics.pstdev(diff); tstat=md/(sdd/math.sqrt(len(diff))) if sdd>0 else 0
random.seed(30); vals=[]
for _ in range(2000):
    samp=[random.choice(diff) for _ in diff]; vals.append(sum(samp)/len(samp)*10000)
vals.sort()
out={"generated":datetime.datetime.now(EST).strftime("%Y-%m-%d %H:%M:%S EST"),
"test":"forward_clock_funding_tilt_iter51",
"definition":"Forward-clock only: frozen funding_tilt fw30,k2,weekly,dollar-neutral gross1,10bp,START60, identical harness to iter22/23/30/40/41/43/45/47/49/50. NO new configs/trials (estate N stays 42 from iter25). 5 chronological folds + trailing 30/90/180d descriptive paper marks on refreshed daily_ohlcv. Re-log on refreshed 2026-12-21 data (last complete candle 2026-12-20; partial Dec 21 candle stripped). No new forward day beyond 2026-12-20.",
"price_days":N,"price_range":[dates[0],dates[-1]],"latest_closes":{s:closes[s][-1] for s in syms},"funding_coverage":fund_cov,
"turnover_per_rebal":tn,"full":full,"IS":is_,"OOS":oos,"EW_hold_OOS":ew_oos,
"paired_OOS_primary_minus_EW":{"mean_bp_day":md*10000,"t":tstat,"n":len(diff),"bootstrap95_bp_day":[vals[50],vals[1949]],"p_le0":sum(1 for v in vals if v<=0)/len(vals)},
"folds":folds,"recent":recent,"recent_dates":recent_dates}
(LANE/"forward_clock_funding_tilt_iter51.json").write_text(json.dumps(out,indent=2))
print(f"full {full['sharpe_ann']:.3f} IS {is_['sharpe_ann']:.3f} OOS {oos['sharpe_ann']:.3f} OOSmean {oos['mean_daily']*10000:.2f}bp maxDD {oos['maxdd']:.3f} turnover {tn:.4f}")
print(f"EW OOS {ew_oos['sharpe_ann']:.3f} paired {md*10000:.2f}bp/day t={tstat:.3f} CI [{vals[50]:.2f},{vals[1949]:.2f}] p_le0={sum(1 for v in vals if v<=0)/len(vals):.3f}")
for f in folds: print(f"fold{f['fold']} {f['date_range'][0]}..{f['date_range'][1]} Sharpe {f['stats']['sharpe_ann']:.3f} tot {f['stats']['total_return']:.3f}")
for k in ("last_30d","last_90d","last_180d"): print(k, recent_dates[k][0],"..",recent_dates[k][1], f"Sharpe {recent[k]['sharpe_ann']:.3f} tot {recent[k]['total_return']:.3f}")
