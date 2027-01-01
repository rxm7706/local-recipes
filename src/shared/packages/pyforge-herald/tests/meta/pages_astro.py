"""Shared by the Pages tests (Epic 43; Story 43.7 made ``docs-site/`` the one generator): build docs-site's Astro over
a tree, write a fixture tree, run ``pages-check`` over an artifact, and read what a herald page links and offers. Not a
test module; the meta tests import it by name.

Building Astro needs docs-site's ``node_modules`` (``pixi run -e site docs-site-install``), which
``pyforge-herald-test-built`` installs first (Story 45.1); without them ``needs_astro`` skips a test, naming that
command, or fails it under ``HERALD_DOCS_SITE_REQUIRED``. Each build rewrites ``public/`` from scratch, as every build
does (Story 43.3), so a build never runs in the real ``docs-site/``: each test process builds in its own copy
(:func:`build_site_dir`, Story 59.1), and builds in different processes run side by side. ``pages-check``
(``docs-site/scripts/pages.mts``) needs only node: its herald tests run wherever node does."""

from __future__ import annotations

import atexit
import difflib
import fcntl
import functools
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from collections.abc import Callable, Mapping
from html.parser import HTMLParser
from pathlib import Path
from typing import Any

import pytest
import yaml
from pyforge.testing_kit import ticket_store as kit

REPO_ROOT = Path(__file__).resolve().parents[6]
DOCS_SITE = REPO_ROOT / "docs-site"
ASTRO_BIN = DOCS_SITE / "node_modules" / "astro" / "bin" / "astro.mjs"
PAGES_MTS = DOCS_SITE / "scripts" / "pages.mts"
SITE_YML_REL = "docs-site/src/content/site.yml"
DOSSIER_REL = "docs-site/src/content/dossier/dossier.yml"
SITE_URL = "https://rxm7706.github.io/local-recipes"
NODE = shutil.which("node")
RENDER_READY = NODE is not None and ASTRO_BIN.is_file()
needs_node = pytest.mark.skipif(NODE is None, reason="node is not on PATH")
#: Story 45.1: CI's herald-live-test job runs ``docs-site-install``, then ``pyforge-herald-live-test``, with this
#: variable set (steward Story 124.2; locally ``pyforge-herald-test-built`` runs the install, then both halves), and ``pyforge-herald-test-coverage`` sets it beside its own install dependency, so a
#: built-site test whose install is missing FAILS there: a lost install is a red test, never a silent skip. Unset (the
#: plain ``pyforge-herald-test``, which ``pyforge-station-tests`` and the SBOM laptop gate run npm-free; a bare
#: ``pytest``; CI's coverage leg, which runs its driver), the tests skip.
DOCS_SITE_REQUIRED_ENV = "HERALD_DOCS_SITE_REQUIRED"
NOT_INSTALLED = "docs-site is not installed (pixi run -e site docs-site-install)"


def _missing_install() -> str:
    return (
        f"{NOT_INSTALLED}: Astro's bin ({ASTRO_BIN.relative_to(REPO_ROOT)}) or node (on PATH) is missing. "
        "pyforge-herald-test-built runs docs-site-install first (CI sets "
        f"{DOCS_SITE_REQUIRED_ENV}=1 on it); run it, or the install, then the tests (Story 45.1)."
    )


def require_astro() -> None:
    """Fail now, naming the install, when Astro cannot run. Every build helper calls it first, so a module fixture that
    builds reports the cause, never node's stack (Story 45.1)."""
    if not RENDER_READY:
        pytest.fail(_missing_install(), pytrace=False)


def requires_astro(*, ready: bool, required: bool) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    """The ``needs_astro`` decorator for one state of the install: ``ready`` (node and Astro's bin are present) runs the
    test; else ``required`` fails it, naming the install, and otherwise it skips, naming the command (Story 45.1).

    A skip comes before the test's fixtures; a required failure comes after them, so a module fixture that builds fails
    first, through :func:`require_astro`, with the same message."""

    def decorate(test: Callable[..., Any]) -> Callable[..., Any]:
        if ready:
            return test
        if required:

            @functools.wraps(test)  # pytest reads the fixtures from the wrapped signature
            def missing(*args: Any, **kwargs: Any) -> None:
                pytest.fail(f"{DOCS_SITE_REQUIRED_ENV}=1 promises the install, but {_missing_install()}", pytrace=False)

            return missing
        return pytest.mark.skip(reason=f"{NOT_INSTALLED}; pages-check judges the built artifact")(test)

    return decorate


