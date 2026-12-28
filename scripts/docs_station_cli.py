"""Generator: ``docs/reference/station-cheat-sheet.md`` from each PyForge
station's own ``pyproject.toml`` ``[project.scripts]`` entry, every command of
each console script, its live ``--help`` text, whether ``pixi.toml``'s
``feature.pyforge-guild`` composes it (Story 30.3, DOCTOR-CAP-84), and every MCP
server and tool the tree declares (Story 30.7).

The hand-written predecessor had already drifted on exactly this last
point: it claimed "herald ... installed only in its own `pyforge-herald`
environment", but `pixi.toml`'s `feature.pyforge-guild.dependencies` has
carried `pyforge-herald` as a path dependency since Story 63.6 -- this
generator reads that table directly instead of repeating the claim.

Scope: this script's pixi task (``docs-station-cli``) runs under
``-e pyforge-guild``, the environment that carries all eight stations' console
scripts (atlas as its front alone, atlas Story 33.3). Every command comes from
``pyforge.core.cli_tree``, which walks one console script in a fresh child
process; the top-level ``--help`` is captured from PATH. A script that does not
resolve, or whose tree cannot be walked, gets a short deterministic note instead.
The MCP section is read from source with ``ast``, never by starting a server or
importing one: the guild carries neither Django, which the station faces need,
nor atlas's engine.

Usage::

    python scripts/docs_station_cli.py            # regenerate + write + stamp
    python scripts/docs_station_cli.py --check     # exit 0 if current, 1 if stale
"""

from __future__ import annotations

import argparse
import ast
import os
import shutil
import subprocess
import sys
import tomllib
from collections.abc import Callable, Iterator
from dataclasses import dataclass
from pathlib import Path

from pyforge.core import cli_tree

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _docs_gen_common as common

PAGE_REL = "reference/station-cheat-sheet.md"
GENERATOR_REL = "scripts/docs_station_cli.py"
TASK_NAME = "docs-station-cli"
STATIONS_DIR = "src/shared/packages"

# Packages under src/shared/packages/pyforge-* that are NOT a station CLI in
# this cheat sheet's sense: pyforge-core ships the `pyforge` router itself
# (mentioned once in the intro, not as a per-station row) and
# pyforge-testing-kit ships no console script at all.
_EXCLUDED_PACKAGES = frozenset({"pyforge-core", "pyforge-testing-kit"})

_INTRO = """\
# PyForge Station Cheat Sheet

Quick lookup for every PyForge station's own console script: which package
declares it, which environment(s) carry it, every command below it with its
help line and long options, and its live `--help` text, all read from
`pyforge-guild`. After the stations comes every MCP server and its tools.

The `pyforge` router (`pyforge-core`'s own console script,
`pyforge.core.dispatch:main`) fronts every station as `pyforge <station>
<args>`; each station also ships its own direct console script, listed
below.
"""

_INVARIANTS = """\
## Universal Station Invariants

1. **Tests:** Station-specific tests live in
   `src/shared/packages/pyforge-<station>/tests/{unit,meta,integration,fixtures}/`
   (every station has `unit/` and `meta/`; only some have `integration/`).
   Run them with `pixi run -e pyforge-<station> pyforge-<station>-test`, or
   all stations at once with `pixi run -e pyforge-guild pyforge-station-tests`.
2. **Dashboard Isolation:** Django lives only behind the `[dashboard]`
   extra, in `src/shared/packages/pyforge-<station>/src/pyforge/<station>/dashboard/`.
   The core station logic must never import Django at the module level, and
   the base package must run its CLI without the extra installed.
3. **Verdict Projection:** A station that projects an exit-code verdict
   implements a `verdict.py` module; a station whose report is externally
   consumed also ships a frozen JSON schema for it under
   `src/pyforge/<station>/data/report-schema.json`.
"""


def _station_packages(root: Path) -> list[Path]:
    return sorted(
        p
        for p in (root / STATIONS_DIR).glob("pyforge-*")
        if p.is_dir() and p.name not in _EXCLUDED_PACKAGES
    )


