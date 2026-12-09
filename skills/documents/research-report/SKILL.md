---
name: "research-report"
description: "Write a full project, research or weekly report as a PDF with real figures. Use when turning working notes, run logs or scattered markdown into a document somebody reads end to end."
---

# Research report

Use this when turning a project's working notes, run logs and scattered markdown into a document somebody will read end to end: a consolidated project report, a weekly or progress report, a findings document, a technical write-up for a supervisor, a lab or a team.

## The failure this exists to prevent

The default output is a well-organised summary of the source files. It has the right sections, every claim carries a number, and it is unreadable. The cause is that the unit of composition is the fact rather than the argument, which is what happens when the input is a pile of notes: the output becomes a view over that pile.

Four symptoms follow, and none of them can be patched afterwards.

Figures become tables with ink on them, because fact-shaped input has nothing spatial in it to draw. Numbers arrive without a scale the reader can feel, because they were carried over from notes where they already had meaning. Explanations stop at the definition, because a summary has no reason to carry anyone from not-knowing to knowing. History becomes a changelog, because the notes recorded configurations rather than beliefs.

A report is an argument before it is a record. It is written for somebody who was not there. Evidence goes where the argument needs it, not where it happened to be generated.

## Decide what kind of document this is

The register differs more than the structure does. Settle this before stage 1.

| Kind | Reader's question | What it is organised by |
|---|---|---|
| Progress or weekly report | what moved, what is stuck | the week's decisions, not the week's activity |
| Consolidated project report | where does this stand, can I trust it | the argument from problem to current position |
| Findings or results write-up | what is true now and how well established | claims, ordered by how much they carry |
| Decision document | which option, and why not the others | the options and the criterion that separates them |
| Handover | what does the next person need to not repeat my year | live state, dead ends, and the reasons for both |

A progress report organised by activity, meaning this week we ran X and then Y, is the commonest mistake in the first row. Nobody wants the activity. They want what changed in what is known.

Settle two more things in the same breath. Who the reader is, specifically: a supervisor outside the subfield, a teammate from another discipline, an examiner, a future version of the team. And what the reader is allowed to do with it afterwards, because an internal document can carry raw uncertainty that an external one has to resolve or flag.

## Stage 1: the spine, before reading everything

Write the argument as a chain of five to nine sentences, each depending on the ones before it. Not topics, not section titles: claims, in order, that carry a reader from the problem to the current position.

The chain is the document. Anything that does not serve a link in it is an appendix or it is cut. If two links can be swapped without damage, the chain is a list and the argument has not been found yet; keep working until the order is forced.

Then decide what each link needs as evidence, and only then go back to the notes to get it. Reading everything first produces a summary of everything, which is the failure above.

**Allocate length against the spine, not against the source material.** Decide the total page budget, then give pages to links by how much they carry. Source volume measures effort, not importance, and the section with the most notes behind it is usually the one where the most time was lost rather than the one the reader most needs. A link with three sentences of evidence gets a paragraph, however many run logs sit behind it.

## Stage 2: the ignorance audit

List what the reader has to understand to follow the chain and does not already know. Be specific about what they do know, or every explanation drifts towards a textbook.

Each entry gets an explanation written from the ground, in paragraphs, without being written down to. Name the thing, say what it physically is, say what it does in this project, then use it in the next paragraph. An explanation that is never used again should not have been written, and a definition parked in a glossary is not an explanation.

The test for depth: a reader should be able to follow the reasoning that depends on the concept, not merely recognise the word next time. If the argument says a group is buried and that this matters, the reader needs to know what burial is physically, why burying that kind of group costs something, and what the alternative looks like. Stating that the group is buried and that burial is the fraction of surface area enclosed leaves them unable to judge any later sentence.

Write these before the results sections. They are the part that makes the rest legible, and they are the part that gets squeezed when the document is assembled results-first.

## Stage 3: the evidence ledger

For each spine link, record in a working file, not in the document, three things: the claim, the evidence, and what produced the evidence. A claim with no entry is an assumption and must be written as one.

