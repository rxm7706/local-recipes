"""Meta-test: the scoped spec-surface stamp refuses an unreconciled path
(Story 82.3, DW-9-1-1; MARSHL-CAP-235), restated on the ticket tree after doctor Story 83.4.

``scripts/spec_surface_check.py --write-baseline --spec KEY`` merges every file KEY's surface matches, so a drifted
file under a broad glob used to be absorbed as reconciled with no trace. Now a path that differs from KEY's baseline
entry stamps only when it is ``--accept``ed or KEY's contract moved since the baseline AND one of the Spec's
``Surface reconcile`` lines names it (Doctor's clean-pass bar); otherwise the whole stamp refuses, exit 1, baseline
untouched. A spec with no baseline entry and the unscoped stamp are unchanged.

Doctor Story 83.4 (DOCTOR-CAP-59) moved the Spec's surface into its initiative's ticket: a key is
``<initiative>/<Spec slug>``, and a Spec's contract is its own ``Surface reconcile`` lines on the initiative's
``.memlog.md`` (several Specs share that file, so a line for one Spec does not move another's). Each fixture here is
built with the testing kit: an initiative whose ticket names the Specs' surfaces, and a memlog.

The script lives at the repo root, outside this package; the station's own suite owns its tests, loading it by path
(the ``test_fleet_picture_*.py`` precedent) against a miniature fixture git repo -- a patched copy of the script with
``REPO_ROOT`` repointed, run as a child process whose ``PYTHONPATH`` names this checkout's ``pyforge-core`` and
``pyforge-doctor`` sources (the script imports the verdict's reader from them), the harness shape in
``.agents/skills/conda-forge-expert/tests/meta/test_spec_surface_check.py``, whose own fixtures this file
deliberately does not touch. The stamp's own v7 behaviour (the line it appends, ``--prune``, ``--reason``) is held
by doctor's ``tests/unit/test_live_sources_chain_spec_surface.py`` and ``tests/scripts/test_spec_surface_prune.py``;
two cases of this file's v6 form that doctor's tests hold in full are retired, not restated: an unknown spec key
exits 2 naming the known ones (``test_a_v6_key_is_unknown_to_a_scoped_stamp``), and a scoped stamp with nothing
drifted still stamps (the second stamp of ``test_a_first_stamp_names_the_count_and_an_unchanged_stamp_appends_nothing``).
"""

from __future__ import annotations

import importlib.util
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest
from pyforge.core import planning_store
from pyforge.testing_kit import ticket_store as kit

# Story 116.2 (MARSHL-CAP-305): this module reads the repository outside this package, so it runs in the live-tree
# half; it finds the repository root when a test runs, never at import, so the module imports off the tree (the
# package half collects it before the marker deselects it).
pytestmark = pytest.mark.live_tree

#: A contributor's own git config must not decide whether this suite passes (the doctor tests' scrub).
_LEAKY_GIT_VARS = (
    "GIT_DIR",
    "GIT_WORK_TREE",
    "GIT_INDEX_FILE",
    "GIT_OBJECT_DIRECTORY",
    "GIT_CEILING_DIRECTORIES",
    "GIT_COMMON_DIR",
)

_ALPHA = "marshal/alpha"
_BETA = "marshal/beta"
_INITIATIVE = "marshal"


@pytest.fixture(autouse=True)
def _isolate_git_env(monkeypatch: pytest.MonkeyPatch) -> None:
    for var in _LEAKY_GIT_VARS:
        monkeypatch.delenv(var, raising=False)


def _checkout() -> Path:
    # tests/meta -> tests -> pyforge-marshal -> packages -> shared -> src -> repo root
    return Path(__file__).resolve().parents[6]


def _checker_path() -> Path:
    return _checkout() / "scripts" / "spec_surface_check.py"


def _build(root: Path, surfaces: dict[str, list[str]], *, memlog: str | None = "- (note) initial\n") -> Path:
    """The initiative's folder: its ticket names each Spec slug's surface; ``memlog`` is the text of its
    ``.memlog.md`` (``None`` leaves what is there)."""
    built = kit.build_store(root, [kit.Initiative(name=_INITIATIVE, frontmatter={"surface": surfaces}, memlog=memlog)])
    return built.initiatives[_INITIATIVE]


def _memlog(repo: Path) -> Path:
    return planning_store.initiative_dir(repo, _INITIATIVE) / ".memlog.md"


def _track(repo: Path) -> None:
    """Stage every file: the stamp reads ``git ls-files``."""
    subprocess.run(["git", "add", "-A"], cwd=repo, check=True)


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    """Two Specs of one initiative: alpha governs ``a.py`` and ``a2.py``, beta governs ``b.py``. Every file is staged
    and the baseline is stamped once, so each test starts from a fully reconciled tree."""
    _build(tmp_path, {"alpha": ["a.py", "a2.py"], "beta": ["b.py"]})
    for name in ("a.py", "a2.py", "b.py"):
        (tmp_path / name).write_text("x = 1\n", encoding="utf-8")
    (tmp_path / "scripts").mkdir()
    subprocess.run(["git", "init", "-q"], cwd=tmp_path, check=True)
    _track(tmp_path)
    assert _stamp(tmp_path).returncode == 0
    return tmp_path


