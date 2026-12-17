# The builder: tutorial-forge

This file describes the builder bundled with this skill (`assets/tutorial-forge/`, version 1.1.0) so you can author for it and diagnose it. You never implement, port, restyle or edit it: `tutorial.py init` copies it into the repository as `scripts/tutorial-forge/`, and `tutorial.py upgrade` replaces that copy. Its code is byte-identical to the builder that produces `https://reh3376.github.io/forge/`, and the repository's tests hold it to a recorded hash of every code file. Its `package-lock.json` takes dependency security updates.

## 1. Pipeline

`node scripts/tutorial-forge/cli.mjs build --config tutorial.config.json` runs:

1. Load the JSON config. Every relative path resolves against the config file's directory, not the current directory.
2. Preflight: fail with a named message if the deck, CSS, viewer, the highlight.js theme or the Mermaid runtime is missing.
3. **Delete and recreate `config.output`.** The output directory is wiped on every build. Never point it at anything else.
4. Read the deck. Strip a leading YAML front matter block (unless `stripFrontmatter` is `false`). Rewrite `./assets/` to `assets/`.
5. Acronym pass (section 3).
6. Split the deck on lines that are exactly `---` into sections. In each section: attach any pin to its first heading (section 5.1), move a `note:` block into a collapsible `<details>`, and replace each `` ```mermaid `` block with a placeholder.
7. Join the sections with `<hr class="slide-break" />` and convert the markdown to HTML (`marked` 13, GitHub-flavoured, no forced line breaks).
8. Append the glossary for every acronym that appeared.
9. Render each Mermaid block to SVG in headless Chromium, write `assets/svg/mermaid-NN.svg`, and replace its placeholder with `<figure id="diagram-NN" class="svg-figure" tabindex="0">` around an `<img>`.
10. Resolve heading ids: pinned headings first, then every other heading gets an auto-slug (5.5.1).
11. Build the sidebar from headings and figures (6.2) and the scroll-sync script.
12. Write `index.html`, copy the CSS, code theme, viewer, any `assetsDir` contents and the favicon, and write `SOURCE_SHA256.txt`.

Success ends with `[tutorial-forge] DONE: N files, X.XX MB total`. Any `WARNING` line is a defect in the deck: fix it.

Exit codes: `0` success; `1` fatal (missing file, Mermaid parse error), printed as `[tutorial-forge] FATAL: ...`; `2` bad arguments or an unreadable config.

## 2. Output

```
build/tutorial-static/
├── index.html                    the whole tutorial
├── favicon.ico                   config.iconPath, or the tool's default
├── SOURCE_SHA256.txt             deck, CSS and viewer hashes (drift breadcrumb)
└── assets/
    ├── css/slides-overrides.css  the page theme (templates/default.css)
    ├── css/zenburn.min.css       code theme from highlight.js
    ├── js/svg-viewer.js          the diagram viewer, the only script file
    └── svg/mermaid-NN.svg        one per Mermaid block, numbered from 01
