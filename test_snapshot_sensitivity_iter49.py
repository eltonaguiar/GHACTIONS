import json, math, statistics, datetime, random
from pathlib import Path
from collections import defaultdict
LANE=Path("C:/Users/zerou/diag/strategy_lane")
fund_raw=json.loads((LANE/"funding_rates_iter16.json").read_text())
COST=0.001; START=60

def load(snap):
    d=json.loads((LANE/snap).read_text())
    if isinstance(d, dict) and "ohlcv" in d: d=d["ohlcv"]
    out={}
    for s,bars in d.items():
        rows=[]
        for b in bars:
            if isinstance(b, dict):
                dt=b["date"]; close=b["close"]
            else:  # Binance kline list [timestamp,open,high,low,close,volume,...]
                dt=b[0]; close=b[4]
            if isinstance(dt,(int,float)):
                dt=datetime.datetime.fromtimestamp(dt/1000, datetime.timezone.utc).strftime("%Y-%m-%d")
            rows.append((dt, float(close)))
        out[s]=rows
    return out

def stats(r):
    if len(r)<2: return {"n":len(r),"sharpe_ann":0.0,"mean_daily":0.0,"maxdd":0.0}
    m=sum(r)/len(r); sd=statistics.pstdev(r); eq=1.0; peak=1.0; mdd=0.0
    for x in r: eq*=(1+x); peak=max(peak,eq); mdd=min(mdd, eq/peak-1)
    return {"n":len(r),"mean_daily":m,"sharpe_ann":(m/sd*math.sqrt(365) if sd>0 else 0.0),"maxdd":mdd}

def run(panel, fw=30, k=2, nboot=5000):
    syms=list(panel); dates=[t[0] for t in panel[syms[0]]]
    closes={s:[t[1] for t in panel[s]] for s in syms}; N=len(dates)
    fund_daily={}
    for s in syms:
        by=defaultdict(float)
        for e in fund_raw[s]:
            dt=datetime.datetime.fromtimestamp(e["fundingTime"]/1000, datetime.timezone.utc).strftime("%Y-%m-%d")
            by[dt]+=float(e["fundingRate"])
        fund_daily[s]=[by.get(d,0.0) for d in dates]
    rebal=list(range(START,N-7,7)); idxs=[]
    for st in rebal: idxs.extend(range(st,min(st+7,N-1)))
    pos={t:i for i,t in enumerate(idxs)}; split=int(len(idxs)*0.7)
    rets=[0.0]*len(idxs); prev={}
    for start in rebal:
        scores={s: sum(fund_daily[s][start-fw:start])/fw for s in syms}
        ranked=sorted(syms,key=lambda s:scores[s]); w={}
        for s in ranked[:k]: w[s]=0.5/k
        for s in ranked[-k:]: w[s]=-0.5/k
        turn=sum(abs(w.get(s,0)-prev.get(s,0)) for s in set(w)|set(prev)); prev=w
        for t in range(start,min(start+7,N-1)):
            r=-COST*turn/7.0
            for s,wt in w.items(): r+=wt*(closes[s][t+1]/closes[s][t]-1)
            rets[pos[t]]=r
    oos=stats(rets[split:])
    return {"bars":N,"range":[dates[0],dates[-1]],"OOS":oos,"full":stats(rets),"split_date":dates[idxs[split]]}

A=run(load("daily_ohlcv_iter31_prev.json"))
B=run(load("daily_ohlcv.json"))
gap=abs(A["OOS"]["sharpe_ann"]-B["OOS"]["sharpe_ann"])
out={"generated":datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-5))).strftime("%Y-%m-%d %H:%M:%S EST"),
"test":"snapshot_sensitivity_iter49","prereg":"PREREG_iter49_snapshot_sensitivity.md",
"A_iter31_prev":A,"B_current":B,"abs_OOS_gap":gap,"threshold":0.10,
"verdict":"ROBUST" if gap<=0.10 else "NOT_ROBUST"}
(LANE/"snapshot_sensitivity_iter49.json").write_text(json.dumps(out,indent=2))
print(json.dumps(out,indent=2))
