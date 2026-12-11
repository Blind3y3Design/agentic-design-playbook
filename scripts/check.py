#!/usr/bin/env python3
"""Check the playbook's links, frontmatter, vocabulary, and structure.

Usage, from the repository root:

    python3 scripts/check.py             Fast checks. Python standard library only.
    python3 scripts/check.py --mermaid   Also render every Mermaid diagram. Needs Node and Chrome.
    python3 scripts/check.py --skills    Also confirm the skills CLI finds every skill. Needs Node.

Exits with status 1 and lists each problem when a check fails.
"""

from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

CONTENT_DIRS = ("fundamentals", "patterns", "plays", "hosts")
REQUIRED_FIELDS = ("title", "type", "level", "status", "hosts", "skills", "updated")
TYPES = {"concept", "pattern", "play", "host", "skill", "index"}
LEVELS = {"101", "intermediate", "deep-dive"}
STATUSES = {"stub", "draft", "reviewed"}

# _Avoid_ words from GLOSSARY.md that also have an ordinary meaning in this
# playbook, so a mechanical check can't tell a wrong use from a right one.
# Agents still follow the glossary for these by hand.
AMBIGUOUS_AVOID_WORDS = {
    "ai",           # "AI writing patterns", product names
    "user",         # the end user of the product being designed
    "output",       # the output of a command or script
    "prompt",       # a message sent to an agent
    "plugin",       # Claude's own plugin feature
    "platform",     # technical platforms in review checks
    "variant",      # component variants
    "workflow",     # "agentic workflow" and a skill's own steps
    "worker",       # backend processes in review examples
    "critique",     # a design critique, which isn't always a review
    "technique",
    "strategy",
    "iteration",
    "port",         # porting code from one system to another
}

# Files whose content names avoided words on purpose.
VOCABULARY_EXEMPT = {
    "GLOSSARY.md",               # defines the words
    "skills/unslop/SKILL.md",    # rule 26 lists jargon words to remove
}

# Folders whose pages describe hosts in the hosts' own words.
VOCABULARY_EXEMPT_DIRS = ("hosts",)

SKIP_DIRS = {".git", "node_modules"}


# ---------------------------------------------------------------- helpers

def md_files(root: Path) -> list[Path]:
    return sorted(
        p for p in root.rglob("*.md")
        if not SKIP_DIRS.intersection(p.relative_to(root).parts)
    )


def rel(root: Path, path: Path) -> str:
    return path.relative_to(root).as_posix()


def strip_fences(text: str) -> str:
    """Blank out fenced code blocks, keeping line numbers."""
    return re.sub(r"```.*?```", lambda m: "\n" * m.group(0).count("\n"), text, flags=re.S)


def split_frontmatter(text: str) -> tuple[dict[str, str] | None, str]:
    m = re.match(r"---\n(.*?)\n---\n", text, flags=re.S)
    if not m:
        return None, text
    fields = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith(" "):
            key, value = line.split(":", 1)
            fields[key.strip()] = value.strip()
    return fields, text[m.end():]


def list_value(value: str) -> list[str]:
    value = value.strip()
    if value.startswith("[") and value.endswith("]"):
        return [v.strip() for v in value[1:-1].split(",") if v.strip()]
    return [value] if value else []


def heading_anchors(text: str) -> set[str]:
    anchors, seen = set(), {}
    for m in re.finditer(r"^#{1,6}\s+(.*?)\s*#*$", strip_fences(text), flags=re.M):
        slug = m.group(1).strip().lower().replace("`", "")
        slug = re.sub(r"[^\w\- ]", "", slug).replace(" ", "-")
        n = seen.get(slug, 0)
        anchors.add(slug if n == 0 else f"{slug}-{n}")
        seen[slug] = n + 1
    return anchors


def is_content_page(root: Path, path: Path) -> bool:
    """Pages that need frontmatter."""
    parts = path.relative_to(root).parts
    if parts[0] in CONTENT_DIRS:
        return True
    if parts == ("inbox", "README.md") or parts == ("skills", "README.md"):
        return True
    return len(parts) == 3 and parts[0] == "skills" and parts[2] == "README.md"


