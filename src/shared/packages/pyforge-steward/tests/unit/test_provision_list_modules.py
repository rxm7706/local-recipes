"""`module_install_states` + `format_module_states` + `provision
--list-modules` CLI dispatch — Story 6.2.

Covers every row of the story spec's I/O & Edge-Case Matrix (no
`_bmad/config.yaml`, a `bmb:` key present, `--json`, malformed YAML honors
`--json` on its error path, a non-mapping `_bmad/config.yaml` degrades to
all-`available`), a read-only guard, and a precedence test mirroring
`test_provision_module.py`'s own
`test_provision_module_takes_precedence_over_verify_and_list` shape. This
is a pure filesystem read — no subprocess is ever exercised here, unlike
`--module`.

Story 15.3 grew `_SUPPORTED_MODULES` to five names; every "all available"
assertion below expects that full set. WDS is skip-only and must never
appear.
"""

from __future__ import annotations

import argparse
import json
import tomllib

import pytest
import yaml

from pyforge.steward.cli import EXIT_FAILED, EXIT_OK, main
from pyforge.steward.provision import (
    _SKIPPED_MODULES,
    _SUPPORTED_MODULES,
    ProvisionDuty,
    format_module_states,
    module_install_states,
)

_ALL_AVAILABLE = {name: "available" for name in _SUPPORTED_MODULES}
_WIRED_NAMES = frozenset(_SUPPORTED_MODULES)


def _full_namespace(**overrides):
    base = {
        "module": None,
        "env": None,
        "runner": None,
        "list": False,
        "verify": False,
        "list_modules": False,
        "json": False,
    }
    base.update(overrides)
    return argparse.Namespace(**base)


def _write_bmad_config(tmp_path, text):
    bmad_dir = tmp_path / "_bmad"
    bmad_dir.mkdir(parents=True, exist_ok=True)
    (bmad_dir / "config.yaml").write_text(text, encoding="utf-8")
    return bmad_dir / "config.yaml"


def _write_custom_config_toml(tmp_path, text):
    custom_dir = tmp_path / "_bmad" / "custom"
    custom_dir.mkdir(parents=True, exist_ok=True)
    (custom_dir / "config.toml").write_text(text, encoding="utf-8")
    return custom_dir / "config.toml"


# ── module_install_states (primitive) ────────────────────────────────────


def test_module_install_states_reports_available_when_config_yaml_is_absent(tmp_path):
    states = module_install_states(cwd=tmp_path)

    assert states == _ALL_AVAILABLE
    assert "wds" not in states


def test_module_install_states_reports_installed_when_the_module_key_is_present(tmp_path):
    _write_bmad_config(tmp_path, "bmb:\n  output_folder: skills\n")

    states = module_install_states(cwd=tmp_path)

    assert states["bmb"] == "installed"
    assert all(states[n] == "available" for n in _WIRED_NAMES if n != "bmb")


def test_module_install_states_ignores_unrelated_top_level_keys(tmp_path):
    _write_bmad_config(tmp_path, "core:\n  output_folder: something\n")

    states = module_install_states(cwd=tmp_path)

    assert states == _ALL_AVAILABLE


def test_module_install_states_non_mapping_config_yaml_degrades_to_all_available(tmp_path):
    _write_bmad_config(tmp_path, "- just\n- a\n- list\n")

    states = module_install_states(cwd=tmp_path)

    assert states == _ALL_AVAILABLE


def test_module_install_states_malformed_config_yaml_raises_yaml_error(tmp_path):
    _write_bmad_config(tmp_path, "bmb: [unterminated\n")

    with pytest.raises(yaml.YAMLError):
        module_install_states(cwd=tmp_path)


def test_module_install_states_empty_config_yaml_degrades_to_all_available(tmp_path):
    """`yaml.safe_load` on an empty/comment-only file returns `None`, a
    distinct branch from "parses to a non-dict" -- both must degrade to `{}`
    rather than raising."""
    _write_bmad_config(tmp_path, "# just a comment, no content\n")

    states = module_install_states(cwd=tmp_path)

    assert states == _ALL_AVAILABLE


