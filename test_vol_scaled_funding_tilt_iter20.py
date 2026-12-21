
import json, math, statistics, datetime, random
from pathlib import Path
from collections import defaultdict
LANE=Path(__file__).parent
data=json.loads((LANE/"daily_ohlcv.json").read_text())
fund_raw=json.loads((LANE/"funding_rates_iter20.json").read_text())
syms=data["symbols"]
closes={s:[b["close"] for b in data["ohlcv"][s]] for s in syms}
dates=[b["date"] for b in data["ohlcv"][syms[0]]]
N=len(dates); COST=0.001
fund_daily={}
for s in syms:
    by=defaultdict(float)
    for e in fund_raw[s]:
        dt=datetime.datetime.fromtimestamp(e["fundingTime"]/1000, datetime.timezone.utc).strftime("%Y-%m-%d")
        by[dt]+=float(e["fundingRate"])
    fund_daily[s]=[by.get(dt,0.0) for dt in dates]
# trailing vol per sym per t: stdev of daily returns over prior vw days ending at t-1 (strictly before signal bar)
def trailing_vol(s,t,vw):
    rets=[closes[s][i]/closes[s][i-1]-1 for i in range(t-vw,t)]
    sd=statistics.pstdev(rets) if len(rets)>1 else 0.0
    return sd if sd>0 else 1e-9

def stats(r):
    if len(r)<2: return {"n":len(r),"sharpe_ann":0.0,"mean_daily":0.0,"maxdd":0.0,"total_return":0.0,"vol_daily":0.0}
    m=sum(r)/len(r); sd=statistics.pstdev(r)
    eq=1.0; peak=1.0; mdd=0.0
    for x in r:
        eq*=(1+x); peak=max(peak,eq); mdd=min(mdd,eq/peak-1)
    return {"n":len(r),"mean_daily":m,"vol_daily":sd,"sharpe_ann":(m/sd*math.sqrt(365) if sd>0 else 0.0),"total_return":eq-1,"maxdd":mdd}
