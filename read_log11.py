import gzip
logfile = 'eltonaguiar/findtorontoevents_antigravity.ca/runs/alpha-engine-live/logs/48153850394_147787804416.log.gz'
with gzip.open(logfile, 'rt', errors='replace') as f:
    text = f.read()
lines = text.split('\n')
for i, line in enumerate(lines[720:800]):
    print(f'{i+720}: {line}')