This is also where contradictions surface. Working notes written over months disagree with themselves, and a report that silently picks one version inherits an error nobody can later find. When the notes disagree, re-derive the value if that is cheap, and if it is not, state both and say which is used and why.

**Claims match evidence in strength.** Illustrated is not validated. Imposed is not derived. Consistent with is not evidence for. A single run is not a rate. Do not upgrade the verb because the sentence reads better.

**Status language is a claim.** A candidate stays a candidate and a proposal stays a proposal until somebody with the authority to decide has decided. Measured comparisons between options are comparison evidence, not a selection. Establish status where the reader meets the claim, and make headings and body agree.

## Stage 4: the figure plan, before any prose

Every figure gets one line stating what it shows that the text cannot say. Write the plan, build the figures, then write around them. Prose written first will describe the figures in words and leave them redundant.

**The one-sentence test.** Write what the figure shows as a sentence. If the sentence is as informative as the figure, delete the figure and keep the sentence. A bar chart of seven values is a sentence that has been given axes.

A figure earns its place when what it shows is shape, position, relation or change: something that becomes a picture in the reader's head and would take a clumsy paragraph to say in words.

### Routing: what the claim needs, and what fails it

| What the section claims | The figure that carries it | The figure that fails |
|---|---|---|
| this object has a part that matters | a render of the object with that part marked | a bar chart of per-part values |
| two things differ in form | both rendered at one scale and orientation, side by side | two numbers in a table |
| a quantity has a ceiling or a floor | the distribution, with the bound drawn on it | the median, in text |
| one variable drives another | a scatter with the fit, residual structure visible | a correlation coefficient |
| the process has a dead end | the flow, with the dead branch visibly terminated | a list of stages |
| something changed between versions | before and after, identical scale and orientation | a delta column |
| a measurement is uncertain | the spread, or the repeats plotted individually | a plus-minus in the text |
| several interventions were compared | effect sizes with intervals on one axis | a table of means |
| a thing sits inside a larger thing | the wide view with the detail inset and keyed | two separate figures |

Refuse: fewer than about ten values; every datum labelled with its own value, which means the reader needs exact numbers and therefore needs a table; boxes containing sentences, which is a bulleted list with borders; anything that exists because a section looked bare. The commonest cause of a bad figure is a chart made because numbers existed, rather than a picture made because a claim needed showing.

### Text inside a figure

Marks belong on the picture: an arrow, a two-word label on the part under discussion, a line showing a distance, a unit on an axis, one short mark on the single most important feature. Reasoning does not. No conclusions, no caveats, no sentences, no restating values that the shape already shows. If the figure has to be read rather than seen, it is competing with the prose and losing.

### Captions

Two sentences. The first says what is shown. The second says what to notice. Then, in smaller type, what produced it: the script, the file, the dataset, the structure identifier, so the figure can be regenerated and audited. A caption that argues is a paragraph in the wrong place.

Every figure is cited in the body by number. A figure the text never refers to is deleted or moved to an appendix.

## Stage 5: render the real objects

Before planning a single chart, inventory what the project physically holds: structures, coordinate files, images, maps, traces, photographs, screenshots, device layouts, the actual interface, the actual graph. A report about molecules with no picture of a molecule, or about a system with no picture of the system, has failed whatever the charts look like. This is usually the highest-value figure in the document and the one most often skipped, because charts are easier to produce from numbers already in hand.

Verify what is installed before planning figures around it. Routing, in order of preference:

- **2D chemical structure, substructure highlighted.** RDKit, `rdMolDraw2D.MolDraw2DCairo`, with `highlightAtoms` and `highlightBonds` from a SMARTS match. Reliable and pip-installable. Use `MolDraw2DSVG` when vector output is wanted.
- **3D structure, cartoon or surface with selected residues coloured.** PyMOL headless (`pymol -cq script.pml`) when present; it is not on PyPI, so check first and do not plan around it unattested. Otherwise py3Dmol written to HTML and screenshotted through a headless browser at device scale factor 3, noting that py3Dmol pulls 3Dmol.js from a CDN and so needs network. Otherwise biotite, which draws ribbon and contact plots through matplotlib with no browser.
- **Pipelines, topologies, state machines.** TikZ when the document is LaTeX, because it inherits the document's fonts and scales without resampling. Graphviz or D2 when the graph is large enough that manual placement is not worth it. Mermaid only for drafts; its renderer version varies and its output is not typographically consistent with a typeset document.
- **Everything else.** matplotlib, restrained, one idea per panel. If a `dataviz` skill is available, read it before choosing colours or chart forms rather than duplicating that judgement here.

