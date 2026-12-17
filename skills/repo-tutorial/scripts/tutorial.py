#!/usr/bin/env python3
"""repo-tutorial: set up, upgrade and check a repository's onboarding tutorial.

Everything this command installs comes from the skill folder it lives in (no download):
the tutorial-forge builder, the gate scripts, and starter files for the config, the deck,
the Makefile targets, the .gitignore lines and the GitHub Pages workflow.

    python3 tutorial.py init     [--repo PATH] [--title TEXT]
    python3 tutorial.py upgrade  [--repo PATH]
    python3 tutorial.py status   [--repo PATH]
    python3 tutorial.py doctor   [--repo PATH]
    python3 tutorial.py lint     [--repo PATH] [--strict]

init and upgrade never overwrite the deck or the config, and never touch git, GitHub or the
network. Publishing (enabling Pages, pushing, merging) is left to the person who owns the repo.
Pure stdlib, Python 3.12 or newer.
"""

from __future__ import annotations

import argparse
import filecmp
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys

__version__ = "1.0.0"

SKILL_DIR = pathlib.Path(__file__).resolve().parent.parent
ASSETS = SKILL_DIR / "assets"
BUILDER_SRC = ASSETS / "tutorial-forge"
TEMPLATES = ASSETS / "templates"
GATE_SCRIPTS = ("verify_tutorial_embed.py", "check_tutorial_build.py", "check_tutorial_content.py")
SKIP_DIRS = {"node_modules", "dist"}
STAMP = "VENDORED.json"
MAKE_BEGIN = "# >>> repo-tutorial >>>"
MAKE_END = "# <<< repo-tutorial <<<"
MAKE_TARGETS = (
    "sync-tutorial-embed",
    "verify-tutorial-embed",
    "check-tutorial-build",
    "lint-tutorial",
    "check-tutorial",
    "serve-tutorial",
    "tutorial-zip",
)
MIN_NODE = (22, 12)


def say(msg: str = "") -> None:
    print(msg)


def builder_version(path: pathlib.Path) -> str | None:
    pkg = path / "package.json"
    if not pkg.exists():
        return None
    try:
        return json.loads(pkg.read_text(encoding="utf-8")).get("version")
    except json.JSONDecodeError:
        return None


def builder_files(root: pathlib.Path) -> list[pathlib.Path]:
    """Relative paths of the builder's own files (no node_modules, no example output, no stamp)."""
    out = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS)
        for name in sorted(filenames):
            if name in (STAMP, ".DS_Store"):
                continue
            out.append((pathlib.Path(dirpath) / name).relative_to(root))
    return out


def builder_drift(installed: pathlib.Path) -> list[str]:
    """Files that differ between the bundled builder and an installed copy."""
    drift = []
    bundled = set(builder_files(BUILDER_SRC))
    present = set(builder_files(installed)) if installed.exists() else set()
    for rel in sorted(bundled | present):
        a, b = BUILDER_SRC / rel, installed / rel
        if not b.exists():
            drift.append(f"missing  {rel}")
        elif not a.exists():
            drift.append(f"extra    {rel} (not part of the builder; kept)")
        elif not filecmp.cmp(a, b, shallow=False):
            drift.append(f"differs  {rel}")
    return drift


def replaced(drift: list[str]) -> list[str]:
    """Drift lines for builder files that an upgrade replaces (not the kept extras)."""
    return [d for d in drift if not d.startswith("extra")]


def git_remote(repo: pathlib.Path) -> tuple[str, str] | None:
    """(owner, name) of the GitHub origin remote, if there is one."""
    try:
        url = subprocess.run(
            ["git", "-C", str(repo), "remote", "get-url", "origin"],
            capture_output=True,
            text=True,
            check=True,
        ).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return None
    m = re.match(r"^(?:https://github\.com/|git@github\.com:|ssh://git@github\.com/)([^/]+)/(.+?)(?:\.git)?/?$", url)
    return (m.group(1), m.group(2)) if m else None


