import gzip
logfile = 'eltonaguiar/findtorontoevents_antigravity.ca/runs/audit3-health/logs/48117959777_147660405583.log.gz'
with gzip.open(logfile, 'rt', errors='replace') as f:
    text = f.read()
lines = text.split('\n')
for i, line in enumerate(lines[:100]):
    print(f'{i}: {line}')