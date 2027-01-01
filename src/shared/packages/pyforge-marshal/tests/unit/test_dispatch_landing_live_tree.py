"""Story 53.4: the co-governor spec-surface reconcile, run against this checkout's stamp and memlog scripts.

Story 116.3 (MARSHL-CAP-305): the three ``test_dispatch_landing.py`` tests that build their fixture
repository from this checkout's ``scripts/spec_surface_check.py`` (patched to the fixture's root) and
``scripts/memlog.py`` (copied; ``_bmad/scripts/memlog.py`` until steward Story 164.2) moved here, marked ``live_tree``; the root is found when a test runs, never at
import, and a missing script fails the test, never skips it. Every other landing test stays in
``test_dispatch_landing.py``, which keeps the fakes both files use.

Doctor Story 83.4 moved the Spec's surface into its initiative's ticket: a key is ``<initiative>/<spec slug>``, the
Specs of one initiative share its ``.memlog.md``, and a Spec is reconciled by a ``Surface reconcile`` line naming
its slug and the file's full path. The fixture is a store built with the testing kit (two co-governing Specs of one
initiative); the stamp script runs as a child whose ``PYTHONPATH`` names this checkout's ``pyforge-core`` and
``pyforge-doctor`` sources, and the landing's in-process load of it finds them through ``sys.path``.
"""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest
from pyforge.core import planning_store
from pyforge.core.process import ProcessResult
from pyforge.testing_kit import ticket_store as kit
from test_dispatch_landing import (
    _BASELINE_PATH,
    FakeProcess,
    _calls,
    _committed_paths,
    _doctor_answer,
    _install_fake_spec_surface,
    _ReconcileVcs,
    _spec_args,
)

from pyforge.marshal.core.identity import normalize
from pyforge.marshal.dispatch_land import (
    _initiative_memlog,
    _load_spec_surface_check,
    _own_path_stamp_refusals,
    _reconcile_spec_surface_drift,
)

pytestmark = pytest.mark.live_tree


def _flag_tree_with_narrowed_docs_checks_off(tmp_path: Path) -> Path:
    """Copy this checkout's flags.json and pin Story 94.1's flag off.

    The live stamp is a child process, so it reads ``PYFORGE_FLAGS_PATH``.
    Copy ``flags.json`` alone: a one-key tree drops ``pyforge.cutover_root``,
    and a sibling overlays file would still render this key on.
    """
    import json

    src = _repo_root() / "src" / "platform" / "config" / "flags.json"
    payload = json.loads(src.read_text(encoding="utf-8"))
    payload["flags"]["pyforge.doctor.narrowed_docs_checks"]["defaultVariant"] = "off"
    dest_dir = tmp_path / "flags-fallback"
    dest_dir.mkdir()
    dest = dest_dir / "flags.json"
    dest.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    return dest


