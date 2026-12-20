#!/usr/bin/env python3
"""Generate the GitHub profile README from README.template.md and projects.json."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
USERNAME = "singi-reddy-ranadheer"
TEMPLATE_PATH = ROOT / "README.template.md"
PROJECTS_PATH = ROOT / "projects.json"
README_PATH = ROOT / "README.md"
START = "<!-- PROJECTS:START -->"
END = "<!-- PROJECTS:END -->"


def clean_cell(value: str) -> str:
    """Keep project data safe to place inside a Markdown table cell."""
    return " ".join(str(value).replace("|", "\\|").split())


def render_projects(projects: list[dict]) -> str:
    if not projects:
        return "_Projects coming soon._"

    lines = [
        "| Project | What it does | Built with | Status |",
        "| :--- | :--- | :--- | :--- |",
    ]

    for project in projects:
        name = clean_cell(project["name"])
        repo = clean_cell(project["repo"])
        description = clean_cell(project["description"])
        stack = " · ".join(f"`{clean_cell(item)}`" for item in project["stack"])
        status = clean_cell(project["status"])
        repo_url = f"https://github.com/{USERNAME}/{repo}"

        project_link = f"[**{name}**]({repo_url})"
        if project.get("demo"):
            demo_url = clean_cell(project["demo"])
            status += f"<br>[Live demo]({demo_url})"
        status_cell = status

        lines.append(
            f"| {project_link} | {description} | {stack} | {status_cell} |"
        )

    return "\n".join(lines)


def main() -> None:
    template = TEMPLATE_PATH.read_text(encoding="utf-8")
    if START not in template or END not in template:
        raise SystemExit("README.template.md is missing the project markers.")

    projects = json.loads(PROJECTS_PATH.read_text(encoding="utf-8"))
    if not isinstance(projects, list):
        raise SystemExit("projects.json must contain a JSON array.")

    required = {"name", "repo", "description", "stack", "status"}
    for index, project in enumerate(projects, start=1):
        if not isinstance(project, dict) or not required.issubset(project):
            raise SystemExit(
                f"Project #{index} must include: {', '.join(sorted(required))}"
            )
        if not isinstance(project["stack"], list):
            raise SystemExit(f"Project #{index}: 'stack' must be a list.")

    before, remainder = template.split(START, 1)
    _, after = remainder.split(END, 1)
    generated = f"{START}\n{render_projects(projects)}\n{END}"
    README_PATH.write_text(before + generated + after, encoding="utf-8")
    print(f"Generated README.md with {len(projects)} project(s).")


if __name__ == "__main__":
    main()
