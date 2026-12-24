import json, math, numpy as np, itertools
from scipy.stats import norm

SYMS = ['BTCUSDT','ETHUSDT','BNBUSDT','ADAUSDT','DOTUSDT','DOGEUSDT','SOLUSDT','XRPUSDT']
closes = []
dates = None
for s in SYMS:
    d = json.load(open('C:/Users/zerou/repos/strategy_lane/daily_ohlcv_%s.json' % s))
    # kline list schema [ts,o,h,l,c,v]
    c = np.array([float(b[4]) for b in d])
    ts = [b[0] for b in d]
    closes.append(c)
    if dates is None: dates = ts
closes = np.array(closes, float)
print('closes shape', closes.shape, 'bars per symbol', set(len(c) for c in closes))

logrets = np.diff(np.log(closes), axis=1)   # (8, T-1)
T = logrets.shape[1]
SPLIT = 700                                  # round54 indexing: IS [:700], OOS [700:]
print('logret cols', T, 'split', SPLIT, 'n_OOS', T-SPLIT)

legs_all = [10,20,30,40,50]
configs = [(l,) for l in legs_all] + list(itertools.combinations(legs_all,2))
print('n_configs', len(configs))

def pos_for(cfg):
    p = np.zeros_like(closes)
    for L in cfg:
        s = np.zeros_like(closes)
        s[:, L:] = np.sign(closes[:, L:] - closes[:, :-L])
        p += s
    return np.sign(p)

def net_for(cfg):
    pos = pos_for(cfg)
    net = pos[:, :-1]*logrets - 0.0006*np.abs(np.diff(pos, axis=1))
    return net  # (8, T)

def sharpe(x, ddof=1):
    sd = np.std(x, ddof=ddof)
    return float(np.mean(x)/sd) if sd > 0 else 0.0

def sr_ann(x): return sharpe(x)*math.sqrt(365)

# ---- DSR family (reproduce round 54) ----
nets = {cfg: net_for(cfg) for cfg in configs}
IS_srs = {cfg: sharpe(nets[cfg][:, :SPLIT].mean(axis=0)) for cfg in configs}
trial = np.array([IS_srs[c] for c in configs])
var_trial = float(np.var(trial, ddof=1))
N = len(configs)
z1 = float(norm.ppf(1-1.0/N)); z2 = float(norm.ppf(1-1.0/(N*math.e)))
sr0_lit = math.sqrt(var_trial)*((1-0.57721)*z1 + 0.57721*z2)
sr0_r54 = math.sqrt(var_trial)*((1-0.57721)*1.67 + 0.57721*0.94)  # round54 literals
print('var_trial %.8f sr0_lit %.8f sr0_r54lit %.8f' % (var_trial, sr0_lit, sr0_r54))

def dsr_of(oos, sr0):
    m, sd = float(np.mean(oos)), float(np.std(oos, ddof=1))
    sk = float(np.mean(((oos-m)/sd)**3)); ku = float(np.mean(((oos-m)/sd)**4))
    sro = m/sd
    denom = math.sqrt(max(0.0, 1 - sk*sro + (ku-1)/4*sro**2))
    return float(norm.cdf(((sro-sr0)*math.sqrt(len(oos)-1))/denom)), sro, sk, ku

dsr_tab = []
for cfg in configs:
    oos = nets[cfg][:, SPLIT:].mean(axis=0)
    d_lit, sro, sk, ku = dsr_of(oos, sr0_lit)
    d_r54, _, _, _ = dsr_of(oos, sr0_r54)
    dsr_tab.append(dict(cfg=cfg, dsr=round(d_lit,6), dsr_r54consts=round(d_r54,6),
                        oos_ann_sr=round(sro*math.sqrt(365),4), n_oos=len(oos)))
dsr_tab.sort(key=lambda r: r['dsr'], reverse=True)
print('TOP5 by DSR (N=%d honest quantiles):' % N)
for r in dsr_tab[:5]: print('  ', r)

BEST = (20,)
oos_cfg = nets[BEST][:, SPLIT:].mean(axis=0)
# base: EW buy-and-hold, no cost
base = logrets[:, SPLIT:].mean(axis=0)
n_oos = len(oos_cfg)
print('\nn_OOS', n_oos)

# 1) OOS SR vs base
cfg_sr, base_sr = sr_ann(oos_cfg), sr_ann(base)
print('OOS ann SR cfg %.4f base %.4f -> crit1 %s' % (cfg_sr, base_sr, cfg_sr>base_sr))