def pages_url(repo: pathlib.Path) -> str | None:
    remote = git_remote(repo)
    if not remote:
        return None
    owner, name = remote
    if name.lower() == f"{owner.lower()}.github.io":
        return f"https://{owner.lower()}.github.io/"
    return f"https://{owner.lower()}.github.io/{name}/"


# ---------------------------------------------------------------- installing


def vendor_builder(repo: pathlib.Path) -> tuple[str | None, str | None]:
    """Copy the bundled builder into scripts/tutorial-forge. Returns (old, new) versions."""
    dest = repo / "scripts" / "tutorial-forge"
    old = builder_version(dest)
    # Files the bundled builder does not have (an old FSD.md, a local README) are kept and
    # reported by `status`; only the builder's own files are replaced.
    for rel in builder_files(BUILDER_SRC):
        target = dest / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(BUILDER_SRC / rel, target)
    stamp = {
        "builder": builder_version(BUILDER_SRC),
        "repo_tutorial": __version__,
        "source": "https://github.com/reh3376/repo-tutorial",
        "note": "Copied by repo-tutorial. Do not edit these files; run `tutorial.py upgrade` to replace them.",
    }
    (dest / STAMP).write_text(json.dumps(stamp, indent=2) + "\n", encoding="utf-8")
    return old, builder_version(dest)


def vendor_gates(repo: pathlib.Path) -> list[str]:
    changed = []
    (repo / "scripts").mkdir(parents=True, exist_ok=True)
    for name in GATE_SCRIPTS:
        src, dst = SKILL_DIR / "scripts" / name, repo / "scripts" / name
        if not dst.exists() or not filecmp.cmp(src, dst, shallow=False):
            shutil.copy2(src, dst)
            changed.append(f"scripts/{name}")
    return changed


def write_config(repo: pathlib.Path, title: str) -> bool:
    path = repo / "tutorial.config.json"
    if path.exists():
        return False
    text = (TEMPLATES / "tutorial.config.json").read_text(encoding="utf-8")
    text = text.replace('"title": "PROJECT Tutorial"', json.dumps({"title": f"{title} Tutorial"})[1:-1])
    path.write_text(text, encoding="utf-8")
    return True


def write_deck(repo: pathlib.Path, title: str) -> bool:
    path = repo / "docs" / "tutorial.md"
    if path.exists():
        return False
    text = (TEMPLATES / "tutorial.md").read_text(encoding="utf-8")
    remote = git_remote(repo)
    owner, name = remote if remote else ("OWNER", "REPO")
    text = text.replace("OWNER/REPO", f"{owner}/{name}").replace("PROJECT", title)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return True


def make_block() -> str:
    body = (TEMPLATES / "Makefile.tutorial").read_text(encoding="utf-8").rstrip("\n")
    return f"{MAKE_BEGIN}\n{body}\n{MAKE_END}\n"


def write_makefile(repo: pathlib.Path) -> str:
    """Add or refresh the managed block. Returns what happened."""
    path = repo / "Makefile"
    block = make_block()
    if not path.exists():
        path.write_text(block, encoding="utf-8")
        return "created Makefile with the tutorial targets"
    text = path.read_text(encoding="utf-8")
    if MAKE_BEGIN in text and MAKE_END in text:
        start = text.index(MAKE_BEGIN)
        end = text.index(MAKE_END) + len(MAKE_END)
        new = text[:start] + block.rstrip("\n") + text[end:]
        if new == text:
            return "Makefile targets already current"
        path.write_text(new, encoding="utf-8")
        return "refreshed the tutorial targets in Makefile"
    clashes = [t for t in MAKE_TARGETS if re.search(rf"^{re.escape(t)}\s*:", text, re.MULTILINE)]
    if clashes:
        return (
            "left Makefile alone: it already defines "
            + ", ".join(clashes)
            + ". Compare them with assets/templates/Makefile.tutorial and merge by hand"
        )
    sep = "" if text.endswith("\n\n") else ("\n" if text.endswith("\n") else "\n\n")
    path.write_text(text + sep + block, encoding="utf-8")
    return "added the tutorial targets to Makefile"


