"""Story 31.2 — pipeline-truth wired-or-not is class-correct (CAP-28)."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from pyforge.steward.provision import module_install_states
from pyforge.steward.suite import (
    INSTALL_CLASS_CLI,
    INSTALL_CLASS_INSTALLER_TREE,
    INSTALL_CLASS_OWN_INSTALLER,
    INSTALL_CLASS_PLAYBOOK_REL,
    INSTALL_CLASS_PLUGIN_PATH,
    INSTALL_CLASS_RUNNER_HOME,
    INSTALL_CLASS_SCAFFOLD_NA,
    INSTALL_CLASS_SKIP,
    INSTALL_CLASS_VSCODE_EXTENSION,
    SUITE_PACKAGES,
    ProbeHooks,
    StageProbe,
    SuitePackageDef,
    build_pipeline_truth_report,
    format_pipeline_truth,
    probe_wired,
)

# Story 117.4 (STEWRD-CAP-175): this module reads the live tree outside its package, so it runs in the
# station's live-tree half (pyforge-<station>-live-test) and fires on what it reads, not on every edit of the package.
pytestmark = pytest.mark.live_tree

_NON_MODULE_CLASSES = {
    "bmad-method": INSTALL_CLASS_INSTALLER_TREE,
    "bmad-loop": INSTALL_CLASS_RUNNER_HOME,
    "bmad-module-skill-forge": INSTALL_CLASS_OWN_INSTALLER,
    "bmad-labs-skills": INSTALL_CLASS_PLUGIN_PATH,
}

#: Members of the two classes whose last roster row left on 2027-01-01, its repository gone (steward Story 249.1). The
#: classes stay, as the skip class did when its last member left (Story 45.1).
_SCAFFOLD = SuitePackageDef(name="a-template", install_class=INSTALL_CLASS_SCAFFOLD_NA)
_EXTENSION = SuitePackageDef(
    name="an-extension", install_class=INSTALL_CLASS_VSCODE_EXTENSION, wire_pixi_task="an-extension-install"
)
#: A package wired by all of its skill folders, with a config key beside them that must not decide.
_SKILL_SET = SuitePackageDef(
    name="a-skill-set", wire_skill_names_all=("one-setup", "one-agent", "one-eval"), wire_bmad_config_keys=("one",)
)


def _repo_root() -> Path:
    here = Path(__file__).resolve()
    for parent in here.parents:
        if (parent / "pixi.toml").is_file() and (parent / "_bmad-output").is_dir():
            return parent
    raise AssertionError("could not locate repository root from test file")


def _by_name() -> dict[str, SuitePackageDef]:
    return {p.name: p for p in SUITE_PACKAGES}


def test_the_non_module_pieces_declare_playbook_classes():
    roster = _by_name()
    for name, install_class in _NON_MODULE_CLASSES.items():
        assert roster[name].install_class == install_class, name
    assert roster["bmad-eval-quality"].install_class == INSTALL_CLASS_CLI


def test_template_never_reports_wired_even_with_module_census_hits(tmp_path: Path):
    (tmp_path / "_bmad" / "core").mkdir(parents=True)
    (tmp_path / "_bmad" / "bmm").mkdir(parents=True)
    skills = tmp_path / ".agents" / "skills"
    skills.mkdir(parents=True)
    (skills / "bmad-loop-setup").mkdir()
    (tmp_path / "docs" / "dashboard").mkdir(parents=True)
    assert probe_wired(tmp_path, _SCAFFOLD).value == "n/a"


def test_loop_skill_census_alone_is_not_wired(tmp_path: Path):
    skills = tmp_path / ".agents" / "skills"
    skills.mkdir(parents=True)
    (skills / "bmad-loop-setup").mkdir()
    probe = probe_wired(tmp_path, _by_name()["bmad-loop"])
    assert probe.value != "wired"
    assert probe.value == "missing"


def test_loop_runner_home_is_provisionable_when_locator_exists(tmp_path: Path):
    scripts = tmp_path / "scripts"
    scripts.mkdir()
    (scripts / "bmad-loop-worktree").write_text("#!/bin/sh\n", encoding="utf-8")
    probe = probe_wired(tmp_path, _by_name()["bmad-loop"])
    assert probe.value == "provisionable"


def test_labs_skill_census_alone_is_not_wired(tmp_path: Path):
    skills = tmp_path / ".agents" / "skills"
    skills.mkdir(parents=True)
    (skills / "ai-multimodal").mkdir()
    (skills / "ultrathink-protocol").mkdir()
    probe = probe_wired(tmp_path, _by_name()["bmad-labs-skills"])
    assert probe.value != "wired"
    assert probe.value == "missing"


def test_labs_plugin_path_documented_from_playbook(tmp_path: Path):
    playbook = tmp_path / INSTALL_CLASS_PLAYBOOK_REL
    playbook.parent.mkdir(parents=True)
    playbook.write_text("npx skills add bmad-labs/skills\n", encoding="utf-8")
    probe = probe_wired(tmp_path, _by_name()["bmad-labs-skills"])
    assert probe.value == "documented"
    assert probe.value != "wired"


def test_dashboard_docs_surface_alone_is_not_wired(tmp_path: Path):
    (tmp_path / "docs" / "dashboard").mkdir(parents=True)
    (tmp_path / "presentations" / "agentic-sdlc").mkdir(parents=True)
    probe = probe_wired(tmp_path, _EXTENSION)
    assert probe.value != "wired"
    assert probe.value == "missing"
    assert probe.detail == "VS Code extension / web: pixi.toml declares no task an-extension-install"


def test_dashboard_pixi_task_is_runnable(tmp_path: Path):
    (tmp_path / "pixi.toml").write_text(
        '[feature.any-feature.tasks.an-extension-install]\ncmd = "true"\n',
        encoding="utf-8",
    )
    probe = probe_wired(tmp_path, _EXTENSION)
    assert probe.value == "runnable"


def test_method_installer_tree_present(tmp_path: Path):
    (tmp_path / "_bmad" / "core").mkdir(parents=True)
    (tmp_path / "_bmad" / "bmm").mkdir(parents=True)
    probe = probe_wired(tmp_path, _by_name()["bmad-method"])
    assert probe.value == "present"
    assert probe.value != "wired"


def _v7_record(root: Path, *, lists_bmad: bool = True, bmad_folder: bool = True, locked: bool = True) -> Path:
    """A v7 install record: `bmod-core-tools` (core-tools 7.2.1) listing `bmad`, its folder, a lock and a row."""
    skills = root / ".agents" / "skills"
    (skills / "bmod-core-tools").mkdir(parents=True)
    listed = '"bmad"' if lists_bmad else ""
    (skills / "bmod-core-tools" / "bmod.toml").write_text(
        f'[bmod]\ncode = "core-tools"\nversion = "7.2.1"\nskills = [{listed}]\n', encoding="utf-8"
    )
    if bmad_folder:
        (skills / "bmad").mkdir()
        (skills / "bmad" / "bmod.toml").write_text('[skill]\nbmod = "bmod-core-tools"\n', encoding="utf-8")
    names = ("bmod-core-tools", "bmad") if locked else ("bmod-core-tools",)
    lock = {"version": 2, "skills": {n: {"source": "acme/core", "ref": "v7.2.1"} for n in names}}
    (root / "skills-lock.json").write_text(json.dumps(lock), encoding="utf-8")
    (root / "docs" / "governance").mkdir(parents=True)
    (root / "docs" / "governance" / "bmad-module-set.toml").write_text(
        'schema = 1\nharnesses = ["claude-code"]\n\n[[source]]\nname = "core-tools"\nrepo = "acme/core"\n'
        'path = "skills"\nref = "v7.2.1"\ncommit = "' + "1" * 40 + '"\nskills = ["bmod-core-tools", "bmad"]\n',
        encoding="utf-8",
    )
    return root


def test_method_installer_tree_present_from_the_v7_install_record(tmp_path: Path):
    """Story 165.3 (STEWRD-CAP-196): on v7 the method's installer tree is wired when the module record
    that lists the `bmad` skill is installed, by the record's own reading and its module-set row's; `_bmad/core` and
    `_bmad/bmm` are gone, and no 6.x manifest is read."""
    probe = probe_wired(_v7_record(tmp_path), _by_name()["bmad-method"])
    assert (probe.value, probe.ok) == ("present", True), probe.detail
    assert probe.detail == "install record: core-tools 7.2.1 (.agents/skills/bmod-core-tools/bmod.toml) installed"


@pytest.mark.parametrize(
    ("shape", "named"),
    [
        ({"lists_bmad": False}, "no module record lists the bmad skill"),
        ({"bmad_folder": False}, "lists bmad, which no folder holds"),
        ({"locked": False}, "which skills-lock.json does not hold at v7.2.1"),
    ],
    ids=["no-record-lists-bmad", "record-without-its-skill", "row-the-lock-does-not-hold"],
)
def test_method_installer_tree_missing_on_a_partial_v7_install(tmp_path: Path, shape: dict, named: str):
    probe = probe_wired(_v7_record(tmp_path, **shape), _by_name()["bmad-method"])
    assert probe.value == "missing", probe.detail
    assert named in probe.detail


def test_method_installer_tree_is_not_read_from_a_v7_config_beside_a_bmad_skill_alone(tmp_path: Path):
    """Story 164.2's interim reading (`_bmad/config.toml` beside a `bmad` skill) is gone: without the install record the
    tree is not the method's."""
    (tmp_path / "_bmad").mkdir()
    (tmp_path / "_bmad" / "config.toml").write_text('[core]\nproject_name = "x"\n', encoding="utf-8")
    (tmp_path / ".agents" / "skills" / "bmad").mkdir(parents=True)
    (tmp_path / ".agents" / "skills" / "bmad" / "SKILL.md").write_text("---\nname: bmad\n---\n", encoding="utf-8")
    assert probe_wired(tmp_path, _by_name()["bmad-method"]).value == "missing"


