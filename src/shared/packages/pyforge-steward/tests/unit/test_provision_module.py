"""`provision --module` and `--plugin` -- Stories 6.1, 46.5 and 165.3.

A module is its row in the module set, installed by the Skills CLI the locked ``bmad-method`` carries; a plugin skill is
one consented skill of its row. The real Skills CLI is never run here: ``_run_skills_cli`` or ``subprocess`` and
``pyforge.steward.provision.repo_root`` are replaced.

Story 173.2 (STEWRD-CAP-214) retired the mechanism before it, the installers of conda packages the lock no longer
holds; the first tests below hold that no name reaches one.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import signal
import subprocess
import sys
import time
from pathlib import Path

import pytest

from pyforge.steward.cli import EXIT_FAILED, EXIT_OK, main
from pyforge.steward.provision import ProvisionDuty


def _full_namespace(**overrides):
    base = {"module": None, "env": None, "runner": None, "list": False, "verify": False, "json": False}
    base.update(overrides)
    return argparse.Namespace(**base)


# ── Story 173.2 (STEWRD-CAP-214): no name reaches an installer that left the lock with its conda package ──

#: Each 6.x module name, its conda package and the installer or setup folder steward used to run from it.
_RETIRED = {
    "bmb": ("bmad-builder", "skills/bmad-bmb-setup/assets/module.yaml"),
    "cis": ("bmad-creative-intelligence-suite", "src/skills/bmad-cis-storytelling/SKILL.md"),
    "manticore": ("bmad-manticore", "skills/mc-video/SKILL.md"),
    "tea": ("bmad-method-test-architecture-enterprise", "workflows/testarch/bmad-testarch-atdd/SKILL.md"),
    "utility-skills": ("bmad-utility-skills", "skills/bmad-os-demo/SKILL.md"),
}


def _package_in_the_guild_env(root: Path, package: str, file: str) -> None:
    """The conda package laid in the checkout's environment, as it was before it left the lock."""
    path = root / ".pixi/envs/pyforge-guild/share" / package / file
    path.parent.mkdir(parents=True)
    path.write_text("code: bmb\n", encoding="utf-8")


def _no_subprocess(monkeypatch: pytest.MonkeyPatch) -> list[object]:
    calls: list[object] = []

    def run(cmd, **_kwargs):
        calls.append(cmd)
        raise AssertionError(f"a retired installer was run: {cmd}")

    monkeypatch.setattr(subprocess, "run", run)
    return calls


@pytest.mark.parametrize("name", sorted(_RETIRED))
def test_a_tree_with_no_module_set_refuses_each_6x_module_and_runs_no_installer(tmp_path, monkeypatch, capsys, name):
    _package_in_the_guild_env(tmp_path, *_RETIRED[name])
    monkeypatch.setattr("pyforge.steward.provision.repo_root", lambda: tmp_path)
    calls = _no_subprocess(monkeypatch)
    before = _tree_bytes(tmp_path)

    rc = main(["provision", "--module", name])

    assert calls == []
    assert rc == EXIT_FAILED
    assert "docs/governance/bmad-module-set.toml is missing" in "".join(capsys.readouterr())
    assert _tree_bytes(tmp_path) == before


def test_a_tree_with_no_module_set_refuses_a_plugin_skill_and_copies_nothing(tmp_path, monkeypatch, capsys):
    _package_in_the_guild_env(tmp_path, "bmad-labs-skills", "skills/mcp-builder/SKILL.md")
    monkeypatch.setattr("pyforge.steward.provision.repo_root", lambda: tmp_path)
    before = _tree_bytes(tmp_path)

    rc = main(["provision", "--plugin", "labs", "--skill", "mcp-builder"])

    assert rc == EXIT_FAILED
    assert "docs/governance/bmad-module-set.toml is missing" in "".join(capsys.readouterr())
    assert _tree_bytes(tmp_path) == before


def test_provision_module_unknown_name_with_json_emits_a_parseable_error(tmp_path, monkeypatch):
    _v7_tree(tmp_path, monkeypatch)

    result = ProvisionDuty().run(_full_namespace(module="nope", json=True))

    assert result.ok is False
    assert "'nope'" in json.loads(result.summary)["error"]


def test_provision_module_empty_string_is_refused_as_a_name(tmp_path, monkeypatch):
    """`--module ""` is refused as a name, and does not fall through to the bare-`provision` success summary: the
    empty string is falsy, so the dispatch check must use `is not None`."""
    _v7_tree(tmp_path, monkeypatch)
    calls = _no_subprocess(monkeypatch)

    result = ProvisionDuty().run(_full_namespace(module=""))

    assert result.ok is False
    assert "is not one folder name" in result.summary
    assert calls == []


def test_provision_module_takes_precedence_over_verify_and_list():
    """`--module` is the new first precedence check, ahead of `--verify` and
    `--list` (mirrors each new story's flag landing at the top of the
    if-chain)."""
    duty = ProvisionDuty()

    result = duty.run(_full_namespace(module="nope", list=True, verify=True))

    assert result.ok is False
    assert "nope" in result.summary  # --module's own handling ran, not --verify's/--list's


def test_toml_string_round_trips_a_non_bmp_scalar():
    import tomllib

    from pyforge.steward.provision import _toml_string

    rendered = "value = " + _toml_string("\U0001f600")
    assert tomllib.loads(rendered)["value"] == "\U0001f600"


# ── Story 165.3 (STEWRD-CAP-196, STEWRD-CAP-191): a module is its row in the module set, installed by the Skills
# CLI the locked bmad-method carries (Story 164.1), for the module set's install ids (Story 172.2, STEWRD-CAP-213),
# into the real tree (Story 164.13) ──────────────────────────────────────────────────────────────────────────────────

_SEVEN = ("claude-code", "cursor", "antigravity", "codex", "github-copilot", "devin", "gemini-cli")
#: The ids the Skills CLI is given: one for each of the three skill folders, never a name of ``_SEVEN`` in its place.
_THREE = ("claude-code", "devin", "universal")
_CLI = ".pixi/envs/pyforge-guild/lib/node_modules/bmad-method/node_modules/skills/bin/cli.mjs"
_V7_ROWS = {"labs": ("mcp-builder", "slides-generator"), "tea": ("bmad-tea",), "utility": ("bmad-os-demo",)}


def _git_v7(root: Path, *args: str) -> str:
    return subprocess.run(
        ["git", "-C", str(root), "-c", "user.name=fixture", "-c", "user.email=fixture@example.invalid", *args],
        capture_output=True,
        text=True,
        check=True,
    ).stdout


