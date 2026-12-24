"""`module_install_states` + `format_module_states` + `provision --list-modules` CLI dispatch — Stories 6.2 and 165.3.

The states are read from the tree's v7 install record: the lock the Skills CLI writes, each module's own `bmod.toml` and
the module set. It is a pure filesystem read: no subprocess runs here. The 6.x roster, which named the modules that
conda packages' installers laid, left with those installers (Story 173.2).
"""

from __future__ import annotations

import argparse
import json

from pyforge.steward.cli import EXIT_FAILED, EXIT_OK, main
from pyforge.steward.provision import ProvisionDuty, format_module_states, module_install_states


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


# ── a tree with no install record ────────────────────────────────────────


def test_a_tree_with_no_install_record_has_no_modules_whatever_6x_roster_it_holds(tmp_path, monkeypatch, capsys):
    """Story 173.2: the 6.x roster is not read, since steward can no longer install what it names."""
    (tmp_path / "_bmad/custom").mkdir(parents=True)
    (tmp_path / "_bmad/config.yaml").write_text("bmb:\n  output_folder: skills\n", encoding="utf-8")
    (tmp_path / "_bmad/custom/config.toml").write_text('[modules.tea]\nprovisioned_by = "steward"\n', encoding="utf-8")
    monkeypatch.setattr("pyforge.steward.provision.repo_root", lambda: tmp_path)

    assert module_install_states(cwd=tmp_path) == {}
    assert main(["provision", "--list-modules"]) == EXIT_OK
    assert "no modules registered" in capsys.readouterr().out
    assert main(["provision", "--list-modules", "--json"]) == EXIT_OK
    assert json.loads(capsys.readouterr().out) == {}


def test_an_unreadable_lock_is_a_parseable_error_under_json(tmp_path, monkeypatch, capsys):
    """An error raised on `--list-modules`'s own path must honor `--json`."""
    (tmp_path / "skills-lock.json").write_text("{", encoding="utf-8")
    monkeypatch.setattr("pyforge.steward.provision.repo_root", lambda: tmp_path)

    rc = main(["provision", "--list-modules", "--json"])

    assert rc == EXIT_FAILED
    assert "skills-lock.json is not valid JSON" in json.loads(capsys.readouterr().err)["error"]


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


def test_list_modules_takes_precedence_over_everything_else(tmp_path, monkeypatch):
    """`--list-modules` is the first precedence check, ahead of `--module` / `--verify` / `--list`."""
    _v7_record_tree(tmp_path)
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
    assert "core-tools" in result.summary
    assert "nope" not in result.summary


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