def test_module_install_states_unreadable_encoding_raises_unicode_decode_error(tmp_path):
    """A `_bmad/config.yaml` with invalid UTF-8 bytes must raise
    `UnicodeDecodeError` from the primitive -- `ProvisionDuty.run()`'s
    boundary is what turns this into a clean `DutyResult`, not this
    function."""
    bmad_dir = tmp_path / "_bmad"
    bmad_dir.mkdir(parents=True)
    (bmad_dir / "config.yaml").write_bytes(b"bmb: \xff\xfe invalid utf8\n")

    with pytest.raises(UnicodeDecodeError):
        module_install_states(cwd=tmp_path)


# ── AD-9 two-location read (Story 46.2) ──────────────────────────────────


def test_module_install_states_reports_installed_from_custom_config_toml(tmp_path):
    """A module recorded only under `_bmad/custom/config.toml`'s
    `[modules.<name>]` (the new roster location every `CondaInstallBackend`
    module's provisioning path now writes) reports installed too."""
    _write_custom_config_toml(
        tmp_path,
        '[modules.utility-skills]\nprovisioned_by = "steward"\n'
        'installer = "bmad-utility-skills-install"\nskills = ["bmad-os-gh-triage"]\n',
    )

    states = module_install_states(cwd=tmp_path)

    assert states["utility-skills"] == "installed"
    assert all(states[n] == "available" for n in _WIRED_NAMES if n != "utility-skills")


def test_module_install_states_two_location_read_cis_legacy_and_utility_new(tmp_path):
    """The story's own I/O Matrix row: `cis` recorded only in the legacy
    `_bmad/config.yaml`, `utility-skills` recorded only in the new
    `_bmad/custom/config.toml` -- both report installed; a module in
    neither location still reports available."""
    _write_bmad_config(tmp_path, "cis:\n  installer: bmad-cis-install\n")
    _write_custom_config_toml(
        tmp_path,
        '[modules.utility-skills]\nprovisioned_by = "steward"\n'
        'installer = "bmad-utility-skills-install"\nskills = ["bmad-os-gh-triage"]\n',
    )

    states = module_install_states(cwd=tmp_path)

    assert states["cis"] == "installed"
    assert states["utility-skills"] == "installed"
    assert states["tea"] == "available"
    assert states["manticore"] == "available"
    assert states["bmb"] == "available"


def test_module_install_states_ignores_non_module_custom_config_toml_sections(tmp_path):
    """`[modules.bmm]` / `[modules.skf]` (unrelated custom-config sections
    this file already carries) must not be misread as a registered
    module's install state."""
    _write_custom_config_toml(tmp_path, '[modules.bmm]\nuser_skill_level = "intermediate"\n')

    states = module_install_states(cwd=tmp_path)

    assert states == _ALL_AVAILABLE


def test_module_install_states_malformed_custom_config_toml_raises_toml_decode_error(tmp_path):
    """Mirrors the malformed-YAML precedent above: a malformed `_bmad/
    custom/config.toml` propagates `tomllib.TOMLDecodeError`, not swallowed."""
    _write_custom_config_toml(tmp_path, "[modules.tea\n")

    with pytest.raises(tomllib.TOMLDecodeError):
        module_install_states(cwd=tmp_path)


def test_supported_modules_are_exactly_the_five_wire_decided_names():
    """Story 15.3 / STEWRD-CAP-23: registry is {bmb, tea, cis, utility-skills,
    manticore}; WDS stays skip-only."""
    assert set(_SUPPORTED_MODULES) == {
        "bmb",
        "tea",
        "cis",
        "utility-skills",
        "manticore",
    }
    assert "wds" not in _SUPPORTED_MODULES
    assert "wds" in _SKIPPED_MODULES
    assert "deprecated" in _SKIPPED_MODULES["wds"].lower()


# ── format_module_states (primitive) ─────────────────────────────────────


def test_format_module_states_text_lists_every_name_with_its_state():
    text = format_module_states({"bmb": "installed"}, as_json=False)

    assert "bmb" in text
    assert "installed" in text


