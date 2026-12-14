#!/usr/bin/env python3
"""Regenerate the README templates table from flake metadata and Git history."""

from pathlib import Path
import json
import subprocess

ROOT = Path(__file__).resolve().parent.parent

MARK_START = "<!-- templates-table:start -->"
MARK_END = "<!-- templates-table:end -->"


def run(command: list[str], *, input: str | None = None) -> str:
    result = subprocess.run(
        command,
        cwd=ROOT,
        input=input,
        capture_output=True,
        text=True,
        check=True,
    )
    return result.stdout.strip()


def get_templates() -> dict[str, str]:
    """Return {template name: description} straight from the flake."""
    return json.loads(
        run([
            "nix", "eval", "--json", ".#templates",
            "--apply", "ts: builtins.mapAttrs (_: t: t.description) ts",
        ])
    )


def get_description(directory: str) -> str:
    metadata = json.loads(
        run([
            "nix",
            "flake",
            "metadata",
            "--json",
            f"./templates/{directory}",
        ])
    )

    return metadata.get("description") or ""


def get_contributors(directory: str) -> list[tuple[str, str]]:
    """Return mailmap-normalized contributors in chronological order."""

    log = run([
        "git",
        "log",
        "--reverse",
        "--format=%an <%ae>",
        "--",
        f"templates/{directory}/",
    ])

    if not log:
        return []

    normalized = run(
        ["git", "check-mailmap", "--stdin"],
        input=log,
    )

    contributors = []
    seen = set()

    for identity in normalized.splitlines():
        if not identity:
            continue

        name, email = identity.rsplit(" <", 1)
        email = email.rstrip(">")

        key = email.lower()

        if key not in seen:
            seen.add(key)
            contributors.append((name, email))

    return contributors


def github_username(email: str) -> str | None:
    if email.endswith("@users.noreply.github.com"):
        return email.split("@")[0].split("+")[-1]

    return None


def contributor_cell(directory: str) -> str:
    contributors = get_contributors(directory)

    if not contributors:
        return "-"

    multiple = len(contributors) > 1
    cells = []

    for index, (name, email) in enumerate(contributors):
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

        if multiple and index == 0:
            label += " ⭐ **Creator**"

        cells.append(avatar + label)

    return "<br>".join(cells)


def build_table() -> str:
    templates = get_templates()

    rows = [
        "| Template | Description | Contributors |",
        "| -------- | ----------- | ------------ |",
    ]

    for name in sorted(templates):
        desc = templates[name].replace("|", "\\|").replace("\n", " ")
        rows.append(f"| `{name}` | {desc} | {contributor_cell(name)} |")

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