needs_astro = requires_astro(ready=RENDER_READY, required=os.environ.get(DOCS_SITE_REQUIRED_ENV) == "1")


#: Story 59.1: what a copy of ``docs-site/`` leaves out. Each is written by a build or the install and read back by the
#: next build, so a copy that shared one would let two builds see each other's files.
_NOT_COPIED = frozenset({"node_modules", "public", "build", ".astro"})
#: The caches inside ``node_modules/`` a build writes; a copy gets its own (empty) place for each.
_NOT_LINKED = frozenset({".astro", ".vite", ".cache"})
_BUILD_TREE: Path | None = None


def make_build_tree(dest: Path, repo: Path) -> Path:
    """A copy of ``repo`` an Astro build can write to without touching ``repo`` (Story 59.1); returns ``dest``.

    Every top-level entry of ``repo`` is a link to the real one, so the build reads the repository it reads from the
    real tree, except ``docs-site/``: its sources are copied, without what a build or the install writes
    (:data:`_NOT_COPIED`), and its ``node_modules/`` is a directory of links to the real install's entries, without the
    caches a build writes there (:data:`_NOT_LINKED`). A build in the copy writes only the copy. Astro derives its
    scoped class names from file paths, so a copy's site differs from the real tree's in those names alone.
    """
    dest.mkdir(parents=True)
    for entry in sorted(repo.iterdir()):
        if entry.name != "docs-site":
            (dest / entry.name).symlink_to(entry)
    site = repo / "docs-site"
    # Links stay links: ``src/content/docs`` links to ``../../../docs``, which in the copy is the link to the real
    # ``docs/``, so the copy reads the repository's docs as the real tree does and the shelf finds the same root.
    shutil.copytree(
        site,
        dest / "docs-site",
        symlinks=True,
        ignore=lambda d, names: [n for n in names if Path(d) == site and n in _NOT_COPIED],
    )
    modules = dest / "docs-site" / "node_modules"
    modules.mkdir()
    if (site / "node_modules").is_dir():
        for entry in sorted((site / "node_modules").iterdir()):
            if entry.name not in _NOT_LINKED:
                (modules / entry.name).symlink_to(entry)
    return dest


def build_site_dir() -> Path:
    """The ``docs-site/`` this process builds in: its own copy, made on first use and removed when the process exits.

    Under pytest-xdist each worker is a process, so each has its own copy and their builds run side by side; within a
    process the builds run in turn, as a test's ``subprocess.run`` does. The copy sits under ``TMPDIR``, beside the
    tests' temporary directories, so Astro's renames between the two never cross a filesystem (Story 117.13).
    """
    global _BUILD_TREE
    if _BUILD_TREE is None:
        tree = make_build_tree(Path(tempfile.mkdtemp(prefix="herald-site-")) / "repo", repo=REPO_ROOT)
        atexit.register(shutil.rmtree, tree.parent, True)
        _BUILD_TREE = tree
    return _BUILD_TREE / "docs-site"


def build_astro_bin() -> Path:
    """Astro's bin in this process's copy of ``docs-site/`` (:func:`build_site_dir`)."""
    return build_site_dir() / "node_modules" / "astro" / "bin" / "astro.mjs"


def write(path: Path, text: str | bytes) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    if isinstance(text, bytes):
        path.write_bytes(text)
    else:
        path.write_text(text, encoding="utf-8")
    return path


def site_yml(root: Path) -> dict:
    return yaml.safe_load((root / SITE_YML_REL).read_text(encoding="utf-8"))


def node_env() -> dict[str, str]:
    """This process's environment for a node child: no pytest options, no fixture-root or input overrides."""
    drop = ("PYTEST_ADDOPTS", "HERALD_PAGES_REPO_ROOT", "PAGES_BUILD_INPUTS_DIR")
    return {k: v for k, v in os.environ.items() if k not in drop}


