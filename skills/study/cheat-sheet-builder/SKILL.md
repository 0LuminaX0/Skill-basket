---
name: "cheat-sheet-builder"
description: "Build a printable, exam-focused two-sided A4 cheat sheet (LaTeX to PDF) from course materials: exercises, solutions, past exams, slides, notes, recordings."
---

# Cheat sheet builder

The output is one A4 sheet printed on both sides: exactly two full pages, black and white, three columns, built in LaTeX and delivered as PDF plus `.tex`. It is a working tool for the exam room. The student glances at it under time pressure, finds the section, sees the procedure, and executes it. Every rule below serves that.

The sheet is never finished on the first build. It is revised every time the student practises and slips, so the skill covers the first build and the revision loop.

## 1. Intake (ask once, remember the answers)

Before building, establish these, from the conversation or with one AskUserQuestion round. Never ask again for something the user already stated; asking twice about the page limit irritated the user.

1. **Allowance**: pages and sides (default: 1 sheet, 2 sides, A4), handwritten or printed, font limits.
2. **Exam format** the user knows: number of questions, points, question types, what the lecturer announced (scope, excluded topics, "programs like last year", "no X this year").
3. **Materials**: this year's exercise sheets and solutions, homeworks, lecture slides and notes, past exams and solutions, recordings or transcripts, forum answers from staff.
4. **Priority order**: default is this year's exercises and lectures first, then last year's exam, then older exams in reverse date order. Newer material reflects what was taught. Older exams may cover dropped topics or use a different definition.

## 2. Gathering

- Read everything relevant in full. For a repository: clone it (`git clone --depth 1`; web UIs often fail through fetch), list all files, run `pdftotext` on every PDF, and grep for each topic's key terms.
- Build a **topic inventory**: one row per topic, columns for (a) which exercise sheets have it, (b) which past exams have it and for how many points, (c) lecture time or slides spent on it, (d) explicit staff signals ("will be on the exam", "not this year"), (e) the student's observed weakness.
- Build a **question-type map across past exams**: for each exam, list question number, topic, points and the exact task verbs (draw, compute, prove, give, write the equations). Recurring types are near-certain to recur.
- Recordings: use transcripts if provided; extract emphasis cues and worked examples the lecturer did on the board.
- **Verify official solutions** before trusting them. Recompute numerical answers and fixpoints with a short script; brute-force small cases; check the logic line by line. Past solutions in practice contained typos, wrong lines in proofs, incomplete diagrams and missing halves of arguments. Never copy an error onto the sheet; when unsure which convention applies, ask or follow the newest source and staff rulings.

## 3. Deciding what goes on

Score each topic by: appears in this year's exercises (high), appeared in the last exam (high), appeared in several exams (high), staff said it is in scope (required), staff excluded it (remove entirely, do not shrink it to a line), lecture-only with no exercise (medium: definitions plus one generic procedure), student struggled with it (raise priority and add warnings).

When a topic has no worked example in the materials, predict the most probable exam task from the task verbs used elsewhere in the course, and write the procedure for that task.

Include, in this order of value:
1. **Procedures for every artifact the exam asks the student to produce.** If a question says "draw X", "write the formula for each Y", "compute Z", the sheet has a numbered recipe for X, Y and Z, even when it looks trivial. Steps that seemed obvious (building edge formulas, writing one equation per node, choosing rule order in a proof, reading the final answer off a case table) were exactly where the student got stuck.
2. **Lookup tables**: rule tables, translation tables, clause templates, normalisation rules, "what each claim requires" (proof obligations per exam verb).
3. **Definitions and key theorems**, each in one line with the exact formula.
4. **One small generic worked example per procedure**, self-contained (the input is stated on the sheet), ideally one running example threaded through several sections (program, then graph, then formulas, then equations, then iteration table).
5. **Warnings** at the precise step where the student slipped (section 6).

Leave out:
- "Tips and tricks", "exam strategy" and "my recurring slips" sections. Warnings live inside the procedure step they belong to.
- Results of a specific past exam question whose program, predicates or data are not on the sheet (a table of final values for "2025 Q7" is useless in the room).
- Topics staff excluded, tools the course did not teach, duplicated content (point to the other section instead).
- Long derivations; give the result and the one-line reason.

