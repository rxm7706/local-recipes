"""Story 77.3 (HERALD-CAP-69): a test run derives each deck's facts once, and every test and site build reads them.

Each test here is a run of its own over a fixture repository: its own run directories, and a stand-in for Astro that
asks the real loader for every deck's ledger, as the docs site's pages do. A ``sitecustomize`` module counts every
``scripts/deck_facts.py`` process that starts, whoever starts it, so the count does not rest on the harness's word.
"""

from __future__ import annotations

import ast
import json
import os
import subprocess
import sys
from collections.abc import Callable
from pathlib import Path

import pages_astro
import pytest
import yaml
from pages_astro import DOCS_SITE, astro_build, derived_facts_file, fixture_tree, needs_astro, write

# This module builds over the build helper, which reads the repository's docs-site/, so it runs in the live-tree half.
pytestmark = pytest.mark.live_tree

TESTS = Path(__file__).resolve().parents[1]
DECKS = ["fx-alpha", "fx-beta", "fx-gamma"]

_OBSERVER = """\
import os, sys
argv = getattr(sys, "orig_argv", [])
at = next((i for i, a in enumerate(argv) if a.endswith("deck_facts.py")), None)
if at is not None:
    with open(os.environ["DECK_FACTS_OBSERVER_LOG"], "a", encoding="utf-8") as log:
        log.write(argv[at + 1] + "\\n")
"""

#: Stands in for Astro's bin: reads every deck's ledger through the real loader and writes them into ``--outDir``. As the
#: real pages do, it reads the decks of the tree it builds (the deck families) and those of its own checkout
#: (``/facts.json``, ``src/lib/agent-data.ts``), which differ when ``HERALD_PAGES_REPO_ROOT`` names another tree.
_FAKE_ASTRO = """\
import fs from 'node:fs';
import path from 'node:path';
import { derivedFactsPath, heraldPagesRoot } from %s;
const out = process.argv[process.argv.indexOf('--outDir') + 1];
const read = {};
for (const root of new Set([heraldPagesRoot(), path.dirname(process.cwd())])) {
  for (const slug of fs.readdirSync(path.join(root, 'presentations')).sort()) {
    const file = derivedFactsPath(root, slug);
    read[slug] = { tracked: !file.includes('docs-site/build/'), text: fs.readFileSync(file, 'utf8') };
  }
}
fs.mkdirSync(out, { recursive: true });
fs.writeFileSync(path.join(out, 'read.json'), JSON.stringify(read));
"""

#: One xdist worker's part of a run: two site builds under different keys, and a test that asks for each deck. The two
#: workers start together and take the parts in opposite orders, so both ask for the first deck at once.
_WORKER = """\
import sys, time
from pathlib import Path
import pages_astro
pages_astro.REPO_ROOT = Path(sys.argv[1])
out, other = Path(sys.argv[2]), Path(sys.argv[3])

def build():
    for status in (False, True):
        done = pages_astro.astro_build(out / str(status), status=status)
        assert done.returncode == 0, done.stderr

def read():
    for deck in sys.argv[4:]:
        path = pages_astro.derived_facts_file(pages_astro.REPO_ROOT, deck, gate_on=True)
        assert isinstance(path, str), path
        (out / f"{deck}.yaml").write_bytes(Path(path).read_bytes())

pages_astro.build_site_dir()
out.mkdir()
(out / "ready").touch()
deadline = time.monotonic() + 60
while not (other / "ready").exists():
    assert time.monotonic() < deadline, "the other worker never started"
    time.sleep(0.005)
for part in (build, read) if out < other else (read, build):
    part()
"""


