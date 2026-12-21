
import json, math, itertools, random, statistics
from pathlib import Path
from collections import defaultdict
import datetime
LANE=Path(__file__).parent
data=json.loads((LANE/"daily_ohlcv.json").read_text())
fund_raw=json.loads((LANE/"funding_rates_iter16.json").read_text())
syms=data["symbols"]
closes={s:[b["close"] for b in data["ohlcv"][s]] for s in syms}
dates=[b["date"] for b in data["ohlcv"][syms[0]]]
N=len(dates)
# daily funding by date: sum funding rates within that UTC date
fund_daily={}
for s in syms:
    by=defaultdict(float)
    for e in fund_raw[s]:
        dt=datetime.datetime.fromtimestamp(e["fundingTime"]/1000, datetime.timezone.utc).strftime("%Y-%m-%d")
        by[dt]+=float(e["fundingRate"])
    fund_daily[s]=[by.get(dt,0.0) for dt in dates]

def backtest(fund_win=30, lb_top=2, include_carry=True):
    # rebalance every 7 days starting at max(fund_win,30)
    rets=[]; idxs=[]; positions=None
    # precompute trailing funding rank at rebalance day t (using data up to t-1), hold t..t+6 price returns + funding carry
    for start in range(30, N-7, 7):
        scores={}
        for s in syms:
            scores[s]=sum(fund_daily[s][start-fund_win:start])/fund_win
        ranked=sorted(syms, key=lambda s: scores[s])  # low funding long, high funding short
        longs=ranked[:lb_top]; shorts=ranked[-lb_top:]
        for t in range(start, min(start+7,N-1)):
            r=0.0
            for s in longs:
                pr=closes[s][t+1]/closes[s][t]-1
                carry=-fund_daily[s][t+1] if include_carry else 0  # long pays funding
                r+= (pr+carry)/(2*lb_top)
            for s in shorts:
                pr=closes[s][t+1]/closes[s][t]-1
                carry=fund_daily[s][t+1] if include_carry else 0 # short receives
                r+= -(pr+carry)/(2*lb_top)  # carry sign: short profit +funding; -(pr -?) careful: short pnl = -pr + funding
                # correction below handled by recompute? see note
            rets.append(r); idxs.append(t)
    return rets, idxs

# Fix carry logic by rewriting cleanly:
def backtest2(fund_win=30, lb_top=2, include_carry=True):
    rets=[]; idxs=[]
    for start in range(30, N-7, 7):
        scores={s: sum(fund_daily[s][start-fund_win:start])/fund_win for s in syms}
        ranked=sorted(syms, key=lambda s: scores[s])
        longs=ranked[:lb_top]; shorts=ranked[-lb_top:]
        for t in range(start, min(start+7,N-1)):
            r=0.0
            for s in longs:
                pr=closes[s][t+1]/closes[s][t]-1
                r+=(pr + (-fund_daily[s][t+1] if include_carry else 0))/(2*lb_top)
            for s in shorts:
                pr=closes[s][t+1]/closes[s][t]-1
                r+=((-pr) + (fund_daily[s][t+1] if include_carry else 0))/(2*lb_top)
            rets.append(r); idxs.append(t)
    return rets, idxs

def sharpe(r):
    if len(r)<10: return 0.0
    m=sum(r)/len(r); sd=statistics.pstdev(r)
    return (m/sd*math.sqrt(365)) if sd>0 else 0.0
def stats(r):
    m=sum(r)/len(r); sd=statistics.pstdev(r) if len(r)>1 else 0
    skew=0; kurt=3
    if sd>0:
        skew=sum(((x-m)/sd)**3 for x in r)/len(r)
        kurt=sum(((x-m)/sd)**4 for x in r)/len(r)
    return {"n":len(r),"mean_daily":m,"vol_daily":sd,"sharpe_ann": sharpe(r),"skew":skew,"kurt":kurt,"total_return": math.prod([1+x for x in r])-1}

configs=[]
for fw in [7,30]:
    for k in [1,2,3]:
        for carry in [True,False]:
            configs.append((fw,k,carry))

results={}
series_by_cfg={}
for cfg in configs:
    r,idx=backtest2(cfg[0],cfg[1],cfg[2])
    series_by_cfg[cfg]=(r,idx)
    split=int(len(r)*0.7)
    results[str(cfg)]={"full":stats(r),"IS":stats(r[:split]),"OOS":stats(r[split:])}

# Primary config as in prior naming: fund_win30, top2, with carry
primary=(30,2,True)
r,idx=series_by_cfg[primary]
split=int(len(r)*0.7)
primary_res=results[str(primary)]

# --- Deflated Sharpe (Bailey & Lopez de Prado) on primary, N=len(configs) trials, T=len(r) ---
def norm_cdf(x): return 0.5*(1+math.erf(x/math.sqrt(2)))
def norm_ppf(p):
    # Acklam approximation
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