def write_gitignore(repo: pathlib.Path) -> list[str]:
    path = repo / ".gitignore"
    existing = path.read_text(encoding="utf-8").splitlines() if path.exists() else []
    wanted = [
        line
        for line in (TEMPLATES / "gitignore.txt").read_text(encoding="utf-8").splitlines()
        if line and not line.startswith("#")
    ]
    missing = [line for line in wanted if line not in existing]
    if missing:
        text = path.read_text(encoding="utf-8") if path.exists() else ""
        if text and not text.endswith("\n"):
            text += "\n"
        header = "# Tutorial (repo-tutorial): dependencies and build output stay out of git.\n"
        path.write_text(text + ("\n" if text else "") + header + "\n".join(missing) + "\n", encoding="utf-8")
    return missing


def write_workflow(repo: pathlib.Path) -> str:
    path = repo / ".github" / "workflows" / "deploy-tutorial.yml"
    src = TEMPLATES / "deploy-tutorial.yml"
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, path)
        return "created .github/workflows/deploy-tutorial.yml"
    if filecmp.cmp(src, path, shallow=False):
        return ".github/workflows/deploy-tutorial.yml is current"
    return f".github/workflows/deploy-tutorial.yml differs from the template and was left alone; compare it with {src}"


def cmd_init(args: argparse.Namespace) -> int:
    repo = args.repo.resolve()
    if not repo.is_dir():
        say(f"ERROR: {repo} is not a directory")
        return 2
    if not (repo / ".git").exists():
        say(f"WARNING: {repo} is not the top of a git repository; continuing")
    remote = git_remote(repo)
    title = args.title or (remote[1] if remote else repo.name)
    say(f"repo-tutorial {__version__}: setting up the tutorial in {repo}")
    old, new = vendor_builder(repo)
    if old is None:
        say(f"  builder      installed scripts/tutorial-forge (version {new})")
    elif old != new:
        say(f"  builder      scripts/tutorial-forge {old} -> {new}")
    else:
        say(f"  builder      scripts/tutorial-forge {new}, files refreshed from this skill")
    for path in vendor_gates(repo):
        say(f"  gate         {path}")
    say(
        f"  config       {'created tutorial.config.json' if write_config(repo, title) else 'kept tutorial.config.json'}"
    )
    say(
        f"  deck         {'created docs/tutorial.md from the starter' if write_deck(repo, title) else 'kept docs/tutorial.md'}"
    )
    say(f"  make         {write_makefile(repo)}")
    missing = write_gitignore(repo)
    say(f"  gitignore    {'added ' + ', '.join(missing) if missing else 'already ignores the build output'}")
    say(f"  workflow     {write_workflow(repo)}")
    url = pages_url(repo)
    say()
    say("Next:")
    say("  1. cd scripts/tutorial-forge && npm ci && npm test && cd ../..")
    say(
        "  2. make check-tutorial   (the starter builds; lint fails on its TODO placeholders until the deck is written)"
    )
    say("  3. Write docs/tutorial.md to the content standard, then make check-tutorial until it passes.")
    say(
        f"  4. Publish: enable GitHub Pages (owner), merge to main. It will be at {url or 'https://<owner>.github.io/<repo>/'}"
    )
    return 0