def _v7_tree(root: Path, monkeypatch: pytest.MonkeyPatch, *, installed: tuple[str, ...] = (), skills=None) -> Path:
    """A committed v7 tree: a module set with the rows of ``_V7_ROWS`` (or ``skills`` as the labs row), a lock that
    holds ``installed`` at their rows' refs, each a real folder linked from both harness folders, and the CLI file."""
    for key in list(os.environ):
        if key.startswith("GIT_"):
            monkeypatch.delenv(key)
    monkeypatch.setenv("GIT_CONFIG_NOSYSTEM", "1")
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", os.devnull)
    rows = dict(_V7_ROWS, **({"labs": skills} if skills is not None else {}))
    text = "schema = 1\nharnesses = [" + ", ".join(f'"{h}"' for h in _SEVEN) + "]\n"
    text += "install_ids = [" + ", ".join(f'"{i}"' for i in _THREE) + "]\n"
    for name, names in rows.items():
        quoted = ", ".join(f'"{n}"' for n in names)
        text += (
            f'\n[[source]]\nname = "{name}"\nrepo = "acme/{name}"\npath = "skills"\nref = "v2.0.0"\n'
            f'commit = "{"2" * 40}"\nskills = [{quoted}]\n'
        )
    (root / "docs/governance").mkdir(parents=True)
    (root / "docs/governance/bmad-module-set.toml").write_text(text, encoding="utf-8")
    owner = {skill: name for name, names in rows.items() for skill in names}
    lock = {"version": 2, "skills": {}}
    for skill in installed:
        (root / ".agents/skills" / skill).mkdir(parents=True)
        (root / ".agents/skills" / skill / "SKILL.md").write_text(f"# {skill}\n", encoding="utf-8")
        lock["skills"][skill] = {"source": f"acme/{owner[skill]}", "ref": "v2.0.0", "sourceType": "github"}
        for harness in (".claude/skills", ".devin/skills"):
            (root / harness).mkdir(parents=True, exist_ok=True)
            (root / harness / skill).symlink_to(f"../../.agents/skills/{skill}")
    (root / "skills-lock.json").write_text(json.dumps(lock), encoding="utf-8")
    (root / ".gitignore").write_text(".pixi/\n", encoding="utf-8")
    (root / _CLI).parent.mkdir(parents=True)
    (root / _CLI).write_text("// the Skills CLI\n", encoding="utf-8")
    _git_v7(root, "init", "-q")
    _git_v7(root, "add", "-A")
    _git_v7(root, "commit", "-q", "-m", "a v7 tree")
    monkeypatch.setattr("pyforge.steward.provision.repo_root", lambda: root)
    return root


def _fake_cli(root: Path, calls: list[list[str]], *, write: bool = True):
    def run(argv, *, cwd):
        calls.append(list(argv))
        if write:
            source, ref = argv[3].split("#")
            repo = source.rsplit("/", 1)[0]
            lock = json.loads((root / "skills-lock.json").read_text(encoding="utf-8"))
            for skill in argv[argv.index("-s") + 1 : argv.index("-a")]:
                (root / ".agents/skills" / skill).mkdir(parents=True, exist_ok=True)
                (root / ".agents/skills" / skill / "SKILL.md").write_text(f"# {skill}\n", encoding="utf-8")
                lock["skills"][skill] = {"source": repo, "ref": ref, "sourceType": "github"}
            (root / "skills-lock.json").write_text(json.dumps(lock), encoding="utf-8")
        return subprocess.CompletedProcess(argv, 0, stdout="[]", stderr="")

    return run


def _tree_bytes(root: Path) -> list[tuple[str, str | bytes]]:
    out = []
    for path in sorted(root.rglob("*")):
        if ".git" in path.relative_to(root).parts:
            continue
        rel = path.relative_to(root).as_posix()
        out.append(
            (rel, "-> " + os.readlink(path) if path.is_symlink() else path.read_bytes() if path.is_file() else "")
        )
    return out


def test_v7_module_row_is_installed_through_the_skills_cli_for_the_install_ids(tmp_path, monkeypatch, capsys):
    root = _v7_tree(tmp_path, monkeypatch)
    calls: list[list[str]] = []
    monkeypatch.setattr("pyforge.steward.provision._run_skills_cli", _fake_cli(root, calls))

    rc = main(["provision", "--module", "utility"])

    assert rc == EXIT_OK, capsys.readouterr().err
    prefix = root / ".pixi/envs/pyforge-guild"
    assert calls == [
        [str(prefix / "bin/node"), str(root / _CLI), "add", "acme/utility/skills#v2.0.0", "-s", "bmad-os-demo"]
        + ["-a", *_THREE, "-y", "--json"]
    ]
    # STEWRD-REQ-81: no name of a served harness that is not an install id reaches the CLI.
    assert not (set(_SEVEN) - set(_THREE)).intersection(calls[0])
    for harness in (".claude/skills", ".devin/skills"):
        assert os.readlink(root / harness / "bmad-os-demo") == "../../.agents/skills/bmad-os-demo"
    out = capsys.readouterr().out
    assert (
        "row 'utility' provisioned through the Skills CLI (1 skill(s) from acme/utility/skills#v2.0.0 "
        "for 3 install id(s) -> .agents/skills)"
    ) in out


def test_v7_a_provisioned_row_names_the_next_step_and_one_that_ran_nothing_does_not(tmp_path, monkeypatch, capsys):
    """DW-steward-165-3-16: after the CLI installs a row, the estate's setup step is next; a row the lock already holds
    changed nothing, so it names none."""
    root = _v7_tree(tmp_path, monkeypatch, installed=("bmad-tea",))
    monkeypatch.setattr("pyforge.steward.provision._run_skills_cli", _fake_cli(root, []))
    next_step = "  next: `pixi run -e pyforge-guild bmad-setup` sets the estate's BMAD up from the tracked answers"

    assert main(["provision", "--module", "utility"]) == EXIT_OK
    installed = capsys.readouterr().out
    assert main(["provision", "--module", "tea"]) == EXIT_OK
    already = capsys.readouterr().out

    assert next_step in installed.splitlines()
    assert "is already provisioned" in already and "next:" not in already


def test_v7_a_row_the_lock_already_holds_runs_nothing(tmp_path, monkeypatch, capsys):
    """This repository's case for `--module tea`, `--module utility` and `--plugin labs`: each row is installed,
    so each reports it and runs and writes nothing."""
    root = _v7_tree(tmp_path, monkeypatch, installed=("bmad-tea", "bmad-os-demo", "mcp-builder", "slides-generator"))
    calls: list[list[str]] = []
    monkeypatch.setattr("pyforge.steward.provision._run_skills_cli", _fake_cli(root, calls))
    (root / "_bmad/custom").mkdir(parents=True)
    (root / "_bmad/custom/config.toml").write_text(
        '[modules.tea]\ntest_artifacts = "{project-root}/_bmad-output/program-pyforge"\n', encoding="utf-8"
    )
    before = _tree_bytes(root)

    for argv in (["--module", "tea"], ["--module", "utility"], ["--plugin", "labs", "--skill", "mcp-builder"]):
        assert main(["provision", *argv]) == EXIT_OK

    out = capsys.readouterr().out
    assert calls == []
    assert _tree_bytes(root) == before
    for row in ("tea", "utility", "labs"):
        assert f"row {row!r} is already provisioned" in out and "nothing was run" in out


@pytest.mark.parametrize("code", ["bmb", "utility-skills"])
def test_v7_a_module_with_no_row_is_refused_naming_the_module_set(tmp_path, monkeypatch, capsys, code: str):
    """A 6.x module name is no row, so it is refused. `utility-skills` stood for the fixture's `utility` row until
    Story 249.1, so the case fails if that alias comes back."""
    root = _v7_tree(tmp_path, monkeypatch)
    calls: list[list[str]] = []
    monkeypatch.setattr("pyforge.steward.provision._run_skills_cli", _fake_cli(root, calls))

    rc = main(["provision", "--module", code])

    assert rc == EXIT_FAILED
    err = capsys.readouterr().err
    assert f"docs/governance/bmad-module-set.toml has no row named {code!r} (its rows: labs, tea, utility)" in err
    assert calls == []


def test_v7_refuses_an_uncommitted_tree_and_runs_nothing(tmp_path, monkeypatch, capsys):
    root = _v7_tree(tmp_path, monkeypatch)
    (root / "notes.md").write_text("not committed\n", encoding="utf-8")
    calls: list[list[str]] = []
    monkeypatch.setattr("pyforge.steward.provision._run_skills_cli", _fake_cli(root, calls))

    rc = main(["provision", "--module", "tea"])

    assert rc == EXIT_FAILED
    assert "the tree is not committed (`git status --porcelain` shows ?? notes.md)" in capsys.readouterr().err
    assert calls == []
    assert not (root / ".agents").exists()


