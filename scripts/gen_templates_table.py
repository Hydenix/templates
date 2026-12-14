#!/usr/bin/env python3
"""Regenerate the README 'Available templates' table.

Reads each templates/<name>/description.txt (required) and
templates/<name>/contributor.txt (optional GitHub username), and rewrites the
markdown table between the <!-- templates-table:start/end --> markers.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MARK_START = "<!-- templates-table:start -->"
MARK_END = "<!-- templates-table:end -->"


def read_one_line(path: Path) -> str:
    return path.read_text(encoding="utf-8").strip() if path.exists() else ""


def contributor_cell(username: str) -> str:
    if not username:
        return "-"
    return (
        f'<img src="https://github.com/{username}.png?size=40" '
        f'width="20" height="20" alt="@{username}" /> '
        f"[@{username}](https://github.com/{username})"
    )


def build_table() -> str:
    templates = sorted(d for d in ROOT.joinpath("templates").iterdir() if d.is_dir())
    rows = [
        "| Template | Description | Contributor |",
        "| -------- | ----------- | ----------- |",
    ]
    for d in templates:
        desc = read_one_line(d / "description.txt")
        user = read_one_line(d / "contributor.txt")
        # pipes would break the table
        desc = desc.replace("|", "\\|")
        rows.append(f"| `{d.name}` | {desc} | {contributor_cell(user)} |")
    return "\n".join(rows)


def main() -> None:
    readme = ROOT / "README.md"
    text = readme.read_text(encoding="utf-8")
    start = text.index(MARK_START) + len(MARK_START)
    end = text.index(MARK_END)
    updated = text[:start] + "\n" + build_table() + "\n" + text[end:]
    readme.write_text(updated, encoding="utf-8")
    print("table refreshed")


if __name__ == "__main__":
    main()
