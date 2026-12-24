"""Round 59 - selection accounting under the honest trial count.
Pre-registered: PREREG_round59_selection_accounting.md (commit 396a34eb), before any number here.
No tuning, no new trials: DSR ladder (N=15/21/835/119879) + CSCV PBO (S=16) for the frozen
sign-vote momentum family, config (20,), on three universes.
"""
import json, math, itertools, datetime
import numpy as np
from scipy.stats import norm

ROOT = 'C:/Users/zerou/repos/strategy_lane'
REPO = 'C:/Users/zerou/repos/antigravity_review_Nov192026'
LEGS = [10, 20, 30, 40, 50]
CONFIGS = [(l,) for l in LEGS] + list(itertools.combinations(LEGS, 2))
BEST = (20,)
COST = 0.0006
GAMMA = 0.5772156649015329

def sharpe(x, ddof=1):
    sd = np.std(x, ddof=ddof)
    return float(np.mean(x) / sd) if sd > 0 else 0.0

def load_per_symbol(syms):
    keys = {}
    for s in syms:
        d = json.load(open('%s/daily_ohlcv_%s.json' % (ROOT, s)))
        keys[s] = {b[0]: float(b[4]) for b in d}
    common = sorted(set.intersection(*[set(keys[s]) for s in syms]))
    closes = np.array([[keys[s][t] for t in common] for s in syms], float)
    return closes, common

def load_panel(fn, syms):
    panel = json.load(open('%s/%s' % (ROOT, fn)))
    keys = {s: {b[0]: float(b[4]) for b in panel[s]} for s in syms}
    common = sorted(set.intersection(*[set(keys[s]) for s in syms]))
    closes = np.array([[keys[s][t] for t in common] for s in syms], float)
    return closes, common

def nets(closes):
    logrets = np.diff(np.log(closes), axis=1)
    out = {}
    for cfg in CONFIGS:
        p = np.zeros_like(closes)
        for L in cfg:
            s = np.zeros_like(closes)
            s[:, L:] = np.sign(closes[:, L:] - closes[:, :-L])
            p += s
        pos = np.sign(p)
        out[cfg] = pos[:, :-1] * logrets - COST * np.abs(np.diff(pos, axis=1))
    return logrets, out

def dsr_terms(oos):
    m, sd = float(np.mean(oos)), float(np.std(oos, ddof=1))
    sk = float(np.mean(((oos - m) / sd) ** 3))
    ku = float(np.mean(((oos - m) / sd) ** 4))
    return m / sd, sk, ku

def dsr(sro, sk, ku, n_obs, n_trials, var_daily):
    z1 = float(norm.ppf(1 - 1.0 / n_trials))
    z2 = float(norm.ppf(1 - 1.0 / (n_trials * math.e)))
    sr0 = math.sqrt(var_daily) * ((1 - GAMMA) * z1 + GAMMA * z2)
    denom = math.sqrt(max(0.0, 1 - sk * sro + (ku - 1) / 4 * sro ** 2))
    return float(norm.cdf(((sro - sr0) * math.sqrt(n_obs - 1)) / denom)), sr0

def n_star(sro, sk, ku, n_obs, var_daily, target=0.95):
    """largest N with DSR>=target (DSR decreasing in N). None if never reaches target."""
    lo, hi = 2.0, 1e7
    f = lambda N: dsr(sro, sk, ku, n_obs, N, var_daily)[0]
    if f(lo) < target:
        return None
    if f(hi) >= target:
        return float('inf')
    for _ in range(200):
        mid = math.sqrt(lo * hi)
        if f(mid) >= target:
            lo = mid
        else:
            hi = mid
        if hi / lo < 1 + 1e-12:
            break
    return lo

