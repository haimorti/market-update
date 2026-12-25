# CLAUDE.md: the personal economic-intelligence system ("המצפן הכלכלי")

Read this first. It holds everything a new session needs in order to continue from where the last one stopped.
Status as of **25.12.2026**. Update the "Status" section at the end of every working session.

## What this is
- The owner is a private Israeli investor: long-term, passive.
- The product is a **weekly Hebrew digest delivered as a PDF**, named **"המצפן הכלכלי"**. It collects analysis and forecasts from top professionals worldwide and in Israel. Its purpose is learning, not making decisions.
- Full specification and decisions: `docs/PLAN.md`. Weekly procedure: `docs/PROCESS.md`. Writing and review method: `docs/REPORT_METHOD.md`. All three are mandatory reading before building an issue.

## How to work with the owner
- **Reply in Hebrew, concisely. Depth is not length.** Be firm only about what is actually known, and mark interpretation with [הנחה].
- **RTL:** Hebrew is RTL; English, numbers and brand names stay LTR.
  - In the digest source, use `{{...}}`. build.py turns it into `<bdi class="ltr">`.
  - In chat replies, wrap the reply in `<div dir="rtl" align="right">` and put LTR bits in `<bdi>`.
- Do not rewrite Hebrew copy unless asked.
- **Agents:** do the main work yourself. The owner allowed (20.12) one or two review agents per issue when they improve the result: `critic` and `reader` (`.claude/agents/`). No other agent fan-out.
- **Free sources only.** Deliver the PDF in the chat with SendUserFile.
- **Digest depth:** at least about one page of explanatory prose per source that has new material. Cover:
  - the forecast and the reasoning, with its mechanism;
  - the environment;
  - the assets involved;
  - a "מה זה אומר לתיק" box;
  - a "[הערה שלי]" box.
  Use plain language and include a glossary.
- Report mistakes plainly and fix them. Never invent names or facts: if unsure, say so in the text.

## Hard rules
- Never send the owner's email or personal details to outside services. Exception: newsletter sign-ups the owner explicitly authorized.
- Do not bypass reCAPTCHA or bot blocking. Funder.co.il blocks automation (403); a stealth attempt was refused. Do not retry it in any form.
- Commit trailers follow the session's instructions. Never put model identifiers in commits or files.

## Pipeline (commands)
- Market data: run `python3 tools/weekly/market_data.py` in a scratch dir. It writes `market.json` from FRED and the BoI SDMX.
  - Use curl for FRED. Python urllib gets disconnected.
- Ledger: `python3 tools/weekly/ledger_check.py YYYY-MM-DD`. It lists forecasts that are due and auto-scores S&P rows.
  - Ledger file: `docs/research/forecast_ledger.csv` (40 rows).
- Build: `python3 tools/weekly/build.py docs/digests/<folder>`.
  - Fact gate: `facts.csv` must exist and every row must say `verified=yes`, or the build stops.
  - No `<!--` placeholders may remain.
  - It renders via `tools/pdf/render.js` with Playwright Chromium.
- PDF header and footer (`render.js` + `overlay.py`):
  - Header, right: series and issue line, from `<meta name="series">` and `<meta name="issue">`. Write plain text there, no `{{}}`.
  - Header, left: the current part, taken from any h2 that starts with "חלק" or "פרק".
  - Footer: "עמוד X מתוך Y".
- Page check:
  - `pdftotext -f p -l p` line counts per page; `pdftoppm` contact sheets for a visual check.
  - Page breaks go only before "חלק" headings. Avoid near-empty pages.
- Transcription with faster-whisper:
  - Convert first: `ffmpeg -ac 1 -ar 16000`.
  - Pass a numpy array, not a filename: `wave` → `np.int16/32768`. A filename fails on a PyAV error.
  - Models: `ivrit-ai/whisper-large-v3-turbo-ct2` for Hebrew, `large-v3-turbo` for English. Settings: `int8`, `cpu_threads=4`, `vad_filter=True`.

