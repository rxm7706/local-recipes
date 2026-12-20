"""Marshal Story 139.10 (MARSHL-CAP-311): a dispatch worktree is its own project root.

v7 finds ``_bmad/`` by walking up from the working directory and, in a linked worktree that has none, falls back to
the main checkout's. These tests hold the three files the launch checks, the prompt's paths, marshal's own script
calls, and ``marshal preflight``'s report of the two settings that move where ``_bmad/`` resolves. The launch itself,
on a real linked worktree, is ``tests/integration/test_dispatch_worktree_project_root.py``.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

import pytest
from pyforge.core import planning_store, ticket_tree
from pyforge.core.process import ProcessResult
from test_harness_bmadbuild import (  # noqa: F401 -- two of these are fixtures
    _every_profile_live_verified,
    _launch_ready_resolution,
    bare_path,
)
from test_init import (  # noqa: F401 -- three of these are fixtures
    FakeFs,
    FakeVcs,
    _converged_harness,
    _preflight_namespace,
    _sandbox_loop_home_root,
    _sandbox_state_home,
    _seed_acknowledged,
    repo_root,
)

from pyforge.marshal.adapters.harness_bmadbuild import BmadBuildHarness
from pyforge.marshal.cli.init import run_preflight
from pyforge.marshal.core import dispatch as dispatch_core
from pyforge.marshal.core.findings import REGISTERED_CODES
from pyforge.marshal.core.verdict import Verdict, classify

# Steward's station-tests trigger map reads the names of the tracked `_bmad/` files this module lays into its fixtures as
# reads of the checkout, so the module runs in the live-tree half (pyforge-marshal-live-test), which fires on `_bmad/`.
pytestmark = pytest.mark.live_tree

_SLUG = "pyforge-marshal"
_ROOT_FILES = (
    "_bmad/config.toml",
    "_bmad/scripts/render_skill.py",
    planning_store.tickets_script(Path()).as_posix(),
)


def _lay(root: Path, names: tuple[str, ...] = _ROOT_FILES) -> None:
    for name in names:
        (root / name).parent.mkdir(parents=True, exist_ok=True)
        (root / name).write_text("x\n", encoding="utf-8")


def _checkout_and_worktree(tmp_path: Path) -> tuple[Path, Path]:
    main = tmp_path / "main"
    worktree = main / ".worktrees" / "dispatch-pyforge-marshal-139.10"
    worktree.mkdir(parents=True)
    return main, worktree


def test_the_two_codes_are_registered_at_their_tiers() -> None:
    assert {"MRS-DISP-069", "MRS-PREFLIGHT-017"} <= REGISTERED_CODES
    assert classify("MRS-DISP-069") is Verdict.ERROR
    assert classify("MRS-PREFLIGHT-017") is Verdict.WARN


def test_a_worktree_holding_the_three_files_is_its_own_project_root(tmp_path: Path) -> None:
    main, worktree = _checkout_and_worktree(tmp_path)
    _lay(main)
    _lay(worktree)
    assert dispatch_core.missing_project_root_files(main, worktree) == ()


def test_a_worktree_without_bmad_names_each_file_the_checkout_holds(tmp_path: Path) -> None:
    main, worktree = _checkout_and_worktree(tmp_path)
    _lay(main)
    assert dispatch_core.missing_project_root_files(main, worktree) == _ROOT_FILES


def test_one_missing_file_is_named_alone(tmp_path: Path) -> None:
    main, worktree = _checkout_and_worktree(tmp_path)
    _lay(main)
    _lay(worktree, (_ROOT_FILES[0], _ROOT_FILES[2]))
    assert dispatch_core.missing_project_root_files(main, worktree) == (_ROOT_FILES[1],)


def test_a_checkout_with_no_bmad_has_nothing_a_worktree_could_fall_back_to(tmp_path: Path) -> None:
    main, worktree = _checkout_and_worktree(tmp_path)
    assert dispatch_core.missing_project_root_files(main, worktree) == ()


def _prompt(tmp_path: Path, bare_path: Path, slug: str = _SLUG) -> tuple[str, Path]:  # noqa: F811
    resolution = _launch_ready_resolution(tmp_path, bare_path)
    _main, worktree = _checkout_and_worktree(tmp_path)
    result = BmadBuildHarness().dispatch(
        worktree,
        resolution=resolution,
        project_slug=slug,
        story_key="139.10",
        spec_path=worktree / "spec.md",
        model="opus",
        budget_env={},
        log_path=tmp_path / "session.log",
    )
    return result.command[5], worktree


def test_the_prompt_names_the_worktrees_initiative_by_its_physical_path(tmp_path: Path, bare_path: Path) -> None:  # noqa: F811
    prompt, worktree = _prompt(tmp_path, bare_path)
    assert f"Initiative (physical path): {planning_store.initiative_dir(worktree, _SLUG)}\n" in prompt


def test_the_prompt_names_no_path_under_the_main_checkout(tmp_path: Path, bare_path: Path) -> None:  # noqa: F811
    """The worktree is nested in the main checkout's folder, so "under the main checkout" is any absolute path in the
    prompt outside the worktree."""
    prompt, worktree = _prompt(tmp_path, bare_path)
    paths = [Path(raw) for raw in re.findall(r"(?<![\w.~-])/[^\s'\"`]+", prompt)]
    assert paths, prompt
    outside = [path for path in paths if not path.is_relative_to(worktree)]
    assert outside == [], prompt


def test_a_slug_that_names_no_station_launches_without_an_initiative_line(tmp_path: Path, bare_path: Path) -> None:  # noqa: F811
    prompt, _worktree = _prompt(tmp_path, bare_path, slug="pyforge-acme")
    assert "Initiative (physical path)" not in prompt


class _Recorder:
    def __init__(self) -> None:
        self.argv: list[list[str]] = []

    def run(self, argv, *, cwd: Path, timeout_s: float | None = None) -> ProcessResult:
        self.argv.append(list(argv))
        return ProcessResult(returncode=0, stdout=json.dumps({"tickets": [], "epics": []}), stderr="")


def test_marshals_own_script_calls_pass_the_worktree_as_project_root(tmp_path: Path) -> None:
    """Reading 2: every call marshal makes to the tree's script goes through ``pyforge.core.ticket_tree``, which
    names the root it is given; a call about a worktree names the worktree."""
    _main, worktree = _checkout_and_worktree(tmp_path)
    recorder = _Recorder()
    ticket_tree.status(worktree, _SLUG, runner=recorder)
    ticket_tree.next_tickets(worktree, _SLUG, runner=recorder)
    assert len(recorder.argv) == 2
    for argv in recorder.argv:
        at = argv.index("--project-root")
        assert argv[at + 1] == str(worktree)


def _preflight_findings(repo_root: Path, tmp_path: Path, capsys, texts: dict[str, str]) -> list[dict]:  # noqa: F811
    slug = "acme"
    fs = FakeFs(project_dirs={tmp_path / "loop-homes" / slug})
    _seed_acknowledged(fs, tmp_path, ["claude"])
    for rel, text in texts.items():
        fs.texts[repo_root / rel] = text
    run_preflight(
        _preflight_namespace(slug, fmt="json"), vcs=FakeVcs(repo_root=repo_root), fs=fs, harness=_converged_harness()
    )
    return [f for f in json.loads(capsys.readouterr().out)["findings"] if f["code"] == "MRS-PREFLIGHT-017"]


def test_preflight_reports_a_checkout_that_sets_core_standalone(repo_root: Path, tmp_path: Path, capsys) -> None:  # noqa: F811
    found = _preflight_findings(
        repo_root, tmp_path, capsys, {"_bmad/custom/config.user.toml": "[core]\nstandalone = true\n"}
    )
    assert len(found) == 1
    assert found[0]["severity"] == "warn"
    assert "core.standalone" in found[0]["message"] and "_bmad/custom/config.user.toml" in found[0]["message"]


def test_preflight_reports_a_checkout_that_sets_bmad_workspace(repo_root: Path, tmp_path: Path, capsys) -> None:  # noqa: F811
    found = _preflight_findings(
        repo_root, tmp_path, capsys, {".git/config": '[core]\n\tbare = false\n[bmad]\n\tworkspace = "../outer"\n'}
    )
    assert len(found) == 1
    assert "bmad.workspace" in found[0]["message"] and "'../outer'" in found[0]["message"]


def test_preflight_is_silent_on_a_checkout_that_sets_neither(repo_root: Path, tmp_path: Path, capsys) -> None:  # noqa: F811
    found = _preflight_findings(
        repo_root,
        tmp_path,
        capsys,
        {
            "_bmad/config.toml": "[core]\nname = 'x'\n",
            "_bmad/custom/config.toml": "not = [valid toml\n",
            ".git/config": '[core]\n\tbare = false\n[bmad "other"]\n\tworkspace = x\n',
        },
    )
    assert found == []


def _read_if_present(path: Path) -> str | None:
    return path.read_text(encoding="utf-8") if path.is_file() else None


def test_a_setting_written_on_its_section_header_line_is_read() -> None:
    """DW-marshal-139-10-3: git reads ``[bmad] workspace = z`` as ``bmad.workspace``; so does the reader."""
    assert dispatch_core.git_config_value("[bmad] workspace = z\n", "bmad", "workspace") == "z"
    assert dispatch_core.git_config_value(
        '[core]\n\tbare = false\n[bmad] workspace = "../outer"\n', "bmad", "workspace"
    ) == ("../outer")
    assert dispatch_core.git_config_value("[core] workspace = z\n[bmad]\n", "bmad", "workspace") is None


@pytest.mark.parametrize(("value", "honoured"), [("true", True), ("false", False)])
def test_the_core_standalone_warning_says_what_its_value_does(tmp_path: Path, value: str, honoured: bool) -> None:
    """DW-marshal-139-10-2: v7 honours only ``core.standalone = true``; any other value changes nothing."""
    layer = tmp_path / "_bmad" / "config.toml"
    layer.parent.mkdir(parents=True)
    layer.write_text(f"[core]\nstandalone = {value}\n", encoding="utf-8")
    (finding,) = dispatch_core.project_root_setting_findings(tmp_path, _read_if_present)
    assert ("v7 then ignores any outer workspace" in finding.message) is honoured, finding.message
    assert ("v7 honours only true" in finding.message) is not honoured, finding.message