def _console_scripts(pyproject: Path) -> dict[str, str]:
    if not pyproject.is_file():
        return {}
    data = tomllib.loads(pyproject.read_text(encoding="utf-8"))
    return dict(data.get("project", {}).get("scripts", {}))


def _guild_hosted_packages(root: Path) -> set[str]:
    data = tomllib.loads((root / "pixi.toml").read_text(encoding="utf-8"))
    deps = data.get("feature", {}).get("pyforge-guild", {}).get("dependencies", {})
    return {
        name for name, spec in deps.items() if isinstance(spec, dict) and "path" in spec
    }


# Variables that make rich (and typer, which builds its console on rich) treat
# a pipe as a forced terminal. Two things then go wrong with the capture, both
# measured with `scribe --help` under rich 15.0.0 / typer 0.27.2 on 2026-10-25:
# (1) forced AND TERM is `dumb`/`unknown` -> rich's dumb-terminal early return
#     sizes the console 80x25 before COLUMNS is read, so the COLUMNS pin below
#     is ignored and the text wraps at 80 (the three stale renders marshal Story
#     103.1 found; `--check` from a plain shell read every one as stale);
# (2) forced otherwise -> COLUMNS is honoured (rich reads it in Console.__init__
#     and again in Console.size; visible width 100), but the forced console
#     emits ANSI styling -- 154 escape sequences in that one --help, bold/dim that
#     NO_COLOR does not remove -- so escape codes pollute the captured page.
# Scrubbing the variables removes both. TERMINAL_WIDTH is typer's own width
# override, inherited from whoever ran the generator. PYTHON_COLORS=1 makes
# Python 3.14's argparse colour its own --help and outranks NO_COLOR (Story
# 103.1 round-6 review: `--check` read the page stale with it set).
# TYPER_USE_RICH=0 swaps typer's rich help for click's plain formatter, a
# different page again. None of these has any business in a captured --help.
_TERMINAL_FORCING_VARS = (
    "FORCE_COLOR",
    "PY_COLORS",
    "PYTHON_COLORS",
    "CLICOLOR_FORCE",
    "GITHUB_ACTIONS",
    "TTY_COMPATIBLE",
    "TERMINAL_WIDTH",
    "TYPER_USE_RICH",
)


def _help_env() -> dict[str, str]:
    """The environment every ``--help`` child runs in: the caller's, minus every
    variable in ``_TERMINAL_FORCING_VARS``, plus ``NO_COLOR=1`` and a fixed
    ``COLUMNS=100`` -- the child's stdout is a pipe, so with nothing forcing a
    terminal, argparse, click and rich all read COLUMNS and wrap identically
    wherever the generator runs."""
    env = {
        key: value
        for key, value in os.environ.items()
        if key not in _TERMINAL_FORCING_VARS
    }
    env["NO_COLOR"] = "1"
    env["COLUMNS"] = "100"
    return env


def capture_help(console_script: str) -> str | None:
    """``<console_script> --help`` from whatever is on PATH in the CURRENT
    process, or ``None`` when it does not resolve here, exits non-zero
    (e.g. a console script that crashes with an unmet import), or its output cannot be
    decoded as text -- ``None`` is exactly the "not resolvable on PATH"
    outcome ``render()`` already handles, so a broken script degrades to
    the same short note as a missing one rather than embedding a raw
    traceback (with this worktree's own absolute filesystem paths in it)
    into the committed page. A thin, isolated seam (never inlined into
    ``render``) so a test can monkeypatch it without touching the real PATH
    or spawning a real subprocess.

    Note: when invoked through ``docs-currency``'s generated-page-stale
    check (``cli_bridge.run_check_script``), this subprocess call inherits
    whatever PATH is active in the CALLING process -- so which stations
    resolve depends on the invoking environment. Bounded in practice:
    ``detectors-ci`` and ``pyforge doctor check`` are always run as
    ``-e pyforge-guild``, the same environment this script's own pixi task
    is registered under.

    The child's environment is built by ``_help_env`` so the captured text
    wraps the same way from a plain shell and from a harness (marshal Story
    103.1 found three renders of this page wrapped at 80 columns, not 100)."""
    resolved = shutil.which(console_script)
    if resolved is None:
        return None
    try:
        result = subprocess.run(
            [resolved, "--help"],
            capture_output=True,
            text=True,
            timeout=30,
            env=_help_env(),
            check=False,
        )
    except (subprocess.TimeoutExpired, OSError, UnicodeDecodeError):
        return None
    if result.returncode != 0:
        return None
    return result.stdout or result.stderr


