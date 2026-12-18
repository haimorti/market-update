"""Weekly ledger loop: lists open forecasts due soon / overdue and auto-scores S&P 500 level calls.
Usage: python3 ledger_check.py YYYY-MM-DD (issue date)"""
import csv, io, sys, subprocess, time, datetime as dt
today = dt.date.fromisoformat(sys.argv[1])
L = list(csv.DictReader(open(__file__.rsplit('/tools/', 1)[0] + '/docs/research/forecast_ledger.csv', encoding='utf-8')))
def get(url):
    for i in range(4):
        r = subprocess.run(['curl', '-sL', '-m', '40', url], capture_output=True, text=True)
        if r.returncode == 0 and r.stdout: return r.stdout
        time.sleep(2 * (i + 1))
    raise SystemExit('fetch failed: ' + url)
spx = [r for r in csv.reader(io.StringIO(get('https://fred.stlouisfed.org/graph/fredgraph.csv?id=SP500&cosd=2026-01-01')))][1:]
spx = [(d, float(v)) for d, v in spx if v not in ('', '.')]
print(f'S&P 500 last: {spx[-1]}')
for r in L:
    if not r['status'].startswith('open') and 'open' not in r['status']: continue
    try: due = dt.date.fromisoformat(r['check_date'])
    except ValueError: continue
    days = (due - today).days
    tag = 'OVERDUE' if days < 0 else ('DUE<=45d' if days <= 45 else '')
    if r['variable'] == 'S&P 500' and days < 0:
        v = [x for x in spx if x[0] <= r['check_date']][-1]
        tag += f' | S&P on {v[0]} = {v[1]:,.0f} vs call {r["direction_level"]}'
    if tag: print(f"#{r['id']:>3} {r['source'][:28]:28} due {r['check_date']} {tag} :: {r['claim'][:90]}")
