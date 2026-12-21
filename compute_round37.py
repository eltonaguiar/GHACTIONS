import csv, os, json, math, itertools
import numpy as np
from scipy.stats import norm, skew, kurtosis
base=r"C:/Users/zerou/AppData/Local/hermes/cache/scratch/antigravity_review_repo/data/cache/hub_scan"
syms=["SPY","QQQ","IWM","GLD","IEF","BIL","XLB","XLE","XLF","XLI","XLK","XLP","XLU","XLV","XLY"]
series={}
for s in syms:
    rows=list(csv.DictReader(open(os.path.join(base,s+"_1d.csv"))))
    series[s]={r["date"]:float(r["adjclose"]) for r in rows}
dates=sorted(set.intersection(*[set(v.keys()) for v in series.values()]))[-2520:]
closes=np.array([[series[s][d] for d in dates] for s in syms],dtype=float)
logret=np.diff(np.log(closes),axis=1)
n=len(dates)
legs_all=[10,20,30,50,100,200]
configs=[(l,) for l in legs_all]+list(itertools.combinations(legs_all,2))
def stream(cfg, closes, logret):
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
streams={cfg:stream(cfg,closes,logret) for cfg in configs+[(20,50,100)]}
trial=[(cfg, sharpe(streams[cfg][:split])) for cfg in configs]
champ_cfg,champ_is=max(trial,key=lambda x:x[1])
oos=streams[champ_cfg][split:]; T=len(oos)
var_trial=float(np.var([v for _,v in trial],ddof=1)); gamma=0.57721; N=len(configs)
sr0=math.sqrt(var_trial)*((1-gamma)*norm.ppf(1-1/N)+gamma*norm.ppf(1-1/(N*math.e)))
sr_obs=sharpe(oos); sk=float(skew(oos)); ku=float(kurtosis(oos,fisher=False))
dsr=float(norm.cdf((sr_obs-sr0)*math.sqrt(T-1)/math.sqrt(1-sk*sr_obs+(ku-1)/4*sr_obs**2)))
h1=sharpe(oos[:T//2])*math.sqrt(365); h2=sharpe(oos[T//2:])*math.sqrt(365)
rng=np.random.default_rng(37)
means=np.array([oos[rng.integers(0,T,T)].mean() for _ in range(5000)])
ci=[float(np.percentile(means,2.5)*1e4), float(np.percentile(means,97.5)*1e4)]
refs={str(c): round(sharpe(streams[c][split:])*math.sqrt(365),4) for c in [(20,50),(20,50,100)]}
out={"cfg":list(champ_cfg),"N":N,"T":T,"sr_obs_daily":sr_obs,"sr_obs_ann":sr_obs*math.sqrt(365),"sr0":sr0,"var_trial":var_trial,"skew":sk,"kurt_raw":ku,"DSR":dsr,"H1_ann":h1,"H2_ann":h2,"bootCI_bps":ci,"mean_bps":float(oos.mean()*1e4),"trial_IS_daily_SR":[v for _,v in trial],"configs":[list(c) for c in configs],"refs_annSR":refs,"IS_daily_champ":champ_is,"dates":[dates[0],dates[-1]],"n_bars":n,"split_idx":split,"symbols":syms}
print(json.dumps(out,indent=1))
json.dump(out,open(r"C:/Users/zerou/diag/strategy_lane/round37_etf_family_dsr.json","w"),indent=1)
# validation vs round36
d=json.load(open(r"C:/Users/zerou/diag/strategy_lane/daily_ohlcv.json"))
csyms=d["symbols"]; ohl=d["ohlcv"]
# ohlcv format inspect first
print("ohlcv type", type(ohl), list(ohl.keys())[:3] if isinstance(ohl,dict) else str(ohl)[:300])