def test_v7_refuses_when_the_skills_cli_is_missing(tmp_path, monkeypatch, capsys):
    root = _v7_tree(tmp_path, monkeypatch)
    (root / _CLI).unlink()
    monkeypatch.delenv("CONDA_PREFIX", raising=False)

    rc = main(["provision", "--module", "tea"])

    assert rc == EXIT_FAILED
    assert "the Skills CLI the locked bmad-method carries is missing at" in capsys.readouterr().err


def test_v7_a_cli_that_exits_zero_and_locks_nothing_is_not_counted(tmp_path, monkeypatch, capsys):
    root = _v7_tree(tmp_path, monkeypatch)
    calls: list[list[str]] = []
    monkeypatch.setattr("pyforge.steward.provision._run_skills_cli", _fake_cli(root, calls, write=False))

    rc = main(["provision", "--module", "tea", "--json"])

    assert rc == EXIT_FAILED
    error = json.loads(capsys.readouterr().err)["error"]
    assert error == (
        "the Skills CLI exited 0, but skills-lock.json does not hold bmad-tea from acme/tea at v2.0.0 with a folder "
        "-- not counted as provisioned"
    )


def test_v7_a_cli_that_fails_names_its_exit_and_where_it_may_have_written(tmp_path, monkeypatch, capsys):
    root = _v7_tree(tmp_path, monkeypatch)

    def fail(argv, *, cwd):
        raise subprocess.CalledProcessError(1, argv, stderr="network unreachable")

    monkeypatch.setattr("pyforge.steward.provision._run_skills_cli", fail)

    rc = main(["provision", "--module", "tea"])

    err = capsys.readouterr().err
    assert rc == EXIT_FAILED
    assert "exited 1: network unreachable" in err
    assert "`git status` shows what it changed" in err
    assert root.is_dir()


def test_v7_plugin_keeps_its_consent_list_and_installs_only_the_named_skill(tmp_path, monkeypatch, capsys):
    root = _v7_tree(tmp_path, monkeypatch)
    calls: list[list[str]] = []
    monkeypatch.setattr("pyforge.steward.provision._run_skills_cli", _fake_cli(root, calls))

    assert main(["provision", "--plugin", "labs", "--skill", "not-consented"]) == EXIT_FAILED
    assert "is not on the 'labs' consent list" in capsys.readouterr().err
    assert main(["provision", "--plugin", "labs", "--skill", "slides-generator"]) == EXIT_OK

    assert [call[3:6] for call in calls] == [["acme/labs/skills#v2.0.0", "-s", "slides-generator"]]
    assert not (root / ".agents/skills/mcp-builder").exists()


def test_v7_plugin_skill_the_row_does_not_name_is_refused(tmp_path, monkeypatch, capsys):
    root = _v7_tree(tmp_path, monkeypatch, skills=("slides-generator",))
    calls: list[list[str]] = []
    monkeypatch.setattr("pyforge.steward.provision._run_skills_cli", _fake_cli(root, calls))

    rc = main(["provision", "--plugin", "labs", "--skill", "mcp-builder"])

    assert rc == EXIT_FAILED
    assert (
        "the row 'labs' of docs/governance/bmad-module-set.toml does not name mcp-builder; its skills: slides-generator"
        in capsys.readouterr().err
    )
    assert calls == []


def test_v7_the_skills_cli_hint_names_the_module_sets_install_ids(tmp_path, monkeypatch):
    """The review of Story 165.3, and Story 172.2: the hint the catalog prints installs for the module set's install
    ids, and names none on a tree with no module set."""
    from pyforge.steward import provision

    (tmp_path / "v7").mkdir()
    root = _v7_tree(tmp_path / "v7", monkeypatch)
    assert provision.skills_cli_command("/some/catalog", cwd=root) == (
        f"pixi run -e pyforge-guild node {_CLI} add /some/catalog -a {' '.join(_THREE)} -y"
    )
    assert provision.skills_cli_command("/some/catalog", cwd=tmp_path) == (
        f"pixi run -e pyforge-guild node {_CLI} add /some/catalog -y"
    )
    # A module set that names harnesses and no install id: the hint names no agent, never the harness names.
    module_set = root / "docs/governance/bmad-module-set.toml"
    text = module_set.read_text(encoding="utf-8")
    assert "\nharnesses = [" in text
    module_set.write_text(re.sub(r"(?m)^install_ids = .*\n", "", text), encoding="utf-8")
    assert provision.skills_cli_command("/some/catalog", cwd=root) == (
        f"pixi run -e pyforge-guild node {_CLI} add /some/catalog -y"
    )


def test_v7_skills_cli_runs_with_telemetry_off_and_fails_loud(tmp_path):
    from pyforge.steward import provision

    ran = provision._run_skills_cli(
        [sys.executable, "-c", "import os; print(os.environ['DO_NOT_TRACK'], os.getcwd())"], cwd=tmp_path
    )
    assert ran.stdout.split() == ["1", str(tmp_path)]
    assert provision._SKILLS_CLI_TIMEOUT_S == 600

    with pytest.raises(subprocess.CalledProcessError) as failed:
        provision._run_skills_cli(
            [sys.executable, "-c", "import sys; print('why', file=sys.stderr); sys.exit(3)"], cwd=tmp_path
        )
    assert failed.value.returncode == 3 and failed.value.stderr.strip() == "why"


def _the_popen_the_cli_runs_with(tmp_path, monkeypatch) -> dict[str, object]:
    from pyforge.steward import provision

    seen: dict[str, object] = {}
    real = subprocess.Popen

    def popen(argv, **kwargs):
        seen.update(kwargs)
        return real(argv, **kwargs)

    monkeypatch.setattr(provision.subprocess, "Popen", popen)

    provision._run_skills_cli([sys.executable, "-c", "pass"], cwd=tmp_path)
    return seen


def test_v7_skills_cli_leads_its_own_process_group(tmp_path, monkeypatch):
    """DW-steward-165-3-6: the CLI runs in a session of its own, so its group can be killed whole."""
    seen = _the_popen_the_cli_runs_with(tmp_path, monkeypatch)

    assert seen["start_new_session"] is (os.name != "nt")


def test_v7_skills_cli_runs_with_no_stdin(tmp_path, monkeypatch):
    """DW-steward-165-3-7: the CLI never waits on a terminal prompt."""
    seen = _the_popen_the_cli_runs_with(tmp_path, monkeypatch)

    assert seen["stdin"] == subprocess.DEVNULL


def _alive(pid: int) -> bool:
    """Whether ``pid`` is a running process: gone, or a zombie nothing has reaped yet, is not."""
    try:
        state = Path(f"/proc/{pid}/stat").read_text(encoding="utf-8").rsplit(")", 1)[1].split()[0]
    except FileNotFoundError, ProcessLookupError:
        return False
    return state != "Z"


@pytest.mark.skipif(not Path("/proc/self/stat").is_file(), reason="reads /proc")
def test_v7_a_skills_cli_stopped_at_its_timeout_takes_the_processes_it_started_with_it(tmp_path, monkeypatch):
    """DW-steward-165-3-6: `subprocess.run` kills only the direct child, so a `git clone` the CLI started outlived it."""
    from pyforge.steward import provision

    started = tmp_path / "grandchild.pid"
    cli = (
        "import subprocess, sys, time\n"
        "child = subprocess.Popen([sys.executable, '-c', 'import time; time.sleep(120)'])\n"
        f"open({str(started)!r}, 'w').write(str(child.pid))\n"
        "time.sleep(120)\n"
    )
    grandchild = 0
    try:
        # The timeout is the real one, patched short. A Python that starts slower than it (a machine under heavy load)
        # is stopped before it names its child: that attempt proves nothing, so the next one has twice the time.
        timeout = 3
        for _ in range(4):
            started.unlink(missing_ok=True)
            monkeypatch.setattr(provision, "_SKILLS_CLI_TIMEOUT_S", timeout)
            began = time.monotonic()
            with pytest.raises(subprocess.TimeoutExpired):
                provision._run_skills_cli([sys.executable, "-c", cli], cwd=tmp_path)
            stopped_after = time.monotonic() - began
            if started.is_file() and started.read_text(encoding="utf-8"):
                break
            timeout *= 2
        assert started.is_file() and started.read_text(encoding="utf-8"), (
            f"the CLI did not start its child in {timeout} s"
        )
        # A kill of the CLI alone leaves its child holding the output pipes, so the call returns only when the child
        # (asleep for 120 s) does: it must return soon after the timeout instead.
        assert stopped_after < timeout + 30, f"the stopped CLI's call returned after {stopped_after:.0f} s"
        grandchild = int(started.read_text(encoding="utf-8"))
        deadline = time.monotonic() + 10
        while _alive(grandchild) and time.monotonic() < deadline:
            time.sleep(0.05)
        assert not _alive(grandchild), f"process {grandchild}, started by the stopped CLI, is still running"
    finally:
        if grandchild and _alive(grandchild):
            os.kill(grandchild, signal.SIGKILL)


