# CLAUDE.md: the personal economic-intelligence system ("המצפן הכלכלי")

Read this first. It holds everything a new session needs in order to continue from where the last one stopped.
Status as of **20.12.2026**. Update the "Status" section at the end of every working session.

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
  - Ledger file: `docs/research/forecast_ledger.csv` (32 rows).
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
| 4 | `docs/digests/2026-12-25` | next weekly issue. `notes.md` holds the carry-over items. `digest.src.html` there is an old draft: replace it. Do not repeat Dudley 2.12/4.12 or Zabezhinsky 13.12. |

## Status (update at the end of each session)
- **20.12.2026:** the report method was adopted from מצפן הדיור (docs/REPORT_METHOD.md): critic and reader passes, question headings, an implication at the end of every section, figures colored automatically by build.py. Keep the glossary and the per-source structure. Apply it from issue 4.
- **18.12.2026:** issue 3 was delivered.
  - The owner has not yet given feedback. Ask about length (48 pages), order and what to cut.
  - Then build issue 4 for 25.12, following PROCESS.md.
- **Scheduled run:** a one-shot task on 25.12.2026 at 07:07 Israel time (trigger `trig_01HoJ9zZ1D5ynFUi75UnWbqD`). It fires into the **original** session, not a new one.
  - If you work in a new session, check `list_triggers` so that issue 4 is not built twice.
- **Open gaps** to complete over time: `docs/research/open_gaps.md`. Check it in every weekly run.
- **Next ledger checks:**
  - #19: Yardeni 7,500 by end-2026, due 31.12.
  - #27: Zabezhinsky CPI Dec +0.4%, due 15.1.
  - #1: Gapen, January hike.
  - #8: Greenfeld, tariffs by 31.1.
- **Bridgewater:** decide on a fallback channel on 15.1.2027.
