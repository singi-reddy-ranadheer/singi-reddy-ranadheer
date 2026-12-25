# Profile animation and visual direction

## Visual concept

The profile is themed as **Ricky.exe — Midnight Multiverse**: an original mix of
shonen-anime energy, hacker-terminal UI, performance-car design and cosmic comic-book
technology. The references are represented through broad visual motifs and plain-text
fandom labels, not copied character artwork or franchise logos.

- `assets/multiverse-hero.svg`: original animated hero with a spiritual-energy blade,
  floating spellbook, abstract cosmic power core, hacking terminal and custom supercar art.
- `assets/interests-strip.svg`: four panels for anime, Marvel, terminal culture and cars.
- [README Arcade](https://github.com/ECD5A/README-Arcade), MIT License, pinned to
  `5bceec30a4141524528c3ad8e4710017c359824a`: generates the live Matrix and contribution
  snake artwork.
- [readme-typing-svg](https://github.com/DenverCoder1/readme-typing-svg), MIT License:
  hosted animated typing introduction.

## Refresh

`.github/workflows/update-profile.yml` regenerates README project cards, then refreshes
both contribution animations on push, daily schedule or manual dispatch. The output
artifacts are committed under `dist/`.

## Add a project

Edit `projects.json`. Required keys: `name`, `repo`, `description`, `stack` and
`status`. Optional keys include `demo`, `image`, `featured` and `priority`.
Run `python scripts/generate_readme.py` to preview the generated README locally.

## GitHub rendering

The README uses Markdown, supported HTML, hosted SVG images and generated SVG files.
GitHub does not execute arbitrary JavaScript or custom CSS in README content. Native SVG
animation may be rendered differently across browsers and clients; each visual keeps
a readable static composition when animation is not played.