_MAY_HAVE_WRITTEN = (
    "; the Skills CLI may have written under .agents/skills and skills-lock.json: `git status` shows what it changed"
)


def _provision_tea_with_a_cli_that_raises(tmp_path, monkeypatch, capsys, raised) -> tuple[Path, str]:
    root = _v7_tree(tmp_path, monkeypatch)

    def run(argv, *, cwd):
        raise raised

    monkeypatch.setattr("pyforge.steward.provision._run_skills_cli", run)

    rc = main(["provision", "--module", "tea", "--json"])

    assert rc == EXIT_FAILED
    return root, json.loads(capsys.readouterr().err)["error"]


def test_v7_a_cli_that_hangs_is_a_refusal_with_the_may_have_written_note(tmp_path, monkeypatch, capsys):
    root, error = _provision_tea_with_a_cli_that_raises(
        tmp_path, monkeypatch, capsys, subprocess.TimeoutExpired(["node"], 600)
    )

    assert error.startswith(f"the Skills CLI ({root / '.pixi/envs/pyforge-guild/bin/node'} "), error
    assert "did not finish within 600 s and was stopped" in error
    assert error.endswith(_MAY_HAVE_WRITTEN)


@pytest.mark.parametrize(
    ("raised", "said"),
    [
        (PermissionError(13, "Permission denied"), "could not be run ([Errno 13] Permission denied)"),
        (OSError(8, "Exec format error"), "could not be run ([Errno 8] Exec format error)"),
    ],
    ids=["not-executable", "cannot-exec"],
)
def test_v7_a_cli_that_could_not_be_run_is_a_refusal_that_does_not_say_it_may_have_written(
    tmp_path, monkeypatch, capsys, raised, said
):
    """DW-steward-165-3-7: a `node` that never started wrote nothing, so the may-have-written note is not true of it."""
    root, error = _provision_tea_with_a_cli_that_raises(tmp_path, monkeypatch, capsys, raised)

    assert error.startswith(f"the Skills CLI ({root / '.pixi/envs/pyforge-guild/bin/node'} "), error
    assert error.endswith(said), error
    assert "may have written" not in error


# Story 164.13's review: each guard of `skill_tree.refuse_write` that provisioning reaches, one test each. Each plants
# the one shape its guard refuses, and the refusal names it, the CLI never runs and nothing is written.
def _guard_agents_link(root):
    real = root / ".agents-real"
    (root / ".agents").rename(real) if (root / ".agents").exists() else real.mkdir()
    (root / ".agents").symlink_to(real, target_is_directory=True)


def _guard_canonical_link(root):
    (root / ".agents").mkdir(exist_ok=True)
    (root / "elsewhere").mkdir()
    (root / ".agents/skills").symlink_to(root / "elsewhere", target_is_directory=True)


def _guard_harness_link(root):
    (root / "elsewhere").mkdir()
    (root / ".claude").mkdir()
    (root / ".claude/skills").symlink_to(root / "elsewhere", target_is_directory=True)


def _guard_target_link(root):
    (root / "elsewhere").mkdir()
    (root / ".agents/skills").mkdir(parents=True)
    (root / ".agents/skills/bmad-tea").symlink_to(root / "elsewhere", target_is_directory=True)


def _guard_harness_real(root):
    (root / ".devin/skills/bmad-tea").mkdir(parents=True)
    (root / ".devin/skills/bmad-tea/SKILL.md").write_text("# a real copy\n", encoding="utf-8")


@pytest.mark.parametrize(
    ("plant", "refusal"),
    [
        (_guard_agents_link, ".agents is a link; a writer never writes through a link"),
        (_guard_canonical_link, ".agents/skills is a link; a writer never writes through a link"),
        (_guard_harness_link, ".claude/skills is a link; a harness folder is a real folder of links"),
        (_guard_target_link, ".agents/skills/bmad-tea is a link (-> "),
        (_guard_harness_real, ".devin/skills/bmad-tea is a real folder; a harness folder holds only links"),
    ],
    ids=["agents-link", "canonical-link", "harness-folder-link", "target-link", "harness-real-folder"],
)
def test_v7_provisioning_reaches_each_refuse_write_guard(tmp_path, monkeypatch, capsys, plant, refusal):
    root = _v7_tree(tmp_path, monkeypatch)
    plant(root)
    calls: list[list[str]] = []
    monkeypatch.setattr("pyforge.steward.provision._run_skills_cli", _fake_cli(root, calls))
    before = _tree_bytes(root)

    rc = main(["provision", "--module", "tea"])

    assert rc == EXIT_FAILED
    assert refusal in capsys.readouterr().err
    assert calls == []
    assert _tree_bytes(root) == before


def test_v7_provisioning_reaches_the_one_folder_name_guard(tmp_path, monkeypatch, capsys):
    root = _v7_tree(tmp_path, monkeypatch, skills=("../escape",))
    calls: list[list[str]] = []
    monkeypatch.setattr("pyforge.steward.provision._run_skills_cli", _fake_cli(root, calls))

    rc = main(["provision", "--plugin", "labs", "--skill", "mcp-builder"])  # not in the row: refused before any guard
    assert rc == EXIT_FAILED
    rc = main(["provision", "--module", "labs"])

    assert rc == EXIT_FAILED
    assert "'../escape' is not one folder name" in capsys.readouterr().err
    assert calls == []
    assert not (tmp_path.parent / "escape").exists()


@pytest.mark.parametrize("bad", ["-y", "--all"])
def test_v7_a_skill_name_that_starts_with_a_dash_is_refused_before_any_argv(tmp_path, monkeypatch, capsys, bad):
    """The review of Story 165.3 (D5): a name the CLI would read as an option never reaches its argv."""
    from pyforge.steward import skill_tree

    root = _v7_tree(tmp_path, monkeypatch, skills=(bad,))
    calls: list[list[str]] = []
    monkeypatch.setattr("pyforge.steward.provision._run_skills_cli", _fake_cli(root, calls))
    monkeypatch.setattr("pyforge.steward.provision.skills_cli_argv", lambda *a, **k: pytest.fail("an argv was built"))

    rc = main(["provision", "--module", "labs"])

    assert rc == EXIT_FAILED
    assert f"{bad!r} is not one folder name" in capsys.readouterr().err
    assert calls == []
    with pytest.raises(skill_tree.SkillWriteRefused, match=f"^{re.escape(repr(bad))} is not one folder name$"):
        skill_tree.refuse_write(tmp_path, (bad,), check_locked=())


