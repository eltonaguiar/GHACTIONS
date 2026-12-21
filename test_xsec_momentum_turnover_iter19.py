
import json, math, statistics, datetime, random
from pathlib import Path
LANE=Path(__file__).parent
data=json.loads((LANE/"daily_ohlcv.json").read_text())
syms=data["symbols"]
closes={s:[b["close"] for b in data["ohlcv"][s]] for s in syms}
dates=[b["date"] for b in data["ohlcv"][syms[0]]]
N=len(dates); COST=0.001  # 10bp per unit turnover

def stats(r):
    if len(r)<2: return {"n":len(r),"sharpe_ann":0.0,"mean_daily":0.0,"maxdd":0.0,"total_return":0.0}
    m=sum(r)/len(r); sd=statistics.pstdev(r)
    eq=1.0; peak=1.0; mdd=0.0
    for x in r:
        eq*=(1+x); peak=max(peak,eq); mdd=min(mdd, eq/peak-1)
    return {"n":len(r),"mean_daily":m,"vol_daily":sd,"sharpe_ann":(m/sd*math.sqrt(365) if sd>0 else 0.0),"total_return":eq-1,"maxdd":mdd}
def seg(r):
    s=int(len(r)*0.7); return {"full":stats(r),"IS":stats(r[:s]),"OOS":stats(r[s:]),"first_half_sharpe":stats(r[:len(r)//2])["sharpe_ann"],"second_half_sharpe":stats(r[len(r)//2:])["sharpe_ann"]}

MAXLB=60
rebal=list(range(60,N-7,7))
# daily index list aligned across all configs: all days in holding weeks
idxs=[]
for start in rebal:
    idxs.extend(range(start, min(start+7,N-1)))
idx_pos={t:i for i,t in enumerate(idxs)}

def run(lb,k,mode="ls",random_seed=None):
    # mode ls: long topk short bottomk dollar-neutral; longonly: long topk only (gross 1)
    # random_seed: exact turnover-matched random control. Maintain random book; each rebalance
    # swap exactly as many names as primary changed. For ls, apply separately long/short legs.
    rng=random.Random(random_seed) if random_seed is not None else None
    rets=[0.0]*len(idxs)
    turnover_total=0.0; prev_long=[]; prev_short=[]
    # precompute primary picks per rebal for turnover counts
    primary_picks=[]
    for start in rebal:
        scores={s: closes[s][start]/closes[s][start-lb]-1 for s in syms}
        ranked=sorted(syms, key=lambda s: scores[s], reverse=True)
        primary_picks.append((ranked[:k], ranked[-k:] if mode=="ls" else []))
    if rng is not None:
        cur_long=list(primary_picks[0][0])  # start same holdings, then match changes (first week no turnover diff matter)
        cur_short=list(primary_picks[0][1])
        use_picks=[(list(cur_long),list(cur_short))]
        prevp_long,prevp_short=primary_picks[0]
        for i in range(1,len(rebal)):
            pl,ps=primary_picks[i]
            # number changed in primary legs
            out_l=[s for s in prevp_long if s not in pl]; in_l=[s for s in pl if s not in prevp_long]
            # random: drop same count randomly chosen from current, add random non-held
            drop_l=rng.sample(cur_long, min(len(out_l),len(cur_long))) if out_l else []
            cur_long=[s for s in cur_long if s not in drop_l]
            pool=[s for s in syms if s not in cur_long and s not in cur_short and s not in drop_l]
            rng.shuffle(pool); cur_long=cur_long+pool[:len(drop_l)]
            if mode=="ls":
                out_s=[s for s in prevp_short if s not in ps]
                drop_s=rng.sample(cur_short, min(len(out_s),len(cur_short))) if out_s else []
                cur_short=[s for s in cur_short if s not in drop_s]
                pool=[s for s in syms if s not in cur_long and s not in cur_short and s not in drop_s and s not in drop_l]
                rng.shuffle(pool); cur_short=cur_short+pool[:len(drop_s)]
            use_picks.append((list(cur_long),list(cur_short)))
            prevp_long,prevp_short=pl,ps
    else:
        use_picks=primary_picks
    prev_w={}
    for ri,start in enumerate(rebal):
        longs,shorts=use_picks[ri]
        w={}
        if mode=="ls":
            for s in longs: w[s]=1/(2*k)
            for s in shorts: w[s]=-1/(2*k)
        else:
            for s in longs: w[s]=1/k
        turn=sum(abs(w.get(s,0)-prev_w.get(s,0)) for s in set(w)|set(prev_w))
        turnover_total+=turn
        prev_w=w
        for t in range(start, min(start+7,N-1)):
            r=-COST*turn/7.0
            for s,wt in w.items():
                r+=wt*(closes[s][t+1]/closes[s][t]-1)
            rets[idx_pos[t]]=r
    return rets, turnover_total/len(rebal) if rebal else 0.0

def norm_cdf(x): return 0.5*(1+math.erf(x/math.sqrt(2)))
def norm_ppf(p):
    import math as m
    a=[-3.969683028665376e+01,2.209460984245205e+02,-2.759285984469534e+02,1.383577518672690e+02,-3.066479806614716e+01,2.506628277459239e+00]
    b=[-5.447609879822406e+01,1.615858368580409e+02,-1.556989798598866e+02,6.680131188771972e+01,-1.328068155288572e+01]
    c=[-7.784894002430293e-03,-3.223964580411365e-01,-2.4007582771518e+00,-2.549732539343734e+00,4.374664141464968e+00,2.938163982698783e+00]
    d=[7.784695709041462e-03,3.224671290700398e-01,2.445134137142996e+00,3.754408661907416e+00]
    plow=0.02425; phigh=1-plow
    if p<plow:
        q=m.sqrt(-2*m.log(p)); return (((((c[0]*q+c[1])*q+c[2])*q+c[3])*q+c[4])*q+c[5])/((((d[0]*q+d[1])*q+d[2])*q+d[3])*q+1)
    if p>phigh:
        q=m.sqrt(-2*m.log(1-p)); return -(((((c[0]*q+c[1])*q+c[2])*q+c[3])*q+c[4])*q+c[5])/((((d[0]*q+d[1])*q+d[2])*q+d[3])*q+1)
    q=p-0.5; r=q*q
    return (((((a[0]*r+a[1])*r+a[2])*r+a[3])*r+a[4])*r+a[5])*q/(((((b[0]*r+b[1])*r+b[2])*r+b[3])*r+b[4])*r+1)
def dsr_for(trial_series, obs):
    td=[]
    for r in trial_series:
        sd=statistics.pstdev(r); td.append(sum(r)/len(r)/sd if sd>0 else 0)
    V=sum((x-sum(td)/len(td))**2 for x in td)/max(len(td)-1,1); Ntr=len(td); T=len(obs); e=0.5772156649
    sr0=math.sqrt(V)*((1-norm_ppf(1/Ntr))*e+norm_ppf(1-1/Ntr)*math.sqrt(1-e**2)) if V>0 else 0.0
    sd=statistics.pstdev(obs); m=sum(obs)/len(obs); sr=m/sd if sd>0 else 0
    skew=sum(((x-m)/sd)**3 for x in obs)/len(obs) if sd>0 else 0
    kurt=sum(((x-m)/sd)**4 for x in obs)/len(obs) if sd>0 else 0
    denom=math.sqrt(1-skew*sr+((kurt-1)/4)*sr**2) if sr!=0 else 1
    if denom<=0 or math.isnan(denom): denom=1.0
    dsr=norm_cdf((sr-sr0)*math.sqrt(T-1)/denom)
    return {"N_trials":Ntr,"T":T,"sr_daily_obs":sr,"sr0_daily":sr0,"V_daily_var":V,"skew":skew,"kurt":kurt,"DSR":dsr,"verdict":"PROVEN" if dsr>0.95 else "NOT_PROVEN"}

ew=[sum(closes[s][t+1]/closes[s][t]-1 for s in syms)/len(syms) for t in idxs]
configs=[(lb,k) for lb in (7,14,30,60) for k in (1,2,3)]
series={}; turns={}; results={}
for cfg in configs:
    r,turn=run(cfg[0],cfg[1],"ls"); series[cfg]=r; turns[str(cfg)]=turn
    results[str(cfg)]={"turnover_per_rebal":turn,"ls":seg(r)}
# long-only primary variant for beta context
r_lo,turn_lo=run(30,2,"longonly")
# turnover-matched random control on primary, 200 seeds, exact swap-count matching
primary=series[(30,2)]
split=int(len(primary)*0.7)
rand_oos=[]; rand_turns=[]
for seed in range(200):
    rr,rt=run(30,2,"ls",random_seed=1000+seed)
    rand_oos.append(seg(rr)["OOS"]["sharpe_ann"]); rand_turns.append(rt)
rand_oos_sorted=sorted(rand_oos)
prim_oos=seg(primary)["OOS"]["sharpe_ann"]
p_ge=sum(1 for x in rand_oos if x>=prim_oos)/len(rand_oos)
turn_control={"primary_turnover_per_rebal":turns["(30, 2)"],"random_median_turnover":statistics.median(rand_turns),"random_turnover_min":min(rand_turns),"random_turnover_max":max(rand_turns),"note":"random book swaps exactly the same number of names per leg per rebalance as primary (dropped names excluded from re-entry pool), hence |dw| turnover matches by construction"}
exc=[a-b for a,b in zip(primary,ew)]
exc_lo=[a-b for a,b in zip(r_lo,ew)]
all_exc=[[a-b for a,b in zip(series[c],ew)] for c in configs]
dsr={"raw_ls_primary30_k2":dsr_for([series[c] for c in configs], primary),
     "excess_vs_EW_ls_primary30_k2":dsr_for(all_exc, exc),
     "excess_vs_EW_longonly30_k2":dsr_for([[a-b for a,b in zip(run(lb,k,"longonly")[0],ew)] for lb,k in configs], exc_lo)}
out={"generated":datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-5))).strftime("%Y-%m-%d %H:%M:%S EST"),
 "test":"xsec_momentum_turnover_matched_random_iter19",
 "definition":"Weekly rebalance, trailing lb-day return rank, dollar-neutral long top-k / short bottom-k (primary lb=30,k=2 predeclared), 10bp per unit |dw| turnover, signal at close t earns t+1 onward. Grid 12 configs (lb 7/14/30/60 x k 1/2/3) = DSR trial count. Long-only 30/2 also run. Turnover-matched random: 200 seeds, random book swaps exactly same name-count per leg as primary each rebalance. Excess = daily strat minus EW 8-symbol hold same days. Split 70/30 chronological.",
 "primary_ls_30_k2":seg(primary),"primary_longonly_30_k2":seg(r_lo),"excess_vs_EW_ls_primary":seg(exc),"excess_vs_EW_longonly":seg(exc_lo),
 "EW_hold":seg(ew),"all_configs_ls":results,"turnover_control":turn_control,
 "random_control":{"n_seeds":200,"primary_OOS_sharpe":prim_oos,"random_OOS_median":statistics.median(rand_oos),"random_OOS_p90":rand_oos_sorted[int(0.9*len(rand_oos_sorted))],"random_OOS_max":max(rand_oos),"p_random_ge_primary_OOS":p_ge},
 "DSR":dsr,
 "best_OOS_ls_grid":max(results.items(), key=lambda kv: kv[1]["ls"]["OOS"]["sharpe_ann"])}
(LANE/"xsec_momentum_turnover_iter19.json").write_text(json.dumps(out,indent=1))
print(json.dumps({"primary_ls":{k:round(v["sharpe_ann"],3) for k,v in out["primary_ls_30_k2"].items() if isinstance(v,dict)},
 "primary_longonly_OOS":round(out["primary_longonly_30_k2"]["OOS"]["sharpe_ann"],3),
 "excess_ls_OOS":round(out["excess_vs_EW_ls_primary"]["OOS"]["sharpe_ann"],3),
 "excess_ls_IS":round(out["excess_vs_EW_ls_primary"]["IS"]["sharpe_ann"],3),
 "EW_OOS":round(out["EW_hold"]["OOS"]["sharpe_ann"],3),"EW_IS":round(out["EW_hold"]["IS"]["sharpe_ann"],3),
 "random":out["random_control"],"turnover":turn_control,
 "DSR":{k:(round(v["DSR"],4),round(v["sr_daily_obs"],4),round(v["sr0_daily"],4)) for k,v in dsr.items()},
 "best_OOS_grid":[out["best_OOS_ls_grid"][0], round(out["best_OOS_ls_grid"][1]["ls"]["OOS"]["sharpe_ann"],3)]},indent=1))