def test_module_code_reads_the_v7_install_record(tmp_path: Path):
    """Story 165.3: on v7 TEA and the creative suite are wired by the install record, and a 6.x roster left in `_bmad/custom/config.toml` is not read."""
    root = _v7_record(tmp_path)
    by_name = _by_name()
    assert probe_wired(root, by_name["bmad-method-test-architecture-enterprise"]).value == "unwired"
    tea = root / ".agents" / "skills" / "bmod-tea"
    tea.mkdir()
    (tea / "bmod.toml").write_text('[bmod]\ncode = "tea"\nversion = "4.10.3"\nskills = []\n', encoding="utf-8")
    config = root / "_bmad" / "custom" / "config.toml"
    config.parent.mkdir(parents=True)
    config.write_text('[modules.cis]\nprovisioned_by = "steward"\n', encoding="utf-8")

    probe = probe_wired(root, by_name["bmad-method-test-architecture-enterprise"])
    assert (probe.value, probe.detail) == ("wired", "install record: tea installed")
    creative = probe_wired(root, by_name["bmad-creative-intelligence-suite"])
    assert (creative.value, creative.detail) == ("unwired", "install record: cis not installed")


def test_module_code_on_a_partial_v7_install_names_what_disagrees(tmp_path: Path):
    """The review of Story 165.3: a module whose record lists a skill no folder holds is unwired, and the probe says
    which record and which skill, not merely "not installed"."""
    root = _v7_record(tmp_path)
    tea = root / ".agents" / "skills" / "bmod-tea"
    tea.mkdir()
    (tea / "bmod.toml").write_text(
        '[bmod]\ncode = "tea"\nversion = "4.10.3"\nskills = ["bmad-tea"]\n', encoding="utf-8"
    )

    probe = probe_wired(root, _by_name()["bmad-method-test-architecture-enterprise"])

    assert (probe.value, probe.detail) == (
        "unwired",
        "install record: tea partial: its record (.agents/skills/bmod-tea/bmod.toml) lists bmad-tea, which no folder "
        "holds",
    )


