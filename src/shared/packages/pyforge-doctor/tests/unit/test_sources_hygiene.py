"""Unit tests for ``pyforge.doctor.sources.hygiene.gather`` (Story 9.2,
CAP-8) -- one test per row of the story spec's I/O & Edge-Case Matrix. Doctor
Story 83.8 moved every fixture to a store the testing kit builds: the sweep
walks the planning store's initiatives, so a fixture names real stations.

The orphan-file class needs a REAL ``git`` repository (``run_git`` is the
only subprocess this module drives) -- this test file is not restricted to
``cli_bridge.py`` itself, only the package source under ``pyforge/doctor/``
is; a test file driving real ``git`` to set up a fixture is fine, mirroring
``test_sources_ledger.py``'s own precedent, including its leaky-git-env
scrub (``GIT_DIR``/``GIT_WORK_TREE`` inherited from a nested worktree's own
environment would otherwise point every fixture repo's ``git`` calls at
THIS repo instead of the tmp one).

The two live-repo tests (zero false positives against warden; the five
orphans doctor Story 30.4 cited stay cited by their records -- until
2026-10-24 the second asserted a live true positive) run ``gather`` against
this repository's own root, so they run in ``test_live_sources_hygiene.py``
(Doctor Story 58.1).
"""

from __future__ import annotations

import subprocess
from pathlib import Path

import pytest
from pyforge.core import planning_store
from pyforge.testing_kit import ticket_store as kit

from pyforge.doctor.hygiene_definitions import HygieneFindingKind, is_orphan_file
from pyforge.doctor.models import DoctorStatus, Source
from pyforge.doctor.sources import hygiene

# Doctor Story 58.1 (DOCTOR-CAP-97): no test here reads this repository, so the module runs in the
# package half; the tests that do run in test_live_sources_hygiene.py.


# --- git fixture plumbing (mirrors test_sources_ledger.py) ------------------

_LEAKY_GIT_VARS = (
    "GIT_DIR",
    "GIT_WORK_TREE",
    "GIT_INDEX_FILE",
    "GIT_OBJECT_DIRECTORY",
    "GIT_CEILING_DIRECTORIES",
    "GIT_COMMON_DIR",
)


@pytest.fixture(autouse=True)
def _isolate_git_env(monkeypatch: pytest.MonkeyPatch) -> None:
    for var in _LEAKY_GIT_VARS:
        monkeypatch.delenv(var, raising=False)


def _git(repo: Path, *args: str) -> str:
    result = subprocess.run(["git", *args], cwd=repo, capture_output=True, text=True, check=True)
    return result.stdout


def _init_repo(repo: Path) -> None:
    repo.mkdir(parents=True, exist_ok=True)
    _git(repo, "init", "-q", "--initial-branch=main")
    _git(repo, "config", "user.email", "doctor-test@example.com")
    _git(repo, "config", "user.name", "Doctor Test")
    _git(repo, "config", "commit.gpgsign", "false")
    _git(repo, "config", "core.hooksPath", "/dev/null")


def _commit_all(repo: Path, message: str) -> None:
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", message)


def _write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def _done_epic() -> kit.Epic:
    return kit.Epic(1, "Clean epic", entries=(kit.Entry(1, "Foo", story={}, plan=kit.Plan(status="done")),))


def _build(repo: Path, *initiatives: kit.Initiative) -> kit.BuiltStore:
    """A store of ``initiatives`` with a real README beside each ticket: none of the 5 hygiene classes present --
    the shared starting point several tests build a single defect on top of."""
    built = kit.build_store(repo, initiatives)
    for folder in built.initiatives.values():
        _write(folder / "README.md", f"{folder.name} is a real initiative with real prose.\n")
    return built


def _clean(name: str) -> kit.Initiative:
    return kit.Initiative(name, epics=(_done_epic(),))


def _drop_status(plan: Path) -> None:
    """Plant the hollow plan: the kit writes a ``status``; this removes the line."""
    lines = plan.read_text(encoding="utf-8").splitlines(keepends=True)
    plan.write_text("".join(line for line in lines if not line.startswith("status:")), encoding="utf-8")


# --- Row: fixture reproduction, all 5 classes -------------------------------