Render raster output at 300 dpi or better, white or transparent background, cropped to content. Prefer vector output, PDF or SVG, for anything drawn from code; keep raster for 3D renders and photographs. Never upsample: it changes the pixel count, not the information.

If the project genuinely holds no physical object, the real objects are the artefacts: the actual interface, a real log excerpt typeset as evidence, the true shape of the data, the actual graph structure. A schematic drawn from the real topology beats a stylised one drawn from memory of it.

## Stage 6: figure craft

The compiler does not warn about a label sitting on an arrow, a label crossing a shape boundary, or two arrows crossing. These have to be caught when drawing or in review. Computing positions up front is cheap; repairing them afterwards is not.

### Authoring rules

1. **Every boxed, text-bearing node declares its size.** Implicit sizing lets the label grow past the box edge silently. Give `minimum width` and `minimum height` for boxes whose size should not depend on the text, or `text width` with `align` for boxes whose height grows with it. Any multi-line content needs an explicit text width.
2. **Three or more nodes gets a coordinate map.** A comment block above the figure source listing each named coordinate and a one-line statement of intent. It is the reader's legend, and it forces absolute placement instead of relative drift.
3. **Never scale coordinates without scaling nodes.** Shrinking coordinates alone shrinks the gaps but not the text, which manufactures exactly the collisions these rules exist to prevent. Scale both together.
4. **Every edge label carries a direction.** A bare label sits on the line and collides while compiling cleanly. Horizontal edges take above or below, vertical edges take left or right, diagonals take the side with more whitespace, curves take the outside of the bend. Stagger parallel edges by position along the line.
5. **One figure, one idea.** A sequence or a before-and-after is two figures or two panels, not one figure carrying overlays and conditionals. This also keeps each figure small enough that the checks below stay tractable.

### Collision checks, in order

Run all of them. Later checks catch what earlier ones miss.

**Consistency across figures.** When the same element appears in more than one figure, its colour, position, spacing and font must match. A deliberate change, such as a highlight marking the step under discussion, should be the only difference. Readers learn a diagram once and then expect it to hold still.

**Curves.** For a curved connector, the maximum depth of the curve is half the chord length times the tangent of half the bend angle. Any label within that depth plus a 5 mm margin, on the bend side, must move. Then check whether any other connector crosses the curve, and if so flip the bend direction or route around.

**Gaps between elements.** Available gap is the centre-to-centre distance minus half of each element's width. Usable space is that gap minus 6 mm of padding. Estimate label width from character count at roughly 0.10 cm per character at script size, 0.12 at footnote size, 0.15 at small, 0.18 at normal, plus ten per cent for bold and fifteen for monospace. If the label is wider than the usable space, the collision is certain; move it outside or shorten it.

**Boundaries.** A label must clear the drawn shape it annotates by at least 0.2 units. Labels near the same vertical position get staggered.

**Axes and data.** Axes extend beyond the plotted data, not far beyond it. Bars and filled areas encode length from a baseline, so show zero or make a non-zero reference explicit. Points and lines encode position, so a non-zero limit can be valid, but show enough context and disclose breaks. Panels meant for direct comparison share limits, or the difference is made unmistakable.

**Semantics held constant.** Pick a convention and keep it for the whole document: solid for observed and realised, hollow or dashed for counterfactual and predicted; one colour per meaning, not per series. Colour must survive greyscale and colour blindness, so pair it with a shape, a fill pattern, or a word.

### Status colour coding

Status colours are useful and are usually misused. Define the scheme once, in one place, with the criterion for each level stated rather than implied. Attach a status to a thing that can have one, which is a component or a deliverable, never to a paragraph. Pair every colour with a word, because the document will be printed in greyscale by somebody. Four levels is the most a reader will hold; more than that and the scheme becomes decoration.

