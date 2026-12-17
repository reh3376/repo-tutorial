---
title: Widget API Tutorial
---

# Widget API

## A small service that stores widgets and serves them over HTTP

Onboarding tutorial · two tracks from one landing fork · software-dev / contributor onboarding and an end-user overview.

`Last verified: 2026-12-16` against the repository `acme-co/widget-api` at commit `abc1234` on branch `main`.

**Companions**: [`README.md`](https://github.com/acme-co/widget-api/blob/main/README.md)

note:
- Every claim traces to a companion document or to shipped code.

---

<!-- .slide: id="landing-fork" -->

## The Two Paths

| | **Software Dev / Contributor Onboarding** | **End User Overview** |
|---|---|---|
| **For** | engineers | people who call the API |
| **Next** | Continue below ↓ | [Jump to the End User path →](#end-user-path) |

---

<!-- .slide: id="table-of-contents" -->

## Table of Contents

**Software Dev Path**: **[F1 Opening](#f1--opening)** → **[F2 Contributing](#f2--contributing)**

**End User Path**: **[U1 Start Here](#end-user-path)** → **[U2 Where to Go Next](#u2--where-to-go-next)**

---

<!-- SECTION F1, OPENING -->
<!-- .slide: id="f1--opening" -->

# F1 · Opening

**Nav**: [⇤ TOC](#table-of-contents) · [⇅ Landing fork](#landing-fork) · [F2 →](#f2--contributing)

What the service is and where it stands.

note:
- Source: `README.md`.

---

## What Widget API Is

**Widget API stores widgets in Postgres and serves them as JSON.**

```mermaid
flowchart TD
  A["Client"] -->|calls| B["API"]
  B -->|stores| C["Postgres"]
```

note:
- Source: `cmd/server/main.go`.

---

## F1 · Honest State

| Gap | Backlog |
|---|---|
| No authentication yet | #12 |

**Next**: how to land a change.

---

<!-- .slide: id="f2--contributing" -->

# F2 · Contributing

**Nav**: [← F1](#f1--opening) · [⇤ TOC](#table-of-contents) · [⇅ Landing fork](#landing-fork)

How to land a change.

note:
- Source: `CONTRIBUTING.md`.

---

<!-- .slide: id="end-user-path" -->

# U1 · Start Here

**Nav**: [⇤ TOC](#table-of-contents) · [⇅ Landing fork](#landing-fork) · [U2 →](#u2--where-to-go-next)

For people who call the API.

note:
- Source: `docs/api.md`.

---

## What Exists Today · Honest

| Expected | Today |
|---|---|
| Authentication | not yet (#12) |

---

<!-- .slide: id="u2--where-to-go-next" -->

# U2 · Where to Go Next

**Nav**: [← U1](#end-user-path) · [⇤ TOC](#table-of-contents) · [⇅ Landing fork](#landing-fork)

| To find… | Document |
|---|---|
| the API reference | `docs/api.md` |

note:
- Source: `docs/`.
