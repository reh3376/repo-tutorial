"""Release and documentation consistency: versions agree, the changelog has the entry, the skill's
front matter is valid, and every local file a document points at exists."""

from __future__ import annotations

import json
import pathlib
import re
import tomllib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "repo-tutorial"


def version_everywhere() -> dict[str, str]:
    return {
        "pyproject.toml": tomllib.loads((ROOT / "pyproject.toml").read_text())["project"]["version"],
        "plugin.json": json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text())["version"],
        "tutorial.py": re.search(r'__version__ = "([^"]+)"', (SKILL / "scripts" / "tutorial.py").read_text()).group(1),
    }


def test_versions_agree():
    versions = version_everywhere()
    assert len(set(versions.values())) == 1, versions


def test_changelog_has_an_entry_for_this_version():
    version = version_everywhere()["pyproject.toml"]
    text = (ROOT / "CHANGELOG.md").read_text()
    m = re.search(
        rf"^## \[{re.escape(version)}\] - \d{{4}}-\d{{2}}-\d{{2}}\n(.*?)(?=^## \[|\Z)", text, re.MULTILINE | re.DOTALL
    )
    assert m, f"CHANGELOG.md has no '## [{version}] - YYYY-MM-DD' entry"
    assert m.group(1).strip(), "the changelog entry is empty"


def test_marketplace_lists_the_plugin():
    market = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text())
    plugin = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text())
    assert [p["name"] for p in market["plugins"]] == [plugin["name"]]


def test_skill_front_matter():
    text = (SKILL / "SKILL.md").read_text()
    m = re.match(r"^---\nname: (.+)\ndescription: (.+)\n---\n", text)
    assert m, "SKILL.md must start with name and description front matter"
    name, description = m.group(1), m.group(2)
    assert name == SKILL.name
    assert re.fullmatch(r"[a-z0-9-]{1,64}", name)
    assert len(description) <= 1024
    assert "<" not in description and ">" not in description
    assert len(text.splitlines()) < 500, "keep SKILL.md short; detail belongs in references/"


def test_skill_points_only_at_files_it_has():
    text = (SKILL / "SKILL.md").read_text()
    for rel in set(re.findall(r"`((?:references|assets|scripts)/[A-Za-z0-9_./-]+)`", text)):
        assert (SKILL / rel.rstrip("/")).exists(), rel
    for rel in set(re.findall(r"references/[a-z-]+\.md", text)):
        assert (SKILL / rel).exists(), rel


def test_markdown_links_resolve():
    docs = [ROOT / "README.md", ROOT / "CONTRIBUTING.md", ROOT / "docs" / "releasing.md"]
    docs += sorted((SKILL / "references").glob("*.md"))
    for doc in docs:
        for target in re.findall(r"\]\(([^)#\s]+)(?:#[^)]*)?\)", doc.read_text()):
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            assert (doc.parent / target).exists(), f"{doc.relative_to(ROOT)} links to missing {target}"


def test_readme_anchors_resolve():
    text = (ROOT / "README.md").read_text()
    slugs = set()
    for heading in re.findall(r"^#{1,6} (.+)$", text, re.MULTILINE):
        slug = re.sub(r"[^\w\s-]", "", heading.lower()).strip().replace(" ", "-")
        slugs.add(slug)
    for anchor in re.findall(r"\]\(#([^)]+)\)", text):
        assert anchor in slugs, f"README links to #{anchor}, which no heading produces"


def test_no_em_dashes_in_documentation():
    docs = [ROOT / "README.md", ROOT / "CONTRIBUTING.md", ROOT / "CHANGELOG.md", ROOT / "docs" / "releasing.md"]
    docs += [SKILL / "SKILL.md", *sorted((SKILL / "references").glob("*.md"))]
    docs += [ROOT / "docs" / "tutorial.md"]
    for doc in docs:
        assert "\u2014" not in doc.read_text(), doc.relative_to(ROOT)
