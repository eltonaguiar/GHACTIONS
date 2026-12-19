import gzip
logfile = 'eltonaguiar/findtorontoevents_antigravity.ca/runs/analyst-tracker/logs/48166004171_147830962739.log.gz'
with gzip.open(logfile, 'rt', errors='replace') as f:
    text = f.read()
lines = text.split('\n')
for i, line in enumerate(lines):
    if any(kw in line for kw in ['Process completed', 'exit code', 'Traceback', 'error', '##[error]', 'uploaded', 'wrote', 'Wrote', 'Saved', 'completed', 'SUCCESS', 'analyst', 'deploy', 'synced', 'picks', 'guard', 'export', 'leaderboard']):
        print(f'{i}: {line}')