def _seed_all_classes_fixture(repo: Path) -> dict[str, Path]:
    """A committed fixture tree reproducing all 5 hygiene classes at once --
    shared by the all-classes reproduction test and the never-mutates test,
    which both need the identical starting tree. ``mason`` holds four classes;
    ``warden``, every entry done under a Dream still ``specified``, the fifth."""
    _init_repo(repo)
    hollow = kit.Epic(1, "Hollow epic", entries=(kit.Entry(1, "Bar", story={}, plan=kit.Plan()),))
    built = _build(repo, kit.Initiative("mason", epics=(hollow,)), _clean("warden"))
    mason = built.initiatives["mason"]
    # dead-test-scaffolding: a tests/ tree with scaffold but zero test_*.py.
    _write(mason / "tests" / "conftest.py", "# fixtures only\n")
    _write(mason / "tests" / "unit" / "__init__.py", "")
    # readme-placeholder: the unfilled template stub.
    _write(
        mason / "README.md", "mason is a [role] station in the PyForge factory, responsible for [responsibilities].\n"
    )
    # hollow plan status: a plan that carries no readable status.
    _drop_status(next(iter(built.plans.values())) if len(built.plans) == 1 else _plan_of(built, "mason"))
    # stale-dream-status: every entry done, Dream frontmatter still "specified".
    _write(repo / "docs" / "dreams" / "pyforge-warden.md", "---\ntitle: Warden\nstatus: specified\n---\n\n# Warden\n")
    # orphan-file: a non-conventional name, no directory convention, and (once
    # committed) no inbound reference anywhere else in the tracked repo.
    _write(mason / "orphan-notes.md", "one-time notes, never linked from anywhere else.\n")
    _commit_all(repo, "seed the all-classes fixture")
    return dict(built.initiatives)


def _plan_of(built: kit.BuiltStore, name: str) -> Path:
    folder = built.initiatives[name]
    return next(plan for plan in built.plans.values() if plan.is_relative_to(folder))


def test_gather_emits_exactly_five_findings_for_a_synthetic_all_classes_fixture(
    tmp_path: Path,
) -> None:
    repo = tmp_path / "repo"
    folders = _seed_all_classes_fixture(repo)

    findings = hygiene.gather(repo)

    assert len(findings) == 5
    kinds = {f.check for f in findings}
    assert kinds == {kind.value for kind in HygieneFindingKind}
    assert all(f.source is Source.BMAD_OUTPUT_HYGIENE for f in findings)
    by_check = {f.check: f for f in findings}
    assert {f.evidence["station"] for f in findings} == {"mason", "warden"}
    assert by_check[HygieneFindingKind.STALE_DREAM_STATUS.value].evidence["station"] == "warden"
    assert all(isinstance(f.evidence.get("path"), str) and f.evidence["path"] for f in findings)
    mason = folders["mason"].relative_to(repo).as_posix()
    assert by_check[HygieneFindingKind.DEAD_TEST_SCAFFOLDING.value].evidence["path"] == f"{mason}/tests"
    assert by_check[HygieneFindingKind.ORPHAN_FILE.value].evidence["path"] == f"{mason}/orphan-notes.md"


def test_a_plan_with_no_readable_status_is_the_hollow_status_warn_and_one_with_a_status_is_not(
    tmp_path: Path,
) -> None:
    """Doctor Story 83.8: the hollow-status class reads plans; an entry whose plan carries no readable ``status``
    is the WARN, naming the plan; a plan with a status and an entry with no plan are not judged."""
    epic = kit.Epic(
        1,
        "Mixed epic",
        entries=(
            kit.Entry(1, "Hollow", story={}, plan=kit.Plan()),
            kit.Entry(2, "Planned", story={}, plan=kit.Plan(status="in-progress")),
            kit.Entry(3, "Unplanned", story={}),
        ),
    )
    built = _build(tmp_path, kit.Initiative("mason", epics=(epic,)))
    hollow = next(plan for plan in built.plans.values() if "hollow" in plan.name)
    _drop_status(hollow)

    findings: list = []
    hygiene._check_hollow_plan_status(tmp_path, "mason", findings)

    assert [(f.check, f.evidence["path"]) for f in findings] == [
        (HygieneFindingKind.HOLLOW_SPRINT_STATUS.value, hollow.relative_to(tmp_path).as_posix())
    ]
    assert findings[0].status is DoctorStatus.WARN


