import json, numpy as np

# Load data
d = json.load(open('daily_ohlcv.json'))
syms = d['symbols']
ohl = d['ohlcv']

closes = np.array([[r['close'] for r in ohl[s]] for s in syms], float)
print('Closes shape:', closes.shape)

legs_all = [10, 20, 30, 50, 100, 200]
from itertools import combinations
configs = [(l,) for l in legs_all] + list(combinations(legs_all, 2))
print('Number of configs:', len(configs))

def pos_for(cfg):
    p = np.zeros_like(closes)
    for L in cfg:
        s = np.zeros_like(closes)
        s[:, L:] = np.sign(closes[:, L:] - closes[:, :-L])
        p += s
    return np.sign(p)

def sharpe(x, ddof=1):
    if len(x) <= ddof:
        return 0.0
    sd = np.std(x, ddof=ddof)
    return float(np.mean(x) / sd) if sd > 0 else 0.0

# norm.cdf using math.erf
import math
def norm_cdf(x):
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))

logrets = np.diff(np.log(closes), axis=1)
print('Log rets shape:', logrets.shape)  # (8, 999)

print("\nComputing DSR for first few configs...")

for cfg in configs[:5]:
    pos = pos_for(cfg)
    pos_shifted = pos[:, :-1]  # (8, 999)
    dpos = np.diff(pos, axis=1)  # (8, 999)
    adpos = np.abs(dpos)  # (8, 999)
    net = pos_shifted * logrets - 0.0006 * adpos  # (8, 999)
    
    # IS = first 700 time steps, OOS = last 300 time steps
    # net has 999 time steps. 700 + 300 = 1000 > 999.
    # Using: IS = net[:, :700], OOS = net[:, 700:] -> OOS has 299 time steps
    # But let me try a different approach: the R36 panel is 1000 bars,
    # with IS=700 bars and OOS=300 bars. The returns are 999.
    # Maybe IS returns = net[0:700] and OOS returns = net[700:1000] but net only has 999 entries.
    # So let me try IS = net[:, :700], OOS = net[:, 700:], T=299
    
    IS = net[:, :700]  # (8, 700)
    OOS = net[:, 700:]  # (8, 299)
    T = 299
    
    # Equal-weight OOS returns per time step
    ew_oos = OOS.mean(axis=0)  # (299,)
    oos_daily_mean = np.mean(ew_oos)
    oos_daily_sr = sharpe(ew_oos)
    oos_ann_sr = oos_daily_sr * math.sqrt(365)
    
    # Trial IS daily SRs per config
    IS_daily_srs = []
    for cfg_iter in configs:
        pos_iter = pos_for(cfg_iter)
        pos_shifted_iter = pos_iter[:, :-1]
        dpos_iter = np.diff(pos_iter, axis=1)
        adpos_iter = np.abs(dpos_iter)
        net_iter = pos_shifted_iter * logrets - 0.0006 * adpos_iter
        IS_ret_iter = net_iter[:, :700]
        ew_IS = IS_ret_iter.mean(axis=0)  # (700,)
        IS_daily_sr = sharpe(ew_IS)
        IS_daily_srs.append(IS_daily_sr)
    
    trial_srs = IS_daily_srs
    var_trial = np.var(trial_srs, ddof=1)
    N = len(configs)  # 21
    
    # sr0 approximation
    z1 = 1.67  # norm.ppf(20/21)
    z2 = 0.94  # norm.ppf(1-1/(21*e))
    sr0 = math.sqrt(var_trial) * ((1 - 0.57721) * z1 + 0.57721 * z2)
    sr0_ann = sr0 * math.sqrt(365)
    sro_ann = oos_ann_sr
    
    # OOS skew and kurtosis
    ew_oos_flat = OOS.mean(axis=0)  # (299,)
    mean_ew = np.mean(ew_oos_flat)
    std_ew = np.std(ew_oos_flat, ddof=1)
    if std_ew > 0:
        sk = float(np.mean(((ew_oos_flat - mean_ew) / std_ew) ** 3))
        ku = float(np.mean(((ew_oos_flat - mean_ew) / std_ew) ** 4))
    else:
        sk = 0.0
        ku = 0.0
    
    # DSR formula: norm.cdf((sro_daily - sr0_daily) * sqrt(T-1) / sqrt(1 - sk*sro_daily + (ku-1)/4 * sro_daily^2))
    # Using daily SRs consistently
    sro_daily = oos_daily_sr  # daily SR
    sr0_daily = sr0  # daily null threshold (already in daily terms from the var_trial which is daily SR variance)
    
    denom = math.sqrt(max(0, 1 - sk * sro_daily + (ku - 1) / 4 * sro_daily ** 2))
    num = (sro_daily - sr0_daily) * math.sqrt(T - 1)
    DSR = norm_cdf(num / denom) if denom > 0 else 0.0
    
    print(f"Config {cfg}: DSR={DSR:.6f}, T={T}, sr0_daily={sr0_daily:.6f}, sro_daily={sro_daily:.6f}, oos_ann_sr={oos_ann_sr:.6f}")
    print(f"  var_trial={var_trial:.6f}, sk={sk:.6f}, ku={ku:.6f}")

print("\nDone. Compare DSR to R36 stored value of 0.6324.")