# 2) disjoint contiguous halves
h = n_oos//2
h1c, h1b = sr_ann(oos_cfg[:h]), sr_ann(base[:h])
h2c, h2b = sr_ann(oos_cfg[h:]), sr_ann(base[h:])
c2 = (h1c>h1b) and (h2c>h2b)
print('half1 n=%d cfg %.4f base %.4f | half2 n=%d cfg %.4f base %.4f -> crit2 %s'
      % (h,h1c,h1b,n_oos-h,h2c,h2b,c2))

# 3) paired bootstrap 5000 draws
rng = np.random.default_rng(55)
diff = oos_cfg - base
B = 5000
idx = rng.integers(0, n_oos, size=(B, n_oos))
means = diff[idx].mean(axis=1)
lo, hi = np.percentile(means, [2.5, 97.5])
p_le0 = float(np.mean(means <= 0))
c3 = (lo > 0) or (hi < 0)
print('bootstrap mean diff %+.2f bp/day t=%.3f CI [%+.2f, %+.2f] bp p_le0=%.4f -> crit3 %s'
      % (diff.mean()*1e4, diff.mean()/ (diff.std(ddof=1)/math.sqrt(n_oos)), lo*1e4, hi*1e4, p_le0, c3))
c4 = n_oos >= 100
best_dsr = [r for r in dsr_tab if r['cfg']==BEST][0]
c5 = best_dsr['dsr'] >= 0.95
print('DSR(%s)=%.6f -> crit5 %s' % (str(BEST), best_dsr['dsr'], c5))

# fragility gate
tot = float(oos_cfg.sum())
srt = np.sort(oos_cfg)
drop5 = float(tot - srt[-5:].sum())
print('\nFragility: OOS total %.4f%%  drop-top5 %.4f%%  median day %+.1f bp'
      % (tot*100, drop5*100, np.median(oos_cfg)*1e4))
loo = {}
for i,s in enumerate(SYMS):
    loo[s] = round(float(nets[BEST][:, SPLIT:].mean(axis=0).sum()*0), 6)  # placeholder replaced below
# proper LOO: recompute portfolio with symbol dropped (rule unchanged)
loo = {}
for i,s in enumerate(SYMS):
    keep = [j for j in range(len(SYMS)) if j!=i]
    p = pos_for(BEST)[:, :-1]*logrets - 0.0006*np.abs(np.diff(pos_for(BEST), axis=1))
    sub = p[keep][:, SPLIT:].mean(axis=0)
    loo[s] = dict(oos_sr_ann=round(sr_ann(sub),4), total_pct=round(float(sub.sum())*100,3))
for s,v in loo.items(): print('  LOO drop %-8s SR %.4f total %+.3f%%' % (s, v['oos_sr_ann'], v['total_pct']))
frag_ok = (drop5 > 0) and all(v['total_pct'] > 0 for v in loo.values())
print('fragility gate %s' % ('PASS' if frag_ok else 'FAIL'))

all_pass = all([cfg_sr>base_sr, c2, c3, c4, c5])
verdict = 'PROVEN' if (all_pass and frag_ok) else ('NOT_PROVEN' + ('' if frag_ok else ' / FRAGILE'))
print('\nVERDICT:', verdict)

out = dict(as_of='2026-12-24 02:55 EST', data=dict(symbols=SYMS, bars=int(closes.shape[1]),
      range=[str(dates[0]), str(dates[-1])], split_index=SPLIT, n_oos=int(n_oos)),
      dsr_family=dict(n_configs=N, var_trial=var_trial, sr0_daily=round(sr0_lit,8), top5=dsr_tab[:5]),
      best_cfg=list(BEST), crit1=dict(cfg_sr=round(cfg_sr,4), base_sr=round(base_sr,4), ok=bool(cfg_sr>base_sr)),
      crit2=dict(h1=[round(h1c,4),round(h1b,4)], h2=[round(h2c,4),round(h2b,4)], ok=bool(c2)),
      crit3=dict(mean_bp=round(float(diff.mean())*1e4,3), ci_bp=[round(float(lo)*1e4,3),round(float(hi)*1e4,3)],
                 p_le0=p_le0, draws=B, seed=55, ok=bool(c3)),
      crit4=dict(n_oos=int(n_oos), ok=bool(c4)),
      crit5=dict(dsr=best_dsr['dsr'], ok=bool(c5)),
      fragility=dict(total_pct=round(tot*100,3), drop_top5_pct=round(drop5*100,3),
                     median_day_bp=round(float(np.median(oos_cfg))*1e4,2), loo=loo, ok=bool(frag_ok)),
      verdict=verdict)
json.dump(out, open('round55_complete_criteria.json','w'), indent=2)
print('wrote round55_complete_criteria.json')
