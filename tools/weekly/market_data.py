"""Pull the weekly market table with exact dates (FRED + Bank of Israel).
Usage: python3 market_data.py [--since YYYY-MM-DD]  -> prints rows and writes market.json in cwd."""
import csv, io, json, sys, subprocess, time
SINCE = sys.argv[sys.argv.index('--since')+1] if '--since' in sys.argv else '2026-11-01'
FRED = {'SP500': 'S&P 500', 'NASDAQCOM': 'Nasdaq', 'DGS10': 'UST 10Y %', 'DGS2': 'UST 2Y %',
        'T10YIE': '10Y breakeven %', 'BAMLH0A0HYM2': 'HY spread %', 'DCOILBRENTEU': 'Brent $'}
def get(url):
    for i in range(4):
        r = subprocess.run(['curl', '-sL', '-m', '40', url], capture_output=True, text=True)
        if r.returncode == 0 and r.stdout and '<html' not in r.stdout[:200].lower(): return r.stdout
        time.sleep(2 * (i + 1))
    raise SystemExit('fetch failed: ' + url)
out = {}
for sid, name in FRED.items():
    rows = [r for r in csv.reader(io.StringIO(get(f'https://fred.stlouisfed.org/graph/fredgraph.csv?id={sid}&cosd={SINCE}')))][1:]
    rows = [(d, float(v)) for d, v in rows if v not in ('', '.')]
    out[name] = rows
boi = get('https://edge.boi.gov.il/FusionEdgeServer/sdmx/v2/data/dataflow/BOI.STATISTICS/EXR/1.0/'
          '?c%5BSERIES_CODE%5D=RER_USD_ILS&lastNObservations=40&format=csv')
r = list(csv.DictReader(io.StringIO(boi)))
out['USD/ILS'] = [(x['TIME_PERIOD'], float(x['OBS_VALUE'])) for x in r if x.get('OBS_VALUE')]
for k, v in out.items():
    if not v: print(f'{k}: NO DATA'); continue
    last = v[-1]; hi = max(v, key=lambda t: t[1]); lo = min(v, key=lambda t: t[1])
    wk = v[-6] if len(v) > 5 else v[0]
    print(f'{k:16} last {last[1]:>10,.2f} ({last[0]})  ~1w ago {wk[1]:>10,.2f} ({wk[0]})  max {hi[1]:,.2f} ({hi[0]})  min {lo[1]:,.2f} ({lo[0]})')
json.dump(out, open('market.json', 'w'), indent=0)
