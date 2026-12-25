#!/usr/bin/env python3
"""Generate the GitHub profile README from README.template.md and structured data files."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
USERNAME = "singi-reddy-ranadheer"
TEMPLATE_PATH = ROOT / "README.template.md"
README_PATH = ROOT / "README.md"

DATA_DIR = ROOT / "data"
PROJECTS_PATH = ROOT / "projects.json"
EXPERIENCE_PATH = DATA_DIR / "experience.json"
CERTIFICATIONS_PATH = DATA_DIR / "certifications.json"
INTERESTS_PATH = DATA_DIR / "interests.json"
ACHIEVEMENTS_PATH = DATA_DIR / "achievements.json"

PROJECTS_START = "<!-- PROJECTS:START -->"
PROJECTS_END = "<!-- PROJECTS:END -->"
EXPERIENCE_START = "<!-- EXPERIENCE:START -->"
EXPERIENCE_END = "<!-- EXPERIENCE:END -->"
CERTIFICATIONS_START = "<!-- CERTIFICATIONS:START -->"
CERTIFICATIONS_END = "<!-- CERTIFICATIONS:END -->"
INTERESTS_START = "<!-- INTERESTS:START -->"
INTERESTS_END = "<!-- INTERESTS:END -->"
ACHIEVEMENTS_START = "<!-- ACHIEVEMENTS:START -->"
ACHIEVEMENTS_END = "<!-- ACHIEVEMENTS:END -->"


def clean_cell(value: str) -> str:
    """Keep data safe to place inside a Markdown table cell."""
    return " ".join(str(value).replace("|", "\\|").split())


def load_json(path: Path) -> list[dict]:
    if not path.exists():
        return []
    try:
        content = json.loads(path.read_text(encoding="utf-8"))
        return content if isinstance(content, list) else []
    except Exception:
        return []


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

        lines.append(
            f"| {project_link} | {description} | {stack} | {status} |"
        )

    return "\n".join(lines)


def render_experience(items: list[dict]) -> str:
    if not items:
        return "_No experience entries listed._"

    lines = []
    for item in items:
        org = clean_cell(item.get("organization", ""))
        role = clean_cell(item.get("role", ""))
        duration = clean_cell(item.get("duration", ""))
        desc = clean_cell(item.get("description", ""))
        techs = " · ".join(f"`{clean_cell(t)}`" for t in item.get("technologies", []))
        link = item.get("link")

        org_display = f"**{org}**"
        if link:
            org_display = f"[**{org}**]({link})"

        lines.append(f"### {role} — {org_display} (`{duration}`)")
        lines.append(f"\n{desc}\n")
        if techs:
            lines.append(f"*Tech stack:* {techs}\n")
        lines.append("---\n")

    return "\n".join(lines).strip()


def render_certifications(items: list[dict]) -> str:
    if not items:
        return "_No certifications or milestones listed._"

    lines = [
        "| Milestone / Focus | Category | Overview |",
        "| :--- | :--- | :--- |",
    ]
    for item in items:
        title = clean_cell(item.get("title", ""))
        category = clean_cell(item.get("category", ""))
        desc = clean_cell(item.get("description", ""))
        url = item.get("url")

        title_cell = f"**{title}**"
        if url:
            title_cell = f"[**{title}**]({url})"

        lines.append(f"| {title_cell} | `{category}` | {desc} |")

    return "\n".join(lines)


def render_interests(items: list[dict]) -> str:
    if not items:
        return ""

    lines = []
    for item in items:
        icon = item.get("icon", "🔹")
        title = clean_cell(item.get("title", ""))
        desc = clean_cell(item.get("description", ""))
        lines.append(f"- {icon} **{title}:** {desc}")

    return "\n".join(lines)


def render_section(template: str, start_marker: str, end_marker: str, content: str) -> str:
    if start_marker not in template or end_marker not in template:
        return template
    before, remainder = template.split(start_marker, 1)
    _, after = remainder.split(end_marker, 1)
    return f"{before}{start_marker}\n{content}\n{end_marker}{after}"


def main() -> None:
    if not TEMPLATE_PATH.exists():
        raise SystemExit("README.template.md not found.")

    template = TEMPLATE_PATH.read_text(encoding="utf-8")

    # Load data sources
    projects = load_json(PROJECTS_PATH)
    experience = load_json(EXPERIENCE_PATH)
    certifications = load_json(CERTIFICATIONS_PATH)
    interests = load_json(INTERESTS_PATH)
    achievements = load_json(ACHIEVEMENTS_PATH)

    # Render sections
    template = render_section(template, PROJECTS_START, PROJECTS_END, render_projects(projects))
    template = render_section(template, EXPERIENCE_START, EXPERIENCE_END, render_experience(experience))
    template = render_section(template, CERTIFICATIONS_START, CERTIFICATIONS_END, render_certifications(certifications))
    template = render_section(template, INTERESTS_START, INTERESTS_END, render_interests(interests))
    template = render_section(template, ACHIEVEMENTS_START, ACHIEVEMENTS_END, render_certifications(achievements))

    README_PATH.write_text(template, encoding="utf-8")
    print(f"Successfully generated README.md from template and data files.")


if __name__ == "__main__":
    main()
