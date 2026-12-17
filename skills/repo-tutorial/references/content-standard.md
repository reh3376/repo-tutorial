# Content standard

This is what makes a tutorial read like the reference, `https://reh3376.github.io/forge/`. `check_tutorial_content.py` enforces the parts a program can check (section 12); the rest is on the writer. The reference deck (`reh3376/forge`, `docs/tutorial.md`) is about 3,200 lines: about 145 slides, 26 diagrams, 25 pins and a note on nearly every slide. A smaller project needs fewer slides, not a different shape. `assets/templates/tutorial.md` (written to `docs/tutorial.md` by `tutorial.py init`) is a skeleton in this shape: it builds and passes the build checks, and passes the content checks once its TODO placeholders are written.

## 1. Two tracks from one landing fork

The tutorial serves two audiences, each completely, without sending either into the other's track:

| | Track F · Software Dev / Contributor Onboarding | Track U · End User Overview |
|---|---|---|
| **For** | engineers and technical project managers who will build on or inside the project | the people who will use, run or decide from what the project produces |
| **Tone** | engineering-dense; names files, packages, commands, contracts | plain language; no code needed; tasks, screens, outcomes |
| **Length** | the reference: about 100 minutes | the reference: about 50 minutes |
| **Section ids** | `F1`, `F2`, … | `U1`, `U2`, … |

Rename the tracks only if the owner asks. If the project truly has no end users distinct from its developers (a library, say), ask the owner whether to keep track U; do not drop it on your own.

## 2. Required order of the deck

| # | Slide or section | Pin | Required content |
|---|---|---|---|
| 1 | Front matter | none | `---` / `title: <Project> Tutorial` / `---`. Stripped by the build. |
| 2 | Title slide | none | `# <Project>`, then `## <one-line definition>`, then one line naming the two tracks; a `Last verified: <date>` line naming the repository, the commit or pull request and the branch it was checked against; a **Companions** line linking the project's key documents on GitHub; a note on how the deck is kept true |
| 3 | Landing fork | `landing-fork` | `## The Two Paths`; one sentence; a comparison table with rows **For**, **Depth**, **Covers**, **Next**; the dev path is the default ("Continue below ↓"), the end-user path is a link to `#end-user-path`; a note on using the sidebar and glossary |
| 4 | Table of contents | `table-of-contents` | `## Table of Contents`; one bold line per track listing its sections as links joined by ` → `; a table `§ \| Section \| Target \| What the reader leaves with` with a time estimate (`~15 min`) per section; "Use the left-margin sidebar for section and diagram navigation." |
| 5 | Track F sections | `f<N>--<slug>` | F1 Opening, then one section per major part of the system, then **Contributing**, then **Conclusion** (section 3) |
| 6 | Track U sections | U1 is `end-user-path`; others `u<N>--<slug>` | U1 Start Here, then the user's view of each part, then **Where to Go Next** (section 3) |
| 7 | Glossary | generated | nothing to write |

## 3. What the sections cover

**Track F (contributor)**, in this order:

