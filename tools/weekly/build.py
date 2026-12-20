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
DATE = re.compile(r'^\d{1,2}\.\d{1,2}(\.\d{2,4})?$|^\d{4}$|^\d{1,2}/\d{4}$')
def ltr(m):
    t = m.group(1)
    plain = re.sub(r'<[^>]+>|&amp;', '', t)
    num = re.search(r'\d', plain) and not DATE.match(plain.strip()) and not re.search(r'[–-]', plain.strip()[:1])
    num = num and (re.search(r'[%$₪]', plain) or re.fullmatch(r'[\d.,\s+−–-]+', plain.strip()))
    num = num and not all(DATE.match(x.strip()) for x in re.split(r'[–-]', plain) if x.strip())
    return f'<bdi class="ltr{" num" if num else ""}">{t}</bdi>'
h = re.sub(r'\{\{(.+?)\}\}', ltr, s)
assert '{{' not in h and '}}' not in h and '<!--' not in h, 'leftover marker'
open(os.path.join(d, 'digest.html'), 'w', encoding='utf-8').write(h)
root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
subprocess.run(['node', 'render.js', os.path.abspath(os.path.join(d, 'digest.html')),
                os.path.abspath(os.path.join(d, f'digest-{name}.pdf'))], cwd=os.path.join(root, 'tools', 'pdf'), check=True)
print('built', name)
