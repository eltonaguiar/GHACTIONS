import json, math, numpy as np
from scipy.stats import norm

SYMS = ['NEARUSDT','AAVEUSDT','RUNEUSDT','LDOUSDT','ALGOUSDT','HBARUSDT','ICPUSDT','POLUSDT']
panel = json.load(open('daily_ohlcv_holdout_iter94.json'))
# common date axis on open-time ms
keys = {s: {b[0]: float(b[4]) for b in panel[s]} for s in SYMS}
common = sorted(set.intersection(*[set(keys[s]) for s in SYMS]))
closes = np.array([[keys[s][t] for t in common] for s in SYMS], float)
print('bars', len(common), 'symbols', len(SYMS))
import datetime
print('range', datetime.datetime.fromtimestamp(common[0]/1000, datetime.UTC).date(),
      datetime.datetime.fromtimestamp(common[-1]/1000, datetime.UTC).date())
print('bars per symbol', {s: len(panel[s]) for s in SYMS})

L = 20
logrets = np.diff(np.log(closes), axis=1)          # (8, T-1)
pos = np.zeros_like(closes)
pos[:, L:] = np.sign(closes[:, L:] - closes[:, :-L])
net = pos[:, :-1]*logrets - 0.0006*np.abs(np.diff(pos, axis=1))   # (8, T-1)
base_all = logrets
T = net.shape[1]

def sharpe(x, ddof=1):
    sd = np.std(x, ddof=ddof)
    return float(np.mean(x)/sd) if sd > 0 else 0.0
def sr_ann(x): return sharpe(x)*math.sqrt(365)
def blk(x): return float(np.mean(x)), float(np.std(x, ddof=1)), sr_ann(x), float(np.sum(x))

def evaluate(split, label):
    oos = net[:, split:].mean(axis=0)
    base = base_all[:, split:].mean(axis=0)
    n = len(oos)
    out = dict(label=label, split=split, n_oos=int(n))
    out['oos_sr'] = round(sr_ann(oos),4); out['base_sr'] = round(sr_ann(base),4)
    out['c1'] = bool(sr_ann(oos) > sr_ann(base))
    h = n//2
    out['half1'] = dict(n=int(h), cfg=round(sr_ann(oos[:h]),4), base=round(sr_ann(base[:h]),4))
    out['half2'] = dict(n=int(n-h), cfg=round(sr_ann(oos[h:]),4), base=round(sr_ann(base[h:]),4))
    out['c2'] = bool(sr_ann(oos[:h])>sr_ann(base[:h]) and sr_ann(oos[h:])>sr_ann(base[h:]))
    rng = np.random.default_rng(56)
    diff = oos-base
    B=5000
    idx = rng.integers(0,n,size=(B,n))
    means = diff[idx].mean(axis=1)
    lo,hi = np.percentile(means,[2.5,97.5])
    out['boot'] = dict(mean_bp=round(float(diff.mean()*1e4),2),
        t=round(float(diff.mean()/(diff.std(ddof=1)/math.sqrt(n))),3),
        ci_lo_bp=round(float(lo*1e4),2), ci_hi_bp=round(float(hi*1e4),2),
        p_le0=round(float(np.mean(means<=0)),4))
    out['c3'] = bool(lo>0 or hi<0)
    out['c4'] = bool(n>=100)
    tot = float(oos.sum())
    srt = np.sort(oos); drop5 = float(tot - srt[-5:].sum())
    out['oos_total_pct'] = round(tot*100,3)
    out['drop_top5_pct'] = round(drop5*100,3)
    out['median_day_bp'] = round(float(np.median(oos)*1e4),2)
    out['pos_day_rate'] = round(float(np.mean(oos>0)),4)
    loo = {}
    for i,s in enumerate(SYMS):
        m = [j for j in range(len(SYMS)) if j!=i]
        lo = net[m, split:].mean(axis=0)
        loo[s] = dict(sr=round(sr_ann(lo),4), total_pct=round(float(lo.sum())*100,3),
                      ex_top5_pct=round(float(lo.sum()-np.sort(lo)[-5:].sum())*100,3))
    out['loo'] = loo
    out['loo_all_positive'] = bool(all(v['total_pct']>0 for v in loo.values()))
    out['c5'] = bool(drop5>0 and out['loo_all_positive'])
    out['all_pass'] = bool(out['c1'] and out['c2'] and out['c3'] and out['c4'] and out['c5'])
    return out

res = {}
res['primary_70_30'] = evaluate(int(T*0.7), 'primary 70/30')
res['secondary_split700'] = evaluate(700, 'secondary fixed 700 (descriptive)')
res['meta'] = dict(symbols=SYMS, bars=len(common), T_ret=T,
    range=[str(datetime.datetime.fromtimestamp(common[0]/1000, datetime.UTC).date()),
           str(datetime.datetime.fromtimestamp(common[-1]/1000, datetime.UTC).date())],
    config=[20], cost_bp=6, seed=56, draws=5000)

for k in ['primary_70_30','secondary_split700']:
    r = res[k]
    print('\n==', r['label'], 'split', r['split'], 'n_oos', r['n_oos'])
    print(' OOS SR %.4f vs base %.4f  c1=%s' % (r['oos_sr'], r['base_sr'], r['c1']))
    print(' half1 cfg %.4f base %.4f | half2 cfg %.4f base %.4f  c2=%s' %
          (r['half1']['cfg'], r['half1']['base'], r['half2']['cfg'], r['half2']['base'], r['c2']))
    print(' boot', r['boot'], 'c3=%s' % r['c3'])
    print(' n>=100 c4=%s' % r['c4'])
    print(' total %.2f%% drop-top5 %.2f%% median %+.1fbp posday %.3f c5=%s' %
          (r['oos_total_pct'], r['drop_top5_pct'], r['median_day_bp'], r['pos_day_rate'], r['c5']))
    print(' LOO', {s:(v['sr'],v['total_pct']) for s,v in r['loo'].items()})
    print(' ALL PASS =', r['all_pass'])
json.dump(res, open('round56_universe_transfer.json','w'), indent=2)
print('\nwrote round56_universe_transfer.json')
