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
closes=np.array([[series[s][d] for d in dates] for s in syms],float)
n=len(dates); COST=6e-4
legs_all=[10,20,30,50,100,200]; configs=[(l,) for l in legs_all]+list(itertools.combinations(legs_all,2))+[(20,50,100)]
def build(legs, start_frac, end_frac=None):
    # returns portfolio stream for bars i in [k, n-2] (lane style), w=mean sign, warmup maxleg
    k=int(n*start_frac); end=n-1 if end_frac is None else int(n*end_frac)
    per=[]
    for si in range(len(syms)):
        c=closes[si]; r=c[1:]/c[:-1]-1
        w=np.zeros(n)
        for i in range(max(legs),n):
            w[i]=np.mean([np.sign(c[i]/c[i-L]-1) for L in legs])
        prev=0.0; p=[]
        for i in range(k,end-1):
            p.append(w[i]*r[i]-abs(w[i]-prev)*COST); prev=w[i]
        per.append(np.array(p))
    return np.mean(np.array(per),axis=0)
def build_full(legs):
    # IS selection stream: flat start at 0? Lane gate builds OOS only with prev=0 at k. For IS, use build(legs,0,0.70) prev=0 at 0
    return build(legs,0.0,0.70)
def sharpe(x): return float(np.mean(x)/np.std(x,ddof=1))
def dsr_of(cfg_list):
    trial=[(c,sharpe(build_full(c))) for c in cfg_list]
    champ,ch_is=max(trial,key=lambda x:x[1])
    oos=build(list(champ),0.70); T=len(oos)
    var=float(np.var([v for _,v in trial],ddof=1)); N=len(cfg_list)
    sr0=math.sqrt(var)*((1-0.57721)*norm.ppf(1-1/N)+0.57721*norm.ppf(1-1/(N*math.e)))
    sro=sharpe(oos); dsr=float(norm.cdf((sro-sr0)*math.sqrt(T-1)/math.sqrt(1-skew(oos)*sro+(kurtosis(oos,fisher=False)-1)/4*sro**2)))
    rng=np.random.default_rng(37); means=np.array([oos[rng.integers(0,T,T)].mean() for _ in range(5000)])
    return {"cfg":list(champ),"IS_daily":ch_is,"OOS_ann":sro*math.sqrt(365),"T":T,"sr0":sr0,"DSR":dsr,"H1":sharpe(oos[:T//2])*math.sqrt(365),"H2":sharpe(oos[T//2:])*math.sqrt(365),"bootCI_bps":[float(np.percentile(means,2.5)*1e4),float(np.percentile(means,97.5)*1e4)],"mean_bps":float(oos.mean()*1e4),"skew":float(skew(oos)),"kurt":float(kurtosis(oos,fisher=False))}
fam=configs[:21]
res=dsr_of(fam)
res["refs"]={str(c):sharpe(build(list(c),0.70))*math.sqrt(365) for c in [(20,50),(20,50,100)]}
print(json.dumps(res,indent=1))
json.dump(res,open(r"C:/Users/zerou/diag/strategy_lane/round37_etf_lane_variant.json","w"),indent=1)
