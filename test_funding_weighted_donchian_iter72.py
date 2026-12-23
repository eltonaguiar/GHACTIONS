# Iteration 71: funding-weighted donchian (frozen harness conventions: weekly rebal, START60, 10bp, dollar-neutral)
import json, os, datetime, math
from collections import defaultdict
from statistics import mean, pstdev

lane = r"C:\Users\zerou\diag\strategy_lane"
UTC = datetime.timezone.utc

ohlcv = json.load(open(os.path.join(lane, "daily_ohlcv.json"), encoding="utf-8"))
funding = json.load(open(os.path.join(lane, "funding_rates_iter16.json"), encoding="utf-8"))
syms = sorted(ohlcv.keys())
dates = [datetime.datetime.fromtimestamp(b[0]/1000, UTC).strftime("%Y-%m-%d") for b in ohlcv[syms[0]]]
N = len(dates)
closes = {s: [float(b[4]) for b in ohlcv[s]] for s in syms}

# daily funding (sum of that day's funding entries) per symbol
fday = {}
for s in syms:
    by = defaultdict(float)
    for e in funding[s]:
        by[datetime.datetime.fromtimestamp(e["fundingTime"]/1000, UTC).strftime("%Y-%m-%d")] += float(e["fundingRate"])
    fday[s] = by

T = 20          # donchian lookback
START60 = 60    # first 60 trading days reserved as in-sample/warmup
COST_BP = 10.0  # per unit gross turnover

ret = {s: [closes[s][i]/closes[s][i-1]-1.0 if closes[s][i-1] > 0 else 0.0 for i in range(N)] for s in syms}

# signal at day i uses data up to i-1 close vs close[i]; position taken from day i+1 open(next-close basis)
sig = {s: [0]*N for s in syms}
for s in syms:
    c = closes[s]
    for i in range(T+1, N):
        hh = max(c[i-T:i]); ll = min(c[i-T:i])  # prior 20 days, excludes day i
        if c[i] > hh: sig[s][i] = 1
        elif c[i] < ll: sig[s][i] = -1

rebal_idx = [i for i in range(START60, N) if datetime.datetime.strptime(dates[i], "%Y-%m-%d").weekday() == 4]
print("rebalances:", len(rebal_idx), "first/last:", dates[rebal_idx[0]], dates[rebal_idx[-1]])

def funding_score(s, di):
    # sum of daily funding over trailing 30 calendar days ending at rebal date,
    # returned in basis points (rate*1e4) to mirror the frozen forward_day_mark convention
    vals = []
    d0 = datetime.datetime.strptime(dates[di], "%Y-%m-%d")
    for k in range(30):
        key = (d0 - datetime.timedelta(days=k)).strftime("%Y-%m-%d")
        v = fday[s].get(key)
        if v is not None:
            vals.append(v)
    return (sum(vals)*10000.0) if vals else 0.0

weights = {s: 0.0 for s in syms}
series = []  # (date, net_ret_bp, turn) daily from START60+1
turnover_total, rebal_count = 0.0, 0
rebal_set = set(rebal_idx)
i = START60
while i < N - 1:
    if i in rebal_set:
        # build weights from signals on day i
        bases = {}
        for s in syms:
            sc = sig[s][i]
            if sc == 0:
                continue
            fs = funding_score(s, i)  # trailing-30d funding in basis points
            # funding-weight: long more when funding negative (getting paid carry),
            # short more when funding positive; ±100% tilt at a 5bp 30d threshold
            tilt = sc * (1.0 + max(-1.0, min(1.0, -sc * fs / 5.0)))
            bases[s] = tilt
        if not bases:
            new_w = {s: 0.0 for s in syms}
        else:
            m = mean(bases.values())
            # dollar-neutral: subtract the mean only from actively traded names; untraded stay flat
            centred = {s: (bases[s] - m if s in bases else 0.0) for s in syms}
            gross = sum(abs(v) for v in centred.values())
            new_w = {s: (centred[s]/gross if gross > 1e-12 else 0.0) for s in syms} if gross > 1e-12 else {s: 0.0 for s in syms}
        turn = sum(abs(new_w[s]-weights[s]) for s in syms)
        cost_ret = -turn * COST_BP / 10000.0
        turnover_total += turn; rebal_count += 1
        weights = new_w
    else:
        cost_ret = 0.0
    day_ret = sum(weights[s]*ret[s][i+1] for s in syms) + cost_ret
    series.append((dates[i+1], day_ret))
    i += 1

