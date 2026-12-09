---
name: presentation-builder
description: Build or rebuild a .pptx presentation from source material (notes, PDFs, papers, feedback, sketches, screenshots of slides) in a clean, photographic, low-text style that doesn't read as AI-made. Adapts to a supplied template .pptx, an earlier deck as PDF, or a style.md. Use when someone asks to build, redesign, restyle or fix up a PowerPoint deck, or to turn a sketch or screenshot into a proper slide.
---

# Presentation builder

Builds PowerPoint decks with python-pptx that look designed by a careful person: one idea per
slide, a clear focal point, photos as backgrounds, diagrams that show structure, and wording a
student or professional would actually say out loud. Then renders the deck and fixes it until it
is clean.

Everything here was learned the hard way on a real deck. The three things people notice first,
in order: **wording that sounds generated**, **too much text**, **weak contrast and hierarchy**.
Fix those before anything else.

## Files

- `scripts/deck_kit.py` — layout primitives (backgrounds with overlays, frame, cards, stat,
  step nav, ring/cycle, pyramid). Design canvas is always 10 in wide; it scales to any template.
- `scripts/extract_style.py` — reads fonts, colours, slide size, photos, photo credits and a logo
  out of a template .pptx or an earlier deck's PDF.
- `scripts/render.sh` — pptx → PNG per slide + contact sheet, for checking.
- `references/writing.md` — **read before writing any slide text.** Phrasing rules, banned
  patterns, before/after examples.
- `references/design.md` — hierarchy, sizes, contrast, overlay values, text-to-visual budget,
  photo handling.
- `references/diagrams.md` — read before drawing any schematic. Structure-first method and
  patterns (cycle, axis, hierarchy, comparison, before/after, instrument tree).
- `examples/example_deck.py` — a 7-slide build using every pattern. Copy its structure.

## Workflow

### 1. Read all the material first
Read every file the person gave: notes, earlier decks, feedback sheets, bibliographies, sketches,
screenshots. Find the argument: what is the one question, and what does each section contribute
to it? Use the person's own terms, their professor's or client's phrasing for key questions, and
their section names. If they sent screenshots of slides they made, keep their content and intent,
redo the design, and check the facts.

Write a slide list before building: number, section tag, plain title, the one point, the focal
element (photo / big number / diagram / key statement card), the source. Aim for one point per
slide; split a slide that has two.

### 2. Resolve the style (adaptive)
Priority, highest first: **style.md** → **template .pptx** → **earlier deck (PDF/pptx)** → kit defaults.

```bash
python scripts/extract_style.py template.pptx
python scripts/extract_style.py earlier_deck.pdf --images img/
python scripts/extract_style.py earlier_deck.pdf --logo 1 0 0 0.3 0.15 --out img/logo.png
```

- **Check the real slide size.** Never assume 13.33 × 7.5. The kit designs on a 10-inch-wide
  canvas and scales everything; use `d.SW`, `d.SH`, `d.X0`, `d.XR` instead of numbers that only
  fit one size.
- **Font:** template theme font, unless it is generic (Arial, Calibri, Aptos) and the person's
  earlier material uses a distinctive one; then use that, and say they need it installed. Set the
  font on every run (the kit does).
- **Accent:** one colour, from style.md, then the template's accent1, then a saturated colour from
  the earlier deck. Never introduce a second accent.
- **Photos:** pull them from the person's earlier decks (`--images`), keep their credits. Do not
  download photos of real people. If no photo fits a slide, use the darkest neutral background
  photo from their material rather than a flat colour, and say which slides need better photos.
- **Logo:** extract it from their earlier material; don't redraw an institution's logo.
- **Light templates:** `Theme(mode="light")` flips overlays to white and text to dark.

`Theme.resolve(style_md=..., template=...)` merges these. A style.md can be prose plus a fenced
block:

````
```theme
font: DM Sans
mode: dark
accent: #E8833A
muted: #A7ABB2
size_title: 24
```
````

### 3. Check the facts
Before a number or claim goes on a slide, check it against a source (search the web for anything
current). When the person's draft says something the sources contradict, fix it and tell them
exactly what changed and why; never silently keep a wrong figure or silently drop it. If a figure
can't be verified, leave it out or mark it, and say so. Don't invent references; every source on
a slide must be in the references slide.

### 4. Build
Write one build script (`build_deck.py`) next to an `img/` folder and the template. One commented
block per slide. Start from `examples/example_deck.py`:

```python
import sys; sys.path.insert(0, "<skill>/scripts")
from deck_kit import Deck, Theme, L, R, C, MID
d = Deck(template="template.pptx", theme=Theme.resolve(style_md="style.md", template="template.pptx"), img_dir="img")
s = d.slide()
d.background(s, "photo.jpg", fade=(0.88, 0.5))
d.frame(s, "02  FEEDBACK", "What you told us, and what we changed")
...
d.notes(s, "What the speaker says, in plain spoken sentences.")
d.save("deck.pptx")
```

Rules while building (details in references):
- Every content slide: section tag + plain title + **one focal element** + at most ~45 visible
  words + one source line. Details go in speaker notes or a detail slide.
- Overview diagrams carry names only. Explanations belong on the step slides.
- Accent colour marks the one thing the slide is about. Nothing else is orange/accent.
- Small caps labels (8 pt, tracked) name blocks; they never repeat the title.
- No subtitles under titles, no footer strips, no "key takeaway" boxes, no decorative icons.
- Speaker notes on every content slide.

### 5. Render, look, fix — repeat
```bash
bash scripts/render.sh deck.pptx render 96
```
Look at `render/montage.png`, then at full-size slides for anything dense (diagrams, tables).
Fix and re-render. Do at least two rounds; stop only when every item below passes.

**QA checklist**
- [ ] No text overflows its box, wraps mid-word, or collides with a shape or another label
- [ ] No two-line label where one line was intended (widen the box or shorten the words)
- [ ] Every title fits on one line; section tags numbered in order through the deck
- [ ] Each slide has one focal element, and the eye lands on it first
- [ ] Photos visible (not crushed to black) yet text contrast is strong
- [ ] One accent colour, used for one thing per slide
- [ ] Wording passes `references/writing.md` (read every text string once more)
- [ ] Every number checked; every cited source is in the references
- [ ] Credits on photo slides; slide numbers; speaker notes present
- [ ] Fonts: every run set to the chosen font (`python -c` over runs to confirm)
- [ ] Diagrams: structure checked against `references/diagrams.md`

### 6. Deliver
Send the .pptx and a zip of the build kit (script, `img/`, template, style.md) so it can be rebuilt.
Report briefly: what changed, facts corrected (with sources), placeholders left (dates,
disclosure lines, missing photo credits), fonts to install.

## When the person sends a sketch or a screenshot of a diagram
Don't transcribe it. Work out its structure (what flows into what, what is a step vs a sub-part,
what is symmetric), then draw that structure cleanly. See `references/diagrams.md`. If the sketch
numbers something that is really a sub-part, unnumber it and say why.

## When the person says it looks bad
Ask yourself which of the three it is (wording, density, contrast/hierarchy), fix all three
anyway, and show a render before handing it back. Don't defend the previous version.