@pytest.fixture
def repo(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """A fixture repository standing in for the live one, in this process and in the workers it starts."""
    root = fixture_tree(tmp_path / "repo")
    write(root / "pixi.toml", "")
    (root / "scripts").mkdir()
    (root / "scripts" / "deck_facts.py").symlink_to(DOCS_SITE.parent / "scripts" / "deck_facts.py")
    loader = DOCS_SITE / "src" / "loaders" / "herald-pages-loader.ts"
    write(
        root / "docs-site" / "node_modules" / "astro" / "bin" / "astro.mjs", _FAKE_ASTRO % json.dumps(loader.as_uri())
    )
    monkeypatch.setattr(pages_astro, "REPO_ROOT", root)
    monkeypatch.setattr(pages_astro, "_BUILD_TREE", None)
    return root


@pytest.fixture
def new_run(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Callable[[str], None]:
    """Starts a run: its own build cache and its own deck facts, as ``tests/conftest.py`` gives each session."""

    def start(name: str) -> None:
        for variable in ("HERALD_BUILD_CACHE_ROOT", "HERALD_DECK_FACTS_ROOT"):
            directory = tmp_path / name / variable.lower()
            directory.mkdir(parents=True)
            monkeypatch.setenv(variable, str(directory))

    start("run")
    return start


@pytest.fixture
def derivations(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Callable[[], list[str]]:
    """The decks ``deck_facts.py`` derived since the test began, one entry per process that ran."""
    log = tmp_path / "derivations.log"
    write(tmp_path / "observer" / "sitecustomize.py", _OBSERVER)
    inherited = os.environ.get("PYTHONPATH")
    monkeypatch.setenv("PYTHONPATH", os.pathsep.join([str(tmp_path / "observer"), *([inherited] if inherited else [])]))
    monkeypatch.setenv("DECK_FACTS_OBSERVER_LOG", str(log))
    return lambda: sorted(log.read_text(encoding="utf-8").split()) if log.is_file() else []


def _read_by_build(out: Path) -> dict[str, dict]:
    return json.loads((out / "read.json").read_text(encoding="utf-8"))


def _value(text: str, fact: str) -> str:
    return next(str(row["value"]) for row in yaml.safe_load(text)["facts"] if row["id"] == fact)


@needs_astro
@pytest.mark.usefixtures("new_run")
def test_a_run_derives_each_deck_once(repo: Path, tmp_path: Path, derivations: Callable[[], list[str]]) -> None:
    """HERALD-CAP-69 once: two workers, each with two site builds and a test that reads every deck, derive each deck
    once between them, and all read the same ledger."""
    outs = [tmp_path / "worker-0", tmp_path / "worker-1"]
    env = {**os.environ, "PYTHONPATH": os.pathsep.join([os.environ["PYTHONPATH"], str(TESTS / "meta")])}
    workers = [
        subprocess.Popen(
            [sys.executable, "-c", _WORKER, str(repo), str(out), str(other), *DECKS],
            env=env,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
        )
        for out, other in (outs, outs[::-1])
    ]
    said = [worker.communicate()[0] for worker in workers]
    assert [worker.returncode for worker in workers] == [0, 0], "\n".join(said)
    assert derivations() == DECKS
    for deck in DECKS:
        ledgers = {(out / f"{deck}.yaml").read_text(encoding="utf-8") for out in outs}
        built = [_read_by_build(out / status)[deck] for out in outs for status in ("False", "True")]
        assert {entry["text"] for entry in built} == ledgers
        assert len(ledgers) == 1
        assert not any(entry["tracked"] for entry in built)


@needs_astro
@pytest.mark.usefixtures("new_run")
def test_a_build_of_another_tree_takes_the_runs_facts_too(
    repo: Path, tmp_path: Path, derivations: Callable[[], list[str]]
) -> None:
    """HERALD-CAP-69 once: a build over another tree derives that tree's own decks, and reads the live decks
    ``/facts.json`` publishes from the run."""
    other = tmp_path / "other"
    write(other / "presentations" / "other-deck" / "facts.yaml", "deck: other-deck\nfacts: []\n")
    write(other / "docs" / "governance" / "guild-roster.json", json.dumps({"stations": ["herald"]}))
    for command in (["init", "-q"], ["add", "-A"], ["commit", "-q", "-m", "fixture"]):
        identity = ["-c", "user.name=t", "-c", "user.email=t@example.invalid", "-c", "commit.gpgsign=false"]
        subprocess.run(["git", *identity, *command], cwd=other, check=True, capture_output=True)
    assert isinstance(derived_facts_file(repo, "fx-alpha", gate_on=True), str)
    done = astro_build(tmp_path / "another", root=other)
    assert done.returncode == 0, done.stderr
    assert sorted(_read_by_build(tmp_path / "another")) == [*DECKS, "other-deck"]
    for deck in DECKS:
        assert isinstance(derived_facts_file(repo, deck, gate_on=True), str)
    assert derivations() == [*DECKS, "other-deck"]


@needs_astro
def test_the_next_run_derives_from_the_live_sources_again(
    repo: Path, new_run: Callable[[str], None], derivations: Callable[[], list[str]]
) -> None:
    """HERALD-CAP-69 live: what one run derived never reaches the next, which reads the sources as they now are."""
    roster = repo / "docs" / "governance" / "guild-roster.json"

    def stations() -> str:
        path = derived_facts_file(repo, "fx-alpha", gate_on=True)
        assert isinstance(path, str), path
        return _value(Path(path).read_text(encoding="utf-8"), "guild_stations")

    before = stations()
    assert "herald" in before
    write(roster, json.dumps({"stations": ["herald"]}))
    assert stations() == before
    new_run("next")
    assert stations() == "herald"
    assert derivations() == ["fx-alpha", "fx-alpha"]


@needs_astro
@pytest.mark.usefixtures("new_run")
def test_a_failed_derivation_is_named_and_not_kept(repo: Path) -> None:
    """HERALD-CAP-69 live: a derivation that fails reaches the test that asked, and the run derives again after it."""
    roster = repo / "docs" / "governance" / "guild-roster.json"
    good = roster.read_text(encoding="utf-8")
    write(roster, "{not json")
    failed = derived_facts_file(repo, "fx-alpha", gate_on=True)
    assert isinstance(failed, dict) and "derived facts failed for fx-alpha" in failed["message"], failed
    write(roster, good)
    path = derived_facts_file(repo, "fx-alpha", gate_on=True)
    assert isinstance(path, str), path
    assert "herald" in _value(Path(path).read_text(encoding="utf-8"), "guild_stations")


@needs_astro
@pytest.mark.usefixtures("new_run")
def test_with_the_gate_off_nothing_is_derived(repo: Path, tmp_path: Path, derivations: Callable[[], list[str]]) -> None:
    """HERALD-CAP-69 flag: with ``pyforge.herald.gate.roadmap`` off a build and a test read the hand-kept ledgers."""
    done = astro_build(tmp_path / "out", extra_env={"PYFORGE_GATE_ROADMAP": "0"})
    assert done.returncode == 0, done.stderr
    for deck, entry in _read_by_build(tmp_path / "out").items():
        kept = repo / "presentations" / deck / "facts.yaml"
        assert entry == {"tracked": True, "text": kept.read_text(encoding="utf-8")}
        assert derived_facts_file(repo, deck, gate_on=False) == str(kept)
    assert derivations() == []


def _functions(path: Path) -> list[ast.FunctionDef]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    return [node for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)]


def _runs(function: ast.FunctionDef) -> list[str]:
    """The source of each ``subprocess`` call in ``function``."""
    calls = [node for node in ast.walk(function) if isinstance(node, ast.Call)]
    return [ast.unparse(call) for call in calls if ast.unparse(call.func).startswith("subprocess.")]


def test_every_site_build_takes_the_runs_facts() -> None:
    """HERALD-CAP-69 once: each function that starts Astro first places the run's ledgers in the process's copy."""
    builders = {
        f"{path.name}::{function.name}": "seed_deck_facts(env)" in ast.unparse(function)
        for path in [TESTS / "meta" / "pages_astro.py", *sorted(TESTS.rglob("test_*.py"))]
        for function in _functions(path)
        if any("'build', '--outDir'" in call for call in _runs(function))
    }
    assert {"pages_astro.py::astro_build", "test_agent_surface_and_changes.py::_astro"} <= set(builders)
    assert [name for name, seeded in builders.items() if not seeded] == []


def test_no_test_derives_the_live_tree_itself() -> None:
    """HERALD-CAP-69 once: a test reads a live deck through ``derived_facts_file``, never by running ``deck_facts.py``
    over the repository."""
    offenders = [
        f"{path.name}::{function.name}"
        for path in sorted(TESTS.rglob("test_*.py"))
        for function in _functions(path)
        for call in [*_runs(function), *(ast.unparse(n) for n in ast.walk(function) if isinstance(n, ast.Call))]
        if ("deck_facts.py" in call or "facts_py" in call or call.startswith("_facts_emit("))
        and ("str(REPO_ROOT)" in call or "str(_repo_root())" in call or "_facts_emit(REPO_ROOT" in call)
    ]
    assert sorted(set(offenders)) == []