## Stage 7: numbers

A number earns a place in the running text when the reader can feel it without first being taught a scale. Everything else goes in a table, an appendix, or nowhere.

**Give the comparison, not the magnitude.** A value stated against what is typical, what the alternative manages, or what the requirement is, carries meaning on first reading. A bare quantity does not, and a bare quantity in a large display font at the top of the document carries less than nothing, because it occupies the position of a conclusion.

**Internal counts are not results.** How many items were processed, how many tests a suite holds, how long a job took: these measure the work rather than the finding. They go in an appendix if they go anywhere, and never in a headline strip at the top of the document.

**Precision is a claim.** Three decimals assert that the third decimal means something. Round the uncertainty first, then the value to the same decimal place. Where the spread between repeats is larger than the difference being discussed, report the spread and refuse the difference.

**Say what the interval is.** Standard deviation, standard error, percentile interval, confidence interval, posterior interval: name it, with its level, and state the sample size and the unit of replication. An unlabelled plus-minus is not a measurement. Do not add error bars mechanically: show uncertainty when an estimate is displayed, and show spread when the distribution is the question.

**A number carried over from earlier context is not evidence because it was available.** Re-derive it, or say where it came from and that it was not re-derived.

**Sanity-check the magnitude.** A result can be internally consistent and still impossible. Compare it against a known scale before it reaches the page.

## Stage 8: prose

Write in paragraphs. Bullets are for genuinely parallel items with no argument between them, which in a report is rare, because the connective tissue between points is usually the content.

Use British spelling.

**Openings.** Open the document with its subject, its finding or its decision. Cut preambles that announce the document, repeat its title, or describe the layout of what follows. Cut section lead-ins that announce the section, say where the details were put, or state the source basis; a source is cited at the claim it supports.

**Headings** are specific noun phrases naming their subject. Not verdicts, not aphorisms, not full sentences, not instructions to the reader.

**Cut any sentence that survives being deleted.** When the document runs long, cut in this order: orientation about what a section will do, repetition of what an earlier section established, narration of process, and inventories. Keep mechanisms, measurements, figures and worked examples.

**Hedges are load-bearing or absent.** Pick the one you mean. Do not scatter qualifiers; a condition that limits a claim belongs beside that claim, and undecided questions gather in one place, phrased as questions.

**Tables** hold values, identifiers and short phrases. Extended reasoning goes beside the table, not inside a cell.

Avoid, because they are the signature of generated text: em-dashes and the middle dot, anywhere, including headings, captions and figure labels; antithesis and balanced two-beat sentences, including the "not X, but Y" frame and any sentence whose halves mirror each other; invented analogies and metaphors, where saying what the thing is always beats comparing it to something else; parenthetical asides in prose, headings and cells, which should be split into a sentence or cut; a sentence whose only job is to announce the next sentence; and the stock lexicon, which includes delve, leverage, foster, cutting-edge, robust, seamless, it is important to note, and whatever has replaced them since.

### Writing history without writing a changelog

When the report has to cover how the project got here, write the sequence of beliefs, not the sequence of runs. What was believed, what broke it, what replaced it. Configurations, parameter values and run identifiers belong in an appendix table where somebody auditing can find them, and nowhere else.

A path that produced nothing gets one line, so that nobody spends a second night on it. A path that produced a negative result gets a sentence saying what was tested, what was found, and what it rules out, which is worth more than it looks: it is the difference between an abandoned idea and a measured negative. Print what goes against the argument with the same prominence as what supports it, and when an earlier reported claim turns out to be wrong, the correction leads rather than being folded in quietly.

## Stage 9: production

Use LaTeX, not HTML printed through a browser. A browser has no float placement, no widow and orphan control, no keep-with-next, and no repeated table headers. Printing a web page gives footers that collide with body text, tables separated from their headings, and figures stranded pages from the text that cites them. These are structural, not careless, and they cannot be fixed by adjusting the CSS.

