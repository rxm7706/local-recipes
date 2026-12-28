"""Walk a console script's command tree in a child process (steward Story 22.3, UNIFY-CAP-5).

:func:`walk_script` never imports a station here: it runs ``python -m pyforge.core.cli_tree <target>`` in a fresh
child, which loads the entry point, intercepts the help action at each level (argparse and click alike, so the
command never runs) and prints one JSON tree. A front that prints a fixed listing instead of parsing its arguments
names its commands in a mapping bound to :data:`VERB_TABLE_HOOK` on its entry point's module, and is read from it.
"""

from __future__ import annotations

import argparse
import contextlib
import importlib
import inspect
import io
import json
import sys
from collections.abc import Callable, Iterator, Mapping, Sequence
from dataclasses import dataclass, replace
from importlib.metadata import entry_points
from pathlib import Path
from typing import Any

from pyforge.core.errors import PyforgeError
from pyforge.core.process import PosixProcess, ProcessError

#: The module attribute, a mapping of command to help line, by which a fixed-listing front names its commands.
VERB_TABLE_HOOK = "PYFORGE_CLI_VERBS"

#: Levels below the station past which a tree is refused rather than walked further.
MAX_DEPTH = 6

_USAGE = "usage: python -m pyforge.core.cli_tree <console-script | module:function>"

# click's own core, and the copy typer 0.30 and later vendor; each has its own Context.
_CLICK_CORES = ("click.core", "typer._click.core")


class CliTreeError(PyforgeError, RuntimeError):
    """A console script's command tree could not be walked; the message names the target."""


@dataclass(frozen=True)
class Command:
    """One command of a walked tree: its path below the station, help line, long options and subcommands."""

    path: tuple[str, ...]
    help: str = ""
    options: tuple[str, ...] = ()
    children: tuple[Command, ...] = ()

    def walk(self) -> Iterator[Command]:
        """This command, then every command below it, depth first in the CLI's own order."""
        yield self
        for child in self.children:
            yield from child.walk()

    def leaves(self) -> list[Command]:
        """The commands below this one that have no subcommand."""
        return [c for c in self.walk() if not c.children]

    def to_json(self) -> dict[str, Any]:
        return {
            "path": list(self.path),
            "help": self.help,
            "options": list(self.options),
            "children": [c.to_json() for c in self.children],
        }

    @classmethod
    def from_json(cls, data: Mapping[str, Any]) -> Command:
        return cls(
            tuple(data["path"]),
            data.get("help", ""),
            tuple(data.get("options", ())),
            tuple(cls.from_json(c) for c in data.get("children", ())),
        )


def walk_script(
    target: str,
    *,
    cwd: Path | None = None,
    env: Mapping[str, str] | None = None,
    python: str | None = None,
    process: Any = None,
    timeout_s: float = 120.0,
) -> Command:
    """Walk ``target``, a console script's name or a ``module:function``, in a child of ``python``."""
    argv = [python or sys.executable, "-m", "pyforge.core.cli_tree", target]
    runner = process or PosixProcess()
    try:
        result = runner.run(argv, cwd=cwd or Path.cwd(), timeout_s=timeout_s, env=env)
    except ProcessError as exc:
        raise CliTreeError(f"{target}: {exc}") from exc
    if result.returncode != 0:
        raise CliTreeError(f"{target}: the walker exited {result.returncode}: {result.stderr.strip()[-500:]}")
    lines = [line for line in result.stdout.splitlines() if line.strip()]
    try:
        return Command.from_json(json.loads(lines[-1])["tree"])
    except (IndexError, KeyError, TypeError, ValueError) as exc:
        raise CliTreeError(f"{target}: the walker printed no tree ({exc})") from exc


class _Captured(BaseException):
    def __init__(self, obj: object) -> None:
        self.obj = obj


def _first_line(text: str | None) -> str:
    stripped = (text or "").strip()
    return stripped.splitlines()[0].strip() if stripped else ""


def _load(target: str) -> tuple[Callable[..., Any], str]:
    if ":" in target:
        module_name, _, attr = target.partition(":")
        prog = module_name.rsplit(".", 1)[-1]
    else:
        found = [e for e in entry_points(group="console_scripts") if e.name == target]
        if not found:
            raise CliTreeError(f"no console script named {target!r} in this environment")
        module_name, _, attr = found[0].value.partition(":")
        prog = target
    try:
        obj: Any = importlib.import_module(module_name.strip())
        for part in attr.strip().split("."):
            obj = getattr(obj, part)
    except Exception as exc:  # noqa: BLE001 -- any import-time failure is the target's, named
        raise CliTreeError(f"cannot load {target!r}: {type(exc).__name__}: {exc}") from exc
    return obj, prog