## Sources and channels (what works)
- **Source registry and trust map:** `docs/research/source_registry.csv`. Gates 1–3 are documented in `docs/research/gate*`.
- **Core sources:**
  - Marks, Dudley, Bernstein, Bridgewater, GMO
  - Gave, Constan, Greenfeld, Yardeni
  - Howell: shares a liquidity slot with Constan.
- **Israel:**
  - Greenfeld (מנועי הכסף podcast)
  - Gilon & Gordon (גילאון וגורדון) podcast
  - **Trial voice: Alex Zabezhinsky**, Meitav weekly review. Free, with a PDF.
    - Archive: `https://www.meitav.co.il/economic_reviews/macro_analysis_2026/`
    - He is a Gate-1 exception. See `docs/research/gate_zabezhinsky.md`.
- **Dudley and Yardeni:** the Bloomberg Talks RSS, `https://omny.fm/shows/bloomberg-talks/playlists/podcast.rss`. Filter titles by name.
- **Forward Guidance (Howell and others):** pauses in December, resumes January 2027.
- **G&R:** subscribed. The blog is `blog.gorozen.com/blog`.
- **Gmail:**
  - Label "מודיעין-כלכלי" (Label_37) exists.
  - There is no filter yet; the owner creates it manually.
  - Search for new mail from gorozen.com and bridgewater.com, then apply the label.
- **BoI USD/ILS:** `https://edge.boi.gov.il/FusionEdgeServer/sdmx/v2/data/dataflow/BOI.STATISTICS/EXR/1.0/?c%5BSERIES_CODE%5D=RER_USD_ILS&lastNObservations=N&format=csv`
- **Israeli CPI:** `https://api.cbs.gov.il/index/data/price?id=120010&format=json&download=false&last=N`

## Issues so far
| Issue | Folder | Status |
|---|---|---|
| 1 | `docs/digests/2026-12-14` | pilot, 31 pages (before the fact gate existed) |
| 2 | `docs/digests/2026-12-18` | pilot, 14 pages |
| **3** | `docs/digests/2026-12-monthly` | **first full report**, a monthly consolidating 20.11–18.12; 48 pages. This is the first issue the owner reads. |
| 4 | `docs/digests/2026-12-25` | delivered 25.12, 19 pages. First issue built with the report method (critic + reader). Transcripts in `transcripts/`. |
| 5 | `docs/digests/2027-01-01` (to create) | next weekly issue, about 1.1.2027. |

## Status (update at the end of each session)
- **25.12.2026:** issue 4 was delivered from the scheduled run.
  - Critic and reader both ran. Main fixes:
    - 4.1 framing: only an actual cut decides; no cut does not refute Zabezhinsky.
    - Greenfeld row 8 is back to open: it concerns global tariffs, not China.
    - PCE headline y/y was unchanged at 3.8%.
    - One market-table window, from 15.12.
  - Ledger rows 33–40 are new.
  - The owner still has not given feedback on issue 3 or 4. Ask about length, order and the glossary: the reader suggested cutting glossary terms unused in the issue, but the owner asked to keep the full glossary, so it was kept.
  - G&R full Q3 PDF is behind a personal-details form. Ask the owner (open_gaps #5).
- **Next ledger checks:**
  - 31.12: #19 Yardeni 7,500.
  - 4.1: BoI decision, #33 Zabezhinsky vs #37 G&G and #24 Greenfeld.
  - 15.1: #27 CPI Dec (+0.4% / revised +0.2%).
  - Jan FOMC: #1, #14.
  - 31.1: #8 global tariffs.
- **Bridgewater:** decide on a fallback channel on 15.1.2027.
- **Open gaps:** `docs/research/open_gaps.md`. Check it in every weekly run.
- **20.12.2026:** the report method was adopted (docs/REPORT_METHOD.md). Keep the glossary and the per-source structure.
