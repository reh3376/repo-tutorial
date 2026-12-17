"""The content checker: a valid deck passes, and each rule catches the mistake it names.

Every case starts from tests/fixtures/valid (a small deck in the standard shape that passes
with no errors and no warnings) and makes one change to it.
"""

from __future__ import annotations

import importlib.util
import json
import pathlib
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "skills" / "repo-tutorial" / "scripts"
VALID = ROOT / "tests" / "fixtures" / "valid"


def load(name: str):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


checker = load("check_tutorial_content")
VALID_DECK = (VALID / "docs" / "tutorial.md").read_text(encoding="utf-8")
VALID_CONFIG = json.loads((VALID / "tutorial.config.json").read_text(encoding="utf-8"))


def codes(findings, level=None):
    return {f.code for f in findings if level is None or f.level == level}


def test_valid_deck_passes_with_no_findings():
    assert checker.check_deck(VALID_DECK) == []
    assert checker.check_config(VALID_CONFIG) == []


def test_main_exit_codes(tmp_path, capsys):
    assert checker.main(["--repo", str(VALID), "--strict"]) == 0
    assert "0 errors, 0 warnings" in capsys.readouterr().out
    (tmp_path / "docs").mkdir()
    (tmp_path / "tutorial.config.json").write_text(json.dumps(VALID_CONFIG))
    (tmp_path / "docs" / "tutorial.md").write_text(
        VALID_DECK.replace("Every claim traces", "Every claim \u2014 all of them \u2014 traces")
    )
    assert checker.main(["--repo", str(tmp_path)]) == 1
    assert "C01" in capsys.readouterr().out


# (code, level, text to find in the valid deck, replacement)
CASES = [
    ("C01", "ERROR", "What the service is", "What the service is \u2014 and is not"),
    ("C02", "ERROR", "How to land a change.", "TODO how to land a change."),
    ("C03", "ERROR", '<!-- .slide: id="f2--contributing" -->', '<!-- .slide: id="f1--opening" -->'),
    ("C04", "ERROR", '<!-- .slide: id="landing-fork" -->\n', ""),
    ("C05", "ERROR", "# Widget API\n", "## Widget API\n"),
    ("C06", "ERROR", "`Last verified: 2026-12-16` against", "Checked against"),
    ("C07", "WARN", "**Companions**: ", "Read: "),
    ("C08", "ERROR", "# F2 · Contributing", "# Contributing"),
    ("C09", "ERROR", "## What Widget API Is", "## What Widget API Is\n\n# F9 · Stray"),
    ("C10", "ERROR", '<!-- .slide: id="f2--contributing" -->\n', ""),
    ("C11", "ERROR", "# F2 · Contributing", "# F3 · Contributing"),
    ("C12", "ERROR", '<!-- .slide: id="end-user-path" -->\n\n# U1', '<!-- .slide: id="u1--start" -->\n\n# U1'),
    ("C14", "ERROR", "**Nav**: [⇤ TOC](#table-of-contents) · [⇅ Landing fork](#landing-fork) · [F2 →]", "Go: [F2 →]"),
    ("C14", "ERROR", "[← F1](#f1--opening) · ", ""),
    ("C15", "ERROR", "[F2 Contributing](#f2--contributing)", "[F2 Contributing](#contributing)"),
    ("C16", "ERROR", "## F1 · Honest State", "## F1 · Gaps"),
    ("C16", "WARN", "## What Exists Today · Honest", "## What Exists Today"),
    ("C17", "ERROR", "note:\n- Source: `cmd/server/main.go`.", ""),
    ("C17", "WARN", "note:\n- Source: `CONTRIBUTING.md`.", ""),
    (
        "C19",
        "WARN",
        '```mermaid\nflowchart TD\n  A["Client"] -->|calls| B["API"]\n  B -->|stores| C["Postgres"]\n```',
        "",
    ),
    ("C20", "WARN", "**Next**: how to land a change.", "#### Next\n\nhow to land a change."),
]


@pytest.mark.parametrize(("code", "level", "find", "replace"), CASES, ids=[f"{c[0]}-{c[1]}" for c in CASES])
def test_rule_catches_its_mistake(code, level, find, replace):
    assert find in VALID_DECK, f"case text not found in the valid deck: {find!r}"
    findings = checker.check_deck(VALID_DECK.replace(find, replace, 1))
    assert code in codes(findings, level), [(f.level, f.code, f.message) for f in findings]


def test_c13_landing_fork_after_first_section():
    fork = '<!-- .slide: id="landing-fork" -->\n\n## The Two Paths\n'
    deck = VALID_DECK.replace(fork, "## Placeholder Slide\n", 1)
    deck = deck.replace("## What Widget API Is\n", fork + "\nnote:\n- moved.\n\n---\n\n## What Widget API Is\n", 1)
    assert "C13" in codes(checker.check_deck(deck), "ERROR")


def test_c18_slide_without_heading():
    deck = VALID_DECK.replace(
        "**Next**: how to land a change.", "**Next**: how to land a change.\n\n---\n\nLoose text."
    )
    assert "C18" in codes(checker.check_deck(deck), "WARN")


def test_em_dash_inside_code_is_allowed():
    deck = VALID_DECK.replace("Source: `README.md`.", "Source: `README.md` and `a \u2014 b`.")
    deck = deck.replace('B -->|stores| C["Postgres"]', 'B -->|stores| C["Postgres \u2014 primary"]')
    assert "C01" not in codes(checker.check_deck(deck))


def test_line_numbers_point_at_the_heading():
    deck = VALID_DECK.replace("# F2 · Contributing", "# Contributing")
    finding = next(f for f in checker.check_deck(deck) if f.code == "C08")
    assert deck.split("\n")[finding.line - 1] == "# Contributing"


@pytest.mark.parametrize(
    ("change", "code", "level"),
    [
        ({"cssPath": "x.css"}, "K01", "ERROR"),
        ({"svgViewerPath": "x.js"}, "K01", "ERROR"),
        ({"toc": {"enabled": False}}, "K02", "ERROR"),
        ({"mermaid": {"skipRender": True}}, "K03", "ERROR"),
        ({"acronyms": {"expandCount": 1, "glossary": {"enabled": False}}}, "K04", "ERROR"),
        ({"acronyms": {"expandCount": 2}}, "K05", "WARN"),
        ({"title": "PROJECT Tutorial"}, "K06", "WARN"),
    ],
)
def test_config_rules(change, code, level):
    config = {**VALID_CONFIG, **change}
    assert code in codes(checker.check_config(config), level)


def test_starter_template_fails_only_on_placeholders():
    """The starter must be complete in shape: once its TODOs are written, it passes."""
    template = (ROOT / "skills" / "repo-tutorial" / "assets" / "templates" / "tutorial.md").read_text(encoding="utf-8")
    findings = checker.check_deck(template)
    assert codes(findings, "ERROR") == {"C02"}
    assert codes(findings, "WARN") == set()
