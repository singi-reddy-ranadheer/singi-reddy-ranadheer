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
            "problem": required_text(item.get("problem", "Solving practical challenges in software systems."), "problem", index),
            "myPart": required_text(item.get("myPart", "Architected and implemented core system modules."), "myPart", index),
            "architecture": required_text(item.get("architecture", "Modern robust stack."), "architecture", index),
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
        return '_Projects coming soon._'

    cards: list[str] = []
    for number, (_, project) in enumerate(visible, start=1):
        repo = project["repo"]
        repo_path = repo if "/" in repo else f"{USERNAME}/{repo}"
        repo_url = f"https://github.com/{repo_path}"
        name = html.escape(project["name"], quote=True)
        description = html.escape(project["description"], quote=True)
        status = html.escape(project["status"], quote=True)
        problem = html.escape(project["problem"], quote=True)
        my_part = html.escape(project["myPart"], quote=True)
        architecture = html.escape(project["architecture"], quote=True)

        stack_badges = " &nbsp; ".join(
            f"<code>{html.escape(value, quote=True)}</code>"
            for value in project["stack"]
        )

        demo_link_html = ""
        if project["demo"]:
            demo_url = html.escape(project["demo"], quote=True)
            demo_link_html = f' &nbsp;//&nbsp; <a href="{demo_url}"><b>LIVE DEMO ↗</b></a>'

        cards.append(
            f"### {number:02d} // <a href=\"{repo_url}\">{name}</a> &nbsp; `STATUS: {status}`\n\n"
            f"{description}\n\n"
            f"**Tech Stack:** {stack_badges}\n\n"
            f"<details>\n"
            f"<summary><b>System Architecture &amp; Contribution Details</b></summary>\n\n"
            f"- **Core Problem:** {problem}\n"
            f"- **My Contribution:** {my_part}\n"
            f"- **Architecture:** {architecture}\n\n"
            f"<p>\n"
            f"<a href=\"{repo_url}\"><b>REPOSITORY ↗</b></a>{demo_link_html}\n"
            f"</p>\n\n"
            f"</details>\n"
            f"\n---"
        )

    return "\n\n".join(cards)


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
