"""The command tree walker (steward Story 22.3, UNIFY-CAP-5).

Each fixture CLI is a module written to ``tmp_path`` and walked through :func:`walk_script` in a fresh child, as a
station's console script is; the click branch is read from stand-in objects, since ``pyforge-core`` carries no click.
"""

from __future__ import annotations

import argparse
import contextlib
import importlib
import os
import sys
import textwrap
from pathlib import Path

import pytest

from pyforge.core import cli_tree
from pyforge.core.cli_tree import VERB_TABLE_HOOK, CliTreeError, Command, walk_script
from pyforge.core.process import ProcessError, ProcessResult

_ARGPARSE_CLI = """
import argparse
import contextlib
import importlib


def main(argv=None):
    parser = argparse.ArgumentParser(prog="fixture", description="A fixture station.\\n\\nMore text.")
    parser.add_argument("--version", action="store_true")
    sub = parser.add_subparsers(dest="cmd")
    status = sub.add_parser("status", help="Show the state.", aliases=["st"])
    status.add_argument("--json", action="store_true")
    status.add_argument("--format", choices=["text", "json"])
    keys = sub.add_parser("keys", help="Manage keys.")
    verbs = keys.add_subparsers(dest="verb")
    verbs.add_parser("list", help="List the keys.")
    verbs.add_parser("rotate-all", help="Rotate every key.")
    sub.add_parser("secret", help=argparse.SUPPRESS)
    parser.parse_args(argv)
    raise SystemExit("ran past --help")
"""

_TABLE_FRONT = f"""
{VERB_TABLE_HOOK} = {{"run": "Run a pipeline.", "ipython": "Open a shell."}}


def main(*args, **kwargs):
    raise SystemExit("a front with a table is never called")
"""


def _module(tmp_path: Path, name: str, source: str) -> dict[str, str]:
    (tmp_path / f"{name}.py").write_text(textwrap.dedent(source), encoding="utf-8")
    return {**os.environ, "PYTHONPATH": os.pathsep.join([str(tmp_path), os.environ.get("PYTHONPATH", "")])}


def test_an_argparse_cli_is_walked_to_every_command_with_its_help_and_options(tmp_path: Path) -> None:
    env = _module(tmp_path, "fixture_cli", _ARGPARSE_CLI)

    tree = walk_script("fixture_cli:main", env=env, cwd=tmp_path)

    assert tree.help == "A fixture station."
    assert tree.options == ("--version",)
    assert [c.path for c in tree.walk()] == [
        (),
        ("status",),
        ("keys",),
        ("keys", "list"),
        ("keys", "rotate-all"),
    ]
    status, keys = tree.children
    assert (status.help, status.options) == ("Show the state.", ("--format", "--json"))
    assert keys.help == "Manage keys."
    assert [leaf.path for leaf in tree.leaves()] == [("status",), ("keys", "list"), ("keys", "rotate-all")]
    assert tree.children[1].children[1].help == "Rotate every key."


def test_a_front_that_names_its_commands_in_the_hook_is_read_from_its_table(tmp_path: Path) -> None:
    env = _module(tmp_path, "fixture_front", _TABLE_FRONT)

    tree = walk_script("fixture_front:main", env=env, cwd=tmp_path)

    assert [(c.path, c.help) for c in tree.children] == [(("run",), "Run a pipeline."), (("ipython",), "Open a shell.")]


def test_a_console_script_name_resolves_through_its_entry_point(tmp_path: Path) -> None:
    with pytest.raises(CliTreeError, match="no console script named 'no-such-script'"):
        walk_script("no-such-script", cwd=tmp_path)


def test_a_cli_whose_help_reaches_no_parser_is_refused_naming_it(tmp_path: Path) -> None:
    env = _module(tmp_path, "fixture_mute", "def main():\n    print('hello')\n")

    with pytest.raises(CliTreeError, match="fixture_mute:main: --help reached no parser"):
        walk_script("fixture_mute:main", env=env, cwd=tmp_path)


def test_a_target_that_does_not_import_is_refused(tmp_path: Path) -> None:
    with pytest.raises(CliTreeError, match="cannot load 'no_such_module:main'"):
        walk_script("no_such_module:main", cwd=tmp_path)


class _Process:
    def __init__(self, result: ProcessResult | None = None, error: ProcessError | None = None) -> None:
        self.result, self.error, self.argv = result, error, None

    def run(self, argv, *, cwd, timeout_s=None, env=None):
        self.argv = argv
        if self.error:
            raise self.error
        return self.result


