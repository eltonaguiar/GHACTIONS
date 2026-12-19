import gzip
logfile = 'eltonaguiar/findtorontoevents_antigravity.ca/runs/audit3-ledger/logs/48131162764_147707383585.log.gz'
with gzip.open(logfile, 'rt', errors='replace') as f:
    text = f.read()
lines = text.split('\n')
for i, line in enumerate(lines):
    if any(kw in line for kw in ['audit3', 'ledger', 'Process completed', 'exit code', 'Traceback', 'error', '##[error]', 'uploaded', 'wrote', 'Wrote', 'Saved', 'completed', 'SUCCESS', 'denylist', 'wrote']):
        print(f'{i}: {line}')