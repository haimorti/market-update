# Weekly issue process (from issue 3)

Each issue lives in `docs/digests/YYYY-MM-DD/` (date = publication day, normally Friday).

## 1. Collect
- `python3 tools/weekly/market_data.py --since <~5 weeks back>` in a scratch dir -> market table with exact dates.
- Feed scan from `docs/research/source_registry.csv` (all RSS rows, items since the previous issue).
- Core sources with no feed: check manually (Bridgewater, GMO, Gave, Oaktree, RBA) and the Gmail label `מודיעין-כלכלי` (label new mail from gorozen.com / bridgewater.com first).
- Audio: transcribe in full (faster-whisper; ivrit-ai model for Hebrew, large-v3-turbo for English).

## 2. Ledger loop (fixed section in every issue)
- `python3 tools/weekly/ledger_check.py <issue date>` -> overdue / due-within-45-days rows, S&P level calls auto-scored.
- Every issue carries "מה התממש ומה לא": status changes this week, then new forecasts.
- Update `docs/research/forecast_ledger.csv` (status text: hit / partial / miss / open, with the evidence).

## 3. Fact-check gate (blocking)
Before rendering, `facts.csv` in the issue folder lists every checkable fact in the issue:
`fact,value,source,checked_against,verified`
- Mandatory rows: every number in the KPI boxes and market table; every central-bank decision; every
  dated event; every statement of the form "X happened" in Israel/US politics.
- Mandatory sweep: news headlines for Israel and the US for the covered week (government, budget,
  war/ceasefire, elections, central banks), so that no major event is missing from the framing.
- A fact quoted from a source (e.g. "Greenfeld says CPI core is 1.1%") is checked against the primary
  source where one exists; otherwise it is written as attributed, not as fact.
- `verified` must be `yes` for every row. `python3 tools/weekly/build.py docs/digests/<date>` refuses
  to build otherwise.

## 4. Build and check
- `python3 tools/weekly/build.py docs/digests/<date>` (src -> html -> pdf).
- Page check: `pdftotext` lines per page; no page under ~10 lines except section ends; visual check of
  pages with tables. Page breaks only before "חלק" headings.

## 5. Deliver
- Commit + push, send the PDF in the chat (pilot).

## Running header and page numbers
- Every issue has the name of the series, "המצפן הכלכלי", plus an issue line in its <head>: `<meta name="series" content="המצפן הכלכלי">` and `<meta name="issue" content="גיליון N · ...">`. Write plain text, without {{ }}; numbers are made LTR automatically.
- tools/pdf/render.js puts the series and the issue line on the right of the header, and the current part (an h2 that starts with "חלק" or "פרק") on the left. The footer reads "עמוד X מתוך Y". This works for any booklet rendered with render.js.

## Review (from issue 4)
After the first build, follow docs/REPORT_METHOD.md:
1. Run the critic and the reader agents in parallel.
2. Fix what they found.
3. The critic re-checks the fixes.
4. Do the final build and look at the page images.
5. In the delivery message, summarize what the critic and the reader found.