## 4. Structure and layout

- **Sections**, numbered, each opened by a solid black header bar with white bold text (`\SEC`), followed by one italic line (`\about`) saying what the topic is and what the exam asks about it ("Exam: draw X, compute Y").
- **Numbered, underlined subsections** (`\SUB`, e.g. 4.1, 4.2) so the student can glance at a section and see its parts.
- **Procedures as numbered lists**, each step opening with a **bold step name** ("**Isolate y.**", "**Rename.**") so the needed step is findable at a glance.
- **Lookups as two-column tables** (case, then formula), using the `L{width}` ragged column type.
- **Bullets for parallel facts.** Never collapse a list into a run-on sentence to save space; the student found that unreadable. Keep the structure and cut words instead.
- **Bold sparingly**: key terms, the one fact per block that must not be missed. Italic for the section intro line and for emphasis inside a sentence.
- **Warnings**: a boxed exclamation mark `\fbox{\textbf{!}}` followed by the short instruction, placed inside the step.
- **Diagrams** in TikZ when the exam asks for a drawing (graphs, lattices, trees): small, labelled, arrows shown.
- **Code** in the `\cd` macro (small typewriter) only when the exam asks for code or proof-step syntax.
- **Section order** follows the course order or the exam's question order; the final section is the proof-obligation table ("what each claim requires").

## 5. Typography and print rules (fixed)

- A4, margins 4 mm, three columns with a thin rule, `lmodern`, body **8.0 pt** on 9.15 pt leading, ragged right. **Do not go below 8 pt**: 7.7 pt was too small to read. Small tables or code may be 7.4 to 7.6 pt.
- **Black and white only.** No grey text, no grey fills, no colour: greys print badly. Emphasis is bold, italic, underline, boxes or the black header bar with white text.
- **Exactly two full pages.** No third page and no half-empty second page. If short, add the next most probable material (section 3) or raise the font slightly; if long, cut words, merge duplicates, point to other sections, and drop the lowest-scored items, in that order. Shrinking the font is the last resort and never below 8 pt.
- No em-dashes; British or the user's spelling.

## 6. The revision loop (after every practice attempt)

The sheet's value comes from what the student actually gets wrong. After the student solves an exercise, a mock or a past exam:

1. Mark it: per question, what is right, what is wrong, a rough score, and which steps were copied from the solution (re-explain those).
2. For each slip, find the procedure step it belongs to and add or sharpen a `\fbox{\textbf{!}}` warning there, in the student's terms. Typical slip patterns worth a warning:
   - a step dropped at the **end** (an outer negation lost, the final answer copied from the wrong column of a case table, a value missed when transcribing);
   - an item dropped during **substitution** (one atom or term not rewritten);
   - the **wrong case** of a case split chosen ("no lower bound" used when one exists);
   - a **preprocessing step** skipped (Skolemise, normalise, negate the goal);
   - a **notation** confusion that costs marks (`:=` vs `=`, missing arrowheads, wrong variable names);
   - a rule applied in the **wrong order** (fresh-variable rules before the others).
3. If the student could not start a task at all ("no idea of the steps"), the sheet lacks a recipe: add a numbered recipe plus a small example for it.
4. Fold in staff rulings (forum answers, announcements): fix conflicting conventions, remove excluded topics, add scope lines to the relevant `\about`.
5. Add only to the existing structure; do not rewrite or reorder sections the student already knows. Keep the student's emphases intact when trimming.
6. Rebuild, check, deliver (section 7).

Offer practice between revisions: generate fresh exercises at the level of the most recent exam on the topics where the student slipped (vary the numbers and shapes, keep the task verbs), verify the answers by script before giving them, and mark the student's attempts. Tutoring itself follows the guided-exercises skill if present.

## 7. Build and check

```bash
pdflatex -interaction=nonstopmode cheatsheet.tex
pdfinfo cheatsheet.pdf | grep Pages        # must be 2
grep -c Overfull cheatsheet.log            # aim for 0
pdftotext -f 3 cheatsheet.pdf - | wc -l    # anything spilled to page 3?
pdftoppm -r 100 -png cheatsheet.pdf pg     # then look at both pages
```