def cmd_upgrade(args: argparse.Namespace) -> int:
    repo = args.repo.resolve()
    dest = repo / "scripts" / "tutorial-forge"
    if not dest.exists():
        say("No builder at scripts/tutorial-forge. Run init first.")
        return 1
    say(f"repo-tutorial {__version__}: upgrading {repo}")
    drift = builder_drift(dest)
    old, new = vendor_builder(repo)
    changed = replaced(drift)
    if changed:
        say(f"  builder      {old} -> {new}; {len(changed)} file(s) replaced")
    else:
        say(f"  builder      {new}, already current")
    for line in drift:
        say(f"               {line}")
    gates = vendor_gates(repo)
    say(f"  gates        {'updated ' + ', '.join(gates) if gates else 'already current'}")
    say(f"  make         {write_makefile(repo)}")
    missing = write_gitignore(repo)
    say(f"  gitignore    {'added ' + ', '.join(missing) if missing else 'unchanged'}")
    say(f"  workflow     {write_workflow(repo)}")
    if any("package.json" in d for d in changed):
        say()
        say("package.json changed: run `cd scripts/tutorial-forge && npm ci` before building.")
    say("The deck and config were not touched. Rebuild and check: make check-tutorial")
    return 0


# ---------------------------------------------------------------- reporting


def cmd_status(args: argparse.Namespace) -> int:
    repo = args.repo.resolve()
    dest = repo / "scripts" / "tutorial-forge"
    bundled = builder_version(BUILDER_SRC)
    installed = builder_version(dest)
    say(f"repo-tutorial {__version__} (bundled builder {bundled})")
    say(f"repository   {repo}")
    if installed is None:
        say("builder      not installed (run init)")
    else:
        drift = builder_drift(dest)
        n = len(replaced(drift))
        state = "matches the bundled copy" if n == 0 else f"{n} file(s) differ from the bundled copy (run upgrade)"
        say(f"builder      {installed}, {state}")
        for line in drift[:20]:
            say(f"               {line}")
        say(f"deps         {'installed' if (dest / 'node_modules').exists() else 'not installed (npm ci)'}")
    for name in GATE_SCRIPTS:
        path = repo / "scripts" / name
        if not path.exists():
            say(f"gate         scripts/{name}: missing")
        elif not filecmp.cmp(SKILL_DIR / "scripts" / name, path, shallow=False):
            say(f"gate         scripts/{name}: differs from the bundled copy")
    for rel in ("tutorial.config.json", "docs/tutorial.md", ".github/workflows/deploy-tutorial.yml", "Makefile"):
        say(f"{'file':12} {rel}: {'present' if (repo / rel).exists() else 'missing'}")
    out = repo / "build" / "tutorial-static" / "index.html"
    say(f"build        {'built' if out.exists() else 'not built'}")
    say(f"published at {pages_url(repo) or 'unknown (no GitHub origin remote)'}")
    return 0


def version_of(cmd: list[str]) -> str | None:
    try:
        return subprocess.run(cmd, capture_output=True, text=True, check=True, timeout=30).stdout.strip()
    except (OSError, subprocess.SubprocessError):
        return None


def find_browser() -> str | None:
    env = os.environ.get("PUPPETEER_EXECUTABLE_PATH")
    if env and pathlib.Path(env).exists():
        return f"{env} (PUPPETEER_EXECUTABLE_PATH)"
    cache = pathlib.Path(os.environ.get("PUPPETEER_CACHE_DIR", pathlib.Path.home() / ".cache" / "puppeteer"))
    if cache.exists() and any(cache.glob("chrome*/*")):
        return f"Puppeteer's Chrome in {cache}"
    for candidate in (
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Chromium.app/Contents/MacOS/Chromium",
    ):
        if pathlib.Path(candidate).exists():
            return f"{candidate} (set PUPPETEER_EXECUTABLE_PATH to use it, or let npm ci download Chrome)"
    for name in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser"):
        found = shutil.which(name)
        if found:
            return f"{found} (set PUPPETEER_EXECUTABLE_PATH to use it, or let npm ci download Chrome)"
    return None


