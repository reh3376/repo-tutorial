# Changelog

Every release of repo-tutorial, newest first. The version is the skill's (in `pyproject.toml`, `.claude-plugin/plugin.json` and `tutorial.py`); the builder it carries has its own version, given in each entry.

## [Unreleased]

- The builder hash check covers the builder's code only. `package-lock.json` is checked for completeness instead (it matches `package.json`, keeps the `basic-ftp` override and Puppeteer's optional proxy packages), so dependency security updates can land.

## [1.0.0] - 2026-12-17

The first release.

- The `repo-tutorial` skill: building a repository's onboarding tutorial, updating it when the repository changes, and handing it over for publishing on GitHub Pages at `https://<owner>.github.io/<repo>/`, with stop points before anything is published.
- `tutorial.py` with `init`, `upgrade`, `status`, `doctor` and `lint`. It installs from the skill folder, never overwrites a deck, config, edited workflow or existing Makefile target, and reports what it did.
- The content checker (`check_tutorial_content.py`): 20 deck rules and 6 config rules that hold a tutorial to the standard of `https://reh3376.github.io/forge/`. Forge's own deck passes with no errors.
- The tutorial-forge builder, version 1.1.0, byte-identical to the one that builds the Forge tutorial, with its drift gate and build checks.
- The build check counts acronym expansions in the page body only. The copy in the Forge, MDEMG and pro-manage repositories also counts the sidebar, so it fails any deck whose first use of an acronym is in a heading.
- A deploy workflow that builds and checks on every branch and publishes from `main`, skipping (not failing) where Pages is off.
- The references: content standard, hosting, builder and troubleshooting.
