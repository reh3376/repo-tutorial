---
title: repo-tutorial Tutorial
---

# repo-tutorial

## A Claude skill that builds, checks and publishes a repository's onboarding tutorial

Onboarding tutorial · two tracks from one landing fork · software-dev / contributor onboarding and an end-user overview.

`Last verified: 2026-12-17` against the repository `reh3376/repo-tutorial` at version 1.0.0 on branch `main`. Both tracks are reviewed against each change that alters a claim they make, and this date moves with each update.

**Companions**: [`README.md`](https://github.com/reh3376/repo-tutorial/blob/main/README.md) · [`SKILL.md`](https://github.com/reh3376/repo-tutorial/blob/main/skills/repo-tutorial/SKILL.md) · [`content-standard.md`](https://github.com/reh3376/repo-tutorial/blob/main/skills/repo-tutorial/references/content-standard.md) · [`hosting.md`](https://github.com/reh3376/repo-tutorial/blob/main/skills/repo-tutorial/references/hosting.md) · [`CHANGELOG.md`](https://github.com/reh3376/repo-tutorial/blob/main/CHANGELOG.md)

note:
- Every substantive claim in this deck traces to a file in this repository; each slide's note names it.
- This page is built by the skill it describes, from `docs/tutorial.md`, by the same builder every other tutorial uses.

---

<!-- .slide: id="landing-fork" -->

## The Two Paths

Two walkthroughs branch from here.

| | **Software Dev / Contributor Onboarding** | **End User Overview** |
|---|---|---|
| **For** | people who will change repo-tutorial: its installer, checker, standard or workflow | people who want a tutorial for their own repository |
| **Depth** | ~25 min, file and command pointers throughout | ~10 min, no code needed |
| **Covers** | what it is, the builder, the installer and the checks, publishing, contributing | asking for a tutorial, what you get, publishing it, keeping it true |
| **Next** | Continue below ↓ (Contents → F1 Opening) | [Jump to the End User path →](#end-user-path) |

note:
- The dev path is the default: keep scrolling. The end-user path is complete on its own.
- The left-margin sidebar lists every section and every diagram; acronyms link to the glossary at the end.

---

<!-- .slide: id="table-of-contents" -->

## Table of Contents

**Software Dev Path**: **[F1 Opening](#f1--opening)** → **[F2 The Builder](#f2--the-builder)** → **[F3 The Installer and the Checks](#f3--installer-and-checks)** → **[F4 Publishing](#f4--publishing)** → **[F5 Contributing](#f5--contributing)** → **[F6 Conclusion](#f6--conclusion)**

**End User Path**: **[U1 Start Here](#end-user-path)** → **[U2 Getting a Tutorial](#u2--getting-a-tutorial)** → **[U3 Reading and Publishing It](#u3--reading-and-publishing)** → **[U4 Where to Go Next](#u4--where-to-go-next)**

| § | Section | Target | What the reader leaves with |
|---|---|---:|---|
| [F1](#f1--opening) | Opening: what it is, the finished system, one tutorial end to end, honest state, the key files | ~6 min | the shape of the skill and where each part lives |
| [F2](#f2--the-builder) | The builder: what tutorial-forge does, what it writes, why it is copied and never rewritten | ~5 min | what turns a markdown file into the page |
| [F3](#f3--installer-and-checks) | The installer and the checks: `tutorial.py`, the three checks, the standard as code | ~6 min | how a repository is set up and held to the standard |
| [F4](#f4--publishing) | Publishing: the workflow, the address, who does what | ~4 min | how a tutorial reaches GitHub Pages |
| [F5](#f5--contributing) | Contributing: setup, the rules that bind, releasing | ~3 min | how to land a change |
| [F6](#f6--conclusion) | Conclusion: where to go next | ~1 min | where to read further |
| [U1](#end-user-path) | Start Here: what you get and what it needs | ~2 min | whether it fits your repository |
| [U2](#u2--getting-a-tutorial) | Getting a tutorial: what to ask, what Claude asks you | ~4 min | how to start one |
| [U3](#u3--reading-and-publishing) | Reading and publishing it: the page, turning Pages on, keeping it true | ~4 min | how to put it live and keep it right |
| [U4](#u4--where-to-go-next) | Where to go next | ~1 min | where to read further |

Use the left-margin sidebar for section and diagram navigation.

note:
- F3 is the headline section for contributors: the installer and the content checker are what make every tutorial come out the same.

---

<!-- SECTION F1, OPENING -->
<!-- .slide: id="f1--opening" -->

# F1 · Opening

**Nav**: [⇤ TOC](#table-of-contents) · [⇅ Landing fork](#landing-fork) · [F2 →](#f2--the-builder)

What repo-tutorial is, how its parts fit, one tutorial followed from nothing to a live page, where it honestly stands, and which files to read.

note:
- Source: `README.md` (introduction, How it works), `skills/repo-tutorial/SKILL.md`.

---

## What repo-tutorial Is

**repo-tutorial is a Claude skill, with a small installer and a standard, that gives any repository the same kind of onboarding tutorial as `reh3376.github.io/forge`.**

- The tutorial is one markdown file in the repository, `docs/tutorial.md`, with a contributor track and an end-user track.
- A bundled builder, tutorial-forge, turns that file into one static page with a sidebar, diagrams and a glossary.
- Three check scripts hold the build and the content to the standard, locally and in CI.
- A GitHub Actions workflow builds every branch and publishes `main` to `https://<owner>.github.io/<repo>/`.

note:
- Source: `README.md` introduction and What you get; `skills/repo-tutorial/SKILL.md` opening paragraph.

---

## The Finished System

**The skill carries everything a repository needs; the repository carries its own copy; GitHub does the publishing.**

```mermaid
flowchart TD
  S["Skill folder: SKILL.md, references, tutorial.py, builder, templates"] -->|tutorial.py init copies| R["Repository: builder, checks, config, deck, workflow"]
  W["Writer: Claude or a person"] -->|writes| D["docs/tutorial.md"]
  D --> R
  R -->|make check-tutorial| L["Local build and checks"]
  R -->|push| A["GitHub Actions: build and checks on every branch"]
  A -->|main only, Pages on| P["https://owner.github.io/repo/"]
```

| Part | Lives in | Role |
|---|---|---|
| Skill instructions | `skills/repo-tutorial/SKILL.md`, `references/` | tell Claude what to do and where to stop |
| Installer | `skills/repo-tutorial/scripts/tutorial.py` | copies the builder and checks into a repository |
| Builder | `skills/repo-tutorial/assets/tutorial-forge/` | turns the deck into the page |
| Checks | `skills/repo-tutorial/scripts/*tutorial*.py` | drift, built page, content |

note:
- Source: `README.md` How it works and Reference: The skill's files.

---

## One Tutorial, End to End

**From an empty repository to a live page takes a few commands, a deck to write, and one decision by the owner.**

1. `tutorial.py doctor` checks Node, npm, Python, git and a browser for the diagrams.
2. `tutorial.py init` installs the builder, the checks, the starter deck, the config, the Makefile targets and the workflow.
3. `npm ci` in `scripts/tutorial-forge` installs the builder's packages; `npm test` runs its 9 tests.
4. The writer replaces the starter's placeholders and runs `make check-tutorial` until it passes.
5. A push builds and checks the branch in CI.
6. The owner turns Pages on once and merges to `main`; the workflow publishes.

note:
- Source: `skills/repo-tutorial/SKILL.md` Build a tutorial; `tutorial.py` `cmd_init` next steps; the builder's `test/build.test.mjs` (9 tests).

---

## Where repo-tutorial Is Today · Honest

| Works today | Not done yet | Where it is recorded |
|---|---|---|
| install, upgrade, status, doctor, lint; build, drift, page and content checks; the deploy workflow | testing on Windows | README, Limits |
| the Claude Code plugin, installed from a checkout | running the uploaded skill end to end in the Claude apps | README, Path D |
| the content checker on decks that follow the standard | telling whether a claim is true: that stays with the writer and the reviewer | README, Limits |

note:
- Source: `README.md` Limits and Install, Path D.

---

## The Key Files and How to Read Them

| To understand… | Read |
|---|---|
| what Claude does, and where it stops | `skills/repo-tutorial/SKILL.md` |
| how a tutorial is organised and written | `skills/repo-tutorial/references/content-standard.md` |
| how a tutorial gets published | `skills/repo-tutorial/references/hosting.md` |
| what the builder does with the deck | `skills/repo-tutorial/references/builder.md` |
| how to set it up as a person | `README.md` |

note:
- Source: `README.md` Reference, The skill's files.

---

## F1 Recap → F2

- repo-tutorial is a skill, an installer, a standard and a workflow; the tutorial itself is one markdown file.
- The repository keeps its own copy of the builder and the checks, so CI never depends on another repository.
- Publishing is the owner's decision; everything before it is automatic or Claude's.

**Next**: the builder that turns the deck into the page.

---

<!-- SECTION F2, THE BUILDER -->
<!-- .slide: id="f2--the-builder" -->

# F2 · The Builder

**Nav**: [← F1](#f1--opening) · [⇤ TOC](#table-of-contents) · [⇅ Landing fork](#landing-fork) · [F3 →](#f3--installer-and-checks)

What tutorial-forge does with a deck, what it writes, and why every repository gets an exact copy of it.

note:
- Source: `skills/repo-tutorial/references/builder.md`.

---

## What tutorial-forge Does

**One command reads the config and the deck and writes a complete static page.**

```mermaid
flowchart TD
  C["tutorial.config.json"] --> B["cli.mjs build"]
  D["docs/tutorial.md"] --> B
  B -->|first use expanded, later uses linked| A["Acronym pass"]
  A -->|split on ---| S["Sections: pins, speaker notes, diagram placeholders"]
  S -->|marked| H["HTML"]
  H -->|headless Chrome and Mermaid| M["SVG diagrams in the viewer"]
  M --> I["Heading ids, sidebar, glossary"]
  I --> O["build/tutorial-static/index.html and assets"]
```

The command is `node scripts/tutorial-forge/cli.mjs build --config tutorial.config.json`, which `make sync-tutorial-embed` runs.

note:
- Source: `skills/repo-tutorial/references/builder.md` section 1; `assets/tutorial-forge/build.mjs`.

---

## What It Writes

**The output is one folder that any static host can serve, with no runtime but a small diagram viewer.**

```text
build/tutorial-static/
├── index.html                    the whole tutorial
├── favicon.ico
├── SOURCE_SHA256.txt             hashes of the deck, CSS and viewer
└── assets/
    ├── css/slides-overrides.css  the page theme
    ├── css/zenburn.min.css       code colours
    ├── js/svg-viewer.js          zoom, pan, reset, full screen
    └── svg/mermaid-NN.svg        one per diagram
```

Every reference in `index.html` is relative, so the same folder works at `https://<owner>.github.io/<repo>/`, from a zip, or on any other host.

note:
- Source: `skills/repo-tutorial/references/builder.md` section 2; `build.mjs` header comment.

---

## Why It Is Copied, Never Rewritten

**The look and behaviour of every tutorial come from the builder, so the builder is the one thing that must never vary.**

- The bundled builder's code is byte-identical to the one that builds `reh3376.github.io/forge`; rebuilding Forge's deck with it reproduced the live page exactly.
- `tests/builder.sha256` records a hash of every builder code file, and a test fails if any changes. The dependency lockfile is checked for completeness instead, so security updates can land.
- `tutorial.py status` tells a repository whether its copy matches; `tutorial.py upgrade` replaces it.

note:
- Source: `tests/test_installer.py` (`test_builder_is_the_verified_copy`); `CHANGELOG.md` 1.0.0; `skills/repo-tutorial/references/builder.md` opening.

---

## F2 · Honest State

| Gap | Where it is recorded |
|---|---|
| Below a 980 px viewport the sidebar hides; there is no menu to open it on a phone | `references/builder.md` section 6.2 |
| Drawing diagrams needs Chrome: a 150 MB download, or a local Chrome named in `PUPPETEER_EXECUTABLE_PATH` | `references/builder.md` section 7 |

**Next**: how a repository gets the builder, and how it is held to the standard.

---

<!-- SECTION F3, INSTALLER AND CHECKS -->
<!-- .slide: id="f3--installer-and-checks" -->

# F3 · The Installer and the Checks

**Nav**: [← F2](#f2--the-builder) · [⇤ TOC](#table-of-contents) · [⇅ Landing fork](#landing-fork) · [F4 →](#f4--publishing)

`tutorial.py`, the three checks, and the content standard turned into a program.

note:
- Source: `skills/repo-tutorial/scripts/tutorial.py`, `skills/repo-tutorial/scripts/check_tutorial_content.py`.

---

## tutorial.py

**One Python file with no dependencies sets up, upgrades and inspects a repository's tutorial.**

| Command | Does |
|---|---|
| `init` | copies the builder and checks; writes the config, starter deck, workflow, Makefile targets and ignore lines; keeps anything that exists |
| `upgrade` | replaces the builder and checks; keeps the deck, config and an edited workflow; reports each change |
| `status` | installed version, whether it matches, what is present, the publish address |
| `doctor` | the tools a build needs, and the Pages setup |
| `lint` | the content checks |

It never touches git, GitHub or the network.

note:
- Source: `skills/repo-tutorial/scripts/tutorial.py` module docstring and `main`; `tests/test_installer.py`.

---

## The Three Checks

**Each check answers one question, and CI asks all three on every branch.**

```mermaid
flowchart TD
  B["make sync-tutorial-embed"] --> V["verify_tutorial_embed.py: was the page built from these sources?"]
  V --> K["check_tutorial_build.py: is the page complete and are its links whole?"]
  K --> C["check_tutorial_content.py: does the deck meet the standard?"]
  C -->|all pass| OK["make check-tutorial passes"]
```

note:
- Source: `skills/repo-tutorial/assets/templates/Makefile.tutorial` (`check-tutorial`); the three scripts' docstrings.

---

## The Standard as Code

**The content checker turns the parts of the standard a program can see into 20 deck rules and 6 config rules.**

- Errors: a missing pin or Nav line, a section out of order, a link to an unpinned heading, a component section with no Honest State slide, a content slide with no sources, an em dash, a leftover `TODO`.
- Warnings: an opener without sources, a component section without a diagram, a missing Companions line.
- Forge's own deck passes with no errors; each rule has a test that breaks a valid deck in exactly that way.

note:
- Source: `skills/repo-tutorial/references/content-standard.md` section 12; `tests/test_content_checker.py`.

---

## F3 · Honest State

| Gap | Where it is recorded |
|---|---|
| The checker sees structure, not truth: a slide can cite a source that does not say what the slide says | `README.md`, Limits |
| `init` leaves an existing Makefile's own tutorial targets alone; merging them is by hand | `tutorial.py` `write_makefile` |

**Next**: how a tutorial is published.

---

<!-- SECTION F4, PUBLISHING -->
<!-- .slide: id="f4--publishing" -->

# F4 · Publishing

**Nav**: [← F3](#f3--installer-and-checks) · [⇤ TOC](#table-of-contents) · [⇅ Landing fork](#landing-fork) · [F5 →](#f5--contributing)

The workflow, the address every tutorial gets, and which steps belong to the owner.

note:
- Source: `skills/repo-tutorial/references/hosting.md`.

---

## The Workflow

**Every branch is built and checked; only `main` is published, and only where Pages is on.**

```mermaid
flowchart TD
  P["Push touching a tutorial source"] --> B["build-tutorial: npm ci, npm test, build, three checks, upload artifact"]
  B -->|other branches| X["Stops: checked, not published"]
  B -->|main or a manual run| Q{"Pages enabled?"}
  Q -->|no| N["Skips with a notice"]
  Q -->|yes| D["deploy-pages"]
```

note:
- Source: `skills/repo-tutorial/assets/templates/deploy-tutorial.yml`; `references/hosting.md` section 3.

---

## The Address and Who Does What

**Every tutorial lives at `https://<owner>.github.io/<repo>/`, and the owner makes the two decisions that publish it.**

| Step | Who |
|---|---|
| install, write, build, check, open a pull request | Claude or a contributor |
| turn Pages on (once), with GitHub Actions as the source | the owner |
| merge to `main` | the owner |
| set the repository's website to the tutorial | the owner |

note:
- Source: `skills/repo-tutorial/SKILL.md` Stop and ask the owner before; `references/hosting.md` sections 1, 2 and 5.

---

## F4 · Honest State

| Gap | Where it is recorded |
|---|---|
| The workflow cannot turn Pages on; until the owner does, deploys are skipped | `references/hosting.md` section 2 |
| Pull requests are checked but not previewed: there is no published copy of a branch | `references/hosting.md` section 3 |

**Next**: how to change repo-tutorial itself.

---

<!-- SECTION F5, CONTRIBUTING -->
<!-- .slide: id="f5--contributing" -->

# F5 · Contributing

**Nav**: [← F4](#f4--publishing) · [⇤ TOC](#table-of-contents) · [⇅ Landing fork](#landing-fork) · [F6 →](#f6--conclusion)

Setting up, the rules every change is held to, and how a release happens.

note:
- Source: `CONTRIBUTING.md`, `docs/releasing.md`.

---

## Setup

**A working copy needs uv and Node 22.12; the checks are the same ones CI runs.**

```bash
git clone https://github.com/reh3376/repo-tutorial && cd repo-tutorial
uv sync
uv run ruff check && uv run ruff format --check
uv run pytest
cd skills/repo-tutorial/assets/tutorial-forge && npm ci && npm test && cd -
```

note:
- Source: `CONTRIBUTING.md` Before a pull request.

---

## The Rules That Bind

**One change per pull request, with its test and both descriptions updated.**

- A new content rule needs a test that breaks the valid fixture in exactly that way, and Forge's deck must still pass.
- `SKILL.md` and `references/` (for Claude) and the README (for people) change together.
- The builder changes only in its own pull request, with `tests/builder.sha256` updated.
- No em dashes in documentation or decks.

note:
- Source: `CONTRIBUTING.md` What a pull request should hold.

---

## Releasing

**A release is a pull request that raises the version; merging it tags and publishes the release.**

The version lives in `pyproject.toml`, `.claude-plugin/plugin.json` and `tutorial.py`, and a test fails if they differ. The Release workflow attaches the skill as a zip for the Claude apps.

note:
- Source: `docs/releasing.md`; `tests/test_release.py` (`test_versions_agree`).

---

## F5 Recap → F6

- Every check runs locally the same way it runs in CI.
- Tests protect the builder, the checker's rules and the versions.
- Releases happen by merging, never by hand.

**Next**: where to go from here.

---

<!-- SECTION F6, CONCLUSION -->
<!-- .slide: id="f6--conclusion" -->

# F6 · Conclusion

**Nav**: [← F5](#f5--contributing) · [⇤ TOC](#table-of-contents) · [⇅ Landing fork](#landing-fork)

Where to read further.

note:
- Source: `README.md` Contents.

---

## Where to Go Next

| To… | Read |
|---|---|
| set it up | `README.md`, Start here |
| see what Claude is told | `skills/repo-tutorial/SKILL.md` |
| write a deck by hand | `skills/repo-tutorial/references/content-standard.md` |
| see a large tutorial in the standard | `https://reh3376.github.io/forge/` |

End of the path. **[Return to the landing fork ↑](#landing-fork)** · **[Continue to the End User path ↓](#end-user-path)**

note:
- Natural final question time.

---
<!-- END USER PATH -->
<!-- .slide: id="end-user-path" -->

# U1 · Start Here

**Nav**: [⇤ TOC](#table-of-contents) · [⇅ Landing fork](#landing-fork) · [U2 →](#u2--getting-a-tutorial)

This track is for anyone who wants a tutorial like this one for their own repository. No code. It is complete on its own.

| Section | What it gives |
|---|---|
| [U1 Start Here](#end-user-path) | what you get and what it needs |
| [U2 Getting a Tutorial](#u2--getting-a-tutorial) | what to ask Claude, and what Claude asks you |
| [U3 Reading and Publishing It](#u3--reading-and-publishing) | the page, putting it live, keeping it true |
| [U4 Where to Go Next](#u4--where-to-go-next) | where to read further |

note:
- The dev path (F1 to F6) covers the same skill for the people who change it.

---

## What You Get and What It Needs

**You get a page like this one, at your repository's own address, rebuilt whenever its source changes.**

- Two tracks, one for people who build on your code and one for people who use what it does.
- A sidebar, diagrams you can zoom, a glossary, and the sources of every claim.
- It needs: a repository on GitHub that can use Pages, Python 3.12, Node 22.12 and git on the computer that builds it, and Claude Code (or a person following the README).

note:
- Source: `README.md` What you get and What you need first.

---

<!-- .slide: id="u2--getting-a-tutorial" -->

# U2 · Getting a Tutorial

**Nav**: [← U1](#end-user-path) · [⇤ TOC](#table-of-contents) · [⇅ Landing fork](#landing-fork) · [U3 →](#u3--reading-and-publishing)

What to ask for, what to give Claude, and what it will ask you.

note:
- Source: `README.md` Use it with Claude.

---

## Asking for One

**Install the plugin once, then ask in plain words from inside the repository.**

```bash
claude plugin marketplace add reh3376/repo-tutorial
claude plugin install repo-tutorial@repo-tutorial
```

Then ask: *"Build an onboarding tutorial for this repository and get it ready to publish on GitHub Pages."*

Tell Claude who the two audiences are, where the project's decisions and plans are written down, and anything that must stay off a public page.

note:
- Source: `README.md` Start here and What to give Claude.

---

## What Claude Asks You

**Claude asks before the two things that are yours to decide: what the tutorial covers, and putting it live.**

- It shows the planned sections of both tracks before writing them.
- It asks about any fact it cannot find written down, instead of guessing.
- It prepares everything for publishing, then asks you to turn Pages on and merge.

note:
- Source: `README.md` What Claude will ask you; `skills/repo-tutorial/SKILL.md` Stop and ask the owner before.

---

<!-- .slide: id="u3--reading-and-publishing" -->

# U3 · Reading and Publishing It

**Nav**: [← U2](#u2--getting-a-tutorial) · [⇤ TOC](#table-of-contents) · [⇅ Landing fork](#landing-fork) · [U4 →](#u4--where-to-go-next)

How to use the page, how to put it live, and how it stays right.

note:
- Source: `README.md` Publish it and Keeping it up to date.

---

## Using the Page

**Everything is on one page; the sidebar and the glossary are how you move around it.**

- Click any entry in the left sidebar to jump to it; the entry for where you are stays highlighted.
- Hover a diagram for its toolbar: zoom, reset and full screen. Scroll to zoom, drag to move.
- Click a dotted acronym to see what it stands for; **← Return to Previous** takes you back.
- Open **Speaker notes** under a slide to see where its facts come from.

note:
- Source: `skills/repo-tutorial/references/builder.md` section 6.

---

## Putting It Live

**Two steps by the owner, once: turn Pages on, then merge.**

1. In the repository on GitHub: **Settings**, **Pages**, **Source: GitHub Actions**.
2. Merge the tutorial's pull request into `main`. After a minute or two the page is at `https://<owner>.github.io/<repo>/`.

After that, every change to the tutorial that reaches `main` republishes it. Ask Claude to *"update the tutorial for this change"* whenever the code changes something the tutorial says.

note:
- Source: `README.md` Publish it; `skills/repo-tutorial/references/hosting.md` sections 2 and 4.

---

## What Exists Today · Honest

| You might expect | Today |
|---|---|
| a menu for the contents on a phone | not yet: the sidebar hides on narrow screens |
| Windows support | not tested |
| Claude checking that every claim is true | no: Claude cites sources, but a person should read the page before it goes live |

**Next**: where to read further.

---

<!-- .slide: id="u4--where-to-go-next" -->

# U4 · Where to Go Next

**Nav**: [← U3](#u3--reading-and-publishing) · [⇤ TOC](#table-of-contents) · [⇅ Landing fork](#landing-fork)

| To find… | Document |
|---|---|
| setup, step by step | `README.md` |
| a large tutorial in the same standard | `https://reh3376.github.io/forge/` |
| how a tutorial is organised | `skills/repo-tutorial/references/content-standard.md` |
| how to ask for a change or report a problem | the repository's Issues page |

End of the path. **[Return to the landing fork ↑](#landing-fork)** · **[Start the Software Dev path ↑](#f1--opening)**

note:
- The end-user path is complete by design: nothing above sends the reader into the dev path.