@pytest.fixture(autouse=True)
def _stamp_fallback_flag_off(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Story 94.1: existing landing stamp tests exercise the flag-off fallback."""
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(_flag_tree_with_narrowed_docs_checks_off(tmp_path)))


_CO_GOV_INITIATIVE = "marshal"
_CO_GOV_STATION = "marshal/station"
_CO_GOV_CORE = "marshal/core"
_CO_GOV_PATH = "a.py"
_MEMLOG_TEXT = "---\ntopic: test\nupdated: 2026-10-06T00:00\n---\n\n- (note) initial\n"


def _repo_root() -> Path:
    # tests/unit -> tests -> pyforge-marshal -> packages -> shared -> src -> this checkout's root, found when a
    # test runs, never at import
    return Path(__file__).resolve().parents[6]


@pytest.fixture(autouse=True)
def _doctor_sources_on_the_path(monkeypatch: pytest.MonkeyPatch) -> None:
    """The stamp script imports its reader (``pyforge.doctor``) from the sources it finds under its own ``REPO_ROOT``,
    which is the fixture here, so this checkout's ``pyforge-core`` and ``pyforge-doctor`` sources go on ``sys.path``
    (the landing's in-process load) and on the ``PYTHONPATH`` of every child (the stamp subprocess). A leaked git
    variable must not decide whether the fixture repository is the one the test built."""
    for var in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_OBJECT_DIRECTORY", "GIT_COMMON_DIR"):
        monkeypatch.delenv(var, raising=False)
    sources = [
        str(_repo_root() / "src" / "shared" / "packages" / p / "src") for p in ("pyforge-core", "pyforge-doctor")
    ]
    for source in reversed(sources):
        monkeypatch.syspath_prepend(source)
    monkeypatch.setenv("PYTHONPATH", os.pathsep.join([*sources, *filter(None, [os.environ.get("PYTHONPATH")])]))


def _fixture_memlog(repo: Path) -> Path:
    return planning_store.initiative_dir(repo, _CO_GOV_INITIATIVE) / ".memlog.md"


def _narrate(repo: Path, slug: str, text: str) -> None:
    """A ``Surface reconcile`` line for Spec ``slug`` on the initiative's memlog, as an agent writes one."""
    memlog = _fixture_memlog(repo)
    memlog.write_text(
        memlog.read_text(encoding="utf-8") + f"- (event) Surface reconcile 2026-12-16 ({slug}): {text}\n",
        encoding="utf-8",
    )


def _patched_stamp_script(repo: Path) -> Path:
    source = (_repo_root() / "scripts" / "spec_surface_check.py").read_text(encoding="utf-8")
    patched = source.replace(
        "REPO_ROOT = Path(__file__).resolve().parent.parent",
        f"REPO_ROOT = Path({str(repo)!r})",
    )
    assert patched != source
    destination = repo / "scripts" / "spec_surface_check.py"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(patched, encoding="utf-8")
    return destination


def _stamp_repo_baseline(repo: Path) -> None:
    subprocess.run(
        [sys.executable, str(repo / "scripts" / "spec_surface_check.py"), "--write-baseline"],
        cwd=repo,
        check=True,
        capture_output=True,
        text=True,
    )


def _co_governor_fixture_repo(tmp_path: Path) -> Path:
    """Two Specs of one initiative co-govern ``a.py`` with a stamped baseline."""
    kit.build_store(
        tmp_path,
        [
            kit.Initiative(
                name=_CO_GOV_INITIATIVE,
                frontmatter={"surface": {"station": [_CO_GOV_PATH], "core": [_CO_GOV_PATH]}},
                memlog=_MEMLOG_TEXT,
            )
        ],
    )
    (tmp_path / _CO_GOV_PATH).write_text("x = 1\n", encoding="utf-8")
    memlog_dest = tmp_path / "scripts" / "memlog.py"
    memlog_dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy(_repo_root() / "scripts" / "memlog.py", memlog_dest)
    subprocess.run(["git", "init", "-q"], cwd=tmp_path, check=True)
    subprocess.run(["git", "add", "-A"], cwd=tmp_path, check=True)
    _patched_stamp_script(tmp_path)
    _stamp_repo_baseline(tmp_path)
    return tmp_path


class _RealReconcileProcess:
    """Runs memlog and spec_surface_check subprocesses against the fixture repo; Doctor's command answers
    from the test's script."""

    def __init__(self) -> None:
        self.calls: list[tuple[list[str], Path]] = []
        self.doctor_calls: list[tuple[list[str], Path, float | None]] = []

    def run(self, tokens, *, cwd: Path, timeout_s: float | None = None):
        doctor = _doctor_answer(self.doctor_calls, tokens, cwd, timeout_s)
        if doctor is not None:
            return doctor
        self.calls.append((list(tokens), cwd))
        if len(tokens) > 1 and ("memlog.py" in tokens[1] or "spec_surface_check.py" in tokens[1]):
            completed = subprocess.run(tokens, cwd=cwd, capture_output=True, text=True, check=False)
            return ProcessResult(completed.returncode, completed.stdout, completed.stderr)
        return ProcessResult(returncode=0, stdout="", stderr="")


def test_reconcile_spec_surface_drift_reconciles_co_governor_doctor_cleared_by_overlap_tolerance(
    tmp_path: Path, monkeypatch
) -> None:
    """Story 53.4: when the session named a path only on its station spec, doctor's overlap
    tolerance emits no row, but the co-governor still refuses a scoped stamp until its Surface
    reconcile lines name the path. Doctor Story 83.4: the landing appends to the INITIATIVE's memlog
    (the file the stamp reads and appends to), and commits it with the baseline, since the stamp's own
    line is part of the contract the baseline records."""
    repo = _co_governor_fixture_repo(tmp_path)
    (repo / _CO_GOV_PATH).write_text("x = 2\n", encoding="utf-8")
    _narrate(repo, "station", _CO_GOV_PATH)
    _narrate(repo, "core", "unrelated story moved memlog")

    _install_fake_spec_surface(monkeypatch, ())
    process = _RealReconcileProcess()
    vcs = _ReconcileVcs(changed=(_CO_GOV_PATH,))
    outcome = _reconcile_spec_surface_drift(
        git_repo_root=repo,
        worktree=repo,
        head_branch="dispatch/pyforge-marshal/53.4",
        key=normalize("53-4-example"),
        run_id="run-53",
        vcs=vcs,
        process=process,
    )
    assert outcome.refuse is False, outcome.finding
    assert outcome.finding is not None and outcome.finding.code == "MRS-DISP-047"
    assert _CO_GOV_CORE in outcome.finding.message
    memlog = _fixture_memlog(repo)
    assert [Path(tokens[tokens.index("--path") + 1]) for tokens in _calls(process, "memlog.py")] == [memlog]
    assert _spec_args(_calls(process, "spec_surface_check.py")[0]) == [_CO_GOV_CORE]
    text = memlog.read_text(encoding="utf-8")
    assert f"landed (run run-53): {_CO_GOV_PATH}" in text
    assert f"(spec-surface stamp, {_CO_GOV_CORE})" in text
    relative = memlog.relative_to(repo)
    assert _committed_paths(vcs) == [(relative,), (Path(_BASELINE_PATH), relative)]


def test_reconcile_spec_surface_drift_without_stamp_refusal_expansion_leaves_co_governor_unnamed(
    tmp_path: Path, monkeypatch
) -> None:
    """Story 53.4 AC2: without the stamp-refusal expansion, a doctor-cleared co-governor stays unnamed."""
    repo = _co_governor_fixture_repo(tmp_path)
    (repo / _CO_GOV_PATH).write_text("x = 2\n", encoding="utf-8")
    _narrate(repo, "station", _CO_GOV_PATH)

    monkeypatch.setattr(
        "pyforge.marshal.dispatch_land._own_path_stamp_refusals",
        lambda _worktree, _own_paths: {},
    )
    _install_fake_spec_surface(monkeypatch, ())
    process = FakeProcess()
    outcome = _reconcile_spec_surface_drift(
        git_repo_root=repo,
        worktree=repo,
        head_branch="dispatch/pyforge-marshal/53.4",
        key=normalize("53-4-example"),
        run_id=None,
        vcs=_ReconcileVcs(changed=(_CO_GOV_PATH,)),
        process=process,
    )
    assert outcome.finding is None
    assert _calls(process, "memlog.py") == []


def test_own_path_stamp_refusals_names_co_governor_when_station_memlog_cleared_doctor_verdict(
    tmp_path: Path,
) -> None:
    repo = _co_governor_fixture_repo(tmp_path)
    (repo / _CO_GOV_PATH).write_text("x = 2\n", encoding="utf-8")
    _narrate(repo, "station", _CO_GOV_PATH)
    refusals = _own_path_stamp_refusals(repo, frozenset({_CO_GOV_PATH}))
    assert refusals == {_CO_GOV_CORE: {_CO_GOV_PATH}}
    assert _CO_GOV_STATION not in refusals


def test_the_landing_places_a_specs_memlog_where_the_stamp_reads_and_appends_it(tmp_path: Path) -> None:
    """Doctor Story 83.4: the memlog the landing appends to is the file the stamp script reads a Spec's ``Surface
    reconcile`` lines from (its reader's ``store.initiative_memlog``), for each Spec of the initiative."""
    repo = _co_governor_fixture_repo(tmp_path)
    stamp = _load_spec_surface_check(repo)

    for name in (_CO_GOV_STATION, _CO_GOV_CORE):
        assert _initiative_memlog(repo, name) == stamp.store.initiative_memlog(repo, name.partition("/")[0])
        assert _initiative_memlog(repo, name).is_file()