def test_the_skip_class_stays_after_its_last_member_left_the_roster():
    # Its last member left the roster 2026-09-05 (Story 45.1); the skip class itself stays.
    retired = SuitePackageDef(name="retired-module", install_class=INSTALL_CLASS_SKIP)
    assert probe_wired(Path("."), retired).value == "skip"


def test_cli_class_is_runnable_only_when_bin_on_path(tmp_path: Path, monkeypatch):
    eq = _by_name()["bmad-eval-quality"]
    monkeypatch.setenv("PATH", str(tmp_path))
    missing = probe_wired(tmp_path, eq)
    assert missing.value == "missing"
    assert missing.ok is True
    exe = tmp_path / "eval-quality"
    exe.write_text("#!/bin/sh\n", encoding="utf-8")
    exe.chmod(0o755)
    runnable = probe_wired(tmp_path, eq)
    assert runnable.value == "runnable"
    assert str(exe) in runnable.detail


def test_cli_class_falls_back_to_the_local_recipes_env_bin_dir(tmp_path: Path, monkeypatch):
    # A CLI-only bmad-suite tool (bmad-eval-quality) is pixi-pinned under
    # local-recipes's own env, never a station env -- a probe run under a
    # station env's own isolated PATH must still find it there before
    # declaring it missing.
    eq = _by_name()["bmad-eval-quality"]
    monkeypatch.setenv("PATH", str(tmp_path))
    guild_bin = tmp_path / ".pixi" / "envs" / "pyforge-guild" / "bin"
    guild_bin.mkdir(parents=True)
    exe = guild_bin / "eval-quality"
    exe.write_text("#!/bin/sh\n", encoding="utf-8")
    exe.chmod(0o755)
    runnable = probe_wired(tmp_path, eq)
    assert runnable.value == "runnable"
    assert str(exe) in runnable.detail