def test_v7_a_row_name_that_starts_with_a_dash_is_refused_before_any_argv(tmp_path, monkeypatch, capsys):
    root = _v7_tree(tmp_path, monkeypatch)
    module_set = root / "docs/governance/bmad-module-set.toml"
    module_set.write_text(module_set.read_text(encoding="utf-8").replace('name = "labs"', 'name = "-x"'), "utf-8")
    _commit_v7(root)
    calls: list[list[str]] = []
    monkeypatch.setattr("pyforge.steward.provision._run_skills_cli", _fake_cli(root, calls))
    monkeypatch.setattr("pyforge.steward.provision.skills_cli_argv", lambda *a, **k: pytest.fail("an argv was built"))

    rc = main(["provision", "--module=-x"])

    assert rc == EXIT_FAILED
    assert "provision: '-x' is not one folder name, so it names no row of docs/governance/bmad-module-set.toml" in (
        capsys.readouterr().err
    )
    assert calls == []


def _commit_v7(root: Path) -> None:
    _git_v7(root, "add", "-A")
    _git_v7(root, "commit", "-q", "-m", "the planted shape")


def test_v7_a_partial_row_runs_the_cli_for_the_missing_skills_and_links_every_wanted_one(tmp_path, monkeypatch, capsys):
    """The review of Story 165.3 (D3): the Skills CLI runs for the skills the lock does not hold, never for one it
    holds; every skill of the row gets its harness links, an installed one whose link is missing too."""
    root = _v7_tree(tmp_path, monkeypatch, installed=("mcp-builder",))
    (root / ".claude/skills/mcp-builder").unlink()
    _commit_v7(root)
    calls: list[list[str]] = []
    monkeypatch.setattr("pyforge.steward.provision._run_skills_cli", _fake_cli(root, calls))

    rc = main(["provision", "--module", "labs", "--json"])

    assert rc == EXIT_OK, capsys.readouterr().err
    steps = json.loads(capsys.readouterr().out)
    assert [call[call.index("-s") + 1 : call.index("-a")] for call in calls] == [["slides-generator"]]
    assert (steps["skills_installed"], steps["skills_already_installed"]) == (["slides-generator"], ["mcp-builder"])
    # The report names what the CLI was given: the install ids, under their own key (Story 172.2).
    assert steps["install_ids"] == list(_THREE) and "harnesses" not in steps
    for harness in (".claude/skills", ".devin/skills"):
        for skill in ("mcp-builder", "slides-generator"):
            assert os.readlink(root / harness / skill) == f"../../.agents/skills/{skill}", (harness, skill)


def test_v7_a_real_folder_in_a_harness_folder_for_an_installed_skill_refuses_before_the_cli(
    tmp_path, monkeypatch, capsys
):
    root = _v7_tree(tmp_path, monkeypatch, installed=("mcp-builder",))
    (root / ".claude/skills/mcp-builder").unlink()
    (root / ".claude/skills/mcp-builder").mkdir()
    (root / ".claude/skills/mcp-builder/SKILL.md").write_text("# a real copy\n", encoding="utf-8")
    _commit_v7(root)
    calls: list[list[str]] = []
    monkeypatch.setattr("pyforge.steward.provision._run_skills_cli", _fake_cli(root, calls))
    before = _tree_bytes(root)

    rc = main(["provision", "--module", "labs"])

    assert rc == EXIT_FAILED
    assert ".claude/skills/mcp-builder is a real folder; a harness folder holds only links" in capsys.readouterr().err
    assert calls == []
    assert _tree_bytes(root) == before


def _relock(root: Path, skill: str, **fields: str) -> None:
    lock = json.loads((root / "skills-lock.json").read_text(encoding="utf-8"))
    lock["skills"][skill].update(fields)
    (root / "skills-lock.json").write_text(json.dumps(lock), encoding="utf-8")
    _commit_v7(root)


def _git_not_found(argv):
    raise FileNotFoundError(2, "No such file or directory", "git")


# The review of Story 165.3 (D4): the guard branches of provisioning a row that no test reached, one test each.
@pytest.mark.parametrize(
    ("git", "said"),
    [
        (
            lambda argv: subprocess.CompletedProcess(argv, 128, stdout="", stderr="fatal: not a git repository"),
            "is committed: fatal: not a git repository",
        ),
        (_git_not_found, "is committed ([Errno 2] No such file or directory: 'git')"),
    ],
    ids=["git-status-fails", "git-cannot-run"],
)
def test_v7_a_tree_git_cannot_read_refuses_and_runs_nothing(tmp_path, monkeypatch, capsys, git, said):
    from pyforge.steward import provision

    root = _v7_tree(tmp_path, monkeypatch)
    calls: list[list[str]] = []
    monkeypatch.setattr("pyforge.steward.provision._run_skills_cli", _fake_cli(root, calls))
    real_run = subprocess.run
    monkeypatch.setattr(
        provision.subprocess, "run", lambda argv, **kw: git(argv) if argv[0] == "git" else real_run(argv, **kw)
    )

    rc = main(["provision", "--module", "tea"])

    assert rc == EXIT_FAILED
    assert f"cannot tell whether the tree at {root} {said}" in capsys.readouterr().err
    assert calls == []


def test_v7_a_real_folder_the_lock_holds_from_another_source_is_refused(tmp_path, monkeypatch, capsys):
    root = _v7_tree(tmp_path, monkeypatch, installed=("bmad-tea",))
    _relock(root, "bmad-tea", source="someone/else")
    calls: list[list[str]] = []
    monkeypatch.setattr("pyforge.steward.provision._run_skills_cli", _fake_cli(root, calls))

    rc = main(["provision", "--module", "tea"])

    assert rc == EXIT_FAILED
    assert (
        ".agents/skills/bmad-tea is a real folder and the lock holds it from someone/else; the Skills CLI would replace "
        "it with acme/tea/skills#v2.0.0, so nothing is run"
    ) in capsys.readouterr().err
    assert calls == []


def test_v7_a_skill_the_lock_holds_at_an_older_ref_is_installed_again_at_the_rows_ref(tmp_path, monkeypatch, capsys):
    """The row's ref moved on: the lock's entry from the row's own repo at the older ref is not the row held, and its
    real folder is not foreign, so the CLI runs for it at the row's ref."""
    root = _v7_tree(tmp_path, monkeypatch, installed=("bmad-tea",))
    _relock(root, "bmad-tea", ref="v1.0.0")
    calls: list[list[str]] = []
    monkeypatch.setattr("pyforge.steward.provision._run_skills_cli", _fake_cli(root, calls))

    rc = main(["provision", "--module", "tea"])

    assert rc == EXIT_OK, capsys.readouterr().err
    assert [call[3:6] for call in calls] == [["acme/tea/skills#v2.0.0", "-s", "bmad-tea"]]
    assert json.loads((root / "skills-lock.json").read_text(encoding="utf-8"))["skills"]["bmad-tea"]["ref"] == "v2.0.0"


@pytest.mark.parametrize("line", ["install_ids = []\n", ""], ids=["an empty list", "no key"])
def test_v7_a_module_set_that_names_no_install_id_is_refused(tmp_path, monkeypatch, capsys, line):
    """Story 172.2 (STEWRD-REQ-81): with no install ids nothing runs; the seven harness names, which the module set
    still holds, are not passed in their place."""
    root = _v7_tree(tmp_path, monkeypatch)
    module_set = root / "docs/governance/bmad-module-set.toml"
    text = module_set.read_text(encoding="utf-8")
    assert "\nharnesses = [" in text and "\ninstall_ids = [" in text
    module_set.write_text(re.sub(r"(?m)^install_ids = .*\n", line, text), encoding="utf-8")
    _commit_v7(root)
    calls: list[list[str]] = []
    monkeypatch.setattr("pyforge.steward.provision._run_skills_cli", _fake_cli(root, calls))

    rc = main(["provision", "--module", "tea"])

    assert rc == EXIT_FAILED
    assert (
        "provision: docs/governance/bmad-module-set.toml names no install id (`install_ids`)" in capsys.readouterr().err
    )
    assert calls == []