def test_format_module_states_json_emits_machine_readable_data():
    text = format_module_states({"bmb": "available"}, as_json=True)

    assert json.loads(text) == {"bmb": "available"}


def test_format_module_states_text_aligns_multiple_names_sorted():
    text = format_module_states({"zeta": "available", "alpha": "installed"}, as_json=False)

    lines = text.splitlines()
    assert lines[0].startswith("alpha")
    assert lines[1].startswith("zeta")
    assert "installed" in lines[0]
    assert "available" in lines[1]


def test_format_module_states_json_multiple_names_sorted():
    text = format_module_states({"zeta": "available", "alpha": "installed"}, as_json=True)

    assert list(json.loads(text).keys()) == ["alpha", "zeta"]


def test_format_module_states_empty_text_is_a_clear_sentence_not_a_blank_string():
    assert format_module_states({}, as_json=False) != ""
    assert "no modules" in format_module_states({}, as_json=False)


def test_format_module_states_empty_json_is_an_empty_object():
    assert json.loads(format_module_states({}, as_json=True)) == {}


# ── ProvisionDuty / CLI dispatch ─────────────────────────────────────────


def test_provision_list_modules_via_cli_reports_available_with_no_config_yaml(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr("pyforge.steward.provision.repo_root", lambda: tmp_path)

    rc = main(["provision", "--list-modules"])

    assert rc == EXIT_OK
    out = capsys.readouterr().out
    for name in sorted(_WIRED_NAMES):
        assert name in out
        assert "available" in out
    assert "wds" in out and "skipped:" in out


def test_provision_list_modules_via_cli_reports_installed_when_bmb_key_present(tmp_path, monkeypatch, capsys):
    _write_bmad_config(tmp_path, "bmb:\n  output_folder: skills\n")
    monkeypatch.setattr("pyforge.steward.provision.repo_root", lambda: tmp_path)

    rc = main(["provision", "--list-modules"])

    assert rc == EXIT_OK
    out = capsys.readouterr().out
    assert "bmb" in out and "installed" in out


def test_provision_list_modules_json_via_cli_emits_valid_json(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr("pyforge.steward.provision.repo_root", lambda: tmp_path)

    rc = main(["provision", "--list-modules", "--json"])

    assert rc == EXIT_OK
    payload = json.loads(capsys.readouterr().out)
    assert payload == {**_ALL_AVAILABLE, **{name: f"skipped: {reason}" for name, reason in _SKIPPED_MODULES.items()}}


def test_provision_list_modules_json_on_malformed_config_yaml_still_emits_valid_json(tmp_path, monkeypatch, capsys):
    """An error raised on `--list-modules`'s own path must honor `--json`."""
    _write_bmad_config(tmp_path, "bmb: [unterminated\n")
    monkeypatch.setattr("pyforge.steward.provision.repo_root", lambda: tmp_path)

    rc = main(["provision", "--list-modules", "--json"])

    assert rc == EXIT_FAILED
    payload = json.loads(capsys.readouterr().err)
    assert "error" in payload


def test_provision_list_modules_non_mapping_config_yaml_via_cli_degrades_to_all_available(
    tmp_path, monkeypatch, capsys
):
    _write_bmad_config(tmp_path, "- just\n- a\n- list\n")
    monkeypatch.setattr("pyforge.steward.provision.repo_root", lambda: tmp_path)

    rc = main(["provision", "--list-modules", "--json"])

    assert rc == EXIT_OK
    assert json.loads(capsys.readouterr().out) == {
        **_ALL_AVAILABLE,
        **{name: f"skipped: {reason}" for name, reason in _SKIPPED_MODULES.items()},
    }


def test_provision_list_modules_json_on_unreadable_encoding_still_emits_valid_json(tmp_path, monkeypatch, capsys):
    bmad_dir = tmp_path / "_bmad"
    bmad_dir.mkdir(parents=True)
    (bmad_dir / "config.yaml").write_bytes(b"bmb: \xff\xfe invalid utf8\n")
    monkeypatch.setattr("pyforge.steward.provision.repo_root", lambda: tmp_path)

    rc = main(["provision", "--list-modules", "--json"])

    assert rc == EXIT_FAILED
    payload = json.loads(capsys.readouterr().err)
    assert "error" in payload


def test_provision_list_modules_never_writes_to_config_yaml(tmp_path, monkeypatch):
    config = _write_bmad_config(tmp_path, "bmb:\n  output_folder: skills\n")
    before = config.read_text(encoding="utf-8")
    monkeypatch.setattr("pyforge.steward.provision.repo_root", lambda: tmp_path)

    main(["provision", "--list-modules"])

    assert config.read_text(encoding="utf-8") == before


def test_provision_list_modules_never_creates_config_yaml_when_absent(tmp_path, monkeypatch):
    monkeypatch.setattr("pyforge.steward.provision.repo_root", lambda: tmp_path)

    main(["provision", "--list-modules"])

    assert not (tmp_path / "_bmad" / "config.yaml").exists()


def test_provision_list_modules_takes_precedence_over_everything_else(tmp_path, monkeypatch):
    """`--list-modules` is the new first precedence check, ahead of
    `--module` / `--verify` / `--list` — mirrors
    `test_provision_module_takes_precedence_over_verify_and_list`'s own
    shape."""
    monkeypatch.setattr("pyforge.steward.provision.repo_root", lambda: tmp_path)

    result = ProvisionDuty().run(
        _full_namespace(
            list_modules=True,
            module="nope",
            list=True,
            verify=True,
            runner="bmad-loop",
            env="pyforge-steward",
        )
    )

    assert result.ok is True
    assert "bmb" in result.summary
    assert "nope" not in result.summary
    assert "skipped:" in result.summary


def test_provision_list_modules_via_cli_reports_both_cis_legacy_and_utility_new_installed(
    tmp_path, monkeypatch, capsys
):
    """The story's own headline AC, via the real CLI: `cis`'s roster entry
    still lives only in the legacy `_bmad/config.yaml`, `utility-skills`'s
    lives only in the new `_bmad/custom/config.toml` -- both report
    installed."""
    _write_bmad_config(tmp_path, "cis:\n  installer: bmad-cis-install\n")
    _write_custom_config_toml(
        tmp_path,
        '[modules.utility-skills]\nprovisioned_by = "steward"\n'
        'installer = "bmad-utility-skills-install"\nskills = ["bmad-os-gh-triage"]\n',
    )
    monkeypatch.setattr("pyforge.steward.provision.repo_root", lambda: tmp_path)

    rc = main(["provision", "--list-modules", "--json"])

    assert rc == EXIT_OK
    payload = json.loads(capsys.readouterr().out)
    assert payload["cis"] == "installed"
    assert payload["utility-skills"] == "installed"
    assert payload["tea"] == "available"


# ── Story 165.3 (STEWRD-CAP-196, STEWRD-CAP-191): the v7 install record ─────────────────────────────────────────


def _v7_record_tree(
    root, *, record_skills=("bmad", "bmad-help"), folders=("bmad", "bmad-help"), locked=None, row_skills=None
):
    """A v7 tree: a module set row ``core-tools``, a lock, and the record ``bmod-core`` under ``.agents/skills/``.

    ``record_skills`` is the record's ``skills`` list, ``folders`` the skill folders laid beside it (each names
    ``bmod-core`` as its record), ``locked`` the names the lock holds at the row's source and ref (default: the
    record and every folder), ``row_skills`` the skills the module-set row lists (default: the record and every skill
    the record lists)."""
    tree = root / ".agents" / "skills"
    (tree / "bmod-core").mkdir(parents=True)
    listed = ", ".join(f'"{name}"' for name in record_skills)
    (tree / "bmod-core" / "bmod.toml").write_text(
        f'[bmod]\ncode = "core-tools"\nversion = "7.2.1"\nskills = [{listed}]\n', encoding="utf-8"
    )
    for name in folders:
        (tree / name).mkdir()
        (tree / name / "bmod.toml").write_text('[skill]\nbmod = "bmod-core"\nsource = "acme/up"\n', encoding="utf-8")
    names = ("bmod-core", *folders) if locked is None else locked
    lock = {"version": 1, "skills": {n: {"source": "acme/up", "ref": "v7.2.1", "sourceType": "github"} for n in names}}
    (root / "skills-lock.json").write_text(json.dumps(lock), encoding="utf-8")
    governance = root / "docs" / "governance"
    governance.mkdir(parents=True)
    row_names = ("bmod-core", *record_skills) if row_skills is None else row_skills
    row_skills = ", ".join(f'"{name}"' for name in row_names)
    (governance / "bmad-module-set.toml").write_text(
        'schema = 1\nharnesses = ["claude-code", "devin"]\n\n'
        f'[[source]]\nname = "core-tools"\nrepo = "acme/up"\npath = "skills"\nref = "v7.2.1"\ncommit = "{"1" * 40}"\n'
        f"skills = [{row_skills}]\n",
        encoding="utf-8",
    )
    return tree


def test_v7_list_modules_lists_the_installed_modules_from_the_record_and_no_6x_name(tmp_path, monkeypatch, capsys):
    """Then: `steward provision` lists the installed modules from the record (the lock and each `bmod.toml`)."""
    _v7_record_tree(tmp_path)
    monkeypatch.setattr("pyforge.steward.provision.repo_root", lambda: tmp_path)

    rc = main(["provision", "--list-modules", "--json"])

    assert rc == EXIT_OK
    assert json.loads(capsys.readouterr().out) == {"core-tools": "installed"}


def test_v7_list_modules_names_a_record_that_lists_a_skill_no_folder_holds(tmp_path, monkeypatch, capsys):
    """Then: it names a module whose record and skills disagree, the partial install upstream warns of: here the
    record lists `bmad-help` and no folder holds it."""
    _v7_record_tree(tmp_path, folders=("bmad",), locked=("bmod-core", "bmad", "bmad-help"))
    monkeypatch.setattr("pyforge.steward.provision.repo_root", lambda: tmp_path)

    rc = main(["provision", "--list-modules"])

    assert rc == EXIT_OK
    out = capsys.readouterr().out
    line = next(line for line in out.splitlines() if line.strip().startswith("core-tools"))
    assert "partial:" in line
    assert "its record (.agents/skills/bmod-core/bmod.toml) lists bmad-help, which no folder holds" in line


def test_v7_list_modules_does_not_count_a_skill_the_module_set_leaves_out(tmp_path, monkeypatch, capsys):
    """Steward Story 170.5 (STEWRD-CAP-211): the module set is the estate's choice of a module's skills. A skill the
    module's record lists and its row leaves out is not carried, so its missing folder is no partial install; a skill
    the row does list still is (the case above)."""
    _v7_record_tree(
        tmp_path,
        record_skills=("bmad", "bmad-help", "bmad-build"),
        folders=("bmad", "bmad-help"),
        row_skills=("bmod-core", "bmad", "bmad-help"),
    )
    monkeypatch.setattr("pyforge.steward.provision.repo_root", lambda: tmp_path)

    rc = main(["provision", "--list-modules", "--json"])

    assert rc == EXIT_OK
    assert json.loads(capsys.readouterr().out) == {"core-tools": "installed"}


def test_v7_list_modules_names_a_skill_whose_record_does_not_list_it(tmp_path, monkeypatch, capsys):
    """A skill folder that names `bmod-core` as its record while the record does not list it is the other half of the
    partial install: skills without their record."""
    _v7_record_tree(tmp_path, record_skills=("bmad",), folders=("bmad", "bmad-help"))
    monkeypatch.setattr("pyforge.steward.provision.repo_root", lambda: tmp_path)

    rc = main(["provision", "--list-modules", "--json"])

    assert rc == EXIT_OK
    payload = json.loads(capsys.readouterr().out)
    assert payload["core-tools"].startswith("partial: ")
    assert "bmad-help names bmod-core as its module record, which does not list it" in payload["core-tools"]


def test_v7_list_modules_names_a_skill_whose_record_is_missing(tmp_path, monkeypatch, capsys):
    """A skill whose `[skill] bmod` names a folder that holds no record: upstream's `missing_records`."""
    tree = _v7_record_tree(tmp_path)
    (tree / "bmod-core" / "bmod.toml").unlink()
    monkeypatch.setattr("pyforge.steward.provision.repo_root", lambda: tmp_path)

    rc = main(["provision", "--list-modules", "--json"])

    assert rc == EXIT_OK
    payload = json.loads(capsys.readouterr().out)
    assert payload["bmod-core"].startswith("partial: ")
    assert "bmad names bmod-core as its module record, and bmod-core holds none" in payload["bmod-core"]


def test_v7_list_modules_names_a_row_whose_skills_the_lock_does_not_hold(tmp_path, monkeypatch, capsys):
    """A module-set row whose skill the lock does not hold at the row's ref is not installed: the row is named."""
    _v7_record_tree(tmp_path, locked=("bmod-core", "bmad"))
    monkeypatch.setattr("pyforge.steward.provision.repo_root", lambda: tmp_path)

    rc = main(["provision", "--list-modules", "--json"])

    assert rc == EXIT_OK
    state = json.loads(capsys.readouterr().out)["core-tools"]
    assert state.startswith("partial: ")
    assert "docs/governance/bmad-module-set.toml names bmad-help, which skills-lock.json does not hold" in state


def test_v7_list_modules_names_a_row_skill_whose_folder_is_a_link(tmp_path, monkeypatch, capsys):
    """The review of Story 165.3: the real tree holds a row's skill only as a real folder; a link under
    `.agents/skills/` to a folder elsewhere leaves the row partial."""
    tree = _v7_record_tree(tmp_path)
    elsewhere = tmp_path / "elsewhere" / "bmad-help"
    elsewhere.parent.mkdir()
    (tree / "bmad-help").rename(elsewhere)
    (tree / "bmad-help").symlink_to(elsewhere, target_is_directory=True)
    monkeypatch.setattr("pyforge.steward.provision.repo_root", lambda: tmp_path)

    rc = main(["provision", "--list-modules", "--json"])

    assert rc == EXIT_OK
    state = json.loads(capsys.readouterr().out)["core-tools"]
    assert state == (
        "partial: its row in docs/governance/bmad-module-set.toml names bmad-help, which skills-lock.json does not "
        "hold at v7.2.1 with a folder"
    )


def test_v7_one_skill_module_record_lists_its_own_folder(tmp_path):
    """A `bmod.toml` that holds both `[bmod]` and `[skill]` and no `skills` list is a module of one skill (upstream's
    `member_names`): its own folder."""
    from pyforge.steward.provision import install_record_states, read_install_record

    tree = tmp_path / ".agents" / "skills" / "bmad-creative-agent-director"
    tree.mkdir(parents=True)
    (tree / "bmod.toml").write_text(
        '[bmod]\ncode = "creative"\nversion = "7.2.1"\n\n[skill]\nbmod = "bmad-creative-agent-director"\n',
        encoding="utf-8",
    )
    (tmp_path / "skills-lock.json").write_text('{"version": 1, "skills": {}}', encoding="utf-8")

    record = read_install_record(cwd=tmp_path)

    assert record is not None
    assert [(m.code, m.skills) for m in record.modules] == [("creative", ("bmad-creative-agent-director",))]
    assert install_record_states(record, cwd=tmp_path) == {"creative": "installed"}


def test_v7_record_read_writes_nothing(tmp_path, monkeypatch):
    """`--list-modules` on a v7 tree reads the record and writes nothing under it."""
    _v7_record_tree(tmp_path)
    before = sorted(
        (p.relative_to(tmp_path).as_posix(), p.read_bytes() if p.is_file() else b"") for p in tmp_path.rglob("*")
    )
    monkeypatch.setattr("pyforge.steward.provision.repo_root", lambda: tmp_path)

    assert main(["provision", "--list-modules"]) == EXIT_OK

    after = sorted(
        (p.relative_to(tmp_path).as_posix(), p.read_bytes() if p.is_file() else b"") for p in tmp_path.rglob("*")
    )
    assert after == before