1. **F1 · Opening**: what the project is (a bold one-sentence definition, then the facts that make it true), why it exists (the problem, in the owner's words where they exist), the vocabulary a reader needs before anything else, what the finished system looks like (a diagram), one piece of data or one request followed end to end, **where it is today · honest**, the key documents and how to read them, a tour of the repository layout, and a recap.
2. **One section per major component or concern**, ordered so each depends only on earlier ones. In the reference: the contract between parts, storage, governance, the hardware-facing module, modules and the user interface, context and decisions, security, time. For each: what it is, why it is built this way, how it works (diagram, interfaces, the invariant that must survive refactors), and its honest state.
3. **Contributing**: setting up a development environment, the workflow from branch to merge, the rules that bind every change, where things go, how to add the most common kind of extension, and when to stop and ask the owner.
4. **Conclusion**: the honest state of the whole, milestones, open decisions, and a "Where to go next" table. Ends with links back to the landing fork and on to the end-user track.

**Track U (end user)**, in this order:

1. **U1 · Start Here**: who this track is for, "no code, plain language, complete on its own", and a table of its sections with what each gives.
2. **One section per thing a user meets**: how data or work flows (in numbered steps), the parts they run or watch and how to tell they are healthy, the screens, roles and permissions, operations (running, backing up, upgrading), each with what exists today.
3. **Where to Go Next**: a `To find… \| Document` table, then links back to the landing fork and to the start of the dev track.

## 4. Anatomy of a section

Every section in either track has this shape:

```markdown
---

<!-- SECTION F2, THE CONTRACT -->
<!-- .slide: id="f2--the-contract" -->

# F2 · The Contract

**Nav**: [← F1](#f1--opening) · [⇤ TOC](#table-of-contents) · [⇅ Landing fork](#landing-fork) · [F3 →](#f3--storage)

One paragraph: what this section covers and what the reader will be able to do after it.

note:
- Source: `docs/ARCHITECTURE.md` §2, `proto/service.proto`.

---

## A Content Slide Title

**The conclusion of this slide in one bold sentence.**

Supporting bullets, a table or a diagram.

note:
- Source: `path/to/file.go` (`FunctionName`), `docs/decision-x.md`.

---

## F2 · Honest State

| Gap | Backlog |
|---|---|
| What is not built or not true yet, stated plainly | the backlog item that owns it |

**Next**: one line that hands off to the next section.
```

Rules:

- **Opener heading**: `# <ID> · <Title>` (the separator is a middle dot with a space either side). Pinned. Preceded by an HTML comment naming the section.
- **Navigation line** directly under every opener: `**Nav**:` then, separated by ` · `, `[← <previous ID>](#…)` (omit on the first section of a track), `[⇤ TOC](#table-of-contents)`, `[⇅ Landing fork](#landing-fork)`, `[<next ID> →](#…)` (omit on the last section of a track).
- **Content slides** are `##` headings. Each opens with its conclusion in bold, then supports it. Each ends with a `note:` block holding its sources.
- **Honest State** (`## <ID> · Honest State`): every component section in track F ends with one, a `Gap | Backlog` table. Track U has one honest slide per area where something a user would expect is missing (the reference: "What Exists Today · Honest", "Running a Site · Honest").
- **Recap** (`## <ID> Recap → <next ID>`): after any long section (the reference recaps F1 and F10), bullets of what the reader should now hold.
- **Hand-off**: the last slide of each section ends with `**Next**: <one line>`.
- A section may hold as many slides as the material needs. Each slide, table and diagram earns its place by telling the reader something the previous slide did not.

## 5. Slide types

| Type | Use | Shape |
|---|---|---|
| Definition | what a thing is | bold one-sentence definition, then 3 to 5 bullets of the facts behind it |
| Thesis or rationale | why it is this way | bold claim, then a two-column table (`X is built so that…` \| `which means`) or the alternatives rejected and why |
| Mechanism | how it works | a Mermaid diagram, then a table of the parts, then the one invariant in bold |
| End to end | one value or request through the whole system | a numbered list or a sequence diagram, each step naming the component |
| Reference table | many like things (commands, endpoints, files, roles) | one table, first column the name in code style |
| Operator task (track U) | how a user does something | one sentence of context, then the command with short expected output, or the screen and what to look for, or 3 bullets "do X, see Y" |
| Honest state | what is not there | `Gap \| Backlog` table |
| Recap | consolidation | 4 to 8 bullets, then `**Next**:` |
| Where to go next | exit | `To find… \| Document` table, then path links |

Never: a wall of prose (more than about three lines of unbroken text without a list, table, code block or diagram); a slide with no conclusion; marketing language ("revolutionary", "unlock", "seamless").

## 6. Honesty and tense

- Present tense only for what is shipped and works today. Check it in the code.
- Planned or partial work says so in the same sentence: "designed, not built (backlog FB-110)", "built for X, not yet for Y".
- A number below its target is stated as a trajectory, never as "by design": "about 13% today; target 80% (item X owns it)".
- The title slide's `Last verified` line and every honest-state table are updated whenever a change alters a claim the deck makes. **The deck change rides in the same pull request as the code change.**

## 7. Sources in every note

Every substantive claim (a number, a behaviour, a decision, a "why") is traceable. The slide body stays clean; the `note:` block carries the sources:

```markdown
note:
- Source: `docs/VISION.md` §1; decision A-19 in `docs/ROADMAP.md` §1.
- `internal/hub/ingest.go` (`Register`), `proto/adapter.proto` (`AdapterService`).
```

Acceptable sources, best first: shipped code (file and symbol), a signed decision record, a project document with section, the backlog item, the owner's words in an issue or pull request. Presenter cues ("natural pause here", "F4 is the headline section") also go in notes.

## 8. Diagrams in the content

- Every track-F component section has at least one diagram showing how its parts connect. F1 has the whole-system diagram.
- Track U uses diagrams for flows a user must picture (where data goes, what happens when a link drops).
- Edge labels name the action (`writes`, `validates`, `publishes`), not the data.
- Node labels are short; detail goes in the slide text or the note.

## 9. Anchors and links

- Fixed pins (never rename them; other pages link to them): `landing-fork`, `table-of-contents`, `end-user-path`.
- Section pins: `f<N>--<slug>` and `u<N>--<slug>`, lower case, words joined by `-`, double dash after the number, for example `f3--storage`. Once published, a pin does not change even if the heading's wording does.
- Every `](#fragment)` link in the deck must resolve to an id on the page. `make check-tutorial-build` enforces this.
- Links to project documents use full GitHub URLs (`https://github.com/<owner>/<repo>/blob/main/<path>`) on the title slide, and code-style paths (`` `docs/X.md` ``) elsewhere.

## 10. Writing style

- Lead with the conclusion: the first sentence of a slide is its point.
- Short sentences. One idea per bullet.
- No em dashes.
- Define each project term once, in F1's vocabulary slide (and in U1 or the first U section that needs it, in plain words); after that use it consistently.
- Track U uses no code, no internal package names and no acronym that is not in the glossary.

## 11. Research before writing

1. Read the repository's `README.md`, every document under `docs/`, decision records, the backlog and roadmap, and any `CLAUDE.md` or `AGENTS.md`.
2. Map the code: top-level directories, entry points, main packages or modules, interfaces between them, the build and test commands, the CI workflows.
3. List what is shipped versus planned, with the backlog item for each planned thing.
4. Draft the table of contents (section list per track, one line each on what the reader leaves with) and **show it to the owner before writing the slides**. A wrong section list is expensive to redo.
5. Write F1, build, check, show it. Then the rest, building after each section.

## 12. What the content checker enforces

`check_tutorial_content.py` (run as `make lint-tutorial`, in CI, or `tutorial.py lint`) reads the deck and the config. Errors fail the run; warnings fail it only with `--strict`. Aim for zero of both. Forge's own deck passes with 0 errors.

| Code | Level | Rule |
|---|---|---|
| C01 | error | no em dash in deck text (code and inline code are exempt) |
| C02 | error | no `TODO` placeholder left |
| C03 | error | pin ids are unique |
| C04 | error | the pins `landing-fork`, `table-of-contents` and `end-user-path` exist |
| C05 | error | the deck starts with a title slide headed `# <Project>` |
| C06 | error | the title slide has a `Last verified:` line |
| C07 | warning | the title slide has a `**Companions**` line |
| C08 | error | every H1 after the title reads `# F<n> · <Title>` or `# U<n> · <Title>` |
| C09 | error | a section opener is the first heading of its slide |
| C10 | error | every section opener is pinned |
| C11 | error | both tracks exist, numbered from 1 with no gaps, U after F |
| C12 | error | U1 carries the pin `end-user-path` |
| C13 | error | the landing fork and the table of contents come before F1 |
| C14 | error | every opener has a `**Nav**:` line linking the table of contents, the landing fork, and the previous and next sections of its track |
| C15 | error | every `](#...)` link targets a pin (or an id the builder makes: `glossary...`, `diagram-NN`, `figure-NN`) |
| C16 | error | every F section except Contributing and Conclusion has a slide whose heading contains "Honest" |
| C16 | warning | the U track has at least one Honest slide |
| C17 | error | every content slide (an H2 slide that is not an Honest, Recap, landing or contents slide) has a `note:` block |
| C17 | warning | every section opener has a `note:` block |
| C18 | warning | every slide has a heading |
| C19 | warning | every F component section has a diagram |
| C20 | warning | no H4 or deeper headings |
| K01 | error | the config sets no `cssPath` or `svgViewerPath` |
| K02 | error | the sidebar is on |
| K03 | error | diagram rendering is on |
| K04 | error | the glossary is on |
| K05 | warning | `acronyms.expandCount` is 1 |
| K06 | warning | the config has a project title |