def is_skill_instruction_file(root: Path, path: Path) -> bool:
    """SKILL.md, FIGMA-SKILL.md, and companion files: written for agents, not designers."""
    parts = path.relative_to(root).parts
    return parts[0] == "skills" and len(parts) >= 3 and not (len(parts) == 3 and parts[2] == "README.md")


def host_slugs(root: Path) -> set[str]:
    text = (root / "AGENTS.md").read_text() if (root / "AGENTS.md").exists() else ""
    m = re.search(r"^Host slugs: (.*)$", text, flags=re.M)
    return set(re.findall(r"`([^`]+)`", m.group(1))) if m else set()


def avoid_words(root: Path) -> list[str]:
    glossary = root / "GLOSSARY.md"
    if not glossary.exists():
        return []
    words = []
    for m in re.finditer(r"^_Avoid_:\s*(.*)$", glossary.read_text(), flags=re.M):
        for word in m.group(1).split(","):
            word = word.strip()
            if word and "(" not in word and word.lower() not in AMBIGUOUS_AVOID_WORDS:
                words.append(word)
    return sorted(set(words))


def prose_only(line: str) -> str:
    """Drop the parts of a line where a host's own words may appear."""
    line = re.sub(r"`[^`]*`", "", line)              # code
    line = re.sub(r"\]\([^)]*\)", "]", line)          # link targets
    line = re.sub(r"https?://\S+", "", line)          # bare URLs
    line = re.sub(r'"[^"]*"', "", line)               # quoted host labels
    return line


def table_rows_linking(text: str, prefix: str = "") -> list[tuple[str, list[str]]]:
    rows = []
    for line in text.splitlines():
        if not line.startswith("|"):
            continue
        m = re.search(r"\[[^\]]+\]\((" + re.escape(prefix) + r"[^)#]+\.md)\)", line)
        if m:
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            rows.append((m.group(1), cells))
    return rows


# ----------------------------------------------------------------- checks

def check_links(root: Path) -> list[str]:
    problems = []
    for path in md_files(root):
        if path.relative_to(root).parts[0] == "templates":
            continue  # templates hold placeholder links
        text = strip_fences(path.read_text())
        text = re.sub(r"`[^`\n]*`", "", text)
        for m in re.finditer(r"\[[^\]]*\]\(([^)\s]+)\)", text):
            target = m.group(1)
            if re.match(r"[a-z]+:", target):
                continue
            file_part, _, anchor = target.partition("#")
            dest = (path.parent / file_part).resolve() if file_part else path
            if not dest.exists():
                problems.append(f"{rel(root, path)}: broken link to {target}")
            elif anchor and dest.suffix == ".md" and anchor not in heading_anchors(dest.read_text()):
                problems.append(f"{rel(root, path)}: no heading for #{anchor} in {file_part or 'this page'}")
    return problems


def check_frontmatter(root: Path) -> list[str]:
    problems = []
    slugs = host_slugs(root)
    skill_dirs = {p.name for p in (root / "skills").iterdir() if p.is_dir()} if (root / "skills").is_dir() else set()
    for path in md_files(root):
        if not is_content_page(root, path):
            continue
        name = rel(root, path)
        fields, body = split_frontmatter(path.read_text())
        if fields is None:
            problems.append(f"{name}: no frontmatter")
            continue
        for key in REQUIRED_FIELDS:
            if key not in fields:
                problems.append(f"{name}: frontmatter has no {key}")
        for key, allowed in (("type", TYPES), ("level", LEVELS), ("status", STATUSES)):
            if key in fields and fields[key] not in allowed:
                problems.append(f"{name}: {key} '{fields[key]}' is not one of {sorted(allowed)}")
        if "hosts" in fields and fields["hosts"] != "all":
            for host in list_value(fields["hosts"]):
                if slugs and host not in slugs:
                    problems.append(f"{name}: unknown host slug '{host}'")
        for skill in list_value(fields.get("skills", "")):
            if skill not in skill_dirs:
                problems.append(f"{name}: unknown skill '{skill}'")
        if "updated" in fields and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", fields["updated"]):
            problems.append(f"{name}: updated '{fields['updated']}' is not YYYY-MM-DD")
        h1 = re.search(r"^# (.*)$", strip_fences(body), flags=re.M)
        if not h1 or h1.group(1).strip() != fields.get("title", ""):
            problems.append(f"{name}: title doesn't match the H1")
        if fields.get("status") == "stub":
            headings = re.findall(r"^## (.*)$", strip_fences(body), flags=re.M)
            if headings != ["Outline", "Open questions"]:
                problems.append(f"{name}: a stub has only '## Outline' and '## Open questions', found {headings}")
    return problems