def seg(r):
    s=int(len(r)*0.7); return {"full":stats(r),"IS":stats(r[:s]),"OOS":stats(r[s:]),"h1":stats(r[:len(r)//2])["sharpe_ann"],"h2":stats(r[len(r)//2:])["sharpe_ann"]}

MAXPRE=60
rebal=list(range(MAXPRE,N-7,7))
idxs=[]
for st in rebal: idxs.extend(range(st,min(st+7,N-1)))
idx_pos={t:i for i,t in enumerate(idxs)}

def picks_for(start,fw,k):
    scores={s: sum(fund_daily[s][start-fw:start])/fw for s in syms}
    ranked=sorted(syms,key=lambda s:scores[s])
    return ranked[:k], ranked[-k:]

def weights_for(longs,shorts,start,k,vol_win):
    # vol_win None => equal weight. else inverse trailing vol within leg, leg gross fixed 0.5
    w={}
    if vol_win is None:
        for s in longs: w[s]=0.5/k
        for s in shorts: w[s]=-0.5/k
    else:
        wl={s:1.0/trailing_vol(s,start,vol_win) for s in longs}; sl=sum(wl.values())
        ws={s:1.0/trailing_vol(s,start,vol_win) for s in shorts}; ss=sum(ws.values())
        for s in longs: w[s]=0.5*wl[s]/sl
        for s in shorts: w[s]=-0.5*ws[s]/ss
    return w

def run(fw,k,vol_win,random_seed=None,cost=COST):
    rets=[0.0]*len(idxs); turnover_total=0.0; prev_w={}
    primary=[picks_for(st,fw,k) for st in rebal]
    if random_seed is not None:
        rng=random.Random(random_seed)
        cur_l=list(primary[0][0]); cur_s=list(primary[0][1]); use=[(list(cur_l),list(cur_s))]
        pl0,ps0=primary[0]
        for i in range(1,len(rebal)):
            pl,ps=primary[i]
            out_l=[s for s in pl0 if s not in pl]
            drop=rng.sample(cur_l,min(len(out_l),len(cur_l))) if out_l else []
            cur_l=[s for s in cur_l if s not in drop]
            pool=[s for s in syms if s not in cur_l and s not in cur_s and s not in drop]; rng.shuffle(pool); cur_l+=pool[:len(drop)]
            out_s=[s for s in ps0 if s not in ps]
            drop2=rng.sample(cur_s,min(len(out_s),len(cur_s))) if out_s else []
            cur_s=[s for s in cur_s if s not in drop2]
            pool=[s for s in syms if s not in cur_l and s not in cur_s and s not in drop2 and s not in drop]; rng.shuffle(pool); cur_s+=pool[:len(drop2)]
            use.append((list(cur_l),list(cur_s))); pl0,ps0=pl,ps
    else:
        use=primary
    for ri,start in enumerate(rebal):
        longs,shorts=use[ri]
        w=weights_for(longs,shorts,start,k,vol_win)
        turn=sum(abs(w.get(s,0)-prev_w.get(s,0)) for s in set(w)|set(prev_w))
        turnover_total+=turn; prev_w=w
        for t in range(start,min(start+7,N-1)):
            r=-cost*turn/7.0
            for s,wt in w.items(): r+=wt*(closes[s][t+1]/closes[s][t]-1)  # price-only, no carry
            rets[idx_pos[t]]=r
    return rets, turnover_total/len(rebal)

def norm_cdf(x): return 0.5*(1+math.erf(x/math.sqrt(2)))
def norm_ppf(p):
    import math as m
    a=[-3.969683028665376e+01,2.209460984245205e+02,-2.759285984469534e+02,1.383577518672690e+00,-1.328068155288572e+00,2.549732539343734e+00]
    # use Acklam coefficients correctly below (separate)
    a=[-3.969683028665376e+01,2.209460984245205e+02,-2.759285984469534e+02,1.383577518672690e+01,-1.328068155288572e+01,2.549732539343734e+00,0.0]
    return 0.0
# simpler ppf via statistics.NormalDist
from statistics import NormalDist
_nd=NormalDist()
def dsr_for(trial_series, obs):
    td=[]
    for r in trial_series:
        sd=statistics.pstdev(r); td.append(sum(r)/len(r)/sd if sd>0 else 0)
    V=sum((x-sum(td)/len(td))**2 for x in td)/max(len(td)-1,1); Ntr=len(td); T=len(obs); e=0.5772156649
    sr0=math.sqrt(V)*((1-_nd.inv_cdf(1/Ntr))*e + _nd.inv_cdf(1-1/Ntr)*math.sqrt(1-e**2)) if V>0 else 0.0
    sd=statistics.pstdev(obs); m=sum(obs)/len(obs); sr=m/sd if sd>0 else 0
    skew=sum(((x-m)/sd)**3 for x in obs)/len(obs) if sd>0 else 0
    kurt=sum(((x-m)/sd)**4 for x in obs)/len(obs) if sd>0 else 0
    denom=math.sqrt(1-skew*sr+((kurt-1)/4)*sr**2) if sr!=0 else 1
    if denom<=0 or math.isnan(denom): denom=1.0
    dsr=norm_cdf((sr-sr0)*math.sqrt(T-1)/denom)
    return {"N_trials":Ntr,"T":T,"sr_daily_obs":sr,"sr0_daily":sr0,"V_daily_var":V,"skew":skew,"kurt":kurt,"DSR":dsr,"verdict":"PROVEN" if dsr>0.95 else "NOT_PROVEN"}

ew=[sum(closes[s][t+1]/closes[s][t]-1 for s in syms)/len(syms) for t in idxs]
configs=[]
for fw in (7,30):
    for k in (1,2,3):
        configs.append((fw,k,None))
        for vw in (14,30): configs.append((fw,k,vw))
series={}; turns={}; results={}
for cfg in configs:
    r,turn=run(cfg[0],cfg[1],cfg[2]); series[cfg]=r; turns[str(cfg)]=turn
    results[str(cfg)]={"turnover_per_rebal":turn,"seg":seg(r)}
primary_eq=series[(30,2,None)]; primary_vol=series[(30,2,30)]
# zero-cost vol variant (denominator/turnover decomposition)
r_vol0,_=run(30,2,30,cost=0.0); r_eq0,_=run(30,2,None,cost=0.0)
# random control: vol-weighted random picks, same swap counts as vol primary (=fund picks)
rand_oos=[]; rand_turns=[]
for seed in range(200):
    rr,rt=run(30,2,30,random_seed=2000+seed)
    rand_oos.append(seg(rr)["OOS"]["sharpe_ann"]); rand_turns.append(rt)
prim_oos=seg(primary_vol)["OOS"]["sharpe_ann"]
p_ge=sum(1 for x in rand_oos if x>=prim_oos)/len(rand_oos)
# paired diff bootstrap OOS vol-eq
split=int(len(primary_vol)*0.7)
diff=[a-b for a,b in zip(primary_vol[split:],primary_eq[split:])]
rng=random.Random(42); boots=[]
for _ in range(2000):
    boots.append(sum(rng.choices(diff,k=len(diff)))/len(diff))
boots.sort()
diff_ci=[boots[int(0.025*len(boots))],boots[int(0.975*len(boots))]]
exc_vol=[a-b for a,b in zip(primary_vol,ew)]; exc_eq=[a-b for a,b in zip(primary_eq,ew)]
all_exc=[[a-b for a,b in zip(series[c],ew)] for c in configs]
dsr={"raw_vol_primary":dsr_for([series[c] for c in configs],primary_vol),
     "raw_eq_primary":dsr_for([series[c] for c in configs],primary_eq),
     "excess_vs_EW_vol_primary":dsr_for(all_exc,exc_vol),
     "excess_vs_EW_eq_primary":dsr_for(all_exc,exc_eq)}
out={"generated":datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-5))).strftime("%Y-%m-%d %H:%M:%S EST"),
 "test":"vol_scaled_funding_tilt_iter20",
 "definition":"Iter18 price-only funding-tilt book (weekly, trailing-funding rank, long lowest-k/short highest-k, dollar-neutral gross=1, NO carry), costs 10bp/unit |dw| turnover (iter18 had 0). Vol variant: within each leg inverse trailing-vol weights (vol_win days, strictly pre-signal), leg gross fixed 0.5 so gross unchanged. Primary (fw30,k2,vol30). Grid 18 trials (fw7/30 x k1/2/3 x vol{None,14,30}). Random control: 200 seeds, vol-weighted random names swapping same counts as funding picks per rebalance. Excess vs EW 8-sym hold. DSR N=18.",
 "primary_eq":seg(primary_eq),"primary_vol":seg(primary_vol),
 "primary_vol_zerocost":seg(r_vol0),"primary_eq_zerocost":seg(r_eq0),
 "excess_vs_EW_vol":seg(exc_vol),"excess_vs_EW_eq":seg(exc_eq),"EW_hold":seg(ew),
 "OOS_mean_diff_vol_minus_eq":sum(diff)/len(diff),"OOS_mean_diff_boot95CI":diff_ci,
 "turnover":{"vol_primary":turns[str((30,2,30))],"eq_primary":turns[str((30,2,None))],"random_median":statistics.median(rand_turns),"random_min":min(rand_turns),"random_max":max(rand_turns)},
 "random_control":{"n_seeds":200,"primary_OOS":prim_oos,"random_median_OOS":statistics.median(rand_oos),"p90_OOS":sorted(rand_oos)[180],"p_random_ge_primary_OOS":p_ge},
 "DSR":dsr,"all_configs":results,
 "best_OOS_grid":[max(results.items(),key=lambda kv:kv[1]["seg"]["OOS"]["sharpe_ann"])[0], max(results.items(),key=lambda kv:kv[1]["seg"]["OOS"]["sharpe_ann"])[1]["seg"]["OOS"]["sharpe_ann"]]}
