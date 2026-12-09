---
name: "guided-exercises-with-materials"
description: "Guided exercise sessions that first build lecture-style background notes from the user's course materials (repo, slides, books, links) before tutoring each exercise."
---

# Guided exercises with materials

This skill extends the `guided-exercises` skill. Load that skill with the Skill tool first: its loop, Note format, correction rules and style rules all apply unchanged. This skill adds one thing on top: before an exercise (or a whole sheet) is tutored, the theory it rests on is pulled from the user's own course material and written up as compact lecture notes in the chat.

## 1. Start of a session: check for materials

Read the exercise sheet and any solutions file in full first (all pages).

Then check whether the user supplied any teaching material: lecture notes, slides, a course repository or folder, a textbook chapter, or links.

If no material was supplied, ask one question with AskUserQuestion (plain text if the tool is unavailable) offering exactly these three options, and wait for the answer:

1. **Add materials**: the user attaches or links lecture notes, books or a repo in the next message.
2. **Plain guided exercises**: skip the notes and run the basic `guided-exercises` loop only.
3. **Search the web**: gather the background yourself from public sources (course pages, lecture notes, standard references), then write the notes from those.

If material was supplied, skip the question and go straight to section 2.

## 2. Gathering the material

- Read everything relevant, not just the first pages. For a repository or folder, list all files, then search them for the exercise's key terms (pdftotext + grep works well) and read the matching lectures in full.
- GitLab and similar web UIs often fail through WebFetch (JavaScript placeholder, robots block on the API). A plain `git clone --depth 1` of the repo usually works; try it before giving up. Keep the clone for later sheets in the same session.
- Note which lecture files each part of the notes comes from; cite them in a short Sources line at the end.

## 3. Writing the lecture notes

Write the notes in the chat (not as a file or artifact) right before the exercise they serve, or for the whole sheet at once when the sheet is about one topic. The user explicitly found a first short version too thin, so make them complete:

- Open with one line naming the lectures used and how the exercise relates to them.
- Numbered sections, from first principles to what the exercise needs: definitions, every rule or theorem with its intuition and (where short) its derivation or proof sketch from the lecture, the lecture's own worked examples written out step by step, common pitfalls.
- A **proof or method toolkit** section: the concrete moves that exercises of this kind use (e.g. specialise a universal statement, antisymmetry for equality, one-point rule, frame conditions, counterexample as a pair).
- A closing **checklist mapping each exercise part to the sections** it needs.
- Use only the lecture's examples or your own small ones, never the exercise's own objects. The notes must not solve the exercise or any of its steps; they give the background needed to attempt it.
- Define every symbol before use; LaTeX for all maths; British spelling; no em-dashes.

After the notes, quote the current exercise verbatim, give the notation table for it, and ask the first guided question, as `guided-exercises` prescribes.

## 4. Running the exercises (preferences learned with this user)

- Pace: the user often states the idea informally and wants it written up. When his idea is right, confirm briefly, fix the gaps, and write the Note following his route. When he says "skip" or asks for a part to be solved or written "as I would in the exam", do it in full immediately.
- Explain on request: when he says he does not understand the material for a step, produce lecture notes as in section 3 for that topic rather than a hint.
- Corrections: name every error, but keep the tone light and short; he asked not to be harsh about slips and terminology. Separate a correct idea from a wrong statement of it.
- Do not give away the next step inside a hint; he asked for hints that are less revealing.
- Exam-format templates are welcome when asked (e.g. a full resolution proof layout, an annotated Hoare proof), since the sheets are exam preparation.
- Verify the official solutions instead of trusting them. Check counterexamples numerically (a quick Python run) and say plainly when the official answer is wrong or has a typo, giving a correct replacement.
- Close every part with the transferable idea and a Note; at the end of a sheet, give the shared pattern, the link to the lectures, and the specific places where his write-ups were thin.