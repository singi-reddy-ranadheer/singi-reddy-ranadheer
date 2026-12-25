# Profile animation sources

This profile uses animated SVG and a small number of focused external generators.

## Integrated projects

- [README Arcade](https://github.com/ECD5A/README-Arcade), MIT License, pinned to commit
  `5bceec30a4141524528c3ad8e4710017c359824a` (v1.0.1). Its documented GitHub Action
  generates the Matrix contribution feed and contribution snake artwork as SVG files.
  Generated assets are written to `dist/` and committed by
  `.github/workflows/update-profile.yml`.
- [readme-typing-svg](https://github.com/DenverCoder1/readme-typing-svg), MIT License.
  The profile embeds its hosted SVG endpoint for a cycling terminal-style introduction.
- `assets/terminal-hero.svg` is original profile artwork. Its movement uses SVG animation
  elements rather than JavaScript or external CSS.

No third-party source code is copied into this repository. README Arcade is invoked as a
version-pinned GitHub Action, and its generated SVG output is stored in this repository.

## Refresh behavior

The workflow runs when the project registry, README template, generator, hero art, config,
or workflow changes. It also runs once daily and can be started manually from the Actions tab.

The same workflow regenerates the README and both contribution animations. This keeps
`projects.json` as the source of truth and avoids two workflows racing to commit to `main`.

## Adding projects

Add an object to `projects.json` with these required fields:

- `name`
- `repo` (repository name or `owner/repository`)
- `description`
- `stack` (array of technology labels)
- `status`

Optional fields:

- `demo`: HTTPS URL to a live demo.
- `image`: HTTPS URL to a project screenshot.
- `featured`: set to `false` to hide a project from the README.
- `priority`: numeric value; higher values appear first.

Then run `python scripts/generate_readme.py` locally, or push the change and let GitHub
Actions regenerate the profile.

## Rendering note

GitHub README files do not run custom JavaScript or CSS. This profile uses SVG images,
SVG-native animation, and externally rendered typing SVGs instead. SVG animation support
can vary by client or preview tool; the generated artwork has a static visual base so the
profile remains readable when motion is not displayed.
