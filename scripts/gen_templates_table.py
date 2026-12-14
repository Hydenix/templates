#!/usr/bin/env python3
"""Regenerate the README 'Available templates' table from Git history."""

from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parent.parent

MARK_START = "<!-- templates-table:start -->"
MARK_END = "<!-- templates-table:end -->"


def read_one_line(path: Path) -> str:
    return path.read_text(encoding="utf-8").strip() if path.exists() else ""


def git(*args: str) -> str:
    result = subprocess.run(
        ["git", *args],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=True,
    )
    return result.stdout.strip()


def get_contributors(directory: str) -> list[tuple[str, str]]:
    """Return (name, email) pairs ordered by first contribution."""
    log = git(
        "log",
        "--reverse",
        "--format=%an%x1f%ae",
        "--",
        f"templates/{directory}/",
    )

    contributors = []
    seen = set()

    for line in log.splitlines():
        if not line:
            continue

        name, email = line.split("\x1f", 1)
        key = email.lower()

        if key not in seen:
            seen.add(key)
            contributors.append((name, email))

    return contributors


def github_username(email: str) -> str | None:
    """Extract GitHub username from GitHub noreply commit email."""
    if email.endswith("@users.noreply.github.com"):
        return email.split("@")[0].split("+")[-1]

    return None


def contributor_cell(directory: str) -> str:
    contributors = get_contributors(directory)

    if not contributors:
        return "-"

    creator = contributors[0]
    multiple = len(contributors) > 1

    cells = []

    for person in contributors:
        name, email = person
        username = github_username(email)

        if username:
            label = f"[@{username}](https://github.com/{username})"
            avatar = (
                f'<img src="https://github.com/{username}.png?size=40" '
                f'width="20" height="20" alt="@{username}" /> '
            )
        else:
            label = name
            avatar = ""

        if multiple and person == creator:
            label += " ⭐ **Creator**"

        cells.append(avatar + label)

    return "<br>".join(cells)


def build_table() -> str:
    templates = sorted(
        d for d in (ROOT / "templates").iterdir() if d.is_dir()
    )

    rows = [
        "| Template | Description | Contributors |",
        "| -------- | ----------- | ------------ |",
    ]

    for directory in templates:
        desc = read_one_line(directory / "description.txt")
        desc = desc.replace("|", "\\|")

        contributors = contributor_cell(directory.name)

        rows.append(
            f"| `{directory.name}` | {desc} | {contributors} |"
        )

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