# Marks the technical-writing skill rules out, checked in prose only.
TECHNICAL_WRITING_MARKS = (
    (re.compile(r";"), "semicolon (use a period)"),
    (re.compile(r"\betc\b", re.I), "'etc.'"),
    (re.compile(r"\b(e\.g|i\.e|viz|cf)\.", re.I), "Latin abbreviation"),
    (re.compile(r"\w\(s\)"), "'(s)'"),
    (re.compile(r"\bplease\b", re.I), "'please'"),
)


def check_style(root: Path) -> list[str]:
    """Writing style for pages designers read. Skill instruction files keep their authors' style."""
    problems = []
    for path in md_files(root):
        if is_skill_instruction_file(root, path):
            continue
        for i, line in enumerate(strip_fences(path.read_text()).splitlines(), 1):
            where = f"{rel(root, path)}:{i}"
            if "\u2014" in line:
                problems.append(f"{where}: em dash")
            if "\u2013" in line:
                problems.append(f"{where}: en dash")
            if re.search("[\u2018\u2019\u201c\u201d]", line):
                problems.append(f"{where}: curly quote")
            prose = re.sub(r"&#?\w+;", "", prose_only(line))
            for pattern, label in TECHNICAL_WRITING_MARKS:
                if pattern.search(prose):
                    problems.append(f"{where}: {label}")
    return problems


def check_vocabulary(root: Path) -> list[str]:
    problems = []
    words = avoid_words(root)
    if not words:
        return problems
    pattern = re.compile(r"\b(" + "|".join(re.escape(w) for w in words) + r")s?\b", flags=re.I)
    for path in md_files(root):
        name = rel(root, path)
        if name in VOCABULARY_EXEMPT or path.relative_to(root).parts[0] in VOCABULARY_EXEMPT_DIRS + ("templates",):
            continue
        for i, line in enumerate(strip_fences(path.read_text()).splitlines(), 1):
            if line.startswith("> **Host note:") or "_Avoid_" in line:
                continue
            m = pattern.search(prose_only(line))
            if m:
                problems.append(f"{name}:{i}: '{m.group(0)}' is an _Avoid_ word in GLOSSARY.md")
    return problems


def check_host_notes(root: Path) -> list[str]:
    problems = []
    for path in md_files(root):
        is_template = path.relative_to(root).parts[0] == "templates"
        for i, line in enumerate(path.read_text().splitlines(), 1):
            if not line.startswith("> **Host note:"):
                continue
            date = r"(\d{4}-\d{2}|YYYY-MM)" if is_template else r"\d{4}-\d{2}"
            if not re.search(r"_(Checked|Reported) " + date, line):
                problems.append(f"{rel(root, path)}:{i}: host note has no '_Checked YYYY-MM' or '_Reported YYYY-MM'")
            if not is_template and "Source" not in line and "unverified" not in line:
                problems.append(f"{rel(root, path)}:{i}: host note has no source and isn't marked unverified")
    return problems


