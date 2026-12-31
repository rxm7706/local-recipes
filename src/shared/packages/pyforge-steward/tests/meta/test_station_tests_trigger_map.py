"""Story 98.1 (STEWRD-CAP-159): station tests run when what they read changes.

``.github/workflows/pyforge-station-tests.yml`` gates each of its suite jobs on a
literal list of paths (one array per job in the ``changes`` step, plus the identical
``on.pull_request.paths`` / ``on.push.paths`` lists); since Story 124.2
(STEWRD-CAP-175) every suite runs as two jobs, its package half and its live-tree
half (Story 117.4's split). Before this story the lists named each
suite's own package and a short shared surface, while the suites read files far outside
both -- a change to one of those files ran no suite that reads it, and a break landed on
``main`` unseen (herald Story 38.1 changed ``scripts/lint_types.py`` and ``django-herald``;
steward's ``test_lint_types_django_tables.py`` went red on ``main`` with no job to catch it).

This meta-test makes the lists derived, not remembered:

* it reads the suite jobs from the workflow's ``jobs:`` and their pixi tasks from ``pixi.toml``
  (never a hand list), and derives what each job's tests read by static analysis of the
  tests themselves (``derive_reads``): ``Path(__file__)``-anchored expressions resolved
  to repository paths, and string literals that name a git-tracked path;
* a test that hands the bare repository root to the code under test reads whatever that code
  reads, which a scan of the test cannot see; those files are derived too and each one's
  inputs are declared in ``ROOT_HANDOFF_INPUTS`` (the derived set must equal the declared
  keys, so a new live-tree test fails until it is declared and a stale declaration fails too);
* for every read, a fixture repository changes one tracked representative path and the
  workflow's own ``changes`` script must set the job's output ``true``, and
  ``on.pull_request.paths`` must match the path under GitHub's glob rules;
* git tracks nothing below a symbolic link, and since steward Story 164.9 every skill is a real
  folder under ``.agents/skills/`` and ``.claude/skills/`` and ``.devin/skills/`` hold only links
  to it: a read, a declared glob or a task path written through a link is read on the tracked
  path the link reaches, and the job must fire both for that path and for the link itself.

No read is exempt (operator ruling 2026-10-12, "Trigger on planning too"): a read the filter
should not carry is removed from the test that makes it. The derivation is static, so a read
built from a value it cannot resolve is not derived; the non-vacuity rows below fail if the
derivation goes blind, and the mutation tests prove each half of the check fires.
"""

from __future__ import annotations

import ast
import fnmatch
import functools
import json
import os
import posixpath
import re
import shlex
import shutil
import subprocess
import tempfile
import tomllib
from collections import defaultdict
from collections.abc import Iterable, Mapping, Sequence
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from pathlib import Path

import pytest
import yaml

from pyforge.steward import preflight_ci

try:
    import fcntl
except ImportError:  # Windows: no shared derivation; each process derives in-process (Story 117.26)
    fcntl = None  # type: ignore[assignment]

# Story 124.2 (STEWRD-CAP-175): this module reads every suite's tests, the workflow and pixi.toml, so it
# runs in steward's live-tree half (pyforge-steward-live-test), whose job fires on what it reads: a station PR that adds
# an outside read to its package half runs this guard in that PR. A live_tree module derives no repository path at
# import time, so the root and the files under it are functions.
# Story 117.26: the run's xdist workers share ``real_derivation()``: each job's reads are derived once, by the first
# worker to claim the job, and read by the others (``_derive_shared``). So the module needs no xdist group, which Story
# 117.14 gave it when the cache was per process: one worker then ran every test, 37.6 s alone, and that worker set the
# length of a CI shard.
pytestmark = [pytest.mark.live_tree]

WORKFLOW_REL = ".github/workflows/pyforge-station-tests.yml"
PACKAGES = "src/shared/packages"
BASE_REF = "refs/remotes/origin/main"
WILD = "*"


@functools.cache
def repo_root() -> Path:
    """tests/meta -> tests -> pyforge-steward -> packages -> shared -> src -> repo root."""
    return Path(__file__).resolve().parents[6]


def workflow_file() -> Path:
    return repo_root() / WORKFLOW_REL


@functools.cache
def this_file_rel() -> str:
    return Path(__file__).resolve().relative_to(repo_root()).as_posix()


def pixi_toml_file() -> Path:
    return repo_root() / "pixi.toml"


_GATE = re.compile(r"needs\.changes\.outputs\.(\w+)\s*==\s*'true'")
_PIXI_RUN = re.compile(r"pixi run --frozen -e (\S+) (\S+)")

# ---------------------------------------------------------------------------
# The tracked tree
# ---------------------------------------------------------------------------


@functools.cache
def tracked_files() -> tuple[str, ...]:
    out = subprocess.run(["git", "ls-files", "-z"], cwd=repo_root(), check=True, capture_output=True, text=True).stdout
    return tuple(sorted(p for p in out.split("\0") if p and (repo_root() / p).exists()))


@functools.cache
def _tracked_set() -> frozenset[str]:
    return frozenset(tracked_files())


@functools.cache
def _tracked_dirs() -> frozenset[str]:
    dirs: set[str] = set()
    for path in tracked_files():
        parts = path.split("/")
        for i in range(1, len(parts)):
            dirs.add("/".join(parts[:i]))
    return frozenset(dirs)


def _has_glob(segment: str) -> bool:
    return any(c in segment for c in "*?[")


def _segment_match(pattern: str, segment: str) -> bool:
    return pattern == WILD or fnmatch.fnmatchcase(segment, pattern)


def representative(parts: Sequence[str]) -> str | None:
    """The first tracked file at or under ``parts``, read through any tracked link it crosses."""
    return resolve_read(tuple(parts))[0]


@functools.cache
def _representative(parts: tuple[str, ...]) -> str | None:
    """The first tracked file at or under ``parts`` (a ``*`` segment matches any one segment)."""
    if not any(_has_glob(p) for p in parts):
        joined = "/".join(parts)
        if joined in _tracked_set():
            return joined
        if joined in _tracked_dirs():
            prefix = joined + "/"
            return next(p for p in tracked_files() if p.startswith(prefix))
        return None
    n = len(parts)
    for path in tracked_files():
        segs = path.split("/")
        if len(segs) >= n and all(_segment_match(p, s) for p, s in zip(parts, segs, strict=False)):
            return path
    return None


@functools.cache
def tracked_links() -> dict[str, str]:
    """Each tracked symbolic link (git mode 120000) and the repository path it reaches (steward Story 164.9).

    git tracks nothing below a link, so a read written below one names no path a diff can carry: every skill is a
    real folder under ``.agents/skills/``, and ``.claude/skills/`` and ``.devin/skills/`` hold only links to it."""
    listing = subprocess.run(
        ["git", "ls-files", "-s", "-z"], cwd=repo_root(), check=True, capture_output=True, text=True
    ).stdout
    links: dict[str, str] = {}
    for entry in listing.split("\0"):
        meta, _, path = entry.partition("\t")
        if meta.split(" ", 1)[0] != "120000" or not (repo_root() / path).is_symlink():
            continue
        target = posixpath.normpath(posixpath.join(posixpath.dirname(path), os.readlink(repo_root() / path)))
        if not target.startswith("../"):
            links[path] = target
    return links


def through_links(parts: Sequence[str]) -> list[tuple[str, tuple[str, ...]]]:
    """Each tracked link a path or pattern lies below, with the same path read on the link's target; a ``*``
    segment above the link matches every link there."""
    found: list[tuple[str, tuple[str, ...]]] = []
    for link, target in tracked_links().items():
        link_parts = link.split("/")
        if len(parts) > len(link_parts) and all(_segment_match(p, s) for p, s in zip(parts, link_parts, strict=False)):
            found.append((link, (*target.split("/"), *parts[len(link_parts) :])))
    return found


@functools.cache
def resolve_read(parts: tuple[str, ...], depth: int = 0) -> tuple[str | None, str | None]:
    """(the representative of ``parts``, the outermost tracked link crossed to reach it, or ``None``).

    A read below a link is read on the link's target, and the target's own links are followed in turn."""
    found = _representative(parts)
    if found is not None or depth > 8:
        return found, None
    for link, real in through_links(parts):
        rep, _inner = resolve_read(real, depth + 1)
        if rep is not None:
            return rep, link
    return None, None


def real_path(rel: str) -> str:
    """A literal path with each tracked link it lies below followed to the path git tracks."""
    parts = tuple(rel.split("/"))
    for _ in range(8):
        crossed = through_links(parts)
        if not crossed:
            break
        parts = crossed[0][1]
    return "/".join(parts)


# ---------------------------------------------------------------------------
# What a test reads: a small static evaluator over the test's AST
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class V:
    """A path. ``rooted``: repo-relative, resolved from ``__file__``; else a relative literal."""

    parts: tuple[str, ...]
    rooted: bool = True


@dataclass(frozen=True)
class Modref:
    dotted: str


@functools.cache
def _module_index() -> Mapping[str, str]:
    """dotted module name -> repo-relative file, for every ``src/shared/packages/*/src`` module."""
    index: dict[str, str] = {}
    pattern = re.compile(rf"^{re.escape(PACKAGES)}/[^/]+/src/(.+)\.py$")
    for path in tracked_files():
        m = pattern.match(path)
        if not m:
            continue
        dotted = m.group(1).replace("/", ".")
        dotted = dotted.removesuffix(".__init__")
        index.setdefault(dotted, path)
    return index


@functools.cache
def _module_prefixes() -> frozenset[str]:
    prefixes: set[str] = set()
    for dotted in _module_index():
        parts = dotted.split(".")
        for i in range(1, len(parts) + 1):
            prefixes.add(".".join(parts[:i]))
    return frozenset(prefixes)


def _is_fixture(node: ast.FunctionDef | ast.AsyncFunctionDef) -> bool:
    for dec in node.decorator_list:
        target = dec.func if isinstance(dec, ast.Call) else dec
        name = target.attr if isinstance(target, ast.Attribute) else getattr(target, "id", "")
        if name == "fixture":
            return True
    return False


def _is_autouse(node: ast.FunctionDef | ast.AsyncFunctionDef) -> bool:
    """``@pytest.fixture(autouse=True)``: it runs for every test under it, requested or not."""
    return _is_fixture(node) and any(
        isinstance(dec, ast.Call)
        and any(
            kw.arg == "autouse" and isinstance(kw.value, ast.Constant) and kw.value.value is True for kw in dec.keywords
        )
        for dec in node.decorator_list
    )


def _used_fixtures(tree: ast.AST) -> list[str]:
    """The fixtures ``pytest.mark.usefixtures("a", ...)`` requests anywhere in a module (a ``pytestmark``, a class or a
    test's decorator): pytest runs them for those tests, though no parameter names them."""
    return [
        arg.value
        for node in ast.walk(tree)
        if isinstance(node, ast.Call) and _dotted_name(node.func).split(".")[-1] == "usefixtures"
        for arg in node.args
        if isinstance(arg, ast.Constant) and isinstance(arg.value, str)
    ]


def _names_live_tree(node: ast.AST) -> bool:
    """Does the expression name ``pytest.mark.live_tree`` (alone, in a list or a tuple)?"""
    return any(
        isinstance(sub, ast.Attribute)
        and sub.attr == "live_tree"
        and isinstance(sub.value, ast.Attribute)
        and sub.value.attr == "mark"
        for sub in ast.walk(node)
    )


class _ParamValue(str):
    """One fixture param's value as ``request.param`` gives it: a string the scan may compare to decide a branch."""

    __slots__ = ()


@dataclass(frozen=True)
class _Request:
    """The ``request`` a parametrized fixture receives for one of its params (Story 124.2)."""

    param: _ParamValue | None


def _split_segments(text: str) -> list[str]:
    return [s for s in text.split("/") if s not in ("", ".")]


def _extend(base: V, segments: Iterable[str]) -> V | None:
    parts = list(base.parts)
    for seg in segments:
        if seg == "..":
            if not parts:
                return None
            parts.pop()
        else:
            parts.append(seg)
    return V(tuple(parts), base.rooted)


class Module:
    """One scanned Python file: its module-level environment, fixtures and zero-argument helpers."""

    def __init__(self, scanner: Scanner, rel: str, tree: ast.Module) -> None:
        self.scanner = scanner
        self.rel = rel
        self.parts = tuple(rel.split("/"))
        self.tree = tree
        self.env: dict[str, object] = {}
        self.funcs: dict[str, ast.FunctionDef | ast.AsyncFunctionDef] = {}
        self.path_names: set[str] = {"Path", "PurePath", "PosixPath"}
        self.fixtures: dict[str, object] = {}  # a fixture's value, evaluated when first requested (Scanner._fixture)
        self._depth = 0


