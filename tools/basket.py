"""
basket.py - list, package and install the skills in this repository.

Every folder under skills/ that holds a SKILL.md is a skill. The folder name is the skill name.

    python tools/basket.py list                  # name, category and description of every skill
    python tools/basket.py check                 # frontmatter and privacy checks (run before a commit)
    python tools/basket.py package [name ...]    # build dist/<name>.skill for claude.ai upload
    python tools/basket.py install [name ...]    # copy into ~/.claude/skills for Claude Code

With no names, package and install act on every skill. Standard library only.
"""
import argparse
import os
import re
import shutil
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
DIST = ROOT / "dist"
CLAUDE_SKILLS = Path.home() / ".claude" / "skills"
SKIP = {"__pycache__", ".DS_Store", "Thumbs.db"}

# Patterns that should never reach a public repository.
PRIVATE = [
    (r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.(com|net|org|me|io|ch|de|edu)\b", "email address"),
    (r"\b[A-Z]:\\Users\\[^\\\s]+", "Windows user path"),
    (r"/(home|Users)/[a-z0-9_.-]+/", "home directory path"),
    (r"\b(ghp|gho|github_pat)_[A-Za-z0-9_]{20,}", "GitHub token"),
    (r"\bsk-(ant-)?[A-Za-z0-9_-]{20,}", "API key"),
    (r"(?i)\b(password|passwd|api[_-]?key|secret)\s*[:=]\s*\S+", "credential assignment"),
]


def find_skills():
    return sorted((p.parent for p in SKILLS.rglob("SKILL.md")), key=lambda p: p.name)


def frontmatter(skill_dir):
    text = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
    m = re.match(r"---\s*\n(.*?)\n---\s*\n", text, re.S)
    if not m:
        return {}
    out, key = {}, None
    for line in m.group(1).splitlines():
        kv = re.match(r"([a-z_-]+):\s*(.*)$", line)
        if kv:
            key, val = kv.group(1), kv.group(2).strip()
            out[key] = "" if val in (">-", ">", "|") else val.strip('"').strip("'")
        elif key and line.strip():
            out[key] = (out[key] + " " + line.strip()).strip()
    return out


def select(names):
    skills = find_skills()
    if not names:
        return skills
    by_name = {s.name: s for s in skills}
    missing = [n for n in names if n not in by_name]
    if missing:
        sys.exit(f"unknown skill(s): {', '.join(missing)}. Run `list` to see names.")
    return [by_name[n] for n in names]


def files_of(skill_dir):
    for p in sorted(skill_dir.rglob("*")):
        if p.is_file() and not (set(p.relative_to(skill_dir).parts) & SKIP) and p.suffix != ".pyc":
            yield p


def cmd_list(_):
    for s in find_skills():
        fm = frontmatter(s)
        desc = fm.get("description", "")
        print(f"{s.name:24} {s.parent.name:14} {desc[:90]}{'...' if len(desc) > 90 else ''}")


def cmd_check(_):
    problems = 0
    for s in find_skills():
        fm = frontmatter(s)
        if not fm.get("name"):
            print(f"FAIL {s.name}: no `name` in frontmatter"); problems += 1
        elif fm["name"] != s.name:
            print(f"FAIL {s.name}: frontmatter name `{fm['name']}` differs from folder name"); problems += 1
        if not fm.get("description"):
            print(f"FAIL {s.name}: no `description` in frontmatter"); problems += 1
        for f in files_of(s):
            try:
                text = f.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue
            for n, line in enumerate(text.splitlines(), 1):
                for pat, what in PRIVATE:
                    if re.search(pat, line):
                        print(f"WARN {f.relative_to(ROOT)}:{n}: possible {what}"); problems += 1
    print("ok, no problems found" if not problems else f"{problems} problem(s) found")
    return 1 if problems else 0


def cmd_package(a):
    DIST.mkdir(exist_ok=True)
    for s in select(a.names):
        out = DIST / f"{s.name}.skill"
        with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
            for f in files_of(s):
                # forward slashes and a top-level folder, as claude.ai expects
                z.write(f, f"{s.name}/{f.relative_to(s).as_posix()}")
        print(f"packaged {out.relative_to(ROOT)}")


def cmd_install(a):
    dest_root = Path(a.dest) if a.dest else CLAUDE_SKILLS
    dest_root.mkdir(parents=True, exist_ok=True)
    for s in select(a.names):
        dest = dest_root / s.name
        if dest.exists():
            shutil.rmtree(dest)
            verb = "updated"
        else:
            verb = "installed"
        shutil.copytree(s, dest, ignore=shutil.ignore_patterns(*SKIP, "*.pyc"))
        print(f"{verb:9} {s.name} -> {dest}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("list").set_defaults(fn=cmd_list)
    sub.add_parser("check").set_defaults(fn=cmd_check)
    p = sub.add_parser("package"); p.add_argument("names", nargs="*"); p.set_defaults(fn=cmd_package)
    p = sub.add_parser("install"); p.add_argument("names", nargs="*")
    p.add_argument("--dest", help="install somewhere other than ~/.claude/skills, e.g. a project's .claude/skills")
    p.set_defaults(fn=cmd_install)
    a = ap.parse_args()
    sys.exit(a.fn(a) or 0)


if __name__ == "__main__":
    main()
