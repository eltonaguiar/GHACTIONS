#!/usr/bin/env python3
"""iter111 - H82: is H79's funding-score INFORMATIVE verdict robust to overlapping windows,
or just funding persistence? Block-bootstrap the level target; test a drift (change) target.
Descriptive audit on frozen inputs; zero new strategy trials. See PREREG_iter111_H82.md."""
import json, math, statistics, datetime, random
from pathlib import Path

LANE = Path(__file__).parent
SYMS = ["BTCUSDT","ETHUSDT","BNBUSDT","SOLUSDT","XRPUSDT","ADAUSDT","DOGEUSDT","DOTUSDT"]

DATA = json.loads((LANE / "daily_ohlcv_full_iter101.json").read_text())
fund = json.loads((LANE / "funding_rates_iter99.json").read_text())
dates = [datetime.datetime.fromtimestamp(b["open_time"]/1000, datetime.timezone.utc).strftime("%Y-%m-%d")
         for b in DATA[SYMS[0]]]
N = len(dates)

dms = [int(datetime.datetime.strptime(x, "%Y-%m-%d").replace(tzinfo=datetime.timezone.utc).timestamp()*1000) for x in dates]
fd, ev = {}, {}
for s in SYMS:
    by, evs = {}, []
    for e in sorted(fund[s], key=lambda e: e["fundingTime"]):
        t, r = e["fundingTime"], float(e["fundingRate"])
        k = datetime.datetime.fromtimestamp(t/1000, datetime.timezone.utc).strftime("%Y-%m-%d")
        by[k] = by.get(k, 0.0) + r
        evs.append((t, r))
    fd[s] = [by.get(x, 0.0) for x in dates]
    ev[s] = evs

def last3(s, st):
    """H79's score24: mean of the last 3 funding EVENTS strictly before st's close."""
    cut = dms[st]
    past = [r for t, r in ev[s] if t < cut]
    return sum(past[-3:]) / 3.0 if len(past) >= 3 else (sum(past)/len(past) if past else 0.0)

START, LB = 60, 7
REBAL = list(range(START, N-LB, 7))

def rank(v):
    order = sorted(range(len(v)), key=lambda i: v[i])
    r = [0.0]*len(v); i = 0
    while i < len(order):
        j = i
        while j+1 < len(order) and v[order[j+1]] == v[order[i]]:
            j += 1
        avg = (i+j)/2.0 + 1
        for k in range(i, j+1):
            r[order[k]] = avg
        i = j+1
    return r

def spearman(a, b):
    ra, rb = rank(a), rank(b)
    ma, mb = sum(ra)/len(ra), sum(rb)/len(rb)
    num = sum((x-ma)*(y-mb) for x, y in zip(ra, rb))
    da = math.sqrt(sum((x-ma)**2 for x in ra)); db = math.sqrt(sum((y-mb)**2 for y in rb))
    return num/(da*db) if da and db else None

rho_level60, rho_level24, rho_drift60, rho_drift24, skipped = [], [], [], [], 0
for st in REBAL:
    lvl = [sum(fd[s][st:st+LB]) for s in SYMS]
    s60 = [sum(fd[s][st-60:st])/60 for s in SYMS]
    s24 = [last3(s, st) for s in SYMS]
    drift = [sum(fd[s][st+1:st+1+LB])/LB - sum(fd[s][st-60:st])/60 for s in SYMS]
    vals = [spearman(s60, lvl), spearman(s24, lvl), spearman(s60, drift), spearman(s24, drift)]
    if any(v is None for v in vals):
        skipped += 1; continue
    rho_level60.append(vals[0]); rho_level24.append(vals[1])
    rho_drift60.append(vals[2]); rho_drift24.append(vals[3])

def boot_iid(x, seed=82, n=5000):
    rnd = random.Random(seed); m = len(x); means = []
    for _ in range(n):
        means.append(sum(x[rnd.randrange(m)] for _ in range(m))/m)
    means.sort()
    return means[int(0.025*n)], means[int(0.975*n)-1]

def boot_block(x, block=7, seed=82, n=5000):
    rnd = random.Random(seed); m = len(x); k = math.ceil(m/block); means = []
    for _ in range(n):
        tot = cnt = 0
        for _ in range(k):
            s = rnd.randrange(m)
            for j in range(block):
                tot += x[(s+j) % m]; cnt += 1
        means.append(tot/cnt)
    means.sort()
    return means[int(0.025*n)], means[int(0.975*n)-1]

def hsplit(x):
    h = len(x)//2
    return sum(x[:h])/h, sum(x[h:])/(len(x)-h)

def summary(x, block=None):
    mean = sum(x)/len(x); lo, hi = boot_iid(x)
    h1, h2 = hsplit(x)
    d = {"mean_rho": round(mean, 4), "median_rho": round(statistics.median(x), 4),
         "pct_dates_pos": round(100*sum(1 for v in x if v > 0)/len(x), 1),
         "boot95_ci_iid": [round(lo, 4), round(hi, 4)],
         "half1_mean": round(h1, 4), "half2_mean": round(h2, 4), "n": len(x)}
    if block:
        blo, bhi = boot_block(x, block=block)
        d["boot95_ci_block7"] = [round(blo, 4), round(bhi, 4)]
    return d

def level_rule(d):
    return "LEVEL_ROBUST" if d["mean_rho"] > 0 and d["boot95_ci_block7"][0] > 0 else "LEVEL_FRAGILE"

def drift_rule(d):
    lo, hi = d["boot95_ci_iid"]
    if lo > 0 and d["mean_rho"] > 0 and d["half1_mean"] > 0 and d["half2_mean"] > 0:
        return "DRIFT_INFORMATIVE"
    if hi < 0:
        return "DRIFT_MEAN_REVERTING"
    return "PERSISTENCE_ONLY"

L60, L24 = summary(rho_level60, block=7), summary(rho_level24, block=7)
D60, D24 = summary(rho_drift60), summary(rho_drift24)
L60["verdict"], L24["verdict"] = level_rule(L60), level_rule(L24)
D60["verdict"], D24["verdict"] = drift_rule(D60), drift_rule(D24)

out = {"iter": 111, "hypothesis": "H82", "prereg": "PREREG_iter111_H82.md",
       "n_rebal_dates": len(REBAL), "n_dates_scored": len(rho_level60), "n_skipped": skipped,
       "axis": {"file": "daily_ohlcv_full_iter101.json", "start": dates[0], "end": dates[-1], "N": N},
       "funding": "funding_rates_iter99.json (frozen)",
       "block_bootstrap": {"block": 7, "draws": 5000, "seed": 82},
       "level_score60": L60, "level_score24": L24,
       "drift_score60": D60, "drift_score24": D24,
       "trial_note": "score audit only; no strategy trial added to the promotion ledger"}
(LANE / "h82_overlap_drift_iter111.json").write_text(json.dumps(out, indent=1))

print(f"rebal {len(REBAL)} | scored {len(rho_level60)} | skipped {skipped}")
for nm, d in (("level60", L60), ("level24", L24), ("drift60", D60), ("drift24", D24)):
    ci = d.get("boot95_ci_block7", d["boot95_ci_iid"])
    print(f"{nm:8s} mean {d['mean_rho']:+.4f} med {d['median_rho']:+.4f} pos {d['pct_dates_pos']:5.1f}% "
          f"CI[{ci[0]:+.4f},{ci[1]:+.4f}] halves {d['half1_mean']:+.4f}/{d['half2_mean']:+.4f} -> {d['verdict']}")
