---
name: ttm-ppt-builder
description: Design and deliver a theme-agnostic Toastmasters Table Topics Master deck from intake to QA, with bilingual slides and an official-brand visual baseline. Use when a member is Table Topics Master or needs a Table Topics PPT, Table Topics questions, a timed nine-grid deck, or a 14-page TT presentation; covers intake, question design, visual direction samples, python-pptx generation, and pre-meeting checks.
---

# TTM PPT Builder — Table Topics Master deck workflow

## Dependencies and capability fallback

- **Dependencies:** Python 3 with `python-pptx`; write access to an output folder; PowerPoint or LibreOffice for visual inspection. Optionally PowerPoint COM for link checks on Windows.
- **Useful output:** a runnable build script plus a 14-page `.pptx` (cover, nine-grid index, 9 main questions, 3 backups).
- **Fallback:** in a text-only chat, deliver the confirmed question set, the nine-grid table, the visual specification, and the build script as text, and say plainly that the deck itself was not rendered or visually checked. Never claim a deck exists without opening it.
- **Ask, do not assume**, when a required field is missing (see Phase 1). Only the fields marked as having defaults may proceed with a stated default.

## Theme decoupling (highest priority)

This skill defines **structure, workflow, visual system, and technical rules only**. It presets **no theme**.

- Every theme, scenario name, question, and topical reference must come from this session's Phase 1 input.
- Any concrete wording in this file (scenario names, question sentences, file names) is **format illustration only** and must be replaced with the member's theme.
- Before starting, confirm that the theme, the three scenario column names, and all questions come from this session.
- ⛔ Never let a previous theme (a past festival, country, or industry) leak into a new deck.

## Bilingual presentation (mandatory, whole deck)

**Except for bare numbers, emoji, and brand marks, every audience-facing text must appear in both Chinese and English** — not merely the questions.

**Primary / secondary language.** Phase 1 ⑨ decides the pair. Below, **L1 = primary**, **L2 = secondary**:

- ⑨ Chinese-primary → L1 Chinese, L2 English
- ⑨ English-primary → L1 English, L2 Chinese
- ⑨ half and half → keep Chinese-primary unless the member confirms otherwise

| Layer | L1 (primary, top) | L2 (secondary, below) | Size ratio |
|---|---|---|---|
| Main title (P1) | 44–60pt bold | 18–24pt italic | ≈ 1 : 0.4 |
| Question body (P3–P14) | 26–30pt bold | 16–18pt italic | ≈ 1 : 0.6 |
| Column headers / scenario headers | 16–20pt bold | 10–12pt | ≈ 1 : 0.6 |
| Labels / buttons / timing / info | 12–16pt | 9–10pt | ≈ 1 : 0.7 |

Layout rules:

- Put both languages in **two paragraphs of one textbox** (p1 = L1, p2 = L2). ⛔ Two separate textboxes will misalign on any layout change.
- L2 sits directly under L1, same alignment, italic, secondary colour (pale grey or Gold on dark backgrounds; `#808080` on light).
- L2 must not compete with L1: smaller, not bold by default.
- Set `vertical_anchor = MSO_ANCHOR.MIDDLE` on both so the pair stays optically centred.

**Coverage checklist (any missing item means rework):**

