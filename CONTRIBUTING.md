# Contributing to repo-tutorial

Thanks for helping. Report a problem or suggest a change in an [issue](https://github.com/reh3376/repo-tutorial/issues), or send a pull request as described below.

## Keep private material out

Everything in this repository and its issues is public. Test fixtures and examples use fictional projects only (the ones in `tests/fixtures/` show the style). Never commit or paste a private repository's tutorial or code.

## Before a pull request

For anything larger than a small fix, open an issue first and describe the change.

Set up a copy and run the checks (Python 3.12+, uv, and Node.js 22.12+ for the last line):

```bash
git clone https://github.com/reh3376/repo-tutorial && cd repo-tutorial
uv sync
uv run ruff check && uv run ruff format --check
uv run pytest
cd skills/repo-tutorial/assets/tutorial-forge && npm ci && npm test && cd -
```

Every one must pass. CI runs the same checks on every pull request, plus an end-to-end job that installs the skill into an empty repository and builds this repository's own tutorial.

## What a pull request should hold

- **One change.** A fix and an unrelated cleanup go in separate pull requests.
- **A test** for a fix or a new feature in `tests/`. A new content rule needs a case in `tests/test_content_checker.py` that breaks the valid fixture in exactly that way, and Forge's deck (`reh3376/forge`, `docs/tutorial.md`) must still pass with no errors. Never skip or remove a test to make a change pass.
- **Both descriptions.** `SKILL.md` and `references/` are written for Claude, the README for people. When a command, a rule or a file changes, update both in the same pull request.
- **No edits to the builder** (`skills/repo-tutorial/assets/tutorial-forge/`) as part of another change. Upgrading it is its own pull request: replace the files, update `tests/builder.sha256`, rebuild the reference tutorial and say what changed.
- **Dependency updates** change only the builder's `package-lock.json`. Regenerate it with the project's npm (`npm update <package> --package-lock-only` in that folder, Node 22 with npm 10) rather than taking Dependabot's file as is: Dependabot's npm drops optional packages Puppeteer needs to download Chrome through a proxy, and `test_lockfile_is_complete` fails when that happens.
- **No em dashes** in documentation or deck text; the content checker rejects them in decks.
- **A CHANGELOG entry** under `## [Unreleased]` for anything a user would notice.

## Releasing

See [docs/releasing.md](docs/releasing.md).
