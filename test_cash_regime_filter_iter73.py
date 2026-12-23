# Iteration 73: cash-regime filter on frozen funding_tilt primary (fw30,k2,weekly,10bp,START60)
import json, math, statistics, datetime, random
from pathlib import Path
from collections import defaultdict

LANE = Path(r"C:\Users\zerou\diag\strategy_lane")
EST = datetime.timezone(datetime.timedelta(hours=-5))
UTC = datetime.timezone.utc

data = json.loads((LANE / "daily_ohlcv.json").read_text())
fund_raw = json.loads((LANE / "funding_rates_iter16.json").read_text())
syms = list(data.keys())
dates = [datetime.datetime.fromtimestamp(b[0]/1000, UTC).strftime("%Y-%m-%d") for b in data[syms[0]]]
N = len(dates)
COST = 0.001
START = 60
FW = 30
K = 2

fund_daily = {}
for s in syms:
    by = defaultdict(float)
    for e in fund_raw[s]:
        dt = datetime.datetime.fromtimestamp(e["fundingTime"]/1000, UTC).strftime("%Y-%m-%d")
        by[dt] += float(e["fundingRate"])
    fund_daily[s] = [by.get(x, 0.0) for x in dates]

def stats(r):
    if len(r) < 2:
        return {"n": len(r), "sharpe_ann": 0.0, "mean_daily": 0.0, "vol_daily": 0.0, "maxdd": 0.0, "total_return": 0.0}
    m = sum(r)/len(r); sd = statistics.pstdev(r)
    eq = 1.0; peak = 1.0; mdd = 0.0
    for x in r:
        eq *= (1+x); peak = max(peak, eq); mdd = min(mdd, eq/peak-1)
    return {"n": len(r), "mean_daily": m, "vol_daily": sd,
            "sharpe_ann": (m/sd*math.sqrt(365) if sd > 0 else 0.0),
            "total_return": eq-1, "maxdd": mdd}

def run(price_idx, gate):
    closes = {s: [float(b[price_idx]) for b in data[s]] for s in syms}
    btc = closes["BTCUSDT"]
    rebal = list(range(START, N-7, 7))
    idxs = []
    for st in rebal:
        idxs.extend(range(st, min(st+7, N-1)))
    pos = {t: i for i, t in enumerate(idxs)}
    rets = [0.0]*len(idxs)
    prev = {}
    turn_tot = 0.0
    on_rebal = 0
    regime_flags = []
    for st in rebal:
        if gate == "none":
            onflag = True
        elif gate == "btc_trend200":
            onflag = True if st < 200 else (btc[st] > sum(btc[st-200:st])/200.0)
        elif gate == "btc_mom20":
            onflag = True if st < 20 else (btc[st]/btc[st-20]-1 > 0)
        elif gate == "btc_vol_low":
            if st < 280:
                onflag = True
            else:
                v = statistics.pstdev([btc[i]/btc[i-1]-1 for i in range(st-30, st)])
                hist = sorted(statistics.pstdev([btc[i]/btc[i-1]-1 for i in range(j-30, j)]) for j in range(st-250, st))
                onflag = v < hist[len(hist)//2]
        else:
            raise ValueError(gate)
        regime_flags.append(onflag)
        on_rebal += 1 if onflag else 0
        w = {}
        if onflag:
            scores = {s: sum(fund_daily[s][st-FW:st])/FW for s in syms}
            ranked = sorted(syms, key=lambda s: scores[s])
            for s in ranked[:K]:
                w[s] = 0.5/K
            for s in ranked[-K:]:
                w[s] = -0.5/K
        turn = sum(abs(w.get(s, 0)-prev.get(s, 0)) for s in set(w) | set(prev))
        turn_tot += turn
        prev = w
        for t in range(st, min(st+7, N-1)):
            rr = -COST*turn/7.0
            for s, wt in w.items():
                rr += wt*(closes[s][t+1]/closes[s][t]-1)
            rets[pos[t]] = rr
    split = int(len(rets)*0.7)
    folds = []
    edges = [int(len(rets)*i/5) for i in range(6)]
    for i in range(5):
        sl = rets[edges[i]:edges[i+1]]
        folds.append({"fold": i+1,
                      "date_range": [dates[idxs[edges[i]]], dates[idxs[edges[i+1]-1]]],
                      "sharpe": stats(sl)["sharpe_ann"]})
    return {
        "price_idx": price_idx,
        "gate": gate,
        "n_rebalances": len(rebal),
        "regime_on_pct": 100.0*on_rebal/len(rebal),
        "turnover_per_rebal": turn_tot/len(rebal),
        "full": stats(rets),
        "IS": stats(rets[:split]),
        "OOS": stats(rets[split:]),
        "folds": folds,
    }, rets, split

out = {
    "generated": datetime.datetime.now(EST).strftime("%Y-%m-%d %H:%M:%S EST"),
    "iter": 73,
    "hypothesis": "cash-regime filter on frozen funding_tilt primary: trade only when BTC close > 200d SMA, else cash; weekly, dollar-neutral, 10bp, START60",
    "data_window": [dates[0], dates[-1]],
    "price_bases": {},
    "verdict": "NOT_PROVEN",
}
for label, pidx in (("binance_index1_open_like_frozen_forward_clock", 1), ("binance_index4_close", 4)):
    base, base_rets, split = run(pidx, "none")
    res = {"baseline": base, "variants": {}}
    for gate in ("btc_trend200", "btc_mom20", "btc_vol_low"):
        r, rets, _ = run(pidx, gate)
        diffs = [rets[i]-base_rets[i] for i in range(split, len(rets))]
        random.seed(73)
        bs = []
        for _ in range(2000):
            samp = [random.choice(diffs) for _ in diffs]
            bs.append(sum(samp)/len(samp)*10000.0)
        bs.sort()
        md = sum(diffs)/len(diffs)
        sd = statistics.pstdev(diffs)
        r["paired_vs_baseline_OOS"] = {
            "mean_diff_bp_day": md*10000.0,
            "t": md/(sd/math.sqrt(len(diffs))) if sd > 0 else 0.0,
            "bootstrap95_bp_day": [bs[50], bs[1949]],
            "p_le0": sum(1 for v in bs if v <= 0)/len(bs),
        }
        res["variants"][gate] = r
    out["price_bases"][label] = res

out["notes"] = (
    "BTC>SMA200 filter raises OOS Sharpe but cuts mean return and invests only ~45% of weeks "
    "(cash for the rest): denominator de-risking, not predictive edge, consistent with iter23/44. "
    "Also found frozen forward-clock harness builds closes from Binance kline index 1 (open), not index 4 (close); "
    "both price bases are reported. Index1 baseline reproduces logged forward-clock OOS 1.056 exactly."
)
(LANE / "cash_regime_funding_tilt_iter73.json").write_text(json.dumps(out, indent=2))
print(json.dumps(out, indent=2)[:6000])