@pytest.mark.parametrize(
    ("line", "said"),
    [
        ('install_ids = ["claude-code", 5]\n', "`install_ids` holds 5, which is no id"),
        ('install_ids = ["claude-code", ""]\n', "`install_ids` holds '', which is no id"),
        ('install_ids = ["--global", "devin", "universal"]\n', "`install_ids` holds '--global', which is no id"),
        ('install_ids = [" "]\n', "`install_ids` holds ' ', which is no id"),
        ("install_ids = ['*']\n", "`install_ids` holds '*', which is no id"),
        ('install_ids = ["claude-code", " --global"]\n', "`install_ids` holds ' --global', which is no id"),
    ],
    ids=["a number", "an empty id", "a leading dash", "a blank id", "a star", "a dash after a space"],
)
def test_v7_an_install_id_that_is_no_id_is_refused_and_no_partial_list_is_passed(
    tmp_path, monkeypatch, capsys, line, said
):
    """Story 172.2's reviews: an entry of ``install_ids`` that is no id (``skill_tree.is_install_id``) was dropped and
    the rest passed on, or passed to the CLI as it stood; it is named now, and nothing runs."""
    root = _v7_tree(tmp_path, monkeypatch)
    module_set = root / "docs/governance/bmad-module-set.toml"
    text = module_set.read_text(encoding="utf-8")
    module_set.write_text(re.sub(r"(?m)^install_ids = .*\n", line, text), encoding="utf-8")
    _commit_v7(root)
    calls: list[list[str]] = []
    monkeypatch.setattr("pyforge.steward.provision._run_skills_cli", _fake_cli(root, calls))

    rc = main(["provision", "--module", "tea"])

    assert rc == EXIT_FAILED
    assert f"docs/governance/bmad-module-set.toml: {said}" in capsys.readouterr().err
    assert calls == []


def test_v7_an_install_id_that_is_no_id_does_not_stop_what_only_reads_the_module_set(tmp_path, monkeypatch, capsys):
    """Story 172.2's third review: the refusal belongs to what installs. A reader that lists or reports names no
    agent, so an entry that is no id leaves it as it was: the record is read, the list prints, the hint for a module
    stands, and the command steward prints names no agent."""
    from pyforge.steward import provision

    root = _v7_tree(tmp_path, monkeypatch)
    module_set = root / "docs/governance/bmad-module-set.toml"
    text = module_set.read_text(encoding="utf-8")
    module_set.write_text(
        re.sub(r"(?m)^install_ids = .*\n", 'install_ids = ["claude-code", 5]\n', text), encoding="utf-8"
    )

    record = provision.read_install_record(cwd=root)
    assert record is not None and record.install_ids == () and record.bad_install_ids == ("5",)
    assert provision.module_provision_hint("tea", cwd=root) == "steward provision --module tea"
    assert provision.skills_cli_command("/some/catalog", cwd=root) == (
        f"pixi run -e pyforge-guild node {_CLI} add /some/catalog -y"
    )
    assert main(["provision", "--list-modules"]) == EXIT_OK, capsys.readouterr().err


def test_v7_a_provisioned_row_with_a_real_harness_folder_refuses_before_any_link(tmp_path, monkeypatch, capsys):
    root = _v7_tree(tmp_path, monkeypatch, installed=("mcp-builder", "slides-generator"))
    (root / ".claude/skills/mcp-builder").unlink()
    (root / ".claude/skills/slides-generator").unlink()
    (root / ".claude/skills/slides-generator").mkdir()
    calls: list[list[str]] = []
    monkeypatch.setattr("pyforge.steward.provision._run_skills_cli", _fake_cli(root, calls))
    before = _tree_bytes(root)

    rc = main(["provision", "--module", "labs"])

    assert rc == EXIT_FAILED
    assert ".claude/skills/slides-generator is a real folder" in capsys.readouterr().err
    assert calls == []
    assert _tree_bytes(root) == before


def test_v7_the_locked_name_refusal_names_each_owner_in_its_own_words(tmp_path):
    """The review of Story 165.3 (D7): the owner lines of the locked-name refusal, pinned. The first row that names a
    skill owns it; a name only the lock holds is named as such; a name neither holds gets no line."""
    from pyforge.steward import skill_tree

    (tmp_path / "docs/governance").mkdir(parents=True)
    (tmp_path / "docs/governance/bmad-module-set.toml").write_text(
        'schema = 1\n\n[[source]]\nname = "first"\nskills = ["dup", "solo"]\n\n[[source]]\nname = "second"\n'
        'skills = ["dup"]\n',
        encoding="utf-8",
    )
    (tmp_path / "skills-lock.json").write_text(
        json.dumps({"version": 2, "skills": {"dup": {}, "lock-only": {}}}), encoding="utf-8"
    )

    assert skill_tree._owners(tmp_path, ("solo", "lock-only", "dup", "nobody")) == [
        "dup is held by skills-lock.json and the row 'first' of docs/governance/bmad-module-set.toml: install it with "
        "`steward provision --module first`, which runs the Skills CLI for that row",
        "lock-only is held by skills-lock.json, and no row of docs/governance/bmad-module-set.toml names it: add its "
        "row, then run `steward provision --module <row>`",
        "solo is held by the row 'first' of docs/governance/bmad-module-set.toml: install it with "
        "`steward provision --module first`, which runs the Skills CLI for that row",
    ]


def test_v7_the_locked_name_refusal_ends_on_its_finding_when_no_owner_line_follows(tmp_path, monkeypatch):
    from pyforge.steward import skill_tree

    finding = "skill-lock-check: [estate] odd: is a name a locked module owns"
    monkeypatch.setattr(skill_tree, "locked_name_findings", lambda repo, names: [finding])

    with pytest.raises(skill_tree.SkillWriteRefused) as refused:
        skill_tree.refuse_write(tmp_path, ("odd",))

    assert str(refused.value) == (
        "a locked module owns the name, so the Skills CLI writes it and steward does not: " + finding
    )


def test_v7_tea_answer_is_held_with_every_other_line_kept(tmp_path):
    """TEA's `test_artifacts` answer follows Story 164.3: provisioning the tea row holds it in `[modules.tea]` by a
    targeted line edit; a key already at the answer writes nothing."""
    from pyforge.steward.provision import _hold_module_key, tea_test_artifacts_answer

    config = tmp_path / "_bmad/custom/config.toml"
    config.parent.mkdir(parents=True)
    text = (
        '# the pin layer\n[modules.tea]\nci_platform = "auto"\ntest_artifacts = "{output_folder}/planning-artifacts"\n'
        'risk_threshold = "p1"\n\n# the labs section\n[modules.labs]\nskills = ["mcp-builder"]\n'
    )
    config.write_text(text, encoding="utf-8")

    assert tea_test_artifacts_answer() == "{project-root}/_bmad-output/program-pyforge"
    assert _hold_module_key("tea", "test_artifacts", tea_test_artifacts_answer(), cwd=tmp_path) is True
    assert config.read_text(encoding="utf-8") == text.replace(
        "{output_folder}/planning-artifacts", "{project-root}/_bmad-output/program-pyforge"
    )
    held = config.read_bytes()
    assert _hold_module_key("tea", "test_artifacts", tea_test_artifacts_answer(), cwd=tmp_path) is False
    assert config.read_bytes() == held

    config.write_text('[modules.tea]\nci_platform = "auto"\n\n# next\n[modules.labs]\n', encoding="utf-8")
    _hold_module_key("tea", "test_artifacts", "X", cwd=tmp_path)
    assert config.read_text(encoding="utf-8") == (
        '[modules.tea]\nci_platform = "auto"\ntest_artifacts = "X"\n\n# next\n[modules.labs]\n'
    )

    config.unlink()
    _hold_module_key("tea", "test_artifacts", "X", cwd=tmp_path)
    assert config.read_text(encoding="utf-8") == '[modules.tea]\ntest_artifacts = "X"\n'