def _checker(repo: Path) -> Path:
    """The script loaded by path, with ``REPO_ROOT`` repointed at ``repo``."""
    source = _checker_path().read_text(encoding="utf-8")
    patched = source.replace("REPO_ROOT = Path(__file__).resolve().parent.parent", f"REPO_ROOT = Path({str(repo)!r})")
    assert patched != source, "the script's REPO_ROOT line moved; update this harness"
    destination = repo / "scripts" / "checker.py"
    destination.write_text(patched, encoding="utf-8")
    return destination


def _run(repo: Path, *args: str) -> subprocess.CompletedProcess[str]:
    """The patched script as a child process. Its ``REPO_ROOT`` is the fixture, so the sources of the reader it
    imports (``pyforge.doctor``) come from this checkout, by ``PYTHONPATH``."""
    sources = [str(_checkout() / "src" / "shared" / "packages" / p / "src") for p in ("pyforge-core", "pyforge-doctor")]
    env = {**os.environ, "PYTHONPATH": os.pathsep.join([*sources, *filter(None, [os.environ.get("PYTHONPATH")])])}
    return subprocess.run(
        [sys.executable, str(_checker(repo)), *args], capture_output=True, text=True, cwd=repo, check=False, env=env
    )


def _stamp(repo: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return _run(repo, "--write-baseline", *args)


def _baseline_path(repo: Path) -> Path:
    return repo / "scripts" / ".spec-surface-baseline.json"


def _baseline(repo: Path) -> dict:
    return json.loads(_baseline_path(repo).read_text(encoding="utf-8"))


def _drift(repo: Path, name: str = "a.py", text: str = "x = 2\n") -> None:
    (repo / name).write_text(text, encoding="utf-8")


def _narrate(repo: Path, slug: str, text: str) -> None:
    """Append a ``Surface reconcile`` line for Spec ``slug`` to the initiative's memlog, as an agent writes one. A
    scoped stamp refuses a drifted path its Spec's lines do not name, so a test that drifts a governed file and then
    scoped-stamps its Spec narrates first: the Spec's lines must move AND name the path, the rule
    ``gather_spec_surface`` reads as reconciled."""
    memlog = _memlog(repo)
    memlog.write_text(
        memlog.read_text(encoding="utf-8") + f"- (event) Surface reconcile 2026-12-16 ({slug}): {text}\n",
        encoding="utf-8",
    )


def test_the_script_is_loadable_by_path_with_the_new_surface() -> None:
    """The harness's own premise: the file exists where this package expects it
    and carries the stamp rule and the ``--accept`` flag."""
    spec = importlib.util.spec_from_file_location("spec_surface_check_under_test", _checker_path())
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    assert hasattr(module, "StampRefused")
    assert "--accept" in _checker_path().read_text(encoding="utf-8")


def test_a_drifted_path_the_memlog_does_not_name_refuses_and_leaves_the_baseline_byte_identical(repo: Path) -> None:
    before = _baseline_path(repo).read_bytes()
    _drift(repo)

    result = _stamp(repo, "--spec", _ALPHA)

    assert result.returncode == 1
    assert f"{_ALPHA}: a.py (changed)" in result.stderr
    # The refusal names the explicit form that accepts the path.
    assert f"python scripts/spec_surface_check.py --write-baseline --spec {_ALPHA} --accept a.py" in result.stderr
    assert "baseline untouched" in result.stderr
    assert _baseline_path(repo).read_bytes() == before
    assert not _baseline_path(repo).with_name(".spec-surface-baseline.json.tmp").exists()


def test_every_unreconciled_path_is_listed_with_how_it_differs(repo: Path) -> None:
    (repo / "a3.py").write_text("x = 3\n", encoding="utf-8")
    _track(repo)
    _build(repo, {"alpha": ["a.py", "a2.py", "a3.py"], "beta": ["b.py"]}, memlog=None)
    (repo / "a2.py").unlink()
    _drift(repo)

    result = _stamp(repo, "--spec", _ALPHA)

    assert result.returncode == 1
    assert f"{_ALPHA}: a.py (changed)" in result.stderr
    assert f"{_ALPHA}: a2.py (removed)" in result.stderr
    assert f"{_ALPHA}: a3.py (added)" in result.stderr
    assert "--accept a.py --accept a2.py --accept a3.py" in result.stderr


def test_an_explicitly_accepted_path_stamps_the_spec(repo: Path) -> None:
    before = _baseline(repo)
    _drift(repo)

    result = _stamp(repo, "--spec", _ALPHA, "--accept", "a.py")

    assert result.returncode == 0, result.stderr
    after = _baseline(repo)
    assert after[_ALPHA] != before[_ALPHA]
    assert after[_BETA] == before[_BETA]


def test_accepting_one_path_does_not_accept_another(repo: Path) -> None:
    before = _baseline_path(repo).read_bytes()
    _drift(repo)
    _drift(repo, "a2.py")

    result = _stamp(repo, "--spec", _ALPHA, "--accept", "a.py")

    assert result.returncode == 1
    assert "a2.py (changed)" in result.stderr
    assert "a.py (changed)" not in result.stderr
    assert _baseline_path(repo).read_bytes() == before


def test_a_path_named_on_a_memlog_that_moved_stamps_without_accept(repo: Path) -> None:
    before = _baseline(repo)
    _drift(repo)
    _narrate(repo, "alpha", "a.py")

    result = _stamp(repo, "--spec", _ALPHA)

    assert result.returncode == 0, result.stderr
    assert _baseline(repo)[_ALPHA] != before[_ALPHA]


def test_a_memlog_that_moved_without_naming_the_path_still_refuses(repo: Path) -> None:
    """Doctor reads this as ``drift-presumed``: confirmation is the operator's."""
    before = _baseline_path(repo).read_bytes()
    _drift(repo)
    _narrate(repo, "alpha", "something unrelated")

    result = _stamp(repo, "--spec", _ALPHA)

    assert result.returncode == 1
    assert "a.py (changed)" in result.stderr
    assert _baseline_path(repo).read_bytes() == before


def test_a_memlog_that_names_the_path_but_did_not_move_since_the_baseline_refuses(tmp_path: Path) -> None:
    """A stale mention from an earlier reconcile must not launder a fresh edit
    (Doctor reads that as ``drift``, not reconciled)."""
    _build(
        tmp_path,
        {"alpha": ["a.py"]},
        memlog="- (event) Surface reconcile 2026-12-01 (alpha): a.py\n",
    )
    (tmp_path / "a.py").write_text("x = 1\n", encoding="utf-8")
    (tmp_path / "scripts").mkdir()
    subprocess.run(["git", "init", "-q"], cwd=tmp_path, check=True)
    _track(tmp_path)
    assert _stamp(tmp_path).returncode == 0
    before = _baseline_path(tmp_path).read_bytes()
    _drift(tmp_path)

    result = _stamp(tmp_path, "--spec", _ALPHA)

    assert result.returncode == 1
    assert f"{_ALPHA}: a.py (changed)" in result.stderr
    assert _baseline_path(tmp_path).read_bytes() == before


def test_one_refusal_stamps_none_of_the_named_specs(repo: Path) -> None:
    """Every named spec is checked before any write: beta is reconciled, alpha
    is not, so neither stamps."""
    before = _baseline_path(repo).read_bytes()
    _drift(repo)
    _drift(repo, "b.py", "y = 2\n")
    _narrate(repo, "beta", "b.py")

    result = _stamp(repo, "--spec", _BETA, "--spec", _ALPHA)

    assert result.returncode == 1
    assert f"{_ALPHA}: a.py (changed)" in result.stderr
    assert f"{_BETA}:" not in result.stderr
    assert _baseline_path(repo).read_bytes() == before


def test_a_spec_with_no_baseline_entry_stamps_as_today(repo: Path) -> None:
    entries = _baseline(repo)
    del entries[_ALPHA]
    _baseline_path(repo).write_text(json.dumps(entries, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    _drift(repo)

    result = _stamp(repo, "--spec", _ALPHA)

    assert result.returncode == 0, result.stderr
    assert _ALPHA in _baseline(repo)


def test_a_spec_with_an_unusable_baseline_entry_stamps_as_today(repo: Path) -> None:
    entries = _baseline(repo)
    entries[_ALPHA] = "not-an-object"
    _baseline_path(repo).write_text(json.dumps(entries) + "\n", encoding="utf-8")
    _drift(repo)

    result = _stamp(repo, "--spec", _ALPHA)

    assert result.returncode == 0, result.stderr
    assert isinstance(_baseline(repo)[_ALPHA], dict)


def test_the_unscoped_stamp_is_unchanged_and_accepts_every_drifted_path(repo: Path) -> None:
    before = _baseline(repo)
    _drift(repo)
    _drift(repo, "b.py", "y = 2\n")

    result = _stamp(repo)

    assert result.returncode == 0, result.stderr
    after = _baseline(repo)
    assert after[_ALPHA] != before[_ALPHA]
    assert after[_BETA] != before[_BETA]


@pytest.mark.parametrize(
    "args",
    [
        pytest.param(["--accept", "a.py"], id="without-write-baseline"),
        pytest.param(["--write-baseline", "--accept", "a.py"], id="without-spec"),
    ],
)
def test_accept_outside_a_scoped_stamp_is_a_usage_error(repo: Path, args: list[str]) -> None:
    before = _baseline_path(repo).read_bytes()

    result = _run(repo, *args)

    assert result.returncode == 2
    assert "--accept only makes sense with" in result.stderr
    assert _baseline_path(repo).read_bytes() == before


def test_a_dot_slash_accept_path_matches_the_repo_relative_path(repo: Path) -> None:
    _drift(repo)

    result = _stamp(repo, "--spec", _ALPHA, "--accept", "./a.py")

    assert result.returncode == 0, result.stderr