def walk_tree(console_script: str) -> cli_tree.Command | None:
    """Every command of ``console_script``, walked by ``pyforge.core.cli_tree`` in a fresh child of this
    interpreter, or ``None`` when the walker refuses it (not installed here, or its tree cannot be walked). A thin
    seam, like ``capture_help``, so a test never spawns the child."""
    try:
        return cli_tree.walk_script(console_script, env=_help_env())
    except cli_tree.CliTreeError:
        return None


def _cell(text: str) -> str:
    return " ".join(text.split()).replace("|", "\\|")


def _command_rows(script: str, tree: cli_tree.Command) -> list[str]:
    rows = ["| Command | What it does | Options |", "|---|---|---|"]
    for command in [c for c in tree.walk() if c.path] or [tree]:
        options = ", ".join(f"`{o}`" for o in command.options)
        rows.append(
            f"| `{' '.join((script, *command.path))}` | {_cell(command.help)} | {options} |"
        )
    return rows


# --- The MCP section: every server and tool, read from source (Story 30.7) --------------------------------------


@dataclass(frozen=True)
class McpTool:
    """One MCP tool: its name, its docstring's first paragraph, and for a face's start tool the command it runs."""

    name: str
    description: str
    runs: str = ""


@dataclass(frozen=True)
class McpServer:
    """One MCP server: a platform-host station face or a stdio server, where a client reaches it, and its tools.

    ``unread`` names each tool registration the reader saw but could not list; ``resolved`` is false for a face whose
    builder could not be read at all."""

    name: str
    kind: str
    where: str
    tools: tuple[McpTool, ...]
    sidecar: bool = False
    unread: tuple[str, ...] = ()
    resolved: bool = True


_FUNCTION_NODES = (ast.FunctionDef, ast.AsyncFunctionDef)
_MANIFEST_REL = ".agents/mcp/servers.toml"


class _Sources:
    """The tree's Python modules by dotted name, each parsed once; a module outside the tree is ``None``."""

    def __init__(self, root: Path) -> None:
        self.root = root
        self._dirs = [
            root / "src" / "platform",
            *sorted((root / STATIONS_DIR).glob("*/src")),
        ]
        self._modules: dict[str, ast.Module | None] = {}
        self._constants: dict[str, dict[str, str]] = {}

    def module(self, dotted: str) -> ast.Module | None:
        if dotted not in self._modules:
            rel = Path(*dotted.split("."))
            found = next(
                (
                    candidate
                    for base in self._dirs
                    for candidate in (base / f"{rel}.py", base / rel / "__init__.py")
                    if candidate.is_file()
                ),
                None,
            )
            self._modules[dotted] = _parse(found) if found else None
        return self._modules[dotted]

    def constants(self, dotted: str) -> dict[str, str]:
        """The module's top-level string constants, and those it imports from another module of the tree."""
        if dotted not in self._constants:
            self._constants[dotted] = {}
            module = self.module(dotted)
            if module is not None:
                found = _string_constants(module)
                for name, (source, attr) in _imports(module).items():
                    imported = (
                        self.constants(source).get(attr) if source != dotted else None
                    )
                    if imported is not None:
                        found.setdefault(name, imported)
                self._constants[dotted] = found
        return self._constants[dotted]

    def resolve(
        self, dotted: str, name: str
    ) -> tuple[str, ast.FunctionDef | ast.AsyncFunctionDef] | None:
        """The function ``name`` means in module ``dotted``: its own top-level one, or one it imports."""
        module = self.module(dotted)
        if module is None:
            return None
        if name in (own := _functions(module)):
            return dotted, own[name]
        source, attr = _imports(module).get(name, ("", ""))
        imported = self.module(source) if source else None
        if imported is not None and attr in (theirs := _functions(imported)):
            return source, theirs[attr]
        return None