def _snapshot_tree(root: Path) -> dict[str, bytes]:
    """Every file's repo-relative path and raw bytes under ``root``,
    excluding ``.git`` -- ``gather()`` never reads/writes git's own internal
    bookkeeping directly (its one subprocess call, ``git grep``, is
    read-only), so ``.git``'s own incidental churn is not evidence about
    THIS module's own filesystem behavior."""
    return {
        str(path.relative_to(root)): path.read_bytes()
        for path in sorted(root.rglob("*"))
        if path.is_file() and ".git" not in path.relative_to(root).parts
    }


def test_gather_never_mutates_the_fixture_tree_it_scans(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    _seed_all_classes_fixture(repo)

    before = _snapshot_tree(repo)
    findings = hygiene.gather(repo)
    after = _snapshot_tree(repo)

    assert len(findings) == 5
    assert set(after) == set(before)
    assert after == before


# --- Regression: a frontmatter value containing a literal "---" substring --


def test_dream_frontmatter_status_survives_an_embedded_triple_dash_in_an_earlier_field(
    tmp_path: Path,
) -> None:
    # A naive `text.split("---", 2)` mis-splits here: parts[1] would be just
    # ' Acme\nnotes: "see --- below for context"\n', truncating BEFORE the
    # real closing fence and losing `status` entirely -- reproduced by Edge
    # Case Hunter during review. The fence must be recognized only on a line
    # that is EXACTLY `---` once stripped.
    dream = tmp_path / "acme.md"
    _write(
        dream,
        '---\ntitle: Acme\nnotes: "see --- below for context"\nstatus: specified\n---\n\n# Acme\n',
    )
    assert hygiene._dream_frontmatter_status(dream) == "specified"


def test_dream_frontmatter_status_returns_none_without_a_closing_fence(
    tmp_path: Path,
) -> None:
    dream = tmp_path / "acme.md"
    _write(dream, "---\ntitle: Acme\nstatus: specified\n# no closing fence\n")
    assert hygiene._dream_frontmatter_status(dream) is None


# --- Row: fully clean synthetic sweep ---------------------------------------


def test_gather_returns_one_ok_finding_for_a_fully_clean_sweep(tmp_path: Path) -> None:
    repo = tmp_path
    _build(repo, _clean("mason"), _clean("warden"))

    findings = hygiene.gather(repo)

    assert len(findings) == 1
    assert findings[0].source is Source.BMAD_OUTPUT_HYGIENE
    assert findings[0].status is DoctorStatus.OK
    assert findings[0].evidence["stations"] == 2


def test_gather_returns_one_unevaluable_warn_when_no_store_exists(
    tmp_path: Path,
) -> None:
    findings = hygiene.gather(tmp_path)

    assert len(findings) == 1
    assert findings[0].check == "bmad-output-hygiene-unevaluable"
    assert findings[0].status is DoctorStatus.WARN
    assert findings[0].evidence["stations"] == 0
    assert findings[0].evidence["unevaluable"] is True


def test_one_stations_unreadable_file_warns_without_discarding_another_stations_positive(
    tmp_path: Path,
) -> None:
    repo = tmp_path
    built = _build(repo, _clean("mason"), _clean("warden"))
    (built.initiatives["mason"] / "README.md").write_bytes(b"\xff\xfe not valid utf-8 \xfa")
    _write(built.initiatives["warden"] / "tests" / "conftest.py", "# fixtures only\n")

    findings = hygiene.gather(repo)

    broken = [f for f in findings if f.evidence.get("station") == "mason"]
    good = [f for f in findings if f.evidence.get("station") == "warden"]
    assert any(f.check == "hygiene-check-unevaluable" for f in broken)
    assert all(f.status is DoctorStatus.WARN for f in broken)
    assert [f.check for f in good] == [HygieneFindingKind.DEAD_TEST_SCAFFOLDING.value]


def test_orphan_file_with_no_inbound_references_resolves_true_not_a_warn(
    tmp_path: Path,
) -> None:
    repo = tmp_path / "repo"
    _init_repo(repo)
    built = _build(repo, _clean("mason"))
    _write(built.initiatives["mason"] / "orphan-notes.md", "never linked from anywhere else.\n")
    _commit_all(repo, "seed an unreferenced orphan candidate")

    findings = hygiene.gather(repo)

    assert len(findings) == 1
    finding = findings[0]
    assert finding.check == HygieneFindingKind.ORPHAN_FILE.value
    assert finding.status is DoctorStatus.WARN
    mason = built.initiatives["mason"].relative_to(repo).as_posix()
    assert finding.evidence["path"] == f"{mason}/orphan-notes.md"


def test_the_ticket_tree_s_own_names_and_the_archive_are_no_orphan_candidates(tmp_path: Path) -> None:
    """Doctor Story 83.8: the orphan class reads the tree's names. The ticket tree, the initiative ticket and its
    memlog, a companion run folder's document named for its folder and the archived v6 records are conventional;
    a file of no convention beside them is still a candidate."""
    built = _build(tmp_path, _clean("mason"))
    mason = built.initiatives["mason"]
    _write(mason / "archive-v6" / "notes-nobody-cites.md", "archived\n")
    _write(mason / "prd-mason-2026-07-25" / "prd-mason-2026-07-25.md", "prd\n")
    _write(mason / ".memlog.md", "memlog\n")
    _write(mason / "loose-notes.md", "loose\n")

    pending = [
        rel
        for candidate in hygiene._orphan_file_candidates(mason, recurse=True)
        if is_orphan_file(rel := candidate.relative_to(mason).as_posix(), has_inbound_references=False)
    ]

    assert pending == ["loose-notes.md"]


def test_orphan_file_git_error_warns_that_one_candidate_without_affecting_others(
    tmp_path: Path,
) -> None:
    not_a_repo = tmp_path / "not-a-repo"
    built = _build(not_a_repo, _clean("mason"), _clean("warden"))
    _write(built.initiatives["mason"] / "orphan-notes.md", "would be an orphan, but git itself is unavailable here.\n")
    _write(built.initiatives["warden"] / "tests" / "conftest.py", "# fixtures only\n")

    findings = hygiene.gather(not_a_repo)

    by_station: dict[str, list] = {}
    for f in findings:
        by_station.setdefault(f.evidence.get("station"), []).append(f)
    assert [f.check for f in by_station["mason"]] == ["orphan-file-unevaluable"]
    assert by_station["mason"][0].status is DoctorStatus.WARN
    assert [f.check for f in by_station["warden"]] == [HygieneFindingKind.DEAD_TEST_SCAFFOLDING.value]


# --- Row: dead-test-scaffolding, no marker -----------------------------------


def test_dead_test_scaffolding_is_not_even_considered_without_a_marker(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(hygiene, "is_dead_test_scaffolding", lambda relpaths: True)
    folder = _build(tmp_path, _clean("mason")).initiatives["mason"]
    assert not (folder / "tests").exists()

    findings: list = []
    hygiene._check_dead_test_scaffolding(tmp_path, folder, "mason", findings)

    assert findings == []


def test_dead_test_scaffolding_path_names_the_marker_file_when_no_tests_dir_exists(
    tmp_path: Path,
) -> None:
    folder = _build(tmp_path, _clean("mason")).initiatives["mason"]
    _write(folder / "pytest.ini", "[pytest]\n")

    findings: list = []
    hygiene._check_dead_test_scaffolding(tmp_path, folder, "mason", findings)

    assert len(findings) == 1
    assert findings[0].check == HygieneFindingKind.DEAD_TEST_SCAFFOLDING.value
    assert findings[0].evidence["path"] == f"{folder.relative_to(tmp_path).as_posix()}/pytest.ini"


def test_the_station_project_folder_is_judged_for_its_readme_beside_the_initiative(tmp_path: Path) -> None:
    """Doctor Story 83.8: the station's project folder beside its Tier-3 folder keeps its README, which the
    README class still reads; the guild, which has no Tier-3 folder, is judged in its initiative folder alone."""
    _build(tmp_path, _clean("mason"), kit.Initiative("guild"))
    readme = planning_store.execution_dir(tmp_path, "mason").parent / "README.md"
    _write(readme, "mason is a [role] station.\n")

    findings = hygiene.gather(tmp_path)

    assert [(f.check, f.evidence["path"]) for f in findings] == [
        (HygieneFindingKind.README_PLACEHOLDER.value, readme.relative_to(tmp_path).as_posix())
    ]
