# Releasing repo-tutorial

A release is a pull request. Nobody tags or publishes anything by hand: when a pull request that raises the version is merged into `main` and CI passes, the Release workflow (`.github/workflows/release.yml`) creates the tag `vX.Y.Z` on that commit and publishes a GitHub release whose notes are the version's entry in `CHANGELOG.md`, with `repo-tutorial-skill.zip` (the skill folder, for uploading to the Claude apps) attached.

## Make a release

1. On a new branch, raise the version in all three places. A test fails if they differ:
   - `pyproject.toml`: `version = "X.Y.Z"`
   - `.claude-plugin/plugin.json`: `"version": "X.Y.Z"`
   - `skills/repo-tutorial/scripts/tutorial.py`: `__version__ = "X.Y.Z"`
2. In `CHANGELOG.md`, rename `## [Unreleased]` to `## [X.Y.Z] - YYYY-MM-DD` and add a fresh empty `## [Unreleased]` above it. A test fails if the current version has no entry or an empty one.
3. Run `uv lock`, then `uv run ruff check` and `uv run pytest`, and, if you have Claude Code, `claude plugin validate .`.
4. Open a pull request. When its checks pass, merge it.
5. Watch the **Actions** tab: the **Release** run starts once CI on `main` finishes. When it is green, the release is on the **Releases** page.

Users then update the plugin with `claude plugin marketplace update repo-tutorial` followed by `claude plugin update repo-tutorial@repo-tutorial`, and each repository's builder with `tutorial.py upgrade`.

## How the workflow decides

- It runs after every successful CI run on a push to `main`, and never for pull requests.
- It reads the version from `pyproject.toml` and stops if `plugin.json` or `tutorial.py` disagree.
- If the tag `vX.Y.Z` already exists, it does nothing. So merging a change that does not raise the version never releases anything, and a release happens once.