rets = [r for _, r in series]
n_oos = len(rets)
ann = math.sqrt(365.0)
sharpe_oos = (mean(rets)/pstdev(rets))*ann if pstdev(rets) > 1e-9 else 0.0

# IS proxy: first 60 days of the tradable series
is_rets = rets[:60]
sharpe_is = (mean(is_rets)/pstdev(is_rets))*ann if len(is_rets) > 2 and pstdev(is_rets) > 1e-9 else 0.0

nav = 1.0; hwm = 1.0; maxdd = 0.0
for r in rets:
    nav *= (1.0 + r)
    hwm = max(hwm, nav)
    maxdd = min(maxdd, nav/hwm - 1.0)

# 5 equal folds across OOS
folds = []
K = 5
step = n_oos // K
for k in range(K):
    seg = rets[k*step:(k+1)*step] if k < K-1 else rets[(K-1)*step:]
    folds.append(round((mean(seg)/pstdev(seg))*ann, 3) if pstdev(seg) > 1e-9 else 0.0)

# EW hold over the same OOS window
ew = [sum(ret[s][i+1] for s in syms)/len(syms) for i in range(START60, N-1)]
sharpe_ew = (mean(ew)/pstdev(ew))*ann if pstdev(ew) > 1e-9 else 0.0

# paired excess vs EW
diffs = [a-b for a, b in zip(rets, ew)]
ex_bp = mean(diffs)*10000.0
sd = pstdev(diffs)
tstat = (mean(diffs)/(sd/math.sqrt(len(diffs)))) if sd > 1e-12 else 0.0
import random
random.seed(71)
B = [mean(random.choices(diffs, k=len(diffs))) for _ in range(2000)]
B_bp = sorted(b*10000.0 for b in B)
ci = (B_bp[int(0.025*len(B_bp))], B_bp[int(0.975*len(B_bp))])
p_le0 = sum(1 for b in B_bp if b <= 0.0)/len(B_bp)

out = {
  "generated": datetime.datetime.now(tz=datetime.timezone(datetime.timedelta(hours=-5))).strftime("%Y-%m-%d %H:%M:%S EST"),
  "iter": 72,
  "hypothesis": "funding-weighted donchian: 20d breakout direction, weight tilted by trailing-30d funding (longs amplified when funding negative), weekly rebal, dollar-neutral, 10bp, START60",
  "members": 8,
  "is_sharpe": round(sharpe_is, 3),
  "oos_sharpe": round(sharpe_oos, 3),
  "oos_mean_bp_day": round(mean(rets)*10000.0, 3),
  "oos_maxdd_pct": round(maxdd*100.0, 2),
  "turnover_per_rebal": round(turnover_total/max(rebal_count,1), 3),
  "folds": folds,
  "ew_hold_oos_sharpe": round(sharpe_ew, 3),
  "paired_excess_bp_day": round(ex_bp, 3),
  "paired_t": round(tstat, 3),
  "paired_ci95_bp": [round(ci[0],1), round(ci[1],1)],
  "p_le0": round(p_le0, 3),
  "oos_days": n_oos,
  "window_end": dates[-1],
}
json.dump(out, open(os.path.join(lane, "funding_weighted_donchian_iter72.json"), "w"), indent=2)
print(json.dumps(out, indent=2))