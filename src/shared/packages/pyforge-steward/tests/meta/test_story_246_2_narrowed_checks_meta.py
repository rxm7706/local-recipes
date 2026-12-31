"""Steward Story 246.2 (STEWRD-CAP-223): remaining checks judge only what they need.

Meta cases: a change that touches one station runs only that station's live-tree
jobs; catalog version cells are derived; a missing preflight budget row is
allowed; cross-station meta-tests take foreign inputs from fixtures; a branch
that adds one bad citation fails the citation check.
"""

from __future__ import annotations

import ast
import os
import subprocess
import sys
import tempfile
from pathlib import Path

import pytest

pytestmark = pytest.mark.live_tree

REPO_ROOT = Path(__file__).resolve().parents[6]
WORKFLOW = REPO_ROOT / ".github/workflows/pyforge-station-tests.yml"
STEWARD_SRC = "src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py"
CATALOGS = (
    REPO_ROOT / "docs/reference/skills-catalog.md",
    REPO_ROOT / "docs/reference/library-llms-full.md",
    REPO_ROOT / "docs/reference/bmad-estate-llms-full.md",
)
CROSS_STATION_META = (
    REPO_ROOT / "src/shared/packages/pyforge-steward/tests/meta/test_no_station_assumes_local_recipes.py",
    REPO_ROOT / "src/shared/packages/pyforge-steward/tests/meta/test_atlas_environments_lock.py",
)
FIXTURE_ROOT = REPO_ROOT / "src/shared/packages/pyforge-steward/tests/fixtures/cross_station"
BUDGET_KEYS = REPO_ROOT / "src/shared/packages/pyforge-steward/tests/meta/test_preflight_budget_keys.py"


def _changes_script(workflow_text: str) -> str:
    import yaml

    steps = yaml.safe_load(workflow_text)["jobs"]["changes"]["steps"]
    script = next(s["run"] for s in steps if "run" in s)
    return script.replace("${{ github.event_name }}", "pull_request")


def _live_outputs_for(path: str) -> dict[str, str]:
    script = _changes_script(WORKFLOW.read_text(encoding="utf-8"))
    with tempfile.TemporaryDirectory(prefix="story-246-2-fanout-") as tmp:
        repo = Path(tmp) / "repo"
        repo.mkdir()
        subprocess.run(["git", "init", "-q"], cwd=repo, check=True)
        subprocess.run(["git", "config", "user.email", "t@t"], cwd=repo, check=True)
        subprocess.run(["git", "config", "user.name", "t"], cwd=repo, check=True)
        subprocess.run(["git", "commit", "--allow-empty", "-qm", "base"], cwd=repo, check=True)
        subprocess.run(["git", "update-ref", "refs/remotes/origin/main", "HEAD"], cwd=repo, check=True)
        target = repo / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text("changed\n", encoding="utf-8")
        subprocess.run(["git", "add", "-A"], cwd=repo, check=True)
        subprocess.run(["git", "commit", "-qm", "change"], cwd=repo, check=True)
        out = repo / "gh-output"
        env = os.environ.copy()
        env["GITHUB_OUTPUT"] = str(out)
        env["GITHUB_EVENT_NAME"] = "pull_request"
        env["GITHUB_BASE_REF"] = "main"
        proc = subprocess.run(
            ["bash", "-c", script],
            cwd=repo,
            env=env,
            capture_output=True,
            text=True,
            check=False,
        )
        assert proc.returncode == 0, proc.stdout + proc.stderr
        parsed: dict[str, str] = {}
        for line in out.read_text(encoding="utf-8").splitlines():
            if "=" in line:
                key, value = line.split("=", 1)
                parsed[key] = value
        return parsed


def test_a_one_station_change_runs_only_that_station_live_tree_jobs() -> None:
    outputs = _live_outputs_for(STEWARD_SRC)
    live_true = sorted(key for key, value in outputs.items() if key.endswith("_live") and value == "true")
    assert live_true == ["steward_live"], live_true
    assert outputs.get("steward") == "true"


