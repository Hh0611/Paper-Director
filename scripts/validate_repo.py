#!/usr/bin/env python3
"""Basic validation for the Paper Director repository."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ERRORS: list[str] = []

REQUIRED_FILES = [
    "README.md",
    "README.zh-CN.md",
    "LICENSE",
    "NOTICE.md",
    "CONTRIBUTING.md",
    "SECURITY.md",
    "CHANGELOG.md",
    "CITATION.cff",
    "skills/paper-director/SKILL.md",
    "skills/research-council/SKILL.md",
    "docs/ARCHITECTURE.md",
    "docs/QUICKSTART.md",
    "docs/USAGE.md",
    "docs/DEPENDENCIES.md",
    "examples/AGENTS.md",
    "examples/prompts.md",
    "scripts/install.ps1",
    "scripts/install.sh",
    "scripts/validate_repo.py",
]


def fail(msg: str) -> None:
    ERRORS.append(msg)


def parse_frontmatter(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        fail(f"No YAML frontmatter: {path}")
        return {}
    match = re.match(r"^---\r?\n(.*?)\r?\n---", text, re.DOTALL)
    if not match:
        fail(f"Invalid frontmatter: {path}")
        return {}
    data: dict[str, str] = {}
    lines = match.group(1).splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        if not line.strip() or line.startswith(" ") or ":" not in line:
            i += 1
            continue
        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip()
        if value in (">", "|", ">-", "|-"):
            block = []
            i += 1
            while i < len(lines) and (lines[i].startswith(" ") or not lines[i].strip()):
                block.append(lines[i].strip())
                i += 1
            value = " ".join(x for x in block if x)
        else:
            value = value.strip("\"'")
            i += 1
        data[key] = value
    return data


def validate_skill(skill_dir: Path) -> None:
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.exists():
        fail(f"Missing SKILL.md: {skill_dir}")
        return
    fm = parse_frontmatter(skill_md)
    name = fm.get("name", "")
    desc = fm.get("description", "")
    if not name:
        fail(f"Missing name: {skill_md}")
    elif not re.match(r"^[a-z0-9]+(?:-[a-z0-9]+)*$", name):
        fail(f"Invalid skill name {name!r}: {skill_md}")
    elif name != skill_dir.name:
        fail(f"Skill name/folder mismatch: {name} != {skill_dir.name}")
    if not desc:
        fail(f"Missing description: {skill_md}")


def validate_markdown_links() -> None:
    md_files = [p for p in ROOT.rglob("*.md") if ".git" not in p.parts]
    link_re = re.compile(r"\]\(([^)]+)\)")
    for md in md_files:
        text = md.read_text(encoding="utf-8")
        for target in link_re.findall(text):
            target = target.strip()
            if target.startswith(("http://", "https://", "#", "mailto:")):
                continue
            target = target.split("#", 1)[0]
            if not target:
                continue
            p = (md.parent / target).resolve()
            try:
                p.relative_to(ROOT.resolve())
            except ValueError:
                continue
            if not p.exists():
                fail(f"Broken relative link in {md.relative_to(ROOT)}: {target}")


def validate_json_templates() -> None:
    for path in (ROOT / "skills").rglob("*.json"):
        try:
            json.loads(path.read_text(encoding="utf-8"))
        except Exception as exc:
            fail(f"Invalid JSON: {path.relative_to(ROOT)}: {exc}")


def validate_placeholders() -> None:
    for path in ROOT.rglob("*"):
        if not path.is_file() or ".git" in path.parts or path.resolve() == Path(__file__).resolve():
            continue
        if path.suffix.lower() in {".png", ".jpg", ".jpeg", ".pdf", ".docx"}:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for marker in ("[[TOC]]", "TODO:"):
            if marker in text:
                fail(f"Placeholder {marker!r} found in {path.relative_to(ROOT)}")


def main() -> int:
    for rel in REQUIRED_FILES:
        if not (ROOT / rel).exists():
            fail(f"Missing required file: {rel}")

    for skill_name in ("paper-director", "research-council"):
        validate_skill(ROOT / "skills" / skill_name)

    validate_markdown_links()
    validate_json_templates()
    validate_placeholders()

    if ERRORS:
        print("Repository validation failed:")
        for err in ERRORS:
            print(" -", err)
        return 1

    print("Repository validation passed.")
    print("Core skills: paper-director, research-council")
    print("Required files and relative links are present.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
