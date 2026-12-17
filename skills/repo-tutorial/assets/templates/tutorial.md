---
title: PROJECT Tutorial
---

# PROJECT

## TODO one-line definition of what PROJECT is

Onboarding tutorial · two tracks from one landing fork · software-dev / contributor onboarding and an end-user overview.

`Last verified: TODO YYYY-MM-DD` against the repository `OWNER/REPO` at TODO (commit or pull request) on branch `main`. Both tracks are reviewed against each change that alters a claim they make, and this date moves with each update.

**Companions**: [`README.md`](https://github.com/OWNER/REPO/blob/main/README.md) · TODO link each key project document the same way

note:
- Every substantive claim in this deck traces to a companion document or to shipped code; each slide's note names its sources.
- Where something is not built yet, the deck says so. The "Honest State" slides exist for that reason.
- The page is generated from `docs/tutorial.md` by tutorial-forge (`scripts/tutorial-forge/`); edit the source, not the HTML.

---

<!-- .slide: id="landing-fork" -->

## The Two Paths

Two walkthroughs branch from here.

| | **Software Dev / Contributor Onboarding** | **End User Overview** |
|---|---|---|
| **For** | TODO engineers and technical PMs who will build on or inside PROJECT | TODO the people who will use or run PROJECT |
| **Depth** | ~TODO min, engineering-dense, code pointers throughout | ~TODO min, plain language, no code required |
| **Covers** | TODO the topics of F1 to F4, comma-separated | TODO the topics of U1 to U3, comma-separated |
| **Next** | Continue below ↓ (Contents → F1 Opening) | [Jump to the End User path →](#end-user-path) |

note:
- The dev path is the default: keep scrolling. The end-user path is complete on its own and never sends a user into the dev path for a topic.
- The left-margin sidebar lists every section and every diagram; clicking an acronym jumps to the glossary at the end, and a "Return to Previous" button returns to the place left.

---

<!-- .slide: id="table-of-contents" -->

## Table of Contents

**Software Dev Path**: **[F1 Opening](#f1--opening)** → **[F2 TODO Component](#f2--component)** → **[F3 Contributing](#f3--contributing)** → **[F4 Conclusion](#f4--conclusion)**

**End User Path**: **[U1 Start Here](#end-user-path)** → **[U2 TODO How It Works for You](#u2--how-it-works)** → **[U3 Where to Go Next](#u3--where-to-go-next)**

| § | Section | Target | What the reader leaves with |
|---|---|---:|---|
| [F1](#f1--opening) | Opening: definition, why it exists, vocabulary, the finished system, honest state, the key documents | ~15 min | the shape of PROJECT and how to read its documents |
| [F2](#f2--component) | TODO one component: what it is, why, how it works, honest state | ~10 min | TODO |
| [F3](#f3--contributing) | Contributing: setup, the workflow, the rules that bind, when to ask | ~10 min | how to land a change |
| [F4](#f4--conclusion) | Conclusion: honest state, what comes next, where to go | ~5 min | where to go from here |
| [U1](#end-user-path) | Start Here: what PROJECT is for and who this track serves | ~5 min | TODO |
| [U2](#u2--how-it-works) | TODO the user's view of how it works | ~10 min | TODO |
| [U3](#u3--where-to-go-next) | Where to go next | ~2 min | where to find more and how to ask for a change |

Use the left-margin sidebar for section and diagram navigation.

note:
- TODO name the headline section and the natural pauses.

---

<!-- SECTION F1, OPENING -->
<!-- .slide: id="f1--opening" -->

# F1 · Opening

**Nav**: [⇤ TOC](#table-of-contents) · [⇅ Landing fork](#landing-fork) · [F2 →](#f2--component)

What PROJECT is, why it exists, the words a reader needs first, what the finished system looks like, where it honestly stands today, and how to read its documents.

note:
- Source: TODO `README.md`, `docs/…`.

---

## What PROJECT Is

**TODO one bold sentence: PROJECT is …**

- TODO the facts that make the sentence true, one per bullet.
- TODO
- TODO

note:
- Source: TODO.

---

## The Finished System

**TODO one bold sentence on how the parts fit together.**

```mermaid
flowchart TD
  A["TODO input"] -->|sends| B["TODO core"]
  B -->|stores| C["TODO storage"]
  B -->|serves| D["TODO user interface"]
```

| Part | Role |
|---|---|
| TODO core | TODO |
| TODO storage | TODO |

note:
- Source: TODO.

---

## Where PROJECT Is Today · Honest

| Works today | Not built yet | Backlog |
|---|---|---|
| TODO | TODO | TODO item id |

note:
- Source: TODO status document or backlog.

---

## F1 Recap → F2

- TODO what the reader should now hold, one bullet each.

**Next**: TODO one line handing off to F2.

---

<!-- SECTION F2, COMPONENT -->
<!-- .slide: id="f2--component" -->

# F2 · TODO Component

**Nav**: [← F1](#f1--opening) · [⇤ TOC](#table-of-contents) · [⇅ Landing fork](#landing-fork) · [F3 →](#f3--contributing)

TODO one paragraph: what this section covers and what the reader can do after it.

note:
- Source: TODO.

---

## How TODO Component Works

**TODO the mechanism in one bold sentence.**

```mermaid
flowchart TD
  X["TODO step one"] -->|validates| Y["TODO step two"]
  Y -->|writes| Z["TODO result"]
```

**The invariant**: TODO the one rule that must survive every refactor.

note:
- Source: TODO `path/to/file` (`Symbol`).

---

## F2 · Honest State

| Gap | Backlog |
|---|---|
| TODO what is not built or not true yet | TODO item id |

**Next**: how to land a change.

---

<!-- SECTION F3, CONTRIBUTING -->
<!-- .slide: id="f3--contributing" -->

# F3 · Contributing

**Nav**: [← F2](#f2--component) · [⇤ TOC](#table-of-contents) · [⇅ Landing fork](#landing-fork) · [F4 →](#f4--conclusion)

Setting up, the workflow from branch to merge, the rules every change is held to, and when to stop and ask.

note:
- Source: TODO `CONTRIBUTING.md`, CI workflows.

---

## Setup

**TODO the one-line summary of what a working environment needs.**

```bash
# TODO the exact commands, copy-paste ready
```

note:
- Source: TODO.

---

## F3 Recap → F4

- TODO

**Next**: where PROJECT stands and where to go from here.

---

<!-- SECTION F4, CONCLUSION -->
<!-- .slide: id="f4--conclusion" -->

# F4 · Conclusion

**Nav**: [← F3](#f3--contributing) · [⇤ TOC](#table-of-contents) · [⇅ Landing fork](#landing-fork)

The honest state of the whole, what comes next, and where to go.

note:
- Source: TODO.

---

## Where to Go Next

| To… | Read |
|---|---|
| TODO see what exists today | TODO `docs/…` |
| TODO pick up an item | TODO backlog |

End of the path. **[Return to the landing fork ↑](#landing-fork)** · **[Continue to the End User path ↓](#end-user-path)**

note:
- Natural final Q&A anchor.

---
<!-- END USER PATH -->
<!-- .slide: id="end-user-path" -->

# U1 · Start Here · The End User Overview

**Nav**: [⇤ TOC](#table-of-contents) · [⇅ Landing fork](#landing-fork) · [U2 →](#u2--how-it-works)

This track is for TODO the people who will use or run PROJECT. No code. Plain language. It is complete on its own.

| Section | What it gives |
|---|---|
| [U1 Start Here](#end-user-path) | what PROJECT is for and what it is not |
| [U2 TODO How It Works for You](#u2--how-it-works) | TODO |
| [U3 Where to Go Next](#u3--where-to-go-next) | documents, asking for a change, returning to the fork |

note:
- The dev path (F1 to F4) covers the same system for engineers. Nothing here depends on it.

---

<!-- .slide: id="u2--how-it-works" -->

# U2 · TODO How It Works for You

**Nav**: [← U1](#end-user-path) · [⇤ TOC](#table-of-contents) · [⇅ Landing fork](#landing-fork) · [U3 →](#u3--where-to-go-next)

TODO one paragraph in plain words.

note:
- Source: TODO.

---

## TODO A Task the User Does

TODO one sentence of context.

- TODO do this, and you see that.
- TODO if that looks wrong, do this.

note:
- Source: TODO.

---

## What Exists Today · Honest

| What a user might expect | Today |
|---|---|
| TODO | TODO built, or not yet (backlog item) |

**Next**: where to find more.

---

<!-- .slide: id="u3--where-to-go-next" -->

# U3 · Where to Go Next

**Nav**: [← U2](#u2--how-it-works) · [⇤ TOC](#table-of-contents) · [⇅ Landing fork](#landing-fork)

| To find… | Document |
|---|---|
| TODO read what PROJECT is | TODO `README.md` |
| TODO ask for a change or report a problem | TODO issues or backlog |

End of the path. **[Return to the landing fork ↑](#landing-fork)** · **[Start the Software Dev path ↑](#f1--opening)**

note:
- The end-user path is complete by design: nothing above sends the reader into the dev path for a topic.
