# Verification and troubleshooting

Run these before reporting a tutorial as done, and look up a failure in section 5.

## 1. Local commands

```bash
cd scripts/tutorial-forge && npm test && cd ../..   # 9 pass, 0 fail
make check-tutorial                                 # all four of:
make sync-tutorial-embed                            #   no WARNING, no FATAL
make verify-tutorial-embed                          #   "OK: no drift"
make check-tutorial-build                           #   "tutorial build OK: ..."
make lint-tutorial                                  #   "tutorial content OK: 0 errors, ..."
```

Without `make`, run the scripts directly: `node scripts/tutorial-forge/cli.mjs build --config tutorial.config.json`, then `python3 scripts/verify_tutorial_embed.py`, `python3 scripts/check_tutorial_build.py` and `python3 scripts/check_tutorial_content.py`. Aim for zero content warnings too (`--strict` makes them fail).

## 2. What the build checks assert

`check_tutorial_build.py` checks the built page; `check_tutorial_content.py` checks the deck source (its rules are listed in `content-standard.md` section 12).

- `index.html`, `SOURCE_SHA256.txt` (three 64-character hashes), both CSS files and the viewer exist; one `mermaid-NN.svg` per Mermaid block.
- The page has `<main class="deck">`, no Mermaid runtime and no reveal.js markup.
- Figure count equals rendered diagrams plus hand-drawn figures, and rendered diagrams equal Mermaid blocks.
- At least one heading id, and no duplicate heading ids.
- The sidebar is present (`<body class="has-toc">`, `<nav class="deck-toc"`, its heading, at least one section entry, the scroll-sync script), and has a Graphs entry when there are figures.
- No acronym is expanded more often than `expandCount`.
- Every `](#fragment)` link in the deck resolves to an id in the page.

## 3. Browser checks (viewport 980 px or wider)

- [ ] The sidebar shows Contents and Graphs; clicking any entry jumps to it; the current section highlights while scrolling.
- [ ] Both landing-fork links work: "Continue below" reaches F1 and the end-user link reaches U1.
- [ ] Every `Nav` link on every opener goes where it says.
- [ ] Every diagram is legible at fit, and zoom, pan, reset and fullscreen work.
- [ ] A later acronym use links to the glossary, and **← Return to Previous** returns to the reading position.
- [ ] Speaker-note boxes open and close.
- [ ] At a viewport under 980 px the sidebar hides and the page stays readable.

## 4. Live checks after deploy

```bash
URL="https://<owner>.github.io/<repo>/"
curl -fsS -o /tmp/live.html -w '%{http_code}\n' "$URL"      # 200
grep -c '<main class="deck">' /tmp/live.html                # 1
grep -c 'class="deck-toc"' /tmp/live.html                   # 1
grep -c 'mermaid.min.js' /tmp/live.html                      # 0
for p in assets/css/slides-overrides.css assets/js/svg-viewer.js assets/svg/mermaid-01.svg favicon.ico; do
  curl -fsS -o /dev/null -w "%{http_code} $p\n" "$URL$p"    # 200 each
done
curl -fsS "${URL}SOURCE_SHA256.txt" | diff - build/tutorial-static/SOURCE_SHA256.txt && echo "live = local build"
```

## 5. Common failures

| Symptom | Cause | Fix |
|---|---|---|
| `mermaid render failed for block N: Parse error … got 'PS'` | unquoted `(` in a `[label]` | quote it: `A["label (x)"]` |
| `mermaid render failed … Expecting 'SEMI', got 'STR'` | a `"` inside a label | use `&quot;` or rephrase |
| `FATAL: deck source not found` | wrong `deck` path | it is relative to the config file |
| `tutorial-forge deps not installed` | no `node_modules` | `cd scripts/tutorial-forge && npm ci` |
| build hangs or Chromium will not start | browser download missing or blocked | `builder.md` section 7 |
| `WARNING: pin id="x" has no heading after it` | pin in a section with no heading below it | move the pin directly above the heading |
| `fragment link #x has no target id` | link to an unpinned or renamed heading | pin the heading or fix the link |
| `DRIFT: docs/tutorial.md` | deck edited after the last build | `make sync-tutorial-embed` |
| diagram text tiny | very wide `flowchart LR` | switch to `TD` or split |
| live URL 404 | Pages not enabled, or deploy skipped | `hosting.md` section 2; check the deploy job's notice |
| live page stale | deploy job did not run | the push did not touch a tutorial source, or was not on `main`; run the workflow manually |
| deploy job skipped "Pages is not enabled" | expected before the owner turns Pages on, or on a fork | enable Pages (`hosting.md` section 2) |
| `C02 unfinished placeholder (TODO)` | starter text not yet replaced | write that slide; the starter is meant to fail until it is |
| `C14 ... Nav line must link the next section` | a section was added, removed or renumbered | update the Nav lines on both neighbours |
| `C15 link to #x does not target a pin` | link to an auto-slug | add `<!-- .slide: id="x" -->` above that heading |
| `C17 slide ... has no 'note:' block` | a content slide without sources | add `note:` with the files or documents the slide rests on |
| `scripts/tutorial-forge ... differ from the bundled copy` (`tutorial.py status`) | the builder was edited, or is an older version | `tutorial.py upgrade`; never edit the builder in place |
| `left Makefile alone: it already defines ...` | the repository has its own tutorial targets | compare with `assets/templates/Makefile.tutorial` and merge by hand |
