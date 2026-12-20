"""Story 43.1: reference ``classify()`` in ``bmad_drift_check.py`` stays aligned with factory.

AC5: for every sample path in the doctor meta-test's shape table and every AC2 look-alike,
the script's hand-synced reference ``classify()`` returns the same class as
``sources/factory.py``'s -- and that class is the one the sample is declared to have, so
a planting mistake (or a classifier that returns ``UNKNOWN`` for everything) cannot make
the agreement vacuous. Every sample is planted under ``implementation-artifacts/``.

Marshal Story 139.15: every test here runs on a store the testing kit builds, and the script
takes the Tier-3 folder from ``pyforge.core.planning_store.execution_dir`` (operator ruling
2026-12-07 (ae): Tier 3 stays where it is), which is the folder factory reads too; the
runbook, the baseline and the files of the station's project folder keep their classes at
their homes after the move.
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pytest

# pyforge-ci is stdlib-only (steward Story 103.3; the definition is the comment above `pyforge-ci` in
# pixi.toml), so this file skips there and runs in scripts-lib-test, in pyforge-guild.
pytest.importorskip("yaml")

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = REPO_ROOT / "scripts" / "bmad_drift_check.py"
DOCTOR_SRC = REPO_ROOT / "src" / "shared" / "packages" / "pyforge-doctor" / "src"
META_TEST = (
    REPO_ROOT
    / "src"
    / "shared"
    / "packages"
    / "pyforge-doctor"
    / "tests"
    / "meta"
    / "test_bmad_drift_tier3_marshal_shapes.py"
)
if str(DOCTOR_SRC) not in sys.path:
    sys.path.insert(0, str(DOCTOR_SRC))

from pyforge.core import planning_store  # noqa: E402  (tests/scripts/conftest.py puts pyforge-core on sys.path)
from pyforge.doctor.sources import factory  # noqa: E402  (sys.path must be set up first)
from pyforge.testing_kit import ticket_store as kit  # noqa: E402


def _load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


#: The meta-test's shape table, read from that file (never hand-copied here).
_SHAPE_SAMPLES: tuple[tuple[str, str], ...] = tuple(
    (row.sample_rel, row.expected_class) for row in _load("bmad_drift_tier3_meta_table", META_TEST)._SHAPE_TABLE
)

#: Beyond the table: the real recall-feedback pair name, the quarantine README, a dotted /
#: mixed-case ``bmad-build-auto-result`` slug (R9), a moved-rule control, patches inside run
#: records that are not a failed attempt's ``changes.patch`` (``local:run-journal``, so
#: still ``stray-file``), and the AC2 look-alikes and stray-suffix files (all ``UNKNOWN``).
_EXTRA_SAMPLES: tuple[tuple[str, str], ...] = (
    (
        "implementation-artifacts/recall-feedback__97.2__pyforge-marshal-20261012T103206150Z-210a0f06.md",
        "local:recall-feedback",
    ),
    (
        "implementation-artifacts/recall-feedback__97.2__pyforge-marshal-20261012T103206150Z-210a0f06.md.query-ran",
        "local:recall-feedback",
    ),
    ("implementation-artifacts/dispatch-runs-quarantine/README.md", "local:run-journal"),
    # Doctor Story 83.8: v7's bmad-build-auto writes its result beside the initiative ticket, so the
    # Tier-3 copy is no shape any more.
    ("implementation-artifacts/bmad-build-auto-result-97.2-Some_Story.md", "UNKNOWN"),
    ("implementation-artifacts/sprint-status-pyforge-marshal.yaml", "local:sprint-feed"),
    ("implementation-artifacts/dispatch-runs/run-a/failed/97.2/other.patch", "local:run-journal"),
    ("implementation-artifacts/dispatch-runs/run-a/changes.patch", "local:run-journal"),
    ("implementation-artifacts/runs/run-a/failed/97.2/changes.patch", "local:run-journal"),
    ("implementation-artifacts/fleet-drain-runs/other.lock", "UNKNOWN"),
    ("implementation-artifacts/fleet-drain-runs/campaign", "UNKNOWN"),
    ("implementation-artifacts/fleet-drain-runs/campaign.lock.bak", "UNKNOWN"),
    ("implementation-artifacts/recall-feedback.md", "UNKNOWN"),
    ("implementation-artifacts/recall-feedback__97.2.md", "UNKNOWN"),
    ("implementation-artifacts/recall-feedback__a__b.txt", "UNKNOWN"),
    ("implementation-artifacts/notes.query-ran", "UNKNOWN"),
    ("implementation-artifacts/session-advisories.md", "UNKNOWN"),
    ("implementation-artifacts/token-economy-benchmark.json", "UNKNOWN"),
    ("implementation-artifacts/token-economy-benchmark-per-layer-2026-10-12T103206Z.json", "local:benchmark"),
    ("implementation-artifacts/dispatch-runs-quarantine/stray.txt", "UNKNOWN"),
    ("implementation-artifacts/dispatch-runs-quarantine/run-1/journal.jsonl", "local:run-journal"),
    ("implementation-artifacts/epic-x-continuity.md", "UNKNOWN"),
    ("implementation-artifacts/bmad-build-auto-result.md", "UNKNOWN"),
    ("implementation-artifacts/randomfile.txt", "UNKNOWN"),
    ("implementation-artifacts/review-diff.patch", "UNKNOWN"),
    ("implementation-artifacts/scratch.bak", "UNKNOWN"),
)

SAMPLES = _SHAPE_SAMPLES + _EXTRA_SAMPLES


def _load_script_mod(tmp_root: Path):
    mod = _load("bmad_drift_tier3_under_test", SCRIPT)
    mod.REPO_ROOT = tmp_root
    return mod


@pytest.fixture
def drift_repo(tmp_path: Path):
    """A kit-built store with marshal's initiative, and the script pointed at it. The kit writes no
    Tier-3 folder, so the fixture lays the one the resolver names, as a dispatch would."""
    kit.build_store(tmp_path, [kit.Initiative("marshal")])
    mod = _load_script_mod(tmp_path)
    tier3 = planning_store.execution_dir(tmp_path, "marshal")
    assert tier3 == factory._impl(tmp_path)
    tier3.mkdir(parents=True)
    return tmp_path, mod


def test_meta_table_was_read() -> None:
    assert len(_SHAPE_SAMPLES) >= 14
    assert {cls for _, cls in _SHAPE_SAMPLES} >= {"local:recall-feedback", "local:attempted-change"}


def test_reference_rows_and_kept_classes_equal_factorys(drift_repo) -> None:
    """Same rows in the same order (first match wins) and the same kept classes."""
    _repo_root, mod = drift_repo
    factory_rows = [(rule.pattern.pattern, rule.classification) for rule in factory.TIER3_RUN_ARTIFACTS]
    assert list(mod._TIER3_RUN_ARTIFACT_PATTERNS) == factory_rows
    assert mod._TIER3_KEPT_CLASSES == factory.TIER3_KEPT_CLASSES


@pytest.mark.parametrize(("rel", "expected"), SAMPLES, ids=[rel for rel, _ in SAMPLES])
def test_reference_classify_matches_factory(rel: str, expected: str, drift_repo) -> None:
    repo_root, mod = drift_repo
    assert rel.startswith("implementation-artifacts/")
    path = planning_store.execution_dir(repo_root, "marshal") / rel.removeprefix("implementation-artifacts/")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("x\n", encoding="utf-8")
    assert factory._rel(path, repo_root) == rel
    assert factory.classify(path, repo_root) == expected
    assert mod.classify(path) == expected


def test_do_fix_keeps_attempted_change_patch(drift_repo) -> None:
    tmp_path, mod = drift_repo
    impl = planning_store.execution_dir(tmp_path, "marshal")
    kept = impl / "97-2-x-attempted-change.patch"
    kept.write_text("diff\n", encoding="utf-8")
    stray = impl / "review-diff.patch"
    stray.write_text("diff\n", encoding="utf-8")
    bak = impl / "scratch.bak"
    bak.write_text("x\n", encoding="utf-8")
    actions = mod.do_fix()
    assert kept.is_file()
    assert not stray.exists()
    assert not bak.exists()
    assert any("review-diff.patch" in a for a in actions)
    assert any("scratch.bak" in a for a in actions)
    assert not any("attempted-change" in a for a in actions)


def test_do_fix_keep_follows_the_reference_table(drift_repo) -> None:
    """``do_fix``'s keep is derived from the reference table's class: a row that no longer
    claims the attempted-change patch lets ``--fix`` remove it."""
    tmp_path, mod = drift_repo
    patch = planning_store.execution_dir(tmp_path, "marshal") / "97-2-x-attempted-change.patch"
    patch.write_text("diff\n", encoding="utf-8")
    mod._TIER3_RUN_ARTIFACT_RULES = tuple(
        (pattern, cls) for pattern, cls in mod._TIER3_RUN_ARTIFACT_RULES if cls != "local:attempted-change"
    )
    assert any("attempted-change" in a for a in mod.do_fix())
    assert not patch.exists()


def test_do_fix_never_reaches_a_failed_attempt_patch(drift_repo) -> None:
    """``do_fix`` removes strays at the Tier-3 folder's root only, and a failed
    attempt's ``dispatch-runs/<run>/failed/<story>/changes.patch`` is a kept class as well,
    so ``--fix`` leaves it in place."""
    tmp_path, mod = drift_repo
    kept = planning_store.execution_dir(tmp_path, "marshal") / "dispatch-runs" / "run-a" / "failed" / "97.2" / "changes.patch"
    kept.parent.mkdir(parents=True)
    kept.write_text("diff\n", encoding="utf-8")
    tier3 = planning_store.execution_dir(tmp_path, "marshal")
    assert mod._is_kept_tier3_artifact(kept.relative_to(tier3).as_posix())
    mod.do_fix()
    assert kept.is_file()


def test_the_runbook_and_the_baseline_keep_their_classes_at_their_homes(tmp_path: Path) -> None:
    """The runbook sits in marshal's initiative folder (CAP-39, amended 2026-12-06); the baseline,
    the v6 config and the README stay in the station's project folder beside Tier 3. Each keeps
    the class the reference rows give it, read through the resolver's folders."""
    built = kit.build_store(tmp_path, [kit.Initiative("marshal", files={"SYNC-RUNBOOK.md": "# runbook\n"})])
    project = planning_store.execution_dir(tmp_path, "marshal").parent
    project.mkdir(parents=True)
    for name in (".sync-baseline.json", ".bmad-config.toml", "README.md"):
        (project / name).write_text("{}\n", encoding="utf-8")
    mod = _load_script_mod(tmp_path)
    assert mod.classify(built.initiatives["marshal"] / "SYNC-RUNBOOK.md") == "runbook"
    assert mod.classify(project / ".sync-baseline.json") == "baseline"
    assert mod.classify(project / ".bmad-config.toml") == "config"
    assert mod.classify(project / "README.md") == "tracked:living"


