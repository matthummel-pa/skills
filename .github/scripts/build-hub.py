#!/usr/bin/env python3
"""Build the README skill cards from catalog.json, and check every skill.

    python3 .github/scripts/build-hub.py           rewrite the cards in README.md
    python3 .github/scripts/build-hub.py --check   change nothing; fail if anything is wrong

Uses only the Python standard library.
"""

from __future__ import annotations

import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
README = ROOT / "README.md"
START, END = "<!--START_SECTION:skills-->", "<!--END_SECTION:skills-->"
FIELDS = ("name", "icon", "summary", "try", "best_in")
REQUEST_URL = "https://github.com/matthummel-pa/skills/issues/new"


def frontmatter(text: str) -> dict[str, str]:
    """Read the simple `key: value` lines these skills use."""
    match = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not match:
        raise ValueError("must start with a --- frontmatter block")
    fields = {}
    for line in match[1].splitlines():
        key, sep, value = line.partition(":")
        value = value.strip()
        if not sep or not re.fullmatch(r"[a-z-]+", key):
            raise ValueError(f"can't read frontmatter line: {line!r}")
        if value[:1] == '"':
            try:
                value = json.loads(value)
            except json.JSONDecodeError as error:
                raise ValueError(f"{key} has a quoting problem") from error
        elif ": " in value or " #" in value:
            raise ValueError(f"put double quotes around {key}")
        fields[key] = value
    return fields


def check_skill(folder: Path) -> list[str]:
    """Rules a skill must meet to load in Claude Code and upload to the Claude app."""
    file = folder / "SKILL.md"
    if not file.is_file():
        return [f"{folder.name}: SKILL.md is missing"]
    text = file.read_text(encoding="utf-8")
    try:
        fields = frontmatter(text)
    except ValueError as error:
        return [f"{folder.name}: {error}"]
    name, description = fields.get("name", ""), fields.get("description", "")
    problems = []
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", folder.name) or len(folder.name) > 64:
        problems.append("folder name must be lowercase words joined by hyphens, 64 characters at most")
    if name != folder.name:
        problems.append(f"name is {name!r} but the folder is {folder.name!r}")
    if not 0 < len(description) <= 1024 or re.search(r"[<>]", description):
        problems.append("description must be 1 to 1,024 characters with no angle brackets")
    if len(text.splitlines()) > 500:
        problems.append("SKILL.md is over 500 lines; move detail into other files")
    return [f"{folder.name}: {problem}" for problem in problems]


def check_catalog(catalog: dict, folders: list[str]) -> list[str]:
    problems, seen = [], []
    for category in catalog["categories"]:
        for skill in category["skills"]:
            name = skill.get("name", "?")
            seen.append(name)
            problems += [f"catalog.json: {name} needs {field!r}" for field in FIELDS if not skill.get(field)]
            if not (ROOT / "assets" / "ui" / f"icon-{skill.get('icon')}.svg").is_file():
                problems.append(f"catalog.json: {name} uses an icon that isn't in assets/ui")
    problems += [f"catalog.json: {name} is listed twice" for name in sorted(set(seen)) if seen.count(name) > 1]
    problems += [f"catalog.json: {name} has no folder in skills/" for name in sorted(set(seen) - set(folders))]
    problems += [f"catalog.json: add {name}, or it won't show on the README" for name in sorted(set(folders) - set(seen))]
    return problems


def icon(name: str) -> str:
    return f'<img src="./assets/ui/icon-{name}.svg" width="40" height="40" alt="" />'


def card(skill: dict) -> str:
    text = {key: html.escape(value, quote=False) for key, value in skill.items()}
    path = f"skills/{skill['name']}/SKILL.md"
    return f"""    <td width="50%" valign="top">
      {icon(skill["icon"])}<br />
      <strong><a href="{path}">{text["name"]}</a></strong><br />
      {text["summary"]}<br /><br />
      <b>Try:</b> “{text["try"]}”<br />
      <sub>Best in {text["best_in"]}</sub>
    </td>"""


REQUEST_CARD = f"""    <td width="50%" valign="top">
      {icon("plus")}<br />
      <strong><a href="{REQUEST_URL}">Request a skill</a></strong><br />
      Is there a job you keep explaining to Claude? Tell me about it and it could be next.
    </td>"""


def cards(catalog: dict) -> str:
    total = sum(len(category["skills"]) for category in catalog["categories"])
    out = [f"{total} {'skill' if total == 1 else 'skills'} so far, and more on the way."]
    last = catalog["categories"][-1]
    for category in catalog["categories"]:
        cells = [card(skill) for skill in category["skills"]]
        if category is last:
            cells.append(REQUEST_CARD)
        if len(cells) % 2:
            cells.append('    <td width="50%"></td>')
        rows = "\n".join(f"  <tr>\n{cells[i]}\n{cells[i + 1]}\n  </tr>" for i in range(0, len(cells), 2))
        out.append(f"### {category['title']}\n\n{category['intro']}\n\n<table>\n{rows}\n</table>")
    return "\n\n".join(out)


def main() -> int:
    check_only = "--check" in sys.argv[1:]
    catalog = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
    folders = sorted(path for path in (ROOT / "skills").iterdir() if path.is_dir())
    problems = [problem for folder in folders for problem in check_skill(folder)]
    problems += check_catalog(catalog, [folder.name for folder in folders])

    readme = README.read_text(encoding="utf-8")
    if readme.count(START) != 1 or readme.count(END) != 1:
        problems.append("README.md: the skills section markers are missing or repeated")
    if not problems:
        head, rest = readme.split(START)
        updated = f"{head}{START}\n{cards(catalog)}\n{END}{rest.split(END)[1]}"
        if updated != readme and check_only:
            problems.append("README.md is out of date. Run: python3 .github/scripts/build-hub.py")
        elif updated != readme:
            README.write_text(updated, encoding="utf-8")
            print("Updated the skill cards in README.md")

    for problem in problems:
        print(f"- {problem}", file=sys.stderr)
    if not problems:
        print(f"{len(folders)} skills checked, no problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