def test_catalog_version_cells_are_derived() -> None:
    from pyforge.steward.catalog_versions import derived_version_cells, version_cells_on_page

    for page in CATALOGS:
        text = page.read_text(encoding="utf-8")
        on_page = version_cells_on_page(page.name, text)
        derived = derived_version_cells(page.name, REPO_ROOT)
        assert on_page, f"{page.name} has no version cells"
        overlap = sorted(set(on_page) & set(derived))
        assert overlap, f"{page.name} shares no version cell with the derived source"
        for name in overlap:
            cell, want = on_page[name], derived[name]
            assert cell == want, f"{page.name} {name}: page {cell!r} derived {want!r}"


def test_a_missing_preflight_budget_row_does_not_fail_the_keys_check(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Plant a missing row and run the keys judgement with the flag on."""
    from pyforge.steward.narrowed_gates import remaining_checks_narrowed
    from pyforge.steward.preflight_budget import missing_budget_rows_exit

    monkeypatch.setattr(
        "pyforge.steward.narrowed_gates.remaining_checks_narrowed",
        lambda: True,
    )
    monkeypatch.setattr(
        "pyforge.steward.preflight_budget.remaining_checks_narrowed",
        lambda: True,
    )
    assert remaining_checks_narrowed() is True
    planted_missing = ["planted-lane@pyforge-guild"]
    assert missing_budget_rows_exit(planted_missing) == 0
    source = BUDGET_KEYS.read_text(encoding="utf-8")
    tree = ast.parse(source)
    names = {node.name for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)}
    assert "test_every_full_run_lane_has_a_budget_row" in names
    assert "missing_budget_rows_exit" in source


def test_cross_station_meta_tests_take_foreign_inputs_from_fixtures() -> None:
    assert FIXTURE_ROOT.is_dir(), FIXTURE_ROOT
    for path in CROSS_STATION_META:
        text = path.read_text(encoding="utf-8")
        assert "fixtures/cross_station" in text or "FIXTURE" in text, path.name


def test_local_recipes_guard_still_scans_real_station_src_when_narrowed(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Flag on: the guard still reads real foreign station src/, not fixture stubs."""
    import importlib.util

    monkeypatch.setattr(
        "pyforge.steward.narrowed_gates.remaining_checks_narrowed",
        lambda: True,
    )
    guard = CROSS_STATION_META[0]
    spec = importlib.util.spec_from_file_location("test_no_station_assumes_local_recipes", guard)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    dirs = module._station_src_dirs()
    real_root = REPO_ROOT / "src/shared/packages"
    real_dirs = [path for path in dirs if path.is_relative_to(real_root)]
    assert real_dirs, dirs
    steward_src = real_root / "pyforge-steward" / "src"
    assert steward_src in real_dirs
    planted = steward_src / "pyforge" / "steward" / "narrowed_gates.py"
    assert planted.is_file()
    atlas_src = real_root / "pyforge-atlas" / "src"
    assert atlas_src in real_dirs


def test_atlas_lock_meta_test_reads_a_committed_fixture_lock() -> None:
    lock = FIXTURE_ROOT / "pixi.lock"
    assert lock.is_file(), lock
    tracked = subprocess.run(
        ["git", "-C", str(REPO_ROOT), "ls-files", "--error-unmatch", str(lock.relative_to(REPO_ROOT))],
        capture_output=True,
        text=True,
        check=False,
    )
    assert tracked.returncode == 0, tracked.stdout + tracked.stderr
    source = CROSS_STATION_META[1].read_text(encoding="utf-8")
    assert "pixi.lock" in source
    locked_fn = source.split("def _locked", 1)[1].split("\ndef ", 1)[0]
    assert "for candidate in Path(__file__).resolve().parents" not in locked_fn
    assert "committed fixture" in source


def test_a_planted_catalog_version_mismatch_fails_the_catalog_checker(tmp_path: Path) -> None:
    from pyforge.steward.catalog_versions import derived_version_cells, version_cells_on_page

    page = CATALOGS[1]
    text = page.read_text(encoding="utf-8")
    derived = derived_version_cells(page.name, REPO_ROOT)
    on_page = version_cells_on_page(page.name, text)
    key = next(name for name in sorted(on_page) if name in derived)
    planted = text.replace(
        f"**{key}** ({on_page[key]})",
        f"**{key}** (0.0.0-planted)",
        1,
    )
    assert planted != text
    planted_page = tmp_path / page.name
    planted_page.write_text(planted, encoding="utf-8")
    proc = subprocess.run(
        [
            sys.executable,
            "-m",
            "pyforge.steward.catalog_versions",
            "--root",
            str(REPO_ROOT),
            "--page",
            str(planted_page),
        ],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode != 0, proc.stdout + proc.stderr


def _run_citation_check(*args: str) -> subprocess.CompletedProcess[str]:
    script = REPO_ROOT / "scripts" / "ad_citation_check.py"
    return subprocess.run(
        [sys.executable, str(script), *args],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=False,
    )


def test_citation_check_fails_on_a_bad_citation_the_branch_adds(tmp_path: Path) -> None:
    """A planted unresolved citation on the branch fails the narrowed check."""
    added = tmp_path / "added.md"
    added.write_text("See MARSHL-" + "CAP-99999 for the missing capability.\n", encoding="utf-8")
    proc = _run_citation_check("--added-only", str(added))
    assert proc.returncode != 0, proc.stdout + proc.stderr


def test_citation_check_fails_on_a_planted_bare_ad_the_branch_adds(tmp_path: Path) -> None:
    """Bare AD-n stays in the narrowed citation scope and fails when unresolved."""
    added = tmp_path / "added-ad.md"
    added.write_text("See AD-99999 for the missing decision.\n", encoding="utf-8")
    proc = _run_citation_check("--added-only", str(added))
    assert proc.returncode != 0, proc.stdout + proc.stderr


def test_citation_check_fails_on_a_planted_bare_cap_the_branch_adds(tmp_path: Path) -> None:
    """Bare CAP-n stays in the narrowed citation scope and fails when unresolved."""
    added = tmp_path / "added-cap.md"
    added.write_text("See CAP-99999 for the missing capability.\n", encoding="utf-8")
    proc = _run_citation_check("--added-only", str(added))
    assert proc.returncode != 0, proc.stdout + proc.stderr


def _citation_root(tmp_path: Path) -> Path:
    """A ROOT whose planning store and id map resolve citations."""
    from pyforge.core import planning_store

    root = tmp_path / "cite-root"
    store = planning_store.store_root(REPO_ROOT)
    rel_store = store.relative_to(REPO_ROOT)
    (root / "docs/foundry").mkdir(parents=True)
    (root / "src/shared/packages").mkdir(parents=True)
    (root / rel_store).parent.mkdir(parents=True, exist_ok=True)
    (root / "docs/foundry/capability-id-map.yaml").symlink_to(REPO_ROOT / "docs/foundry/capability-id-map.yaml")
    (root / rel_store).symlink_to(store)
    (root / "src/shared/packages/pyforge-core").symlink_to(REPO_ROOT / "src/shared/packages/pyforge-core")
    return root


def _scan_fixture_citation(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, relpath: str, text: str) -> int:
    sys.path.insert(0, str(REPO_ROOT / "scripts"))
    import ad_citation_check as citation_check

    root = _citation_root(tmp_path)
    path = root / relpath
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    monkeypatch.setattr(citation_check, "ROOT", root)
    monkeypatch.setattr(sys, "argv", ["ad_citation_check.py", "--added-only", str(path)])
    return citation_check._scan_added_citations([path])


STEWARD_SOURCE = "src/shared/packages/pyforge-steward/src/pyforge/steward/planted.py"
ATLAS_SOURCE = "src/shared/packages/pyforge-atlas/src/pyforge/atlas/planted.py"


def test_citation_check_fails_when_steward_cites_bare_ad_24(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """AD-24 is atlas's; a bare cite in steward source does not resolve in steward."""
    assert _scan_fixture_citation(tmp_path, monkeypatch, STEWARD_SOURCE, "# cites AD-24\n") != 0


def test_citation_check_fails_when_atlas_cites_bare_capability_152(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The station-independence capability is not atlas's; a bare cite there does not resolve."""
    text = "See CAP-" + "152 for station independence.\n"
    assert _scan_fixture_citation(tmp_path, monkeypatch, ATLAS_SOURCE, text) != 0


def test_citation_check_accepts_steward_bare_capability_152(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Steward defines that capability, so a bare cite in steward source resolves."""
    text = "See CAP-" + "152 for station independence.\n"
    assert _scan_fixture_citation(tmp_path, monkeypatch, STEWARD_SOURCE, text) == 0


def test_citation_check_fails_on_a_planted_qualified_ad_the_branch_adds(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Qualified suite:AD-99 is in scope and fails when that spine does not define it."""
    assert _scan_fixture_citation(tmp_path, monkeypatch, STEWARD_SOURCE, "# cites suite:AD-99\n") != 0


def test_citation_check_fails_on_a_planted_qualified_capability_the_branch_adds(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """A qualified steward capability form fails when the id map lacks that form."""
    text = "# cites spec-pyforge-steward:" + "CAP-" + "99999\n"
    assert _scan_fixture_citation(tmp_path, monkeypatch, STEWARD_SOURCE, text) != 0


def _git_env() -> dict[str, str]:
    return {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}


def _git(repo: Path, *args: str) -> None:
    subprocess.run(
        ["git", *args],
        cwd=repo,
        env=_git_env(),
        check=True,
        capture_output=True,
        text=True,
    )


def _citation_fixture_repo(tmp_path: Path) -> tuple[Path, Path]:
    """A git repo whose ROOT can resolve citations, with one steward source file."""
    root = _citation_root(tmp_path)
    planted = root / "src/shared/packages/pyforge-steward/src/pyforge/steward/touched.py"
    planted.parent.mkdir(parents=True)
    planted.write_text("# cites AD-99999 already on the merge-base.\n", encoding="utf-8")
    _git(root, "init", "-b", "main")
    _git(root, "config", "user.email", "cite@example.com")
    _git(root, "config", "user.name", "Cite Fixture")
    _git(root, "add", "-A")
    _git(root, "commit", "-qm", "base")
    _git(root, "update-ref", "refs/remotes/origin/main", "HEAD")
    return root, planted


def test_narrowed_citation_scan_judges_added_lines_not_the_whole_file(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """A citation already on the merge-base line is out of scope; only added lines are judged."""
    sys.path.insert(0, str(REPO_ROOT / "scripts"))
    import ad_citation_check as citation_check

    root, path = _citation_fixture_repo(tmp_path)
    path.write_text(
        "# cites AD-99999 already on the merge-base.\n# a clean line this branch adds.\n",
        encoding="utf-8",
    )
    _git(root, "add", "-A")
    _git(root, "commit", "-qm", "add clean line")
    monkeypatch.setattr(citation_check, "ROOT", root)
    monkeypatch.setattr(sys, "argv", ["ad_citation_check.py"])
    monkeypatch.delenv("GITHUB_BASE_REF", raising=False)
    assert citation_check._scan_added_citations([path]) == 0

    path.write_text(
        "# cites AD-99999 already on the merge-base.\n# cites AD-99999 on the added line.\n",
        encoding="utf-8",
    )
    _git(root, "add", "-A")
    _git(root, "commit", "-qm", "add bad citation")
    assert citation_check._scan_added_citations([path]) != 0
