import json, itertools, math
import numpy as np
from scipy.stats import norm, skew, kurtosis

d=json.load(open(r"C:/Users/zerou/diag/strategy_lane/daily_ohlcv.json"))
syms=d["symbols"]; ohl=d["ohlcv"]
print("symbols",syms)
first=ohl[syms[0]]
print("bars per sym",[len(ohl[s]) for s in syms])
k0=list(first[0].keys()) if isinstance(first[0],dict) else None
print("row0 keys",k0)
ts_key=[k for k in (k0 or []) if "time" in k.lower() or "date" in k.lower()]
if ts_key:
    k=ts_key[0]
    print("first",first[0][k],"last",first[-1][k])
closes=np.array([[r["close"] for r in ohl[s]] for s in syms],float)
stored=json.load(open(r"C:/Users/zerou/diag/strategy_lane/round36_crypto_family_dsr.json"))
target=np.array(stored["trial_IS_daily_SR"])
legs_all=[10,20,30,50,100,200]
configs=[(l,) for l in legs_all]+list(itertools.combinations(legs_all,2))

def sharpe(x,ddof=1):
    if len(x)<=ddof: return 0.0
    sd=np.std(x,ddof=ddof)
    return float(np.mean(x)/sd) if sd>0 else 0.0

def pos_for(cfg):
    p=np.zeros_like(closes)
    for L in cfg:
        s=np.zeros_like(closes); s[:,L:]=np.sign(closes[:,L:]-closes[:,:-L]); p+=s
    return np.sign(p)

results=[]
for ret_type in ["log","simple"]:
    rets=np.diff(np.log(closes),axis=1) if ret_type=="log" else np.diff(closes,axis=1)/closes[:,:-1]
    T=rets.shape[1]
    for lag in [0,1,2]:
        for cost in [0.0,0.0006]:
            for cost_lag in ([0] if cost==0 else [0,1]):
                for warm in ["0:700","200:700","Lmax:700","0:699"]:
                    vals=[]
                    for cfg in configs:
                        pos=pos_for(cfg)
                        # gross: pos shifted by lag applied to returns index
                        P=np.zeros((pos.shape[0],T))
                        if lag==0: P=pos[:,:T]
                        else: P[:,lag:]=pos[:,:T-lag]
                        gross=P*rets
                        dpos=np.abs(np.diff(pos,axis=1))
                        if cost>0:
                            C=np.zeros_like(dpos)
                            if cost_lag==0: C=dpos[:,:T]
                            else: C[:,1:]=dpos[:,:T-1]
                            net=gross-cost*C
                        else:
                            net=gross
                        port=net.mean(axis=0)
                        if warm=="0:700": seg=port[:700]
                        elif warm=="200:700": seg=port[200:700]
                        elif warm=="Lmax:700": seg=port[max(cfg):700]
                        else: seg=port[:699]
                        vals.append(sharpe(seg))
                    err=np.abs(np.array(vals)-target)
                    results.append((float(err.max()),float(err.mean()),ret_type,lag,cost,cost_lag,warm,vals))
results.sort(key=lambda r:r[0])
for r in results[:5]:
    print(f"maxerr={r[0]:.6f} meanerr={r[1]:.6f} ret={r[2]} lag={r[3]} cost={r[4]} costlag={r[5]} warm={r[6]} champ={configs[int(np.argmax(r[7]))]} champSR={max(r[7]):.6f}")

# As-preregistered Round36 harness exactly: lag-1, log, 6bps same-bar, sign(sum), IS first 700 net bars? 
# Round36 stream: net length 999 (pos[:,:-1]*logret). IS = first 700 of net stream, OOS last 300.
def stream_prereg(cfg):
    pos=pos_for(cfg)
    logret=np.diff(np.log(closes),axis=1)
    net=pos[:,:-1]*logret - 0.0006*np.abs(np.diff(pos,axis=1))
    return net.mean(axis=0)
trial=[(cfg,sharpe(stream_prereg(cfg)[:700])) for cfg in configs]
champ,ch_is=max(trial,key=lambda x:x[1])
oos=stream_prereg(champ)[700:]; T=len(oos)
var=float(np.var([v for _,v in trial],ddof=1)); N=len(configs)
sr0=math.sqrt(var)*((1-0.57721)*norm.ppf(1-1/N)+0.57721*norm.ppf(1-1/(N*math.e)))
sro=sharpe(oos); sk=float(skew(oos)); ku=float(kurtosis(oos,fisher=False))
dsr=float(norm.cdf((sro-sr0)*math.sqrt(T-1)/math.sqrt(1-sk*sro+(ku-1)/4*sro**2)))
rng=np.random.default_rng(38)
means=np.array([oos[rng.integers(0,T,T)].mean() for _ in range(5000)])
out={"champ":list(champ),"IS_daily":ch_is,"OOS_ann":sro*math.sqrt(365),"T":T,"sr0":sr0,"var_trial":var,
 "skew":sk,"kurt_raw":ku,"DSR":dsr,"H1_ann":sharpe(oos[:T//2])*math.sqrt(365),"H2_ann":sharpe(oos[T//2:])*math.sqrt(365),
 "bootCI_bps":[float(np.percentile(means,2.5)*1e4),float(np.percentile(means,97.5)*1e4)],"mean_bps":float(oos.mean()*1e4),
 "trial_IS_daily_SR":[v for _,v in trial],"configs":[list(c) for c in configs],
 "best_variant":{"maxerr":results[0][0],"meanerr":results[0][1],"ret":results[0][2],"lag":results[0][3],"cost":results[0][4],"costlag":results[0][5],"warm":results[0][6],"champ":list(configs[int(np.argmax(results[0][7]))])},
 "top5":[{"maxerr":r[0],"meanerr":r[1],"ret":r[2],"lag":r[3],"cost":r[4],"costlag":r[5],"warm":r[6]} for r in results[:5]],
 "stored":{"DSR":stored["DSR"],"sr0":stored["sr0"],"var_trial":stored["var_trial"],"OOS_ann":stored["sr_obs_ann"],"cfg":stored["cfg"]}}
print(json.dumps(out,indent=1))
json.dump(out,open(r"C:/Users/zerou/diag/strategy_lane/round38_reconcile.json","w"),indent=1)