(LANE/"vol_scaled_funding_tilt_iter20.json").write_text(json.dumps(out,indent=1))
print(json.dumps({"eq_IS_OOS":[round(out["primary_eq"]["IS"]["sharpe_ann"],3),round(out["primary_eq"]["OOS"]["sharpe_ann"],3)],
 "vol_IS_OOS":[round(out["primary_vol"]["IS"]["sharpe_ann"],3),round(out["primary_vol"]["OOS"]["sharpe_ann"],3)],
 "eq0_OOS":round(out["primary_eq_zerocost"]["OOS"]["sharpe_ann"],3),"vol0_OOS":round(out["primary_vol_zerocost"]["OOS"]["sharpe_ann"],3),
 "eq_maxdd_OOS":round(out["primary_eq"]["OOS"]["maxdd"],4),"vol_maxdd_OOS":round(out["primary_vol"]["OOS"]["maxdd"],4),
 "exc_vol_IS_OOS":[round(out["excess_vs_EW_vol"]["IS"]["sharpe_ann"],3),round(out["excess_vs_EW_vol"]["OOS"]["sharpe_ann"],3)],
 "exc_eq_OOS":round(out["excess_vs_EW_eq"]["OOS"]["sharpe_ann"],3),"EW_OOS":round(out["EW_hold"]["OOS"]["sharpe_ann"],3),
 "diff_OOS":out["OOS_mean_diff_vol_minus_eq"],"diff_CI":diff_ci,
 "random":out["random_control"],"turnover":out["turnover"],
 "DSR":{k:round(v["DSR"],4) for k,v in dsr.items()},"best_OOS_grid":out["best_OOS_grid"]},indent=1))
