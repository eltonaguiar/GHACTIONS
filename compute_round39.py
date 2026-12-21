
import csv, os, json, math, itertools, hashlib
import numpy as np
from scipy.stats import norm, skew, kurtosis
base=r"C:/Users/zerou/AppData/Local/hermes/cache/scratch/antigravity_review_repo/data/cache/hub_scan"
syms=["AAPL","MSFT","NVDA"]
series={}; hashes={}
for s in syms:
    p=os.path.join(base,s+"_1d.csv")
    hashes[s]=hashlib.sha256(open(p,'rb').read()).hexdigest()
    rows=list(csv.DictReader(open(p)))
    series[s]={r["date"]:float(r["adjclose"]) for r in rows}
dates=sorted(set.intersection(*[set(v.keys()) for v in series.values()]))[-2520:]
closes=np.array([[series[s][d] for d in dates] for s in syms],dtype=float)
logret=np.diff(np.log(closes),axis=1)
n=len(dates)
legs_all=[10,20,30,50,100,200]
configs=[(l,) for l in legs_all]+list(itertools.combinations(legs_all,2))
def stream(cfg):
    pos=np.zeros_like(closes)
    for L in cfg:
        sig=np.zeros_like(closes); sig[:,L:]=np.sign(closes[:,L:]-closes[:,:-L]); pos+=sig
    pos=np.sign(pos)
    gross=pos[:,:-1]*logret
    dpos=np.abs(np.diff(pos,axis=1))
    net=gross-0.0006*dpos
    return net.mean(axis=0)
def sharpe(x):
    sd=np.std(x,ddof=1); return float(np.mean(x)/sd) if sd>0 else 0.0
split=int((n-1)*0.70)
streams={cfg:stream(cfg) for cfg in configs+[(20,50,100)]}
trial=[(cfg, sharpe(streams[cfg][:split])) for cfg in configs]
champ_cfg,champ_is=max(trial,key=lambda x:x[1])
oos=streams[champ_cfg][split:]; T=len(oos)
var_trial=float(np.var([v for _,v in trial],ddof=1)); gamma=0.57721; N=len(configs)
sr0=math.sqrt(var_trial)*((1-gamma)*norm.ppf(1-1/N)+gamma*norm.ppf(1-1/(N*math.e)))
sr_obs=sharpe(oos); sk=float(skew(oos)); ku=float(kurtosis(oos,fisher=False))
den=math.sqrt(max(1-sk*sr_obs+(ku-1)/4*sr_obs**2,1e-12))
dsr=float(norm.cdf((sr_obs-sr0)*math.sqrt(T-1)/den))
h1=sharpe(oos[:T//2])*math.sqrt(365); h2=sharpe(oos[T//2:])*math.sqrt(365)
def halves(cfg):
    x=streams[cfg][split:]; tt=len(x)
    return sharpe(x[:tt//2])*math.sqrt(365), sharpe(x[tt//2:])*math.sqrt(365)
rng=np.random.default_rng(39)
means=np.array([oos[rng.integers(0,T,T)].mean() for _ in range(5000)])
ci=[float(np.percentile(means,2.5)*1e4), float(np.percentile(means,97.5)*1e4)]
refs={str(c): round(sharpe(streams[c][split:])*math.sqrt(365),4) for c in [(20,50),(20,50,100)]}
ref_halves={str(c): [round(v,4) for v in halves(c)] for c in [(20,50,100)]}
# bootstrap CI of mean difference champ vs (20,50,100) reference (standing gate context)
ref=streams[(20,50,100)][split:]; diff=oos-ref; Td=len(diff)
rng2=np.random.default_rng(39)
dmeans=np.array([diff[rng2.integers(0,Td,Td)].mean() for _ in range(5000)])
dci=[float(np.percentile(dmeans,2.5)*1e4), float(np.percentile(dmeans,97.5)*1e4)]
out={"cfg":list(champ_cfg),"N":N,"T":T,"sr_obs_daily":sr_obs,"sr_obs_ann":sr_obs*math.sqrt(365),"sr0":sr0,"var_trial":var_trial,"skew":sk,"kurt_raw":ku,"DSR":dsr,"H1_ann":h1,"H2_ann":h2,"bootCI_bps":ci,"mean_bps":float(oos.mean()*1e4),"trial_IS_daily_SR":[v for _,v in trial],"configs":[list(c) for c in configs],"refs_annSR":refs,"ref_halves":ref_halves,"diff_vs_ref_bps":float(diff.mean()*1e4),"diff_bootCI_bps":dci,"IS_daily_champ":champ_is,"dates":[dates[0],dates[-1]],"n_bars":n,"split_idx":split,"symbols":syms,"input_sha256":hashes,"verdict":"PROVEN" if (dsr>=0.95 and N>=12 and T>=100) else "NOT_PROVEN"}
print(json.dumps(out,indent=1))
json.dump(out,open(r"C:/Users/zerou/diag/strategy_lane/round39_equity_family_dsr.json","w"),indent=1)