trial_sharpes_daily=[ (results[str(c)]["full"]["mean_daily"]/results[str(c)]["full"]["vol_daily"] if results[str(c)]["full"]["vol_daily"]>0 else 0) for c in configs]
V=sum((x-(sum(trial_sharpes_daily)/len(trial_sharpes_daily)))**2 for x in trial_sharpes_daily)/max(len(trial_sharpes_daily)-1,1)
Ntr=len(configs); T=len(r)
e=0.5772156649
sr0=math.sqrt(V)*((1-norm_ppf(1/Ntr))*e + norm_ppf(1-1/Ntr)*math.sqrt(1-e**2)) if V>0 else 0.0
st=primary_res["full"]; sr_daily=st["mean_daily"]/st["vol_daily"] if st["vol_daily"]>0 else 0
sk,st_k=st["skew"],st["kurt"]
denom=math.sqrt(1 - sk*sr_daily + ((st_k-1)/4)*sr_daily**2) if sr_daily!=0 else 1
dsr=norm_cdf((sr_daily-sr0)*math.sqrt(T-1)/denom) if denom>0 else 0.0

# --- PBO via CSCV ---
# Build matrix: rows = days (aligned by idx; all configs share same idx sequence as rebalance same), cols=configs
# idx sequences identical? verify all same length
mat_idx=series_by_cfg[primary][1]
assert all(series_by_cfg[c][1]==mat_idx for c in configs)
S=16
blocks=[]
n=len(r)
for b in range(S):
    blocks.append(list(range(b*n//S,(b+1)*n//S)))
combos=list(itertools.combinations(range(S), S//2))
lambdas=[]
for comb in combos:
    is_idx=[i for b in comb for i in blocks[b]]; oos_idx=[i for b in range(S) if b not in comb for i in blocks[b]]
    is_scores=[]; oos_scores=[]
    for cfg in configs:
        rr=series_by_cfg[cfg][0]
        is_scores.append(sharpe([rr[i] for i in is_idx])); oos_scores.append(sharpe([rr[i] for i in oos_idx]))
    best=max(range(len(configs)), key=lambda i:is_scores[i])
    # rank of best in OOS (percentile, 1=best)
    sorted_oos=sorted(oos_scores, reverse=True)
    rank=sorted_oos.index(oos_scores[best])+1
    omega=rank/(len(configs)+1)  # relative rank
    if omega>=1: omega=0.999
    if omega<=0: omega=0.001
    lambdas.append(math.log(omega/(1-omega)))
pbo=sum(1 for x in lambdas if x<0)/len(lambdas) if lambdas else None

out={
 "generated": datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-5))).strftime("%Y-%m-%d %H:%M:%S EST"),
 "test":"deflated_sharpe_PBO_funding_tilt_iter16",
 "data":"daily_ohlcv refreshed 8 Binance symbols x1000d; funding 4000 events/symbol (3/day x ~1333d) aggregated daily",
 "definition":"weekly rebalance, rank trailing mean daily funding, long lowest-funding k, short highest-funding k, dollar-neutral; carry included in primary (long pays, short receives)",
 "primary_config":{"fund_win_days":30,"top_k":2,"include_carry":True},
 "primary":primary_res,
 "all_configs_IS_OOS_sharpe":{k:{"IS":v["IS"]["sharpe_ann"],"OOS":v["OOS"]["sharpe_ann"],"full":v["full"]["sharpe_ann"]} for k,v in results.items()},
 "best_OOS_config": max(results.items(), key=lambda kv: kv[1]["OOS"]["sharpe_ann"])[0],
 "best_OOS_sharpe": max(v["OOS"]["sharpe_ann"] for v in results.values()),
 "DSR":{"N_trials":Ntr,"T_days":T,"sr_daily_obs":sr_daily,"sr0_daily":sr0,"skew":sk,"kurt":st_k,"DSR":dsr,"verdict":"PROVEN" if dsr>0.95 else "NOT_PROVEN"},
 "PBO_CSCV":{"S_blocks":S,"combos":len(combos),"PBO":pbo,"median_logit_omega": statistics.median(lambdas) if lambdas else None,"verdict":"OVERFIT_RISK" if (pbo is not None and pbo>0.5) else "OK"},
 "latest_ranking": sorted(syms, key=lambda s: sum(fund_daily[s][-30:])/30),
 "latest_funding_30d_mean":{s: sum(fund_daily[s][-30:])/30 for s in syms},
}
verdicts=[]
if primary_res["OOS"]["sharpe_ann"]<0: verdicts.append("primary OOS negative")
if dsr<=0.95: verdicts.append(f"DSR {dsr:.3f} <=0.95 NOT_PROVEN")
if pbo and pbo>0.5: verdicts.append(f"PBO {pbo:.3f} >0.5 overfit risk")
out["verdict"]="; ".join(verdicts) if verdicts else "PROVEN/CLEAN"
(LANE/"deflated_sharpe_pbo_funding_tilt_iter16.json").write_text(json.dumps(out,indent=2))
print(json.dumps({"primary_OOS":primary_res["OOS"],"primary_IS":primary_res["IS"],"primary_full":primary_res["full"],"DSR":out["DSR"],"PBO":out["PBO_CSCV"],"best_OOS":out["best_OOS_config"],"best_OOS_sharpe":out["best_OOS_sharpe"],"verdict":out["verdict"],"latest_ranking":out["latest_ranking"]},indent=2))
