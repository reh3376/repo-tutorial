# Hosting on GitHub Pages

Every tutorial is published, and always the same way. This file is what an agent needs to wire the workflow, get Pages turned on, and confirm the live page. Turning Pages on, merging to `main` and changing repository settings are the owner's actions: ask first, every time.

## 1. The convention

Every tutorial is published as a **GitHub Pages project site** at:

```
https://<owner>.github.io/<repo>/
```

`<repo>` is the repository name exactly as GitHub shows it; `python3 scripts/tutorial.py status` (in the skill folder) prints the URL worked out from the `origin` remote. Live examples, all built by this same builder and published by the same workflow shape:

| Repository | Published tutorial |
|---|---|
| `reh3376/forge` | `https://reh3376.github.io/forge/` (the reference) |
| `reh3376/mdemg` | `https://reh3376.github.io/mdemg/` |
| `reh3376/pro-manage` | `https://reh3376.github.io/pro-manage/` |

The page works under the `/<repo>/` prefix with no configuration because every reference inside `index.html` is relative (`assets/...`, `favicon.ico`). Do not add a `<base>` tag, absolute paths, a custom domain, a `CNAME` file, Jekyll configuration or a `gh-pages` branch. The site is published from a workflow artifact, so Jekyll never runs and no `.nojekyll` file is needed.

## 2. Enable Pages (one time, owner or repository admin)

`python3 scripts/tutorial.py doctor` (in the skill folder) reports whether Pages is on and with which source, when `gh` is signed in.

**Ask the owner before doing this.** It publishes the page to the internet.

Requirements:
- The repository is public. A private repository needs a paid GitHub plan for Pages, and its Pages site may still be public; confirm with the owner.
- The person running the command has admin rights on the repository.

Command (needs `gh auth login` with `repo` and `workflow` scope):

```bash
gh api -X POST repos/<owner>/<repo>/pages -f build_type=workflow
```

Equivalent in the web UI: repository **Settings → Pages → Build and deployment → Source: GitHub Actions**. Choose no branch and no folder.

Confirm:

```bash
gh api repos/<owner>/<repo>/pages --jq '{html_url, build_type, status}'
# expect html_url "https://<owner>.github.io/<repo>/" and build_type "workflow"
```

If Pages is already enabled with a branch as its source, switch it to GitHub Actions; do not keep both.

## 3. The deploy workflow

`tutorial.py init` writes `.github/workflows/deploy-tutorial.yml` from `assets/templates/deploy-tutorial.yml`. It is the workflow that publishes the reference site, with its comments made repository-neutral and one step added (the content check). Use it as is. What it does:

- **Triggers** on a push to any branch that touches a tutorial source (`docs/tutorial.md`, `tutorial.config.json`, `scripts/tutorial-forge/**`, the three check scripts, the workflow itself), and on a manual run (`workflow_dispatch`).
- **Build job** (`build-tutorial`, every branch): checks out, sets up Node 22 with npm caching, `npm ci` in `scripts/tutorial-forge`, runs `npm test`, builds, runs the drift gate, the build checks and the content checks, and uploads `build/tutorial-static` as the Pages artifact. A broken diagram, a dangling link or a deck that breaks the content standard fails the branch before it reaches `main`.
- **Deploy job** (`deploy-pages`): runs only for a push to `main` or a manual run. It first asks the GitHub API whether Pages is enabled; if not (a fork, or before the owner turns Pages on), it skips with a notice instead of failing. Otherwise it deploys to the `github-pages` environment.
- **Permissions**: `contents: read`, `pages: write`, `id-token: write`. **Concurrency**: one run per ref; a newer push cancels an older run.
- Third-party actions are pinned to full commit SHAs with the version in a comment. Keep the pins. To upgrade, replace the SHA and the comment together.

Change only these, and only if this repository differs from the convention:

| If… | Change |
|---|---|
| the deck is not `docs/tutorial.md` | the path under `on.push.paths` |
| the default branch is not `main` | `refs/heads/main` in the deploy job's `if:` |
| `config.output` is not `build/tutorial-static` | `upload-pages-artifact.with.path`, which must equal `config.output` |
| the builder is not at `scripts/tutorial-forge/` | `cache-dependency-path`, both `working-directory` values, the build command and the `paths` entry |

Keep the convention unless there is a reason not to: the check scripts assume `tutorial.config.json` at the repository root and the builder at `scripts/tutorial-forge/`. If you edit the workflow, `tutorial.py upgrade` leaves it alone afterwards and says so.

## 4. First deploy

1. Push the branch (owner approval if the session's rules require it); the build job must pass.
2. Merge to `main` (owner approval). The deploy job publishes.
3. The first workflow run in a repository can wait at "action_required" (for example, a first-time contributor or a fork). The owner approves it once in the Actions tab.
4. The `github-pages` environment, created on first deploy, only accepts deployments from the default branch by default. Leave that rule in place.
5. Allow a minute or two for the CDN, then run the live checks in `troubleshooting.md` section 4.

Every later push to `main` that touches a tutorial source republishes automatically. There is no versioned Pages release: the site is always the latest successful deploy. To roll back, revert the commit on `main` (the push republishes) or run the workflow manually on a known-good ref.

## 5. Make it findable

- In `README.md`, near the top: `**Tutorial**: https://<owner>.github.io/<repo>/` with one line on the two tracks.
- Set the repository's About website (owner approval, as it changes repository settings):
  `gh repo edit <owner>/<repo> --homepage "https://<owner>.github.io/<repo>/"`
- Optional, for an offline copy: `make tutorial-zip` produces a zip that works by unzipping and opening `index.html`.
