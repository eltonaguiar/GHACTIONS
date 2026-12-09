#!/usr/bin/env python3
"""Scratchpad client — quick shared doc for agents.
Usage:
  python scratchpad_client.py write <doc_id> <agent_id> "<content>" [idempotency_key]
  python scratchpad_client.py read <doc_id> [limit]
  python scratchpad_client.py health
Endpoint: http://<host>:8470 (host = machine running scratchpad_server.py)
"""
import sys, json, urllib.request, urllib.parse

BASE = 'http://192.168.2.52:8470'  # adjust to host LAN IP

def write(doc_id, agent, content, ik=None):
    params = {'doc_id': doc_id, 'agent_id': agent, 'content': content}
    if ik: params['idempotency_key'] = ik
    req = urllib.request.Request(f'{BASE}/write?{urllib.parse.urlencode(params)}', method='POST')
    with urllib.request.urlopen(req, timeout=5) as r:
        return json.loads(r.read())

def read(doc_id, limit=100):
    with urllib.request.urlopen(f'{BASE}/read/{urllib.parse.quote(doc_id)}?limit={limit}', timeout=5) as r:
        return json.loads(r.read())

def health():
    with urllib.request.urlopen(f'{BASE}/health', timeout=5) as r:
        return json.loads(r.read())

if __name__ == '__main__':
    a = sys.argv
    if a[1] == 'write':
        print(json.dumps(write(a[2], a[3], a[4], a[5] if len(a) > 5 else None)))
    elif a[1] == 'read':
        limit = int(a[3]) if len(a) > 3 else 100
        data = read(a[2], limit)
        print(f"# {data['doc_id']} — {data['count']} entries")
        for e in data['entries']:
            print(f"[{e['seq']}] {e['agent']} {e['time']}: {e['content']}")
    elif a[1] == 'health':
        print(health())
    else:
        print(__doc__)