- Look at both rendered pages: headers not orphaned at a column bottom, tables not overflowing, page 2 filled to the last column.
- `multicols*` drops content silently and `\columnbreak` can truncate; use plain `multicols` and `needspace`.
- Unicode symbols in `\cd` blocks need math mode (`$\forall$`, `$\Gamma$`).
- Keep a numbered backup of the `.tex` before every revision.
- Deliver the PDF and the `.tex` with SendUserFile and say in a few bullets what changed and what was cut to make room.

## 8. Template

```latex
\documentclass[a4paper]{article}
\usepackage[margin=4mm]{geometry}
\usepackage{amsmath,amssymb,multicol,enumitem,xcolor,needspace,tikz,array}
\usepackage[T1]{fontenc}\usepackage{lmodern}
\pagestyle{empty}
\setlength{\parindent}{0pt}
\setlength{\columnsep}{2.6mm}
\setlength{\columnseprule}{0.2pt}
\setlist{nosep,leftmargin=3mm,labelsep=0.8mm}
\setlist[itemize]{label=\textbullet}
\setlist[enumerate]{label=\arabic*.}
% section bar: solid black, white bold text
\newcommand{\SEC}[1]{\par\needspace{5\baselineskip}\vspace{2pt}\noindent{\setlength{\fboxsep}{1.5pt}\colorbox{black}{\parbox{\dimexpr\linewidth-2\fboxsep}{\color{white}\textbf{#1}}}}\par\vspace{0.5pt}}
% one line: what this is and what the exam asks
\newcommand{\about}[1]{\noindent\textit{#1}\par\vspace{1pt}}
% numbered subsection
\newcommand{\SUB}[1]{\par\needspace{3\baselineskip}\vspace{1pt}\noindent\textbf{\underline{#1}}\par}
% small code block
\newcommand{\cd}[1]{\par{\fontsize{7.4}{8.4}\selectfont\ttfamily\raggedright #1\par}}
% warning marker
\newcommand{\warn}{\fbox{\textbf{!}}\,}
\newcolumntype{L}[1]{>{\raggedright\arraybackslash}p{#1}}
\begin{document}
\fontsize{8.0}{9.15}\selectfont\raggedright
\setlength{\abovedisplayskip}{1pt}\setlength{\belowdisplayskip}{1pt}
\begin{multicols}{3}

\SEC{1. TOPIC NAME}
\about{What it is in a few words. Exam: the task verbs, e.g. draw X, compute Y.}

\SUB{1.1 Procedure for X}
\begin{enumerate}
\item \textbf{Step name.} What to do. \warn The thing the student forgot.
\item \textbf{Step name.} What to do.
\end{enumerate}

\SUB{1.2 Lookup}
\begin{tabular}{@{}L{16mm}@{}L{48mm}@{}}
case A & formula for A\\
case B & formula for B
\end{tabular}

\SUB{1.3 Example}
Small self-contained input, then the result of each step.

% ... more sections; last one: what each claim requires
\SEC{N. WHAT EACH CLAIM REQUIRES}
\about{Fix arbitrary elements, then show the row.}
\begin{tabular}{@{}L{16mm}@{}L{48mm}@{}}
injective & $f(a_1)=f(a_2)\Rightarrow a_1=a_2$\\
``not X'' & one small concrete counterexample
\end{tabular}

\end{multicols}
\end{document}
```

## 9. Checklist before delivering

- [ ] Two full pages, nothing on page 3, no overfull boxes, font at least 8 pt.
- [ ] No grey or colour anywhere.
- [ ] Every exam task verb from recent exams has a recipe or table.
- [ ] Every recipe has a small self-contained example or a worked line.
- [ ] Every slip the student made appears as a warning inside its step.
- [ ] No excluded topics, no exam-specific results without their question, no tips sections.
- [ ] Lists are lists; bold is rare and on the right words.
- [ ] Facts and formulas checked against the materials and, where computable, by script.