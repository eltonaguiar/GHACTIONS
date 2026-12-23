
import json, urllib.request, datetime, time
from pathlib import Path
LANE=Path("C:/Users/zerou/diag/strategy_lane")
EST=datetime.timezone(datetime.timedelta(hours=-5))
data=json.loads((LANE/"daily_ohlcv.json").read_text())
syms=list(data.keys())
now_ms=int(time.time()*1000)
refreshed={}
stripped=[]
for s in syms:
    url="https://api.binance.com/api/v3/klines?symbol=%s&interval=1d&limit=1000"%s
    with urllib.request.urlopen(url, timeout=30) as r:
        kl=json.loads(r.read().decode())
    complete=[k for k in kl if int(k[6]) < now_ms]
    if len(complete)!=len(kl): stripped.append(s)
    refreshed[s]=complete
(LANE/"_refresh_iter80.json").write_text(json.dumps(refreshed))
(LANE/"daily_ohlcv.json").write_text(json.dumps(refreshed))
for s in syms[:1]:
    dates=[datetime.datetime.fromtimestamp(k[0]/1000, datetime.timezone.utc).strftime("%Y-%m-%d") for k in refreshed[s]]
    print("bars",len(refreshed[s]),dates[0],dates[-1])
print("stripped in-progress:",len(stripped), stripped)
print("latest closes:", {s: float(refreshed[s][-1][4]) for s in syms})
print("last close_time UTC:", datetime.datetime.fromtimestamp(refreshed[syms[0]][-1][6]/1000, datetime.timezone.utc).strftime("%Y-%m-%d %H:%M:%S"))
print("now EST:", datetime.datetime.now(EST).strftime("%Y-%m-%d %H:%M:%S"))
