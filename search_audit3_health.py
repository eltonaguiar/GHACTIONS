import gzip
logfile = 'eltonaguiar/findtorontoevents_antigravity.ca/runs/audit3-health/logs/48117959777_147660405583.log.gz'
with gzip.open(logfile, 'rt', errors='replace') as f:
    text = f.read()
lines = text.split('\n')
for i, line in enumerate(lines):
    if any(kw in line for kw in ['audit3', 'health', 'Process completed', 'exit code', 'Traceback', 'error', '##[error]', 'uploaded', 'wrote', 'Wrote']):
        print(f'{i}: {line}')