def cscv_pbo(R, S_BLOCKS=16):
    Ncfg, T = R.shape
    blen = T // S_BLOCKS
    Rm = R[:, T - S_BLOCKS * blen:]
    blocks = Rm.reshape(Ncfg, S_BLOCKS, blen)
    means = blocks.mean(axis=2)
    sq = (blocks ** 2).mean(axis=2)
    n_per = np.full(S_BLOCKS, float(blen))
    combos = list(itertools.combinations(range(S_BLOCKS), S_BLOCKS // 2))
    C = np.zeros((len(combos), S_BLOCKS))
    for i, cb in enumerate(combos):
        C[i, list(cb)] = 1.0
    n_is = C @ n_per
    n_oos = blen * S_BLOCKS - n_is
    def sr_from(Csel, n):
        mu = (Csel @ means.T) / n[:, None]
        second = (Csel @ sq.T) / n[:, None]
        var = np.maximum(second - mu ** 2, 1e-18)
        return mu / np.sqrt(var) * math.sqrt(365)
    sr_is = sr_from(C, n_is)
    sr_oos = sr_from(1.0 - C, n_oos)
    best = np.argmax(sr_is, axis=1)
    order = np.argsort(np.argsort(sr_oos, axis=1), axis=1) + 1
    rank_chosen = order[np.arange(len(best)), best]
    pbo = float(np.mean(rank_chosen <= Ncfg / 2.0))
    lam = rank_chosen / (Ncfg + 1.0)
    freq = {}
    for b in best:
        k = str(CONFIGS[b])
        freq[k] = freq.get(k, 0) + 1
    return dict(S_blocks=S_BLOCKS, combos=len(combos), block_bars=blen, bars_used=S_BLOCKS * blen,
                N_configs=Ncfg, PBO=round(pbo, 4),
                mean_lambda=round(float(lam.mean()), 4), median_lambda=round(float(np.median(lam)), 4),
                is_best_freq=dict(sorted(freq.items(), key=lambda kv: -kv[1])[:5]),
                median_oos_sr_of_is_best=round(float(np.median(sr_oos[np.arange(len(best)), best])), 4),
                median_is_sr_of_is_best=round(float(np.median(sr_is[np.arange(len(best)), best])), 4),
                share_is_best_oos_negative=round(float(np.mean(sr_oos[np.arange(len(best)), best] < 0)), 4))

# ---- registry counts (honest N) ----
rows = [json.loads(l) for l in open('%s/docs/trial_registry.jsonl' % REPO)]
N_ENUM = len(rows)
res = [json.loads(l) for l in open('%s/data/edge_rounds/results.jsonl' % REPO)]
N_REPORTED = int(sum((r.get('trials_total') or 0) for r in res))
best_srs = [float(r['best']['sharpe']) for r in res if isinstance(r.get('best'), dict) and r['best'].get('sharpe') is not None]
var_reg_ann = float(np.var(best_srs, ddof=1))
var_reg_daily = var_reg_ann / 365.0
print('registry rows %d  reported trials %d  numeric best-sharpe rows %d' % (N_ENUM, N_REPORTED, len(best_srs)))
print('registry var(annualised best SR) %.6f -> daily %.3e (sd_ann %.3f)' % (var_reg_ann, var_reg_daily, math.sqrt(var_reg_ann)))

N_LADDER = [15, 21, 835, 119879]

universes = []
closes, common = load_per_symbol(['BTCUSDT','ETHUSDT','BNBUSDT','ADAUSDT','DOTUSDT','DOGEUSDT','SOLUSDT','XRPUSDT'])
universes.append(('core8', closes, common, 700))
for label, fn, syms in [
    ('near8_iter94', 'daily_ohlcv_holdout_iter94.json', ['NEARUSDT','AAVEUSDT','RUNEUSDT','LDOUSDT','ALGOUSDT','HBARUSDT','ICPUSDT','POLUSDT']),
    ('apt8_iter93', 'daily_ohlcv_holdout_iter93.json', ['APTUSDT','ARBUSDT','OPUSDT','SUIUSDT','INJUSDT','SEIUSDT','TIAUSDT','PEPEUSDT'])]:
    closes, common = load_panel(fn, syms)
    universes.append((label, closes, common, int((closes.shape[1] - 1) * 0.7)))

out = {'as_of': datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S EST'), 'config': list(BEST), 'cost_bp': 6,
       'prereg': 'PREREG_round59_selection_accounting.md (396a34eb)', 'N_ladder': N_LADDER,
       'registry': dict(rows=N_ENUM, reported_trials=N_REPORTED, numeric_best_sharpe_rows=len(best_srs),
                        var_best_sr_ann=var_reg_ann, var_best_sr_daily=var_reg_daily),
       'universes': {}}

for label, closes, common, split in universes:
    logrets, net = nets(closes)
    T = logrets.shape[1]
    split = max(1, min(int(split), T - 1))
    IS_srs = np.array([sharpe(net[c][:, :split].mean(axis=0)) for c in CONFIGS])
    var_fam = float(np.var(IS_srs, ddof=1))
    oos = net[BEST][:, split:].mean(axis=0)
    sro, sk, ku = dsr_terms(oos)
    ladder = {}
    for N in N_LADDER:
        d, sr0 = dsr(sro, sk, ku, len(oos), N, var_fam)
        ladder[str(N)] = dict(dsr=round(d, 6), sr0_daily=round(sr0, 8), ok=bool(d >= 0.95))
    ladder_regvar = {}
    for N in [835, 119879]:
        d, sr0 = dsr(sro, sk, ku, len(oos), N, var_reg_daily)
        ladder_regvar[str(N)] = dict(dsr=round(d, 6), sr0_daily=round(sr0, 8))
    ns = n_star(sro, sk, ku, len(oos), var_fam)
    R = np.array([net[c].mean(axis=0) for c in CONFIGS], float)
    pbo = cscv_pbo(R, 16)
    out['universes'][label] = dict(
        bars=int(closes.shape[1]), range=[str(datetime.datetime.fromtimestamp(common[0]/1000, datetime.UTC).date()),
                                          str(datetime.datetime.fromtimestamp(common[-1]/1000, datetime.UTC).date())],
        split_index=int(split), n_oos=int(len(oos)),
        oos_ann_sr=round(sro * math.sqrt(365), 4),
        var_trial_family=var_fam, var_trial_sd_daily=round(math.sqrt(var_fam), 6),
        dsr_ladder=ladder, dsr_ladder_registry_var=ladder_regvar,
        n_star_95=(None if ns is None else (round(ns, 3) if ns != float('inf') else 'inf')),
        pbo=pbo)
    print('\n== %s  bars %d split %d n_oos %d  OOS ann SR %.4f' % (label, closes.shape[1], split, len(oos), sro * math.sqrt(365)))
    print('  var_fam %.3e (sd_daily %.6f)' % (var_fam, math.sqrt(var_fam)))
    print('  DSR ladder (family var): ' + '  '.join('N=%s:%.6f' % (k, v['dsr']) for k, v in ladder.items()))
    print('  N* for DSR>=0.95: %s' % out['universes'][label]['n_star_95'])
    print('  DSR (registry var): ' + '  '.join('N=%s:%.6f' % (k, v['dsr']) for k, v in ladder_regvar.items()))
    print('  PBO %.4f  (is-best freq %s)  share_is_best_oos_neg %.4f' % (pbo['PBO'], pbo['is_best_freq'], pbo['share_is_best_oos_negative']))

# ---- verdicts per pre-registered rule ----
r1 = all(out['universes'][u]['dsr_ladder']['835']['ok'] for u in out['universes'])
r2 = all(out['universes'][u]['pbo']['PBO'] < 0.5 for u in out['universes'])
out['verdict'] = dict(R1_dsr_ok_at_N835=bool(r1), R2_pbo_lt_0_5_all=bool(r2),
                      label=('SELECTION_NOT_OVERFIT' if r2 else 'SELECTION_OVERFIT_FLAGGED'),
                      overall='NOT_PROVEN')
json.dump(out, open('%s/round59_selection_accounting.json' % ROOT, 'w'), indent=2)
print('\nR1 (DSR>=0.95 at N=835 all universes): %s' % r1)
print('R2 (PBO<0.5 all universes): %s -> %s' % (r2, out['verdict']['label']))
print('VERDICT: NOT_PROVEN (+%s)' % out['verdict']['label'])
print('wrote round59_selection_accounting.json')