def _parse(path: Path) -> ast.Module | None:
    try:
        return ast.parse(path.read_text(encoding="utf-8"))
    except (OSError, SyntaxError, UnicodeDecodeError):
        return None


def _functions(module: ast.Module) -> dict[str, ast.FunctionDef | ast.AsyncFunctionDef]:
    return {
        node.name: node for node in module.body if isinstance(node, _FUNCTION_NODES)
    }


def _imports(module: ast.Module) -> dict[str, tuple[str, str]]:
    return {
        alias.asname or alias.name: (node.module, alias.name)
        for node in ast.walk(module)
        if isinstance(node, ast.ImportFrom) and node.module and not node.level
        for alias in node.names
    }


def _string_constants(module: ast.Module) -> dict[str, str]:
    found: dict[str, str] = {}
    for node in module.body:
        target = (
            node.targets[0]
            if isinstance(node, ast.Assign) and len(node.targets) == 1
            else None
        )
        target = node.target if isinstance(node, ast.AnnAssign) else target
        value = getattr(node, "value", None)
        if (
            isinstance(target, ast.Name)
            and isinstance(value, ast.Constant)
            and isinstance(value.value, str)
        ):
            found[target.id] = value.value
    return found


def _string(node: ast.expr | None, constants: dict[str, str]) -> str | None:
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return node.value
    return constants.get(node.id) if isinstance(node, ast.Name) else None


def _summary(text: str | None) -> str:
    """A docstring's first paragraph, on one line."""
    return " ".join((text or "").strip().split("\n\n")[0].split())


def _in_order(scope: ast.AST, kind: type | tuple[type, ...]) -> list:
    return sorted(
        (n for n in ast.walk(scope) if isinstance(n, kind)),
        key=lambda n: (n.lineno, n.col_offset),
    )


def _tool_name_node(
    function: ast.FunctionDef | ast.AsyncFunctionDef,
) -> tuple[bool, ast.expr | None]:
    """Whether a decorator registers ``function`` as a tool, and the ``name=`` it passes, if any."""
    for decorator in function.decorator_list:
        target = decorator.func if isinstance(decorator, ast.Call) else decorator
        if isinstance(target, ast.Attribute) and target.attr == "tool":
            keywords = decorator.keywords if isinstance(decorator, ast.Call) else []
            return True, next((k.value for k in keywords if k.arg == "name"), None)
    return False, None


def _decorated_tools(
    scope: ast.AST, constants: dict[str, str], unread: list[str] | None = None
) -> list[McpTool]:
    """The tools registered by a decorator inside ``scope``; one named by a value read at run time is not listed, and
    goes on ``unread``."""
    tools = []
    for function in _in_order(scope, _FUNCTION_NODES):
        is_tool, name_node = _tool_name_node(function)
        name = function.name if name_node is None else _string(name_node, constants)
        if is_tool and name:
            tools.append(McpTool(name, _summary(ast.get_docstring(function))))
        elif is_tool and unread is not None:
            unread.append(f"`{function.name}`, named at run time")
    return tools


