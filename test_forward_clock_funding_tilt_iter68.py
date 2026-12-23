import json, math, statistics, datetime
from pathlib import Path
from collections import defaultdict
LANE=Path("C:/Users/zerou/diag/strategy_lane")
EST=datetime.timezone(datetime.timedelta(hours=-5))
UTC=datetime.timezone.utc
data=json.loads((LANE/"daily_ohlcv.json").read_text())
fund_raw=json.loads((LANE/"funding_rates_iter16.json").read_text())
syms=list(data.keys())
def build(d):
    closes={s:[float(b[1]) for b in d[s]] for s in syms}
    dates=[datetime.datetime.fromtimestamp(b[0]/1000, UTC).strftime("%Y-%m-%d") for b in d[syms[0]]]
    return closes,dates
def run_all(d):
    closes,dates=build(d); N=len(dates); COST=0.001
    fund_daily={}
    for s in syms:
        by=defaultdict(float)
        for e in fund_raw[s]:
            dt=datetime.datetime.fromtimestamp(e["fundingTime"]/1000, UTC).strftime("%Y-%m-%d")
            by[dt]+=float(e["fundingRate"])
        fund_daily[s]=[by.get(x,0.0) for x in dates]
    def stats(r):
        if len(r)<2: return {"n":len(r),"sharpe_ann":0.0,"mean_daily":0.0,"maxdd":0.0,"total_return":0.0}
        m=sum(r)/len(r); sd=statistics.pstdev(r); eq=1.0; peak=1.0; mdd=0.0
        for x in r: eq*=(1+x); peak=max(peak,eq); mdd=min(mdd, eq/peak-1)
        return {"n":len(r),"mean_daily":m,"vol_daily":sd,"sharpe_ann":(m/sd*math.sqrt(365) if sd>0 else 0.0),"total_return":eq-1,"maxdd":mdd}
    START=60; fw=30; k=2
    rebal=list(range(START,N-7,7)); idxs=[]
    for st in rebal: idxs.extend(range(st,min(st+7,N-1)))
    idx_pos={t:i for i,t in enumerate(idxs)}; split=int(len(idxs)*0.7)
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
    ew=[sum(closes[s][t+1]/closes[s][t]-1 for s in syms)/len(syms) for t in idxs]
    full=stats(rets); is_=stats(rets[:split]); oos=stats(rets[split:]); ew_oos=stats(ew[split:])
    folds=[]; edges=[int(len(rets)*i/5) for i in range(6)]
    for i in range(5):
        sl=rets[edges[i]:edges[i+1]]
        folds.append({"fold":i+1,"date_range":[dates[idxs[edges[i]]], dates[idxs[edges[i+1]-1]]],"sharpe":stats(sl)["sharpe_ann"]})
    recent={f"last_{w}d": stats(rets[-w:])["sharpe_ann"] for w in (30,90,180)}
    diff=[rets[i]-ew[i] for i in range(split,len(rets))]
    md=sum(diff)/len(diff); sdd=statistics.pstdev(diff); tstat=md/(sdd/math.sqrt(len(diff))) if sdd>0 else 0
    import random
    random.seed(30); vals=[]
    for _ in range(2000):
        samp=[random.choice(diff) for _ in diff]; vals.append(sum(samp)/len(samp)*10000)
    vals.sort()
    return {"price_days":N,"price_range":[dates[0],dates[-1]],"latest_closes":{s:closes[s][-1] for s in syms},
            "turnover_per_rebal":turn_tot/len(rebal),"full":full,"IS":is_,"OOS":oos,
            "EW_hold_OOS":ew_oos["sharpe_ann"],
            "paired_OOS_primary_minus_EW":{"mean_bp_day":md*10000,"t":tstat,"n":len(diff),
                "bootstrap95_bp_day":[vals[50],vals[1949]],"p_le0":sum(1 for v in vals if v<=0)/len(vals)},
            "folds":folds,"recent":recent}
primary=run_all(data)
out={"generated":datetime.datetime.now(EST).strftime("%Y-%m-%d %H:%M:%S EST"),
 "test":"forward_clock_funding_tilt_iter68",
 "definition":"Forward-clock only: frozen funding_tilt fw30,k2,price-only,weekly,dollar-neutral gross1,10bp,START60 (identical harness to iter22/23/30/40/41/43/45/47/49/50/51/53/57/58/61/63/64/65/66). NO new configs/trials (estate N stays 42 from iter25). Refreshed data: %d complete bars %s..%s (partial Dec 21 candle stripped). Last completed forward day 2026-12-20; Dec 21 UTC candle still forming -- completes ~2026-12-21 19:00 EST; no genuinely new forward day yet."%(primary["price_days"],primary["price_range"][0],primary["price_range"][1]),
 "primary":primary}
(LANE/"forward_clock_funding_tilt_iter68.json").write_text(json.dumps(out,indent=2))
print("PRIMARY days",primary["price_days"],primary["price_range"])
print("  full %.3f IS %.3f OOS %.3f OOSmean %.2fbp maxDD %.3f"%(primary["full"]["sharpe_ann"],primary["IS"]["sharpe_ann"],primary["OOS"]["sharpe_ann"],primary["OOS"]["mean_daily"]*10000,primary["OOS"]["maxdd"]))
print("  EW_OOS %.3f paired %.2fbp t=%.3f CI[%.2f,%.2f] p_le0=%.3f"%(primary["EW_hold_OOS"],primary["paired_OOS_primary_minus_EW"]["mean_bp_day"],primary["paired_OOS_primary_minus_EW"]["t"],*primary["paired_OOS_primary_minus_EW"]["bootstrap95_bp_day"],primary["paired_OOS_primary_minus_EW"]["p_le0"]))
print("  folds", ["%.3f"%f["sharpe"] for f in primary["folds"]], "recent", {k:round(v,3) for k,v in primary["recent"].items()})