```

No Mermaid runtime, no framework and no external request ships with the page. The page works from any static host, a file share or a zip.

## 3. Acronyms and the glossary

- The dictionary is `defaults/acronyms.json` (about 50 common terms), plus `acronyms.extra`, minus `acronyms.disabled`.
- The first `expandCount` uses of each acronym become `Expansion (ACRONYM)`. Every later use becomes a link to its glossary entry.
- Existing `Expansion (ACRONYM)` text, and the title form `ACRONYM: Expansion`, count toward the budget, so rebuilding never expands twice.
- Never matched inside fenced code, inline code, HTML tags, link URLs, or lines that are only an HTML comment. Longest key wins, so `FACTS` is never read as `FA`.
- The glossary is appended as the last section (`<section id="glossary">`, heading id `glossary-top`, entries `glossary-<acronym in lower case>`), listing only acronyms the deck uses.
- When the URL fragment points into the glossary, a floating **← Return to Previous** button appears at the top right; it goes back in the browser history.

## 4. Configuration

The fields (all paths relative to the config file):

| Field | Default | Rule for this standard |
|---|---|---|
| `deck` | required | `docs/tutorial.md` |
| `output` | required | `build/tutorial-static` |
| `title` | `Tutorial` | `<Project> Tutorial`; the browser tab text |
| `iconPath` | the tool's favicon | the project's `.ico` if it has one |
| `cssPath`, `svgViewerPath` | the tool's own | **do not set** |
| `assetsDir` | none | only for hand-drawn SVGs |
| `stripFrontmatter` | `true` | leave |
| `acronyms.expandCount` | `2` | **`1`**, as the reference: define once, link afterwards |
| `acronyms.extra` | none | every project and domain acronym the deck uses, `"KEY": "Expansion"` |
| `acronyms.disabled` | none | project names that look like acronyms, and defaults whose meaning collides with this project (Forge disables `Forge`, `CMS`, `FT`) |
| `acronyms.glossary` | enabled, label `Glossary` | leave enabled |
| `mermaid.theme` | `default` (light) | leave: diagrams sit on white figure frames |
| `mermaid.skipRender` | `false` | never `true` for a real build |
| `toc.enabled` | `true` | leave: the sidebar is required |
| `toc.minLevel`, `toc.maxLevel` | `1`, `2` | leave: H1 and H2 in the sidebar |
| `toc.label`, `toc.graphs.label` | `Contents`, `Graphs` | leave |

A default applies when a field is absent, null or falsy.

## 5. Authoring syntax the tool understands

### 5.1 Sections, headings and pins

- A line that is exactly `---` ends a section. It renders as a faint dashed rule.
- Every heading gets an `id`. A **pin** sets it explicitly: put `<!-- .slide: id="my-id" -->` on its own line in a section, and the first heading after it in that section (outside fenced code) gets `id="my-id"`, whatever the heading text says. Pin ids must be unique.
- Without a pin, the id is an auto-slug of the heading text: lower case, punctuation removed, spaces to `-`, with `-2`, `-3` added for repeats. Auto-slugs change when the wording changes.
- **Rule: every heading that anything links to must be pinned.** That includes every section opener and every slide named in the table of contents or a navigation line.
- A pin with no heading after it in its section is dropped with a `WARNING`.

### 5.2 Speaker notes

A line that is exactly `note:` starts the section's speaker notes, which run to the end of the section. They render as a collapsed **Speaker notes** box at the end of the slide. Put sources and presenter cues there (`content-standard.md` section 7).

### 5.3 Diagrams

- Write a fenced block with the language `mermaid`. It is rendered at build time with Mermaid 12 (light theme, curved edges, HTML labels, 15 px font) and shown in the viewer (6.3).
- The tool quotes `[labels]` containing `( ) / &` and turns `<br/>` into a line break. Quote labels yourself anyway: `A["Label (with parens)"]`.
- Prefer `flowchart TD`. A wide `LR` chart scales down until its text is unreadable.
- Keep a diagram under about 20 nodes; split larger ones across slides.
- A Mermaid parse error stops the build and prints the block's source. Fix the source; never skip rendering.

### 5.4 Hand-drawn SVGs

To give your own SVG the viewer, write it as HTML in the deck and put the file in `<assetsDir>/svg/`:

```html
<figure class="svg-figure" tabindex="0" aria-label="My diagram">
  <img src="assets/svg/my-diagram.svg" alt="My diagram" />
</figure>
```

It gets `id="figure-NN"` and a sidebar entry. Plain markdown images are not put in the viewer.

### 5.5 Everything else

Standard GitHub-flavoured markdown: tables, lists, block quotes, fenced code with a language tag (coloured by the bundled theme), inline HTML. HTML comments on their own line are invisible in the output; the reference uses them as section markers (`<!-- SECTION F2, THE CONTRACT -->`).

---

## 6. What the reader sees

All of this comes from the copied tool. Listed so you can check the result (`troubleshooting.md` section 3).

### 6.1 Page

- One dark page (`#0f1419` background, `#e6e9ef` text, `#60a5fa` accent), system sans-serif at 18 px with 1.65 line height, content up to 1400 px wide.
- Headings are large and bold (H1 2.4 em, H2 1.8 em). Tables have a shaded header row and a hover highlight. Block quotes have an accent bar. Code sits on a darker panel with the Zenburn theme.
- Sections are separated by faint dashed rules.
- Below 880 px the text drops to 16 px with tighter padding.

### 6.2 Sidebar

- On viewports 980 px and wider, a fixed 260 px left column with its own scroll. Hidden below 980 px.
- A **Contents** list of every H1 (bold) and H2 (indented), labelled with the heading text.
- A **Graphs** list of every diagram, numbered `01.`, `02.`, … and labelled with the nearest heading above it.
- The entry for the section at the top of the window is highlighted (accent bar and colour) and kept in view as the reader scrolls.

### 6.3 Diagram viewer

- Each diagram sits in a white frame `min(70vh, 820px)` tall, fitted to the frame.
- Hovering shows a toolbar (`+`, `−`, `⟲` reset, `⛶` fullscreen) and the hint "scroll to zoom · drag to pan · dbl-click to reset".
- Wheel zooms at the cursor (1× to 10×), drag pans, double-click resets, two-finger pinch zooms on touch screens.

### 6.4 Glossary and acronyms

- Later uses of an acronym have a dotted underline and link to the glossary.
- The glossary is a two-column list at the very end. The **← Return to Previous** button appears there when the reader arrived by a link.

## 7. Installing in a restricted environment

`npm ci` downloads Chrome for Puppeteer (about 150 MB, once). `tutorial.py doctor` reports which browser a build will use. Where that download is blocked but Chrome or Chromium is installed, skip the download and point Puppeteer at the installed browser:

```bash
cd scripts/tutorial-forge
PUPPETEER_SKIP_DOWNLOAD=true npm ci
cd ../..
PUPPETEER_EXECUTABLE_PATH=/usr/bin/google-chrome make sync-tutorial-embed
```

This is how the byte-identical reference build was made. On a Mac, the path is `/Applications/Google Chrome.app/Contents/MacOS/Google Chrome`. If neither a download nor a local browser is available, the tool cannot render diagrams; stop and tell the owner. Never set `mermaid.skipRender` to get past it: that leaves placeholder text where the diagrams belong.