def test_report_names_each_non_module_piece_by_class(tmp_path: Path):
    (tmp_path / "scripts").mkdir()
    (tmp_path / "scripts" / "bmad-loop-worktree").write_text("#!/bin/sh\n", encoding="utf-8")
    (tmp_path / "_bmad" / "core").mkdir(parents=True)
    (tmp_path / "_bmad" / "bmm").mkdir(parents=True)
    playbook = tmp_path / INSTALL_CLASS_PLAYBOOK_REL
    playbook.parent.mkdir(parents=True)
    playbook.write_text("npx skills add bmad-labs/skills\n", encoding="utf-8")

    def _wired(repo: Path, pkg: SuitePackageDef) -> StageProbe:
        return probe_wired(repo, pkg)

    hooks = ProbeHooks(
        npm=lambda _n: "1.0.0",
        github=lambda *_a: "1.0.0",
        channel=lambda _p: "1.0.0",
        recipe=lambda _r, _p: "1.0.0",
        installed=lambda _r, _p: "1.0.0",
        wired=_wired,
    )
    report = build_pipeline_truth_report(tmp_path, hooks=hooks)
    by_name = {p.name: p for p in report.packages}
    for name, install_class in _NON_MODULE_CLASSES.items():
        row = by_name[name]
        assert row.install_class == install_class
        assert row.wired.value != "wired"
    text = format_pipeline_truth(report, as_json=False)
    for token in _NON_MODULE_CLASSES.values():
        assert token in text


def test_baseline_json_names_install_class_for_the_non_module_pieces(capsys):
    import json

    from pyforge.steward.cli import EXIT_OK, main

    rc = main(["suite", "pipeline-truth", "--baseline", "--json"])
    assert rc == EXIT_OK
    payload = json.loads(capsys.readouterr().out)
    by_name = {p["name"]: p for p in payload["packages"]}
    for name, install_class in _NON_MODULE_CLASSES.items():
        assert by_name[name]["install_class"] == install_class


# ── Story 46.9: wired fixes -- labs, a whole skill set, tea/cis, manticore ─


def test_labs_wired_when_all_three_consented_skills_present(tmp_path: Path):
    skills = tmp_path / ".agents" / "skills"
    skills.mkdir(parents=True)
    for name in ("mcp-builder", "slides-generator", "release-please"):
        (skills / name).mkdir()
    probe = probe_wired(tmp_path, _by_name()["bmad-labs-skills"])
    assert probe.value == "wired"


def test_a_skill_set_is_wired_when_every_folder_is_present(tmp_path: Path):
    skills = tmp_path / ".agents" / "skills"
    skills.mkdir(parents=True)
    for name in _SKILL_SET.wire_skill_names_all:
        (skills / name).mkdir()
    assert probe_wired(tmp_path, _SKILL_SET).value == "wired"


