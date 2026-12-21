import json, math, itertools
import numpy as np
from scipy.stats import norm, skew, kurtosis
d=json.load(open(r"C:/Users/zerou/diag/strategy_lane/daily_ohlcv.json"))
csyms=d["symbols"]; ohl=d["ohlcv"]
print(csyms, type(ohl[csyms[0]]), str(ohl[csyms[0]])[:200])
# assume list of rows/bars
def getcloses(s):
    b=ohl[s]
    if isinstance(b,list):
        row=b[0]
        print(s,"row",row)
        # try keys
        if isinstance(row,dict): return np.array([r.get("close") or r.get("c") for r in b],float)
        return np.array([r[4] for r in b],float)
    raise SystemExit(b)
closes=np.array([getcloses(s) for s in csyms],float)
print(closes.shape)
logret=np.diff(np.log(closes),axis=1); n=closes.shape[1]
legs_all=[10,20,30,50,100,200]; configs=[(l,) for l in legs_all]+list(itertools.combinations(legs_all,2))
def stream(cfg):
    pos=np.zeros_like(closes)
    for L in cfg:
        sig=np.zeros_like(closes); sig[:,L:]=np.sign(closes[:,L:]-closes[:,:-L]); pos+=sig
    pos=np.sign(pos); net=pos[:,:-1]*logret-0.0006*np.abs(np.diff(pos,axis=1)); return net.mean(axis=0)
def sharpe(x): return float(np.mean(x)/np.std(x,ddof=1))
split=int((n-1)*0.7)
streams={c:stream(c) for c in configs}
trial=[(c,sharpe(streams[c][:split])) for c in configs]
champ=max(trial,key=lambda x:x[1]); oos=streams[champ[0]][split:]; T=len(oos)
var=float(np.var([v for _,v in trial],ddof=1)); sr0=math.sqrt(var)*((1-0.57721)*norm.ppf(1-1/21)+0.57721*norm.ppf(1-1/(21*math.e)))
sro=sharpe(oos); dsr=float(norm.cdf((sro-sr0)*math.sqrt(T-1)/math.sqrt(1-skew(oos)*sro+(kurtosis(oos,fisher=False)-1)/4*sro**2)))
print("champ",champ,"T",T,"sr_ann",sro*math.sqrt(365),"sr0",sr0,"DSR",dsr,"target 0.0657/1.2545/0.0468/0.6324")
