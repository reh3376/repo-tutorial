# repo-tutorial

repo-tutorial builds the onboarding tutorial for a code repository and publishes it on GitHub Pages at `https://<owner>.github.io/<repo>/`. Every tutorial it makes looks and works like these:

| Repository | Tutorial |
|---|---|
| reh3376/forge | [reh3376.github.io/forge](https://reh3376.github.io/forge/) (the reference) |
| reh3376/mdemg | [reh3376.github.io/mdemg](https://reh3376.github.io/mdemg/) |
| reh3376/pro-manage | [reh3376.github.io/pro-manage](https://reh3376.github.io/pro-manage/) |
| reh3376/repo-tutorial | [reh3376.github.io/repo-tutorial](https://reh3376.github.io/repo-tutorial/) (this repository's own) |

A tutorial is one long web page with two complete tracks that fork from its first screen: one for the people who will build on the code (contributors), and one for the people who will use what it does (end users). It has a fixed contents sidebar, diagrams you can zoom and pan, acronyms that link to a glossary, and the sources of every claim in collapsible speaker notes. You write one markdown file; a builder turns it into the page, three check scripts hold it to a standard, and a GitHub Actions workflow publishes it whenever it changes.

repo-tutorial is built to be driven by Claude through a **skill** (written instructions that teach Claude when and how to use it). It works just as well by hand.

## Contents

1. [What you get](#what-you-get)
2. [How it works](#how-it-works)
3. [Start here](#start-here): the quickest way from nothing to a published tutorial
4. [What you need first](#what-you-need-first): the tools to install, explained from the beginning
5. [Install](#install): pick your path, then follow its steps
6. [Use it with Claude](#use-it-with-claude): what to ask, what to give Claude, what you get back
7. [Publish it](#publish-it): the one-time GitHub Pages setup and every update after
8. [Do it by hand](#do-it-by-hand)
9. [Update or remove](#update-or-remove)
10. [Troubleshooting](#troubleshooting)
11. [Reference](#reference): commands, files, checks, configuration
12. [Develop and release](#develop-and-release), [Limits](#limits), [License](#license)

## What you get

In the repository, after setup:

| File | What it is |
|---|---|
| `docs/tutorial.md` | the tutorial itself: the only file you (or Claude) write |
| `tutorial.config.json` | the page title and the project's acronyms |
| `scripts/tutorial-forge/` | the builder (a copy; never edited by hand) |
| `scripts/verify_tutorial_embed.py`, `check_tutorial_build.py`, `check_tutorial_content.py` | the three checks |
| `.github/workflows/deploy-tutorial.yml` | builds and checks on every branch; publishes from `main` |
| `Makefile` | `make check-tutorial` and friends (added to your Makefile if you have one) |

On the web, at `https://<owner>.github.io/<repo>/`:

- **A landing fork**: a table comparing the two tracks, with the developer track as the default and a link to the end-user track.
- **Two tracks** of numbered sections (F1, F2, … for contributors; U1, U2, … for end users). Each section opens with a navigation line (previous, contents, landing fork, next), and each ends with an honest statement of what is not built yet.
- **A contents sidebar** on the left listing every section and every diagram, highlighting where you are as you scroll.
- **Diagrams** drawn from Mermaid text at build time, each in a viewer with zoom, pan, reset and full screen.
- **A glossary**: each acronym is spelled out the first time and links to the glossary after that, with a **← Return to Previous** button to get back.
- **Speaker notes** under each slide, closed by default, holding the sources of what the slide says.

The page is one self-contained folder (about 1 MB for a large tutorial). It needs no server software, no framework and no internet connection once loaded, so it also works from a zip.

## How it works

```
 Claude (or you)                                   GitHub
 ───────────────                                   ──────
 tutorial.py init ──► repository: builder, checks,
                      config, starter deck,
                      workflow, make targets
 write docs/tutorial.md
 make check-tutorial ─► build, drift, page checks,
                        content checks
 push a branch ──────────────────────────────────► Actions: build + checks (every branch)
 owner merges to main ───────────────────────────► Actions: deploy ──► https://<owner>.github.io/<repo>/
```

There are two parts:

- **The skill** (`skills/repo-tutorial/`). Its `SKILL.md` tells Claude how to set up, research, write, check and hand over for publishing; its `references/` hold the content standard, the hosting steps, the builder's behaviour and the troubleshooting guide. It carries everything it installs, so setting up a repository needs no download beyond the builder's npm packages.
- **`tutorial.py`** (`skills/repo-tutorial/scripts/tutorial.py`), a small program that installs the builder and checks into a repository (`init`), replaces them with newer copies (`upgrade`), reports what is installed and where it will be published (`status`), checks the tools a build needs (`doctor`), and checks the deck against the standard (`lint`). It needs only Python.

The builder is **tutorial-forge**, the same builder code (byte for byte) that makes the Forge, MDEMG and pro-manage tutorials; its dependency lockfile is kept up to date here. It runs on Node.js and uses a headless Chrome to draw the diagrams.

## Start here

The recommended path: Claude Code on a Mac or Linux computer, with repo-tutorial installed as a plugin. Allow about 15 minutes for setup; writing a good tutorial takes Claude longer, depending on the size of the repository.

1. **Install the tools**: Python 3.12 or newer, Node.js 22.12 or newer, git and Claude Code. If you are missing any, follow [What you need first](#what-you-need-first), then come back.
2. **Install the plugin** for Claude Code:
   ```bash
   claude plugin marketplace add reh3376/repo-tutorial
   claude plugin install repo-tutorial@repo-tutorial
   ```
   It ends with `Successfully installed plugin: repo-tutorial@repo-tutorial`.
3. **Open Claude Code in your repository** and ask:
   ```bash
   cd ~/src/my-project && claude
   ```
   *"Build an onboarding tutorial for this repository and get it ready to publish on GitHub Pages."*
4. **Answer Claude's questions.** It shows you the planned sections of both tracks before it writes them, and stops before anything is published.
5. **Publish it** when Claude says it is ready: follow [Publish it](#publish-it) (turn Pages on once, merge to `main`).

## What you need first

The commands in this guide are for **macOS 13 or newer** or **Linux**. Windows has not been tested; on Windows, install WSL (Windows Subsystem for Linux) and follow the Linux steps inside it.

### A terminal

On a Mac, open **Terminal** (in Applications, Utilities). On Linux, open your terminal application. Commands in this guide are typed there and run with Enter.

### Python 3.12 or newer

`tutorial.py` and the three checks are Python programs that use only Python's standard library. Run `python3 --version`; it should print 3.12 or higher. If not, install it from [python.org](https://www.python.org/downloads/), or with Homebrew (`brew install python@3.12`), or with uv (`uv python install 3.12`).

### Node.js 22.12 or newer

The builder runs on Node.js. Download the installer marked **LTS** from [nodejs.org](https://nodejs.org/en/download), or with Homebrew run `brew install node`. Open a new terminal and run `node --version`; it should print `v22.12` or higher. Node.js includes `npm`, which installs the builder's packages.

### Chrome (usually nothing to do)

The builder draws diagrams in a headless Chrome. `npm ci` downloads a copy for it (about 150 MB, once). If your network blocks that download but Chrome is installed, see [Troubleshooting](#troubleshooting).

### git, and a GitHub repository

The tutorial lives in your repository and is published by GitHub Actions, so the repository must be on GitHub. To publish, the repository must be **public** (a private repository needs a paid GitHub plan for Pages). Run `git --version` to check git is installed; on a Mac, macOS offers to install it if it is missing.

### GitHub CLI (optional)

`gh` turns Pages on from the command line and lets `tutorial.py doctor` check the Pages setup. Install it from [cli.github.com](https://cli.github.com/) (or `brew install gh`) and sign in with `gh auth login`. Without it, you turn Pages on in the GitHub web page instead.

### Claude Code (for paths A, B and C)

Claude Code is Anthropic's AI assistant that runs in your terminal and can read your repository and run programs. It needs a paid Claude plan (Pro, Max, Team or Enterprise) or an Anthropic Console account. Install it with:

```bash
curl -fsSL https://claude.ai/install.sh | bash
```

(With Homebrew: `brew install --cask claude-code`.) Open a new terminal, run `claude --version`, then run `claude` once and follow the prompts to log in. The [Claude Code setup guide](https://code.claude.com/docs/en/setup) has more.

## Install

### Pick your path

| Path | Choose it if | Steps |
|---|---|---|
| **A. Claude Code plugin** (recommended) | You use Claude Code and want the skill in every session, with updates by command | [A](#path-a-claude-code-plugin), then [check it works](#check-it-works) |
| **B. Claude Code, skill linked by hand** | You want to read or change the skill, or follow the newest changes | [B](#path-b-link-the-skill-by-hand), then [check it works](#check-it-works) |
| **C. Claude Code, one repository only** | You want the skill inside one repository, so everyone who works on it gets it | [C](#path-c-add-the-skill-to-one-repository) |
| **D. Claude apps** (claude.ai, desktop, mobile) | You don't use Claude Code | [D](#path-d-claude-apps) (read its limits first) |
| **E. By hand, or another AI agent** | You will run the commands yourself, or use an agent other than Claude | [Do it by hand](#do-it-by-hand) |

Use only one of A and B. If you install both, the skill appears twice.

### Path A. Claude Code plugin

```bash
claude plugin marketplace add reh3376/repo-tutorial
claude plugin install repo-tutorial@repo-tutorial
```

The first command adds this repository as a plugin marketplace (a source of plugins); the second installs the plugin, which brings the skill to every Claude Code session on your computer. Run `claude plugin list` to see it enabled. You can also start the skill by name: `/repo-tutorial:repo-tutorial`.

### Path B. Link the skill by hand

```bash
git clone https://github.com/reh3376/repo-tutorial ~/src/repo-tutorial
mkdir -p ~/.claude/skills
ln -s ~/src/repo-tutorial/skills/repo-tutorial ~/.claude/skills/repo-tutorial
```

This downloads the repository and links the skill into `~/.claude/skills/`, where Claude Code looks for your personal skills. Because it is a link, `git -C ~/src/repo-tutorial pull` updates it. Start it by name with `/repo-tutorial`.

### Path C. Add the skill to one repository

Copy `skills/repo-tutorial/` from this repository into that repository's `.claude/skills/` folder and commit it. Everyone who opens that repository in Claude Code gets the skill.

### Path D. Claude apps

You can upload the skill to your Claude account:

1. Download the latest `repo-tutorial-skill.zip` from this repository's [Releases](https://github.com/reh3376/repo-tutorial/releases) page. (Or download this repository with **Code**, **Download ZIP**, unzip it, and in the unzipped folder run `cd skills && zip -r repo-tutorial-skill.zip repo-tutorial`.)
2. In Claude, open **Settings**, find the **Skills** section, and upload the zip.

Limits, read before you rely on this path: in the apps, Claude works in its own temporary workspace in the cloud, not on your computer. It can build a tutorial only when that workspace has your repository (for example a GitHub repository attached to the session), Node.js 22.12, and a browser or a working Chrome download. Where it has those, it can do everything up to opening a pull request; turning Pages on and merging stay with you. Where it doesn't, it can still write `docs/tutorial.md` for you to build on your own computer ([Do it by hand](#do-it-by-hand)). This path has been run in a cloud session with a repository attached, but not end to end from an uploaded skill.

### Check it works

Open a new terminal in any folder and start Claude Code:

```bash
cd /tmp && claude
```

Ask: *"Which skill do you have for repository tutorials?"* Claude should name `repo-tutorial`. Claude Code reads skills when a session starts, so restart any session that was already open.

### Optional: let Claude run the tutorial commands without asking each time

Claude Code asks your permission before it runs a command. To let it run the tutorial's commands without asking, add a `"permissions"` entry to `~/.claude/settings.json` (merge it with what is there):

```json
"permissions": {
  "allow": ["Bash(make check-tutorial:*)", "Bash(make sync-tutorial-embed:*)", "Bash(make lint-tutorial:*)"]
}
```

Claude still asks before anything else, such as installing software or pushing.

## Use it with Claude

### How to ask

Ask in plain words, from inside the repository. For example:

- *"Build an onboarding tutorial for this repository and get it ready to publish on GitHub Pages."*
- *"The tutorial is out of date after the last three pull requests. Update it."*
- *"Upgrade this repository's tutorial builder to the current version and check everything still passes."*
- *"Check our tutorial against the standard and fix what fails."*

### What to give Claude

Claude reads the repository itself. It does better with these:

| Give Claude | Why | Example |
|---|---|---|
| **Who the two audiences are** | Sets the tone and depth of each track | "Contributors are Go developers; end users are plant supervisors" |
| **Where the truth lives**, if not obvious | Every slide cites its sources | "Decisions are in docs/decisions/, the backlog is BACKLOG.md" |
| **What is shipped and what is planned**, if the docs don't say | The honest-state slides | "The REST API is live; the web UI is not built" |
| **Anything that must stay off a public page** | The tutorial is public | "Don't name the customer" |
| **The project's acronyms** | The glossary | "OEE is Overall Equipment Effectiveness" |

### What Claude will ask you

- To approve the **planned sections** of both tracks before it writes them.
- About **facts it cannot find** in the repository. It does not invent them.
- Permission before **installing** anything on your computer, and Claude Code's own prompts before commands.
- To **publish**: turning Pages on, merging to `main` and setting the repository's website are yours to do or approve.

### What Claude does

1. **Checks the tools** (`tutorial.py doctor`) and **installs** the builder, checks and starter files into the repository (`tutorial.py init`). It never overwrites an existing deck, config, workflow or Makefile target.
2. **Builds the starter** to prove the setup works (`make check-tutorial`).
3. **Researches** the repository: its documents, decisions, backlog, code layout and CI.
4. **Plans** both tracks and shows you the table of contents.
5. **Writes** `docs/tutorial.md`, section by section, building and checking after each.
6. **Looks** at the page in a browser when it can: sidebar, links, diagrams, glossary.
7. **Hands over** for publishing, and after the deploy, checks the live page.

### What you get back

- The **address** the tutorial will be or is published at.
- The **sections** of each track, one line each.
- The **check results**: the builder's tests, the build, the drift gate, the page checks, and the content checks with their error and warning counts.
- What was **looked at in a browser**, and what you should look at yourself.
- Any **fact it could not confirm**.
- What is **waiting on you**.

### Keeping it up to date

A tutorial that says something no longer true is worse than none. When a change alters something the tutorial says, the tutorial changes in the same pull request: ask Claude to *"update the tutorial for this change"*. It finds the affected slides in both tracks, edits them, moves the **Last verified** line on the title slide to the new commit, and checks again.

### Tips for good results

- Keep the repository's own documents current; the tutorial is only as true as its sources.
- Review the table of contents carefully when Claude shows it. It decides everything after.
- Open the page and click through both tracks before publishing.
- Treat the honest-state slides as a feature: they tell new people where the work is.

## Publish it

Do this once per repository, as its owner or an admin. Claude can prepare it but asks before each step.

1. **Make sure the repository is public** (or on a plan that allows Pages for private repositories).
2. **Turn on GitHub Pages with GitHub Actions as the source**:
   ```bash
   gh api -X POST repos/<owner>/<repo>/pages -f build_type=workflow
   ```
   Or on GitHub: the repository's **Settings**, **Pages**, **Build and deployment**, **Source: GitHub Actions**.
3. **Merge the tutorial's pull request into `main`.** The **Deploy Tutorial** workflow builds, checks and publishes. The first run in a repository may wait at "action_required" until you approve it in the **Actions** tab.
4. **Open** `https://<owner>.github.io/<repo>/` after a minute or two.
5. **Optional**: set it as the repository's website, so it shows on the repository page:
   ```bash
   gh repo edit <owner>/<repo> --homepage "https://<owner>.github.io/<repo>/"
   ```

After that, every push to `main` that touches the tutorial republishes it. Pushes to other branches build and check it without publishing, so a broken diagram or link is caught before merge. The full details are in [`skills/repo-tutorial/references/hosting.md`](skills/repo-tutorial/references/hosting.md).

## Do it by hand

Everything the skill does can be done without Claude. From the root of your repository:

```bash
git clone https://github.com/reh3376/repo-tutorial ~/src/repo-tutorial
T=~/src/repo-tutorial/skills/repo-tutorial/scripts/tutorial.py

python3 $T doctor                     # the tools a build needs
python3 $T init --title "My Project"  # builder, checks, config, starter deck, workflow, make targets
cd scripts/tutorial-forge && npm ci && npm test && cd ../..
make check-tutorial                   # builds; the content check fails on the starter's TODOs
make serve-tutorial                   # then open http://localhost:8000/
```

Then write `docs/tutorial.md`, replacing every `TODO`, and run `make check-tutorial` until it passes. The rules are in [`references/content-standard.md`](skills/repo-tutorial/references/content-standard.md): read sections 1 to 4 before you start. The starter deck already has the required shape; this repository's own [`docs/tutorial.md`](docs/tutorial.md) is a complete small example. Then [publish it](#publish-it).

For another AI agent: give it `skills/repo-tutorial/SKILL.md` and the four files in `skills/repo-tutorial/references/` as its instructions. Anything that can run commands can use repo-tutorial.

## Update or remove

| Installed with | Update | Remove |
|---|---|---|
| Path A, plugin | `claude plugin marketplace update repo-tutorial` then `claude plugin update repo-tutorial@repo-tutorial` | `claude plugin uninstall repo-tutorial@repo-tutorial` |
| Path B, linked | `git -C ~/src/repo-tutorial pull` | `rm ~/.claude/skills/repo-tutorial` |
| Path C, one repository | Copy the skill folder again | Delete it from `.claude/skills/` |

Restart Claude Code after an update.

**Updating a repository's builder** is separate: after you update the skill, run `python3 <skill>/scripts/tutorial.py upgrade` in the repository (or ask Claude to). It replaces the builder and checks, keeps your deck and config, and reports what changed. `tutorial.py status` shows whether a repository is behind.

**Removing a tutorial from a repository**: delete `scripts/tutorial-forge/`, the three `scripts/*tutorial*.py` files, `tutorial.config.json`, `docs/tutorial.md`, `.github/workflows/deploy-tutorial.yml` and the block between the `repo-tutorial` markers in `Makefile`; turn Pages off in **Settings, Pages** if nothing else uses it.

## Troubleshooting

| Problem | Fix |
|---|---|
| `tutorial-forge deps not installed` | `cd scripts/tutorial-forge && npm ci` |
| `npm ci` cannot download Chrome | If Chrome is installed: `PUPPETEER_SKIP_DOWNLOAD=true npm ci`, then build with `PUPPETEER_EXECUTABLE_PATH` set to Chrome (on a Mac, `/Applications/Google Chrome.app/Contents/MacOS/Google Chrome`) |
| `mermaid render failed for block N` | A diagram has a syntax error; the message shows its source. Quote labels with brackets: `A["text (x)"]` |
| `DRIFT: docs/tutorial.md` | The deck changed after the last build: `make sync-tutorial-embed` |
| `ERROR C..` from `lint-tutorial` | The deck breaks a rule of the standard; the message says which and where. The codes are listed in `references/content-standard.md` section 12 |
| `left Makefile alone: it already defines ...` | Your Makefile has its own tutorial targets. Compare with `skills/repo-tutorial/assets/templates/Makefile.tutorial` and merge by hand |
| The live address shows 404 | Pages is not on, or the deploy has not run on `main` yet. See [Publish it](#publish-it) |
| The live page is old | The last push to `main` didn't touch the tutorial. Run the **Deploy Tutorial** workflow by hand from the **Actions** tab |

The full list is in [`references/troubleshooting.md`](skills/repo-tutorial/references/troubleshooting.md). `python3 <skill>/scripts/tutorial.py doctor` and `status` explain most setup problems.

## Reference

### Commands

`tutorial.py` (run with `python3 <skill>/scripts/tutorial.py <command> [--repo PATH]`):

| Command | Does |
|---|---|
| `init [--title TEXT]` | Copies the builder to `scripts/tutorial-forge/` and the three checks to `scripts/`; writes `tutorial.config.json`, `docs/tutorial.md`, `.github/workflows/deploy-tutorial.yml`, the Makefile targets and `.gitignore` lines. Keeps anything that exists. |
| `upgrade` | Replaces the builder and checks with this skill's copies, refreshes the Makefile block, keeps the deck, config and an edited workflow, and reports each change. |
| `status` | The installed builder version, whether it matches the skill's copy, what is present, whether it is built, and the publish address. |
| `doctor` | Node, npm, Python, git, make, a browser for the diagrams, `gh` and the Pages setup. |
| `lint [--strict]` | The content checks; `--strict` fails on warnings too. |
| `--version` | The repo-tutorial version. |

Make targets (added to the repository's `Makefile`):

| Target | Does |
|---|---|
| `make check-tutorial` | All of the next four, in order: what CI runs |
| `make sync-tutorial-embed` | Builds the page into `build/tutorial-static/` |
| `make verify-tutorial-embed` | Drift gate: the build matches the current deck, CSS and viewer |
| `make check-tutorial-build` | Checks the built page: files, structure, sidebar, acronym budget, every link lands |
| `make lint-tutorial` | Checks the deck against the content standard |
| `make serve-tutorial` | Serves the page at `http://localhost:8000/` |
| `make tutorial-zip` | Builds and zips the page, to open anywhere without a server |

### The skill's files

| Path | What it is |
|---|---|
| `skills/repo-tutorial/SKILL.md` | Claude's instructions: building, updating, the stop points, the report |
| `references/content-standard.md` | How a tutorial is organised and written, and the content checker's rules |
| `references/hosting.md` | GitHub Pages: the address convention, turning Pages on, the workflow, the first deploy |
| `references/builder.md` | What the builder does, the config file, the markdown it understands, what the page looks like |
| `references/troubleshooting.md` | Verification steps and every common failure |
| `assets/tutorial-forge/` | The builder (version 1.1.0) |
| `assets/templates/` | The starter config, deck, Makefile targets, `.gitignore` lines and workflow |
| `scripts/` | `tutorial.py` and the three checks |

### Configuration

`tutorial.config.json` at the repository root. The starter sets everything; you normally change only the title and the acronyms:

```json
{
  "deck": "docs/tutorial.md",
  "output": "build/tutorial-static",
  "title": "My Project Tutorial",
  "acronyms": {
    "expandCount": 1,
    "extra": { "OEE": "Overall Equipment Effectiveness" },
    "disabled": ["MyProject"]
  }
}
```

`extra` adds or overrides acronyms (about 50 common ones, such as API, CLI and HTML, are built in); `disabled` stops a name that looks like an acronym from being treated as one. Every field is described in [`references/builder.md`](skills/repo-tutorial/references/builder.md) section 4.

## Develop and release

```bash
git clone https://github.com/reh3376/repo-tutorial && cd repo-tutorial
uv sync
uv run ruff check && uv run ruff format --check
uv run pytest                                    # installer, content checker, builder integrity, versions
cd skills/repo-tutorial/assets/tutorial-forge && npm ci && npm test && cd -
```

CI runs all of this on every pull request, plus an end-to-end job that installs the skill into an empty repository, builds and checks the starter, and builds and checks this repository's own tutorial. `main` is protected: changes land through pull requests that pass CI. A release is a pull request that raises the version; when it merges, GitHub tags it and publishes a release with the skill zip attached. See [CONTRIBUTING.md](CONTRIBUTING.md) and [docs/releasing.md](docs/releasing.md).

The builder's code in `assets/tutorial-forge/` is held to a recorded hash of every file (`tests/builder.sha256`). Changing it is a deliberate, separate change: update the hashes in the same pull request and say why. Its `package-lock.json` is not hashed, so dependency security updates can land; a test checks instead that the lockfile matches `package.json`, keeps the `basic-ftp` security override, and still includes the optional packages Puppeteer uses to download Chrome through a proxy. Dependabot's npm drops those optional packages, so regenerate a Dependabot lockfile with `npm update <package> --package-lock-only` (npm 10, Node 22) before merging it.

## Limits

- The automatic checks cannot see how the page looks (text that overflows, colours, narrow screens). Look at it in a browser before publishing.
- Chrome is the browser the page is checked in. Edge, Firefox and Safari should work but have not been checked.
- Windows has not been tested.
- The content checker enforces the standard's structure (pins, navigation, honest-state slides, sources present, no placeholders). It cannot tell whether a claim is true; that is the writer's job and the reviewer's.
- Publishing needs a GitHub repository and GitHub Pages. Other hosts work with the same built folder but are not covered here.

## License

repo-tutorial is licensed under the [Apache License 2.0](LICENSE); see [NOTICE](NOTICE) for the builder's origin and the favicon's MIT licence.
