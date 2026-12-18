// Render an HTML file (Hebrew, RTL) to an A4 PDF using the preinstalled Playwright Chromium.
// Usage: node render.js <input.html> <output.pdf>
//
// Every page gets a running header and a page number:
//   header, left side:  the current part (the latest <h2> whose text starts with "חלק" or "פרק",
//                       or any <h2 class="part">); before the first part: "פתיחה".
//   header, right side: series name and issue line, from <meta name="series"> and <meta name="issue">
//                       (falls back to <title>).
//   footer:             "עמוד X מתוך Y".
// How: pass 1 renders the body; pdftotext finds the page on which each part starts; pass 2 renders
// a transparent header/footer layer (Chromium, so Hebrew shaping is right); overlay.py merges them.
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
const os = require('os');
const { execFileSync } = require('child_process');

const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
// Keep dates and numbers (e.g. 20.11–18.12.2026) left-to-right inside Hebrew text.
const ltrNums = (s) => s.replace(/\d[\d.,/%–-]*\d|\d/g, (m) => '<bdi class="ltr">' + m + '</bdi>');
const norm = (s) => s.replace(/[\s\u200e\u200f\u202a-\u202e\u2066-\u2069'"׳״·.:-]/g, '');

(async () => {
  const [input, output] = process.argv.slice(2);
  if (!input || !output) {
    console.error('Usage: node render.js <input.html> <output.pdf>');
    process.exit(1);
  }
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'render-'));
  const body = path.join(tmp, 'body.pdf');
  const layer = path.join(tmp, 'layer.pdf');
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + path.resolve(input), { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  const meta = await page.evaluate(() => {
    const m = (n) => (document.querySelector(`meta[name="${n}"]`) || {}).content || '';
    const parts = [...document.querySelectorAll('h2')]
      .filter((h) => h.classList.contains('part') || /^\s*(חלק|פרק)\s/.test(h.textContent))
      .map((h) => h.textContent.trim());
    return { series: m('series'), issue: m('issue'), title: document.title, parts };
  });
  await page.pdf({
    path: body, format: 'A4', printBackground: true,
    margin: { top: '18mm', bottom: '18mm', left: '14mm', right: '14mm' },
  });

  // Which page does each part start on?
  const n = parseInt(execFileSync('pdfinfo', [body]).toString().match(/Pages:\s+(\d+)/)[1], 10);
  const label = new Array(n + 1).fill('פתיחה');
  let cur = 'פתיחה', k = 0;
  for (let p = 1; p <= n; p++) {
    const lines = execFileSync('pdftotext', ['-f', String(p), '-l', String(p), body, '-']).toString()
      .split('\n').map(norm);
    while (k < meta.parts.length && lines.includes(norm(meta.parts[k]))) { cur = meta.parts[k]; k++; }
    label[p] = cur;
  }
  if (k < meta.parts.length) console.error('warning: part not located in PDF: ' + meta.parts[k]);

  const right = (meta.series ? `<b>${esc(meta.series)}</b>` : '') +
    (meta.issue ? (meta.series ? ' · ' : '') + ltrNums(esc(meta.issue)) : (meta.series ? '' : esc(meta.title)));
  const css = fs.readFileSync(path.join(__dirname, 'base.css'), 'utf8')
    .replace(/url\('fonts\//g, `url('file://${path.join(__dirname, 'fonts')}/`);
  let html = `<!DOCTYPE html><html lang="he" dir="rtl"><head><meta charset="utf-8"><style>${css}
    @page { size: A4; margin: 0; } html, body { background: transparent; margin: 0; }
    .pg { position: relative; width: 210mm; height: 297mm; page-break-after: always; overflow: hidden; }
    .hd { position: absolute; top: 7mm; right: 14mm; left: 14mm; display: flex; justify-content: space-between;
          align-items: baseline; font-size: 8.5pt; color: #5b6577; border-bottom: 0.6pt solid #9aa6b8; padding-bottom: 2mm; }
    .hd .part { color: #12305a; font-weight: 700; }
    .ft { position: absolute; bottom: 7mm; right: 0; left: 0; text-align: center; font-size: 8.5pt; color: #5b6577; }
    .ltr { direction: ltr; unicode-bidi: isolate; }
  </style></head><body>`;
  for (let p = 1; p <= n; p++) {
    html += `<div class="pg"><div class="hd"><span>${right}</span><span class="part">${esc(label[p])}</span></div>` +
      `<div class="ft">עמוד <bdi class="ltr">${p}</bdi> מתוך <bdi class="ltr">${n}</bdi></div></div>`;
  }
  html += '</body></html>';

  const lp = await browser.newPage();
  await lp.setContent(html, { waitUntil: 'networkidle' });
  await lp.evaluate(() => document.fonts.ready);
  await lp.pdf({ path: layer, format: 'A4', printBackground: false, margin: { top: 0, bottom: 0, left: 0, right: 0 } });
  await browser.close();

  execFileSync('python3', [path.join(__dirname, 'overlay.py'), body, layer, output], { stdio: 'inherit' });
  fs.rmSync(tmp, { recursive: true, force: true });
  console.log('Wrote ' + output + ' (' + n + ' pages)');
})();