def test_the_walk_runs_in_a_child_of_this_interpreter_and_reads_its_last_line(tmp_path: Path) -> None:
    tree = {"path": [], "help": "h", "options": [], "children": [{"path": ["a"], "help": "x"}]}
    process = _Process(ProcessResult(0, f'noise\n{{"target": "t", "tree": {__import__("json").dumps(tree)}}}\n', ""))

    got = walk_script("t", cwd=tmp_path, process=process, python="/py")

    assert process.argv == ["/py", "-m", "pyforge.core.cli_tree", "t"]
    assert got == Command((), "h", (), (Command(("a",), "x"),))


def test_a_child_that_fails_or_cannot_start_is_refused_naming_the_target(tmp_path: Path) -> None:
    with pytest.raises(CliTreeError, match="t: the walker exited 2: boom"):
        walk_script("t", cwd=tmp_path, process=_Process(ProcessResult(2, "", "boom\n")))
    with pytest.raises(CliTreeError, match="t: no such file"):
        walk_script("t", cwd=tmp_path, process=_Process(error=ProcessError("no such file")))


class _Param:
    def __init__(self, *opts: str) -> None:
        self.opts = list(opts)


class _ClickCommand:
    def __init__(self, help: str, params=(), commands=None, hidden=False) -> None:
        self.help, self.short_help, self.params, self.hidden = help, None, list(params), hidden
        if commands is not None:
            self.commands = commands


def test_a_click_tree_is_read_from_its_command_objects() -> None:
    root = _ClickCommand(
        "Scribe.\n\nLong text.",
        [_Param("--version")],
        {
            "recall": _ClickCommand("Recall a record.", [_Param("--mode", "-m"), _Param("--json")]),
            "memory": _ClickCommand("Memory.", commands={"lint": _ClickCommand("Lint it.")}),
            "debug": _ClickCommand("Hidden.", hidden=True),
        },
    )

    tree = cli_tree._walk_click(root, ())

    assert tree.help == "Scribe."
    assert [(c.path, c.help, c.options) for c in tree.walk()] == [
        ((), "Scribe.", ("--version",)),
        (("memory",), "Memory.", ()),
        (("memory", "lint"), "Lint it.", ()),
        (("recall",), "Recall a record.", ("--json", "--mode")),
    ]


def test_a_tree_survives_its_json_form() -> None:
    tree = Command((), "root", ("--x",), (Command(("a",), "A", ("--json",)), Command(("b",), "B")))

    assert Command.from_json(tree.to_json()) == tree


def test_the_child_entry_prints_the_tree_and_refuses_a_bad_call(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    _module(tmp_path, "fixture_front2", _TABLE_FRONT)
    monkeypatch.syspath_prepend(str(tmp_path))

    assert cli_tree.main(["fixture_front2:main"]) == 0
    assert '"run"' in capsys.readouterr().out
    assert cli_tree.main([]) == 2
    assert "usage: python -m pyforge.core.cli_tree <console-script | module:function>" in capsys.readouterr().err
    assert cli_tree.main(["no_such_module:main"]) == 2
    assert "cannot load" in capsys.readouterr().err


def test_the_walk_in_this_process_reads_the_same_tree_and_refuses_a_tree_too_deep(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr(argparse._HelpAction, "__call__", argparse._HelpAction.__call__)
    for name in cli_tree._CLICK_CORES:
        with contextlib.suppress(ImportError):
            core = importlib.import_module(name)
            monkeypatch.setattr(core.Context, "get_help", core.Context.get_help)
    _module(tmp_path, "fixture_inproc", _ARGPARSE_CLI)
    _module(tmp_path, "fixture_inproc_mute", "def main():\n    print('hello')\n")
    monkeypatch.syspath_prepend(str(tmp_path))

    argv_before = list(sys.argv)
    func, prog = cli_tree._load("fixture_inproc:main")
    tree = cli_tree.walk_entry(func, prog)
    assert [c.path for c in tree.leaves()] == [("status",), ("keys", "list"), ("keys", "rotate-all")]
    assert sys.argv == argv_before
    assert cli_tree.main(["fixture_inproc:main"]) == 0
    assert '"rotate-all"' in capsys.readouterr().out
    assert cli_tree.main(["fixture_inproc_mute:main"]) == 2
    assert "--help reached no parser" in capsys.readouterr().err

    monkeypatch.setattr(cli_tree, "MAX_DEPTH", 1)
    with pytest.raises(CliTreeError, match="deeper than 1 levels at keys list"):
        cli_tree.walk_entry(func, prog)