def _parameter_docs(
    sources: _Sources, dotted: str, function: ast.AST, depth: int = 0
) -> dict[str, str]:
    """For a function that registers a tool under a name its caller passes, each such parameter's docstring line."""
    if depth > 3 or not isinstance(function, _FUNCTION_NODES):
        return {}
    params = {a.arg for a in (*function.args.args, *function.args.kwonlyargs)}
    docs: dict[str, str] = {}
    for inner in _in_order(function, _FUNCTION_NODES):
        is_tool, name_node = _tool_name_node(inner)
        if is_tool and isinstance(name_node, ast.Name) and name_node.id in params:
            docs[name_node.id] = _summary(ast.get_docstring(inner))
    for call in _in_order(function, ast.Call):
        target = (
            sources.resolve(dotted, call.func.id)
            if isinstance(call.func, ast.Name)
            else None
        )
        if target is None:
            continue
        theirs = _parameter_docs(sources, target[0], target[1], depth + 1)
        for keyword in call.keywords:
            if (
                isinstance(keyword.value, ast.Name)
                and keyword.value.id in params
                and keyword.arg in theirs
            ):
                docs.setdefault(keyword.value.id, theirs[keyword.arg])
    return docs


def _face_tools(
    sources: _Sources,
    dotted: str,
    function: ast.FunctionDef | ast.AsyncFunctionDef,
    seen: set[int],
    unread: list[str],
) -> list[McpTool]:
    """The tools a face's builder registers: its own decorated functions, a start/get pair it names, and those of
    each function of the tree it calls, followed once each. An ``add_tool`` call goes on ``unread``."""
    if id(function) in seen:
        return []
    seen.add(id(function))
    constants = sources.constants(dotted)
    tools = _decorated_tools(function, constants, unread)
    for call in _in_order(function, ast.Call):
        if isinstance(call.func, ast.Attribute) and call.func.attr == "add_tool":
            unread.append(f"an `add_tool` call in `{function.name}`")
            continue
        target = (
            sources.resolve(dotted, call.func.id)
            if isinstance(call.func, ast.Name)
            else None
        )
        if target is None:
            continue
        keywords = {k.arg: k.value for k in call.keywords if k.arg}
        pair = {
            p: _string(keywords.get(p), constants) for p in ("start_tool", "get_tool")
        }
        if all(pair.values()):
            docs = _parameter_docs(sources, *target)
            tools += [
                McpTool(str(pair[p]), docs.get(p, ""))
                for p in ("start_tool", "get_tool")
            ]
        else:
            tools += _face_tools(sources, *target, seen, unread)
    return tools


def _tuple_strings(module: ast.Module | None, name: str) -> list[str]:
    for node in module.body if module else []:
        names = [t.id for t in getattr(node, "targets", []) if isinstance(t, ast.Name)]
        value = getattr(node, "value", None)
        if name in names and isinstance(value, (ast.Tuple, ast.List)):
            return [
                e.value
                for e in value.elts
                if isinstance(e, ast.Constant) and isinstance(e.value, str)
            ]
    return []


def _face_builders(
    sources: _Sources,
) -> tuple[dict[str, tuple[str, str]], dict[str, str]]:
    """Each station's face builder: a portal's ``mcp_asgi_app`` import, and the host's own faces in ``mcp_http``; and
    for each portal face, its portal's package, which the mcp-host sidecar discovers when it installs it."""
    builders: dict[str, tuple[str, str]] = {}
    portals: dict[str, str] = {}
    for apps in sorted((sources.root / STATIONS_DIR).glob("django-*/src/*/apps.py")):
        module = _parse(apps)
        for cls in (
            n for n in (module.body if module else []) if isinstance(n, ast.ClassDef)
        ):
            station = _string_constants(ast.Module(body=cls.body, type_ignores=[])).get(
                "station_name"
            )
            method = next(
                (
                    f
                    for f in cls.body
                    if isinstance(f, _FUNCTION_NODES) and f.name == "mcp_asgi_app"
                ),
                None,
            )
            imported = (
                list(_imports(ast.Module(body=[method], type_ignores=[])).values())
                if method
                else []
            )
            if station and imported:
                builders[station] = imported[0]
                portals[station] = apps.parent.name
    host = sources.module("django_pyforge.mcp_http")
    for function in _functions(host).values() if host else []:
        for node in ast.walk(function):
            target = (
                node.targets[0]
                if isinstance(node, ast.Assign) and len(node.targets) == 1
                else None
            )
            if (
                isinstance(target, ast.Subscript)
                and isinstance(target.value, ast.Name)
                and target.value.id == "_mcp_apps"
                and (station := _string(target.slice, {}))
            ):
                imported = list(
                    _imports(ast.Module(body=[function], type_ignores=[])).values()
                )
                if imported:
                    builders[station] = imported[0]
    return builders, portals