def _intercept_help() -> None:
    def argparse_help(self: Any, parser: Any, namespace: Any, values: Any, option_string: Any = None) -> None:
        raise _Captured(parser)

    argparse._HelpAction.__call__ = argparse_help  # type: ignore[method-assign]

    def click_help(self: Any) -> str:
        raise _Captured(self.command)

    for name in _CLICK_CORES:
        try:
            core = importlib.import_module(name)
        except ImportError:
            continue
        core.Context.get_help = click_help


def _invoke(func: Callable[..., Any], prog: str, argv: Sequence[str]) -> object:
    try:
        takes_args = bool(inspect.signature(func).parameters)
    except TypeError, ValueError:
        takes_args = False
    saved_argv, sys.argv = sys.argv, [prog, *argv]
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        try:
            func(list(argv)) if takes_args else func()
        except _Captured as got:
            return got.obj
        except BaseException as exc:  # noqa: BLE001 -- SystemExit included: a CLI that exits never reached help
            return exc
        finally:
            sys.argv = saved_argv
    return None


def _walk_argparse(func: Callable[..., Any], prog: str, label: str, path: tuple[str, ...]) -> Command:
    got = _invoke(func, prog, [*path, "--help"])
    if not isinstance(got, argparse.ArgumentParser):
        where = " ".join((label, *path))
        raise CliTreeError(f"{where}: --help reached no parser ({got!r:.200})")
    children: list[Command] = []
    for action in got._actions:
        if not isinstance(action, argparse._SubParsersAction):
            continue
        helps = {c.dest: c.help or "" for c in action._choices_actions}
        seen: set[int] = set()
        for name, sub in action.choices.items():
            if id(sub) in seen or helps.get(name) == argparse.SUPPRESS:
                continue
            seen.add(id(sub))
            if len(path) >= MAX_DEPTH:
                raise CliTreeError(f"{label}: deeper than {MAX_DEPTH} levels at {' '.join((*path, name))}")
            child = _walk_argparse(func, prog, label, (*path, name))
            children.append(replace(child, help=helps.get(name) or child.help))
    return Command(path, _first_line(got.description), _long_options(got), tuple(children))


def _long_options(parser: argparse.ArgumentParser) -> tuple[str, ...]:
    return tuple(sorted(o for a in parser._actions for o in a.option_strings if o.startswith("--") and o != "--help"))


def _walk_click(cmd: Any, path: tuple[str, ...]) -> Command:
    children = tuple(
        replace(_walk_click(sub, (*path, name)), help=_first_line(sub.short_help or sub.help))
        for name, sub in sorted(getattr(cmd, "commands", {}).items())
        if not getattr(sub, "hidden", False)
    )
    options = sorted(o for p in cmd.params for o in getattr(p, "opts", ()) if o.startswith("--") and o != "--help")
    return Command(path, _first_line(cmd.help or cmd.short_help), tuple(options), children)


def walk_entry(func: Callable[..., Any], prog: str, label: str | None = None) -> Command:
    """Walk an entry point in this process; it patches the help actions, so only a child should call it."""
    table = getattr(sys.modules.get(getattr(func, "__module__", "") or ""), VERB_TABLE_HOOK, None)
    if isinstance(table, Mapping):
        return Command((), "", (), tuple(Command((verb,), str(summary)) for verb, summary in table.items()))
    _intercept_help()
    got = _invoke(func, prog, ["--help"])
    if got is not None and hasattr(got, "params") and not isinstance(got, argparse.ArgumentParser):
        return _walk_click(got, ())
    return _walk_argparse(func, prog, label or prog, ())


def main(argv: Sequence[str] | None = None) -> int:
    """The child: walk the one target named and print ``{"target", "tree"}`` as the last line of stdout."""
    args = list(sys.argv[1:] if argv is None else argv)
    if len(args) != 1:
        print(_USAGE, file=sys.stderr)
        return 2
    target = args[0]
    saved_argv = sys.argv
    try:
        func, prog = _load(target)
        tree = walk_entry(func, prog, label=target)
    except CliTreeError as exc:
        print(str(exc), file=sys.stderr)
        return 2
    finally:
        sys.argv = saved_argv
    print(json.dumps({"target": target, "tree": tree.to_json()}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
