# Report method for "המצפן הכלכלי" (fixed on 20.12.2026)

Adapted from the method of "מצפן הדיור" (haimorti/nadlan, docs/REPORT_METHOD.md), after a review of what fits a digest of experts' views.
The owner's decision of 20.12: keep the glossary and the per-source structure. One or two review agents are allowed when they improve the result.

## Guiding principle
- Be very strict about attribution, numbers and the validity of conclusions. Be free in analysis and writing.
- Depth is not length. Every section should earn its place.

## Process (each issue)
1. **Collect and draft** (me): follow PROCESS.md, steps 1–4, and build.
2. **Critic** (a separate agent, `.claude/agents/critic.md`): checks fidelity to the sources and to the data, graded קריטי / מהותי / שיפור. It does not comment on style.
3. **Reader** (a separate agent, `.claude/agents/reader.md`): reads only the PDF. Reports where it lost the thread, too many numbers, "so what?", paragraphs to cut, and layout.
   Run steps 2 and 3 in parallel. Give each agent the paths only, not my conclusions.
4. **Fixes:** fix every קריטי and מהותי issue. Take the reader's cuts unless a cut removes a source's reasoning.
5. **Verification:** the critic re-checks the changed sections, including claims that simplification made stronger.
6. **Final build and visual check** of the page images.
In the delivery message, say briefly what the critic and the reader found and what changed.

## Writing (principles, not quotas)
- **A section heading is the question the reader really has**, for example "האם הפד יעלה שוב בינואר?", or a plain answer. Not a dry label.
- **Each section is a small investigation:** what it looks like at first ("לכאורה…"), what is behind it ("אלא ש…"), the evidence or argument, and then what it means.
- **Every section ends with its implication** for the market, the portfolio, or which forecast to watch. No "so what?" left open.
- **Few numbers, rounded**, and only those that carry the argument.
- **Uncertainty in plain words, with the reason** ("עדיין מוקדם לקבוע, כי…").
- **Each source keeps its own section** (the point is to judge who is right over time), but the first pages must give one picture of the week: who agrees, who disagrees, and on what.
- **Keep the glossary.** Explain mechanisms in plain language. The reader is learning.
- **A limitation that changes the meaning goes in the body text, explained.** A footnote is not enough.
- **The conclusion sentence of a section may be bold.** At most one per section; no colored highlighting.

## Structure additions (from the portable guide, 20.12)
- **Top of the issue:** a strip of 3–4 key-figure cards: a large number and a short label.
- **End of the issue:** a "בשורה התחתונה" box (two or three sentences: the picture of the week) and a "מה כדאי לבדוק בשבועות הקרובים" box, tied to the ledger's upcoming checks.
- **Issue 4 is a trial:** it is judged as a finished product (analysis, writing, sources, layout). Apply the method to the full monthly only after the owner approves it.
- **Writing rules are principles, not quotas.** Counted rules make the text robotic. If a section has no real implication, do not invent one.

## Numbers
- Numbers in the market table and the ledger come from data (`market_data.py`, FRED, BoI, CBS), never typed from memory.
- Numbers quoted from a source are attributed to that source ("לדבריו") and listed in facts.csv as attributed.
- Keep apart level and change; one month and 12 months; seasonally adjusted and original. Check for base effects.
- **Display:** build.py colors every `{{...}}` that holds a figure (%, $, decimals, large numbers) blue and bold, so a figure is visibly data. Plain dates and years stay uncolored.

## Layout
- Each part starts on a new page, under a running header with page numbers (render.js).
- After every build, look at the page images. Do not trust the CSS.
