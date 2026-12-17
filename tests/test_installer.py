"""tutorial.py: init, upgrade, status and lint on throwaway repositories (no network, no Node)."""

from __future__ import annotations

import hashlib
import importlib.util
import json
import pathlib
import subprocess
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "repo-tutorial"
SCRIPT = SKILL / "scripts" / "tutorial.py"


def load():
    spec = importlib.util.spec_from_file_location("tutorial", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    sys.modules["tutorial"] = module
    spec.loader.exec_module(module)
    return module


tutorial = load()


def run(repo: pathlib.Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args, "--repo", str(repo)], capture_output=True, text=True, check=False
    )


@pytest.fixture
def repo(tmp_path: pathlib.Path) -> pathlib.Path:
    subprocess.run(["git", "init", "-q", "-b", "main", str(tmp_path)], check=True)
    subprocess.run(
        ["git", "-C", str(tmp_path), "remote", "add", "origin", "https://github.com/acme-co/widget-api.git"], check=True
    )
    return tmp_path


BUILDER = SKILL / "assets" / "tutorial-forge"
LOCKFILE = "package-lock.json"


def test_builder_is_the_verified_copy():
    """The bundled builder's code is byte-identical to the one that builds reh3376.github.io/forge.

    Every file is hashed except package-lock.json, which takes dependency security updates and is
    checked by test_lockfile_is_complete instead.
    """
    lines = (ROOT / "tests" / "builder.sha256").read_text().splitlines()
    for line in lines:
        digest, rel = line.split(maxsplit=1)
        assert hashlib.sha256((BUILDER / rel).read_bytes()).hexdigest() == digest, rel
    listed = {line.split(maxsplit=1)[1] for line in lines}
    present = {str(p) for p in tutorial.builder_files(BUILDER)} - {LOCKFILE}
    assert present == listed


def test_lockfile_is_complete():
    """The lockfile installs what package.json asks for, including the optional peers npm 10 installs.

    @puppeteer/browsers downloads Chrome through proxy-agent, an optional peer dependency. npm 10
    (Node 22, what CI and users run) installs optional peers and records them in the lockfile;
    Dependabot's npm drops them, which removes proxy support for the Chrome download and the
    basic-ftp security override with it. A lockfile without them must be regenerated with
    `npm update <package> --package-lock-only` before it is merged.
    """
    package = json.loads((BUILDER / "package.json").read_text())
    lock = json.loads((BUILDER / LOCKFILE).read_text())
    assert lock["lockfileVersion"] == 3
    root = lock["packages"][""]
    assert root["dependencies"] == package["dependencies"]
    assert root.get("devDependencies", {}) == package.get("devDependencies", {})
    for name, spec in package["dependencies"].items():
        assert lock["packages"][f"node_modules/{name}"]["version"] == spec, name
    for name in ("proxy-agent", "agent-base", "http-proxy-agent", "https-proxy-agent", "socks-proxy-agent"):
        assert f"node_modules/{name}" in lock["packages"], f"{name} missing: regenerate the lockfile with npm 10"
    override = package["overrides"]["basic-ftp"]
    assert override.startswith("^")
    want = tuple(int(x) for x in override[1:].split("."))
    have = tuple(int(x) for x in lock["packages"]["node_modules/basic-ftp"]["version"].split("."))
    assert have >= want and have[0] == want[0], f"basic-ftp {have} does not satisfy the override {override}"


def test_init_creates_everything(repo):
    result = run(repo, "init")
    assert result.returncode == 0, result.stdout + result.stderr
    for rel in (
        "scripts/tutorial-forge/build.mjs",
        "scripts/tutorial-forge/VENDORED.json",
        "scripts/verify_tutorial_embed.py",
        "scripts/check_tutorial_build.py",
        "scripts/check_tutorial_content.py",
        "tutorial.config.json",
        "docs/tutorial.md",
        "Makefile",
        ".gitignore",
        ".github/workflows/deploy-tutorial.yml",
    ):
        assert (repo / rel).exists(), rel
    assert tutorial.builder_drift(repo / "scripts" / "tutorial-forge") == []
    config = json.loads((repo / "tutorial.config.json").read_text())
    assert config["title"] == "widget-api Tutorial"
    deck = (repo / "docs" / "tutorial.md").read_text()
    assert "# widget-api" in deck and "acme-co/widget-api" in deck and "PROJECT" not in deck
    assert "https://acme-co.github.io/widget-api/" in result.stdout
    stamp = json.loads((repo / "scripts" / "tutorial-forge" / "VENDORED.json").read_text())
    assert stamp["repo_tutorial"] == tutorial.__version__
    assert stamp["builder"] == tutorial.builder_version(SKILL / "assets" / "tutorial-forge")


def test_init_title_option(repo):
    run(repo, "init", "--title", "Widget API")
    assert json.loads((repo / "tutorial.config.json").read_text())["title"] == "Widget API Tutorial"


def test_init_is_idempotent_and_keeps_the_deck(repo):
    run(repo, "init")
    (repo / "docs" / "tutorial.md").write_text("# my deck\n")
    before = {p: p.read_bytes() for p in repo.rglob("*") if p.is_file() and ".git" not in p.parts}
    result = run(repo, "init")
    assert result.returncode == 0
    after = {p: p.read_bytes() for p in repo.rglob("*") if p.is_file() and ".git" not in p.parts}
    assert before == after
    assert "kept docs/tutorial.md" in result.stdout


