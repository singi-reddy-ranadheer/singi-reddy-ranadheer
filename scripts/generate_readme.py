#!/usr/bin/env python3
"""Generate the GitHub profile README from README.template.md and projects.json."""

from __future__ import annotations

import html
import json
import re
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
USERNAME = "singi-reddy-ranadheer"
TEMPLATE_PATH = ROOT / "README.template.md"
PROJECTS_PATH = ROOT / "projects.json"
README_PATH = ROOT / "README.md"
START = "<!-- PROJECTS:START -->"
END = "<!-- PROJECTS:END -->"
REPO_PATTERN = re.compile(r"^[A-Za-z0-9_.-]+(?:/[A-Za-z0-9_.-]+)?$")


def required_text(value: object, field: str, index: int) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"Project #{index}: '{field}' must be a non-empty string.")
    return " ".join(value.split())


def optional_https(value: object, field: str, index: int) -> str | None:
    if value in (None, ""):
        return None
    if not isinstance(value, str):
        raise ValueError(f"Project #{index}: '{field}' must be an HTTPS URL.")
    parsed = urlparse(value.strip())
    if parsed.scheme != "https" or not parsed.netloc:
        raise ValueError(f"Project #{index}: '{field}' must be an HTTPS URL.")
    return value.strip()


def validate_projects(raw: object) -> list[dict]:
    if not isinstance(raw, list):
        raise ValueError("projects.json must contain a JSON array.")

    result: list[dict] = []
    seen_repos: set[str] = set()

    for index, item in enumerate(raw, start=1):
        if not isinstance(item, dict):
            raise ValueError(f"Project #{index} must be a JSON object.")

        project = {
            "name": required_text(item.get("name"), "name", index),
            "repo": required_text(item.get("repo"), "repo", index),
            "description": required_text(item.get("description"), "description", index),
            "status": required_text(item.get("status"), "status", index),
        }

        if not REPO_PATTERN.fullmatch(project["repo"]):
            raise ValueError(
                f"Project #{index}: repo must be 'repository' or 'owner/repository'."
            )
        if project["repo"] in seen_repos:
            raise ValueError(f"Project #{index}: duplicate repo '{project['repo']}'.")
        seen_repos.add(project["repo"])

        stack = item.get("stack")
        if not isinstance(stack, list) or not all(
            isinstance(value, str) and value.strip() for value in stack
        ):
            raise ValueError(f"Project #{index}: 'stack' must be a list of strings.")
        project["stack"] = [" ".join(value.split()) for value in stack]
        project["demo"] = optional_https(item.get("demo"), "demo", index)
        project["image"] = optional_https(item.get("image"), "image", index)

        featured = item.get("featured", True)
        if not isinstance(featured, bool):
            raise ValueError(f"Project #{index}: 'featured' must be true or false.")
        project["featured"] = featured

        priority = item.get("priority", 0)
        if isinstance(priority, bool) or not isinstance(priority, (int, float)):
            raise ValueError(f"Project #{index}: 'priority' must be numeric.")
        project["priority"] = priority

        result.append(project)

    return result


def render_projects(projects: list[dict]) -> str:
    visible = [
        (index, project)
        for index, project in enumerate(projects)
        if project["featured"]
    ]
    visible.sort(key=lambda item: (-item[1]["priority"], item[0]))

    if not visible:
        return '<p align="center"><sub>NO FEATURED PROJECTS // Add one in projects.json</sub></p>'

    cells: list[str] = []
    for number, (_, project) in enumerate(visible, start=1):
        repo = project["repo"]
        repo_path = repo if "/" in repo else f"{USERNAME}/{repo}"
        repo_url = f"https://github.com/{repo_path}"
        name = html.escape(project["name"], quote=True)
        description = html.escape(project["description"], quote=True)
        status = html.escape(project["status"].upper(), quote=True)
        stack = " &nbsp; ".join(
            f"<code>{html.escape(value, quote=True)}</code>"
            for value in project["stack"]
        )

        preview = ""
        if project["image"]:
            image_url = html.escape(project["image"], quote=True)
            preview = (
                f'<p><a href="{repo_url}"><img src="{image_url}" '
                f'alt="{name} preview" width="100%"></a></p>'
            )

        links = [f'<a href="{repo_url}">SOURCE ↗</a>']
        if project["demo"]:
            demo_url = html.escape(project["demo"], quote=True)
            links.append(f'<a href="{demo_url}">LIVE DEMO ↗</a>')

        cells.append(
            f'<td width="50%" valign="top">\n'
            f'<h3><a href="{repo_url}">{number:02d} // {name}</a></h3>\n'
            f'{preview}\n'
            f'<p>{description}</p>\n'
            f'<p>{stack}</p>\n'
            f'<p><sub>STATUS // {status}</sub></p>\n'
            f'<p>{" &nbsp; // &nbsp; ".join(links)}</p>\n'
            f'</td>'
        )

    rows = []
    for index in range(0, len(cells), 2):
        right = cells[index + 1] if index + 1 < len(cells) else '<td width="50%"></td>'
        rows.append(f'<tr>\n{cells[index]}\n{right}\n</tr>')

    return (
        '<table border="0" cellpadding="12" cellspacing="0" width="100%">\n'
        + "\n".join(rows)
        + "\n</table>"
    )


def main() -> None:
    template = TEMPLATE_PATH.read_text(encoding="utf-8")
    if template.count(START) != 1 or template.count(END) != 1:
        raise SystemExit("README.template.md must contain exactly one project marker pair.")

    start = template.index(START) + len(START)
    end = template.index(END)
    if end < start:
        raise SystemExit("Project markers are in the wrong order.")

    raw = json.loads(PROJECTS_PATH.read_text(encoding="utf-8"))
    projects = validate_projects(raw)
    output = (
        template[:start]
        + "\n"
        + render_projects(projects)
        + "\n"
        + template[end:]
    )
    README_PATH.write_text(output, encoding="utf-8")
    print(f"Generated README.md with {sum(p['featured'] for p in projects)} featured project(s).")


if __name__ == "__main__":
    main()