def _helper_text(
    call: ast.Call, functions: dict[str, ast.FunctionDef | ast.AsyncFunctionDef]
) -> str | None:
    """What a call to a module function returns when that is an f-string of its first parameter, the caller's
    argument standing in: ``recipes/<target>``."""
    function = functions.get(call.func.id) if isinstance(call.func, ast.Name) else None
    if function is None or not call.args or not function.args.args:
        return None
    param, label = function.args.args[0].arg, _argv_part(call.args[0], {})
    assigned = {
        t.id: n.value
        for n in ast.walk(function)
        if isinstance(n, ast.Assign)
        for t in n.targets
        if isinstance(t, ast.Name)
    }
    for node in ast.walk(function):
        value = node.value if isinstance(node, ast.Return) else None
        value = assigned.get(value.id, value) if isinstance(value, ast.Name) else value
        if isinstance(value, ast.JoinedStr):
            return "".join(
                label
                if isinstance(v, ast.FormattedValue)
                and isinstance(v.value, ast.Name)
                and v.value.id == param
                else str(v.value)
                if isinstance(v, ast.Constant)
                else f"<{ast.unparse(v)}>"
                for v in value.values
            )
    return None


def _argv_part(
    node: ast.expr, functions: dict[str, ast.FunctionDef | ast.AsyncFunctionDef]
) -> str:
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return node.value
    if isinstance(node, ast.Name):
        return f"<{node.id}>"
    if isinstance(node, ast.Call) and (text := _helper_text(node, functions)):
        return text
    if isinstance(node, ast.Call) and node.args and isinstance(node.args[0], ast.Name):
        return f"<{node.args[0].id}>"
    return f"<{ast.unparse(node)}>"


def _dict_values(module: ast.Module, name: str) -> list[ast.expr]:
    """The values of the module-level dict literal ``name``."""
    for node in module.body:
        target = node.target if isinstance(node, ast.AnnAssign) else None
        if isinstance(node, ast.Assign) and len(node.targets) == 1:
            target = node.targets[0]
        value = getattr(node, "value", None)
        if (
            isinstance(target, ast.Name)
            and target.id == name
            and isinstance(value, ast.Dict)
        ):
            return list(value.values)
    return []


def _station_verb_runs(sources: _Sources) -> dict[tuple[str, str], str]:
    """``(station, start tool)`` to the command the closed verb table runs for it, and in which environment."""
    dotted = "django_pyforge.station_cli"
    module = sources.module(dotted)
    runs: dict[tuple[str, str], str] = {}
    if module is None:
        return runs
    constants, functions = sources.constants(dotted), _functions(module)
    for call in _in_order(module, ast.Call):
        if not (
            isinstance(call.func, ast.Name)
            and call.func.id == "StationVerb"
            and len(call.args) >= 5
        ):
            continue
        station, _run, start, environment = (
            _string(a, constants) for a in call.args[:4]
        )
        builder = (
            functions.get(call.args[4].id)
            if isinstance(call.args[4], ast.Name)
            else None
        )
        returned = next(
            (
                r.value
                for r in ast.walk(builder)
                if isinstance(r, ast.Return) and r.value
            ),
            None,
        )
        if not (station and start and environment and returned is not None):
            continue
        choices = (
            _dict_values(module, returned.value.id)
            if isinstance(returned, ast.Subscript)
            and isinstance(returned.value, ast.Name)
            else [returned]
        )
        commands = [
            "`"
            + " ".join(
                (
                    station,
                    *(
                        _argv_part(e, functions)
                        for e in (c.elts if isinstance(c, ast.Tuple) else [c])
                    ),
                )
            )
            + "`"
            for c in choices
        ]
        if commands:
            said = (
                commands[0]
                if len(commands) == 1
                else f"one of {_listed(commands, 'or')}"
            )
            runs[(station, start)] = f"{said} in `{environment}`"
    return runs


