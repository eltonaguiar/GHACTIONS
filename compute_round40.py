import csv, os, json, math, itertools, hashlib
import numpy as np
from scipy.stats import norm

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
def ann(x): return sharpe(x)*math.sqrt(365)

champ=(100,200); ref=(20,50,100)
sc=stream(champ); sr=stream(ref)
splits=[0.50,0.60,0.70,0.80]
rows=[]; allpass=True; validation=None
for s in splits:
    k=int((n-1)*s)
    co=sc[k:]; ro=sr[k:]; T=len(co); diff=co-ro
    h1c,h1r=ann(co[:T//2]),ann(ro[:T//2])
    h2c,h2r=ann(co[T//2:]),ann(ro[T//2:])
    rng=np.random.default_rng(40)
    dm=np.array([diff[rng.integers(0,T,T)].mean() for _ in range(5000)])
    ci=[float(np.percentile(dm,2.5)*1e4), float(np.percentile(dm,97.5)*1e4)]
    c1=ann(co)>ann(ro); c2=(h1c>h1r) and (h2c>h2r); c3=ci[0]>0; c4=T>=100
    ok=c1 and c2 and c3 and c4
    allpass = allpass and ok
    if abs(s-0.70)<1e-9:
        validation={"champ_ann":ann(co),"ref_ann":ann(ro),
                    "exp_champ":0.3334829654425069,"exp_ref":-0.4043,
                    "pass": abs(ann(co)-0.3334829654425069)<1e-3 and abs(ann(ro)+0.4043)<1e-3}
    rows.append({"s":s,"n_oos":T,"champ_ann":ann(co),"ref_ann":ann(ro),
                 "h1_champ":h1c,"h1_ref":h1r,"h2_champ":h2c,"h2_ref":h2r,
                 "diff_bps":float(diff.mean()*1e4),"bootCI_bps":ci,
                 "c1":bool(c1),"c2":bool(c2),"c3":bool(c3),"c4":bool(c4),"pass":bool(ok)})

out={"round":40,"item":"equity (3-name) sign-vote split-fraction stability",
     "challenger":list(champ),"base":list(ref),"splits":splits,"rows":rows,
     "n_bars":n,"dates":[dates[0],dates[-1]],"symbols":syms,"input_sha256":hashes,
     "validation_s070":validation,"verdict":"PROVEN_ROBUST" if allpass else "NOT_ROBUST"}
print(json.dumps(out,indent=1))
json.dump(out,open(r"C:/Users/zerou/diag/strategy_lane/round40_equity_split_stability.json","w"),indent=1)