def check_indexes(root: Path) -> list[str]:
    """Folder indexes and the root README list every page with its current level and status."""
    problems = []

    def compare(index: Path, rows, base: Path):
        for target, cells in rows:
            page = base / target
            if not page.exists():
                continue  # check_links reports it
            fields, _ = split_frontmatter(page.read_text())
            if not fields:
                continue
            for key, allowed in (("level", LEVELS), ("status", STATUSES)):
                listed = [c for c in cells if c in allowed]
                if listed and listed[0] != fields.get(key):
                    problems.append(f"{rel(root, index)}: lists {target} as {key} '{listed[0]}', page says '{fields.get(key)}'")

    for folder in CONTENT_DIRS:
        index = root / folder / "README.md"
        if not index.exists():
            problems.append(f"{folder}/README.md is missing")
            continue
        text = index.read_text()
        compare(index, table_rows_linking(text), root / folder)
        for page in sorted((root / folder).glob("*.md")):
            if page.name != "README.md" and f"]({page.name})" not in text:
                problems.append(f"{folder}/README.md doesn't link to {page.name}")

    readme = root / "README.md"
    if readme.exists():
        text = readme.read_text()
        for folder in CONTENT_DIRS:
            compare(readme, table_rows_linking(text, folder + "/"), root)
        for folder in ("fundamentals", "patterns", "plays", "hosts"):
            for page in sorted((root / folder).glob("*.md")):
                if page.name != "README.md" and f"]({folder}/{page.name})" not in text:
                    problems.append(f"README.md catalog doesn't link to {folder}/{page.name}")
    return problems


def check_skills(root: Path) -> list[str]:
    problems = []
    skills_dir = root / "skills"
    if not skills_dir.is_dir():
        return problems
    catalog = (skills_dir / "README.md").read_text() if (skills_dir / "README.md").exists() else ""
    readme = (root / "README.md").read_text() if (root / "README.md").exists() else ""
    for folder in sorted(p for p in skills_dir.iterdir() if p.is_dir()):
        name = folder.name
        for filename in ("SKILL.md", "FIGMA-SKILL.md"):
            path = folder / filename
            if not path.exists():
                if filename == "SKILL.md":
                    problems.append(f"skills/{name}: no SKILL.md")
                continue
            fields, body = split_frontmatter(path.read_text())
            if not fields or fields.get("name", "").strip("\"'") != name:
                problems.append(f"skills/{name}/{filename}: frontmatter name must be '{name}'")
            if not fields or not fields.get("description"):
                problems.append(f"skills/{name}/{filename}: frontmatter has no description")
            if filename == "FIGMA-SKILL.md":
                for m in re.finditer(r"\]\(([^)\s]+)\)", strip_fences(body)):
                    if not re.match(r"[a-z]+:", m.group(1)):
                        problems.append(f"skills/{name}/FIGMA-SKILL.md: links to {m.group(1)}; a Figma edition must be one self-contained file")
                if f"]({name}/FIGMA-SKILL.md)" not in catalog:
                    problems.append(f"skills/README.md doesn't list skills/{name}/FIGMA-SKILL.md under Figma editions")
        page = folder / "README.md"
        if not page.exists():
            problems.append(f"skills/{name}: no README.md page")
        elif "Original to this playbook" not in page.read_text() and not list(folder.glob("LICENSE*")):
            problems.append(f"skills/{name}: written by someone else but has no LICENSE file")
        if f"]({name}/README.md)" not in catalog:
            problems.append(f"skills/README.md doesn't list {name}")
        if f"](skills/{name}/README.md)" not in readme:
            problems.append(f"README.md catalog doesn't list skills/{name}")
    return problems


def check_glossary(root: Path) -> list[str]:
    problems = []
    glossary = root / "GLOSSARY.md"
    if not glossary.exists():
        return ["GLOSSARY.md is missing"]
    lines = glossary.read_text().splitlines()
    seen = set()
    for i, line in enumerate(lines):
        m = re.fullmatch(r"\*\*(.+?)\*\*(?: \(.+\))?:", line) or re.fullmatch(r"\*\*(.+?)\*\*, .*:", line)
        if not m:
            continue
        term = m.group(1)
        if term.lower() in seen:
            problems.append(f"GLOSSARY.md:{i + 1}: '{term}' is defined twice")
        seen.add(term.lower())
        if i + 1 >= len(lines) or not lines[i + 1].strip() or lines[i + 1].startswith(("_", "**", "#")):
            problems.append(f"GLOSSARY.md:{i + 1}: '{term}' has no definition on the next line")
    return problems