def _stdio_servers(root: Path, sources: _Sources) -> Iterator[McpServer]:
    for package_dir in _station_packages(root):
        for script, entry in sorted(
            _console_scripts(package_dir / "pyproject.toml").items()
        ):
            module = sources.module(entry.partition(":")[0].strip())
            tools = _decorated_tools(module, {}) if module else []
            if tools:
                where = f"stdio; console script `{script}` (`{package_dir.name}`)"
                yield McpServer(
                    script, "stdio", where, tuple(sorted(tools, key=lambda t: t.name))
                )
    manifest = root / _MANIFEST_REL
    servers = (
        tomllib.loads(manifest.read_text(encoding="utf-8")).get("servers", {})
        if manifest.is_file()
        else {}
    )
    for name, spec in servers.items():
        args = [str(a) for a in spec.get("args", [])]
        script = next((a for a in args if a.endswith(".py")), None)
        module = _parse(root / script) if script else None
        tools = _decorated_tools(module, _string_constants(module)) if module else []
        where = (
            f"`{' '.join((str(spec.get('command', '')), *args))}` (`{_MANIFEST_REL}`)"
        )
        yield McpServer(
            name, "stdio", where, tuple(sorted(tools, key=lambda t: t.name))
        )


def mcp_inventory(root: Path) -> list[McpServer]:
    """Every MCP server the tree declares, and its tools: the platform host's station faces in its station order,
    then each station's stdio console script, then each server of the one MCP manifest."""
    sources = _Sources(root)
    stations = _tuple_strings(sources.module("mcp_host.app"), "DEFAULT_STATIONS")
    sidecar_apps = {
        app.partition(".")[0]
        for app in _tuple_strings(sources.module("mcp_host.settings"), "INSTALLED_APPS")
    }
    (builders, portals), runs = _face_builders(sources), _station_verb_runs(sources)
    servers = []
    for station in stations:
        dotted, name = builders.get(station, ("", ""))
        target = sources.resolve(dotted, name) if dotted else None
        where = f"POST /stations/{station}/mcp"
        if target is None:
            servers.append(McpServer(station, "face", where, (), resolved=False))
            continue
        unread: list[str] = []
        found = {t.name: t for t in _face_tools(sources, *target, set(), unread)}
        tools = tuple(
            McpTool(t.name, t.description, runs.get((station, t.name), ""))
            for _, t in sorted(found.items())
        )
        sidecar = portals.get(station) in sidecar_apps
        servers.append(McpServer(station, "face", where, tools, sidecar, tuple(unread)))
    servers.extend(_stdio_servers(root, sources))
    return servers


def _listed(items: list[str], conjunction: str) -> str:
    return (
        f" {conjunction} ".join(items)
        if len(items) < 3
        else f"{', '.join(items[:-1])} {conjunction} {items[-1]}"
    )


def _and(names: list[str]) -> str:
    return _listed([f"`{n}`" for n in names], "and")


