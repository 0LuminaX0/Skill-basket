<div align="center">

<img src="assets/basket.svg" alt="Skill Basket logo: a woven basket holding three skill cards" width="160">

# Skill Basket

**A personal collection of the skills and agents for Claude that have helped in real work: some written here, some gathered from others, all ready to drop into Claude Code or claude.ai.**

[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-SKILL.md-D97757?style=flat-square)](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview)
[![Skills](https://img.shields.io/badge/skills-15-788C5D?style=flat-square)](#-the-skills)
[![Agents](https://img.shields.io/badge/agents-15-B0AEA5?style=flat-square)](#-the-agents)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-ready-1F1E1D?style=flat-square)](#claude-code)
[![claude.ai](https://img.shields.io/badge/claude.ai-uploadable-6A9BCC?style=flat-square)](#claudeai-and-claude-desktop)
[![Python](https://img.shields.io/badge/python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)](tools/basket.py)
[![Last commit](https://img.shields.io/github/last-commit/0LuminaX0/Skill-basket?style=flat-square)](https://github.com/0LuminaX0/Skill-basket/commits/main)

[The skills](#-the-skills) ·
[The agents](#-the-agents) ·
[Install](#-install) ·
[Repository layout](#-repository-layout) ·
[Add a skill](#-add-a-skill) ·
[Credits](#-credits)

</div>

---

## About

This basket gathers what has proved useful in daily work with Claude, whoever wrote it. It holds two kinds of thing:

- **Written here.** Each of these skills started as a correction: something Claude got wrong on a real task, turned into a written procedure so it does not happen again. They carry their own checklists, the failure modes they were written against, and, where needed, the scripts that do the mechanical work.
- **Gathered from others.** Third-party skills and agents, copied without changes to their files. Each one links to its original in the tables below, and its author keeps the credit and the licence.

A skill is a folder with a `SKILL.md` file. Its frontmatter `description` tells Claude when to load it; the body tells Claude how to do the job. Claude reads only the descriptions up front and loads the full skill when a task matches, so a basket of skills costs almost nothing until one is needed.

## 🧺 The skills

Skills with a link in an **Original** column are third-party, from [Claude Code Templates](https://www.aitmpl.com/skills/). The rest were written here.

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

### Development

| Skill | What it does | Tags | Needs | Original |
|---|---|---|---|---|
| [**code-reviewer**](skills/development/code-reviewer/SKILL.md) | Reviews a pull request, branch, commit or uncommitted change: reads beyond the diff, checks every finding against the code, and reports a short list ranked by severity. | `code-review` `bugs` `security` | `git`; `gh` for pull requests | [website](https://www.aitmpl.com/component/skills/development/code-reviewer), [GitHub](https://github.com/davila7/claude-code-templates/tree/main/cli-tool/components/skills/development/code-reviewer) |
| [**clean-code**](skills/development/clean-code/SKILL.md) | Short coding standards: clear names, small functions, no over-engineering and no needless comments. | `code-style` `refactoring` | Nothing | [website](https://www.aitmpl.com/component/skills/development/clean-code), [GitHub](https://github.com/davila7/claude-code-templates/tree/main/cli-tool/components/skills/development/clean-code) |
| [**senior-qa**](skills/development/senior-qa/SKILL.md) | Checklists for test strategy, test automation and coverage in React, Next.js and Node.js projects. | `testing` `qa` `automation` | Nothing | [website](https://www.aitmpl.com/component/skills/development/senior-qa), [GitHub](https://github.com/davila7/claude-code-templates/tree/main/cli-tool/components/skills/development/senior-qa) |
| [**senior-computer-vision**](skills/development/senior-computer-vision/SKILL.md) | Checklists for vision systems: detection, segmentation, training and inference. | `computer-vision` `pytorch` `deployment` | Nothing | [website](https://www.aitmpl.com/component/skills/development/senior-computer-vision), [GitHub](https://github.com/davila7/claude-code-templates/tree/main/cli-tool/components/skills/development/senior-computer-vision) |
| [**senior-ml-engineer**](skills/development/senior-ml-engineer/SKILL.md) | Checklists for taking models to production: deployment, monitoring, RAG and LLM integration. | `ml` `mlops` `rag` | Nothing | [website](https://www.aitmpl.com/component/skills/development/senior-ml-engineer), [GitHub](https://github.com/davila7/claude-code-templates/tree/main/cli-tool/components/skills/development/senior-ml-engineer) |
| [**senior-prompt-engineer**](skills/development/senior-prompt-engineer/SKILL.md) | Checklists for prompt design, LLM evaluation and agent systems. | `prompts` `evaluation` `agents` | Nothing | [website](https://www.aitmpl.com/component/skills/development/senior-prompt-engineer), [GitHub](https://github.com/davila7/claude-code-templates/tree/main/cli-tool/components/skills/development/senior-prompt-engineer) |

The Python scripts inside the four `senior-*` skills are placeholders in the original too: they run and report success, but do no real work. Use those skills for their checklists.

### Productivity

| Skill | What it does | Tags | Needs | Original |
|---|---|---|---|---|
| [**file-organizer**](skills/productivity/file-organizer/SKILL.md) | Sorts messy folders, finds duplicates and suggests a clearer structure. | `files` `clean-up` `duplicates` | Nothing | [website](https://www.aitmpl.com/component/skills/productivity/file-organizer), [GitHub](https://github.com/davila7/claude-code-templates/tree/main/cli-tool/components/skills/productivity/file-organizer) |

### AI research

| Skill | What it does | Tags | Needs | Original |
|---|---|---|---|---|
| [**loki-mode**](skills/ai-research/loki-mode/SKILL.md) | Orchestrates many agents to take a product brief through to deployment without supervision. Starts when you say "Loki Mode". | `multi-agent` `autonomous` `orchestration` | Claude Code run with `--dangerously-skip-permissions` | [website](https://www.aitmpl.com/component/skills/ai-research/loki-mode), [GitHub](https://github.com/davila7/claude-code-templates/tree/main/cli-tool/components/skills/ai-research/loki-mode) |

> [!WARNING]
> `loki-mode` is designed to run with every permission check switched off and to deploy on its own. Read it before using it, and only run it in an isolated environment.

Only the instructions, references and licence of `loki-mode` are kept here. Its runner scripts, tests, examples and benchmarks (about 10 MB) are in the original.

<!-- New category? Copy a block above: "### Category", then the table header and one row per skill. Third-party skills use the header with Tags and Original. -->

## 🤖 The agents

Subagents for Claude Code: each one is a single Markdown file holding a role, its tools and its instructions, which Claude can hand a task to in a separate context. All of them are third-party: unmodified copies from [Claude Code Templates](https://www.aitmpl.com/agents/) ([source repository](https://github.com/davila7/claude-code-templates)), kept in one place so the set in active use is easy to install and maintain. Go to the original for the latest version.

### Testing and quality

| Agent | What it does | Tags | Original |
|---|---|---|---|
| [**qa-expert**](agents/development-tools/qa-expert.md) | Plans test strategy across the development cycle, finds coverage gaps and defines quality metrics. | `testing` `qa` `strategy` | [website](https://www.aitmpl.com/component/agents/development-tools/qa-expert), [GitHub](https://github.com/davila7/claude-code-templates/blob/main/cli-tool/components/agents/development-tools/qa-expert.md) |
| [**test-automator**](agents/development-tools/test-automator.md) | Builds automated test frameworks, writes test scripts and wires them into CI/CD. | `testing` `automation` `ci-cd` | [website](https://www.aitmpl.com/component/agents/development-tools/test-automator), [GitHub](https://github.com/davila7/claude-code-templates/blob/main/cli-tool/components/agents/development-tools/test-automator.md) |
| [**accessibility-tester**](agents/development-tools/accessibility-tester.md) | Audits an interface against WCAG: screen readers, keyboard navigation, contrast and ARIA. | `testing` `accessibility` `wcag` | [website](https://www.aitmpl.com/component/agents/development-tools/accessibility-tester), [GitHub](https://github.com/davila7/claude-code-templates/blob/main/cli-tool/components/agents/development-tools/accessibility-tester.md) |

### Design and product

| Agent | What it does | Tags | Original |
|---|---|---|---|
| [**ui-ux-designer**](agents/development-team/ui-ux-designer.md) | Critiques interfaces with usability research behind each point and suggests a distinctive visual direction. | `design` `ui` `ux` | [website](https://www.aitmpl.com/component/agents/development-team/ui-ux-designer), [GitHub](https://github.com/davila7/claude-code-templates/blob/main/cli-tool/components/agents/development-team/ui-ux-designer.md) |
| [**product-strategist**](agents/business-marketing/product-strategist.md) | Turns market and competitor input into positioning, a prioritised roadmap or a launch plan. | `product` `strategy` `roadmap` | [website](https://www.aitmpl.com/component/agents/business-marketing/product-strategist), [GitHub](https://github.com/davila7/claude-code-templates/blob/main/cli-tool/components/agents/business-marketing/product-strategist.md) |

### Engineering and infrastructure

| Agent | What it does | Tags | Original |
|---|---|---|---|
| [**backend-architect**](agents/development-team/backend-architect.md) | Designs services, API contracts, service boundaries and database schemas. | `backend` `api` `architecture` | [website](https://www.aitmpl.com/component/agents/development-team/backend-architect), [GitHub](https://github.com/davila7/claude-code-templates/blob/main/cli-tool/components/agents/development-team/backend-architect.md) |
| [**mobile-developer**](agents/development-team/mobile-developer.md) | Builds cross-platform mobile apps with React Native and Flutter, including offline-first features. | `mobile` `react-native` `flutter` | [website](https://www.aitmpl.com/component/agents/development-team/mobile-developer), [GitHub](https://github.com/davila7/claude-code-templates/blob/main/cli-tool/components/agents/development-team/mobile-developer.md) |
| [**database-optimization**](agents/database/database-optimization.md) | Tunes slow queries, indexes and execution plans. | `database` `sql` `performance` | [website](https://www.aitmpl.com/component/agents/database/database-optimization), [GitHub](https://github.com/davila7/claude-code-templates/blob/main/cli-tool/components/agents/database/database-optimization.md) |
| [**cloud-architect**](agents/devops-infrastructure/cloud-architect.md) | Designs and reviews cloud infrastructure: migrations, disaster recovery, cost and security. | `cloud` `infrastructure` `architecture` | [website](https://www.aitmpl.com/component/agents/devops-infrastructure/cloud-architect), [GitHub](https://github.com/davila7/claude-code-templates/blob/main/cli-tool/components/agents/devops-infrastructure/cloud-architect.md) |
| [**deployment-engineer**](agents/devops-infrastructure/deployment-engineer.md) | Builds and speeds up CI/CD pipelines, release automation and rollbacks. | `devops` `ci-cd` `deployment` | [website](https://www.aitmpl.com/component/agents/devops-infrastructure/deployment-engineer), [GitHub](https://github.com/davila7/claude-code-templates/blob/main/cli-tool/components/agents/devops-infrastructure/deployment-engineer.md) |

### Data and machine learning

| Agent | What it does | Tags | Original |
|---|---|---|---|
| [**data-scientist**](agents/data-ai/data-scientist.md) | Explores data, tests hypotheses, builds predictive models and explains what the results mean. | `data` `statistics` `modelling` | [website](https://www.aitmpl.com/component/agents/data-ai/data-scientist), [GitHub](https://github.com/davila7/claude-code-templates/blob/main/cli-tool/components/agents/data-ai/data-scientist.md) |
| [**ml-engineer**](agents/data-ai/ml-engineer.md) | Builds production ML systems from data validation and training to serving and retraining. | `ml` `mlops` `pipelines` | [website](https://www.aitmpl.com/component/agents/data-ai/ml-engineer), [GitHub](https://github.com/davila7/claude-code-templates/blob/main/cli-tool/components/agents/data-ai/ml-engineer.md) |

### Research and context

| Agent | What it does | Tags | Original |
|---|---|---|---|
| [**search-specialist**](agents/ai-specialists/search-specialist.md) | Researches the web with advanced queries, cross-checks sources and rates their credibility. | `research` `web-search` `fact-checking` | [website](https://www.aitmpl.com/component/agents/ai-specialists/search-specialist), [GitHub](https://github.com/davila7/claude-code-templates/blob/main/cli-tool/components/agents/ai-specialists/search-specialist.md) |
| [**technical-researcher**](agents/deep-research-team/technical-researcher.md) | Analyses code repositories, API documentation and competing technical solutions. | `research` `code` `documentation` | [website](https://www.aitmpl.com/component/agents/deep-research-team/technical-researcher), [GitHub](https://github.com/davila7/claude-code-templates/blob/main/cli-tool/components/agents/deep-research-team/technical-researcher.md) |
| [**context-manager**](agents/development-tools/context-manager.md) | Keeps decisions and state coherent across several agents and long sessions. | `context` `multi-agent` `memory` | [website](https://www.aitmpl.com/component/agents/development-tools/context-manager), [GitHub](https://github.com/davila7/claude-code-templates/blob/main/cli-tool/components/agents/development-tools/context-manager.md) |

The third-party skills and agents were copied on 13 December 2026 and match upstream commit [`a77dae5`](https://github.com/davila7/claude-code-templates/tree/a77dae5ddf16dec1fc3e4319ba7b886311d26281/cli-tool/components).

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

### Agents

Agents work in Claude Code only. `basket.py` handles skills, so copy the agent files by hand into `~/.claude/agents` (all projects) or a project's `.claude/agents` (that project only).

```bash
mkdir -p ~/.claude/agents
cp agents/*/*.md ~/.claude/agents/                             # every agent
cp agents/development-tools/qa-expert.md ~/.claude/agents/     # just one
```

On Windows PowerShell:

```powershell
New-Item -ItemType Directory -Force "$env:USERPROFILE\.claude\agents"
Copy-Item agents\*\*.md "$env:USERPROFILE\.claude\agents\"
```

To get the latest version of one from its source instead, run this in the project that should have it. The argument is the agent's path under `agents/`, without `.md`:

```bash
npx claude-code-templates@latest --agent development-tools/qa-expert
```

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
├── LICENSES/                       licences of third-party sources
├── agents/                         subagents, one file each
│   └── <category>/<agent-name>.md
├── assets/
│   └── basket.svg                  logo
├── skills/
│   ├── ai-research/
│   │   └── loki-mode/
│   ├── claude-code/
│   │   └── handover-ccode/
│   │       └── SKILL.md
│   ├── development/
│   │   ├── clean-code/
│   │   ├── code-reviewer/
│   │   └── senior-*/               computer-vision, ml-engineer, prompt-engineer, qa
│   ├── documents/
│   │   └── research-report/
│   │       └── SKILL.md
│   ├── presentations/
│   │   └── presentation-builder/
│   │       ├── SKILL.md
│   │       ├── references/         design, diagram and writing rules, loaded on demand
│   │       ├── scripts/            deck_kit.py, extract_style.py, render.sh
│   │       └── examples/           a seven-slide reference build
│   ├── productivity/
│   │   └── file-organizer/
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

Skills are grouped by category folder. Third-party skills and agents keep the category folder of their source, so each path matches its original. The category is for people browsing the repository; Claude only ever sees the skill folder itself, so moving a skill between categories changes nothing about how it behaves.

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

For a third-party skill or agent, copy it without changing its files, keep its source's category folder, link the original in its row, and add its licence to `LICENSES/` if the source is new.

## 🙏 Credits

Gathered and maintained by [@0LuminaX0](https://github.com/0LuminaX0), who also wrote the skills that have no Original link.

`research-report` adapts ideas from others, credited in full in its own [Provenance](skills/documents/research-report/SKILL.md#provenance) section: Scott Cunningham's TikZ rules in MixtapeTools (via `claude-code-my-workflow`), Anthropic's `doc-coauthoring`, Chain-of-Verification (Dhuliawala et al., 2023), K-Dense's `scientific-visualization` and `uncertainty-and-units`, and the `gigio-skills` writing profile.

The third-party skills and all the [agents](#-the-agents) come from [Claude Code Templates](https://github.com/davila7/claude-code-templates) by Daniel Ávila and its contributors. `loki-mode` is by the Loki Mode contributors. The `ui-ux-designer` agent was created by [Madina Gbotoe](https://madinagbotoe.com/).

## License

Third-party skills and agents keep their original licences. Those from Claude Code Templates are under its [MIT licence](LICENSES/claude-code-templates.txt), with two exceptions:

- [`loki-mode`](skills/ai-research/loki-mode/LICENSE) has its own MIT licence.
- [`ui-ux-designer`](agents/development-team/ui-ux-designer.md) is under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

For everything written here, no licence has been chosen yet, so all rights are reserved by default. A `LICENSE` file will say otherwise once one is picked.
