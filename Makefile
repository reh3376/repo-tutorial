# >>> repo-tutorial >>>
# Tutorial targets, managed by repo-tutorial (`tutorial.py upgrade` rewrites this block).
.PHONY: sync-tutorial-embed verify-tutorial-embed check-tutorial-build lint-tutorial check-tutorial serve-tutorial tutorial-zip

TUTORIAL_ZIP := $(notdir $(CURDIR))-tutorial.zip

# Render the deck: every Mermaid block to SVG, acronyms expanded on first use, the
# TOC sidebar, one self-contained static site under build/tutorial-static/.
sync-tutorial-embed:
	@test -d scripts/tutorial-forge/node_modules \
		|| (echo "tutorial-forge deps not installed; run: cd scripts/tutorial-forge && npm ci" && exit 1)
	@node scripts/tutorial-forge/cli.mjs build --config tutorial.config.json

# Drift gate: the build's SOURCE_SHA256.txt matches the current sources.
verify-tutorial-embed:
	@python3 scripts/verify_tutorial_embed.py \
		|| (echo ""; echo "DRIFT: run 'make sync-tutorial-embed'."; exit 1)
	@echo "  OK: no drift"

# The build checks plus the fragment-link check.
check-tutorial-build:
	@python3 scripts/check_tutorial_build.py

# The deck against the content standard: pins, Nav lines, Honest State, sources.
lint-tutorial:
	@python3 scripts/check_tutorial_content.py

# Everything CI runs: build, drift gate, build checks, content checks.
check-tutorial: sync-tutorial-embed verify-tutorial-embed check-tutorial-build lint-tutorial

# Browser check: open http://localhost:8000/ at a viewport of 980px or wider.
serve-tutorial:
	@cd build/tutorial-static && python3 -m http.server 8000

# A self-contained archive that works by unzipping and opening index.html.
tutorial-zip: sync-tutorial-embed
	@rm -f $(TUTORIAL_ZIP)
	@(cd build && zip -qr ../$(TUTORIAL_ZIP) tutorial-static)
	@du -h $(TUTORIAL_ZIP)
# <<< repo-tutorial <<<
