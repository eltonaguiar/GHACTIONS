import json, itertools, math
import numpy as np
d=json.load(open(r"C:/Users/zerou/diag/strategy_lane/daily_ohlcv.json"))
csyms=d["symbols"]; ohl=d["ohlcv"]
closes=np.array([[r["close"] for r in ohl[s]] for s in csyms],float)
target=[0.007096580949603519,0.06186489835092745,0.045087541884721805,0.039142203049196383,0.032875313804038825,-0.03446126721263859]
legs=[10,20,30,50,100,200]
def sharpe(x): return float(np.mean(x)/np.std(x,ddof=1)) if len(x)>2 and np.std(x,ddof=1)>0 else 0
for ret_type in ["log","simple"]:
  rets=np.diff(np.log(closes),axis=1) if ret_type=="log" else np.diff(closes,axis=1)/closes[:,:-1]
  for lag in [1,0]:
    for costmode in [0,0.0006,0.0003]:
      for warm in [0,200]:
        vals=[]
        for L in legs:
            sig=np.zeros_like(closes); sig[:,L:]=np.sign(closes[:,L:]-closes[:,:-L])
            if lag==1:
                net=sig[:,:-1]*rets - costmode*np.abs(np.diff(sig,axis=1))
            else:
                net=sig[:,1:]*rets - costmode*np.abs(np.diff(sig,axis=1))
            port=net.mean(axis=0)
            vals.append(sharpe(port[warm:700-warm if warm else 700]))
        err=sum(abs(a-b) for a,b in zip(vals,target))
        print(ret_type,lag,costmode,warm,round(err,4),[round(v,4) for v in vals])
