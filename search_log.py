import gzip
logfile = 'eltonaguiar/findtorontoevents_antigravity.ca/runs/alpha-engine-live/logs/48153850394_147787804416.log.gz'
with gzip.open(logfile, 'rt', errors='replace') as f:
    text = f.read()
lines = text.split('\n')
# Search for key phrases
for i, line in enumerate(lines):
    if any(keyword in line for keyword in ['Process completed with exit code', 'Full cycle', 'Job completed', '##[section]', 'alpha_engine', 'production_scanner', 'step duration', '##[group]', '##[endgroup]']):
        print(f'{i}: {line}')