# The review of Story 165.3 (D2): each shape a hand-kept config can take. Where the line edit can hold the key it does,
# keeping every other byte and the file's line ends; where it cannot, it refuses, writes nothing, and names the file and
# what to write by hand. The edit is read back with `tomllib` either way.
@pytest.mark.parametrize(
    ("text", "held"),
    [
        ('[modules.tea]\nci_platform = "auto"', '[modules.tea]\nci_platform = "auto"\ntest_artifacts = "X"'),
        (
            '[modules.tea] # the tea table\nci_platform = "auto"\n',
            '[modules.tea] # the tea table\nci_platform = "auto"\ntest_artifacts = "X"\n',
        ),
        ('[ modules.tea ]\nci_platform = "auto"\n', '[ modules.tea ]\nci_platform = "auto"\ntest_artifacts = "X"\n'),
        (
            '[modules.tea]\nlist = [\n  "a",\n  "b",\n]\n\n[modules.labs]\nskills = ["x"]\n',
            '[modules.tea]\nlist = [\n  "a",\n  "b",\n]\ntest_artifacts = "X"\n\n[modules.labs]\nskills = ["x"]\n',
        ),
        ('[modules.tea]\n"test_artifacts" = "old"\nci = 1\n', '[modules.tea]\ntest_artifacts = "X"\nci = 1\n'),
        ('[modules."tea"]\nci = 1\n', '[modules."tea"]\nci = 1\ntest_artifacts = "X"\n'),
        (
            '[modules.tea]\r\nci_platform = "auto"\r\n\r\n[modules.labs]\r\nskills = ["x"]\r\n',
            '[modules.tea]\r\nci_platform = "auto"\r\ntest_artifacts = "X"\r\n\r\n[modules.labs]\r\nskills = ["x"]\r\n',
        ),
        ('[modules.tea]\r\ntest_artifacts = "old"\r\n', '[modules.tea]\r\ntest_artifacts = "X"\r\n'),
        (
            '[modules.bmm]\r\nlevel = "x"\r\n',
            '[modules.bmm]\r\nlevel = "x"\r\n\r\n[modules.tea]\r\ntest_artifacts = "X"\r\n',
        ),
    ],
    ids=[
        "no-final-newline",
        "header-trailing-comment",
        "header-spaces",
        "multi-line-array-last",
        "quoted-key",
        "quoted-header",
        "crlf",
        "crlf-replace",
        "crlf-no-table",
    ],
)
def test_v7_tea_answer_holds_on_each_shape_the_line_edit_can_keep(tmp_path, text, held):
    import tomllib

    from pyforge.steward.provision import _hold_module_key

    config = tmp_path / "_bmad/custom/config.toml"
    config.parent.mkdir(parents=True)
    config.write_bytes(text.encode("utf-8"))

    assert _hold_module_key("tea", "test_artifacts", "X", cwd=tmp_path) is True

    assert config.read_bytes().decode("utf-8") == held
    assert tomllib.loads(held)["modules"]["tea"]["test_artifacts"] == "X"


@pytest.mark.parametrize(
    "text",
    ['[modules]\ntea = "x"\n', "modules = 3\n"],
    ids=["tea-is-a-string", "modules-is-a-number"],
)
def test_v7_tea_answer_refuses_where_modules_tea_is_not_a_table(tmp_path, text):
    """DW-steward-165-3-13: a `[modules.tea]` that is no table is refused and named, and the file is left as it is."""
    from pyforge.steward.provision import _hold_module_key

    config = tmp_path / "_bmad/custom/config.toml"
    config.parent.mkdir(parents=True)
    config.write_bytes(text.encode("utf-8"))

    with pytest.raises(RuntimeError) as refused:
        _hold_module_key("tea", "test_artifacts", "X", cwd=tmp_path)

    assert config.read_bytes() == text.encode("utf-8")
    assert str(refused.value).startswith("_bmad/custom/config.toml was left as it is: modules.tea is not a table; ")


def test_v7_provisioning_a_row_with_no_module_set_names_the_missing_file(tmp_path):
    """DW-steward-165-3-13: with neither a module set nor a lock there is no record, and the refusal says so."""
    from pyforge.steward.provision import provision_row

    with pytest.raises(FileNotFoundError, match="docs/governance/bmad-module-set.toml is missing, so no row can be"):
        provision_row("tea", cwd=tmp_path)


@pytest.mark.parametrize(
    "text",
    [
        '[modules]\ntea = { ci_platform = "auto" }\n',
        'modules = { tea = { ci_platform = "auto" } }\n',
        '[modules]\ntea.ci_platform = "auto"\n',
        'modules.tea.ci_platform = "auto"\n',
        '[modules.tea]\ntest_artifacts = """\nold\n"""\nci = 1\n',
        'note = """\n[modules.tea]\n"""\n\n[modules.tea]\nci = 1\n',
    ],
    ids=["inline-table", "inline-table-at-root", "dotted-key", "dotted-key-at-root", "multi-line-value", "in-a-string"],
)
def test_v7_tea_answer_refuses_where_the_line_edit_cannot_keep_the_file(tmp_path, text):
    from pyforge.steward.provision import _hold_module_key

    config = tmp_path / "_bmad/custom/config.toml"
    config.parent.mkdir(parents=True)
    config.write_bytes(text.encode("utf-8"))

    with pytest.raises(RuntimeError) as refused:
        _hold_module_key("tea", "test_artifacts", "X", cwd=tmp_path)

    assert config.read_bytes() == text.encode("utf-8")
    assert str(refused.value).startswith("_bmad/custom/config.toml was left as it is: "), refused.value
    assert str(refused.value).endswith(
        '; write test_artifacts = "X" under [modules.tea] in _bmad/custom/config.toml by hand, then run the command '
        "again"
    )


def test_v7_a_tea_config_the_line_edit_cannot_keep_refuses_before_the_cli_runs(tmp_path, monkeypatch, capsys):
    root = _v7_tree(tmp_path, monkeypatch)
    (root / "_bmad/custom").mkdir(parents=True)
    (root / "_bmad/custom/config.toml").write_text('[modules]\ntea = { ci_platform = "auto" }\n', encoding="utf-8")
    _git_v7(root, "add", "-A")
    _git_v7(root, "commit", "-q", "-m", "an inline tea table")
    calls: list[list[str]] = []
    monkeypatch.setattr("pyforge.steward.provision._run_skills_cli", _fake_cli(root, calls))
    before = _tree_bytes(root)

    rc = main(["provision", "--module", "tea"])

    assert rc == EXIT_FAILED
    assert "_bmad/custom/config.toml was left as it is: " in capsys.readouterr().err
    assert calls == []
    assert _tree_bytes(root) == before


@pytest.mark.parametrize(
    ("old", "new", "said"),
    [('repo = "acme/tea"', 'repo = "-acme/tea"', "the source '-acme/tea/skills#v2.0.0'")],
    ids=["repository"],
)
def test_v7_a_repository_that_starts_with_a_dash_refuses_before_the_cli_runs(
    tmp_path, monkeypatch, capsys, old, new, said
):
    """DW-steward-165-3-9: the Skills CLI reads a token that starts with a dash as an option, not as what the row names."""
    root = _v7_tree(tmp_path, monkeypatch)
    module_set = root / "docs/governance/bmad-module-set.toml"
    text = module_set.read_text(encoding="utf-8")
    assert old in text
    module_set.write_text(text.replace(old, new), encoding="utf-8")
    _git_v7(root, "add", "-A")
    _git_v7(root, "commit", "-q", "-m", "a dashed token in the module set")
    calls: list[list[str]] = []
    monkeypatch.setattr("pyforge.steward.provision._run_skills_cli", _fake_cli(root, calls))
    before = _tree_bytes(root)

    rc = main(["provision", "--module", "tea"])

    assert rc == EXIT_FAILED
    error = capsys.readouterr().err
    assert said in error and "starts with a dash" in error and "docs/governance/bmad-module-set.toml:" in error
    assert calls == []
    assert _tree_bytes(root) == before


