<div align="center">

<img src="assets/basket.svg" alt="Skill Basket logo: a woven basket holding three skill cards" width="160">

# Skill Basket

**A personal collection of hand-written Agent Skills for Claude: tested on real work, kept small, and ready to drop into Claude Code or claude.ai.**

[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-SKILL.md-D97757?style=flat-square)](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview)
[![Skills](https://img.shields.io/badge/skills-7-788C5D?style=flat-square)](#-the-skills)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-ready-1F1E1D?style=flat-square)](#claude-code)
[![claude.ai](https://img.shields.io/badge/claude.ai-uploadable-6A9BCC?style=flat-square)](#claudeai-and-claude-desktop)
[![Python](https://img.shields.io/badge/python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)](tools/basket.py)
[![Last commit](https://img.shields.io/github/last-commit/0LuminaX0/Skill-basket?style=flat-square)](https://github.com/0LuminaX0/Skill-basket/commits/main)

[The skills](#-the-skills) ·
[Install](#-install) ·
[Repository layout](#-repository-layout) ·
[Add a skill](#-add-a-skill) ·
[Credits](#-credits)

</div>

---

## About

Each skill in this basket started as a correction: something Claude got wrong on a real task, turned into a written procedure so it does not happen again. They carry their own checklists, the failure modes they were written against, and, where needed, the scripts that do the mechanical work.

A skill is a folder with a `SKILL.md` file. Its frontmatter `description` tells Claude when to load it; the body tells Claude how to do the job. Claude reads only the descriptions up front and loads the full skill when a task matches, so a basket of skills costs almost nothing until one is needed.

## 🧺 The skills

### Documents and reports

| Skill | What it does | Output | Needs |
|---|---|---|---|
| [**research-report**](skills/documents/research-report/SKILL.md) | Turns working notes, run logs and scattered markdown into a report somebody reads end to end. Builds the argument first, then the figure plan, then the prose, and verifies claims with a fresh reader. | PDF (LaTeX) | `latexmk`, XeLaTeX, Poppler; optional RDKit, PyMOL, Graphviz, matplotlib |

### Presentations

| Skill | What it does | Output | Needs |
|---|---|---|---|
| [**presentation-builder**](skills/presentations/presentation-builder/SKILL.md) | Builds or rebuilds a PowerPoint deck in a clean, photographic, low-text style that does not read as AI-made. Adapts to a template, an earlier deck or a `style.md`, then renders and fixes until clean. | `.pptx` | Python, `python-pptx`, Pillow, `lxml`; LibreOffice and Poppler for rendering |

### Study

| Skill | What it does | Output | Needs |
|---|---|---|---|
| [**guided-exercises**](skills/study/guided-exercises/SKILL.md) | Tutors you through a problem set one exercise at a time, Socratically: one question per turn, hints escalated one rung at a time, every error named, and the solution only on explicit request. Closes each exercise with a compact write-up for your notes. | Chat session | Nothing |
| [**guided-exercises-with-materials**](skills/study/guided-exercises-with-materials/SKILL.md) | Extends `guided-exercises`: before each exercise, writes lecture-style background notes from your own course material (repository, slides, books, links) or from the web, without solving the exercise. | Chat session | `guided-exercises`; optional `git`, Poppler |
| [**cheat-sheet-builder**](skills/study/cheat-sheet-builder/SKILL.md) | Builds an exam-room cheat sheet from course materials: one A4 sheet, two sides, three columns, black and white, then revises it after every practice attempt. | PDF + `.tex` | `pdflatex`, Poppler |

The three study skills work as a set: practise with `guided-exercises`, and feed every slip into the next revision of the cheat sheet.

### Writing

| Skill | What it does | Output | Needs |
|---|---|---|---|
| [**linkedin-post-writer**](skills/writing/linkedin-post-writer/SKILL.md) | Drafts and revises LinkedIn posts that read as written by a person: researches how the community talks about the event, strips AI tells such as tricolons and mirrored sentences, and gets tagging and hashtags right. | Post text | Web search, for the research step |

### Claude Code workflow

| Skill | What it does | Output | Needs |
|---|---|---|---|
| [**handover-ccode**](skills/claude-code/handover-ccode/SKILL.md) | Writes a context handover so a fresh Claude Code session can resume work cold: live jobs, repository state, what pending results would overturn, and the next commands in order. | Chat message | Nothing |

<!-- New category? Copy a block above: "### Category", then the table header and one row per skill. -->

## 📦 Install

### Claude Code

Clone the repository, then copy the skills you want into your user skills folder (`~/.claude/skills`, all projects) or a project's `.claude/skills` (that project only).

```bash
git clone https://github.com/0LuminaX0/Skill-basket.git
cd Skill-basket

python tools/basket.py install                         # every skill, into ~/.claude/skills
python tools/basket.py install research-report         # just one
python tools/basket.py install --dest ../my-app/.claude/skills   # into one project
```

Running `install` again updates the copies in place. Restart Claude Code, or start a new session, to pick up the change.

<details>
<summary>Without Python</summary>

```bash
cp -r skills/documents/research-report ~/.claude/skills/
```

On Windows PowerShell:

```powershell
Copy-Item -Recurse skills\documents\research-report "$env:USERPROFILE\.claude\skills\"
```

</details>

### claude.ai and Claude Desktop

Package the skills as `.skill` archives (zip files with the skill folder at the top level), then upload them under **Settings → Capabilities → Skills**.

```bash
python tools/basket.py package                 # writes dist/<name>.skill for every skill
python tools/basket.py package handover-ccode  # just one
```

### Check what is in the basket

```bash
python tools/basket.py list    # name, category and description
python tools/basket.py check   # frontmatter is valid, no emails, tokens or home paths leaked
```

## 🗂 Repository layout

```text
Skill-basket/
├── README.md
├── assets/
│   └── basket.svg                  logo
├── skills/
│   ├── claude-code/
│   │   └── handover-ccode/
│   │       └── SKILL.md
│   ├── documents/
│   │   └── research-report/
│   │       └── SKILL.md
│   ├── presentations/
│   │   └── presentation-builder/
│   │       ├── SKILL.md
│   │       ├── references/         design, diagram and writing rules, loaded on demand
│   │       ├── scripts/            deck_kit.py, extract_style.py, render.sh
│   │       └── examples/           a seven-slide reference build
│   ├── study/
│   │   ├── cheat-sheet-builder/
│   │   ├── guided-exercises/
│   │   └── guided-exercises-with-materials/
│   └── writing/
│       └── linkedin-post-writer/
├── tools/
│   └── basket.py                   list, check, package, install
└── dist/                           built .skill archives (git-ignored)
```

Skills are grouped by category folder. The category is for people browsing the repository; Claude only ever sees the skill folder itself, so moving a skill between categories changes nothing about how it behaves.

## ➕ Add a skill

1. Pick a category under `skills/`, or create one with a short lower-case name.
2. Create `skills/<category>/<skill-name>/SKILL.md`. The folder name and the `name` field must match.

   ```markdown
   ---
   name: skill-name
   description: What it produces, and the requests and situations that should trigger it.
   ---

   # Skill title

   The procedure, the rules, the failure modes it exists to prevent, and a final checklist.
   ```

3. Put long reference material in `references/`, runnable helpers in `scripts/`, and worked examples in `examples/`, and point to each from `SKILL.md` with when to read it.
4. Run `python tools/basket.py check`, then `install` it and try it on a real task.
5. Add a row to the matching table in [The skills](#-the-skills) and bump the skill count badge.

## 🙏 Credits

Written and maintained by [@0LuminaX0](https://github.com/0LuminaX0).

`research-report` adapts ideas from others, credited in full in its own [Provenance](skills/documents/research-report/SKILL.md#provenance) section: Scott Cunningham's TikZ rules in MixtapeTools (via `claude-code-my-workflow`), Anthropic's `doc-coauthoring`, Chain-of-Verification (Dhuliawala et al., 2023), K-Dense's `scientific-visualization` and `uncertainty-and-units`, and the `gigio-skills` writing profile.

## License

No licence has been chosen yet, so all rights are reserved by default. A `LICENSE` file will say otherwise once one is picked.
