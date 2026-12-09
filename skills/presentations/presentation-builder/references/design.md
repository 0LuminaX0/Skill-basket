# Design: hierarchy, contrast, ratio

All values are on the 10-inch design canvas (deck_kit scales them). The default look is dark and
photographic: full-bleed photos under black overlays, white type, one warm accent.

## Hierarchy (top to bottom of importance)

| Level | Use | Size / weight | Colour |
|---|---|---|---|
| Focal | the one thing on the slide: big number, diagram, key statement | numbers 40–66 pt bold; statements 17–22 pt bold | text, or accent if it IS the point |
| Title | what the slide is about | 24 pt regular (title slide 40 pt) | text |
| Body | short sentences, list items | 12.5–16 pt | text |
| Secondary | captions, the "before" side, examples at lower rank | 10–12 pt | muted |
| Label | names a block: "WHAT THE AMENDMENT CHANGES" | 8 pt bold caps, tracking 1.2 | muted (accent for the emphasised block) |
| Section tag | "04  CYCLE OF IGNORANCE" with a small accent square | 8 pt bold caps, tracked | muted |
| Furniture | source line (left), photo credit (right, italic), slide number | 7–8 pt | dim |

Rules:
- Exactly one focal element per slide. If two things compete, shrink one or split the slide.
- Title is regular weight; emphasis comes from the focal element, not a bold title.
- Max three text sizes in the body area of a slide.
- Labels never repeat the title. Use them to name columns/blocks only.

## Accent
- One accent colour per deck. It marks: the active step, the emphasised column, the new thing
  versus the old, the missing thing (dashed accent box), the start node of a cycle.
- Per slide, accent goes on one idea (it may appear on 2–3 elements belonging to that idea, plus
  the step nav).
- Accent-filled shapes take dark text (`on_accent`).

## Contrast and emphasis devices (use sparingly, in this order of strength)
1. **Inverted card** (white card, dark bold text): the single most important statement of a
   section, e.g. the research question or the project focus. At most one per slide, a few per deck.
2. **Big number** (46–66 pt bold) with a one-line muted caption.
3. **Accent rule or bar** on one card/column (0.05 in bar or a thicker top rule).
4. **Dashed accent box**: what is missing / not counted / never asked.
5. **Greyed text**: the "before" state, lower ranks, examples.

## Backgrounds and overlays (dark mode)
- Every slide gets a photo or the person's own dark texture image. No flat black slides when photos exist.
- Text on the left, photo visible on the right: `fade=(0.85–0.93, 0.45–0.7)`.
- Text across the whole slide: `dark=0.55–0.8` (solid overlay).
- Already-darkened textures from old decks: `dark=0.2–0.3`.
- Title slide: `fade=(0.15, 0.7)` plus `vfade=(0, 0.55)` so the photo dominates.
- Translucent cards on photos: panel colour at 0.72–0.9 opacity.
- Check on the render: the photo should be recognisable, the smallest text still readable.
- Light mode: same numbers with white overlays.

## Photos
- Sources, in order: the person's own material (earlier decks via `extract_style.py --images`),
  then public-domain/CC images they approve. Never photos of identifiable private people;
  no downloaded photos of public figures.
- Match the photo to the slide's subject; don't reuse one photo on adjacent slides.
- Crop to fill (the kit never stretches). Put the subject where the text isn't.
- Credit every photo, bottom right, 7 pt italic: "Place, year. Photographer / Agency, licence".
  Carry credits over from the person's earlier deck. Missing credit → tell the person.

## Text-to-visual ratio
- Picture or diagram area ≥ 40% of the slide on most slides (a full-bleed photo counts when it is
  visibly present, not crushed).
- Content blocks stay inside x 0.75 → 9.3, y 1.3 → 4.95 (16:9). The band above is for tag/title/nav,
  the band below for source/credit/number.
- Leave real empty space. A slide with three short lines and a big number is finished.

## Layout grid (16:9 design canvas 10 × 5.625)
- Left content edge `X0 = 0.75`, right edge `XR = 9.3`. Vertical rule at x = 0.38 with a diamond
  at the top (from the reference deck; drop it if the template has its own furniture).
- Tag y 0.345, title y 0.56, content from y ≈ 1.3, source/credit/number at `SH − 0.33`.
- Columns: 2 × 3.85 with a 0.75 gutter, or 3 × 2.6 with ~0.3 gutters.
- Step nav (numbered dots) top right on every slide of a multi-step section.

## Section structure
- Section tags numbered in order ("01  RECAP", "02  FEEDBACK"…). If slides move, renumber.
- If the person's template defines sections (recap, feedback, concepts, base, beyond, next,
  misc), keep them.

## Typography
- One family, two weights (regular, bold). Italic only for credits, quoted feedback and questions
  in a diagram.
- Tracking 1–1.2 on caps labels only.
- Line spacing 1.05–1.1 for multi-line body text.
- Use typographic quotes and apostrophes (’ “ ”), "×", "–" for ranges.