def _mcp_section(servers: list[McpServer]) -> list[str]:
    faces = [s for s in servers if s.kind == "face"]
    real = [s.name for s in faces if s.sidecar]
    lines = [
        "## MCP servers",
        "",
        "Every MCP server the tree declares, and each of its tools with the first paragraph of its docstring, read",
        "from source: no server is started to list them. The platform host serves one face per station at",
        "`POST /stations/<name>/mcp` (`DEFAULT_STATIONS`, `src/platform/mcp_host/app.py`); where a face's start tool",
        "runs a row of the closed verb table (`STATION_VERBS`, `django_pyforge/station_cli.py`), that command is named",
        f"beside it. Of the faces, the mcp-host sidecar serves {_and(real) if real else 'none'} for real (a portal's",
        "`mcp_asgi_app` whose package its `INSTALLED_APPS` lists, `src/platform/mcp_host/settings.py`); every other",
        "face there answers one `station_face` tool.",
        "",
    ]
    if not servers:
        lines += ["_No MCP server is declared in this tree._", ""]
    for server in servers:
        where = f"`{server.where}`" if server.kind == "face" else server.where
        lines += [f"### `{server.name}` -- {where}", ""]
        if not server.resolved:
            lines += [
                "_Its builder could not be read from source: no tool is listed._",
                "",
            ]
            continue
        lines += ["| Tool | What it does |", "|---|---|"]
        for tool in server.tools:
            text = " ".join(
                p
                for p in (
                    _cell(tool.description),
                    f"Runs {tool.runs}." if tool.runs else "",
                )
                if p
            )
            lines.append(f"| `{tool.name}` | {text or '--'} |")
        lines.append("")
        if server.unread:
            said = "; ".join(server.unread)
            lines += [
                f"_Not listed, as this page does not read their form: {said}._",
                "",
            ]
    return lines


def render(
    root: Path,
    stamp: dict[str, str],
    *,
    help_capture: Callable[[str], str | None] = capture_help,
    tree_capture: Callable[[str], cli_tree.Command | None] = walk_tree,
) -> str:
    guild_hosted = _guild_hosted_packages(root)
    packages = _station_packages(root)

    lines = [common.render_header(GENERATOR_REL, TASK_NAME, stamp), "", _INTRO]

    for package_dir in packages:
        station = package_dir.name.removeprefix("pyforge-")
        display = station.capitalize()
        scripts = _console_scripts(package_dir / "pyproject.toml")
        host_env = (
            "pyforge-guild" if package_dir.name in guild_hosted else package_dir.name
        )

        lines.append(f"## {display}")
        lines.append("")
        lines.append(f"Package: `{package_dir.name}` -- Environment: `{host_env}`")
        lines.append("")
        if not scripts:
            lines.append("*(no console script declared)*")
            lines.append("")
            continue
        for script_name in sorted(scripts):
            tree = tree_capture(script_name)
            lines.append(f"`{script_name}` commands:")
            lines.append("")
            if tree is None:
                lines.append(
                    f"_could not walk `{script_name}`'s commands in this generator's own environment -- run "
                    f"`pixi run -e {host_env} {script_name} --help` directly._"
                )
            else:
                lines.extend(_command_rows(script_name, tree))
            lines.append("")
            help_text = help_capture(script_name)
            lines.append(f"`{script_name} --help`:")
            lines.append("")
            if help_text is None:
                lines.append(
                    f"_not resolvable on PATH in this generator's own environment -- run "
                    f"`pixi run -e {host_env} {script_name} --help` directly._"
                )
            else:
                lines.append("```text")
                lines.append(help_text.rstrip("\n"))
                lines.append("```")
            lines.append("")

    lines.extend(_mcp_section(mcp_inventory(root)))
    lines.append(_INVARIANTS)

    return "\n".join(lines).rstrip("\n") + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check", action="store_true", help="report staleness; never write"
    )
    common.configure_root_argument(parser)
    args = parser.parse_args()

    root = common.resolve_root(args)
    # `capture_help` and `walk_tree` referenced by name (not via render()'s bound defaults) so
    # a caller -- or a test -- that monkeypatches the module-level function
    # is honored; render()'s own default is for direct callers of render().
    _, content = common.stamped_render(
        root,
        PAGE_REL,
        lambda stamp: render(
            root, stamp, help_capture=capture_help, tree_capture=walk_tree
        ),
    )
    return common.write_generated_page(root, PAGE_REL, content, check=args.check)


if __name__ == "__main__":
    sys.exit(main())
