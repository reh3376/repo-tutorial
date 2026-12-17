---
name: repo-tutorial
description: Build, update and publish the onboarding tutorial for a code repository, the way https://reh3376.github.io/forge/ is built - one static page with a contributor track and an end-user track, a contents sidebar, pre-rendered Mermaid diagrams, a glossary and sources in speaker notes, checked in CI and hosted on GitHub Pages at https://OWNER.github.io/REPO/. Use whenever the user asks for a tutorial, onboarding guide, walkthrough or docs site for a repository, asks to set up, rebuild, check, fix, upgrade or publish one, or says a repository's tutorial is out of date after changes. Not for slide decks or meeting prep books, and not for API reference generators.
---

# Repository tutorial (repo-tutorial)

A tutorial is one markdown file in the repository (`docs/tutorial.md`) that a bundled builder turns into one static page, checked by three scripts and published to GitHub Pages by a workflow. You never hand-write the page and never edit the builder. You run `tutorial.py` to install everything, then you research the repository and write the deck to the content standard, then you check, and the owner publishes.

The worked reference is `https://reh3376.github.io/forge/` (source: `docs/tutorial.md` in `reh3376/forge`). Its builder code is the one in `assets/tutorial-forge/`, byte for byte.

## What is in this skill

```
SKILL.md                      this file
scripts/tutorial.py           init, upgrade, status, doctor, lint (Python 3.12+, stdlib only)
scripts/check_tutorial_content.py   the content standard as a program (also copied into the repo)
scripts/check_tutorial_build.py     checks the built page (copied into the repo)
scripts/verify_tutorial_embed.py    drift gate: the build matches its sources (copied into the repo)
assets/tutorial-forge/        the builder (Node 22.12+, Puppeteer, Mermaid); copied to scripts/tutorial-forge/
assets/templates/             tutorial.config.json, tutorial.md (starter deck), Makefile.tutorial,
                              gitignore.txt, deploy-tutorial.yml
references/content-standard.md   how the deck is organised and written; the checker's rules (read before writing)
references/hosting.md            GitHub Pages: the URL convention, enabling Pages, the workflow, first deploy
references/builder.md            what the builder does, the config, authoring syntax, what the page looks like
references/troubleshooting.md    verification commands, browser and live checks, every common failure
```

Below, `<skill>` is the folder this file is in. Run every command from the target repository's root.

## Stop and ask the owner before

- **Writing the slides.** Show the planned table of contents first: the sections of each track with one line on what the reader leaves with. A wrong section list is expensive to redo.
- **Enabling GitHub Pages**, **making a repository public**, **pushing to or merging into `main`**, and **changing repository settings** (the About website). These publish to the internet or change what others see. Prepare everything, then ask, naming the exact command.
- **Changing the builder, the CSS or the viewer.** The answer is no unless the owner asks for it as its own task.

Everything else (installing into the working tree, writing the deck, building, checking, committing on a branch if the session allows it) you do without asking.

## Build a tutorial (a repository that has none)

1. **Check the tools.** `python3 <skill>/scripts/tutorial.py doctor`. It needs Node 22.12+, npm, Python 3.12+ and git; a browser comes with `npm ci`. Fix what it reports, asking before installing anything on the user's computer. If the Chrome download is blocked, see `references/builder.md` section 7.
2. **Install.** `python3 <skill>/scripts/tutorial.py init [--title "<Project name>"]`. It copies the builder and the three check scripts, and writes `tutorial.config.json`, the starter `docs/tutorial.md`, Makefile targets, `.gitignore` lines and `.github/workflows/deploy-tutorial.yml`. It never overwrites an existing deck, config, workflow or Makefile target; read its report. Then `cd scripts/tutorial-forge && npm ci && npm test && cd ../..` (9 pass).
3. **Prove the starter builds.** `make check-tutorial`. The build and the build checks pass; the content check fails only on the starter's `TODO` placeholders. That is expected.
4. **Research** the repository: README, every document under `docs/`, decision records, backlog and roadmap, `CLAUDE.md` or `AGENTS.md`, the code's layout and entry points, CI, what is shipped and what is planned. Note where each fact comes from; the deck cites it.
5. **Read `references/content-standard.md` in full.** Then draft the table of contents for both tracks and **show it to the owner** (stop point).
6. **Write `docs/tutorial.md`.** Replace the starter section by section: the title slide (with the `Last verified` line and Companions), the landing fork, the table of contents, F1 to Fn, U1 to Un. Fill `acronyms.extra` and `acronyms.disabled` in `tutorial.config.json` for the project's terms. After each section run `make check-tutorial` and fix every error. No em dashes. Every content slide gets a `note:` with its sources.
7. **Look at the page.** `make serve-tutorial`, then walk `references/troubleshooting.md` section 3 at a viewport 980 px or wider: sidebar, both fork links, every Nav link, every diagram, the glossary button. If you cannot drive a browser, list this for the user to do.
8. **Wire publishing.** Keep the workflow `init` wrote (read `references/hosting.md` section 3 if the repository is not on the conventions). Add the tutorial link to `README.md`. Then **stop and ask** the owner to: enable Pages (`gh api -X POST repos/<owner>/<repo>/pages -f build_type=workflow`), merge to `main`, and set the About website. `tutorial.py status` prints the URL.
9. **After the deploy**, run the live checks in `references/troubleshooting.md` section 4.
10. **Report** (format below).

## Update a tutorial (it exists, and the repository changed)

1. `python3 <skill>/scripts/tutorial.py status`. If the builder or check scripts differ from this skill's copies, run `tutorial.py upgrade` (it keeps the deck and config, and says what it replaced), then `npm ci` if it reports a `package.json` change.
2. Find what changed since the `Last verified` line: `git log --oneline <that commit>..HEAD`, merged pull requests, changed docs. List every claim in the deck those changes touch, in both tracks: honest-state tables, "not built yet" statements, commands, file paths, numbers, diagrams.
3. Edit those slides, keeping their sources in the notes current, and move the `Last verified` line to the new commit or pull request.
4. `make check-tutorial` until it passes; look at the changed slides in a browser.
5. The update rides in the same pull request as the code change when there is one. Report as below.

If an existing deck predates the standard (it fails many content checks, or uses a different section scheme), say so and ask whether to bring it up to the standard before doing a large rewrite.

## Rules that do not bend

- The builder, CSS and viewer are copied, never edited. `tutorial.py status` must report the builder "matches the bundled copy". Never set `cssPath`, `svgViewerPath`, `mermaid.skipRender` or turn the sidebar or glossary off.
- Every fact comes from the repository or the owner. If a fact is not written down, ask; do not invent it. Present tense only for what is shipped; planned work names the backlog item that owns it.
- The build output (`build/tutorial-static/`) is never committed; CI rebuilds it.
- Done means: `npm test` 9 pass, `make check-tutorial` passes with 0 content errors (aim for 0 warnings), the page has been looked at, and the live checks pass after deploy.

## Report

Tell the user, briefly:

- The URL it will be (or is) published at, and whether it is live yet.
- The sections of each track, one line each.
- The check results: `npm test`, build, drift, build checks, content checks (errors and warnings).
- What you looked at in a browser, and what you could not.
- Any fact you could not confirm and left out or marked.
- What is waiting on the owner: enabling Pages, merging, the About website.
