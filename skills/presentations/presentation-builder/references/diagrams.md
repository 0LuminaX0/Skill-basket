# Diagrams: structure first

A diagram is good when its geometry says the same thing as the argument. Before drawing, write
down in one line each:

1. **Elements**: which are main steps (numbered) and which are sub-parts (unnumbered)?
2. **Flow**: what leads to what? Is it a loop, a sequence, a ranking, a split?
3. **Symmetry**: which elements mirror each other (input/output, before/after, two sides)?
4. **What the overview shows**: names only. Details go on the detail slides and in the notes.

Then pick the matching pattern below. If the person sent a sketch, extract these four things from
it; don't copy its positions, arrows and side notes literally.

## Anti-patterns (each of these was rejected by a real user)
- **Boxes with arrows between them** when the idea is a cycle. A cycle is a ring.
- **Arrows into nowhere**: an arrow must start and end at an element (or the slide edge with a
  stated meaning). "Drop-out" arrows with no destination read as random.
- **Paragraphs inside the diagram**: sub-headers, questions and bullet details under every node.
- **Numbering a sub-part as a step** (a "6" on the return arc of a 5-step cycle). If something is a
  part of a step, it is a sub-node of that step.
- **Asymmetric structure for symmetric ideas**: if there is an "out of" there is usually an "into".
- Uneven node spacing on a ring without a reason.
- Labels that collide with lines, or arrowheads pointing against the flow.

## Patterns (all in deck_kit or example_deck.py)

### Cycle (ring)
`d.ring(s, cx, cy, r, nodes)`: one circle, evenly spaced numbered nodes, small arrowheads halfway
between nodes pointing clockwise, start node in accent and slightly larger. Labels outside the ring:
left/right nodes get side labels, top/bottom nodes get labels above/below.
- 5 nodes with the start at 9 o'clock: angles 180, 252, 324, 36, 108. This makes the ring
  mirror-symmetric about the horizontal axis (2↔5, 3↔4).
- Ring radius ≈ 1.3–1.45 on the 16:9 canvas, centre around x 5.1–5.3, y 3.2.

### Axis with sub-nodes (in/out of one step)
When one step has an input side and an output side (e.g. a referendum: what goes back into the
ballot, what comes out of it), draw a vertical line through that node, outside the ring: sub-node
below = input, sub-node above = output, both unnumbered (small accent diamonds), arrows running the
same direction (bottom → node → top). At 9 o'clock the vertical tangent leaves the ring cleanly.

### Step navigation
For a section that walks through the diagram's steps, put `d.step_nav(s, steps, active)` top right
on each step slide, and title the slides "Step n: plain name". The overview slide's notes say
"the dots show where we are".

### Hierarchy / ranking
`d.pyramid(...)`: bars narrow at the top (recognised, acted on) to wide at the bottom (never asked),
fill strength falling with rank (accent → white → grey → dashed outline). One example per level,
right-aligned column, joined by dotted leaders.

### Comparison (two sides + what's missing)
Two columns with thin top rules and small caps labels (YES / NO, UKRAINE / SWITZERLAND), then a
third dashed accent box for the thing neither side covers. The dashed box is the point.

### Before → now
Two translucent cards with an accent arrow between; the "before" text muted, the "now" text bold
with an accent bar on its card.

### Instrument tree (one parent, three options)
A small caps parent label centred, a thin bracket line splitting into three column rules; each
column: name, big number (the threshold), muted caption, divider, what it does, one muted line.
Highlight the column that is "our case" with an accent rule and a small outlined accent tag.

### Threshold text ("or" vs "and")
Two lines of large text (24–28 pt) with the one differing word in accent bold; a muted label above
each line naming the source. Then two short consequence lines.

### Numbers side by side (same origin, different outcome)
Two big numbers with captions, an arrow between with a 9 pt caption for the link, and a filled
accent tag under the favoured one vs an outlined tag under the other. One plain sentence under a
divider with the reading.

## Checking a diagram
Render at 110 dpi and look at it full size. Check: arrowhead directions, label collisions,
consistent spacing, nothing wraps, the structure is readable without the notes, and the overview
has only names.