def test_existing_makefile_and_gitignore_are_extended(repo):
    (repo / "Makefile").write_text("build:\n\tgo build ./...\n")
    (repo / ".gitignore").write_text("bin/\nbuild/tutorial-static/\n")
    run(repo, "init")
    makefile = (repo / "Makefile").read_text()
    assert makefile.startswith("build:\n\tgo build ./...\n")
    assert tutorial.MAKE_BEGIN in makefile and "lint-tutorial:" in makefile
    gitignore = (repo / ".gitignore").read_text().splitlines()
    assert gitignore[0] == "bin/"
    assert gitignore.count("build/tutorial-static/") == 1
    assert "scripts/tutorial-forge/node_modules/" in gitignore


def test_makefile_with_its_own_targets_is_left_alone(repo):
    original = "sync-tutorial-embed:\n\t@echo custom\n"
    (repo / "Makefile").write_text(original)
    result = run(repo, "init")
    assert (repo / "Makefile").read_text() == original
    assert "left Makefile alone" in result.stdout


def test_upgrade_replaces_builder_files_and_keeps_extras(repo):
    run(repo, "init")
    builder = repo / "scripts" / "tutorial-forge"
    (builder / "build.mjs").write_text("// edited\n")
    (builder / "FSD.md").write_text("local notes\n")
    (builder / "node_modules").mkdir()
    (builder / "node_modules" / "keep.txt").write_text("x")
    status = run(repo, "status").stdout
    assert "1 file(s) differ" in status and "differs  build.mjs" in status
    result = run(repo, "upgrade")
    assert result.returncode == 0
    assert "1 file(s) replaced" in result.stdout
    assert (builder / "build.mjs").read_bytes() == (SKILL / "assets" / "tutorial-forge" / "build.mjs").read_bytes()
    assert (builder / "FSD.md").exists() and (builder / "node_modules" / "keep.txt").exists()
    assert "matches the bundled copy" in run(repo, "status").stdout


def test_upgrade_refreshes_the_managed_makefile_block(repo):
    run(repo, "init")
    path = repo / "Makefile"
    path.write_text(path.read_text().replace("lint-tutorial:", "lint-tutorial-old:"))
    assert "refreshed the tutorial targets" in run(repo, "upgrade").stdout
    assert "lint-tutorial:" in path.read_text()


def test_upgrade_leaves_an_edited_workflow_alone(repo):
    run(repo, "init")
    wf = repo / ".github" / "workflows" / "deploy-tutorial.yml"
    wf.write_text(wf.read_text() + "# local change\n")
    assert "left alone" in run(repo, "upgrade").stdout
    assert wf.read_text().endswith("# local change\n")


def test_upgrade_without_init_fails(repo):
    assert run(repo, "upgrade").returncode == 1


def test_lint_runs_the_content_checker(repo):
    run(repo, "init")
    result = run(repo, "lint")
    assert result.returncode == 1 and "C02" in result.stdout  # the starter's TODOs
    fixture = ROOT / "tests" / "fixtures" / "valid"
    (repo / "docs" / "tutorial.md").write_text((fixture / "docs" / "tutorial.md").read_text())
    (repo / "tutorial.config.json").write_text((fixture / "tutorial.config.json").read_text())
    assert run(repo, "lint", "--strict").returncode == 0


@pytest.mark.parametrize(
    ("url", "expected"),
    [
        ("https://github.com/reh3376/forge.git", "https://reh3376.github.io/forge/"),
        ("git@github.com:reh3376/pro-manage.git", "https://reh3376.github.io/pro-manage/"),
        ("https://github.com/Acme/Widget-API", "https://acme.github.io/Widget-API/"),
        ("https://github.com/acme/acme.github.io.git", "https://acme.github.io/"),
        ("https://gitlab.com/acme/widget.git", None),
    ],
)
def test_pages_url(tmp_path, url, expected):
    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    subprocess.run(["git", "-C", str(tmp_path), "remote", "add", "origin", url], check=True)
    assert tutorial.pages_url(tmp_path) == expected


def test_version_flag():
    result = subprocess.run([sys.executable, str(SCRIPT), "--version"], capture_output=True, text=True, check=True)
    assert result.stdout.strip() == f"repo-tutorial {tutorial.__version__}"


def test_build_check_counts_acronyms_in_the_body_only(repo):
    """A heading's first use of an acronym is repeated by the sidebar; that is not a second expansion."""
    run(repo, "init", "--title", "Widget API")
    out = repo / "build" / "tutorial-static"
    (out / "assets" / "css").mkdir(parents=True)
    (out / "assets" / "js").mkdir(parents=True)
    for rel in ("assets/css/slides-overrides.css", "assets/css/zenburn.min.css", "assets/js/svg-viewer.js"):
        (out / rel).write_text("x")
    (out / "SOURCE_SHA256.txt").write_text(
        "\n".join(f"{k}={'0' * 64}" for k in ("deck_sha256", "css_sha256", "svg_viewer_sha256")) + "\n"
    )
    (repo / "docs" / "tutorial.md").write_text("# Widget API\n\nText.\n")
    expanded = "Widget Application Programming Interface (API)"
    (out / "index.html").write_text(
        '<body class="has-toc"><nav class="deck-toc" aria-label="Contents"><div class="deck-toc-head">Contents</div>'
        f'<ul><li class="deck-toc-l1"><a href="#w">{expanded}</a></li></ul></nav>'
        f'<main class="deck"><h1 id="w">{expanded}</h1><p>Text.</p></main>'
        "<script>IntersectionObserver</script></body>"
    )
    result = subprocess.run(
        [sys.executable, str(repo / "scripts" / "check_tutorial_build.py")], capture_output=True, text=True, check=False
    )
    assert result.returncode == 0, result.stdout
