---
name: "handover-ccode"
description: "Write a Claude Code context handover: a single chat message that lets a fresh coding session of the same model resume this work cold, with no prior conversation, carrying over live jobs and background tasks, repository and commit state, tool and environment specifics, and the ordered next commands. Use this when the user says they are about to swap, clear, compact or restart the session; when they ask for a handover, handoff, brief, \"catch the next session up\", or \"what would a new chat need to know\"; when a long working session ends with work still in flight; and when they ask what is running and what happens next. For agentic sessions that touched a codebase, a cluster, a build or any long-running process. NOT for a plain conversational chat with no repository, no running work and no tool state, which needs a different and much shorter handover. Produces chat text only and creates no files."
---

# Writing a Claude Code context handover

You are writing for **the next session of yourself**: same model, same tools,
same machine, zero conversation history. That reader is not a teammate catching
up. It is an agent that will **act** on what you write, within its first few
tool calls, and will do so confidently whether or not you were right.

**Scope.** This is for a session that touched something real: a repository, a
cluster, a build, a test suite, a background process. Those are what make a
coding handover different from a conversational one, and they are most of its
value: live job identifiers, uncommitted work, what a pending run would
overturn, which command to run next. **If the session had none of those** (a
plain discussion, a question answered, a document drafted in chat) then most of
the sections below are empty and forcing them produces padding. Say so in a
line and write the short version: what was concluded, what is unresolved, what
the user decided.

Three sentences carry the whole thing:

> **It goes in the chat. It creates no files.**
>
> **Anything the next session would have to re-derive, re-measure or
> re-discover by accident belongs in it.**
>
> **Anything it would break by default belongs in it first.**

Everything below is downstream of those.

## Output contract

- **Chat text, one message, markdown.** Never write it to a file. Never offer
  to. The user asking for a handover is asking *not* to accumulate another
  document, and a handover saved to disk is stale within the hour.
- **Open with one line naming the audience**, so the user can correct you:
  `Written for: the next session of this same model, starting cold with no
  prior context.` Put that in the message, never inside a heading.
- **Long is correct here.** This is the one artefact where completeness beats
  brevity, because the cost of an omission is the next session redoing work or
  breaking a rule. But long is not the same as padded: every line must be
  something the next session would otherwise have to find out. Cut prose about
  what you *intend*; keep numbers, names, paths and refusals.
- **Do not end by asking whether it is good.** Hand it over and stop.

## Phase 1: gather, do not remember

**A handover written from memory is worse than none**, because it states stale
job states and half-remembered numbers in the same confident voice as the real
ones, and the next session cannot tell which is which.

Before writing a word, actually check:

- **Live work.** Query the real state of every job, background task, monitor,
  server and long-running process you started. Exact names and identifiers,
  current status, and where output lands. Not "should be done by now". A
  background task id or a job name you did not write down is a result the next
  session cannot collect.
- **Repository state.** Uncommitted changes and untracked files, per repo. What
  is committed but unpushed. Which of those are *yours* and which the user left
  deliberately.
- **Verification state.** Run the test suite or the check the project uses, and
  quote its real output. If you changed documented numbers, this is also how
  you find out you broke an assertion.
- **The project's own rules.** Re-read `CLAUDE.md`, `AGENTS.md`,
  `CONTRIBUTING`, the root `README`, and any memory or preferences file. These
  are what the next session breaks first.
- **Files you staged but did not finish.** A created directory with no write-up
  in it, a written-but-unbuilt definition, a tool with no test pinning it.

If a check is slow, start it and write the rest while it runs. If it cannot be
run, **say the state is unverified** rather than asserting it.

## Phase 2: the sections, and why each exists

Use these as the spine. Drop one only if the work genuinely has nothing under
it, and never pad one to look complete.

**1. What this project is.** The goal in two or three sentences, the
deliverable, and **what success is judged on**, which is usually not what a
fresh session would assume. Include the user's own strategic framing in their
terms if they have stated one, because it governs choices that otherwise look
arbitrary.

**2. Layout and the hard rules.** The directory map with one line each, marking
anything read-only, upstream, reference-only or private. Then the constraints,
led by the ones a default-behaving agent violates immediately: formatting
prohibitions, commit and attribution rules, who pushes, append-only files,
what is owner-gated, and **anything the user has told you not to ask about
again**. Say *why* for each, in a clause. A rule with no reason gets
rationalised away.

**3. Established facts, marked "do not re-derive".** Measured values with their
source: a citation, or the script that computed them. This section is what
stops the next session spending an hour recomputing something settled. Every
number carries its source or is explicitly marked unmeasured.

**4. The finding chain.** The actual intellectual thread, in order, including
**what was promoted and then withdrawn, and why.** This is the single highest
value section and the one most often omitted. A fresh session that does not
know a conclusion was retracted will re-promote it, cite it, and build on it.
State what survived the retraction and what did not.

**5. What changed this session.** Grouped by the question it answered, not by
file. For each: what was run, what it measured, what it closed, and
**explicitly what it did not measure**. If you corrected your own earlier
error, record the correction *and the lesson*, phrased as something actionable
rather than "be more careful".

**6. Decisions taken, with who took them.** Quote the user's own words where
they decided something. A decision paraphrased loses the scope that made it
safe, and the next session widens it.