| Page | Elements that must be bilingual |
|---|---|
| P1 cover | Theme title (+ English subtitle), club name (member's own English name), meeting date, `Table Topics Master: <name>` |
| P2 nine-grid | Page title, 3 scenario headers, 3 difficulty labels, PREP hint, backup buttons, timing bar |
| P3–P14 question pages | Difficulty label, scenario name, question body, PREP hint, back button, timing bar |

**Narrow columns (P2 difficulty bar, backup buttons):** bar width ≥ 1.10", three lines — emoji / L1 difficulty name (10–11pt bold) / L2 (8–9pt). ⛔ Do not drop the second language because the column is narrow.

**Proper nouns:** use the member's own English name for the club, people, and scenarios. If none is given, use pinyin and list those choices in the handover. ⛔ Never translate freely or substitute an example English name.

## Five phases

```
Phase 1 intake → Phase 2 question design → Phase 3 candidate samples (3–5, actually rendered)
     → member picks / mixes / customises → visual spec locked
     → Phase 4 deck generation → Phase 5 QA → deliver .pptx
```

**Gate:** Phase 3 must end with the member's choice. ⛔ Never jump to the full 14 pages without it.

## Phase 1 — Intake (nine required fields)

Ask for these; do not assume:

| # | Field | Example (placeholder, not a preset) | Default if unstated |
|---|---|---|---|
| ① | Table Topics theme | "<this session's theme>" | none — must be collected |
| ② | **TTM name** (the host) | "<real name>" | none — must be collected; ⛔ never invent or leave blank |
| ③ | Club full name | "<official club name>" | none — must be collected |
| ④ | Meeting date | "<YYYY-MM-DD>" | today |
| ⑤ | Difficulty tiers | "bronze / gold / diamond" or "easy / medium / hard" | 3 tiers |
| ⑥ | Scenario columns (the grid's columns) | "scenario A / B / C" | propose 3 names fitting the theme, ask for confirmation |
| ⑦ | Timing rules | "green X:XX / yellow X:XX / red X:XX" | standard Toastmasters timing |
| ⑧ | **Output folder** | "a folder on the desktop" or "the current folder" | current working directory — **ask first, then default** |
| ⑨ | **Meeting language** ⚠️ the bilingual switch | "Chinese-primary / English-primary / half and half" | **Chinese-primary**; switch only when the member says the meeting is English or the audience is mainly English-speaking |

⑨ decision rule: judge by **the meeting's working language and the language the host opens in**, ⛔ never by "there are foreign guests in the audience".

**Output-folder rule (⛔ do not skip):**

- Ask where files should go during Phase 1, not after generation; never quietly save to the working directory.
- Use the given path and state the full path in the handover.
- Only when the member says "anywhere" may you use the working directory, and then say so.
- Keep the final `.pptx`, the sample `.pptx`, and the build `.py` in the same folder unless told otherwise.
- With Chinese characters or spaces in the path, use raw strings or double quotes in the script; ⛔ do not hand-escape.

**TTM name rules:**

- The name appears on **P1** as `Table Topics Master: <name>`.
- If not supplied, ⛔ do not guess or insert an example name; use `<TTM>` and remind the member to complete it before presenting.
- Transcribe the name exactly as given (English, Chinese, or both); do not translate or rewrite it.
- Date and name share one horizontal band, so the cover never looks like a missing field.

**Bilingual fields:** collect Chinese and English for the theme, club name, and all three scenario names in Phase 1. If the member gives only Chinese, propose English names and have them confirmed. ⛔ Never translate late in Phase 4 — names will drift.

If only the theme, club, and date are given, proceed with sensible defaults for difficulty tiers, three scenarios, and timing and ask for confirmation. **The TTM name is not defaultable.**

## Phase 2 — Question design (9 main + 3 backup)

### 2.1 Grid frame

- **Difficulty (rows):** 3 tiers, 4 questions each (3 main + 1 backup).
- **Scenarios (columns):** 3 × 3 = 9 main questions.
- **Backups:** 3, one per difficulty, tucked into small buttons at the bottom right of the deck.

### 2.2 Design principles (give the speaker something to say)

| Tier | Bar to answer | Characteristics | Sentence shape (fill with this theme) |
|---|---|---|---|
| 🥉 Low (label from Phase 1) | Very low | Real experience, small concrete moments almost everyone has had | "What was the last thing that happened to you related to <theme>?" |
| 🥇 Medium | Moderate | A choice or trade-off, everyday humour, room for disagreement | "If <a dilemma within the theme>, what would you choose?" |
| 💎 High | Higher | Deep reflection, touching a personal boundary, room for a point of view | "How would <theme> change one decision in your next five years?" |

**Avoid:** ❌ questions too private (marital status, savings) — speakers freeze; ❌ questions too macro ("the future of quantum computing") — nobody has material; ❌ questions needing industry expertise unless this is explicitly a professional session.

### 2.3 Topical hooks (a method, not a fixed word list)

- Identify the theme's field, then search for **real references from the last 1–2 years** in that field.
- Hooks must come from this session's search; ⛔ never reuse hot words from other themes.
- Prefer authoritative sources (industry press, official releases) over second-hand self-media.
- Hooks are seasoning; the question body still follows the three tiers in 2.2.

### 2.4 Confirmation output

- Produce a Markdown nine-grid plus a backup table.
- Each question carries L1 and L2 (L1 above, larger and bold; L2 below, smaller, italic, grey).
- Walk the member through row by row; expect rewrites.

## Phase 3 — Visual direction

### 3.1 Seven base directions (show 3–5 candidates; G is mandatory)

Full recipes: [visual direction recipes](references/visual-directions.zh.md) (Chinese).

| Direction | Visual thesis | Core palette | Suits |
|---|---|---|---|
| **A Analytical report** | Calm, evidence-led, decision document | White + Navy `#004165` + TEAL `#2DD4BF` accent | Rational, analytical, discussion themes |
| **B Community ceremony** | Formal, belonging, warmth | Warm cream + Burgundy `#772432` + Gold `#F2DF74` | Regular club meetings, celebrations |
| **C Editorial gallery** | Bold, high impact, magazine cover | Split navy / white + large gold title | Recruitment, special theme nights |
| **D Tech minimal** | Precise, rational, ordered | Navy ground + TEAL fine grid + gold type | Technology, future, precision topics |
| **E Quiet whitespace** | Restrained, breathing, type-led | White + one colour (Navy or Burgundy) | Settings that need calm focus |
| **F Split narrative** | Symmetry, parallel structure, bilingual-friendly | Two equal columns, Navy/Burgundy + gold rule | Bilingual clubs, contrast content |
| **G Official Toastmasters ★ mandatory** | Brand-direct, compliant, credible | White + solid Navy `#004165` blocks + Burgundy + Gold hairlines; Frutiger/Arial; no gradients or shadows | Every formal club meeting, joint meetings |

**G is the mandatory baseline (hard rule):**

- The 3–5 candidates must include a **complete official-brand sample as S1**; the rest come from A–F or combinations.
- S1 must be genuinely compliant: white ground, ≤3 colours per page, Frutiger or Arial, no gradients, shadows, patterns, or 3D; logo placed with generous clearance. ⛔ A recoloured other direction does not count.
- G is the reference point: the member sees the most orthodox version first, then judges the trade-offs.
- Omit G only when the member explicitly says no official style, and record their words in the sample table.

### 3.2 Mixed directions

Any two directions may be combined (C + D, A + E, B + F), described as "composition from X × palette from Y". Finer mixing is allowed, e.g. cover from C, grid from D, question pages from E.

### 3.3 Candidate samples (the gate before Phase 4)

**Samples first, full deck later. ⛔ No 14-page deck before the member confirms.**

Step 1 — build 3–5 candidates. S1 is fixed as G (complete). S2–S5 come from A–F by theme temperament or combination. Each candidate carries: number, source, 3–5 visual points (ground, main colour, title treatment, grid structure, question-page structure), one sentence on fit, and **actually rendered cover (P1) plus nine-grid (P2)** — never a text description.

Step 2 — delivery form, default A:

- **A Comparison file:** one `TT_Samples_<theme-abbr>_<YYYYMMDD>.pptx`, two pages per candidate.
- **B Separate files:** one `.pptx` per candidate, when the member wants to poll others.

Also supply a Markdown sample table (number / source / visual points / fit).

Step 3 — three ways to decide:

| Mode | What the member says | What you do |
|---|---|---|
| Pick one | "Use S3" | Build the full deck on S3 |
| Mix | "Cover from S2, grid and question pages from S4" | Record per page, merge into one spec, then build |
| Custom | "Like this image" / "dark ground, handwritten title" | New direction from the reference, show 2 sample pages, confirm, then build |

Step 4 — after confirmation, output a **final visual specification table** (which source per page, key coordinates, font sizes). This is the only basis for Phase 4 and prevents drift.

Step 5 — later tweaks touch only the named pages or elements; ⛔ do not rebuild all samples.

### 3.4 Brand colour hard constraint

```
Toastmasters Navy     #004165  ← primary (cover band, grid scenario headers)
Toastmasters Burgundy #772432  ← secondary (back buttons, burgundy emphasis)
Toastmasters Gold     #F2DF74  ← accent (author line, small headings, rules)
```

Optional extension colours, enabled by theme temperament (not official Toastmasters colours):

```
TEAL        #2DD4BF  cold accent
LIGHT_BLUE  #5BA3C4  secondary blue
GOLD_FULL   #D4AF37  high-difficulty label
BRONZE      #CD7F32  low-difficulty label
```

Details in [brand colours](references/brand-colors.zh.md) (Chinese). Colour values follow publicly published Toastmasters brand guidance; no official logo or template asset is bundled — the member supplies any logo, unmodified.

## Phase 4 — Deck generation (python-pptx)

> Gate: Phase 3.3 confirmation done and the final visual specification in hand.

### 4.1 Page structure (fixed 14 pages, 16:9, 13.333" × 7.5")

| Page | Content |
|---|---|
| P1 | Cover |
| P2 | Nine-grid index + PREP strip + backup buttons bottom right |
| P3–P11 | 9 main questions (one per page, each with a back-to-grid control) |
| P12–P14 | 3 backup questions (one per page, each with a back control) |

### 4.1.1 Cover (P1) required elements

| # | Element | Source | Size / colour |
|---|---|---|---|
| ① | Theme title | Phase 1 ① | 44–60pt bold; white or Gold on dark, Navy on light |
| ② | English subtitle (optional) | theme's English name | 18–22pt italic, secondary colour |
| ③ | Club full name | Phase 1 ③ | 16–18pt; white on dark, Navy on light |
| ④ | Meeting date | Phase 1 ④ | 16–18pt, same band as ⑤ |
| ⑤ | **`Table Topics Master: <name>`** | Phase 1 ② | 16–20pt; Gold `#F2DF74` on dark, Burgundy `#772432` on light |
| ⑥ | Toastmasters logo (optional) | member-supplied | ≤0.6" high, in a corner, never over content |

Hard rules: the label is exactly `Table Topics Master: <name>`; ⛔ never blank, never an example name, never just "TTM"; if no name was given, use `<TTM>` and remind the member item by item. The name is the only small text allowed to carry Gold or Burgundy — do not reuse that colour elsewhere or it loses its pointing function.

### 4.2 Nine-grid page (P2)

```
┌─────────────────────────────────────────────────────────────┐
│  Navy top bar: title + club + date     right: 3-card timing bar (wide) │
│  🎯 TABLE TOPICS nine-grid · <theme>      🟢 X:XX · 🟡 X:XX · 🔴 X:XX │
├─────────────────────────────────────────────────────────────┤
│  [icon+scenario A]   [icon+scenario B]   [icon+scenario C]  │  ← header cards (Navy + gold underline)
│  <scenario A EN>     <scenario B EN>     <scenario C EN>    │
├──────────┬──────────┬──────────┬──────────┤
│ <low>    │    Q1     │    Q2     │    Q3     │  ← difficulty bar + Q card
│ <mid>    │    Q4     │    Q5     │    Q6     │
│ <high>   │    Q7     │    Q8     │    Q9     │
├──────────┴──────────┴──────────┴──────────┤
│  Navy bottom bar: PREP hint       📎 Q10 │ 📎 Q11 │ 📎 Q12 │
└─────────────────────────────────────────────────────────────┘
```

Layers, top to bottom, each with breathing room:

1. Navy top bar (0.85"): title + timing.
2. Scenario header cards (0.75" high, Navy ground, gold type, gold underline): three separate rectangles aligned with the Q cards below.
3. 3×3 Q grid (~1.40" per row): difficulty bar at left (emoji / L1 / L2, three lines) + Q card.
4. Navy bottom bar (auto height): PREP hint + backup buttons.

- **Scenario headers:** ⛔ not two small lines squeezed above the grid. Three Navy rectangles, each with icon and title, aligned to their column, equal width.
- **Difficulty bar:** ⛔ never emoji alone. Three lines — emoji (large), L1 name (10–11pt bold), L2 (8–9pt) — width ≥ 1.10".
- **Other P2 text** (page title, scenario headers, PREP hint, backup buttons) is bilingual in one textbox, two paragraphs.
- **Grid cards:** show the number only (42–44pt), no keyword; the host reveals the question after advancing.
- **Backup entry:** three small buttons, equal width 1.15–1.20", equal height 0.50–0.55", 2pt border, differing only in border colour by difficulty. Styles must be identical — none may "pop out".
- **Timing:** wide version here (full Green / Yellow / Red words).
- **Spacing:** top bar → headers 0.15", headers → grid 0.18", grid → bottom bar 0.12".

### 4.3 Question pages

- Top left: difficulty card (emoji + name) + scenario name. Top right: ⏱ 1–2 min box. Left below: large Q number. Right middle: compact timing bar directly under the timer box.
- Question box: L1 26–30pt bold, L2 16–18pt italic grey, inside one textbox with two paragraphs.
- **Number-to-box clearance ≥ 0.85"** so the number is never covered.
- Add `set_shrink_on_overflow`; long questions must not overflow on any device.
- Bottom Navy bar: PREP hint left, `← 返回九宫格 · Back to Grid` right — one line, 11pt bold gold, right-aligned, width 3.7". ⛔ Do not split it into two lines inside a 0.56" box.
- Backup pages: the label `备选题 Backup` sits directly under the Q number (~x=0.5, y=2.36, left-aligned, 9pt burgundy bold), same baseline as the number, ≥0.6" clear of the card. ⛔ Not to the right of the number.

### 4.4 Two timing-bar sizes

| Location | Total width | Card size | Text |
|---|---|---|---|
| P2 top | 6.0" (wide) | three cards + label, equal | `🟢 Green 绿 X:XX` one line |
| P3–P14 top right | 2.60" (compact) | three equal cards 0.83" | `🟢 绿` / `X:XX` two lines |

Bars are bilingual too: wide writes `Green 绿`, compact uses `🟢 绿` on line one and the time on line two.

### 4.5 Hyperlinks — shape-level `click_action` (preferred)

Internal jumps use `shape.click_action.target_slide = prs.slides[n-1]`. This is native python-pptx: it writes `<a:hlinkClick action="ppaction://hlinksldjump" r:id="...">` on the shape's `cNvPr`, so the text keeps its design colour. ⛔ Text-level (`rPr`) links render as blue underlined hyperlinks — every Q number and back button turns bright blue on a projector.

```python
JUMP = []

def defer_link(shape, target_slide_num):
    JUMP.append((shape, target_slide_num))

def flush_links(prs):
    """Call after all slides exist."""
    for shape, target_num in JUMP:
        shape.click_action.target_slide = prs.slides[target_num - 1]
    JUMP.clear()
```

Notes:

- Cover the whole card: attach the same target to the Q card rectangle **and** the number textbox on top of it, or clicks on the number do nothing.
- Backup buttons: attach to the rectangle, the number textbox, and the "Backup" label alike.
- Never set per-run links inside a card, and never add a full-page transparent hotspot.
- Only if the member insists on a text-level link, also set an explicit `solidFill` and `u="none"` on the run's `rPr`, or the theme's link colour takes over.

### 4.6 Technical specification

| Item | Value |
|---|---|
| Slide size | 16:9, 13.333" × 7.5" |
| Margin | 0.5" |
| Fonts | Chinese: Microsoft YaHei or Source Han Sans; English: Segoe UI or Georgia; official G direction: Frutiger, else Arial |
| Animation | none (venue projectors are unreliable) |
| L1 question | 26–30pt bold |
| L2 question | 16–18pt italic grey |
| Horizontal alignment | `PP_ALIGN.CENTER` for grid, timing, difficulty cards; `LEFT` for titles and labels |
| Vertical alignment | ⚠️ always set `text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE`; python-pptx defaults to TOP and the grid text will sit high |
| Distinct symbols | avoid circled numbers and decorative glyphs; venue devices may lack the font |

Helper signature:

```python
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

def txt(slide, left, top, width, height, content, font_size=18, bold=False, italic=False,
        color=BLACK, align=PP_ALIGN.LEFT, font_name_cn="Microsoft YaHei", font_name_en="Segoe UI",
        valign=MSO_ANCHOR.MIDDLE):
    tb = slide.shapes.add_textbox(left, top, width, height)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = valign
    for side in ("margin_left", "margin_right", "margin_top", "margin_bottom"):
        setattr(tf, side, 0)
    return tb
```

Use `valign=MSO_ANCHOR.TOP` only for text that must hug the top: club name on the cover, grid page title, bottom PREP strip.

### 4.7 Script template

One complete runnable script per deck, in this order:

1. Imports, colour constants, `MEETING_LANG = "zh"` or `"en"` (Phase 1 ⑨), and derived `L1_FONT / L2_FONT / L1_BOLD / L2_ITALIC / L1_SIZE / L2_SIZE / L2_COLOR`.
2. Helpers: `rect`, `txt`, `add_bilingual`, `defer_link` / `flush_links`, `add_timer_bar_wide`, `add_timer_bar_compact`.
3. Data: `Q_LIST` and `Q_BACKUP`, each item holding difficulty index, scenario index, Chinese text, English text, and a long-question flag — all from the confirmed Phase 1/2 output.
4. Cover → grid → question loop → `flush_links()` → `prs.save()`.

Name the script `build_tt_<theme-abbr>.py`; it writes the `.pptx` beside itself. Column maths must be exact: `col_w = (usable_width - gap*(n-1)) / n`, and fix `grid_right` (e.g. 12.80" with 0.533" slack) before deriving widths, or the last column overflows.

## Phase 5 — QA

### 5.1 Out-of-bounds

Walk every shape on every page; right and bottom edges must stay inside 13.333" × 7.5". The grid plus backup row plus PREP strip is the usual overflow — rerun after any layout change. Debug by printing `L/T/W/H/R/B` in inches per shape.

### 5.2 Hyperlinks

- P2 Q1–Q9 → P3–P11; P2 backups Q10–Q12 → P12–P14; every P3–P14 back control → P2.
- Verify by reading `click_action.target_slide` back from the saved file:

```python
from pptx import Presentation
p = Presentation(out)
slides = list(p.slides)
idx = {id(s._element): i for i, s in enumerate(slides)}
for i, s in enumerate(slides, 1):
    targets = []
    for shp in s.shapes:
        try:
            t = shp.click_action.target_slide
        except Exception:
            t = None
        if t is not None:
            targets.append(idx[id(t._element)] + 1)
    print(i, sorted(set(targets)))
```

Expected: P1 none, P2 = {3…14}, P3–P14 = {2}.

- Also count `hlinkClick` in `ppt/slides/*.xml` with `zipfile`: it must match the number of linked shapes and appear in **no** `<a:rPr>`.
- On Windows with PowerPoint COM, `sh.ActionSettings(1).Action` should be 7 (ppActionHyperlink). Internal jumps resolve by relationship, so an empty `SubAddress` is normal — ⛔ do not call the link broken on that basis.

### 5.3 No overlap

Adjacent elements must have positive vertical clearance, especially the Q number and the question box; backup buttons need air above the PREP strip.

### 5.4 Sign-off checklist

- [ ] Member's sample choice recorded (pick one / mix / custom)
- [ ] Candidates include a complete official-brand S1 (not a recolour)
- [ ] Phase 1 ⑨ language confirmed
- [ ] Bilingual coverage complete; no Chinese-only or English-only line
- [ ] L1/L2 direction correct on P1 title, P2 difficulty bar, and the P3+ question box
- [ ] Deck matches the confirmed sample; no style drift
- [ ] P1 shows the real TTM name (not `<TTM>`, not blank, not invented)
- [ ] P1 club name and date match Phase 1 wording exactly
- [ ] Out-of-bounds = 0
- [ ] All links work and keep their design colour; whole cards are clickable
- [ ] Q numbers are not covered
- [ ] All backup questions share one style
- [ ] Brand colours used correctly
- [ ] 14 pages present

## Lessons learned

[Lessons learned](references/lessons-learned.zh.md) (Chinese) holds 22 verified pitfalls ordered by severity. Check them before generating and before signing off.

## Delivery

**Samples (Phase 3):** `TT_Samples_<theme-abbr>_<YYYYMMDD>.pptx` — two pages per candidate, S1 official brand — plus the sample table.

**Final deck (Phase 5):** `Table_Topics_<theme-abbr>_<YYYYMMDD>.pptx` in the Phase 1 ⑧ folder, with the build script `build_tt_<theme-abbr>.py` beside it, plus a one-page Markdown QA note covering out-of-bounds results, link verification, and the sign-off checklist.