def test_a_partial_skill_set_stays_unwired_even_with_the_config_key_present(tmp_path: Path):
    """Review finding (HIGH) of Story 46.9: an earlier draft's `wire_skill_names_all` check ran first and not alone, so
    a miss fell through to the package's `wire_bmad_config_keys` check, which reports a hit from a key that the config
    merge writes whether or not every skill folder landed."""
    skills = tmp_path / ".agents" / "skills"
    skills.mkdir(parents=True)
    for name in _SKILL_SET.wire_skill_names_all[:2]:
        (skills / name).mkdir()
    assert probe_wired(tmp_path, _SKILL_SET).value == "unwired"
    (tmp_path / "_bmad").mkdir()
    (tmp_path / "_bmad" / "config.yaml").write_text("one:\n  provisioned_by: steward\n", encoding="utf-8")
    assert probe_wired(tmp_path, _SKILL_SET).value == "unwired"


def test_a_6x_roster_wires_no_module_code(tmp_path: Path):
    """Story 173.2: steward can no longer install what a 6.x roster names, so `_bmad/custom/config.toml` and
    `_bmad/config.yaml` are not read; only the install record wires a module."""
    config_toml = tmp_path / "_bmad" / "custom" / "config.toml"
    config_toml.parent.mkdir(parents=True)
    config_toml.write_text('[modules.tea]\nprovisioned_by = "steward"\n', encoding="utf-8")
    (tmp_path / "_bmad" / "config.yaml").write_text("cis:\n  provisioned_by: steward\n", encoding="utf-8")

    by_name = _by_name()
    for name, code in (
        ("bmad-method-test-architecture-enterprise", "tea"),
        ("bmad-creative-intelligence-suite", "cis"),
    ):
        probe = probe_wired(tmp_path, by_name[name])
        assert (probe.value, probe.detail) == ("unwired", f"install record: {code} not installed")


def test_module_code_roster_absent_is_unwired_even_with_stray_skill_dirs(tmp_path: Path):
    """The new, stricter, correct-per-AD-9 behavior: a stray skill directory
    with no roster entry no longer reports `wired` (the old prefix/dir
    census would have)."""
    skills = tmp_path / ".agents" / "skills"
    skills.mkdir(parents=True)
    (skills / "bmad-testarch-fixture").mkdir()
    probe = probe_wired(tmp_path, _by_name()["bmad-method-test-architecture-enterprise"])
    assert probe.value != "wired"
    assert probe.value == "unwired"


def test_manticore_unwired_when_studio_root_absent(tmp_path: Path, monkeypatch):
    studio_root = tmp_path / "pyforge-studio"
    monkeypatch.setenv("PYFORGE_STUDIO_ROOT", str(studio_root))
    probe = probe_wired(tmp_path, _by_name()["bmad-manticore"])
    assert probe.value == "unwired"


def test_manticore_unwired_when_studio_root_exists_but_empty(tmp_path: Path, monkeypatch):
    studio_root = tmp_path / "pyforge-studio"
    studio_root.mkdir()
    monkeypatch.setenv("PYFORGE_STUDIO_ROOT", str(studio_root))
    probe = probe_wired(tmp_path, _by_name()["bmad-manticore"])
    assert probe.value == "unwired"


def test_manticore_wired_when_studio_has_bmad_and_mc_skill(tmp_path: Path, monkeypatch):
    studio_root = tmp_path / "pyforge-studio"
    (studio_root / "_bmad").mkdir(parents=True)
    (studio_root / ".claude" / "skills" / "mc-fixture-skill").mkdir(parents=True)
    monkeypatch.setenv("PYFORGE_STUDIO_ROOT", str(studio_root))
    probe = probe_wired(tmp_path, _by_name()["bmad-manticore"])
    assert probe.value == "wired"