A workable base: `scrartcl` or `article`, with `microtype` for spacing, `booktabs` for tables with no vertical rules, `graphicx`, `siunitx` for units and aligned numeric columns, `caption` for caption styling, and `hyperref` with `hidelinks`. Set figures as floats with `[htbp]` and let LaTeX place them; fighting the float algorithm with `[H]` everywhere is what produces the stranding it was meant to prevent. Captions go below figures and above tables. Long tables use `longtable` so the header repeats.

Build with `latexmk -xelatex`, which runs enough passes for cross-references and the contents to resolve. Never trust a page number from a single pass.

Writing in markdown and converting through pandoc is acceptable for the body when the document has little mathematics, using `--citeproc` for references and a template for the page furniture. It is not acceptable to hand pandoc a document whose figures are markdown image links to screenshots of HTML.

**Build long documents in stages.** Outline with every section present and empty, then fill section by section, compiling as you go. A single-pass attempt at a thirty-page document produces a thin middle, because the budget runs out in the order the sections were written.

## Stage 10: verification

Open the built PDF and look at every page as an image. Do not judge the document from its source. Most of the defects that embarrass a report are invisible in the markup and obvious in the render.

Check: no banned characters anywhere, captions and figure text included; no text colliding with headers, footers or figures; no table split across a page without its header; every figure within a page of the text citing it; contents page numbers matching the real pages; no figure still present that fails the one-sentence test; at least one render of a real object; every figure cited in the body; consistent treatment of the same element across figures.

```bash
pdftotext -layout report.pdf - | python3 -c "
import sys
t=sys.stdin.read()
for ch,name in [('—','em-dash'),('·','middot')]:
    n=t.count(ch); print(('FAIL ' if n else 'ok   ')+name, n)
"
pdfimages -list report.pdf | tail -n +3 | wc -l   # embedded images; zero on a figure-led report is a failure
```

**Verify the claims independently.** Extract every factual assertion from the draft: citations, numbers, named entities, existence claims, negative claims of the form that nothing prior does this. For each, write one specific question whose answer confirms or refutes it from the source alone, then answer those questions in a context that does not contain the draft. If subagents are available, this means a separate agent that has never seen the draft; a conversational fork inherits the draft and will confirm it. Opinions, suggestions and definitions introduced in the document itself are skipped.

**Reader-test it.** Predict five to ten questions a real reader would arrive with. Give the document, and only the document, to a fresh agent and ask those questions. Where the fresh reader gets it wrong, the document is wrong, not the reader. Then ask the same fresh reader for ambiguities, contradictions and places where knowledge is assumed. This catches the blind spot that nobody who wrote the thing can see, which is the knowledge that was in the conversation rather than on the page.

## On sounding written rather than generated

Surface tells are worth removing and are not sufficient. A neural detector responds to token-level statistics that survive any rewriting the model performs, so asking a model to make its own output sound human produces text that is differently generated, not less. Anything stronger than clean readable prose requires a person to write the sentences.

The practical consequence for a report: identify the load-bearing paragraphs, which are the opening, the statement of what was found, and the interpretation of the results, and flag them for the author to write in their own words. Those are where a reader decides whether to trust the document, and they are the cheapest to write personally, because the author already knows what they mean. The rest, which is mechanism, method, tables and provenance, is fine drafted.

Do not estimate a detector score. If provenance matters, the author runs a real detector and iterates against the measurement.

## Working with the user

Show the spine, the length allocation and the figure plan in the chat, in about twenty lines, before writing the document. That is the only checkpoint. If no answer comes, take the most reasonable reading, say which reading was taken, and carry on to the finished PDF.

When the deadline is short, cut scope rather than quality: fewer spine links, fully explained and properly illustrated, beats every link present and none of them landing. State what was dropped.

## Provenance

Figure craft and the collision checks are adapted from Scott Cunningham's TikZ rules in MixtapeTools, via the `claude-code-my-workflow` rule set. Reader testing and the section-by-section build are adapted from Anthropic's `doc-coauthoring`. Independent claim verification follows Dhuliawala et al. 2023, Chain-of-Verification. The figure-integrity and uncertainty-reporting rules draw on K-Dense's `scientific-visualization` and `uncertainty-and-units`. The opening, heading and status-language rules draw on the `gigio-skills` writing profile.