**7. What is running right now.** Exact names and identifiers, where output
lands, what is watching it, and how long it has been going. Without the
identifier the next session cannot read the result; without the output path it
cannot find it.

**8. What the pending results would prove or disprove.** The section the user
will ask for by name and the reason a handover beats a summary. For each
in-flight item:
  - its **pre-registered prediction**, if one exists, and where it is written;
  - the **outcome bands**: what each possible result means;
  - **which outcome would falsify** a claim the project currently relies on;
  - **what it cannot tell us**, stated as a prohibition rather than a caveat,
    because a caveat gets softened and a prohibition gets obeyed.

  If something in flight could invalidate a headline finding, say so plainly
  here. That is the most useful sentence in the document.

**9. Next steps, in order.** Numbered, each with enough detail to start: the
path, the command shape, the known first obstacle. Order them by what unblocks
the most. Mark anything that needs the user's decision before it can proceed.

**10. Repository state.** Per repo: commits made, what is uncommitted and whose
it is, what is unpushed, what is staged but unfinished. Include the
verification result with its real numbers.

**11. Traps already paid for.** Failure modes this work has already hit, with
the symptom as well as the cause, because the next session meets the symptom
first. Platform quirks, silent failures, tools that exit 0 having done nothing,
commands that look like a capacity problem and are not. **This is pure saved
time and it is the second most valuable section.** Include the environment
specifics too: what is installed, what is missing, which tool versions.

**12. Open questions still blocking.** With their status, and marking the ones
that are waiting on someone else rather than on work.

**Close with the two or three files worth reading first**, and say what each
holds. The handover should be sufficient on its own, and still point at where
the detail lives.

## The parts that are specific to a coding session

These are the ones a conversational handover has no equivalent of, and they are
the reason this skill exists. Get them wrong and the next session either loses
work or repeats it.

- **Identifiers are load-bearing.** A job name, a background task id, an output
  path, a commit hash, a branch. Write them literally. "The scoring job" is not
  addressable; `dlai-d1rcoll` is.
- **Whose uncommitted work is it.** Separate your own unfinished edits from
  changes the user left in the tree deliberately. The next session will
  otherwise commit theirs or revert yours.
- **Unpushed is not shared.** If the user pushes themselves, say that, and say
  nothing has been pushed. An agent that assumes otherwise will push.
- **Environment specifics.** Installed versions, what is missing, which
  interpreter, which shell, where credentials and config live and that they
  must not be printed. These are discovered painfully and forgotten instantly.
- **Commands that worked.** The exact shape, including the flag that was not
  obvious and the wrapper that was required. Also the ones that silently did
  nothing.
- **Staged but unfinished.** A directory created without its write-up, a
  definition written but never built, a tool added without a test pinning it.
  These look finished in a file listing and are not.

## What makes one good rather than merely complete

**Prohibitions beat caveats.** "Gate 4's verdicts from this run are recorded
and may not be read" survives into the next session's behaviour. "Note that
gate 4 may be affected" does not.

**Name the falsifier.** For every claim the project leans on, the next session
should know what result would kill it. A handover that only lists what is true
teaches confidence; one that lists what would overturn it teaches judgement.

**Keep every hedge exactly as it is.** Inferred stays inferred, unconfirmed
stays unconfirmed, borrowed stays borrowed. A handover is where hedges die,
because compression tempts you to state the conclusion without its
qualification. If a number is an upper bound, say so and say which direction
more work moves it.

**Record the shape of your own mistakes.** Not as contrition, as data. The
specific generalisation that was wrong, the check that would have caught it.
The next session is you, and it will reach for the same shortcut.

**Distinguish three things that look alike:** we measured no effect; we could
not run the test; we have not looked. Collapsing these puts a false fact into
the record that is very hard to dislodge, and an unverified absence gets cited
as a finding.

**Say what is uncommitted and whose it is.** Otherwise the next session commits
the user's in-progress work, or redoes work already on disk.

**Precision no finer than the measurement's scatter.** If repeated runs of the
same thing differ by more than the differences being discussed, the extra
digits are noise and arguing over them looks rigorous while wasting time.

## Anti-patterns

- **Writing it to a file.** The whole point is that it is not another document.
- **A chronology of the conversation.** The next session does not need to know
  what order you did things in. It needs the state and the reasons.
- **Narrating intentions.** "I was about to look into X" is only useful as a
  numbered next step with a path and a first obstacle.
- **Stating job states from memory.** Check them.
- **Dropping the withdrawn findings** because they are no longer true. Those
  are exactly what gets re-derived.
- **Compressing the traps section** because it reads as trivia. It is the
  cheapest value in the document.
- **Summarising the rules as "follow CLAUDE.md".** Name the ones that get
  broken, with their reason.
- **Softening a prohibition into advice** to make the handover read more
  smoothly.
- **Padding a section to match its siblings.** If there is no live work, say
  "nothing is running" in one line.

## The test before you send it

Read it as the next session would, with nothing else:

1. Could I take the next action **without asking the user anything** that is
   already settled?
2. Would I **break a stated rule** in my first few tool calls?
3. Is there a number here I would **act on and could not source**?
4. Could I tell a **measured fact from an inferred one** from a withdrawn one?
5. If the in-flight work came back badly, would I **know what it overturns**?
6. Would I **re-derive** something already established?
7. Could I find every artefact mentioned: **exact paths and identifiers**?

If any answer is no, that is the gap to fill before sending.