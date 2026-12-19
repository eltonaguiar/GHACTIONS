import gzip
logfile = 'eltonaguiar/findtorontoevents_antigravity.ca/runs/analyst-tracker/logs/48166004171_147830962739.log.gz'
with gzip.open(logfile, 'rt', errors='replace') as f:
    text = f.read()
lines = text.split('\n')
# Print last 40 lines
for i, line in enumerate(lines[-40:]):
    print(f'{len(lines)-40+i}: {line}')