def test_manticore_studio_root_env_set_but_empty_falls_back_to_default_not_cwd(tmp_path: Path, monkeypatch):
    """Review finding (medium): `os.environ.get(key, default)` only falls
    back to `default` when the key is ABSENT, not when it is
    present-but-empty (`PYFORGE_STUDIO_ROOT=""`). An earlier draft would
    have resolved `Path("").expanduser()` -- the process's cwd -- instead
    of the documented default (`~/pyforge-studio`), silently reintroducing
    the in-repo signal AD-3 retired whenever this duty happens to run from
    a directory that has its own `_bmad/`/`mc-*` content (this repo's own
    root, for instance).

    Hermetic against the real machine's actual home directory: `HOME` is
    monkeypatched to a fresh, definitely-empty `tmp_path` subdirectory, so
    the DEFAULT resolves to a known, controlled, nonexistent path -- never
    the real `~/pyforge-studio` this test suite otherwise shares with a
    live, ambient (and currently coincidentally empty, but not a test
    concern either way) machine directory. `chdir`s into a SEPARATE cwd
    that DOES have `_bmad/` + an `mc-*` skill -- the shape that would
    wrongly read `wired` if the empty-string fallback bug used cwd instead
    of the (here, controlled-empty) default.
    """
    fake_home = tmp_path / "home"
    fake_home.mkdir()
    cwd_with_content = tmp_path / "cwd"
    (cwd_with_content / "_bmad").mkdir(parents=True)
    (cwd_with_content / ".claude" / "skills" / "mc-fixture-skill").mkdir(parents=True)
    monkeypatch.setenv("HOME", str(fake_home))
    monkeypatch.setenv("PYFORGE_STUDIO_ROOT", "")
    monkeypatch.chdir(cwd_with_content)
    probe = probe_wired(cwd_with_content, _by_name()["bmad-manticore"])
    assert probe.value == "unwired"
    assert str(cwd_with_content) not in (probe.detail or "")


def test_live_repo_wired_predicates_ad9_and_studio(monkeypatch):
    """Task 2 AC (live, this repo): labs, tea and cis are each probed by their own mechanism. Labs and tea are backed
    by git-tracked `.agents/skills/` content, so those assertions hold on any clone, not just this machine. The
    creative suite left the active set at the move to BMAD v7 (operator ruling 2026-12-07 (aq)), so its expected value
    is derived from the install record, as manticore's is from its studio below.

    manticore is different in kind (review finding, Story 46.6): its
    backing state is `$PYFORGE_STUDIO_ROOT` (default `~/pyforge-studio`),
    a directory AD-3 deliberately keeps OUTSIDE git -- never portable
    across machines or clones the way the others are. An earlier draft
    hardcoded `== "wired"` here because Story 46.6 happened to complete its
    real studio install on THIS machine, which would fail on any other
    machine (or a fresh clone) where that install never ran. The fix:
    derive the expected value the same way `probe_wired`'s own
    `INSTALL_CLASS_STUDIO_MODULE` branch does, so this assertion is correct
    on every machine -- including one where the studio was never
    installed -- rather than asserting a fact that is true only here,
    only today."""
    monkeypatch.delenv("PYFORGE_STUDIO_ROOT", raising=False)
    repo = _repo_root()
    roster = _by_name()
    assert probe_wired(repo, roster["bmad-labs-skills"]).value == "wired"
    assert probe_wired(repo, roster["bmad-method-test-architecture-enterprise"]).value == "wired"
    states = module_install_states(cwd=repo)
    creative = roster["bmad-creative-intelligence-suite"]
    expected = "wired" if states.get(creative.module_code) == "installed" else "unwired"
    assert probe_wired(repo, creative).value == expected

    studio_root = Path("~/pyforge-studio").expanduser()
    studio_skills = studio_root / ".claude" / "skills"
    studio_has_mc_skill = (
        (studio_root / "_bmad").is_dir()
        and studio_skills.is_dir()
        and any(p.is_dir() and p.name.startswith("mc-") for p in studio_skills.iterdir())
    )
    expected_manticore = "wired" if studio_has_mc_skill else "unwired"
    assert probe_wired(repo, roster["bmad-manticore"]).value == expected_manticore


def test_live_repo_names_each_non_module_piece():
    """Story 46.9: `bmad-labs-skills` is the one exception to "the
    non-module classes never report wired" -- this repo's own live state has
    all four Story 46.5-consented skills actually provisioned under
    `.agents/skills/`, so the plugin-path class's fixed probe correctly
    reports `wired`, not the stale `documented`."""
    repo = _repo_root()
    roster = _by_name()
    for name, install_class in _NON_MODULE_CLASSES.items():
        probe = probe_wired(repo, roster[name])
        if name == "bmad-labs-skills":
            assert probe.value == "wired"
        else:
            assert probe.value != "wired", name
        assert roster[name].install_class == install_class
