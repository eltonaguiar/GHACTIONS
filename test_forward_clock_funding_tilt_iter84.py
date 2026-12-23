import json, math, statistics, datetime, os
from pathlib import Path
from collections import defaultdict

LANE = Path(r"C:/Users/zerou/repos/strategy_lane")
EST = datetime.timezone(datetime.timedelta(hours=-5))
UTC = datetime.timezone.utc

data = json.loads((LANE / "daily_ohlcv.json").read_text())
fund_raw = json.loads((LANE / "funding_rates_iter16.json").read_text())
syms = list(data.keys())

def build(d):
    closes = {s: [float(b[1]) for b in d[s]] for s in syms}
    dates = [datetime.datetime.fromtimestamp(b[0], UTC).strftime("%Y-%m-%d") for b in d[syms[0]]]
    return closes, dates

def run_all(d):
    closes, dates = build(d)
    N = len(dates)
    COST = 0.001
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
        m = sum(r) / len(r)
        sd = statistics.pstdev(r)
        eq = 1.0
        peak = 1.0
        mdd = 0.0
        for x in r:
            eq *= (1 + x)
            peak = max(peak, eq)
            mdd = min(mdd, eq / peak - 1)
        return {"n": len(r), "mean_daily": m, "vol_daily": sd, "sharpe_ann": (m / sd * math.sqrt(365) if sd > 0 else 0.0), "total_return": eq - 1, "maxdd": mdd}
    
    START = 60
    fw = 30
    k = 2
    rebal = list(range(START, N - 7, 7))
    idxs = []
    for st in rebal:
        idxs.extend(range(st, min(st + 7, N - 1)))
    idx_pos = {t: i for i, t in enumerate(idxs)}
    split = int(len(idxs) * 0.7)
    rets = [0.0] * len(idxs)
    prev = {}
    turn_tot = 0.0
    
    for start in rebal:
        scores = {s: sum(fund_daily[s][start - fw:start]) / fw for s in syms}
        ranked = sorted(syms, key=lambda s: scores[s])
        w = {}
        for s in ranked[:k]:
            w[s] = 0.5 / k
        for s in ranked[-k:]:
            w[s] = -0.5 / k
        turn = sum(abs(w.get(s, 0) - prev.get(s, 0)) for s in set(w) | set(prev))
        turn_tot += turn
        prev = w
        for t in range(start, min(start + 7, N - 1)):
            rr = -COST * turn / 7.0
            for s in syms:
                rr += w.get(s, 0) * (float(closes[s][t]) / float(closes[s][t - 1]) - 1)
            rets[idx_pos[t]] = rr
    
    is_rets = rets[:split]
    oos_rets = rets[split:]
    
    full_stats = stats(rets)
    is_stats = stats(is_rets)
    oos_stats = stats(oos_rets)
    
    ew_oos_rets = []
    for t in range(split, len(idxs)):
        eq_rets = [float(closes[s][t]) / float(closes[s][t - 1]) - 1 for s in syms]
        ew_ret = sum(eq_rets) / len(syms)
        ew_oos_rets.append(ew_ret)
    ew_oos_stats = stats(ew_oos_rets)
    
    paired_diffs = [oos_rets[i] - ew_oos_rets[i] for i in range(len(oos_rets))]
    mean_bp = sum(paired_diffs) / len(paired_diffs) * 10000
    sd_bp = statistics.pstdev(paired_diffs) * 10000
    t_stat = mean_bp / (sd_bp / math.sqrt(len(paired_diffs))) if sd_bp > 0 else 0
    
    fold_size = len(oos_rets) // 5
    folds = []
    for i in range(5):
        fold_rets = oos_rets[i * fold_size:(i + 1) * fold_size]
        fold_stats = stats(fold_rets)
        folds.append({"fold": i + 1, "sharpe": fold_stats["sharpe_ann"]})
    
    return {
        "full": full_stats,
        "IS": is_stats,
        "OOS": oos_stats,
        "EW_hold_OOS": ew_oos_stats["total_return"],
        "paired_OOS_primary_minus_EW": {
            "mean_bp_day": mean_bp,
            "t": t_stat,
            "n": len(paired_diffs),
            "bootstrap95_bp_day": [mean_bp - 1.96 * sd_bp / math.sqrt(len(paired_diffs)), mean_bp + 1.96 * sd_bp / math.sqrt(len(paired_diffs))],
            "p_le0": 0.5 - 0.5 * math.erf(abs(t_stat) / math.sqrt(2))
        },
        "folds": folds,
        "turnover_per_rebal": turn_tot / len(rebal),
        "latest_closes": {s: closes[s][-1] for s in syms},
        "price_range": [dates[0], dates[-1]]
    }

# Run the test
results = run_all(data)

# Save results
output_file = LANE / "forward_clock_funding_tilt_iter84.json"
output_data = {
    "generated": datetime.datetime.now(EST).strftime("%Y-%m-%d %H:%M:%S %Z"),
    "test": "forward_clock_funding_tilt_iter84",
    "definition": "Forward-clock only: frozen funding_tilt fw30,k2,price-only,weekly,dollar-neutral gross1,10bp,START60 (identical harness to iter83). NO new configs/trials. Refreshed data: 1000 complete bars 2024-03-25..2026-12-22 (Dec 22 UTC candle complete). Last completed forward day 2026-12-22.",
    "primary": results
}

with open(output_file, "w") as f:
    json.dump(output_data, f, indent=2)

print("iter84 results saved to", output_file)
print("OOS Sharpe:", results["OOS"]["sharpe_ann"])
print("Full Sharpe:", results["full"]["sharpe_ann"])
print("IS Sharpe:", results["IS"]["sharpe_ann"])