FAST_CHECKS = (
    check_links,
    check_frontmatter,
    check_style,
    check_vocabulary,
    check_host_notes,
    check_indexes,
    check_skills,
    check_glossary,
)


# -------------------------------------------------------- optional checks

def find_chrome() -> str | None:
    for candidate in (
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        shutil.which("google-chrome") or "",
        shutil.which("chromium") or "",
        shutil.which("chromium-browser") or "",
    ):
        if candidate and Path(candidate).exists():
            return candidate
    return None


def check_mermaid(root: Path) -> list[str]:
    """Render every Mermaid diagram with mermaid-cli and report the ones that fail."""
    blocks = []
    for path in md_files(root):
        for i, block in enumerate(re.findall(r"```mermaid\n(.*?)```", path.read_text(), flags=re.S)):
            blocks.append((f"{rel(root, path)} diagram {i + 1}", block))
    if not blocks:
        return []
    if not shutil.which("npx"):
        return ["--mermaid needs Node (npx) installed"]
    problems = []
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        config = tmp / "puppeteer.json"
        chrome = find_chrome()
        exe = f'"executablePath": "{chrome}", ' if chrome else ""
        config.write_text("{" + exe + '"args": ["--no-sandbox"]}')
        env = dict(os.environ)
        if chrome:
            env["PUPPETEER_SKIP_DOWNLOAD"] = "1"
        for n, (label, block) in enumerate(blocks):
            source = tmp / f"{n}.mmd"
            source.write_text(block)
            result = subprocess.run(
                ["npx", "-y", "-p", "@mermaid-js/mermaid-cli@12", "mmdc", "-q",
                 "-p", str(config), "-i", str(source), "-o", str(tmp / f"{n}.svg")],
                capture_output=True, text=True, env=env,
            )
            if result.returncode != 0:
                detail = (result.stderr.strip().splitlines() or ["no error output"])[0]
                problems.append(f"{label}: doesn't render ({detail})")
    return problems


def check_skills_cli(root: Path) -> list[str]:
    """Confirm `npx skills add . --list` finds exactly the skill folders."""
    if not shutil.which("npx"):
        return ["--skills needs Node (npx) installed"]
    result = subprocess.run(
        ["npx", "-y", "skills", "add", ".", "--list"],
        cwd=root, capture_output=True, text=True,
    )
    output = re.sub(r"\x1b\[[0-9;]*m", "", result.stdout + result.stderr)
    found = set(re.findall(r"^\S+\s{4}([a-z0-9-]+)\s*$", output, flags=re.M))
    expected = {p.name for p in (root / "skills").iterdir() if (p / "SKILL.md").exists()}
    problems = []
    for name in sorted(expected - found):
        problems.append(f"skills CLI doesn't find skills/{name}")
    for name in sorted(found - expected):
        problems.append(f"skills CLI finds an unexpected skill '{name}'")
    return problems


# -------------------------------------------------------------------- main

def run(root: Path, mermaid: bool = False, skills: bool = False) -> list[str]:
    problems = []
    for check in FAST_CHECKS:
        problems.extend(check(root))
    if mermaid:
        problems.extend(check_mermaid(root))
    if skills:
        problems.extend(check_skills_cli(root))
    return problems


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--mermaid", action="store_true", help="render every Mermaid diagram")
    parser.add_argument("--skills", action="store_true", help="confirm the skills CLI finds every skill")
    args = parser.parse_args()
    problems = run(ROOT, mermaid=args.mermaid, skills=args.skills)
    for problem in problems:
        print(problem)
    count = len(md_files(ROOT))
    if problems:
        print(f"\n{len(problems)} problem(s) in {count} Markdown files.")
        return 1
    print(f"All checks passed for {count} Markdown files.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
