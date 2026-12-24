import json, math, numpy as np, datetime

CORE = ['BTCUSDT','ETHUSDT','BNBUSDT','ADAUSDT','DOTUSDT','DOGEUSDT','SOLUSDT','XRPUSDT']
NEAR = ['NEARUSDT','AAVEUSDT','RUNEUSDT','LDOUSDT','ALGOUSDT','HBARUSDT','ICPUSDT','POLUSDT']
APT  = ['APTUSDT','ARBUSDT','OPUSDT','SUIUSDT','INJUSDT','SEIUSDT','TIAUSDT','PEPEUSDT']
COSTS = [0.0, 0.0006, 0.0010, 0.0015, 0.0020]
L = 20

def load_kline_files(syms):
    keys = {}
    for s in syms:
        d = json.load(open('daily_ohlcv_%s.json' % s))
        keys[s] = {b[0]: float(b[4]) for b in d}
    return keys

def load_panel(path, syms):
    p = json.load(open(path))
    return {s: {b[0]: float(b[4]) for b in p[s]} for s in syms}

def build(keys, syms):
    common = sorted(set.intersection(*[set(keys[s]) for s in syms]))
    closes = np.array([[keys[s][t] for t in common] for s in syms], float)
    return common, closes

def sharpe(x):
    sd = np.std(x, ddof=1); return float(np.mean(x)/sd) if sd > 0 else 0.0
def sr_ann(x): return sharpe(x)*math.sqrt(365)

def nets(closes, cost):
    logrets = np.diff(np.log(closes), axis=1)
    pos = np.zeros_like(closes); pos[:, L:] = np.sign(closes[:, L:] - closes[:, :-L])
    net = pos[:, :-1]*logrets - cost*np.abs(np.diff(pos, axis=1))
    return net, logrets

def oos_stats(net, base_all, split, seed):
    oos = net[:, split:].mean(axis=0); base = base_all[:, split:].mean(axis=0)
    n = len(oos)
    h = n//2
    rng = np.random.default_rng(seed); diff = oos-base; B = 5000
    idx = rng.integers(0, n, size=(B, n)); means = diff[idx].mean(axis=1)
    lo, hi = np.percentile(means, [2.5, 97.5])
    srt = np.sort(oos)
    return dict(split=int(split), n_oos=int(n),
        oos_sr=round(sr_ann(oos),4), base_sr=round(sr_ann(base),4),
        oos_total_pct=round(float(oos.sum())*100,3),
        half1_cfg=round(sr_ann(oos[:h]),4), half1_base=round(sr_ann(base[:h]),4),
        half2_cfg=round(sr_ann(oos[h:]),4), half2_base=round(sr_ann(base[h:]),4),
        mean_bp=round(float(oos.mean()*1e4),2),
        boot_ci_lo_bp=round(float(lo*1e4),2), boot_ci_hi_bp=round(float(hi*1e4),2),
        p_le0=round(float(np.mean(means<=0)),4),
        drop_top5_pct=round(float(oos.sum()-srt[-5:].sum())*100,3),
        median_day_bp=round(float(np.median(oos)*1e4),2),
        pos_day_rate=round(float(np.mean(oos>0)),4))

UNIV = [
  ('core8', CORE, None),
  ('near8_iter94', NEAR, 'daily_ohlcv_holdout_iter94.json'),
  ('apt8_iter93', APT, 'daily_ohlcv_holdout_iter93.json'),
]
res = {'config': [20], 'costs_bp': [0,6,10,15,20], 'seed': 58, 'draws': 5000, 'universes': {}}

for name, syms, panel in UNIV:
    keys = load_kline_files(syms) if panel is None else load_panel(panel, syms)
    common, closes = build(keys, syms)
    T = closes.shape[1]-1
    rng_s, rng_e = (str(datetime.datetime.fromtimestamp(common[0]/1000, datetime.UTC).date()),
                    str(datetime.datetime.fromtimestamp(common[-1]/1000, datetime.UTC).date()))
    print('\n##### %s  symbols %d  bars %d  %s..%s' % (name, len(syms), len(common), rng_s, rng_e))
    u = dict(symbols=syms, bars=len(common), range=[rng_s, rng_e], by_cost={})
    primary_split = int(T*0.7)
    for c in COSTS:
        net, base_all = nets(closes, c)
        p = oos_stats(net, base_all, primary_split, 58)
        u['by_cost']['%dbp' % round(c*1e4)] = {'primary_70_30': p, 'full_sr': round(sr_ann(net.mean(axis=0)),4)}
        print(' %2dbp  full_sr %6.4f | OOS SR %6.4f vs base %6.4f | mean %+7.2fbp | CI [%+8.2f,%+8.2f] | tot %+7.2f%% drop5 %+8.2f%%'
              % (round(c*1e4), u['by_cost']['%dbp'%round(c*1e4)]['full_sr'], p['oos_sr'], p['base_sr'],
                 p['mean_bp'], p['boot_ci_lo_bp'], p['boot_ci_hi_bp'], p['oos_total_pct'], p['drop_top5_pct']))
    # descriptive fixed-700 where axis allows
    if T > 700:
        net10, base_all = nets(closes, 0.0010)
        u['fixed700_10bp'] = oos_stats(net10, base_all, 700, 58)
    # pre-registered verdict at 10bp
    s6 = u['by_cost']['6bp']['primary_70_30']; s10 = u['by_cost']['10bp']['primary_70_30']
    c1 = s10['oos_sr'] > s10['base_sr']
    c2 = s10['mean_bp'] > 0
    c3 = (s6['oos_sr'] != 0 and s10['oos_sr'] >= 0.5*s6['oos_sr'])
    u['verdict_10bp'] = dict(C1_oos_beats_base=bool(c1), C2_mean_positive=bool(c2),
                             C3_no_cliff=bool(c3), ratio=round(s10['oos_sr']/s6['oos_sr'],4) if s6['oos_sr'] else None,
                             pass_all=bool(c1 and c2 and c3))
    print(' 10bp gate: C1 %s C2 %s C3 %s (ratio %.3f) -> %s'
          % (c1, c2, c3, (s10['oos_sr']/s6['oos_sr'] if s6['oos_sr'] else float('nan')),
             'ROBUST' if (c1 and c2 and c3) else 'FRAGILE'))
    res['universes'][name] = u

allrobust = all(v['verdict_10bp']['pass_all'] for v in res['universes'].values())
res['final_verdict'] = 'COST_ROBUST' if allrobust else 'COST_FRAGILE'
print('\nFINAL VERDICT (all three universes must pass at 10bp):', res['final_verdict'])
json.dump(res, open('round58_cost_sensitivity.json','w'), indent=2)
print('wrote round58_cost_sensitivity.json')