def cmd_doctor(args: argparse.Namespace) -> int:
    repo = args.repo.resolve()
    problems = 0

    def line(ok: bool | None, label: str, detail: str) -> None:
        nonlocal problems
        mark = {True: "ok  ", False: "FAIL", None: "note"}[ok]
        if ok is False:
            problems += 1
        say(f"{mark}  {label:10} {detail}")

    node = version_of(["node", "--version"])
    if node:
        m = re.match(r"v(\d+)\.(\d+)", node)
        ok = bool(m) and (int(m.group(1)), int(m.group(2))) >= MIN_NODE
        line(ok, "node", f"{node}{'' if ok else ' (22.12 or newer is needed)'}")
    else:
        line(False, "node", "not found; install Node.js 22.12 or newer")
    line(bool(shutil.which("npm")), "npm", version_of(["npm", "--version"]) or "not found")
    line(sys.version_info >= (3, 12), "python", sys.version.split()[0])
    line(bool(shutil.which("git")), "git", version_of(["git", "--version"]) or "not found")
    line(
        bool(shutil.which("make")),
        "make",
        "found" if shutil.which("make") else "not found (the scripts still run directly)",
    )
    browser = find_browser()
    line(
        True if browser else None,
        "browser",
        browser or "none found yet; `npm ci` in scripts/tutorial-forge downloads Chrome for the diagram renderer",
    )
    gh = shutil.which("gh")
    gh_ok = False
    if not gh:
        line(None, "gh", "not found; needed only to enable GitHub Pages from the command line")
    else:
        auth = subprocess.run(["gh", "auth", "status"], capture_output=True, text=True, check=False)
        gh_ok = auth.returncode == 0
        line(True if gh_ok else None, "gh", "signed in" if gh_ok else "not signed in (gh auth login)")
    remote = git_remote(repo)
    if remote:
        line(True, "remote", f"github.com/{remote[0]}/{remote[1]}; tutorial URL {pages_url(repo)}")
        if gh and not gh_ok:
            line(None, "pages", "not checked: gh is not signed in")
        elif gh:
            pages = subprocess.run(
                ["gh", "api", f"repos/{remote[0]}/{remote[1]}/pages", "--jq", ".build_type"],
                capture_output=True,
                text=True,
                check=False,
            )
            if pages.returncode == 0:
                bt = pages.stdout.strip()
                line(
                    bt == "workflow",
                    "pages",
                    f"enabled, source {bt}{'' if bt == 'workflow' else ' (switch it to GitHub Actions)'}",
                )
            else:
                line(None, "pages", "not enabled, or not visible to this account (the owner enables it once)")
    else:
        line(None, "remote", "no GitHub origin remote; the publish URL cannot be worked out")
    say()
    say("Ready." if problems == 0 else f"{problems} problem(s) to fix before building.")
    return 0 if problems == 0 else 1


def cmd_lint(args: argparse.Namespace) -> int:
    script = SKILL_DIR / "scripts" / "check_tutorial_content.py"
    cmd = [sys.executable, str(script), "--repo", str(args.repo.resolve())]
    if args.strict:
        cmd.append("--strict")
    return subprocess.run(cmd, check=False).returncode


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="tutorial.py", description=__doc__.split("\n\n")[0])
    parser.add_argument("--version", action="version", version=f"repo-tutorial {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)
    for name, helptext in (
        ("init", "install the builder, gates and starter files into a repository"),
        ("upgrade", "replace the builder and gates with this skill's copies; keep the deck and config"),
        ("status", "what is installed, whether it matches this skill, and where it will be published"),
        ("doctor", "check the tools a build needs, and the GitHub Pages setup"),
        ("lint", "check the deck against the content standard"),
    ):
        p = sub.add_parser(name, help=helptext)
        p.add_argument("--repo", type=pathlib.Path, default=pathlib.Path.cwd(), help="repository root (default: here)")
        if name == "init":
            p.add_argument("--title", help="project name for the title slide and the page title (default: repo name)")
        if name == "lint":
            p.add_argument("--strict", action="store_true", help="treat warnings as errors")
    args = parser.parse_args(argv)
    return {
        "init": cmd_init,
        "upgrade": cmd_upgrade,
        "status": cmd_status,
        "doctor": cmd_doctor,
        "lint": cmd_lint,
    }[args.command](args)


if __name__ == "__main__":
    sys.exit(main())
