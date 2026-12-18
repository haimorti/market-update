"""Build an issue: src -> html, with the fact-check gate.
Usage: python3 build.py docs/digests/YYYY-MM-DD
Refuses to build if facts.csv in the issue folder is missing or has a row whose 'verified' is not 'yes'."""
import csv, re, sys, os, subprocess
d = os.path.abspath(sys.argv[1]); name = os.path.basename(d)
fc = os.path.join(d, 'facts.csv')
if not os.path.exists(fc): sys.exit('STOP: facts.csv missing - fact-check gate not done')
bad = [r for r in csv.DictReader(open(fc, encoding='utf-8')) if r['verified'].strip().lower() != 'yes']
if bad:
    for r in bad: print('UNVERIFIED:', r['fact'])
    sys.exit(f'STOP: {len(bad)} unverified facts')
s = open(os.path.join(d, 'digest.src.html'), encoding='utf-8').read()
h = re.sub(r'\{\{(.+?)\}\}', r'<bdi class="ltr">\1</bdi>', s)
assert '{{' not in h and '}}' not in h and '<!--' not in h, 'leftover marker'
open(os.path.join(d, 'digest.html'), 'w', encoding='utf-8').write(h)
root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
subprocess.run(['node', 'render.js', os.path.abspath(os.path.join(d, 'digest.html')),
                os.path.abspath(os.path.join(d, f'digest-{name}.pdf'))], cwd=os.path.join(root, 'tools', 'pdf'), check=True)
print('built', name)