def test_reference_ticket_tree_rows_equal_factorys(drift_repo) -> None:
    """Doctor Story 83.8: the ticket tree's, the program's and the carried rows join the reference copy, the same
    rows in the same order, and the same kept classes."""
    _repo_root, mod = drift_repo
    for name in ("TICKET_TREE_SHAPES", "PROGRAM_SHAPES"):
        rows = [
            (rule.pattern.pattern, rule.classification)
            for rule in getattr(factory, name)
        ]
        assert list(getattr(mod, name)) == rows, name
    for name in ("_CARRIED_INITIATIVE_RULES", "_TIER3_RULES"):
        rows = [(pattern.pattern, cls) for pattern, cls in getattr(factory, name)]
        assert [
            (pattern.pattern, cls) for pattern, cls in getattr(mod, name)
        ] == rows, name
    assert mod._PROJECT_FOLDER_FILES == factory._PROJECT_FOLDER_FILES
    assert mod._KEPT_CLASSES == factory.KEPT_CLASSES
    assert mod.TRACKED == factory.TRACKED


def test_reference_classify_matches_factory_over_a_ticket_tree(tmp_path: Path) -> None:
    """Every file of a kit-built ticket tree, the guild's initiative and the program's own files among them,
    classifies the same in the reference copy as in factory, and none is ``UNKNOWN``."""
    epic = kit.Epic(
        1,
        "First epic",
        entries=(kit.Entry(1, "A story", story={}, plan=kit.Plan(status="done")),),
    )
    built = kit.build_store(
        tmp_path,
        [
            kit.Initiative(
                "marshal",
                epics=(epic,),
                memlog="- memlog\n",
                files={"archive-v6/epics.md": "# v6\n"},
            ),
            kit.Initiative("guild", memlog="- memlog\n"),
        ],
        files={"migration-v6-v7/migration-v6-v7.md": "# migration\n"},
    )
    mod = _load_script_mod(tmp_path)
    files = [path for path in built.store.rglob("*") if path.is_file()]
    assert files
    for path in files:
        got = factory.classify(path, tmp_path, spec_companions=frozenset())
        assert got != "UNKNOWN", path
        assert mod.classify(path) == got, path
