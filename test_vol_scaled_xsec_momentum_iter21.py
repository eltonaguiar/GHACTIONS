import json, math, statistics, datetime, random
from pathlib import Path
from statistics import NormalDist
LANE=Path(__file__).parent
data=json.loads((LANE/"daily_ohlcv.json").read_text())
syms=data["symbols"]
closes={s:[b["close"] for b in data["ohlcv"][s]] for s in syms}
dates=[b["date"] for b in data["ohlcv"][syms[0]]]
N=len(dates); COST=0.001
_nd=NormalDist()
def stats(r):
    if len(r)<2: return {"n":len(r),"sharpe_ann":0.0,"mean_daily":0.0,"maxdd":0.0,"total_return":0.0,"vol_daily":0.0}
    m=sum(r)/len(r); sd=statistics.pstdev(r)
    eq=1.0; peak=1.0; mdd=0.0
    for x in r:
        eq*=(1+x); peak=max(peak,eq); mdd=min(mdd, eq/peak-1)
    return {"n":len(r),"mean_daily":m,"vol_daily":sd,"sharpe_ann":(m/sd*math.sqrt(365) if sd>0 else 0.0),"total_return":eq-1,"maxdd":mdd}
def seg(r):
    s=int(len(r)*0.7); return {"full":stats(r),"IS":stats(r[:s]),"OOS":stats(r[s:]),"h1":stats(r[:len(r)//2])["sharpe_ann"],"h2":stats(r[len(r)//2:])["sharpe_ann"]}
def trailing_vol(s,t,vw):
    rets=[closes[s][i]/closes[s][i-1]-1 for i in range(t-vw,t)]
    sd=statistics.pstdev(rets) if len(rets)>1 else 0.0
    return sd if sd>0 else 1e-9
rebal=list(range(60,N-7,7))
idxs=[]
for st in rebal: idxs.extend(range(st,min(st+7,N-1)))
idx_pos={t:i for i,t in enumerate(idxs)}
def picks_for(start,lb,k):
    scores={s: closes[s][start]/closes[s][start-lb]-1 for s in syms}
    ranked=sorted(syms,key=lambda s:scores[s],reverse=True)
    return ranked[:k], ranked[-k:]
def weights_for(longs,shorts,start,k,vol_win):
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
def run(lb,k,vol_win,random_seed=None,cost=COST):
    rets=[0.0]*len(idxs); turnover_total=0.0; prev_w={}
    primary=[picks_for(st,lb,k) for st in rebal]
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
            for s,wt in w.items(): r+=wt*(closes[s][t+1]/closes[s][t]-1)
            rets[idx_pos[t]]=r
    return rets, turnover_total/len(rebal)
def norm_cdf(x): return 0.5*(1+math.erf(x/math.sqrt(2)))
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
for lb in (7,14,30,60):
    for k in (1,2,3):
        configs.append((lb,k,None))
        for vw in (14,30): configs.append((lb,k,vw))
series={}; turns={}; results={}
for cfg in configs:
    r,turn=run(cfg[0],cfg[1],cfg[2]); series[cfg]=r; turns[str(cfg)]=turn
    results[str(cfg)]={"turnover_per_rebal":turn,"seg":seg(r)}
primary_eq=series[(30,2,None)]; primary_vol=series[(30,2,30)]
r_vol0,_=run(30,2,30,cost=0.0); r_eq0,_=run(30,2,None,cost=0.0)
# turnover-matched random for vol variant: same swap counts as momentum picks, vol weights on random names
rand_oos=[]; rand_turns=[]
for seed in range(200):
    rr,rt=run(30,2,30,random_seed=3000+seed)
    rand_oos.append(seg(rr)["OOS"]["sharpe_ann"]); rand_turns.append(rt)
prim_oos=seg(primary_vol)["OOS"]["sharpe_ann"]
p_ge=sum(1 for x in rand_oos if x>=prim_oos)/len(rand_oos)
rand_sorted=sorted(rand_oos)
split=int(len(primary_vol)*0.7)
diff=[a-b for a,b in zip(primary_vol[split:],primary_eq[split:])]
rng=random.Random(42); boots=[]
for _ in range(2000): boots.append(sum(rng.choices(diff,k=len(diff)))/len(diff))
boots.sort(); diff_ci=[boots[int(0.025*len(boots))],boots[int(0.975*len(boots))]]
exc_vol=[a-b for a,b in zip(primary_vol,ew)]; exc_eq=[a-b for a,b in zip(primary_eq,ew)]
all_exc=[[a-b for a,b in zip(series[c],ew)] for c in configs]
dsr={"raw_vol_primary":dsr_for([series[c] for c in configs],primary_vol),
     "raw_eq_primary":dsr_for([series[c] for c in configs],primary_eq),
     "excess_vs_EW_vol_primary":dsr_for(all_exc,exc_vol),
     "excess_vs_EW_eq_primary":dsr_for(all_exc,exc_eq)}
out={"generated":datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-5))).strftime("%Y-%m-%d %H:%M:%S EST"),
 "test":"vol_scaled_xsec_momentum_iter21",
 "definition":"Iter21: vol-scaled cross-sectional momentum (iter19 loser). Weekly, trailing-lb return rank (primary lb=30,k=2 predeclared), dollar-neutral long topk/short bottomk, 10bp/unit |dw| turnover, signal at close t (rebal start) earns t+1 onward. Vol variant: inverse trailing-30d vol weights within each leg (strictly pre-signal, returns t-30..t-1), leg gross fixed 0.5. Eq-weight control same harness. Grid 36 configs (lb 7/14/30/60 x k 1/2/3 x vol None/14/30) = DSR N. Turnover-matched random: 200 seeds, vol-weighted random names, same swap counts per leg as primary momentum picks. Excess vs EW-hold of 8 syms same days. Split 70/30 chronological.",
 "primary_vol_30d":seg(primary_vol),"primary_eq_30d":seg(primary_eq),
 "vol_zero_cost":seg(r_vol0),"eq_zero_cost":seg(r_eq0),
 "excess_vs_EW_vol":seg(exc_vol),"excess_vs_EW_eq":seg(exc_eq),"EW_hold":seg(ew),
 "all_configs":results,"turnover":{"vol_per_rebal":turns["(30, 2, 30)"],"eq_per_rebal":turns["(30, 2, None)"],"random_median_turnover":statistics.median(rand_turns)},
 "random_control":{"n_seeds":200,"primary_vol_OOS_sharpe":prim_oos,"random_OOS_median":statistics.median(rand_oos),"random_OOS_p90":rand_sorted[int(0.9*len(rand_sorted))],"random_OOS_max":max(rand_oos),"p_random_ge_vol_OOS":p_ge},
 "paired_OOS_vol_minus_eq":{"mean_daily_diff":sum(diff)/len(diff),"bootstrap95_ci":[diff_ci[0],diff_ci[1]]},
 "DSR":dsr,
 "best_OOS_grid":max(results.items(), key=lambda kv: kv[1]["seg"]["OOS"]["sharpe_ann"])}
(LANE/"vol_scaled_xsec_momentum_iter21.json").write_text(json.dumps(out,indent=1))
print(json.dumps({"vol_IS":out["primary_vol_30d"]["IS"]["sharpe_ann"],"vol_OOS":out["primary_vol_30d"]["OOS"]["sharpe_ann"],"vol_maxDD_OOS":out["primary_vol_30d"]["OOS"]["maxdd"],"eq_IS":out["primary_eq_30d"]["IS"]["sharpe_ann"],"eq_OOS":out["primary_eq_30d"]["OOS"]["sharpe_ann"],"eq_maxDD_OOS":out["primary_eq_30d"]["OOS"]["maxdd"],"vol0_OOS":out["vol_zero_cost"]["OOS"]["sharpe_ann"],"eq0_OOS":out["eq_zero_cost"]["OOS"]["sharpe_ann"],"random":out["random_control"],"paired":out["paired_OOS_vol_minus_eq"],"DSR":dsr,"best_OOS_grid":out["best_OOS_grid"],"turnover":out["turnover"],"exc_vol_OOS":out["excess_vs_EW_vol"]["OOS"],"EW_OOS":out["EW_hold"]["OOS"]},indent=1))