def ts(module: Path, expression: str, **inputs: object) -> object:
    """Evaluate ``expression`` with ``module`` imported as ``m`` and ``inputs`` bound as ``inp``, through node's type
    stripping; a thrown error comes back as ``{"error": name, "message": ...}``."""
    return ts_env(module, expression, None, **inputs)


def ts_env(module: Path, expression: str, extra_env: dict[str, str] | None, **inputs: object) -> object:
    """``ts`` with ``extra_env`` merged over the node child environment (Pages flags, fixture roots)."""
    script = (
        f"import * as m from {json.dumps(module.as_uri())};\n"
        f"const inp = {json.dumps(inputs)};\n"
        "try {\n"
        f"  const value = await (async () => {{ {expression} }})();\n"
        "  process.stdout.write(JSON.stringify({ value }));\n"
        "} catch (exc) {\n"
        "  process.stdout.write(JSON.stringify({ error: exc.name, message: exc.message }));\n"
        "}\n"
    )
    env = node_env()
    if extra_env:
        env.update(extra_env)
    done = subprocess.run(
        [NODE or "node", "--experimental-strip-types", "--no-warnings", "--input-type=module", "-e", script],
        cwd=DOCS_SITE,
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert done.returncode == 0, done.stderr
    result = json.loads(done.stdout)
    return result if "error" in result else result["value"]


def apply_derived_statuses(
    doc: dict[str, Any],
    *,
    root: Path,
    gate_on: bool,
    python: str | None = None,
) -> dict[str, Any]:
    """Run the dossier loader's ``applyDerivedStatuses`` over ``doc`` (Story 77.2)."""
    extra = {
        "HERALD_PAGES_REPO_ROOT": str(root),
        "HERALD_PYTHON": python or sys.executable,
        "PYFORGE_GATE_ROADMAP": "1" if gate_on else "0",
    }
    result = ts_env(
        DOCS_SITE / "src" / "loaders" / "dossier-loader.ts",
        "m.applyDerivedStatuses(inp.doc); return inp.doc;",
        extra,
        doc=doc,
    )
    assert isinstance(result, dict) and "error" not in result, result
    return result


#: Story 77.3: the directory the run keeps its deck facts in, which ``tests/conftest.py`` names (one for every xdist
#: worker); without it each process keeps its own, beside its copy of ``docs-site/``.
DECK_FACTS_ROOT_ENV = "HERALD_DECK_FACTS_ROOT"


def derived_facts_file(
    root: Path,
    slug: str,
    *,
    gate_on: bool,
    python: str | None = None,
) -> object:
    """``derivedFactsPath`` for ``slug`` under ``root`` (Story 77.2); a thrown error comes back as :func:`ts` gives it.

    Story 77.3: with the gate on, the live repository's ledger is the run's own (:func:`_run_deck_facts`), derived once
    for every test and build. A fixture tree's is derived on each call, from that tree."""
    if gate_on and root == REPO_ROOT:
        return _run_deck_facts(slug)
    return _loader_facts_file(root, slug, gate_on=gate_on, python=python)


def _run_deck_facts(slug: str) -> object:
    """The run's ledger for ``slug`` of the live repository (Story 77.3, HERALD-CAP-69). The first asker derives it with
    the loader, in this process's copy, under a file lock; every later asker in any worker reads that file. A failed
    derivation is returned and not kept."""
    tree = build_site_dir().parent
    store = Path(os.environ.get(DECK_FACTS_ROOT_ENV) or tree.parent / "deck-facts")
    store.mkdir(parents=True, exist_ok=True)
    kept = store / f"{slug}.yaml"
    with (store / f"{slug}.lock").open("wb") as lock:
        fcntl.flock(lock.fileno(), fcntl.LOCK_EX)
        if not kept.is_file():
            derived = _loader_facts_file(tree, slug, gate_on=True)
            if not isinstance(derived, str):
                return derived
            part = store / f"{slug}.part"
            shutil.copyfile(derived, part)
            os.replace(part, kept)
    return str(kept)


def seed_deck_facts(env: Mapping[str, str]) -> None:
    """Before Astro builds under ``env``, place the run's ledgers where the loader looks for them in this process's copy,
    so no build derives a live deck (Story 77.3). A build over a fixture tree reads them too, for ``/facts.json``, and
    derives the fixture's own decks. With ``pyforge.herald.gate.roadmap`` off the loader reads the hand-kept files, so
    nothing is derived or placed."""
    if env.get("PYFORGE_GATE_ROADMAP", "").strip().lower() not in ("", "1", "true", "yes"):  # flags.ts gateRoadmap
        return
    for tracked in sorted((REPO_ROOT / "presentations").glob("*/facts.yaml")):
        slug = tracked.parent.name
        ledger = _run_deck_facts(slug)
        assert isinstance(ledger, str), ledger
        write(build_site_dir() / "build" / "facts" / slug / "facts.yaml", Path(ledger).read_bytes())


def _loader_facts_file(root: Path, slug: str, *, gate_on: bool, python: str | None = None) -> object:
    """Run the herald-pages loader's ``derivedFactsPath`` for ``slug`` under ``root``, past any ledger left there."""
    derived = root / "docs-site" / "build" / "facts" / slug / "facts.yaml"
    if gate_on and derived.is_file():
        derived.unlink()
    extra = {
        "HERALD_PAGES_REPO_ROOT": str(root),
        "HERALD_PYTHON": python or sys.executable,
        "PYFORGE_GATE_ROADMAP": "1" if gate_on else "0",
    }
    return ts_env(
        DOCS_SITE / "src" / "loaders" / "herald-pages-loader.ts",
        "return m.derivedFactsPath(inp.root, inp.slug);",
        extra,
        root=str(root),
        slug=slug,
    )


def pages_check(
    root: Path,
    *,
    env: dict[str, str] | None = None,
    repo_root: Path | None = None,
    origins: bool = True,
) -> list[str]:
    """``pages-check``'s findings over the artifact at ``root`` (``docs-site/scripts/pages.mts``'s ``check``), with
    ``env`` as the build environment (the flags, the host) and ``repo_root`` the tree whose ``docs/dashboard/`` the
    build mounted (default: an empty one beside ``root``)."""
    base_env = {"HERALD_PYTHON": sys.executable, **(env or {})}
    repo = repo_root if repo_root is not None else root.parent / f"{root.name}-repo"
    repo.mkdir(parents=True, exist_ok=True)
    options = {"env": base_env, "repoRoot": str(repo), "origins": origins}
    result = ts(PAGES_MTS, f"return m.check({json.dumps(str(root))}, inp.options);", options=options)
    assert isinstance(result, list), result
    return result


def font_vendoring_only(published: bytes, tracked: bytes) -> list[str]:
    """What a twin changed beyond Story 31.3's font-link vendoring, read on raw bytes line by line and independently
    of the code that wrote it: a lost line naming no Google Fonts origin, a gained line other than the one vendored
    link, or more than one vendored link (the retired assembler's check, kept as the herald tests' oracle)."""
    vendored = re.compile(rb'<link rel="stylesheet" href="(?:\.\./)+fonts\.css">')
    google = (b"fonts.googleapis.com", b"fonts.gstatic.com")
    changes: list[str] = []
    links = 0
    a, b = tracked.splitlines(keepends=True), published.splitlines(keepends=True)
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag == "equal":
            continue
        changes += [f"lost {line!r}" for line in a[i1:i2] if not any(o in line for o in google)]
        for line in b[j1:j2]:
            if vendored.fullmatch(line.strip()):
                links += 1
            elif line.strip():
                changes.append(f"gained {line!r}")
    return [*changes, *([f"gained {links} vendored font links, not one"] if links > 1 else [])]


def differences_report(one: dict[str, bytes], two: dict[str, bytes], *, files: int = 3, lines: int = 40) -> str:
    """What differs between two built trees (each a path -> bytes map), for an assertion message (herald Story 62.1).

    The paths whose bytes differ, then for the first ``files`` of them a unified diff of up to ``lines`` lines when both
    sides decode as UTF-8, else each side's size and sha256. On 2026-11-27 a CI run of the two-builds test failed
    naming only ``pagefind/pagefind-entry.json``, and nothing said how it differed."""
    differing = sorted(rel for rel in one.keys() & two.keys() if one[rel] != two[rel])
    out = [f"{len(differing)} file(s) differ: {differing}"]
    for rel in differing[:files]:
        try:
            a, b = one[rel].decode("utf-8"), two[rel].decode("utf-8")
        except UnicodeDecodeError:
            out += [
                f"--- {rel}: binary",
                *(
                    f"  {side}: {len(data)} bytes, sha256 {hashlib.sha256(data).hexdigest()[:16]}"
                    for side, data in (("first", one[rel]), ("second", two[rel]))
                ),
            ]
            continue
        diff = list(
            difflib.unified_diff(
                a.splitlines(), b.splitlines(), fromfile=f"first/{rel}", tofile=f"second/{rel}", lineterm="", n=1
            )
        )
        out += diff[:lines] + ([f"... {len(diff) - lines} more diff lines"] if len(diff) > lines else [])
    return "\n".join(out)


#: Shaped as the tracked Design exports are: ``<head>`` on its own line, the Google Fonts links one per line.
POSTER = """<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8"><title>{title}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400&amp;display=swap" rel="stylesheet">
</head><body><main><h1>{title}</h1><p>{body}</p></main></body></html>
"""


#: Story 43.5: the stations the dossier's ``check:`` stats measure, each fixture package with a known line count.
STATIONS = ("atlas", "doctor", "herald", "marshal", "mason", "scribe", "steward", "warden")
# The fixture's stamped inputs (HERALD-CAP-33's shape): the Infographic Deck's one input, the pptx's two.
ALPHA_POSTER_REL = "presentations/fx-alpha/project/Alpha Infographic standalone.html"
ALPHA_PPTX_INPUTS = (
    ("presentations/fx-alpha/src/marp/fx-alpha-deck-2026-01-01.md", "a1" * 32),
    ("presentations/fx-alpha/facts.yaml", "b2" * 32),
)


def _package(pkg: Path, name: str, src_lines: int, files: int, test_lines: int) -> dict[str, int]:
    for n in range(files):
        lines = src_lines - (files - 1) if n == 0 else 1
        write(pkg / "src" / "pyforge" / name / f"mod{n}.py", "x = 1\n" * lines)
    write(pkg / "tests" / "test_mod.py", "y = 2\n" * test_lines)
    write(pkg / "pyproject.toml", '[project]\nrequires-python = ">=3.14"\n')
    return {"src_lines": src_lines, "src_files": files, "test_lines": test_lines}


def _initiative(station: str, stories: int, epics: int) -> kit.Initiative:
    """A station's fixture initiative: ``stories`` done stories in the first of ``epics`` epics whose own files read
    ``done``, then an open epic holding a backlog, a blocked, a built and a dropped story."""
    done = tuple(kit.Entry(id=n, title=f"done story {n}", plan=kit.Plan(status="done")) for n in range(1, stories + 1))
    closed = [
        kit.Epic(id=n, title=f"Epic {n}", entries=done if n == 1 else (), frontmatter={"status": "done"})
        for n in range(1, epics + 1)
    ]
    still_open = (
        kit.Entry(id=1, title="open story", story={}),
        kit.Entry(id=2, title="held story", plan=kit.Plan(status="blocked")),
        kit.Entry(id=3, title="built story", plan=kit.Plan(status="built")),
        kit.Entry(id=4, title="dropped story", plan=kit.Plan(status="dropped")),
    )
    open_epic = kit.Epic(id=epics + 1, title="Open epic", entries=still_open, frontmatter={"status": "in-progress"})
    return kit.Initiative(name=station, epics=(*closed, open_epic))


def station_packages(root: Path) -> dict[str, dict[str, int]]:
    """A package per station under ``root/src/shared/packages/`` with known counts, for ``verify_claims.py``'s
    measurer (Story 43.5): station ``i`` has ``1000 + 7 * i`` source lines in ``2 + i`` files and ``500 + i`` test
    lines. Story 51.1 adds what the dossier's other counted figures read, which Story 74.2 builds as each station's
    initiative in a kit-built ticket tree (``pyforge.testing_kit.ticket_store``): ``3 + i`` stories done in the first of
    ``1 + i`` epics whose own files read ``done``, and an open epic holding a backlog, a blocked, a built and a dropped
    story (one open, one blocked, one built; the dropped one in no figure); and ``pyforge-core`` (the scale table's
    ``core`` row), with 600 source lines in 4 files and 300 test lines. Returns ``{station: {"src_lines", "src_files",
    "test_lines", "stories", "epics"}, "core": {"src_lines", "src_files", "test_lines"}}``."""
    packages = root / "src" / "shared" / "packages"
    counts = {}
    initiatives = []
    for i, station in enumerate(STATIONS):
        counts[station] = _package(packages / f"pyforge-{station}", station, 1000 + 7 * i, 2 + i, 500 + i)
        stories, epics = 3 + i, 1 + i
        initiatives.append(_initiative(station, stories, epics))
        counts[station] |= {"stories": stories, "epics": epics}
    kit.build_store(root, initiatives)
    counts["core"] = _package(packages / "pyforge-core", "core", 600, 4, 300)
    return counts


def fixture_tree(root: Path, *, second_pptx: bool = False, exports: bool = False) -> Path:
    """Two families and a third deck with no poster: Alpha with every view, a stamped Infographic Deck and
    a stamped PPTX; Beta with no Executive Summary, no PPTX and no sidecar; Gamma with only a facts.yaml.
    ``exports`` adds a Kedro-Viz and a Vizro export to the build input, ``docs/dashboard/``, and one board as steward's
    ``deploy static`` publishes it there (Story 43.3's review: the tree AD-21 gives ``/dashboard/`` mounts whole)."""
    site = site_yml(REPO_ROOT)
    site["infographics"] = {
        "include": [
            "presentations/fx-alpha/project/*Infographic standalone.html",
            "presentations/fx-beta/project/*Infographic standalone.html",
            "presentations/fx-gamma/project/*Infographic standalone.html",
        ],
        "exclude": [],
        "inject_backbar": True,
        "overrides": {
            "presentations/fx-alpha/project/Alpha Infographic standalone.html": {
                "title": "Alpha",
                "description": "The first fixture family.",
                "order": 20,
            },
            "Beta Infographic standalone.html": {"order": 10},
        },
    }
    write(root / SITE_YML_REL, yaml.safe_dump(site, sort_keys=False, allow_unicode=True))
    write(root / DOSSIER_REL, (REPO_ROOT / DOSSIER_REL).read_text(encoding="utf-8"))
    station_packages(root)  # Story 43.5: the dossier's measured stats count these

    alpha = root / "presentations" / "fx-alpha"
    write(alpha / "project" / "Alpha Infographic standalone.html", POSTER.format(title="Alpha poster", body="a" * 400))
    deck = write(
        alpha / "project" / "Alpha - Infographic Deck.dc.html", POSTER.format(title="Alpha deck", body="d" * 300)
    )
    # A stamp as pyforge.herald.stamps writes it: one input's sha256 by repository path, and the tools.
    write(
        Path(f"{deck}.stamp.json"),
        json.dumps({"inputs": {ALPHA_POSTER_REL: "0123456789abcdef" * 4}, "tools": {"pyforge-herald": "0.1.0"}}),
    )
    summary = write(
        alpha / "project" / "Alpha - Executive Summary.dc.html", POSTER.format(title="Alpha summary", body="e" * 200)
    )
    # The retired tree-and-etag shape records no input: it reads as unstamped.
    write(Path(f"{summary}.stamp.json"), json.dumps({"tree": "fedcba9876543210", "etag": "etag-alpha-summary"}))
    pptx = write(alpha / "src" / "pptx" / "fx-alpha-deck-2026-01-01.pptx", b"PK\x03\x04alpha")
    write(
        Path(f"{pptx}.stamp.json"),
        json.dumps({"inputs": dict(ALPHA_PPTX_INPUTS), "tools": {"marp-cli": "4.2.3"}, "uncommitted": []}),
    )
    if second_pptx:
        write(alpha / "src" / "pptx" / "fx-alpha-deck-2026-02-01.pptx", b"PK\x03\x04alpha-2")
    write(alpha / "src" / "marp" / "fx-alpha-deck-2026-01-01.md", "# Alpha\n")
    write(alpha / "src" / "marp" / "fx-alpha-narration-2026-01-02.md", "# Alpha narration\n")
    write(
        alpha / "facts.yaml",
        "deck: fx-alpha\nderived_at: '2026-01-02T00:00:00Z'\nfacts:\n  - id: one\n    value: '1'\n",
    )

    beta = root / "presentations" / "fx-beta"
    write(beta / "project" / "Beta Infographic standalone.html", POSTER.format(title="Beta &amp; Co", body="b" * 400))
    write(beta / "project" / "Beta - Infographic Deck.dc.html", POSTER.format(title="Beta deck", body="d" * 300))
    write(beta / "src" / "marp" / "fx-beta-2026-02-02.md", "# Beta\n")
    write(beta / "facts.yaml", "deck: fx-beta\nfacts: []\n")

    write(root / "presentations" / "fx-gamma" / "facts.yaml", "deck: fx-gamma\nfacts: []\n")

    if exports:
        dashboard = root / "docs" / "dashboard"
        write(dashboard / "README.md", "# docs/dashboard\n")
        write(dashboard / "kedro-viz" / "index.html", "<!doctype html><title>Kedro-Viz</title><p>graph</p>\n")
        write(dashboard / "kedro-viz" / "api" / "main", '{"nodes": []}\n')
        manifest = {"export_commit": "0123456789abcdef0123456789abcdef01234567", "export_date": "2026-10-15T09:23:50Z"}
        write(dashboard / "kedro-viz" / "manifest.json", json.dumps(manifest))
        write(dashboard / "vizro" / "index.html", "<!doctype html><title>Boards</title><p>boards</p>\n")
        write(dashboard / "vizro" / "estate" / "index.html", '<script src="../assets/plotly.min.js"></script>\n')
        write(
            dashboard / "vizro" / "assets" / "plotly.min.js",
            "/* plotly */ fetch('https://cdn.plot.ly/un/world_110m.json');\n",
        )
        write(dashboard / "vizro" / "manifest.json", json.dumps({**manifest, "boards": []}))
        write(dashboard / "fleet-board" / "index.html", "<!doctype html><title>Fleet board</title><p>board</p>\n")
        write(dashboard / ".vizro-staging" / "index.html", "<p>a gitignored staging leftover: never mounted</p>\n")
    # Story 77.2: gate on, the Pages loader derives facts and fails the build on emit failure.
    write(root / "docs/governance/guild-roster.json", json.dumps({"stations": list(STATIONS)}))
    subprocess.run(
        ["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", "-c", "commit.gpgsign=false", "init", "-q"],
        cwd=root,
        check=True,
        capture_output=True,
    )
    subprocess.run(
        ["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", "-c", "commit.gpgsign=false", "add", "-A"],
        cwd=root,
        check=True,
        capture_output=True,
    )
    subprocess.run(
        [
            "git",
            "-c",
            "user.name=t",
            "-c",
            "user.email=t@example.invalid",
            "-c",
            "commit.gpgsign=false",
            "commit",
            "-q",
            "-m",
            "fixture",
        ],
        cwd=root,
        check=True,
        capture_output=True,
    )
    return root


#: The environment a build reads its built-from line from (Story 43.5): a test sets it only through ``extra_env``,
#: so a build under CI's ``GITHUB_SHA`` renders what a local one does.
BUILT_FROM_ENV = ("GITHUB_SHA", "GITHUB_RUN_ID", "PAGES_BUILT_AT")
#: Story 61.1: every test build turns this on (``docs-site/src/loaders/shelf-docs-loader.ts``), so a docs page this
#: process's copy already rendered, from the same source and the same pipeline, keeps its rendering instead of taking
#: the markdown pipeline again (about 3 s of each build after a process's first). The copy links the real repository,
#: which no test edits, so what a page's links point at cannot change between a process's builds; the Pages build
#: leaves it off.
REUSE_RENDERED_ENV = "PAGES_REUSE_RENDERED_DOCS"


def astro_build(
    out: Path,
    *,
    root: Path | None = None,
    status: bool = False,
    tile: bool = False,
    history: bool = False,
    inputs: Path | None = None,
    extra_env: dict[str, str] | None = None,
) -> subprocess.CompletedProcess[str]:
    """``astro build`` into ``out`` for the public site URL (``SITE_URL``, recorded in ``out`` as ``pages-build``
    records it, so ``pages_check`` reads the same base path), over ``root`` when given, with
    ``pyforge.herald.status_pages`` (``status``), ``pyforge.herald.ci_surfaces_tile`` (``tile``) and
    ``pyforge.herald.deck_history`` (``history``, Story 69.2) as the Guild step would export them, and the build inputs
    from ``inputs`` when given. Story 72.1: a build another test in the run made under the same key is copied
    (``herald_build_cache``), so Astro runs once per key."""
    from herald_build_cache import run_cached_build

    require_astro()
    env = {k: v for k, v in node_env().items() if k not in BUILT_FROM_ENV}
    env.update({"PYFORGE_STATUS_PAGES": "1" if status else "0", "PYFORGE_CI_SURFACES_TILE": "1" if tile else "0"})
    env["PYFORGE_DECK_HISTORY"] = "1" if history else "0"
    env["PYFORGE_GATE_ROADMAP"] = "1"
    env["SITE_URL"] = SITE_URL
    env[REUSE_RENDERED_ENV] = "1"
    env.update(extra_env or {})
    if root is not None:
        env["HERALD_PAGES_REPO_ROOT"] = str(root)
    if inputs is not None:
        env["PAGES_BUILD_INPUTS_DIR"] = str(inputs)

    def build() -> subprocess.CompletedProcess[str]:
        seed_deck_facts(env)
        return subprocess.run(
            [NODE or "node", str(build_astro_bin()), "build", "--outDir", str(out)],
            cwd=build_site_dir(),
            env=env,
            capture_output=True,
            text=True,
            check=False,
        )

    argv = [NODE or "node", str(build_astro_bin()), "build", "--outDir", str(out)]
    done = run_cached_build(build, env=env, argv=argv, out=out)
    if done.returncode == 0:
        write(out / ".pages-build-site-url", f"{env['SITE_URL']}\n")
    return done


class Page(HTMLParser):
    """What a herald page links and offers: its body's anchors (not the shared menu), its cards, its
    downloads and its preview frames."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.hrefs: list[str] = []
        self.shots: list[tuple[str, str]] = []
        self.downloads: list[str] = []
        self.dl_meta: list[str] = []
        self.frames: list[dict[str, str]] = []
        self._shot: str | None = None
        self._capture: str | None = None
        self._text: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        a = {k: v or "" for k, v in attrs}
        if tag == "a" and "href" in a and "data-pf-menu-link" not in a and "site-brand" not in a.get("class", ""):
            self.hrefs.append(a["href"])
            if "shot" in a.get("class", "").split():
                self._shot = a["href"]
            if "download" in a:
                self._capture, self._text = "download", []
        elif tag == "h3" and self._shot is not None:
            self._capture, self._text = "shot", []
        elif tag == "span" and "dl-meta" in a.get("class", ""):
            self._capture, self._text = "meta", []
        elif tag == "iframe":
            self.frames.append(a)

    def handle_endtag(self, tag: str) -> None:
        text = " ".join("".join(self._text).split())
        if tag == "a" and self._capture == "download":
            self.downloads.append(text)
            self._capture = None
        elif tag == "h3" and self._capture == "shot":
            self.shots.append((self._shot or "", text))
            self._shot, self._capture = None, None
        elif tag == "span" and self._capture == "meta":
            self.dl_meta.append(text)
            self._capture = None
        if tag == "a":
            self._shot = None

    def handle_data(self, data: str) -> None:
        if self._capture:
            self._text.append(data)


def page(path: Path) -> Page:
    parsed = Page()
    parsed.feed(path.read_text(encoding="utf-8"))
    parsed.close()
    return parsed
