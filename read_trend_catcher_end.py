import gzip
logfile = 'eltonaguiar/findtorontoevents_antigravity.ca/runs/alpha-trend-catcher/logs/48151195024_147778464696.log.gz'
with gzip.open(logfile, 'rt', errors='replace') as f:
    text = f.read()
lines = text.split('\n')
# Print last 30 lines
for i, line in enumerate(lines[-30:]):
    print(f'{len(lines)-30+i}: {line}')