class Scanner:
    """Collects the reads of every Python file handed to ``scan``.

    ``package_half``: the scan derives a split suite's package half, which never runs a fixture param marked
    ``live_tree`` -- pytest deselects it under ``-m "not live_tree"`` (Story 124.2). ``sources``: module text by
    repository path, read before the tracked tree; the derivation's own checks plant modules that way.
    """

    def __init__(
        self, package_dir: str | None, *, package_half: bool = False, sources: Mapping[str, str] | None = None
    ) -> None:
        self.package_dir = package_dir
        self.package_half = package_half
        self.sources: Mapping[str, str] = sources or {}
        self.modules: dict[str, Module] = {}
        self.reads: dict[tuple[str, ...], set[str]] = defaultdict(set)
        self.handoffs: set[str] = set()
        self._loading: set[str] = set()
        self._returns: dict[tuple, object] = {}
        self._cut = False  # the depth limit cut the evaluation in progress short
        self._inlined: set[tuple] = set()
        self._inline_depth = 0

    # -- module loading ---------------------------------------------------

    def _exists(self, rel: str) -> bool:
        return rel in self.sources or rel in _tracked_set()

    def module(self, rel: str) -> Module | None:
        if rel in self.modules:
            return self.modules[rel]
        if rel in self._loading or not self._exists(rel):
            return None
        try:
            text = self.sources[rel] if rel in self.sources else (repo_root() / rel).read_text(encoding="utf-8")
            tree = ast.parse(text)
        except SyntaxError, UnicodeDecodeError, ValueError:
            return None
        self._loading.add(rel)
        mod = Module(self, rel, tree)
        self.modules[rel] = mod
        self._prepare(mod)
        self._loading.discard(rel)
        return mod

    def _prepare(self, mod: Module) -> None:
        """Bind the module-level environment. A fixture is evaluated when a scanned function requests it
        (``_fixture``), never here: its reads count in the half whose module requests it (Story 124.2)."""
        for stmt in mod.tree.body:
            if isinstance(stmt, (ast.FunctionDef, ast.AsyncFunctionDef)):
                mod.funcs[stmt.name] = stmt
        self._bind_statements(mod.tree.body, mod.env, mod, record=False)

    def _local_module(self, mod: Module, name: str, level: int) -> Module | None:
        """A sibling test-support module (``from conftest import X``, ``from .helpers import X``)."""
        leaf = name.split(".")[-1] if name else ""
        directory = list(mod.parts[:-1])
        if level > 1:
            directory = directory[: len(directory) - (level - 1)]
        search = [directory] if level else [directory[:i] for i in range(len(directory), 0, -1)]
        for d in search:
            for candidate in (f"{leaf}.py", f"{leaf}/__init__.py"):
                rel = "/".join([*d, candidate])
                if self._exists(rel):
                    return self.module(rel)
        return None

    # -- statements -------------------------------------------------------

    def _bind_statements(self, body: Sequence[ast.stmt], env: dict[str, object], mod: Module, *, record: bool) -> bool:
        """Bind ``body``; True when a branch the scan decided ends in a ``return`` or a ``raise``, so the statements
        after it do not run for this binding (Story 124.2: ``if request.param == "flatfile": ... return``)."""
        for stmt in body:
            taken = self._decide(stmt.test, env, mod) if isinstance(stmt, ast.If) else None
            if taken is None:
                self._statement(stmt, env, mod, record=record)
                continue
            assert isinstance(stmt, ast.If)
            self.visit(stmt.test, env, mod, stmt)
            branch = stmt.body if taken else stmt.orelse
            if self._bind_statements(branch, env, mod, record=record) or (
                branch and isinstance(branch[-1], (ast.Return, ast.Raise))
            ):
                return True
        return False

    def _decide(self, test: ast.expr, env: Mapping[str, object], mod: Module) -> bool | None:
        """The branch an ``if`` takes, when it compares a fixture param's value (``request.param``) with constants;
        None for every other test, whose two branches the scan both follows."""
        if not (isinstance(test, ast.Compare) and len(test.ops) == 1):
            return None
        op = test.ops[0]
        if not isinstance(op, (ast.Eq, ast.NotEq, ast.In, ast.NotIn)):
            return None
        left, right = self.ev(test.left, env, mod), self.ev(test.comparators[0], env, mod)
        if not (isinstance(left, _ParamValue) or isinstance(right, _ParamValue)):
            return None
        if isinstance(op, (ast.Eq, ast.NotEq)) and isinstance(left, str) and isinstance(right, str):
            return (left == right) == isinstance(op, ast.Eq)
        if (
            isinstance(op, (ast.In, ast.NotIn))
            and isinstance(left, str)
            and isinstance(right, (list, tuple))
            and all(isinstance(item, str) for item in right)
        ):
            return (left in right) == isinstance(op, ast.In)
        return None

    def _statement(self, stmt: ast.stmt, env: dict[str, object], mod: Module, *, record: bool) -> None:
        if isinstance(stmt, ast.Import):
            for alias in stmt.names:
                dotted = alias.name
                if alias.asname:
                    if dotted in _module_prefixes():
                        env[alias.asname] = Modref(dotted)
                else:
                    head = dotted.split(".")[0]
                    if head in _module_prefixes():
                        env[head] = Modref(head)
            return
        if isinstance(stmt, ast.ImportFrom):
            self._import_from(stmt, env, mod)
            return
        if isinstance(stmt, (ast.FunctionDef, ast.AsyncFunctionDef)):
            mod.funcs.setdefault(stmt.name, stmt)
            if record:
                self._function(stmt, env, mod)
            return
        if isinstance(stmt, ast.ClassDef):
            class_env = dict(env)
            self._bind_statements(stmt.body, class_env, mod, record=record)
            return
        if isinstance(stmt, (ast.Assign, ast.AnnAssign)):
            value_node = stmt.value
            targets = stmt.targets if isinstance(stmt, ast.Assign) else [stmt.target]
            if value_node is None:
                return
            value = self.ev(value_node, env, mod)
            if value is not None and len(targets) == 1 and isinstance(targets[0], ast.Name):
                env[targets[0].id] = value
                if record and isinstance(value, (list, tuple)):
                    self._record_container(value, mod)  # a table of paths is built to be read
                return
            if (
                isinstance(value_node, (ast.Tuple, ast.List))
                and len(targets) == 1
                and isinstance(targets[0], ast.Tuple)
                and len(targets[0].elts) == len(value_node.elts)
            ):
                for t, v in zip(targets[0].elts, value_node.elts, strict=True):
                    item = self.ev(v, env, mod)
                    if isinstance(t, ast.Name) and item is not None:
                        env[t.id] = item
                return
            keep = isinstance(value_node, ast.Constant) and value_node.value is None  # `except: ROOT = None`
            for t in targets:
                if isinstance(t, ast.Name) and not keep:
                    env.pop(t.id, None)
            self.visit(value_node, env, mod, stmt)
            return
        if isinstance(stmt, (ast.For, ast.AsyncFor)):
            if isinstance(stmt.target, ast.Name) and self._walks_up_to_root(stmt.iter, env, mod):
                # `for candidate in here.parents: if (candidate / "pixi.toml").is_file(): return candidate`
                env[stmt.target.id] = V(())
                self._bind_statements(stmt.body, env, mod, record=record)
                return
            self.visit(stmt.iter, env, mod, stmt)
            for bound in self._iterations(stmt.target, stmt.iter, env, mod):
                scope = {**env, **bound}
                self._bind_statements(stmt.body, scope, mod, record=record)
            self._bind_statements(stmt.orelse, dict(env), mod, record=record)
            return
        if isinstance(stmt, (ast.If, ast.While)):
            self.visit(stmt.test, env, mod, stmt)
            self._bind_statements(stmt.body, env, mod, record=record)
            self._bind_statements(stmt.orelse, env, mod, record=record)
            return
        if isinstance(stmt, (ast.With, ast.AsyncWith)):
            for item in stmt.items:
                self.visit(item.context_expr, env, mod, stmt)
            self._bind_statements(stmt.body, env, mod, record=record)
            return
        if isinstance(stmt, ast.Try):
            for part in (stmt.body, stmt.orelse, stmt.finalbody):
                self._bind_statements(part, env, mod, record=record)
            for handler in stmt.handlers:
                self._bind_statements(handler.body, env, mod, record=record)
            return
        if isinstance(stmt, ast.Return):
            if stmt.value is not None:
                self.visit(stmt.value, env, mod, stmt)
            return
        for child in ast.iter_child_nodes(stmt):
            if isinstance(child, ast.expr):
                self.visit(child, env, mod, stmt)

    def _walks_up_to_root(self, node: ast.expr, env: Mapping[str, object], mod: Module) -> bool:
        """A loop over ``<file path>.parents`` is the repo-root search idiom: its variable is the root."""
        for sub in ast.walk(node):
            if isinstance(sub, ast.Attribute) and sub.attr == "parents" and isinstance(self.ev(sub.value, env, mod), V):
                return True
        return False

    def _import_from(self, stmt: ast.ImportFrom, env: dict[str, object], mod: Module) -> None:
        module = stmt.module or ""
        if stmt.level == 0 and module == "pathlib":
            for alias in stmt.names:
                if alias.name in ("Path", "PurePath", "PosixPath"):
                    mod.path_names.add(alias.asname or alias.name)
            return
        for alias in stmt.names:
            bound = alias.asname or alias.name
            dotted = f"{module}.{alias.name}" if module else alias.name
            if stmt.level == 0 and dotted in _module_prefixes():
                env[bound] = Modref(dotted)
                continue
            if stmt.level == 0 and module in _module_prefixes():
                continue  # code under test, not a path
            other = self._local_module(mod, module, stmt.level)
            if other is None:
                continue
            if alias.name in other.env:
                env[bound] = other.env[alias.name]
            elif (
                alias.name in other.funcs
                and _is_fixture(other.funcs[alias.name])
                and self._fixture(other, alias.name) is not None
            ):
                env[bound] = other.fixtures[alias.name]
            elif alias.name in other.funcs:
                env[bound] = (other, other.funcs[alias.name])

    # -- functions --------------------------------------------------------

    def _param_names(self, func: ast.FunctionDef | ast.AsyncFunctionDef) -> list[str]:
        a = func.args
        return [x.arg for x in [*a.posonlyargs, *a.args, *a.kwonlyargs]]

    def _fixture_chain(self, mod: Module) -> list[Module]:
        chain = [mod]
        directory = list(mod.parts[:-1])
        while directory:
            rel = "/".join([*directory, "conftest.py"])
            if rel != mod.rel and self._exists(rel):
                other = self.module(rel)
                if other is not None:
                    chain.append(other)
            directory.pop()
        return chain

    # -- fixtures ---------------------------------------------------------

    def _fixture_def(self, mod: Module, name: str) -> Module | None:
        """The module defining the fixture ``name`` that a function in ``mod`` receives: the nearest, as pytest
        resolves it."""
        for owner in self._fixture_chain(mod):
            func = owner.funcs.get(name)
            if func is not None and _is_fixture(func):
                return owner
        return None

    def _fixture(self, owner: Module, name: str) -> object | None:
        """The value of ``owner``'s fixture ``name``, evaluated when a scanned function first requests it.

        Story 124.2: the fixture's body runs where it is requested, so its reads, and those of the fixtures it requests,
        count in the half whose module requests it, over the params that half runs (``_selected_params``)."""
        if name in owner.fixtures:
            return owner.fixtures[name]
        func = owner.funcs[name]
        owner.fixtures[name] = None  # a fixture reached again while it is evaluated gets no value
        self._function(func, dict(owner.env), owner)
        value = None
        for request in self._selected_params(func, owner.env, owner):
            value = self._call_function(func, owner, request)
            if value is not None:
                break
        owner.fixtures[name] = value
        return value

    def _fixture_params(
        self, func: ast.FunctionDef | ast.AsyncFunctionDef, env: Mapping[str, object], mod: Module
    ) -> list[tuple[object | None, bool]] | None:
        """A parametrized fixture's params, each with whether its ``pytest.param(..., marks=...)`` names ``live_tree``;
        None for a fixture without ``params=`` (the fixture-param twin of ``_parametrized``)."""
        for dec in func.decorator_list:
            if not isinstance(dec, ast.Call):
                continue
            for kw in dec.keywords:
                if kw.arg != "params":
                    continue
                if not isinstance(kw.value, (ast.List, ast.Tuple)):
                    return [(None, False)]  # params the scan cannot list: one param, its value unknown, unmarked
                params: list[tuple[object | None, bool]] = []
                for elt in kw.value.elts:
                    if isinstance(elt, ast.Call) and _dotted_name(elt.func).split(".")[-1] == "param":
                        value = self.ev(elt.args[0], env, mod) if elt.args else None
                        marked = any(kw2.arg == "marks" and _names_live_tree(kw2.value) for kw2 in elt.keywords)
                        params.append((value, marked))
                    else:
                        params.append((self.ev(elt, env, mod), False))
                return params
        return None

    def _selected_params(
        self, func: ast.FunctionDef | ast.AsyncFunctionDef, env: Mapping[str, object], mod: Module
    ) -> list[dict[str, object]]:
        """The ``request`` binding of each param this half runs a fixture with (``[{}]``: a function that is no
        parametrized fixture). A split suite's package half skips a param marked ``live_tree``: pytest deselects it
        under ``-m "not live_tree"``, so only the live-tree half runs it and only that half counts its reads."""
        params = self._fixture_params(func, env, mod) if _is_fixture(func) else None
        if params is None:
            return [{}]
        return [
            {"request": _Request(_ParamValue(value) if isinstance(value, str) else None)}
            for value, live in params
            if not (live and self.package_half)
        ]

    def requests_a_live_param(self, rel: str) -> bool:
        """Does a function in ``rel`` request, directly or through the fixtures it requests, or does an autouse fixture
        above it carry, a fixture param marked ``live_tree``? pytest then runs that test, with that param, in the
        live-tree half (Story 124.2)."""
        mod = self.module(rel)
        if mod is None:
            return False
        frontier: list[tuple[Module, str]] = [
            (mod, name) for func in mod.funcs.values() if not _is_fixture(func) for name in self._param_names(func)
        ]
        frontier += [
            (owner, name)
            for owner in self._fixture_chain(mod)
            for name, func in owner.funcs.items()
            if _is_autouse(func)
        ]
        frontier += [(mod, name) for name in _used_fixtures(mod.tree)]
        seen: set[tuple[str, str]] = set()
        while frontier:
            where, name = frontier.pop()
            owner = self._fixture_def(where, name)
            if owner is None or (owner.rel, name) in seen:
                continue
            seen.add((owner.rel, name))
            func = owner.funcs[name]
            if any(live for _, live in self._fixture_params(func, owner.env, owner) or []):
                return True
            frontier += [(owner, param) for param in self._param_names(func)]
        return False

    # -- functions --------------------------------------------------------

    def _function(self, func: ast.FunctionDef | ast.AsyncFunctionDef, env: dict[str, object], mod: Module) -> None:
        for dec in func.decorator_list:
            self.visit(dec, env, mod, func)
        for request in self._selected_params(func, env, mod):
            self._function_body(func, env, mod, request)

    def _function_body(
        self,
        func: ast.FunctionDef | ast.AsyncFunctionDef,
        env: dict[str, object],
        mod: Module,
        request: Mapping[str, object],
    ) -> None:
        scope = dict(env)
        params = self._param_names(func)
        bound: dict[str, list[object]] = {}
        for name in params:
            scope.pop(name, None)
            if name in ("self", "cls"):
                continue
            owner = self._fixture_def(mod, name)
            if owner is not None:
                value = self._fixture(owner, name)
                if value is not None:
                    bound[name] = [value]
        for name, values in self._parametrized(func, env, mod).items():
            if name in params:
                bound[name] = values
        names = list(bound)
        combos: list[dict[str, object]] = [dict(request)]
        for name in names:
            combos = [{**c, name: v} for c in combos for v in bound[name][:12]][:48]
        for combo in combos:
            local = {**scope, **combo}
            self._bind_statements(func.body, local, mod, record=True)

    def _parametrized(
        self, func: ast.FunctionDef | ast.AsyncFunctionDef, env: dict[str, object], mod: Module
    ) -> dict[str, list[object]]:
        out: dict[str, list[object]] = {}
        for dec in func.decorator_list:
            if not (
                isinstance(dec, ast.Call) and getattr(dec.func, "attr", "") == "parametrize" and len(dec.args) >= 2
            ):
                continue
            names_node = dec.args[0]
            if not (isinstance(names_node, ast.Constant) and isinstance(names_node.value, str)):
                continue
            names = [n.strip() for n in names_node.value.split(",")]
            values = self.ev(dec.args[1], env, mod)
            if not isinstance(values, (list, tuple)):
                continue
            if len(names) == 1:
                out[names[0]] = [v for v in values if isinstance(v, (str, V))]
            else:
                for i, name in enumerate(names):
                    column = [v[i] for v in values if isinstance(v, tuple) and len(v) == len(names)]
                    out[name] = [c for c in column if isinstance(c, (str, V))]
        return {k: v for k, v in out.items() if v}

    def _call_function(
        self,
        func: ast.FunctionDef | ast.AsyncFunctionDef,
        mod: Module,
        bound: Mapping[str, object],
    ) -> object | None:
        """The path or string a helper (or fixture) returns for these argument values, when it is one.

        A result the depth limit cut short is not cached (Story 124.2): the same call made from a shallower frame is
        evaluated again, so which caller reaches a helper first does not decide what the scan finds."""
        key = (mod.rel, func.lineno, tuple(sorted((k, repr(v)) for k, v in bound.items())))
        if key in self._returns:
            return self._returns[key]
        if mod._depth > 4:
            self._cut = True
            return None
        self._returns[key] = None
        mod._depth += 1
        outer_cut, self._cut = self._cut, False
        try:
            scope = dict(mod.env)
            for name in self._param_names(func):
                scope.pop(name, None)
            scope.update(bound)
            self._bind_statements(func.body, scope, mod, record=False)
            result = None
            for node in ast.walk(func):
                if isinstance(node, ast.Return) and node.value is not None:
                    value = self.ev(node.value, scope, mod)
                    if value is not None:
                        result = value
                        break
            if self._cut:
                del self._returns[key]
            else:
                self._returns[key] = result
            return result
        finally:
            self._cut = self._cut or outer_cut
            mod._depth -= 1

    def _resolve_function(
        self, func: ast.expr, env: Mapping[str, object], mod: Module
    ) -> tuple[Module, ast.FunctionDef | ast.AsyncFunctionDef] | None:
        if not isinstance(func, ast.Name):
            return None
        bound = env.get(func.id)
        if (
            isinstance(bound, tuple)
            and len(bound) == 2
            and isinstance(bound[1], (ast.FunctionDef, ast.AsyncFunctionDef))
        ):
            return bound[0], bound[1]
        if bound is None or bound is _UNBOUND:
            local = mod.funcs.get(func.id)
            if local is not None and not _is_fixture(local):
                return mod, local
        return None

    def _bind_arguments(
        self, func: ast.FunctionDef | ast.AsyncFunctionDef, call: ast.Call, env: Mapping[str, object], mod: Module
    ) -> dict[str, object]:
        params = self._param_names(func)
        out: dict[str, object] = {}
        for name, arg in zip(params, call.args, strict=False):
            value = self.ev(arg, env, mod)
            if value is not None:
                out[name] = value
        for kw in call.keywords:
            if kw.arg in params:
                value = self.ev(kw.value, env, mod)
                if value is not None and kw.arg is not None:
                    out[kw.arg] = value
        return out

    def _inline_call(self, node: ast.Call, env: dict[str, object], mod: Module) -> bool:
        """Follow a call into a helper the test module owns, so the reads inside it are seen."""
        target = self._resolve_function(node.func, env, mod)
        if target is None:
            return False
        owner, func = target
        bound = self._bind_arguments(func, node, env, mod)
        key = (owner.rel, func.lineno, tuple(sorted((k, repr(v)) for k, v in bound.items())))
        if key in self._inlined or self._inline_depth >= 3:
            return True
        self._inlined.add(key)
        self._inline_depth += 1
        try:
            scope = dict(owner.env)
            for name in self._param_names(func):
                scope.pop(name, None)
            scope.update(bound)
            self._bind_statements(func.body, scope, owner, record=True)
        finally:
            self._inline_depth -= 1
        return True

    # -- loops ------------------------------------------------------------

    def _iterations(
        self, target: ast.expr, iterable: ast.expr, env: dict[str, object], mod: Module
    ) -> list[dict[str, object]]:
        values = self.ev(iterable, env, mod)
        if not isinstance(values, (list, tuple)) or not values:
            return [{} if not isinstance(target, ast.Name) else {target.id: _UNBOUND}]
        out: list[dict[str, object]] = []
        for item in values[:40]:
            if isinstance(target, ast.Name):
                out.append({target.id: item})
            elif isinstance(target, ast.Tuple) and isinstance(item, tuple) and len(item) == len(target.elts):
                out.append({t.id: v for t, v in zip(target.elts, item, strict=True) if isinstance(t, ast.Name)})
            else:
                out.append({})
        return out or [{}]

    # -- evaluation -------------------------------------------------------

    def ev(self, node: ast.expr | None, env: Mapping[str, object], mod: Module) -> object | None:
        value = self._ev(node, env, mod)
        return None if value is _UNBOUND else value

    def _ev(self, node: ast.expr | None, env: Mapping[str, object], mod: Module) -> object | None:
        if node is None:
            return None
        if isinstance(node, ast.Constant):
            return node.value if isinstance(node.value, str) else None
        if isinstance(node, ast.Name):
            if node.id == "__file__":
                return V(mod.parts)
            return env.get(node.id)
        if isinstance(node, ast.JoinedStr):
            pieces: list[str] = []
            for part in node.values:
                if isinstance(part, ast.Constant):
                    pieces.append(str(part.value))
                elif isinstance(part, ast.FormattedValue):
                    inner = self.ev(part.value, env, mod)
                    if not isinstance(inner, str):
                        return None
                    pieces.append(inner)
            return "".join(pieces)
        if isinstance(node, (ast.List, ast.Tuple, ast.Set)):
            items = [self.ev(e, env, mod) for e in node.elts]
            if any(i is None for i in items):
                return None
            return tuple(items) if isinstance(node, ast.Tuple) else list(items)
        if isinstance(node, ast.BinOp):
            if isinstance(node.op, ast.Div):
                left = self.ev(node.left, env, mod)
                if isinstance(left, V):
                    right = self._ev(node.right, env, mod)
                    if isinstance(right, str):
                        return _extend(left, _split_segments(right))
                    if isinstance(right, V) and not right.rooted:
                        return _extend(left, right.parts)
                    return V((*left.parts, WILD), left.rooted)
                return None
            if isinstance(node.op, ast.Add):
                a, b = self.ev(node.left, env, mod), self.ev(node.right, env, mod)
                if isinstance(a, str) and isinstance(b, str):
                    return a + b
                if isinstance(a, list) and isinstance(b, list):
                    return a + b
                return None
            return None
        if isinstance(node, ast.Attribute):
            return self._attribute(node, env, mod)
        if isinstance(node, ast.Subscript):
            base = node.value
            index = node.slice
            if (
                isinstance(base, ast.Attribute)
                and base.attr == "parents"
                and isinstance(index, ast.Constant)
                and isinstance(index.value, int)
                and index.value >= 0
            ):
                path = self.ev(base.value, env, mod)
                if isinstance(path, V) and index.value + 1 <= len(path.parts):
                    return V(path.parts[: len(path.parts) - index.value - 1], path.rooted)
                return None
            seq = self.ev(base, env, mod)
            if isinstance(seq, list) and isinstance(index, ast.Constant) and isinstance(index.value, int):
                try:
                    return seq[index.value]
                except IndexError:
                    return None
            return None
        if isinstance(node, ast.Call):
            return self._call(node, env, mod)
        return None

    def _attribute(self, node: ast.Attribute, env: Mapping[str, object], mod: Module) -> object | None:
        base = self.ev(node.value, env, mod)
        if isinstance(base, _Request):
            return base.param if node.attr == "param" else None
        if isinstance(base, V):
            if node.attr == "parent":
                if base.parts:
                    return V(base.parts[:-1], base.rooted)
                return None
            if node.attr == "name" and base.parts and WILD not in base.parts[-1:]:
                return base.parts[-1]
            return None
        if isinstance(base, Modref):
            if node.attr == "__file__":
                file = _module_index().get(base.dotted)
                return V(tuple(file.split("/"))) if file else None
            dotted = f"{base.dotted}.{node.attr}"
            return Modref(dotted) if dotted in _module_prefixes() else None
        return None

    def _call(self, node: ast.Call, env: Mapping[str, object], mod: Module) -> object | None:
        func = node.func
        args = [self.ev(a, env, mod) for a in node.args]
        if isinstance(func, ast.Name):
            if func.id in mod.path_names:
                return self._path_ctor(node, args)
            if func.id in ("str", "fspath") and len(args) == 1 and isinstance(args[0], (V, str)):
                return args[0]
            target = self._resolve_function(func, env, mod)
            if target is not None:
                owner, helper = target
                return self._call_function(helper, owner, self._bind_arguments(helper, node, env, mod))
            return None
        if isinstance(func, ast.Attribute):
            owner_node = func.value
            attr = func.attr
            dotted = _dotted_name(func)
            if dotted in ("os.fspath", "os.path.abspath", "os.path.realpath", "os.path.normpath", "os.path.expanduser"):
                return args[0] if len(args) == 1 and isinstance(args[0], (V, str)) else None
            if dotted == "os.path.dirname" and len(args) == 1 and isinstance(args[0], V):
                a0 = args[0]
                return V(a0.parts[:-1], a0.rooted) if a0.parts else None
            if dotted == "os.path.join" and args and all(isinstance(a, (V, str)) for a in args):
                head = args[0]
                base = head if isinstance(head, V) else V(tuple(_split_segments(str(head))), False)
                return _extend(base, [s for a in args[1:] if isinstance(a, str) for s in _split_segments(a)])
            if dotted == "importlib.import_module" and node.args and isinstance(args[0], str):
                return Modref(args[0]) if args[0] in _module_prefixes() else None
            if dotted in ("pathlib.Path", "pathlib.PurePath"):
                return self._path_ctor(node, args)
            base = self.ev(owner_node, env, mod)
            if isinstance(base, V):
                if attr in ("resolve", "absolute", "expanduser", "as_posix"):
                    return base
                if attr == "joinpath":
                    out: V | None = base
                    for a in args:
                        if out is None:
                            return None
                        out = (
                            _extend(out, _split_segments(a))
                            if isinstance(a, str)
                            else V((*out.parts, WILD), out.rooted)
                        )
                    return out
            return None
        return None

    def _path_ctor(self, node: ast.Call, args: list[object]) -> V | None:
        if not args:
            return None
        head = args[0]
        if isinstance(head, V):
            out: V | None = head
        elif isinstance(head, str):
            if head.startswith("/") or head.startswith("~"):
                return None
            out = V(tuple(_split_segments(head)), False)
        else:
            return None
        for a in args[1:]:
            if out is None:
                return None
            out = _extend(out, _split_segments(a)) if isinstance(a, str) else V((*out.parts, WILD), out.rooted)
        return out

    # -- visiting ---------------------------------------------------------

    def visit(self, node: ast.AST, env: dict[str, object], mod: Module, parent: ast.AST | None) -> None:
        if isinstance(node, ast.expr) and not isinstance(node, (ast.Constant, ast.Lambda)):
            if isinstance(node, (ast.ListComp, ast.SetComp, ast.GeneratorExp, ast.DictComp)):
                self._comprehension(node, env, mod)
                return
            value = self.ev(node, env, mod)
            if isinstance(value, V):
                self._record(value, mod, parent)
                return
            if isinstance(node, ast.Call) and self._record_glob(node, env, mod):
                return
            if isinstance(node, ast.Call) and self._inline_call(node, env, mod):
                for arg in node.args:
                    self.visit(arg, env, mod, None)  # the helper's own body decides what the argument reaches
                for kw in node.keywords:
                    self.visit(kw.value, env, mod, None)
                return
            if isinstance(value, (list, tuple)):
                self._record_container(value, mod)
        for child in ast.iter_child_nodes(node):
            self.visit(child, env, mod, node)

    def _record_glob(self, node: ast.Call, env: dict[str, object], mod: Module) -> bool:
        """``base.glob("a/*/b.md")`` reads ``base/a/*/b.md``; ``rglob`` and ``**`` read ``base`` itself."""
        func = node.func
        if not (isinstance(func, ast.Attribute) and func.attr in ("glob", "rglob") and node.args):
            return False
        base = self.ev(func.value, env, mod)
        pattern = self.ev(node.args[0], env, mod)
        if not (isinstance(base, V) and base.rooted and isinstance(pattern, str)):
            return False
        segments: list[str] = []
        if func.attr == "glob":
            for seg in _split_segments(pattern):
                if seg == "**":
                    break
                segments.append(seg)
            segments = segments if segments and segments[-1] != "**" else segments
        extended = V((*base.parts, *segments), True)
        if not base.parts:
            self.handoffs.add(mod.rel)
        self._record(extended, mod, None)
        return True

    def _comprehension(self, node: ast.AST, env: dict[str, object], mod: Module) -> None:
        generators: list[ast.comprehension] = getattr(node, "generators", [])

        def walk(i: int, scope: dict[str, object]) -> None:
            if i == len(generators):
                elts = [node.key, node.value] if isinstance(node, ast.DictComp) else [getattr(node, "elt")]
                for e in elts:
                    self.visit(e, scope, mod, node)
                return
            gen = generators[i]
            self.visit(gen.iter, scope, mod, node)
            for bound in self._iterations(gen.target, gen.iter, scope, mod):
                inner = {**scope, **bound}
                for cond in gen.ifs:
                    self.visit(cond, inner, mod, node)
                walk(i + 1, inner)

        walk(0, dict(env))

    def _record_container(self, value: object, mod: Module) -> None:
        if isinstance(value, V):
            if value.parts:
                self._record(value, mod, None)
        elif isinstance(value, (list, tuple)):
            for item in value:
                self._record_container(item, mod)

    # -- recording --------------------------------------------------------

    def _record(self, value: V, mod: Module, parent: ast.AST | None) -> None:
        if not value.rooted or _is_plumbing(parent):
            return
        if isinstance(parent, ast.Attribute) and parent.attr == "is_dir":
            return  # a directory's existence is a root-finding probe, not a read of what is under it
        parts = list(value.parts)
        if not parts:
            if self._is_handoff(parent):
                self.handoffs.add(mod.rel)
            return
        while parts and parts[-1] == WILD:
            parts.pop()
        if not parts or parts[0] == WILD:
            return
        self._add_read(tuple(parts), mod.rel)

    @staticmethod
    def _is_handoff(parent: ast.AST | None) -> bool:
        if parent is None:
            return False
        if isinstance(parent, ast.Attribute):
            return parent.attr in ("glob", "rglob", "iterdir")
        return isinstance(parent, (ast.Call, ast.keyword, ast.List, ast.Tuple, ast.Dict, ast.Starred))

    def _add_read(self, parts: tuple[str, ...], source: str) -> None:
        joined = "/".join(parts)
        if self.package_dir and (joined == self.package_dir or joined.startswith(self.package_dir + "/")):
            return
        src_parts = tuple(source.split("/"))
        if self.package_dir and not _within(source, self.package_dir) and parts == src_parts[: len(parts)]:
            return  # an outside test's own directory chain: import-path plumbing, not a read
        if representative(parts) is None:
            return
        self.reads[parts].add(source)

    # -- strings ----------------------------------------------------------

    def scan_strings(self, mod: Module) -> None:
        docstrings: set[int] = set()
        for node in ast.walk(mod.tree):
            if isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
                body = node.body
                if body and isinstance(body[0], ast.Expr) and isinstance(body[0].value, ast.Constant):
                    docstrings.add(id(body[0].value))
            if (
                isinstance(node, ast.BinOp)
                and isinstance(node.op, ast.Div)
                and isinstance(node.right, ast.Constant)
                and not (isinstance(node.left, ast.Constant) and isinstance(node.left.value, str))
            ):
                # ``base / "a/b"`` joins onto some other root (a tmp_path, a fixture repo); the
                # evaluator already resolves the ones that join onto the repository root
                docstrings.add(id(node.right))
            if isinstance(node, ast.Call) and _dotted_name(node.func).endswith("parametrize"):
                # a parametrize table holds case labels handed to the code under test, not reads
                docstrings.update(id(n) for n in ast.walk(node))
        for node in ast.walk(mod.tree):
            if not (isinstance(node, ast.Constant) and isinstance(node.value, str)) or id(node) in docstrings:
                continue
            text = node.value.strip()
            if not text or any(c in text for c in " \t\n*?[]{}$:\"'`<>|=,;") or text.startswith(("/", "~", "..")):
                continue
            segments = _split_segments(text)
            if len(segments) < 2 or ".." in segments:
                continue
            joined = "/".join(segments)
            if len(segments) < 3 and joined not in _tracked_set():
                continue  # a one- or two-segment directory name is a label (``docs/dreams``), not a read
            if representative(tuple(segments)) is not None:
                self._add_read(tuple(segments), mod.rel)

    def scan(self, rel: str) -> None:
        mod = self.module(rel)
        if mod is None:
            return
        for owner in self._fixture_chain(mod):  # an autouse fixture runs for every test under it, requested or not
            for name, func in list(owner.funcs.items()):
                if _is_autouse(func):
                    self._fixture(owner, name)
        for name in _used_fixtures(mod.tree):
            owner = self._fixture_def(mod, name)
            if owner is not None:
                self._fixture(owner, name)
        for stmt in mod.tree.body:
            self._scan_top(stmt, mod)
        self.scan_strings(mod)

    def _scan_top(self, stmt: ast.stmt, mod: Module) -> None:
        env = dict(mod.env)
        if isinstance(stmt, (ast.FunctionDef, ast.AsyncFunctionDef)):
            if mod.parts[-1] == "conftest.py" and not stmt.name.startswith("pytest_"):
                return  # Story 124.2: a conftest's fixture counts where a module requests it, its helper where called
            self._function(stmt, env, mod)
        elif isinstance(stmt, ast.ClassDef):
            class_env = dict(env)
            for inner in stmt.body:
                if isinstance(inner, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    self._function(inner, class_env, mod)
                elif isinstance(inner, (ast.Assign, ast.AnnAssign)):
                    self._statement(inner, class_env, mod, record=True)
        else:
            self._statement(stmt, env, mod, record=True)


_PATH_MATH = frozenset({"relative_to", "is_relative_to", "samefile"})
_IMPORT_PATH_CALLS = frozenset({"sys.path.insert", "sys.path.append", "sys.path.extend", "monkeypatch.syspath_prepend"})


def _is_plumbing(parent: ast.AST | None) -> bool:
    """A path used only to do path arithmetic or to extend the import path is no read of its content."""
    if isinstance(parent, ast.Call):
        func = parent.func
        if isinstance(func, ast.Attribute) and func.attr in _PATH_MATH:
            return True
        return _dotted_name(func) in _IMPORT_PATH_CALLS
    return False


class _Unbound:
    def __repr__(self) -> str:  # pragma: no cover
        return "<unbound>"


_UNBOUND = _Unbound()


def _dotted_name(node: ast.AST) -> str:
    parts: list[str] = []
    while isinstance(node, ast.Attribute):
        parts.append(node.attr)
        node = node.value
    if isinstance(node, ast.Name):
        parts.append(node.id)
        return ".".join(reversed(parts))
    return ""


# ---------------------------------------------------------------------------
# The jobs: read from the workflow's ``jobs:`` and ``pixi.toml``, never a hand list
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Job:
    output: str  # the ``changes`` output name that gates it (``atlas``, ``testing_kit``)
    key: str  # the job id (``atlas-test``)
    package: str  # ``src/shared/packages/pyforge-<x>``: the job's own package
    tasks: tuple[tuple[str, str], ...]  # (pixi environment, task) of its ``pixi run`` steps


def workflow_document(workflow_text: str) -> dict:
    return yaml.safe_load(workflow_text)


# Story 124.2: the ``site`` environment holds the docs-site install (``npm ci`` in docs-site/) a job runs before its
# suite -- herald's live-tree half, whose built-site tests build Astro -- and no suite, so it names no job's package.
INSTALL_ENVIRONMENTS = frozenset({"site"})


def load_jobs(workflow_text: str) -> list[Job]:
    jobs: list[Job] = []
    for key, body in workflow_document(workflow_text)["jobs"].items():
        gate = _GATE.search(str(body.get("if", "")))
        if gate is None:
            continue
        tasks: list[tuple[str, str]] = []
        for step in body.get("steps", []):
            m = _PIXI_RUN.search(str(step.get("run", "")))
            if m and m.group(2) != "python":
                tasks.append((m.group(1), m.group(2)))
        if not tasks:
            continue  # the coverage gate jobs run the gate script alone (Story 117.4); they collect no test
        envs = {env for env, _ in tasks if env not in INSTALL_ENVIRONMENTS}
        assert len(envs) == 1, f"{key} runs tasks in {envs}; expected exactly one suite pixi environment"
        jobs.append(Job(gate.group(1), key, f"{PACKAGES}/{next(iter(envs))}", tuple(tasks)))
    return jobs


def _task_definition(pixi: Mapping, env: str, task: str) -> Mapping | None:
    features = pixi.get("feature", {})
    if task in features.get(env, {}).get("tasks", {}):
        return features[env]["tasks"][task]
    for feature in features.values():
        if task in feature.get("tasks", {}):
            return feature["tasks"][task]
    return pixi.get("tasks", {}).get(task)


def task_commands(pixi: Mapping, env: str, task: str, _seen: frozenset[str] = frozenset()) -> list[str]:
    """The ``cmd`` text of a task and of everything it ``depends-on``."""
    if task in _seen:
        return []
    definition = _task_definition(pixi, env, task) or {}
    cmd = definition.get("cmd", "")
    commands = [" ".join(cmd) if isinstance(cmd, list) else str(cmd)]
    for dep in definition.get("depends-on", []):
        name, dep_env = (dep, env) if isinstance(dep, str) else (dep["task"], dep.get("environment", env))
        commands.extend(task_commands(pixi, dep_env, name, _seen | {task}))
    return commands


def task_paths(pixi: Mapping, job: Job) -> list[str]:
    """Every tracked path named on a job's task command lines (pytest targets, the recipe a smoke builds)."""
    found: list[str] = []
    for env, task in job.tasks:
        for command in task_commands(pixi, env, task):
            for segment in re.split(r"&&|\|\||;", command):
                try:
                    tokens = shlex.split(segment)
                except ValueError:
                    continue
                for token in tokens:
                    if token.startswith("-") or "/" not in token:
                        continue
                    # Story 164.9: a task that names a path below a harness link runs the tracked file it reaches.
                    token = real_path(token.rstrip("/"))
                    if token in _tracked_set() or token in _tracked_dirs():
                        found.append(token)
    return sorted(set(found))


@functools.cache
def _live_tree_marked(rel: str) -> bool:
    """Does the module carry ``pytestmark = pytest.mark.live_tree`` (alone or in a list) at module level?"""
    try:
        tree = ast.parse((repo_root() / rel).read_text(encoding="utf-8"))
    except OSError, SyntaxError:
        return False
    for node in tree.body:
        if not isinstance(node, ast.Assign):
            continue
        if not any(isinstance(target, ast.Name) and target.id == "pytestmark" for target in node.targets):
            continue
        return _names_live_tree(node.value)
    return False


def job_test_files(job: Job, paths: Iterable[str]) -> list[str]:
    files: set[str] = set()
    for path in [f"{job.package}/tests", *paths]:
        if path.endswith(".py") and path in _tracked_set():
            files.add(path)
        else:
            prefix = path.rstrip("/") + "/"
            files.update(p for p in tracked_files() if p.startswith(prefix) and p.endswith(".py"))
    return sorted(files)


@dataclass
class JobReads:
    reads: dict[tuple[str, ...], set[str]] = field(default_factory=dict)  # path pattern -> reading files
    handoffs: set[str] = field(default_factory=set)  # test files handing the bare repo root to code


def _within(path: str, package: str) -> bool:
    return path == package or path.startswith(package + "/")


def _collected(rel: str) -> bool:
    """pytest collects test modules and loads ``conftest.py``; any other module under ``tests/`` is a helper they import."""
    name = rel.rsplit("/", 1)[-1]
    return name == "conftest.py" or name.startswith("test_") or name.endswith("_test.py")


@functools.cache
def _imported_names(rel: str) -> frozenset[str]:
    """Every module name segment a file's imports carry (``import a.b``, ``from a import b``, ``from . import c``)."""
    try:
        tree = ast.parse((repo_root() / rel).read_text(encoding="utf-8"))
    except OSError, SyntaxError, UnicodeDecodeError, ValueError:
        return frozenset()
    names: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                names.update(alias.name.split("."))
        elif isinstance(node, ast.ImportFrom):
            names.update((node.module or "").split("."))
            names.update(alias.name for alias in node.names)
    return frozenset(names)


def half_modules(job: Job, files: Sequence[str], *, live_job: bool) -> list[str]:
    """The modules one half of a split suite runs (Story 117.4; Story 124.2 for helpers and outside modules).

    Inside the package, a test module, or a helper module (neither a test module nor a ``conftest.py``) that
    carries the marker itself, runs in the half its ``live_tree`` marker names; an unmarked helper runs where a
    module of that half imports it, directly or through another helper, and one nothing collected imports stays in
    the package half. A module outside the package is on the half's own pixi command line (the atlas quartet,
    ``scripts/tests``, CFE's parity test), which collects it whole, so the half that names it scans it.

    A ``conftest.py`` is loaded by both halves. Its module-level statements count in every half that has a module
    under its directory: each scanned module loads the conftests above it (``Scanner._fixture_chain``). A fixture
    runs where it is requested (Story 124.2): its body, the fixtures it requests and the helpers it calls count in
    the half whose module requests it (an autouse fixture: every module under it), and a conftest helper a module
    calls counts in that module's half. The package half of a split suite runs a fixture without its params marked
    ``live_tree``, which pytest deselects under ``-m "not live_tree"``, and where the fixture compares
    ``request.param`` with a constant the scan follows the branch that param takes. The live-tree half runs every
    param, and ``derive_reads`` also scans there a package-half module whose test requests such a param
    (``Scanner.requests_a_live_param``), since pytest runs that test with that param in the live-tree half. So a
    read only a marked param reaches counts in the live-tree half only (scribe's ``tests/unit/conftest.py``, its
    ``graph_store_factory`` postgres param). The conftest's own whole-file scan (its hooks, its module-level
    statements, its string literals) is placed here like a module's. ``pytest`` ignores a conftest's ``pytestmark``,
    so here the line is a declaration only: it sends the whole-file scan to the live-tree half. Core's
    ``tests/meta/conftest.py`` (Story 117.1) and steward's ``tests/integration/conftest.py`` (Story 117.4) carry
    it. An unmarked conftest's whole-file scan stays in the package half, so an outside read in its hooks or its
    literals always reds the package-half check, and a hook in a marked conftest that reads outside the package is
    credited to the live half only."""
    inside = [rel for rel in files if _within(rel, job.package)]
    chosen = [rel for rel in files if not _within(rel, job.package)]
    by_marker = [rel for rel in inside if _collected(rel) or _live_tree_marked(rel)]
    chosen += [rel for rel in by_marker if _live_tree_marked(rel) == live_job]
    helpers = {rel: rel.rsplit("/", 1)[-1].removesuffix(".py") for rel in inside if rel not in by_marker}
    importers = [rel for rel in inside if _collected(rel)]
    imported_anywhere = {stem for rel in importers for stem in helpers.values() if stem in _imported_names(rel)}
    reached: set[str] = set()
    frontier = list(chosen)
    while frontier:
        names = _imported_names(frontier.pop())
        for helper, stem in helpers.items():
            if helper not in reached and stem in names:
                reached.add(helper)
                frontier.append(helper)
    if not live_job:
        reached |= {helper for helper, stem in helpers.items() if stem not in imported_anywhere}
    return sorted({*chosen, *reached})


def derive_reads(job: Job, pixi: Mapping) -> JobReads:
    """What the job's tests (and its pixi task lines) read: the static derivation."""
    paths = task_paths(pixi, job)
    live_job = job.output in LIVE_OUTPUTS
    split = job.output in LIVE_OUTPUTS | PACKAGE_OUTPUTS
    scanner = Scanner(job.package, package_half=split and not live_job)
    files = job_test_files(job, paths)
    modules = half_modules(job, files, live_job=live_job) if split else files
    if split and live_job:
        # Story 124.2: a package-half test that requests a fixture param marked live_tree runs, with that param, here
        modules += [
            rel
            for rel in half_modules(job, files, live_job=False)
            if rel not in modules
            and _within(rel, job.package)
            and _collected(rel)
            and not rel.endswith("/conftest.py")
            and scanner.requests_a_live_param(rel)
        ]
    for rel in modules:
        if rel == this_file_rel():  # its own literals are declarations and mutations, not reads
            continue
        scanner.scan(rel)
    reads: dict[tuple[str, ...], set[str]] = {k: set(v) for k, v in scanner.reads.items()}
    for path in paths:
        if not _within(path, job.package):
            reads.setdefault(tuple(path.split("/")), set()).add(f"pixi task of {job.key}")
    return JobReads(reads, set(scanner.handoffs))


STEWARD_OWN = "steward-live-test (this meta-test reads every suite's tests)"


def reads_to_json(reads: JobReads) -> str:
    """A job's reads as JSON: each path pattern with its sorted reading files, and the sorted handoff files."""
    return json.dumps(
        {
            "reads": [[list(key), sorted(files)] for key, files in reads.reads.items()],
            "handoffs": sorted(reads.handoffs),
        }
    )


def reads_from_json(text: str) -> JobReads:
    data = json.loads(text)
    return JobReads({tuple(key): set(files) for key, files in data["reads"]}, set(data["handoffs"]))


def _shared_dir() -> Path | None:
    """Story 117.26: the directory the run's xdist workers share the derivation in, or None outside xdist.

    ``PYTEST_XDIST_TESTRUNUID`` is one value for every worker of a run and a new one for each run, so two runs never
    read each other's derivation. The workers inherit one ``TMPDIR``.
    """
    run = os.environ.get("PYTEST_XDIST_TESTRUNUID")
    if not run or fcntl is None:
        return None
    shared = Path(tempfile.gettempdir()) / f"station-tests-trigger-map-{run}"
    shared.mkdir(exist_ok=True)
    return shared


def _worker_order(jobs: Sequence[Job]) -> list[Job]:
    """The jobs from an offset that differs per worker, so the workers start on different jobs and derive them at once."""
    worker = os.environ.get("PYTEST_XDIST_WORKER", "")
    count = max(int(os.environ.get("PYTEST_XDIST_WORKER_COUNT", "1") or "1"), 1)
    index = int(worker[2:]) if worker.startswith("gw") and worker[2:].isdigit() else 0
    start = (index * len(jobs)) // count
    return [*jobs[start:], *jobs[:start]]


def derive_shared(job: Job, pixi: Mapping, shared: Path, *, wait: bool = True) -> JobReads | None:
    """A job's reads, derived once in the run: the first worker to take the job's lock derives and writes them, and a
    worker that takes it later reads the file. The write is renamed into place, so a reader never sees half a file.
    With ``wait=False`` a job another worker holds is skipped (None), so the caller can take a free one meanwhile."""
    target = shared / f"{job.output}.json"
    with (shared / f"{job.output}.lock").open("w", encoding="utf-8") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX if wait else fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return None
        if target.is_file():
            return reads_from_json(target.read_text(encoding="utf-8"))
        reads = derive_reads(job, pixi)
        staging = target.with_name(f"{target.name}.{os.getpid()}.tmp")
        staging.write_text(reads_to_json(reads), encoding="utf-8")
        staging.replace(target)
        return reads


def derive_all(jobs: Sequence[Job], pixi: Mapping) -> dict[str, JobReads]:
    """Every job's reads: shared by the run's xdist workers when there are any (Story 117.26), else derived here."""
    shared = _shared_dir()
    if shared is None:
        return {job.output: derive_reads(job, pixi) for job in jobs}
    # A first pass derives every job no other worker holds and skips the rest; a second waits for those to be written.
    order = _worker_order(jobs)
    by_output: dict[str, JobReads] = {}
    for job in order:
        reads = derive_shared(job, pixi, shared, wait=False)
        if reads is not None:
            by_output[job.output] = reads
    for job in order:
        if job.output not in by_output:
            by_output[job.output] = derive_shared(job, pixi, shared)  # type: ignore[assignment]
    return {job.output: by_output[job.output] for job in jobs}


@functools.cache
def real_derivation() -> dict[str, JobReads]:
    pixi = tomllib.loads(pixi_toml_file().read_text(encoding="utf-8"))
    jobs = load_jobs(workflow_file().read_text(encoding="utf-8"))
    derived = derive_all(jobs, pixi)
    # Its own reads: this meta-test reads every suite's tests, so steward's live-tree list carries them -- a
    # station PR that adds an outside read runs steward-live-test, which runs this module (marked live_tree), and is
    # caught in that PR.
    own = derived["steward_live"].reads  # this meta-test is a live-tree module (its pytestmark)
    own.setdefault((*PACKAGES.split("/"), "pyforge-*", "tests"), set()).add(STEWARD_OWN)
    for job in jobs:
        for path in task_paths(pixi, job):
            if not _within(path, job.package):
                own.setdefault(tuple(path.split("/")), set()).add(STEWARD_OWN)
    for rel in (WORKFLOW_REL, "pixi.toml"):
        own.setdefault(tuple(rel.split("/")), set()).add(STEWARD_OWN)
    return derived


# ---------------------------------------------------------------------------
# Root handoffs: tests that give the bare repository root to the code under test
# ---------------------------------------------------------------------------
# A test that passes the repo root to a gatherer, a generator, ``subprocess.run`` or
# ``monkeypatch.chdir`` reads whatever that code reads, and a scan of the test cannot see it.
# Each such file is declared per job with the globs the code reads from the root and why. The
# derived set of handoff files must equal the declared keys (so a new live-tree test fails until
# it is declared, and a stale declaration fails too); every declared glob goes through the same
# fire check as a derived read. A declaration only adds inputs.

# The planning store is the program tree (Story 164.3's conversion); a project's README.md stays beside it
# (Story 165.5).
_PLAN = ("_bmad-output/program-pyforge/**", "_bmad-output/projects/*/README.md")
_PYTHON_TREES = ("src/**", "scripts/**", ".agents/scripts/**")

# group -> (globs the code under test reads from the root, why)
_H: dict[str, tuple[tuple[str, ...], str]] = {
    "GIT_PLATFORM_DIFF": (
        ("src/platform/**",),
        "changed_paths_since + pyforge_import_offenders diff src/platform against origin/main and read the changed files",
    ),
    "SKF_SKILL_TREE": (
        ("src/platform/**", ".claude/skills/**", "_bmad/skf/**"),
        "the required-skill-file check, unsanctioned_commits history and the platform import diff",
    ),
    "ATLAS_PACKAGING_DOCS": (
        ("docs/reference/**",),
        "the metrics CLI run from the root resolved its retired default output to the tracked prompt doc",
    ),
    "GITIGNORE_STATE": (
        (".gitignore",),
        "`git check-ignore` answers from the root's ignore rules",
    ),
    "GITIGNORE_SKILLS": (
        (".gitignore", ".claude/skills/**"),
        "`git check-ignore` / `git ls-files` over the skill tree answer from the root's ignore rules",
    ),
    "ATLAS_GIST_RECIPES": (
        ("recipes/**",),
        "the identity gist export classifies every recipe directory under repo_root/recipes",
    ),
    "DOCTOR_WHOLE_CHECK": (
        ("docs/dreams/**", "docs/governance/**", "archive/**", "pixi.toml", ".claude/skills/**", *_PLAN),
        "`doctor check <root>` runs every registered source over the live tree",
    ),
    "PYTHON_SOURCES": (_PYTHON_TREES, "env_hygiene discovers every python file under the root"),
    "ROSTER_COPY_SCAN": (
        (
            "**/*.py",
            "*.py",  # the root's two, which `**/*.py` does not match in preflight_ci
            ".agents/**",
            ".github/**",
            "_bmad/**",
            "docs/**",
            "docs-site/**",
            "scripts/**",
            "src/**",
            "tests/**",
        ),
        "the roster-copy scan reads every tracked *.py file (doctor Story 89.1), and the code and configuration under "
        "these folders, its TEXT_FOLDERS (doctor Story 89.5)",
    ),
    "BMAD_SUITE_PINS": (
        ("recipes/bmad-suite/suite-members.yaml", "pixi.toml", "_bmad/**"),
        "the bmad-method source reads the suite roster and the pixi floor from the root",
    ),
    "DOCTOR_BOARD": (
        (*_PLAN, "docs/dreams/**", "docs/governance/**", "docs/dashboard/**"),
        "the board gatherers read every spec, PRD and dream and the dashboard generator under the root",
    ),
    "DOCS_DIATAXIS": (
        ("docs/explanation/**", "docs/how-to/**"),
        "docs_shelf checks the named explanation and how-to pages under the root",
    ),
    "DOCTOR_FACTORY": (
        (*_PLAN, "pixi.toml"),
        "the factory source reads the marshal planning files and counts environments in pixi.toml",
    ),
    "DOCS_ALL": (
        ("docs/dreams/**", "docs/governance/**", "docs/how-to/**", "docs/reference/**", "docs/explanation/**"),
        "general_docs_consistency reads the documentation tree under the root",
    ),
    "HOME_PATH_CITATIONS": (
        (
            ".agents/skills/**",
            ".agents/memory/**",
            ".cursor/rules/**",
            "docs/404.md",
            "docs/MAP.md",
            "docs/_STYLE_GUIDE.md",
            "docs/index.md",
            "docs/map.yaml",
            "docs/campaigns/**",
            "docs/dashboard/**",
            "docs/dreams/**",
            "docs/explanation/**",
            "docs/foundry/**",
            "docs/governance/**",
            "docs/how-to/**",
            "docs/intake/**",
            "docs/reference/**",
            "docs/tutorials/**",
            "archive/**",
            "_bmad-output/program-pyforge/**",
            "AGENTS.md",
            "CLAUDE.md",
            "GEMINI.md",
            "README.md",
            ".github/copilot-instructions.md",
            "skills-lock.json",
        ),
        "doctor Story 86.2 (DOCTOR-CAP-111): home_path_citations lists the root's tracked files with `git ls-files -s` "
        "and reads the markup, TOML, YAML and JSON ones under the real skill tree, team memory, the Cursor rules, every "
        "folder of docs/ and its top-level pages, archive/ and the planning store, the root instruction files, and "
        "skills-lock.json (which names the vendored skills it leaves out)",
    ),
    "POLICY_ENFORCERS": (
        (
            "AGENTS.md",
            "docs/governance/**",
            "docs/dashboard/**",
            "scripts/detectors.py",
            "scripts/*_check.py",
            "scripts/ci_surface_gates.py",
            "src/shared/packages/pyforge-steward/tests/meta/test_object_store_seam_boundaries.py",
        ),
        "doctor Story 86.3 (DOCTOR-CAP-112): policy_enforcers reads AGENTS.md's Policy section, the map and the roster in "
        "docs/governance/, scripts/detectors.py (parsed, never imported) with the detector files its discovery globs "
        "name, and parses each test file a row of the map names",
    ),
    "DOCTOR_PLANNING_AND_DOCS": (
        (*_PLAN, "docs/dreams/**", "docs/governance/**", "archive/**", "recipes/*/recipe.yaml"),
        "the hygiene gatherer reads the sprint ledgers, dreams and recipes under the root",
    ),
    "DOCTOR_CHAIN": (
        (*_PLAN, "docs/dreams/**", "docs/governance/**", "archive/**", "recipes/*/recipe.yaml"),
        "the chain, one-chain and status-body gatherers read every dream, spec, ledger and recipe under the root",
    ),
    "PLANNING": (_PLAN, "the gatherer reads the planning artifacts of every project under the root"),
    "LIVE_PROOF_CATALOGUE": (
        (*_PLAN, "Containerfile", ".dockerignore"),
        "doctor Story 74.2 (spec-pyforge-doctor CAP-77): the catalogue guard reads doctor's live-proof catalogue and "
        "matches every row's surface glob against `git ls-files` at the root, so each tracked path a glob names is a "
        "read; the container row names the root Containerfile and .dockerignore (its other globs sit under scripts/ "
        "and src/, which the job's own reads fire)",
    ),
    "PRESENTATIONS": (
        ("presentations/**",),
        "the deck helpers read presentations/ (exports, Marp sources, the Modernist design system)",
    ),
    "DOCS_SITE": (
        ("docs-site/**",),
        "the docs-site checks list and read its tree from the root (herald Story 43.7 retired docsite/)",
    ),
    "DECK_CURRENCY": (
        (
            "scripts/deck_currency.py",
            "presentations/**",
            "docs/**",
            "docs-site/README.md",
            "_bmad-output/program-pyforge/**",
            "src/shared/packages/pyforge-*/pyproject.toml",
            ".gitignore",
        ),
        "herald Stories 67.4 and 67.7 (spec-pyforge-herald:CAP-65, CAP-66), as moved by Story 74.3: the currency check "
        "judges every deck and herald docs page from the root it is handed -- the roster, the capability id map, each "
        "station's console entry and, in the program store, its initiative ticket (the Spec's capabilities and "
        "markers), its contract.md and its ticket tree -- and git's tracked and ignored paths",
    ),
    "DECK_FACTS_ROOT": (
        (
            "scripts/deck_facts.py",
            "presentations/**",
            "docs/**",
            "archive/docs/dreams/**",
            "_bmad-output/program-pyforge/**",
            "pixi.lock",
            ".agents/skills/conda-forge-expert/SKILL.md",
            "src/shared/packages/pyforge-*/pyproject.toml",
            "recipes/**",
            ".agents/mcp/conda_forge_server.py",
            "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/factory.py",
        ),
        "herald Story 77.2 (HERALD-CAP-69): deck_facts.py --emit --root derives a deck's ledger from the root it is "
        "handed -- presentations/, the Dreams (live and archive/docs/dreams), the roster, the capability id map, the "
        "ticket tree, pixi.lock, the CFE skill version, each station package's pyproject, tracked recipes/ "
        "(git ls-files -- recipes), and the groundtruth inputs .agents/mcp/conda_forge_server.py and "
        "pyforge.doctor.sources.factory",
    ),
    "ROADMAP_STATUSES_ROOT": (
        (
            "scripts/docs_roadmap.py",
            "docs/governance/guild-roster.json",
            "docs/foundry/capability-id-map.yaml",
            "_bmad-output/program-pyforge/**",
        ),
        "herald Story 77.2 (HERALD-CAP-69): docs_roadmap.py --statuses --root reads the roster, the capability id map "
        "and every initiative's ticket tree from the root it is handed",
    ),
    "PLANNING_SPECS_TRACKED": (
        ("archive/_bmad-output/projects/*/planning-artifacts/specs/**",),
        "`git ls-files` at the root, then the tracked story specs' frontmatter; the conversion (Story 164.3) moved the "
        "story specs under archive/",
    ),
    "HARNESS_PROFILES": (
        ("_bmad-output/harness-profiles/*.toml",),
        "load_profiles overlays <root>/_bmad-output/harness-profiles/*.toml",
    ),
    "ADOPT_MANIFEST_TREE": (
        ("AGENTS.md", "CLAUDE.md", ".claude/**", ".cursor/**", ".gemini/**", ".github/copilot-instructions.md"),
        "run_adopt plans the instruction-surface files it would write into the root",
    ),
    "LIVE_KEYCLOAK": (
        ("src/platform/**",),
        "the live Keycloak login proof runs the platform stack from the root (skipped without the server)",
    ),
    "TEA_GENERATOR": (
        ("_bmad-output/program-pyforge/**", "src/shared/packages/pyforge-*/tests/**"),
        "the test-architecture generator's live-tree smoke reads every station's initiative and tests (marshal 139.16)",
    ),
    "ADOPTION_PIPELINE": (
        (
            *_PLAN,
            "recipes/bmad-suite/**",
            ".claude/skills/**",
            "_bmad/**",
            "pixi.toml",
            "pixi.lock",
            "skills-lock.json",
            "docs/governance/bmad-module-set.toml",
        ),
        "build_pipeline_truth_report walks the suite roster, installed skills and planning records, and the register's "
        "version cells are compared with the pixi lock, the skills lock and the module set (Story 173.3)",
    ),
    "BOOTSTRAP_INPUTS": (
        ("pixi.toml", ".pre-commit-config.yaml", ".github/workflows/*.yml", "docs/governance/machine-readiness.yaml"),
        "the bootstrap prerequisites and setup steps read the pixi floor, hooks and workflows from the root, and "
        "(Story 135.1) the prerequisite rows and remedies from the machine-readiness data file",
    ),
    "FIVE_TIER": (
        ("docs/dreams/**", "docs/governance/**", "AGENTS.md", *_PLAN),
        "the five-tier check reads dreams, governance and the planning tiers",
    ),
    "FRAMES": (
        ("docs/foundry/**", "docs/dreams/**", *_PLAN),
        "preflight_frames reads the foundry frames, dreams and specs",
    ),
    "CLASS_PATH": (
        (
            "pixi.toml",
            ".claude/skills/**",
            "_bmad/**",
            "recipes/bmad-suite/**",
            ".claude/settings.json",
            "docs/governance/bmad-module-set.toml",
        ),
        "probe_wired inspects the suite members' install class on the root, and the fresh-clone proof reads the rows of "
        "the module set (Story 173.3)",
    ),
    "PIXI_AND_WORKFLOWS": (
        ("pixi.toml", ".github/workflows/*.yml", ".pre-commit-config.yaml"),
        "the preflight scratch and suite-reduction code read pixi tasks and workflows from the root",
    ),
    "STEWARD_SESSION": (
        ("pixi.toml", "_bmad/**", ".claude/skills/**", "recipes/bmad-suite/**", ".pre-commit-config.yaml"),
        "the session start gatherers read the bmad estate and hooks from the root",
    ),
    "LEDGER_AND_ROSTER": (
        (
            "docs/foundry/capability-ledger.yaml",
            "docs/governance/**",
            "src/platform/config/flags.json",
            "src/platform/config/flag-overlays.json",
            *_PLAN,
        ),
        "the ledger detectors and the writer lock read the capability ledger, every live Spec, the sprint ledgers, "
        "the roster and the flag tree (the root of record) from the root",
    ),
    "CI_STATUS_CONSUMERS": (
        ("pixi.toml", "src/shared/packages/pyforge-steward/tests/**"),
        "Story 103.1 AC6: consumer subprocess proofs run pixi from the repo root; the checked-in master fixture lives under steward tests",
    ),
    # The planning store is the program tree and the ticket tree's script is v7's own (steward Stories 164.3 and 164.4).
    "TICKET_STORE": (
        ("_bmad-output/program-pyforge/**",),
        "ticket_tree.read_statuses and planning_store.initiative_dir read each initiative's ticket, tickets.toml, epic "
        "folders and ticket files under the program store at the root they are handed",
    ),
    "TICKET_STORE_AND_SCRIPT": (
        ("_bmad/method/scripts/**", "_bmad-output/program-pyforge/**"),
        "the test installs the checkout's tickets.py, with its folder, from the root it is handed into a built store "
        "and runs it, and reads the tracked program store through ticket_tree and planning_store",
    ),
    "BUILD_SESSION_RENDER": (
        ("_bmad/**", ".agents/skills/bmad-agent-dev/**"),
        "marshal Stories 139.9 and 141.1: render_session runs the root's _bmad/scripts/render_skill.py over "
        ".agents/skills/bmad-agent-dev with the tracked overrides under _bmad/custom",
    ),
    "STATION_POLICIES": (
        ("_bmad-output/program-pyforge/tickets/*/marshal-policy.toml",),
        "marshal Story 139.8: a station's policy sits in its initiative folder, which planning_store.initiative_dir "
        "names from the root it is handed",
    ),
}

ROOT_HANDOFF_INPUTS: dict[str, dict[str, tuple[tuple[str, ...], str]]] = {
    "core": {
        "src/shared/packages/pyforge-core/tests/unit/test_league_measure_reads_the_tracked_catalog.py": (
            ("_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/measure-catalog.md",),
            "marshal Story 117.1 (spec-pyforge-core:CAP-14): validate_measure_cite reads steward's tracked measure "
            "catalog from the root it is handed; the fold moved the catalog into the steward initiative's companions "
            "folder (steward Story 165.11)",
        ),
        "src/shared/packages/pyforge-core/tests/unit/test_ticket_tree_reads_the_tracked_store.py": (
            ("_bmad/method/scripts/**", "_bmad-output/program-pyforge/**"),
            "marshal Story 139.1 (spec-pyforge-core:CAP-17): ticket_tree runs the installed tickets.py on the tracked "
            "program store at the root it is handed",
        ),
    },
    "testing_kit_live": {
        "src/shared/packages/pyforge-testing-kit/tests/unit/test_ticket_store_runs_the_script.py": (
            ("_bmad/method/scripts/**",),
            "marshal Story 139.3 (spec-pyforge-testing-charter:CAP-8): install_tickets_script copies the installed "
            "tickets.py, with its folder, from the root it is handed into a built store",
        ),
    },
    "atlas_live": {
        "scripts/tests/test_conda_forge_packaging_inventory_operations_metrics.py": _H["ATLAS_PACKAGING_DOCS"],
        "src/shared/packages/pyforge-atlas/tests/integration/dashboard/test_identity_gist_markdown.py": _H[
            "ATLAS_GIST_RECIPES"
        ],
        "src/shared/packages/pyforge-atlas/tests/meta/test_planning_record.py": (
            (
                "_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/**",
                "_bmad/config.toml",
                "_bmad/custom/**",
                ".agents/skills/**",
            ),
            "steward Story 165.6: ticket_tree.read_statuses and the record's files are read from atlas's initiative "
            "folder at the root, git log and git show answer for the files a closed citation names, and the retired "
            "design-thinking skill's folder and override are looked for under .agents/skills and _bmad/custom",
        ),
        "src/shared/packages/pyforge-atlas/tests/unit/catalog/test_credential_scoping.py": _H["GITIGNORE_STATE"],
        # Story 30.1 AC1: `git ls-files` / `git check-ignore` prove the export left git.
        "src/shared/packages/pyforge-atlas/tests/unit/test_viz_export_artifact.py": _H["GITIGNORE_STATE"],
    },
    "doctor_live": {
        "src/shared/packages/pyforge-doctor/tests/meta/test_bmad_drift_tier3_marshal_shapes.py": (
            ("_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/**",),
            "doctor Story 83.8: read_statuses joins marshal's real ticket tree at the root to find the plan of a "
            "writer the shape scan cites",
        ),
        "src/shared/packages/pyforge-doctor/tests/meta/test_epics_status_tracks_the_ledger.py": _H["TICKET_STORE"],
        "src/shared/packages/pyforge-doctor/tests/meta/test_no_unheld_copy_of_a_roster_list.py": _H["ROSTER_COPY_SCAN"],
        "src/shared/packages/pyforge-doctor/tests/unit/test_check_speed_budget.py": _H["DOCTOR_WHOLE_CHECK"],
        # Doctor Story 78.3 (DOCTOR-CAP-103): the detectors-row node starts its child, through the crash
        # guard, at the root, and the child imports scripts/detectors.py from there.
        "src/shared/packages/pyforge-doctor/tests/unit/doctor_source_child.py": (
            ("scripts/detectors.py",),
            "doctor Story 78.3: run_source_child starts the detectors-row node's child at the root it is handed, and "
            "the child runs detectors-ci's own doctor-source path from scripts/detectors.py",
        ),
        "src/shared/packages/pyforge-doctor/tests/unit/test_live_checks_env_hygiene.py": _H["PYTHON_SOURCES"],
        "src/shared/packages/pyforge-doctor/tests/unit/test_live_hygiene_definitions.py": (
            ("_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/archive-v6/sprint-status-ledger.yaml",),
            "doctor Story 58.1 as restated by steward Story 165.6: planning_store.initiative_dir names doctor's "
            "initiative folder at the root, where the archived v6 sprint ledger is the fixture a predicate judges",
        ),
        # Doctor Story 57.3 (DOCTOR-CAP-94, DOCTOR-CAP-95,
        # DOCTOR-CAP-100): frozen-path-changed, capability-ledger and
        # writer-lock gather this checkout.
        "src/shared/packages/pyforge-doctor/tests/unit/test_live_cutover_ledger.py": _H["LEDGER_AND_ROSTER"],
        "src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_bmad_method.py": _H["BMAD_SUITE_PINS"],
        "src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_board.py": _H["DOCTOR_BOARD"],
        "src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_board_chain_layers_audit.py": _H[
            "DOCTOR_BOARD"
        ],
        "src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_chain_deferred_work.py": _H["DOCTOR_CHAIN"],
        "src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_chain_dreams_hygiene.py": _H["DOCTOR_CHAIN"],
        "src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_chain_due_for_verification.py": _H[
            "DOCTOR_CHAIN"
        ],
        "src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_chain_source_spec_resolution.py": _H[
            "DOCTOR_CHAIN"
        ],
        "src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_docs_shelf.py": _H["DOCS_DIATAXIS"],
        "src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_factory.py": _H["DOCTOR_FACTORY"],
        "src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_general_docs_consistency.py": _H["DOCS_ALL"],
        "src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_home_path_citations.py": _H[
            "HOME_PATH_CITATIONS"
        ],
        "src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_hygiene.py": _H["DOCTOR_PLANNING_AND_DOCS"],
        "src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_ledger.py": _H["TICKET_STORE"],
        "src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_live_proof_surfaces.py": _H[
            "LIVE_PROOF_CATALOGUE"
        ],
        "src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_one_chain.py": _H["DOCTOR_CHAIN"],
        "src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_one_chain_fold_complete.py": _H[
            "DOCTOR_CHAIN"
        ],
        "src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_one_chain_fr_arrows.py": _H["DOCTOR_CHAIN"],
        "src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_one_chain_standard.py": (
            (
                *_PLAN,
                ".agents/skills/**",
                ".claude/skills/**",
                "AGENTS.md",
                "CLAUDE.md",
                "_bmad/**",
                "archive/**",
                "docs/**",
                "pixi.toml",
                "scripts/**",
                "src/**",
            ),
            "doctor Story 89.3 (CHNSTN-CAP-9): the module resolves each path, skill and script the chain standard names "
            "against the checkout, so it reads whichever of these trees the page points into",
        ),
        "src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_policy_enforcers.py": _H["POLICY_ENFORCERS"],
        "src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_status_body_consistency.py": _H[
            "DOCTOR_CHAIN"
        ],
        "src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_status_body_open_questions.py": _H[
            "DOCTOR_CHAIN"
        ],
        "src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_status_body_promissory.py": _H["DOCTOR_CHAIN"],
        "src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_status_body_status_comment.py": _H[
            "DOCTOR_CHAIN"
        ],
        "src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_ticket_trace.py": _H[
            "TICKET_STORE_AND_SCRIPT"
        ],
    },
    "herald_live": {
        "src/shared/packages/pyforge-herald/tests/meta/test_deck_working_set.py": _H["PRESENTATIONS"],
        "src/shared/packages/pyforge-herald/tests/meta/test_dossier_cutover_claims.py": (
            (
                "_bmad-output/program-pyforge/**",
                "docs-site/src/content/dossier/dossier.yml",
                "docs/foundry/capability-ledger.yaml",
                "src/platform/config/flags.json",
                "src/shared/packages/django-herald/src/django_herald_portal/mcp_asgi.py",
            ),
            "herald Stories 51.2 and 74.2: the resolver reads the dossier, the flag tree, the capability ledger and "
            "django-herald's MCP server from the root it is handed, and each story or epic status from the ticket "
            "tree through ticket_tree and planning_store",
        ),
        "src/shared/packages/pyforge-herald/tests/meta/test_docs_site_imports_tracked.py": _H["DOCS_SITE"],
        "src/shared/packages/pyforge-herald/tests/meta/pages_astro.py": (
            ("docs-site/**",),
            "herald Story 59.1 (spec-pyforge-steward CAP-175): the build helper copies docs-site/'s sources from the "
            "root it is handed into each worker's build tree, and links the root's other entries for the build to read",
        ),
        "src/shared/packages/pyforge-herald/tests/meta/test_agent_surface_and_changes.py": _H["DECK_FACTS_ROOT"],
        "src/shared/packages/pyforge-herald/tests/meta/test_derived_dossier_and_facts.py": (
            (
                *_H["DECK_FACTS_ROOT"][0],
                *_H["ROADMAP_STATUSES_ROOT"][0],
                "docs-site/**",
            ),
            "herald Story 77.2 (HERALD-CAP-69): apply_derived_statuses and derived_facts_file hand the root to the "
            "dossier and herald-pages loaders, which run docs_roadmap.py --statuses and deck_facts.py --emit from that "
            "root; the tests also hand the same root to those two scripts directly",
        ),
        "src/shared/packages/pyforge-herald/tests/meta/test_one_generator.py": (
            ("docs-site/**", "docs/**", "presentations/**", ".github/workflows/**"),
            "Story 43.7: the one generator builds the tracked tree (the shelf, the herald pages over presentations/) "
            "and pages-check judges it, the tracked files listed from the root",
        ),
        "src/shared/packages/pyforge-herald/tests/meta/test_pptx_native_live_decks.py": _H["PRESENTATIONS"],
        "src/shared/packages/pyforge-herald/tests/meta/test_public_contract.py": (
            (
                "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/contract.md",
                "docs/foundry/capability-id-map.yaml",
            ),
            "herald Story 74.5: planning_store.initiative_dir names herald's initiative folder at the root, and the "
            "capability id map's prefix row names the companions folder where contract.md is read",
        ),
        "src/shared/packages/pyforge-herald/tests/meta/test_release_comms_routing.py": (
            ("_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/adoption-register.md",),
            "herald Story 74.5: planning_store.initiative_dir names steward's initiative folder at the root, where "
            "the adoption register is a companion of steward's Spec",
        ),
        "src/shared/packages/pyforge-herald/tests/meta/test_roadmap.py": (
            ("docs/map.yaml", "scripts/docs_roadmap.py"),
            "herald Story 75.3: planning_store.store_root names the program store's folder at the root, and the test "
            "compares that name and the generator's ROSTER_REL and ID_MAP_REL values with the roadmap page's row in "
            "docs/map.yaml; it reads no file under the store",
        ),
        "src/shared/packages/pyforge-herald/tests/meta/test_skf_skill_and_persona.py": _H["SKF_SKILL_TREE"],
        "src/shared/packages/pyforge-herald/tests/meta/test_twins_zero_origin.py": _H["PRESENTATIONS"],
        "src/shared/packages/pyforge-herald/tests/unit/test_deck_currency_live.py": _H["DECK_CURRENCY"],
        "src/shared/packages/pyforge-herald/tests/unit/test_deck_history.py": _H["DECK_CURRENCY"],
        "src/shared/packages/pyforge-herald/tests/unit/test_dossier_structure.py": (
            (
                "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/foundry-regenerate-not-fold/"
                "case-list.md",
            ),
            "steward Story 165.7: planning_store.initiative_dir names steward's initiative folder at the root, where "
            "the A/B case list is a companion of the regenerate-not-fold Spec",
        ),
        "src/shared/packages/pyforge-herald/tests/unit/test_pptx_native.py": _H["PRESENTATIONS"],
        "src/shared/packages/pyforge-herald/tests/unit/test_roadmap_flag.py": (
            (
                *_H["DECK_FACTS_ROOT"][0],
                *_H["ROADMAP_STATUSES_ROOT"][0],
                "docs-site/**",
            ),
            "herald Stories 77.1 and 77.2: the flag-state test hands the live root to apply_derived_statuses, "
            "derived_facts_file and deck_facts.py --emit, which read the ticket tree, the roster, the capability id "
            "map, presentations/ and docs-site/ from that root",
        ),
    },
    "marshal_live": {
        "src/shared/packages/pyforge-marshal/tests/integration/test_local_recipes_empty_plan.py": _H[
            "ADOPT_MANIFEST_TREE"
        ],
        "src/shared/packages/pyforge-marshal/tests/integration/test_login_pkce_live_keycloak.py": _H["LIVE_KEYCLOAK"],
        "src/shared/packages/pyforge-marshal/tests/meta/test_27_2_portal_loop_homes.py": _H["GIT_PLATFORM_DIFF"],
        "src/shared/packages/pyforge-marshal/tests/meta/test_derived_context_skill_contract.py": _H[
            "BUILD_SESSION_RENDER"
        ],
        "src/shared/packages/pyforge-marshal/tests/meta/test_followup_review_carried.py": (
            ("_bmad-output/program-pyforge/**",),
            "marshal Story 66.2 (MARSHL-CAP-275), on the ticket tree since steward Story 165.9: ticket_tree.read_statuses "
            "and planning_store.initiative_dir read every station's tickets, plans and deferred-work ledger from the "
            "program store at the root the test finds",
        ),
        "src/shared/packages/pyforge-marshal/tests/meta/test_harness_profiles_live_verified.py": _H["HARNESS_PROFILES"],
        "src/shared/packages/pyforge-marshal/tests/meta/test_kit_artifacts_ignored_not_the_tracked_skills.py": _H[
            "GITIGNORE_SKILLS"
        ],
        "src/shared/packages/pyforge-marshal/tests/meta/test_rendered_policy_untracked.py": _H["GITIGNORE_STATE"],
        "src/shared/packages/pyforge-marshal/tests/meta/test_planning_graph_skill_contract.py": _H[
            "BUILD_SESSION_RENDER"
        ],
        "src/shared/packages/pyforge-marshal/tests/meta/test_skf_domain_skill.py": _H["SKF_SKILL_TREE"],
        "src/shared/packages/pyforge-marshal/tests/meta/test_skill_follows_the_v7_store.py": (
            (
                ".agents/skills/pyforge-marshal/**",
                "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/pyforge-marshal/contract.md",
                "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/pyforge-marshal/glossary.md",
            ),
            "marshal Story 139.20 (MARSHL-CAP-157, -159, -229, -307, -309, -312): the compiled marshal skill the "
            "active link names, its brief and metadata, read at the root; planning_store.initiative_dir names "
            "marshal's initiative folder there, where pyforge-marshal/contract.md and glossary.md are read",
        ),
        "src/shared/packages/pyforge-marshal/tests/meta/test_skill_projection_manifest_untracked.py": _H[
            "GITIGNORE_SKILLS"
        ],
        "src/shared/packages/pyforge-marshal/tests/meta/test_spec_names_live_paths.py": (
            (
                "_bmad-output/PROJECTS.md",
                "_bmad-output/policy-defaults.toml",
                "_bmad-output/projects/**",
                ".claude/**",
                ".github/copilot-instructions.md",
                "_bmad/**",
                "archive/**",
                "docs/**",
                "scripts/**",
                "src/**",
            ),
            "marshal Story 114.2 (spec-pyforge-marshal:CAP-229): every path, file name and `*_check` name a live "
            "capability of marshal's SPEC.md carries must resolve in `git ls-files` at the root; these are the trees "
            "those names resolve in",
        ),
        "src/shared/packages/pyforge-marshal/tests/meta/test_tea_architecture_drift.py": _H["TEA_GENERATOR"],
        "src/shared/packages/pyforge-marshal/tests/meta/test_tea_architecture_generator.py": _H["TEA_GENERATOR"],
        "src/shared/packages/pyforge-marshal/tests/meta/test_wire_store_ignored_not_the_seed_namespace.py": _H[
            "GITIGNORE_STATE"
        ],
        "src/shared/packages/pyforge-marshal/tests/unit/_landing_store_support.py": (
            ("_bmad/method/scripts/**",),
            "marshal Story 139.6: scratch_landing installs the checkout's tickets.py, with its folder, from the root a "
            "live_tree test passes it into the store it builds",
        ),
        "src/shared/packages/pyforge-marshal/tests/unit/test_bmad_loop_status_vocabulary_live_tree.py": (
            ("_bmad/method/scripts/**",),
            "marshal Story 139.11: planning_store.tickets_script names the installed tickets.py at the root the test "
            "hands it, and the test reads its STATUSES",
        ),
        "src/shared/packages/pyforge-marshal/tests/unit/test_build_session_rules_render.py": _H["BUILD_SESSION_RENDER"],
        "src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_cfe_commit_live_tree.py": (
            (".claude/skills/conda-forge-expert/SKILL.md", "scripts/commit_msg_hook.py"),
            "marshal Story 116.2: the CFE commit path reads conda-forge-expert's SKILL.md and loads the commit-msg hook "
            "from the root",
        ),
        "src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_live_tree.py": (
            (
                "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/marshal-policy.toml",
                "_bmad-output/policy-defaults.toml",
            ),
            "marshal Stories 33.2 and 139.2: _compose_policy layers marshal's tracked policy, in its initiative "
            "folder, over the repo default at the root",
        ),
        "src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_reads_a_blocked_reason_by_its_file_live_tree.py": _H[
            "TICKET_STORE_AND_SCRIPT"
        ],
        "src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_refuses_a_v7_story_with_no_flag_key_live_tree.py": (
            (
                "_bmad/method/scripts/**",
                "scripts/flag_gate_check.py",
                "scripts/flag_rule.py",
                "src/shared/packages/pyforge-doctor/src/**",
            ),
            "doctor Story 89.2: a dispatch runs this checkout's own flag gate, which lists the built store through "
            "Doctor's store adapter, and the checkout's tickets.py is installed into that store",
        ),
        "src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_retry.py": _H["STATION_POLICIES"],
        "src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_runs_one_ticket.py": (
            ("_bmad/**", "_bmad-output/program-pyforge/**"),
            "marshal Story 139.2: a dispatch worktree is a copy of the checkout's tracked _bmad/ and program store, "
            "and the checkout's tickets.py is installed into the built store",
        ),
        "src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_spec_frontmatter.py": _H[
            "PLANNING_SPECS_TRACKED"
        ],
        "src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_verification_live_tree.py": (
            (*_H["HARNESS_PROFILES"][0], "scripts/commit_msg_hook.py", "src/platform/config/flags.json"),
            "marshal Story 116.2: load_profiles overlays the root's harness profiles, and the verification path loads "
            "the commit-msg hook and reads the platform flag tree",
        ),
        "src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_verify_fix_live_tree.py": _H["HARNESS_PROFILES"],
        "src/shared/packages/pyforge-marshal/tests/unit/test_drain_reads_the_ticket_tree.py": _H[
            "TICKET_STORE_AND_SCRIPT"
        ],
        "src/shared/packages/pyforge-marshal/tests/unit/test_factory_challenge_live_tree.py": (
            (
                ".agents/skills/bmad-agent-po/assets/initiative-template.md",
                ".agents/skills/bmad-agent-dev/references/factory-contract.md",
                ".claude/settings.json",
                "_bmad-output/policy-defaults.toml",
                "_bmad-output/program-pyforge/**",
                "_bmad/custom/bmad-retrospective.toml",
                "docs/foundry/capability-id-map.yaml",
            ),
            "marshal Stories 113.16 and 139.12: the challenge composes each station's policy over the repo default, "
            "reads the capability id map from the root, and finds each stage's default standard (the PO skill's "
            "initiative template, the build skill's plan template, the chain standard and each initiative's ticket "
            "and breakdown) through the store",
        ),
        "src/shared/packages/pyforge-marshal/tests/unit/test_mcp_registration.py": (
            ("_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/marshal-policy.toml",),
            "marshal Story 139.2: planning_store.initiative_dir names marshal's initiative folder, where the tracked "
            "policy declares the marshal MCP server",
        ),
        "src/shared/packages/pyforge-marshal/tests/unit/test_mint_story.py": _H["TICKET_STORE_AND_SCRIPT"],
        "src/shared/packages/pyforge-marshal/tests/unit/test_model_cost_live_tree.py": (
            ("_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/marshal-policy.toml",),
            "marshal Story 139.8: initiative_dir names marshal's initiative folder, where the tracked policy declares "
            "the model-cost catalog",
        ),
        "src/shared/packages/pyforge-marshal/tests/unit/test_needs_holds_a_ticket.py": _H["TICKET_STORE_AND_SCRIPT"],
        "src/shared/packages/pyforge-marshal/tests/unit/test_policy_live_tree.py": _H["STATION_POLICIES"],
        "src/shared/packages/pyforge-marshal/tests/unit/test_seed_state_follows_the_v7_store_live_tree.py": (
            (".gitignore", ".marshal/seed-state.yml", "README.md"),
            "marshal Story 139.17: read_state reads the checkout's seed state from the root, and the seeded regions "
            "of .gitignore and README.md are compared with their templates",
        ),
        "src/shared/packages/pyforge-marshal/tests/unit/test_loop_run_live_tree.py": (
            (
                "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/marshal-policy.toml",
                "_bmad-output/policy-defaults.toml",
            ),
            "marshal Stories 3.11 and 116.4: spin renders marshal's tracked policy, in its initiative folder, and the "
            "wire layer reads the repo default at the root",
        ),
        "src/shared/packages/pyforge-marshal/tests/unit/test_upstream_cli_live_tree.py": (
            ("_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/upstream-register.json",),
            "marshal Story 139.8: initiative_dir names marshal's initiative folder, where the tracked upstream "
            "register is read",
        ),
        "src/shared/packages/pyforge-marshal/tests/unit/test_v6_switch_launcher_absent_live_tree.py": (
            ("scripts/bmad-loop-worktree",),
            "marshal Story 139.17: git ls-files at the root proves the retired launcher and its two test modules are "
            "untracked (they match nothing tracked by design) and the surviving sibling is tracked",
        ),
    },
    "mason_live": {
        "src/shared/packages/pyforge-mason/tests/meta/test_persona_consults_cfe.py": _H["GIT_PLATFORM_DIFF"],
        "src/shared/packages/pyforge-mason/tests/meta/test_portal_last_diagnose.py": _H["GIT_PLATFORM_DIFF"],
        "src/shared/packages/pyforge-mason/tests/meta/test_public_contract.py": (
            ("_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/contract.md",),
            "mason: planning_store.initiative_dir names mason's initiative folder at the root, where contract.md is read",
        ),
        "src/shared/packages/pyforge-mason/tests/meta/test_skf_mason_skill.py": _H["SKF_SKILL_TREE"],
        "src/shared/packages/pyforge-mason/tests/meta/test_finished_cfe_history_checks_go.py": (
            (
                ".github/workflows/detectors.yml",
                "pixi.toml",
                "scripts/**",
                "src/platform/config/flags.json",
            ),
            "mason Story 54.1 (MASON-CAP-39): detectors.discover() and pixi.toml prove the finished CFE "
            "history checks left the registry; detectors.yml no longer runs the rebuild-guard blocking "
            "step; flags.json carries pyforge.mason.gate.cfe_seam",
        ),
        "src/shared/packages/pyforge-mason/tests/unit/test_cfe_seam_flag.py": (
            (
                "scripts/cfe_rebuild_guard_check.py",
                "scripts/detectors.py",
                "scripts/mason_cfe_surface_check.py",
            ),
            "mason Story 54.1 (MASON-CAP-39): the residual CFE history CLIs skip on "
            "pyforge.mason.gate.cfe_seam ON and run the finished checks on OFF",
        ),
    },
    "scribe_live": {
        "src/shared/packages/pyforge-scribe/tests/meta/test_harness_projection.py": (
            (
                ".agents/rules/invariants-card.md",
                ".agents/skills/**",
                ".claude/skills/*/SKILL.md",
                ".cursor/rules/invariants-card.mdc",
                "scripts/harness_projection.py",
            ),
            "scribe Stories 43.3 and 43.2 (spec-pyforge-scribe:CAP-27): scripts/harness_projection.py --root <repo> "
            "checks the tracked .agents/skills links and the depth-1 station SKILL.md links against each curated "
            "skill's SKILL.md, and the Cursor rule it renders from the invariants card; git ls-files at the root "
            "lists them",
        ),
        "src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py": (
            (".cursorrules",),
            "scribe Story 42.4 (spec-pyforge-scribe:CAP-27): git ls-files at the root proves the retired legacy "
            "instruction files and SKF export results stay untracked (they match nothing tracked by design), and "
            ".cursorrules is read there",
        ),
        "src/shared/packages/pyforge-scribe/tests/meta/test_public_contract.py": (
            ("_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/contract.md",),
            "scribe Story 44.4: planning_store.initiative_dir names scribe's initiative folder at the root, where "
            "contract.md is read",
        ),
        "src/shared/packages/pyforge-scribe/tests/meta/test_skill_follows_the_v7_store.py": (
            (
                ".agents/skills/pyforge-scribe/**",
                "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/contract.md",
                "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/marshal-policy.toml",
            ),
            "scribe Story 44.11 (SCRIBE-CAP-2, -16, -32): the compiled scribe skill the active link names, its brief "
            "and metadata, read at the root; planning_store.initiative_dir names scribe's initiative folder there, "
            "where contract.md and marshal-policy.toml are read",
        ),
        "src/shared/packages/pyforge-scribe/tests/meta/test_spec_not_behind_memlog.py": (
            (
                "_bmad-output/program-pyforge/tickets/initiative-pyforge-*/.memlog.md",
                "_bmad-output/program-pyforge/tickets/initiative-pyforge-*/initiative-pyforge-*.md",
                "scripts/fleet_scan.py",
            ),
            "scribe Stories 32.3 and 44.4 (SCRIBE-CAP-35): git log and git show at the root over every initiative's "
            "ticket and its .memlog.md, the entries classified by scripts/fleet_scan.py",
        ),
        "src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_currency.py": (
            (".gitignore", "pixi.toml", "scripts/*_check.py"),
            "scribe Story 46.3 (SCRIBE-CAP-41): the currency check lists the root's top-level entries and asks "
            "git check-ignore about each cited path that is gone and git ls-files about the folder it would sit in, so "
            "the ignore rules and the index are read; scripts/detectors.py "
            "discover() reads every scripts/*_check.py declaration and pixi.toml's tasks to name the detectors an "
            "Enforcement line may cite. A path a record cites is read by its existence alone, whatever the path, so a "
            "change that deletes one is judged by the local full pr-preflight, not by this filter",
        ),
    },
    "steward_live": {
        "src/shared/packages/pyforge-steward/tests/integration/conftest.py": (
            ("src/platform/deploy/nic/**",),
            "Story 118.6: the nkp fixture hands the repo root to nkp_probes.connect, which reads the NIC config "
            "(default src/platform/deploy/nic/my-nebari-local.yaml) and the untracked .env under it",
        ),
        "src/shared/packages/pyforge-steward/tests/meta/test_adoption_register.py": _H["ADOPTION_PIPELINE"],
        # Story 168.2 (STEWRD-CAP-203): the machine-baseline policy is loaded from the root, and the checked-in Claude
        # Code settings are read from it as the project layer of the check.
        "src/shared/packages/pyforge-steward/tests/meta/test_machine_baseline_policy.py": (
            ("docs/governance/machine-baseline.toml", ".claude/settings.json"),
            "Story 168.2: load_policy reads the policy file from the root it is handed, and the check reads the "
            "checkout's tracked .claude/settings.json as the project layer of Claude Code's settings",
        ),
        # Story 122.3 (STEWRD-CAP-179): steward's SPEC.md, oracle-map.md and contract.md,
        # CHAIN-STANDARD.md and every live Spec, globbed at the root; since the fold, all in the program tree.
        "src/shared/packages/pyforge-steward/tests/meta/test_cap_citations.py": (
            ("_bmad-output/program-pyforge/**",),
            "Story 165.5: the steward Spec's archived SPEC.md, its companions, the guild's CHAIN-STANDARD.md and "
            "every archived Spec, reached through the planning store at the root",
        ),
        # Story 158.1 (STEWRD-CAP-165; Story 156.6's checks folded in): every MCP config is read from the
        # root's index, with the packaged harness profiles that gate it and Story 158.5's recorded Devin answer.
        "src/shared/packages/pyforge-steward/tests/meta/test_tracked_mcp_configs.py": (
            (
                ".agents/mcp/conda_forge_server.py",
                # Story 168.1 (STEWRD-CAP-202): the one manifest, the generator that renders every file from it, and
                # the Gemini settings file whose `mcpServers` entry stays held.
                ".agents/mcp/servers.toml",
                "scripts/mcp_manifest.py",
                ".gemini/settings.json",
                ".cursor/mcp.json",
                ".agents/mcp_config.json",
                # `.mcp.json` joins this list when Story 158.4 tracks it: a declared input must match a tracked path.
                "src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/*.toml",
                "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/"
                "epic-the-session-hook-reaches-every-first-class-harne/tickets/"
                "story-the-session-hook-covers-devin-and-devin-gets-a-t-plan.md",
            ),
            "Story 158.1: git show :<path> runs at the repo root to read each MCP config, the harness profiles that "
            "gate it and Story 158.5's Devin answer from the index (its plan in the steward initiative since Story "
            "165.11), and the script the Cursor config launches; Story 168.1: the one manifest, loaded with its "
            "generator by path, and Gemini's settings file",
        ),
        # Story 153.2 (STEWRD-CAP-159): the twin-coverage guard reads the CI registry, the lane list,
        # the pull-request workflows and the twin script's own environment lines from the root.
        "src/shared/packages/pyforge-steward/tests/meta/test_ci_twin_coverage.py": (
            (
                "docs/governance/ci-surfaces.yaml",
                "pixi.toml",
                ".github/workflows/*.yml",
                "scripts/platform-ci-local.sh",
            ),
            "Story 153.2: the twin-coverage meta-test reads the registry's local twins, pr-preflight-lanes, the "
            "workflows that fire on pull requests and the twin script's install lines from the root",
        ),
        # Story 117.48 (STEWRD-CAP-159): the trigger guard hands the root to preflight_ci.load_workflows,
        # which reads every workflow, and holds the registry's trigger: main marks to them.
        "src/shared/packages/pyforge-steward/tests/meta/test_pull_request_exempt_surfaces.py": (
            ("docs/governance/ci-surfaces.yaml", ".github/workflows/*.yml"),
            "Story 117.48: the trigger meta-test reads every workflow through preflight_ci.load_workflows from the "
            "root and compares the jobs that run only on main with the registry's trigger: main rows",
        ),
        # Story 153.2: the leak-order guard runs three steward tests from the root; the last reads the shipped flag
        # tree as each environment renders it.
        "src/shared/packages/pyforge-steward/tests/meta/test_flag_provider_leak_order.py": (
            ("src/platform/config/flags.json", "src/platform/config/flag-overlays.json"),
            "Story 153.2: the order guard runs the preflight scope test from the root, which reads the shipped flag "
            "tree and its overlays",
        ),
        # Story 121.7 (CAPBLT-CAP-1): cutover_ledger_check.check and live_caps over this checkout.
        "src/shared/packages/pyforge-steward/tests/meta/test_capability_ledger_live.py": _H["LEDGER_AND_ROSTER"],
        # Story 243.1 (STEWRD-CAP-220): derived_map_rows, live_caps and live_specs over this checkout.
        "src/shared/packages/pyforge-steward/tests/meta/test_derived_registries_live.py": (
            (
                "docs/foundry/capability-id-map.yaml",
                "docs/foundry/capability-id-map/**",
                "docs/foundry/capability-ledger/**",
                *_PLAN,
            ),
            "Story 243.1: derived_map_rows, live_caps and live_specs read the initiative tickets, the assembled id "
            "map and each capability's own map and ledger file from the root",
        ),
        # Story 241.3 (STEWRD-CAP-218): the Detectors workflow, pixi lanes and CI surface registry
        # are read from the root the test hands to preflight.
        "src/shared/packages/pyforge-steward/tests/meta/test_ci_enforcement_replaces_receipt.py": (
            (
                ".github/workflows/detectors.yml",
                ".github/workflows/**",
                "pixi.toml",
                "docs/governance/ci-surfaces.yaml",
                "docs/governance/ci-surfaces/**",
            ),
            "Story 241.3: the receipt-step meta-test reads detectors.yml, pixi.toml lanes and the CI "
            "surface registry from the repo root",
        ),
        # Story 243.2 (STEWRD-CAP-220): derived_oracle_rows and the split registry folders over this checkout.
        "src/shared/packages/pyforge-steward/tests/meta/test_shared_registries_live.py": (
            (
                "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/oracle-map.md",
                "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/oracle-map/**",
                "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/contract.md",
                "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/contract/**",
                "docs/governance/ci-surfaces/**",
                "docs/governance/preflight-budgets/**",
                "pixi.lock",
                "environment.yaml",
                *_PLAN,
            ),
            "Story 243.2: derived_oracle_rows, the per-capability oracle and contract files, and the split CI "
            "and budget records are read from the root",
        ),
        # Story 120.5 (REGEN-CAP-1) as restated by Story 165.7 (STEWRD-CAP-198): the case
        # list and the launch slice sit in the steward initiative, and each node id they name is resolved against a
        # station's tests.
        "src/shared/packages/pyforge-steward/tests/meta/test_cutover_case_list.py": (
            (
                "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/foundry-regenerate-not-fold/"
                "case-list.md",
                "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/python-foundry-cutover/"
                "launch-slice.md",
                "src/shared/packages/pyforge-*/tests/**",
            ),
            "Story 165.7: planning_store.initiative_dir names steward's initiative folder at the root, and every node "
            "id the two files name is resolved to a file under a package's tests/ and a def in it",
        ),
        "src/shared/packages/pyforge-steward/tests/meta/test_five_tier_check.py": _H["FIVE_TIER"],
        # Stories 135.1 and 135.2 (STEWRD-CAP-183): load_data, the bootstrap prerequisite rows and
        # `init --list` read the data file from the root; the test holds each row to the files it is declared in.
        "src/shared/packages/pyforge-steward/tests/meta/test_machine_readiness_data.py": (
            (
                "docs/governance/machine-readiness.yaml",
                "docs/governance/machine-readiness.schema.json",
                "docs/governance/realization-register.yaml",
                "pixi.toml",
                ".github/workflows/platform-ci.yml",
                "docs/how-to/host-nebari.md",
                "docs/how-to/ocp-cluster-bringup.md",
                "scripts/platform-ci-local.sh",
                "scripts/precommit_config_check.py",
                "src/platform/compose/compose.yml",
            ),
            "Stories 135.1 and 135.2 (spec-pyforge-steward CAP-183): steward init's loader, bootstrap's prerequisite "
            "rows and the --list listing read the machine-readiness data file from the root; each row is held to "
            "its schema, pixi.toml, the realization register and the file its floor or list is declared in",
        ),
        # Story 169.1 (STEWRD-CAP-208): the cases run the commit hook from the root, which loads the lint runner beside
        # it, run the config check there, and read the tracked hook config.
        "src/shared/packages/pyforge-steward/tests/unit/test_precommit_ruff_fix.py": (
            (
                "scripts/precommit_ruff_fix.py",
                "scripts/lint_types.py",
                "scripts/precommit_config_check.py",
                ".pre-commit-config.yaml",
            ),
            "Story 169.1: the cases run scripts/precommit_ruff_fix.py, which loads scripts/lint_types.py from beside "
            "it, and scripts/precommit_config_check.py at the root, and read the tracked .pre-commit-config.yaml",
        ),
        "src/shared/packages/pyforge-steward/tests/meta/test_oracle_map.py": (
            (
                "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/**",
                ".claude/skills/**",
                ".github/workflows/*.yml",
                "docs/foundry/**",
                "recipes/bmad-eval-quality/recipe.yaml",
                "recipes/bmad-suite/**",
                "recipes/nebari-infrastructure-core/recipe.yaml",
                "recipes/silo/recipe.yaml",
                "scripts/lint_types.py",
                "scripts/pre_push_preflight.sh",
                "src/platform/**",
            ),
            "Story 123.1 (spec-pyforge-steward:CAP-181): `git ls-files` at the root resolves every source module, test "
            "path and glob oracle-map.md names, steward's and the CFE, workflow, recipe, script and platform tests that "
            "prove other Specs' capabilities",
        ),
        "src/shared/packages/pyforge-steward/tests/meta/test_skill_path_filters.py": (
            (".claude/skills/**", ".devin/skills/**"),
            "Story 173.4: `git ls-files` at the root lists the two harness folders' links and what each live-path "
            "array matches among them",
        ),
        "src/shared/packages/pyforge-steward/tests/meta/test_story_246_2_narrowed_checks_meta.py": (
            (
                "scripts/ad_citation_check.py",
                "docs/reference/skills-catalog.md",
                "docs/reference/library-llms-full.md",
                "docs/reference/bmad-estate-llms-full.md",
                ".agents/skills/**",
                "pixi.toml",
                "src/shared/packages/pyforge-*/pixi.toml",
            ),
            "Story 246.2: the narrowed citation check, catalog derivation and planted catalog checker run from the "
            "repo root against the tracked catalogs, pixi manifests and citation detector",
        ),
        "src/shared/packages/pyforge-steward/tests/unit/test_ci_status.py": _H["CI_STATUS_CONSUMERS"],
        "src/shared/packages/pyforge-steward/tests/unit/test_bootstrap.py": _H["BOOTSTRAP_INPUTS"],
        "src/shared/packages/pyforge-steward/tests/unit/test_bootstrap_setup.py": _H["BOOTSTRAP_INPUTS"],
        "src/shared/packages/pyforge-steward/tests/unit/test_bootstrap_setup_flow.py": _H["BOOTSTRAP_INPUTS"],
        "src/shared/packages/pyforge-steward/tests/unit/test_frame_preflight.py": _H["FRAMES"],
        "src/shared/packages/pyforge-steward/tests/unit/test_fresh_clone_class_path.py": _H["CLASS_PATH"],
        "src/shared/packages/pyforge-steward/tests/unit/test_pages_changes.py": (
            ("scripts/pages_changes.py",),
            "Story 130.1 (spec-pyforge-steward CAP-168): the tests run scripts/pages_changes.py, found from the "
            "repo root, over temporary repositories of their own",
        ),
        "src/shared/packages/pyforge-steward/tests/unit/test_preflight.py": (
            ("docs/governance/preflight-budgets.toml",),
            "Story 117.15 (spec-pyforge-steward CAP-175): budget_seed_seconds reads the tracked lane budgets from "
            "the root it is handed, and the test holds every row to a lane the journal names",
        ),
        "src/shared/packages/pyforge-steward/tests/unit/test_preflight_scratch.py": _H["PIXI_AND_WORKFLOWS"],
        "src/shared/packages/pyforge-steward/tests/unit/test_preflight_suite_reduction.py": _H["PIXI_AND_WORKFLOWS"],
        "src/shared/packages/pyforge-steward/tests/unit/test_session.py": _H["STEWARD_SESSION"],
        "src/shared/packages/pyforge-steward/tests/unit/test_estate.py": (
            ("docs/governance/guild-roster.json", ".agents/hooks/pre-shell.py"),
            "Story 100.2 AC4: estate transitive denial row and hook matcher parity",
        ),
        "src/shared/packages/pyforge-steward/tests/unit/test_estate_realize.py": (
            (
                "docs/governance/guild-roster.json",
                ".agents/hooks/pre-shell.py",
                "docs/governance/realization-register.yaml",
            ),
            "Story 100.5: estate realize and realization register",
        ),
        "src/shared/packages/pyforge-steward/tests/unit/test_sprint_ledger_query.py": _H["PLANNING"],
        "src/shared/packages/pyforge-steward/tests/unit/test_suite_wired_class_predicates.py": _H["CLASS_PATH"],
        "src/shared/packages/pyforge-steward/tests/unit/test_upgrade_prove_landed_v7_tree.py": (
            ("_bmad/method/scripts/**",),
            "Story 165.2: install_tickets_script copies the checkout's tickets.py, with its folder, from the root into "
            "the fixture's ticket store",
        ),
        "src/shared/packages/pyforge-steward/tests/unit/test_pages.py": (
            ("scripts/pages_build_stamp.py",),
            "Story 102.2: pages_build_stamp.py is invoked as a subprocess from repo root",
        ),
        # Story 164.7 (STEWRD-CAP-193): skill_forge's lookup runs Skill Forge's helper from the root,
        # which runs v7's resolver over each skill's customize.toml and the team overrides.
        "src/shared/packages/pyforge-steward/tests/unit/test_skill_forge_beside_v7.py": (
            (".agents/skills/**", "_bmad/skf/**", "_bmad/scripts/**", "_bmad/custom/**"),
            "Story 164.7: skill_forge.lookup_failures runs _bmad/skf's helper and v7's _bmad/scripts resolver on each "
            ".agents/skills/skf-* skill and its _bmad/custom override",
        ),
        "src/shared/packages/pyforge-steward/tests/unit/test_skill_forge_row.py": (
            ("_bmad/skf/**", "_bmad/scripts/**", "_bmad/config.toml", "_bmad/custom/**"),
            "Story 173.1: run_native_path_spot_checks runs Skill Forge's laid preflight at the root, which resolves "
            "[modules.skf] through v7's _bmad/scripts resolver",
        ),
        "src/shared/packages/pyforge-steward/tests/unit/test_native_path_spot_checks_live_tree.py": (
            (
                "pixi.lock",
                "_bmad-output/program-pyforge/**",
                "_bmad/skf/**",
                "_bmad/scripts/**",
                "_bmad/config.toml",
                "_bmad/custom/**",
            ),
            "Story 173.3: run_native_path_spot_checks looks for install-matrix.md under the root, then starts the "
            "commands of the locked Guild environment there and Skill Forge's laid preflight",
        ),
    },
    "warden_live": {
        # warden Story 26.3 (WARDEN-CAP-28): `git ls-files` at the root, then every tracked text file
        # under src/ and scripts/ outside the package is scanned for its pyforge.warden imports.
        "src/shared/packages/pyforge-warden/tests/meta/test_contract_surface.py": (
            ("src/**", "scripts/**"),
            "the import-surface scan lists src/ and scripts/ from the root and reads every tracked text file there",
        ),
        "src/shared/packages/pyforge-warden/tests/meta/test_public_contract.py": (
            ("_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/contract.md",),
            "warden: planning_store.initiative_dir names warden's initiative folder at the root, where contract.md is "
            "read",
        ),
    },
}


# ---------------------------------------------------------------------------
# Reads -> workflow entries, and the workflow's own arrays
# ---------------------------------------------------------------------------

# The shared surface fires every job; it is not in any job's array.
SHARED_ENTRIES = (
    "src/shared/packages/pyforge-core",
    "src/shared/packages/pyforge-testing-kit",
    "pixi.toml",
    "pixi.lock",
    WORKFLOW_REL,
)

HANDOFF_SOURCE = "ROOT_HANDOFF_INPUTS"


def glob_parts(glob: str) -> tuple[str, ...]:
    """``a/*/b/**`` -> ``('a', '*', 'b')``: a trailing ``**`` names the directory itself."""
    parts = glob.split("/")
    if parts[-1] == "**":
        parts = parts[:-1]
    return tuple(parts)


def is_file_pattern(parts: Sequence[str]) -> bool:
    """The pattern names tracked files (not directories)."""
    if not any(_has_glob(p) for p in parts):
        return "/".join(parts) in _tracked_set()
    n = len(parts)
    return any(
        len(segs := path.split("/")) == n and all(_segment_match(p, s) for p, s in zip(parts, segs, strict=True))
        for path in tracked_files()
    )


def to_pathspec(parts: Sequence[str]) -> str:
    """The git pathspec the ``changes`` script carries for a read: a wildcard directory needs ``/*``."""
    path = "/".join(parts)
    if any(_has_glob(p) for p in parts) and not is_file_pattern(parts):
        return path + "/*"
    return path


def to_trigger_glob(entry: str) -> str:
    """The ``on.pull_request.paths`` glob for an array entry (GitHub's ``*`` stops at ``/``)."""
    if entry.endswith("/*"):
        return entry[:-1] + "**"
    parts = tuple(entry.split("/"))
    if is_file_pattern(parts):
        return entry
    return entry + "/**"


def job_reads_with_handoffs(output: str) -> dict[tuple[str, ...], set[str]]:
    """Derived reads plus the declared root-handoff globs, minus the job's own package."""
    derivation = real_derivation()[output]
    reads = {k: set(v) for k, v in derivation.reads.items()}
    package = next(j.package for j in load_jobs(workflow_file().read_text(encoding="utf-8")) if j.output == output)
    for file, (globs, _reason) in ROOT_HANDOFF_INPUTS.get(output, {}).items():
        for glob in globs:
            parts = glob_parts(glob)
            if not _within("/".join(parts), package):
                reads.setdefault(parts, set()).add(f"{HANDOFF_SOURCE}[{file}]")
    return reads


def _covers(broad: Sequence[str], narrow: Sequence[str]) -> bool:
    return len(broad) <= len(narrow) and all(_segment_match(b, n) for b, n in zip(broad, narrow, strict=False))


def minimal_entries(reads: Iterable[Sequence[str]], pinned: Iterable[Sequence[str]] = ()) -> list[tuple[str, ...]]:
    """Drop a read another read already covers as a directory; keep every pinned read."""
    items = sorted({tuple(r) for r in reads} | {tuple(p) for p in pinned}, key=lambda t: (len(t), t))
    keep: list[tuple[str, ...]] = []
    for item in items:
        if any(_covers(k, item) and not is_file_pattern(k) for k in keep):
            continue
        keep.append(item)
    return keep


_ARRAY = re.compile(r"^[ \t]*(\w+)_paths=\(\n(.*?)^[ \t]*\)[ \t]*$", re.MULTILINE | re.DOTALL)
_SHARED_BLOCK = re.compile(r'git diff --quiet "\$BASE"\.\.\.HEAD -- \\\n(.*?)2>/dev/null; then', re.DOTALL)


def workflow_arrays(workflow_text: str) -> dict[str, list[str]]:
    """The per-job pathspec arrays in the ``changes`` script, by job output name."""
    return {m.group(1): shlex.split(m.group(2), comments=True) for m in _ARRAY.finditer(workflow_text)}


def trigger_paths(workflow_text: str, event: str = "pull_request") -> list[str]:
    triggers = workflow_document(workflow_text)[True]
    block = triggers[event]
    if isinstance(block, dict) and "paths" in block:
        return list(block["paths"])
    # Story 241.1: pull_request runs on every PR so the summary check reports; the old path list stays on push.
    if event == "pull_request":
        push = triggers.get("push")
        if isinstance(push, dict) and "paths" in push:
            return list(push["paths"])
    raise KeyError(f"on.{event}.paths")


def without_array_entry(workflow_text: str, output: str, entry: str) -> str:
    """A copy of the workflow with one entry removed from one job's array."""
    match = next(m for m in _ARRAY.finditer(workflow_text) if m.group(1) == output)
    kept: list[str] = []
    removed = 0
    for line in match.group(2).splitlines(keepends=True):
        if shlex.split(line, comments=True) == [entry]:
            removed += 1
        else:
            kept.append(line)
    assert removed == 1, f"mutation premise: {entry!r} is one line of the {output} array (found {removed})"
    return workflow_text[: match.start(2)] + "".join(kept) + workflow_text[match.end(2) :]


def without_trigger(workflow_text: str, glob: str) -> str:
    """A copy of the workflow with one glob removed from the remaining trigger path list."""
    needle = f"      - '{glob}'\n"
    assert needle in workflow_text, f"mutation premise: {glob!r} is a trigger path"
    # Story 241.1: pull_request has no paths; the list lives on push.
    head, sep, tail = workflow_text.partition("  push:\n")
    if needle in tail:
        return head + sep + tail.replace(needle, "", 1)
    assert needle in head, f"mutation premise: {glob!r} is a pull_request path"
    return head.replace(needle, "", 1) + sep + tail


# ---------------------------------------------------------------------------
# Does the workflow fire? A fixture repository per representative path
# ---------------------------------------------------------------------------

# Story 117.4: a split suite has two jobs -- its package half and its live-tree half (the modules marked
# pytest.mark.live_tree); the gate job runs no pixi task and is not a job here. Story 124.2 split every suite: a
# station's halves are `<s>` and `<s>_live`; pyforge-core's live-tree half keeps the `core` output every station's
# change fires (CORE-CAP-8, as amended for marshal Story 117.1) and its package half is `core_package`;
# the kit's are `testing_kit` and `testing_kit_live` (the kit's lane guard pins `testing_kit`).
# suite -> (package-half output, live-tree-half output)
SUITES: dict[str, tuple[str, str]] = {
    "core": ("core_package", "core"),
    "testing_kit": ("testing_kit", "testing_kit_live"),
    **{s: (s, f"{s}_live") for s in ("atlas", "doctor", "herald", "marshal", "mason", "scribe", "steward", "warden")},
}
PACKAGE_OUTPUTS = frozenset(package for package, _ in SUITES.values())
LIVE_OUTPUTS = frozenset(live for _, live in SUITES.values())
OUTPUTS = tuple(output for pair in SUITES.values() for output in pair)
STATIONS = tuple(s for s in SUITES if s not in ("core", "testing_kit"))
LIVE_SPLIT = tuple(SUITES)  # Story 124.2: every suite
# The outputs no `<output>_paths` array gates: core's package half (the shared surface) and the kit's package half
# (the kit's fixed rule, pinned by its lane guard).
UNARRAYED = frozenset({"core_package", "testing_kit"})


def live_output(station: str) -> str:
    """The job that carries a suite's outside reads: its live-tree half."""
    return SUITES[station][1]


def package_output(station: str) -> str:
    """The job that runs a suite's package half."""
    return SUITES[station][0]


_WORKERS = 8


def expand_roots(parts: tuple[str, ...]) -> list[tuple[str, ...]]:
    """``src`` and ``src/shared/packages`` are enumerated, never one glob: each package is a trigger."""
    if parts not in {("src",), ("src", "shared", "packages")}:
        return [parts]
    depth = len(parts) + 1
    prefixes = sorted(
        {
            tuple(segs[:depth])
            for path in tracked_files()
            if (segs := path.split("/"))[: len(parts)] == list(parts) and len(segs) > depth
        }
    )
    out: list[tuple[str, ...]] = []
    for prefix in prefixes:
        out.extend(expand_roots(("src", "shared", "packages")) if prefix == ("src", "shared") else [prefix])
    return out


@dataclass(frozen=True)
class Target:
    job: str
    parts: tuple[str, ...]
    sources: tuple[str, ...]
    rep: str

    @property
    def read(self) -> str:
        return "/".join(self.parts)


@functools.cache
def real_targets() -> tuple[Target, ...]:
    out: list[Target] = []
    for output in OUTPUTS:
        for parts, sources in sorted(job_reads_with_handoffs(output).items()):
            for expanded in expand_roots(parts):
                rep, link = resolve_read(expanded)
                if rep is not None:
                    out.append(Target(output, expanded, tuple(sorted(sources))[:2], rep))
                if rep is not None and link is not None:
                    # Story 164.9: a read below a harness link reads the link too, so a changed link must fire the job.
                    out.append(Target(output, expanded, tuple(sorted(sources))[:2], link))
    return tuple(out)


def _changes_script(workflow_text: str) -> str:
    steps = workflow_document(workflow_text)["jobs"]["changes"]["steps"]
    script = next(s["run"] for s in steps if "run" in s)
    return script.replace("${{ github.event_name }}", "pull_request")


def _git(cwd: Path, *args: str, stdin: bytes | None = None) -> str:
    done = subprocess.run(
        ["git", "-c", "user.name=t", "-c", "user.email=t@t", *args],
        cwd=cwd,
        input=stdin,
        check=True,
        capture_output=True,
    )
    return done.stdout.decode().strip()


def _quote(path: str) -> str:
    return '"' + path.replace("\\", "\\\\").replace('"', '\\"') + '"'


def run_changes(workflow_text: str, paths: Iterable[str]) -> dict[str, dict[str, str]]:
    """The ``changes`` step's own shell, run against one fixture diff per path.

    The base is ``refs/remotes/origin/main`` (an empty commit); each path is a one-file commit on
    top of it, selected by pointing ``HEAD`` at it, so a thousand diffs cost a thousand diffs and
    not a thousand clones."""
    ordered = sorted(set(paths))
    script = _changes_script(workflow_text)
    results: dict[str, dict[str, str]] = {}
    with tempfile.TemporaryDirectory(prefix="station-trigger-map-") as tmp:
        template = Path(tmp) / "template"
        template.mkdir()
        _git(template, "init", "-q")
        base = _git(template, "commit-tree", _git(template, "hash-object", "-t", "tree", "/dev/null"), "-m", "base")
        _git(template, "update-ref", BASE_REF, base)
        stream = ["blob", "mark :1", "data 2", "x", ""]
        for i, path in enumerate(ordered):
            stream += [f"commit refs/heads/p{i}", "committer t <t@t> 0 +0000", "data 2", "c", f"from {base}"]
            stream += [f"M 100644 :1 {_quote(path)}", ""]
        _git(template, "fast-import", "--quiet", stdin=("\n".join(stream) + "\n").encode())
        chunks = [list(enumerate(ordered))[k::_WORKERS] for k in range(_WORKERS)]

        def work(k: int) -> dict[str, dict[str, str]]:
            repo = Path(tmp) / f"w{k}"
            shutil.copytree(template, repo)
            out_file = repo / "gh-output"
            env = {**os.environ, "GITHUB_BASE_REF": "main", "GITHUB_OUTPUT": str(out_file)}
            done: dict[str, dict[str, str]] = {}
            for i, path in chunks[k]:
                _git(repo, "symbolic-ref", "HEAD", f"refs/heads/p{i}")
                out_file.write_text("", encoding="utf-8")
                subprocess.run(["bash", "-e", "-c", script], cwd=repo, env=env, check=True, capture_output=True)
                lines = out_file.read_text(encoding="utf-8").splitlines()
                done[path] = dict(line.split("=", 1) for line in lines if "=" in line)
            return done

        with ThreadPoolExecutor(max_workers=_WORKERS) as pool:
            for part in pool.map(work, range(_WORKERS)):
                results.update(part)
    return results


def _foreign_station_read(job: str, read: str) -> bool:
    """Story 246.2: a live half need not fire on another station's package."""
    if not job.endswith("_live"):
        return False
    own = job[: -len("_live")]
    if read in {"src", "src/shared/packages", "*.py", "**/*.py"}:
        return True
    prefix = f"{PACKAGES}/pyforge-"
    if read.startswith(prefix) and not read.startswith(f"{PACKAGES}/pyforge-{own}"):
        return True
    if "*" in read and ("/pyforge" in read or read.endswith("/tests") or "/*/tests" in read):
        return True
    return False


def fire_failures(workflow_text: str, targets: Sequence[Target]) -> list[str]:
    """One message per (job, read) whose representative path does not fire the job, naming the half."""
    outputs = run_changes(workflow_text, {t.rep for t in targets})
    patterns = trigger_paths(workflow_text)
    failures: list[str] = []
    narrowed = True
    try:
        import json as _json

        flag = _json.loads((Path(__file__).resolve().parents[6] / "src/platform/config/flags.json").read_text())[
            "flags"
        ]["pyforge.steward.narrowed_gates"]
        narrowed = (
            flag.get("state") != "DISABLED" and flag.get("variants", {}).get(flag.get("defaultVariant", "off")) is True
        )
    except OSError, ValueError, KeyError, TypeError:
        narrowed = False
    for t in targets:
        who = f"{t.job}: read `{t.read}` (from {', '.join(t.sources)}); representative path `{t.rep}`"
        if narrowed and _foreign_station_read(t.job, t.read):
            continue
        if outputs[t.rep].get(t.job) != "true":
            failures.append(f"{who}: the `changes` step left output `{t.job}` false")
        if not preflight_ci.filter_matches(patterns, t.rep):
            failures.append(f"{who}: on.pull_request.paths does not match it")
    return failures


def handoff_problems(
    derived: Mapping[str, set[str]], declared: Mapping[str, Mapping[str, tuple[tuple[str, ...], str]]]
) -> list[str]:
    problems: list[str] = []
    for job in sorted(set(derived) | set(declared)):
        have, want = derived.get(job, set()), set(declared.get(job, {}))
        problems.extend(
            f"{job}: `{f}` hands the repo root to the code under test and is not in ROOT_HANDOFF_INPUTS"
            for f in sorted(have - want)
        )
        problems.extend(
            f"{job}: ROOT_HANDOFF_INPUTS names `{f}`, which hands no repo root to anything" for f in sorted(want - have)
        )
        for f, (globs, reason) in sorted(declared.get(job, {}).items()):
            if not globs or not reason.strip():
                problems.append(f"{job}: ROOT_HANDOFF_INPUTS[`{f}`] needs at least one glob and a reason")
    return problems


def derived_handoffs() -> dict[str, set[str]]:
    return {output: set(r.handoffs) for output, r in real_derivation().items()}


# ---------------------------------------------------------------------------
# The tests
# ---------------------------------------------------------------------------


@pytest.fixture(scope="module")
def workflow_text() -> str:
    return workflow_file().read_text(encoding="utf-8")


def test_the_suite_jobs_are_read_from_the_workflow_not_listed(workflow_text: str) -> None:
    jobs = load_jobs(workflow_text)
    assert sorted(j.output for j in jobs) == sorted(OUTPUTS)
    pixi = tomllib.loads(pixi_toml_file().read_text(encoding="utf-8"))
    by_output = {j.output: j for j in jobs}
    # Story 124.2: the atlas quartet, scripts/tests and CFE's parity test read outside their packages, so their
    # tasks are the live-tree halves'.
    assert any(p.endswith("test_ot_handoffs.py") for p in task_paths(pixi, by_output["atlas_live"]))
    assert any(p.endswith("test_cli_tool_parity.py") for p in task_paths(pixi, by_output["mason_live"]))
    assert "scripts/tests" in task_paths(pixi, by_output["atlas_live"])
    for station in SUITES:
        assert by_output[package_output(station)].package == by_output[live_output(station)].package


def test_every_job_but_the_fixed_rules_has_a_path_array(workflow_text: str) -> None:
    assert sorted(workflow_arrays(workflow_text)) == sorted(set(OUTPUTS) - UNARRAYED)
    for output, entries in workflow_arrays(workflow_text).items():
        assert entries, f"{output}_paths is empty"
        assert len(entries) == len(set(entries)), f"{output}_paths repeats an entry"


def test_the_pull_request_and_push_path_lists_are_identical(workflow_text: str) -> None:
    triggers = workflow_document(workflow_text)[True]
    pull_request = triggers["pull_request"]
    if pull_request in (None, {}) or (isinstance(pull_request, dict) and "paths" not in pull_request):
        assert trigger_paths(workflow_text, "push")
        return
    assert trigger_paths(workflow_text, "pull_request") == trigger_paths(workflow_text, "push")


def test_the_changes_script_is_valid_bash_and_the_workflow_is_valid_yaml(workflow_text: str, tmp_path: Path) -> None:
    assert isinstance(workflow_document(workflow_text), dict)
    script = tmp_path / "changes.sh"
    script.write_text(_changes_script(workflow_text), encoding="utf-8")
    done = subprocess.run(["bash", "-n", str(script)], capture_output=True, text=True, check=False)
    assert done.returncode == 0, done.stderr


# --- AC2: the derivation is not blind ---------------------------------------

DERIVED_ROWS = {
    "steward_live": [
        "scripts/lint_types.py",
        ".github/workflows/lint-types.yml",
        "src/shared/packages/django-herald/pyproject.toml",
        "src/shared/packages/django-steward",
    ],
    "herald_live": ["src/shared/packages/django-herald", "src/shared/packages/pyforge-steward/src"],
    "atlas_live": ["src/platform/config/flags.json", "src/shared/packages/pyforge-scribe/src"],
    "doctor_live": ["scripts/fleet_scan.py", "src/shared/packages/django-pyforge/src"],
    "marshal_live": ["scripts/fleet_picture.py"],
    "mason_live": ["scripts/cfe_rebuild_guard_check.py"],
    "scribe_live": ["src/platform/db/changelog/changes"],
    "warden_live": ["src/shared/packages/django-warden"],
    "testing_kit_live": ["src/platform/config/flags.json"],
}
PLANNING_ROWS = {
    # Story 165.5: doctor's gatherers read the planning store, the program tree.
    "doctor_live": [
        "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/tickets.toml",
        "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/deferred-work-ledger.md",
    ],
    # Marshal Story 139.8: a station's policy is the `marshal-policy.toml` of its initiative folder.
    "marshal_live": [
        "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/marshal-policy.toml",
        ".agents/memory/MEMORY.md",
    ],
    "herald_live": [
        "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/foundry-regenerate-not-fold/case-list.md"
    ],
    "atlas_live": ["recipes"],
}


def _derived_covers(output: str, row: str, *, declared: bool) -> bool:
    reads = job_reads_with_handoffs(output) if declared else real_derivation()[output].reads
    want = tuple(row.split("/"))
    return any(_covers(read, want) or _covers(want, read) for read in reads)


@pytest.mark.parametrize(("output", "row"), [(o, r) for o, rows in DERIVED_ROWS.items() for r in rows])
def test_the_derivation_finds_each_known_read(output: str, row: str) -> None:
    assert _derived_covers(output, row, declared=False), f"{output}: the derivation lost the read of `{row}`"


def test_the_derivation_finds_a_core_read_under_scripts() -> None:
    assert any(read[0] == "scripts" for read in real_derivation()["core"].reads)


@pytest.mark.parametrize(("output", "row"), [(o, r) for o, rows in PLANNING_ROWS.items() for r in rows])
def test_planning_reads_are_derived_or_declared(output: str, row: str) -> None:
    assert _derived_covers(output, row, declared=True), f"{output}: nothing reads or declares `{row}`"


def test_the_steward_job_reads_every_suites_tests() -> None:
    assert any(read[-2:] == ("pyforge-*", "tests") for read in real_derivation()["steward_live"].reads), (
        "steward's own reads lost src/shared/packages/pyforge-*/tests"
    )


@pytest.mark.parametrize("station", LIVE_SPLIT)
def test_the_package_half_reads_nothing_outside_its_package(station: str) -> None:
    """Story 117.4 AC2 (every suite since Story 124.2): every module with an outside read is marked live_tree, so the
    package job's derived reads (inside-package reads are dropped by the scanner) are empty and the job fires on the
    package and the shared surface alone; its handoffs are empty too."""
    output = package_output(station)
    derived = real_derivation()[output]
    assert derived.reads == {}, sorted("/".join(k) for k in derived.reads)
    assert derived.handoffs == set()
    assert output not in ROOT_HANDOFF_INPUTS


# Story 124.2 (integrator ruling 2026-11-12): a fixture param marked live_tree runs in the live-tree half only. A planted
# package (never on disk; ``Scanner(sources=...)``) whose conftest fixture reads one tracked path under its unmarked
# param and another under its marked param, in the shape of scribe's ``graph_store_factory``.
_PLANTED_PACKAGE = f"{PACKAGES}/pyforge-planted"
_PLANTED_TEST = f"{_PLANTED_PACKAGE}/tests/unit/test_store.py"
_PLANTED_SOURCES = {
    f"{_PLANTED_PACKAGE}/tests/unit/conftest.py": (
        "from pathlib import Path\n"
        "import pytest\n"
        "ROOT = Path(__file__).resolve().parents[6]\n"
        "def _changesets():\n"
        '    return sorted((ROOT / "src" / "platform" / "db" / "changelog" / "changes").glob("pyforge-scribe-*.sql"))\n'
        '@pytest.fixture(params=["flatfile", pytest.param("postgres", marks=[pytest.mark.live_tree])])\n'
        "def store(request, tmp_path):\n"
        "    kind = request.param\n"
        '    if kind == "flatfile":\n'
        '        (ROOT / "pixi.toml").read_text()\n'
        '        return tmp_path / "graph.json"\n'
        "    _changesets()\n"
        '    return tmp_path / "durable"\n'
    ),
    _PLANTED_TEST: "def test_store(store):\n    assert store\n",
}
_PLANTED_MARKED_READ = "src/platform/db/changelog/changes/pyforge-scribe-*.sql"


def _planted_reads(*, package_half: bool) -> set[str]:
    scanner = Scanner(_PLANTED_PACKAGE, package_half=package_half, sources=_PLANTED_SOURCES)
    scanner.scan(_PLANTED_TEST)
    return {"/".join(read) for read in scanner.reads}


def test_a_live_tree_fixture_param_counts_in_the_live_tree_half_only() -> None:
    """The package half runs the unmarked param alone, and the branch it takes returns before the marked param's read;
    the live-tree half runs every param, and it scans the unmarked test module because that test requests the param."""
    assert _planted_reads(package_half=True) == {"pixi.toml"}
    assert _planted_reads(package_half=False) == {"pixi.toml", _PLANTED_MARKED_READ}
    assert Scanner(_PLANTED_PACKAGE, sources=_PLANTED_SOURCES).requests_a_live_param(_PLANTED_TEST)
    unmarked = {rel: text.replace(", marks=[pytest.mark.live_tree]", "") for rel, text in _PLANTED_SOURCES.items()}
    assert not Scanner(_PLANTED_PACKAGE, sources=unmarked).requests_a_live_param(_PLANTED_TEST)
    reads = Scanner(_PLANTED_PACKAGE, package_half=True, sources=unmarked)
    reads.scan(_PLANTED_TEST)
    assert {"/".join(read) for read in reads.reads} == {"pixi.toml", _PLANTED_MARKED_READ}, (
        "unmarked, it is a package read"
    )


# --- Story 117.4 AC3 / doctor Story 55.4 AC3: the fan-out of one edit ----------

# The package halves an edit fires beyond its own: a suite not yet split would read another station's tree whole, so
# one edit there would still run its whole suite.
# Story 124.2 split every suite (STEWRD-CAP-175), so both sets are empty: atlas's and scribe's reads of
# `src/shared/packages`, herald's of `src/shared/packages/pyforge-steward/src` and marshal's planning globs fire their
# live-tree halves only.
# Core's live-tree half reads `src` by design (CORE-CAP-8); its package half (`core_package`) is the
# shared surface alone.
UNSPLIT_ON_A_STATION_SRC_EDIT: frozenset[str] = frozenset()
UNSPLIT_ON_A_PLANNING_EDIT: frozenset[str] = frozenset()

STEWARD_SRC_EDIT = f"{PACKAGES}/pyforge-steward/src/pyforge/steward/preflight.py"
DOCTOR_SRC_EDIT = f"{PACKAGES}/pyforge-doctor/src/pyforge/doctor/sources/hygiene.py"
# Story 165.5: a planning edit is an edit of the program tree, an epic breakdown of a station's initiative.
DOCTOR_PLANNING_EDIT = "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/tickets.toml"
MARSHAL_PLANNING_EDIT = "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/tickets.toml"


@pytest.fixture(scope="module")
def fan_out(workflow_text: str, workflow_changes_bash: None) -> dict[str, set[str]]:
    """The outputs the ``changes`` step sets ``true`` for each one-file fixture diff."""
    paths = (STEWARD_SRC_EDIT, DOCTOR_SRC_EDIT, DOCTOR_PLANNING_EDIT, MARSHAL_PLANNING_EDIT)
    outputs = run_changes(workflow_text, paths)
    return {path: {k for k, v in outputs[path].items() if v == "true"} for path in paths}


def test_a_steward_src_edit_runs_steward_core_and_the_live_halves_and_no_other_split_package_half(
    fan_out: dict[str, set[str]],
) -> None:
    """Story 117.4 AC3 and Story 124.2 AC2: steward's package half, core's live-tree half (CORE-CAP-8), steward's live half
    and the live halves whose derived reads cover ``src`` (doctor's ``src/**`` env-hygiene walk) fire; no other
    package half does."""
    fired = fan_out[STEWARD_SRC_EDIT]
    assert {"steward", "core", "steward_live"} <= fired
    assert "doctor_live" not in fired  # Story 246.2: a one-station change runs that station's live half
    assert "doctor" not in fired  # the split package half of another station
    assert (fired & PACKAGE_OUTPUTS) - {"steward"} == UNSPLIT_ON_A_STATION_SRC_EDIT, sorted(fired)


def test_a_doctor_src_edit_runs_both_doctor_halves(fan_out: dict[str, set[str]]) -> None:
    """Doctor Story 55.4 AC3: a doctor ``src/`` edit runs the package half and the live half."""
    assert {"doctor", "doctor_live"} <= fan_out[DOCTOR_SRC_EDIT]


@pytest.mark.parametrize("path", [DOCTOR_PLANNING_EDIT, MARSHAL_PLANNING_EDIT])
def test_a_planning_only_edit_runs_live_halves_and_no_split_package_half(
    fan_out: dict[str, set[str]], path: str
) -> None:
    """Story 117.4 AC3, doctor Story 55.4 AC3 and Story 124.2 AC2: a planning edit runs the live halves (doctor's,
    steward's and marshal's gatherer tests read every initiative's tickets) and no package half. Story 165.5: the
    planning edit is in the program tree, so a program-tree path that triggers none of them fails here."""
    fired = fan_out[path]
    assert {"doctor_live", "steward_live", "marshal_live"} <= fired
    assert not ({"doctor", "steward"} & fired), sorted(fired)
    assert fired & PACKAGE_OUTPUTS == UNSPLIT_ON_A_PLANNING_EDIT, sorted(fired)


# --- AC3: every read fires its job ------------------------------------------


@pytest.mark.usefixtures("workflow_changes_bash")
def test_every_read_and_declared_glob_fires_its_job(workflow_text: str) -> None:
    targets = real_targets()
    assert len(targets) > 300, f"only {len(targets)} targets: the derivation went blind"
    failures = fire_failures(workflow_text, targets)
    assert not failures, f"{len(failures)} reads do not fire their job:\n" + "\n".join(failures)


# --- AC1: the portal packages -----------------------------------------------


@pytest.mark.usefixtures("workflow_changes_bash")
def test_every_django_package_fires_steward_and_its_own_station(workflow_text: str) -> None:
    packages = sorted({p.split("/")[3] for p in tracked_files() if p.startswith(f"{PACKAGES}/django-")})
    assert {f"django-{s}" for s in STATIONS} <= set(packages)
    reps = {pkg: next(p for p in tracked_files() if p.startswith(f"{PACKAGES}/{pkg}/")) for pkg in packages}
    outputs = run_changes(workflow_text, reps.values())
    patterns = trigger_paths(workflow_text)
    for pkg, rep in reps.items():
        assert outputs[rep]["steward_live"] == "true", f"{rep} does not fire steward's live half"
        assert preflight_ci.filter_matches(patterns, rep), f"on.pull_request.paths does not match {rep}"
        station = pkg.removeprefix("django-")
        if station in STATIONS:
            job = live_output(station)
            assert outputs[rep][job] == "true", f"{rep} does not fire {job}"


# --- AC4: root handoffs are declared -----------------------------------------


def test_root_handoffs_are_declared_exactly() -> None:
    assert handoff_problems(derived_handoffs(), ROOT_HANDOFF_INPUTS) == []


def test_the_handoff_floor() -> None:
    derived = derived_handoffs()
    pkg = f"{PACKAGES}/pyforge-doctor/tests/unit"
    # Doctor's chain moved its live-tree readers to tests/unit/test_live_<x>.py (doctor Stories 56.1-58.2).
    assert {f"{pkg}/test_live_sources_chain_dreams_hygiene.py", f"{pkg}/test_live_sources_board.py"} <= derived[
        "doctor_live"
    ]
    assert f"{PACKAGES}/pyforge-marshal/tests/meta/test_tea_architecture_generator.py" in derived["marshal_live"]


def _declared_globs(job: str) -> list[str]:
    return [g for globs, _ in ROOT_HANDOFF_INPUTS[job].values() for g in globs]


@pytest.mark.parametrize(
    ("job", "sample"),
    [
        ("doctor_live", "docs/dreams/a-dream.md"),
        ("doctor_live", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/tickets.toml"),
        ("doctor_live", "archive/_bmad-output/x.md"),
        ("marshal_live", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/tickets.toml"),
        ("marshal_live", f"{PACKAGES}/pyforge-atlas/tests/unit/test_x.py"),
    ],
)
def test_the_minimum_declarations_are_present(job: str, sample: str) -> None:
    assert preflight_ci.filter_matches(_declared_globs(job), sample), f"{job} declares nothing that matches {sample}"


@pytest.mark.parametrize("source", ["pixi.lock", "skills-lock.json", "docs/governance/bmad-module-set.toml"])
def test_the_register_test_declares_each_source_of_its_version_cells(source: str) -> None:
    """Story 173.3: the adoption register's version cells are compared with these three files, so an edit of one of them
    runs the comparison. A declaration of another test does not stand in for the register test's own."""
    globs, _reason = ROOT_HANDOFF_INPUTS["steward_live"][
        f"{PACKAGES}/pyforge-steward/tests/meta/test_adoption_register.py"
    ]
    assert preflight_ci.filter_matches(globs, source)


def test_every_declared_glob_has_a_tracked_representative() -> None:
    for job, files in ROOT_HANDOFF_INPUTS.items():
        for file, (globs, _reason) in files.items():
            for glob in globs:
                assert representative(glob_parts(glob)) is not None, (
                    f"{job}: `{file}` declares `{glob}`, which matches nothing tracked"
                )


_CFE_SKILL_READ = ".claude/skills/conda-forge-expert/SKILL.md"


def test_a_read_below_a_harness_link_is_read_on_the_real_tree_and_the_link() -> None:
    """Story 164.9: git tracks nothing below a link, so a read written through ``.claude/skills/`` resolves to the
    tracked file under ``.agents/skills/``, and the link it crosses is a read too."""
    assert resolve_read(glob_parts(_CFE_SKILL_READ)) == (
        ".agents/skills/conda-forge-expert/SKILL.md",
        ".claude/skills/conda-forge-expert",
    )
    parity = "conda-forge-expert/tests/meta/test_cli_tool_parity.py"
    assert real_path(f".claude/skills/{parity}") == f".agents/skills/{parity}"
    assert real_path(".claude/skills/conda-forge-expert") == ".claude/skills/conda-forge-expert"
    linked = [t for t in real_targets() if t.rep in tracked_links()]
    # A floor, not a census: each Story that moves a read onto the real tree (steward Story 165.9 moved eight tests
    # off `.claude/skills/`) lowers the count, and a resolution gone blind finds none.
    assert len(linked) > 50, f"only {len(linked)} reads cross a tracked link: the link resolution went blind"


# --- AC5: mutations, each on a scratch copy ----------------------------------


def _targets(job: str, read: str) -> list[Target]:
    found = [t for t in real_targets() if t.job == job and t.read == read]
    assert found, f"mutation premise: {job} reads `{read}`"
    return found


@pytest.mark.usefixtures("workflow_changes_bash")
def test_dropping_lint_types_from_steward_fails_the_meta_test(workflow_text: str) -> None:
    mutant = without_array_entry(workflow_text, "steward_live", "scripts/lint_types.py")
    failures = fire_failures(mutant, _targets("steward_live", "scripts/lint_types.py"))
    assert failures and all(f.startswith("steward_live: read `scripts/lint_types.py`") for f in failures)
    assert "left output `steward_live` false" in failures[0]


@pytest.mark.usefixtures("workflow_changes_bash")
def test_dropping_django_herald_from_heralds_list_fails_the_meta_test(workflow_text: str) -> None:
    mutant = without_array_entry(workflow_text, "herald_live", "src/shared/packages/django-herald")
    failures = fire_failures(mutant, _targets("herald_live", "src/shared/packages/django-herald"))
    assert failures and all(f.startswith("herald_live: read `src/shared/packages/django-herald`") for f in failures)


@pytest.mark.usefixtures("workflow_changes_bash")
def test_dropping_the_django_glob_from_the_trigger_paths_fails_the_paths_half(workflow_text: str) -> None:
    # `src/**` (doctor Story 89.5) carries every path under src/ too, so both go.
    mutant = without_trigger(without_trigger(workflow_text, "src/**"), "src/shared/packages/django-*/**")
    failures = fire_failures(mutant, _targets("steward_live", "src/shared/packages/django-*"))
    assert failures and all("on.pull_request.paths does not match it" in f for f in failures)
    assert failures[0].startswith("steward_live: read `src/shared/packages/django-*`")


@pytest.mark.usefixtures("workflow_changes_bash")
def test_dropping_docs_dreams_from_doctors_list_fails_the_meta_test(workflow_text: str) -> None:
    # `docs` (doctor Story 89.5) carries every path under docs/ too, so both go.
    mutant = without_array_entry(
        without_array_entry(workflow_text, "doctor_live", "docs"), "doctor_live", "docs/dreams"
    )
    failures = fire_failures(mutant, _targets("doctor_live", "docs/dreams"))
    assert failures and all(f.startswith("doctor_live: read `docs/dreams`") for f in failures)


@pytest.mark.usefixtures("workflow_changes_bash")
def test_dropping_the_planning_glob_from_marshals_list_fails_the_meta_test(workflow_text: str) -> None:
    # Story 165.5: the planning glob is the program tree; with its entry gone, a planning read fires nothing.
    glob = "_bmad-output/program-pyforge/**"
    mutant = without_array_entry(workflow_text, "marshal_live", to_pathspec(glob_parts(glob)))
    failures = fire_failures(mutant, _targets("marshal_live", "_bmad-output/program-pyforge"))
    assert failures and all(f.startswith("marshal_live: read `_bmad-output/program-pyforge") for f in failures)


@pytest.mark.usefixtures("workflow_changes_bash")
def test_a_filter_naming_only_the_harness_folder_fails_the_meta_test(workflow_text: str) -> None:
    """Story 164.9: an array that names `.claude/skills` and not `.agents/skills` never sees a skill's content change."""
    mutant = without_array_entry(workflow_text, "mason_live", ".agents/skills")
    failures = fire_failures(mutant, _targets("mason_live", _CFE_SKILL_READ))
    assert failures == [
        f"mason_live: read `{_CFE_SKILL_READ}` (from {', '.join(_targets('mason_live', _CFE_SKILL_READ)[0].sources)}); "
        "representative path `.agents/skills/conda-forge-expert/SKILL.md`: the `changes` step left output "
        "`mason_live` false"
    ]


@pytest.mark.usefixtures("workflow_changes_bash")
def test_a_filter_naming_only_the_real_tree_fails_the_meta_test(workflow_text: str) -> None:
    """Story 164.9: an array that drops the harness folder no longer fires when the link a test reads through changes."""
    mutant = without_array_entry(workflow_text, "mason_live", ".claude/skills")
    failures = fire_failures(mutant, _targets("mason_live", _CFE_SKILL_READ))
    assert len(failures) == 1
    assert "representative path `.claude/skills/conda-forge-expert`: the `changes` step left output" in failures[0]


# Story 164.11: one fixture commit changes a file of an estate skill and one of a locked skill, written through the
# harness links as an editor writes them. git sees the change under the real folder only, and the station-tests
# arrays and the conda-forge-expert net must fire on it.
_CFE_NET_REL = ".github/workflows/cfe-regression-net.yml"
_ESTATE_SKILL = "conda-forge-expert"  # an estate skill (estate-skills.toml): mason's, on the CFE surface
_LOCKED_SKILL = "bmad-build"  # a locked BMAD skill (skills-lock.json), of steward's module set
_SKILL_EDIT_JOBS = ("mason_live", "steward_live")  # the owning stations' live halves


@dataclass(frozen=True)
class SkillEdit:
    fired: frozenset[str]
    changed: tuple[str, ...]
    real_tree_diff: int  # `git diff --quiet HEAD -- .agents/skills` before the commit
    link_diff: int  # `git diff --quiet HEAD -- .claude/skills` before the commit


def skill_edit(station_tests_text: str, tmp: Path) -> SkillEdit:
    repo = tmp / "skill-edit"
    repo.mkdir()
    _git(repo, "init", "-q")
    for skill in (_ESTATE_SKILL, _LOCKED_SKILL):
        (repo / ".agents" / "skills" / skill).mkdir(parents=True)
        (repo / ".agents" / "skills" / skill / "SKILL.md").write_text("v1\n", encoding="utf-8")
        (repo / ".claude" / "skills").mkdir(parents=True, exist_ok=True)
        (repo / ".claude" / "skills" / skill).symlink_to(f"../../.agents/skills/{skill}")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "base")
    _git(repo, "update-ref", BASE_REF, "HEAD")
    for skill in (_ESTATE_SKILL, _LOCKED_SKILL):
        (repo / ".claude" / "skills" / skill / "SKILL.md").write_text("v2\n", encoding="utf-8")
    diffs = [
        subprocess.run(["git", "diff", "--quiet", "HEAD", "--", folder], cwd=repo, check=False).returncode
        for folder in (".agents/skills", ".claude/skills")
    ]
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "edit two skills")
    out_file = tmp / "gh-output"
    out_file.write_text("", encoding="utf-8")
    env = {**os.environ, "GITHUB_BASE_REF": "main", "GITHUB_OUTPUT": str(out_file)}
    subprocess.run(
        ["bash", "-e", "-c", _changes_script(station_tests_text)], cwd=repo, env=env, check=True, capture_output=True
    )
    outputs = dict(line.split("=", 1) for line in out_file.read_text(encoding="utf-8").splitlines() if "=" in line)
    changed = tuple(_git(repo, "diff", "--name-only", f"{BASE_REF}...HEAD").splitlines())
    return SkillEdit(frozenset(k for k, v in outputs.items() if v == "true"), changed, *diffs)


def skill_edit_failures(station_tests_text: str, cfe_net_text: str, tmp: Path) -> list[str]:
    """One message per job or net the skill edit leaves unfired, and per git reading that is not the real tree's."""
    edit = skill_edit(station_tests_text, tmp)
    failures = [f"the `changes` step left output `{job}` false" for job in _SKILL_EDIT_JOBS if job not in edit.fired]
    net_paths = trigger_paths(cfe_net_text)
    if not any(path.startswith(f".agents/skills/{_ESTATE_SKILL}/") for path in edit.changed):
        failures.append(f"the commit changed {list(edit.changed)}, not the estate skill's real folder")
    if not any(preflight_ci.filter_matches(net_paths, path) for path in edit.changed):
        failures.append(f"{_CFE_NET_REL} on.pull_request.paths matches none of {list(edit.changed)}")
    if (edit.real_tree_diff, edit.link_diff) != (1, 0):
        failures.append(
            f"git diff --quiet exited {edit.real_tree_diff} on .agents/skills and {edit.link_diff} on .claude/skills"
        )
    return failures


@pytest.fixture(scope="module")
def cfe_net_text() -> str:
    return (repo_root() / _CFE_NET_REL).read_text(encoding="utf-8")


@pytest.mark.usefixtures("workflow_changes_bash")
def test_an_estate_and_a_locked_skill_edit_fire_the_owners_and_the_cfe_net(
    workflow_text: str, cfe_net_text: str, tmp_path: Path
) -> None:
    """Story 164.11: the edit is seen under `.agents/skills` (git sees nothing below a link), fires mason's and
    steward's live halves and the conda-forge-expert net."""
    assert skill_edit_failures(workflow_text, cfe_net_text, tmp_path) == []


@pytest.mark.usefixtures("workflow_changes_bash")
def test_a_planted_filter_naming_the_harness_skill_folder_fails_the_skill_edit(
    workflow_text: str, cfe_net_text: str, tmp_path: Path
) -> None:
    """Story 164.11: filters that name `.claude/skills/` where they named the real folder never see the edit."""
    planted_tests = workflow_text.replace(".agents/skills", ".claude/skills/")
    planted_net = cfe_net_text.replace(f".agents/skills/{_ESTATE_SKILL}/", f".claude/skills/{_ESTATE_SKILL}/")
    assert planted_tests != workflow_text and planted_net != cfe_net_text
    failures = skill_edit_failures(planted_tests, planted_net, tmp_path)
    assert failures == [
        "the `changes` step left output `mason_live` false",
        "the `changes` step left output `steward_live` false",
        f"{_CFE_NET_REL} on.pull_request.paths matches none of "
        f"{sorted(f'.agents/skills/{skill}/SKILL.md' for skill in (_ESTATE_SKILL, _LOCKED_SKILL))}",
    ]


def test_removing_a_handoff_file_from_its_declaration_fails_the_meta_test() -> None:
    victim = f"{PACKAGES}/pyforge-marshal/tests/meta/test_tea_architecture_generator.py"
    declared = {job: dict(files) for job, files in ROOT_HANDOFF_INPUTS.items()}
    del declared["marshal_live"][victim]
    assert handoff_problems(derived_handoffs(), declared) == [
        f"marshal_live: `{victim}` hands the repo root to the code under test and is not in ROOT_HANDOFF_INPUTS"
    ]


def test_a_stale_handoff_declaration_fails_the_meta_test() -> None:
    declared = {job: dict(files) for job, files in ROOT_HANDOFF_INPUTS.items()}
    declared["warden_live"]["src/shared/packages/pyforge-warden/tests/unit/test_gone.py"] = (("docs/**",), "stale")
    problems = handoff_problems(derived_handoffs(), declared)
    assert problems == [
        "warden_live: ROOT_HANDOFF_INPUTS names `src/shared/packages/pyforge-warden/tests/unit/test_gone.py`, "
        "which hands no repo root to anything"
    ]


# --- AC6: no job loses a path -------------------------------------------------

# Story 124.2: a trigger a whole suite had moves to the half that runs its readers -- the live-tree half for a read
# outside the package (core's is `core`), both halves for the package itself and the shared surface.
ALL_JOBS = set(OUTPUTS)
PRESERVED: dict[str, set[str]] = {
    "src/shared/packages/pyforge-core/src/x.py": ALL_JOBS,
    "src/shared/packages/pyforge-testing-kit/src/x.py": ALL_JOBS,
    "pixi.toml": ALL_JOBS,
    "pixi.lock": ALL_JOBS,
    WORKFLOW_REL: ALL_JOBS,
    "presentations/deck/x.md": {live_output("herald")},
    "docs-site/x.md": {live_output("herald")},
    "scripts/tests/test_x.py": {live_output("atlas"), "core"},
    "tests/packaging/test_ot_handoffs.py": {live_output("atlas"), "core"},
    "scripts/ot_identity_dashboards.py": {live_output("atlas"), "core"},
    "scripts/conda-forge-packaging-inventory-operations_x.py": {live_output("atlas"), "core"},
    "src/shared/packages/django-pyforge/src/x.py": set(SUITES["testing_kit"]),
    "src/platform/config/flags.json": set(SUITES["testing_kit"]),
    **{f"src/shared/packages/pyforge-{s}/src/x.py": {*SUITES[s], "core"} for s in STATIONS},
}


@pytest.mark.usefixtures("workflow_changes_bash")
def test_no_trigger_the_workflow_had_before_is_lost(workflow_text: str) -> None:
    outputs = run_changes(workflow_text, PRESERVED)
    patterns = trigger_paths(workflow_text)
    lost = [
        f"{path}: lost output `{job}`"
        for path, jobs in PRESERVED.items()
        for job in sorted(jobs)
        if outputs[path].get(job) != "true"
    ]
    lost += [
        f"{path}: no longer matches on.pull_request.paths"
        for path in PRESERVED
        if not preflight_ci.filter_matches(patterns, path)
    ]
    assert not lost, "\n".join(lost)


# ---------------------------------------------------------------------------
# Story 117.26: the run's xdist workers share the derivation
# ---------------------------------------------------------------------------


def _cheapest_job() -> Job:
    jobs = load_jobs(workflow_file().read_text(encoding="utf-8"))
    return next(job for job in jobs if job.output == "testing_kit")


@pytest.mark.skipif(fcntl is None, reason="the shared derivation takes an fcntl lock; without it each process derives")
def test_a_shared_derivation_equals_the_one_derived_here(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    pixi = tomllib.loads(pixi_toml_file().read_text(encoding="utf-8"))
    job = _cheapest_job()
    here = derive_reads(job, pixi)
    assert reads_from_json(reads_to_json(here)) == here

    first = derive_shared(job, pixi, tmp_path)
    assert first == here and (tmp_path / f"{job.output}.json").is_file()

    def refuse(*_args: object) -> JobReads:
        raise AssertionError("a job written by another worker was derived again")

    monkeypatch.setattr(f"{__name__}.derive_reads", refuse)
    assert derive_shared(job, pixi, tmp_path) == here


@pytest.mark.skipif(fcntl is None, reason="the shared derivation takes an fcntl lock; without it each process derives")
def test_a_job_another_worker_holds_is_skipped_and_then_read(tmp_path: Path) -> None:
    pixi = tomllib.loads(pixi_toml_file().read_text(encoding="utf-8"))
    job = _cheapest_job()
    with (tmp_path / f"{job.output}.lock").open("w", encoding="utf-8") as held:
        fcntl.flock(held, fcntl.LOCK_EX)
        assert derive_shared(job, pixi, tmp_path, wait=False) is None
        assert not (tmp_path / f"{job.output}.json").exists()
    assert derive_shared(job, pixi, tmp_path, wait=False) == derive_reads(job, pixi)


def test_each_worker_starts_on_a_different_job_and_takes_every_job(monkeypatch: pytest.MonkeyPatch) -> None:
    jobs = load_jobs(workflow_file().read_text(encoding="utf-8"))
    monkeypatch.setenv("PYTEST_XDIST_WORKER_COUNT", "4")
    starts = []
    for index in range(4):
        monkeypatch.setenv("PYTEST_XDIST_WORKER", f"gw{index}")
        order = _worker_order(jobs)
        assert sorted(job.output for job in order) == sorted(job.output for job in jobs)
        starts.append(order[0].output)
    assert len(set(starts)) == 4, starts


def test_outside_xdist_the_derivation_is_not_shared(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("PYTEST_XDIST_TESTRUNUID", raising=False)
    assert _shared_dir() is None