@pytest.mark.parametrize("key", ["source", "harnesses", "install_ids"])
def test_v7_a_module_set_key_that_is_not_an_array_is_named_not_a_type_error(tmp_path, monkeypatch, capsys, key):
    """DW-steward-165-3-11: `source = 5` raised `TypeError` ("'int' object is not iterable") out of the record reader."""
    from pyforge.steward import provision

    root = _v7_tree(tmp_path, monkeypatch)
    module_set = root / "docs/governance/bmad-module-set.toml"
    module_set.write_text(f"{key} = 5\n", encoding="utf-8")
    message = f"docs/governance/bmad-module-set.toml: `{key}` is not an array (it is an integer)"

    with pytest.raises(RuntimeError) as refused:
        provision.read_install_record(cwd=root)
    assert str(refused.value) == message
    assert provision.module_provision_hint("tea", cwd=root) is None
    assert main(["provision", "--module", "tea"]) == EXIT_FAILED
    assert message in capsys.readouterr().err


def _plant_unreadable_tea_config(root: Path, kind: str) -> None:
    config = root / "_bmad/custom/config.toml"
    if kind == "not-utf8":
        config.parent.mkdir(parents=True)
        config.write_bytes(b'[modules.tea]\nci_platform = "caf\xe9"\n')
    else:  # a folder where the file belongs: it has to hold a file for git to commit it
        (config / "keep").mkdir(parents=True)
        (config / "keep/note.txt").write_text("not the config\n", encoding="utf-8")


@pytest.mark.parametrize(
    ("kind", "said"),
    [
        ("not-utf8", "_bmad/custom/config.toml is not valid UTF-8"),
        ("a-folder", "_bmad/custom/config.toml is not a file"),
    ],
    ids=["not-utf8", "a-folder"],
)
def test_v7_a_tea_config_that_cannot_be_read_is_named_and_refuses_before_the_cli_runs(
    tmp_path, monkeypatch, capsys, kind, said
):
    """DW-steward-165-3-8: the pre-check passed a config that is a folder and named no file for one that is not UTF-8."""
    root = _v7_tree(tmp_path, monkeypatch)
    _plant_unreadable_tea_config(root, kind)
    _git_v7(root, "add", "-A")
    _git_v7(root, "commit", "-q", "-m", "an unreadable tea config")
    calls: list[list[str]] = []
    monkeypatch.setattr("pyforge.steward.provision._run_skills_cli", _fake_cli(root, calls))
    before = _tree_bytes(root)

    rc = main(["provision", "--module", "tea"])

    assert rc == EXIT_FAILED
    assert said in capsys.readouterr().err
    assert calls == []
    assert _tree_bytes(root) == before


# Story 165.3: a test fails when a hint or a remedy steward prints on a v7 tree names a 6.x command: the 6.x
# installer's custom-source and custom-content flags, its manifest, the Tier-3 sprint-status feed and the `cp` of the
# ledger, a 6.x module's conda `*-install` entry point, BMB's merge script, or an `npx` form of the installer or the
# Skills CLI (the route is the copy the locked bmad-method carries), or the 6.x installer's update action (the review of
# Story 165.3, D10).
_SIX_X_COMMAND = re.compile(
    r"--custom-(?:source|content)|_config/manifest|sprint-status|\bcp\b[^`]*ledger|\bbmad-[a-z-]+-install\b"
    r"|merge-config\.py|\bnpx (?:bmad-method|skills)\b|\bbmad-method install\b[^`\n]*--action\b"
)


def test_the_6x_command_pattern_fires_on_each_6x_form():
    planted = (
        "bmad-method install --custom-source /some/catalog",
        "cp planning-artifacts/sprint-status-ledger.yaml implementation-artifacts/sprint-status.yaml",
        "bmad-tea-install .claude/skills",
        "read _bmad/_config/manifest.yaml",
        "npx skills add bmad-labs/skills",
        "uv run merge-config.py --module-yaml x",
        "bmad-method install --action update -y --directory /repo",
        "run `bmad-method install --directory /repo --action update`",
    )
    for text in planted:
        assert _SIX_X_COMMAND.search(text), text
    assert not _SIX_X_COMMAND.search("pixi run -e pyforge-guild node .pixi/envs/x/cli.mjs add /some/catalog -y")


def test_no_hint_or_remedy_steward_prints_on_a_v7_tree_names_a_6x_command(tmp_path, monkeypatch):
    import types

    from pyforge.steward import catalog, provision, session, skill_tree

    (tmp_path / "repo").mkdir()
    root = _v7_tree(tmp_path / "repo", monkeypatch)
    monkeypatch.setattr("pyforge.steward.provision._run_skills_cli", _fake_cli(root, [], write=False))
    texts: list[str] = [provision.skills_cli_command("/some/catalog", cwd=root)]
    for argv in (["--module", "bmb"], ["--module", "tea"], ["--plugin", "labs", "--skill", "nope"]):
        result = ProvisionDuty().run(
            _full_namespace(**{"module": None, "plugin": None, "skill": None, **_argv_namespace(argv)})
        )
        texts.append(result.summary)
    (root / _CLI).unlink()
    monkeypatch.delenv("CONDA_PREFIX", raising=False)
    texts.append(ProvisionDuty().run(_full_namespace(module="tea", plugin=None, skill=None)).summary)
    texts.extend(skill_tree._owners(root, ("mcp-builder", "unlocked")))
    monkeypatch.setattr(
        "pyforge.steward.upgrade._run_bmad_drift_task",
        lambda repo, runner=None: types.SimpleNamespace(ok=False, detail="d"),
    )
    texts.append(str(session._bmad_method_finding(root).remedy))
    texts.append(str(session._ticket_store_finding(root=root, project="pyforge-steward").remedy))
    texts.append(str(session._ticket_store_finding(root=root, project="not-a-station").remedy))
    catalog_dir = tmp_path / "catalog"
    texts.append(catalog._installer_note(catalog_dir, root))
    (catalog_dir / catalog.SNAPSHOT_RELATIVE / catalog.CLAUDE_MANIFEST_RELATIVE).parent.mkdir(parents=True)
    (catalog_dir / catalog.SNAPSHOT_RELATIVE / catalog.CLAUDE_MANIFEST_RELATIVE).write_text("{}", encoding="utf-8")
    texts.append(catalog._installer_note(catalog_dir, root))
    texts.append(catalog._snapshot_readme(root))
    from pyforge.steward import cli

    texts.append(cli._HELP["session"])  # the review of Story 165.3 (D9): what the session check reads, in its help
    # The review of Story 165.3 (D10): `steward catalog list` prints each wielded module's install hint; on a v7 tree
    # a hint is a command that works there (a row of the module set) or there is none.
    hints = [row.install_hint for row in catalog.WieldedSuiteSource().listings(types.SimpleNamespace(repo_root=root))]
    texts.extend(hint for hint in hints if hint)
    rows = {"labs", "tea", "utility"}
    assert {m for hint in hints if hint for m in re.findall(r"steward provision --module (\S+)", hint)} <= rows, hints

    named = {text: _SIX_X_COMMAND.findall(text) for text in texts if _SIX_X_COMMAND.search(text)}
    assert named == {}
    assert all(texts), texts


def _argv_namespace(argv: list[str]) -> dict[str, object]:
    pairs = dict(zip(argv[::2], argv[1::2], strict=True))
    return {key.lstrip("-"): value for key, value in pairs.items()}
