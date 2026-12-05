"""Story 117.49 (spec-pyforge-steward CAP-159): a lane whose reads reach past the tree always runs.

A full preflight reuses a lane's green verdict from the run its commit descends from when CI's own rules do not select
the lane for the change since (``preflight.plan_lane_reuse``). That is sound only for a lane whose verdict is a function
of the tree. Some lanes read more: a test that reads the checkout's own git refs or history (``origin/main``, the
branch's diff through ``changed_paths_since``, the checkout's log), a path under the home directory outside the
checkout (loop homes), or the network (GitHub). No path filter can name those reads, so such a lane always runs here.

``preflight.READS_PAST_THE_TREE_TASKS`` declares the set once. This test derives the same set from the lanes' tests
(the same static reading Story 98.1's ``test_station_tests_trigger_map.py`` applies to what a suite reads, extended
from tracked paths to refs, the home directory and the network) and fails by name when the declared set misses a lane
or names one more, when a lane in the set is reusable, and when a planted test that reads ``origin/main`` leaves its
lane out. A test that reads a temporary repository it made does not count: a ``tmp_path`` repository, a fixture built
on one, or a ``git init`` in the body.

The derivation is static and conservative: a marker anywhere in a lane's test tree (a helper included) counts, and a
lane with no test the reading can find (a linter, a detector sweep) reads nothing past the tree here -- CI's own rules
select it, and its verdict is the tree's.
"""

from __future__ import annotations

import ast
import shlex
import tomllib
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import pytest

from pyforge.steward import preflight

# Story 117.4 (spec-pyforge-steward:CAP-175): this module reads every lane's tests, the live tree outside its package,
# so it runs in the station's live-tree half and fires on what it reads (Story 98.1's rule).
pytestmark = pytest.mark.live_tree

REPO_ROOT = Path(__file__).resolve().parents[6]
PIXI = REPO_ROOT / "pixi.toml"
INVOKING_ENV = "pyforge-guild"

GIT_REFS = "git-refs"
GIT_HISTORY = "git-history"
HOME = "home"
NETWORK = "network"
COMMAND = "command"

#: ``git`` subcommands that read the checkout's refs or history, not its tree.
_GIT_HISTORY_COMMANDS = frozenset(
    {
        "log",
        "rev-list",
        "merge-base",
        "show",
        "for-each-ref",
        "ls-remote",
        "fetch",
        "describe",
        "blame",
        "shortlog",
        "reflog",
        "name-rev",
        "rev-parse",
        "cat-file",
    }
)
_GIT_REF_NAMES = ("origin/main", "refs/remotes", "origin/HEAD")
_GIT_REF_IDENTIFIERS = frozenset({"changed_paths_since", "BASE_REF"})
_HTTP_VERBS = frozenset({"get", "post", "request", "put", "delete", "head", "patch"})
#: A script a lane runs that runs pytest over a tree of its own: the lane's tests are that tree's. Read from the script
#: by hand, since no static reading of a shell script finds it; ``test_a_script_test_tree_is_still_what_the_script_runs``
#: fails when the script stops running pytest or the tree is gone.
SCRIPT_TEST_TREES: Mapping[str, tuple[str, ...]] = {
    "scripts/platform-ci-local.sh": ("src/platform/tests",),
}


def _dotted(node: ast.AST) -> str:
    parts: list[str] = []
    while isinstance(node, ast.Attribute):
        parts.append(node.attr)
        node = node.value
    if isinstance(node, ast.Name):
        parts.append(node.id)
    return ".".join(reversed(parts))


def _strings(node: ast.AST) -> list[str]:
    return [n.value for n in ast.walk(node) if isinstance(n, ast.Constant) and isinstance(n.value, str)]


def _params(func: ast.FunctionDef | ast.AsyncFunctionDef) -> list[str]:
    args = func.args
    return [a.arg for a in [*args.posonlyargs, *args.args, *args.kwonlyargs]]


def _is_fixture(func: ast.FunctionDef | ast.AsyncFunctionDef) -> bool:
    for decorator in func.decorator_list:
        target = decorator.func if isinstance(decorator, ast.Call) else decorator
        if _dotted(target).endswith("fixture"):
            return True
    return False


def markers(node: ast.AST) -> dict[str, int]:
    """Each way the code under ``node`` reads past the tree, with the first line that does."""
    found: dict[str, int] = {}

    def note(kind: str, line: int) -> None:
        found.setdefault(kind, line)

    for sub in ast.walk(node):
        line = getattr(sub, "lineno", 0)
        if isinstance(sub, ast.Constant) and isinstance(sub.value, str):
            text = sub.value
            if any(name in text for name in _GIT_REF_NAMES):
                note(GIT_REFS, line)
            if ".bmad-loops" in text or text == "~" or text.startswith("~/"):
                note(HOME, line)
            if "api.github.com" in text:
                note(NETWORK, line)
            words = text.split()
            if len(words) > 1 and words[0] == "git" and words[1] in _GIT_HISTORY_COMMANDS:
                note(GIT_HISTORY, line)
        elif isinstance(sub, ast.Name) and sub.id in _GIT_REF_IDENTIFIERS:
            note(GIT_REFS, line)
        elif isinstance(sub, ast.Attribute):
            if sub.attr in _GIT_REF_IDENTIFIERS:
                note(GIT_REFS, line)
            if _dotted(sub).endswith("mark.network"):
                note(NETWORK, line)
        elif isinstance(sub, ast.Call):
            dotted = _dotted(sub.func)
            last = dotted.rsplit(".", 1)[-1]
            if dotted.endswith("Path.home") or last == "expanduser":
                note(HOME, line)
            if last in ("urlopen", "create_connection") or (
                dotted.split(".")[0] in ("requests", "httpx") and last in _HTTP_VERBS
            ):
                note(NETWORK, line)
            if "git" in last.lower():
                named = [s for arg in sub.args for s in _strings(arg)]
                if any(s in _GIT_HISTORY_COMMANDS for s in named):
                    note(GIT_HISTORY, line)
        if isinstance(sub, ast.List | ast.Tuple) and sub.elts and isinstance(sub.elts[0], ast.Constant):
            names = [e.value for e in sub.elts if isinstance(e, ast.Constant) and isinstance(e.value, str)]
            if sub.elts[0].value == "git" and any(n in _GIT_HISTORY_COMMANDS for n in names):
                note(GIT_HISTORY, line)
            if sub.elts[0].value == "gh":
                note(NETWORK, line)
    return found


def module_reasons(rel: str, text: str) -> dict[str, str]:
    """``{kind: "path:line"}`` for the reads past the tree in one test module.

    A test (or fixture, or helper) that reads a temporary repository it made does not count for the git and home
    kinds: it takes a ``tmp*`` fixture or a fixture built on one, or runs ``git init``, or uses ``tempfile``. The
    network is never exempt: no temporary directory stands in for GitHub.
    """
    try:
        tree = ast.parse(text)
    except SyntaxError:
        return {}
    funcs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef | ast.AsyncFunctionDef)]
    temp_fixtures: set[str] = set()
    grew = True
    while grew:
        grew = False
        for func in funcs:
            if (
                _is_fixture(func)
                and func.name not in temp_fixtures
                and any(p.startswith("tmp") or p in temp_fixtures for p in _params(func))
            ):
                temp_fixtures.add(func.name)
                grew = True

    reasons: dict[str, str] = {}

    def add(found: Mapping[str, int], *, exempt: bool) -> None:
        for kind, line in found.items():
            if exempt and kind != NETWORK:
                continue
            reasons.setdefault(kind, f"{rel}:{line}")

    scoped: list[ast.FunctionDef | ast.AsyncFunctionDef] = []
    for stmt in tree.body:
        if isinstance(stmt, ast.FunctionDef | ast.AsyncFunctionDef):
            scoped.append(stmt)
        elif isinstance(stmt, ast.ClassDef):
            for inner in stmt.body:
                if isinstance(inner, ast.FunctionDef | ast.AsyncFunctionDef):
                    scoped.append(inner)
                else:
                    add(markers(inner), exempt=False)
        else:
            add(markers(stmt), exempt=False)
    for func in scoped:
        found = markers(func)
        if not found:
            continue
        temporary = any(p.startswith("tmp") or p in temp_fixtures for p in _params(func))
        if not temporary:
            temporary = "init" in _strings(func) or any(
                isinstance(c, ast.Call) and _dotted(c.func).startswith("tempfile.") for c in ast.walk(func)
            )
        add(found, exempt=temporary)
    return reasons


def _cmd(task: Mapping[str, Any]) -> str:
    cmd = task.get("cmd", "")
    return " ".join(str(part) for part in cmd) if isinstance(cmd, list) else str(cmd)


def _under(rel: str, sources: Mapping[str, str]) -> list[str]:
    """Every Python file at or under ``rel``: the tracked tree, and the planted ``sources``."""
    path = REPO_ROOT / rel
    files = {str(p.relative_to(REPO_ROOT)) for p in path.rglob("*.py")} if path.is_dir() else set()
    if path.is_file() and path.suffix == ".py":
        files.add(rel)
    files.update(s for s in sources if s == rel or s.startswith(rel.rstrip("/") + "/"))
    return sorted(files)


def lane_test_files(command: str, sources: Mapping[str, str] | None = None) -> list[str]:
    """The Python files a lane's command points pytest at: path arguments (a file or a directory), the ``file::test``
    of a named test, and a ``@listfile`` of them. ``scripts/`` arguments are tools, not tests."""
    planted = sources or {}
    try:
        tokens = shlex.split(command.replace("&&", " && "))
    except ValueError:
        tokens = command.split()
    targets: list[str] = []
    for token in tokens:
        targets.extend(SCRIPT_TEST_TREES.get(token, ()))
        if token.startswith("@"):
            listing = REPO_ROOT / token[1:]
            if listing.is_file():
                for line in listing.read_text(encoding="utf-8").splitlines():
                    if line.strip() and not line.lstrip().startswith("#"):
                        targets.append(line.strip().split("::")[0])
            continue
        target = token.split("::")[0]
        if target.startswith("-") or target.startswith("scripts/"):
            continue
        in_tree = (REPO_ROOT / target).exists() and (target.endswith(".py") or (REPO_ROOT / target).is_dir())
        if in_tree or any(s == target or s.startswith(target.rstrip("/") + "/") for s in planted):
            targets.append(target)
    files: dict[str, None] = {}
    for target in targets:
        for rel in _under(target, planted):
            files[rel] = None
    return list(files)


def lane_reasons(command: str, sources: Mapping[str, str] | None = None) -> dict[str, str]:
    """Why the lane reads past the tree: its own command (``--base origin/main``) or a test it runs."""
    planted = sources or {}
    reasons: dict[str, str] = {}
    if any(name in command for name in _GIT_REF_NAMES):
        reasons[COMMAND] = command.strip()[:120]
    for rel in lane_test_files(command, planted):
        text = planted[rel] if rel in planted else (REPO_ROOT / rel).read_text(encoding="utf-8", errors="replace")
        for kind, where in module_reasons(rel, text).items():
            reasons.setdefault(kind, where)
    return reasons


def derive(pixi: Mapping[str, Any], sources: Mapping[str, str] | None = None) -> dict[str, dict[str, str]]:
    """``{task: {kind: evidence}}`` for each lane of ``pr-preflight-lanes`` whose reads reach past the tree."""
    out: dict[str, dict[str, str]] = {}
    for lane in preflight.list_preflight_lanes(dict(pixi), invoking_env=INVOKING_ENV):
        task = preflight._find_task(dict(pixi), lane.task)  # noqa: SLF001
        reasons = lane_reasons(_cmd(task or {}), sources)
        if reasons:
            out.setdefault(lane.task, {}).update(reasons)
    return out


def problems(derived: Mapping[str, Mapping[str, str]], declared: frozenset[str]) -> list[str]:
    """What is wrong with ``declared``: each lane named, with the read that puts it in the set."""
    found = [
        f"lane {task!r} reads past the tree ({', '.join(f'{kind} at {where}' for kind, where in reasons.items())}) "
        "but is not in preflight.READS_PAST_THE_TREE_TASKS"
        for task, reasons in sorted(derived.items())
        if task not in declared
    ]
    found += [
        f"lane {task!r} is in preflight.READS_PAST_THE_TREE_TASKS but no test in it reads past the tree"
        for task in sorted(declared)
        if task not in derived
    ]
    return found


def _pixi() -> dict[str, Any]:
    return tomllib.loads(PIXI.read_text(encoding="utf-8"))


# ---------------------------------------------------------------------------
# The declared set is the derived set
# ---------------------------------------------------------------------------


def test_the_declared_set_is_the_set_derived_from_the_lanes_tests() -> None:
    derived = derive(_pixi())
    assert not problems(derived, preflight.READS_PAST_THE_TREE_TASKS), "\n".join(
        problems(derived, preflight.READS_PAST_THE_TREE_TASKS)
    )


def test_the_derivation_is_not_blind() -> None:
    """Non-vacuity: the lanes the spec names read past the tree, and a plain linter does not."""
    derived = derive(_pixi())
    assert {"pyforge-steward-test", "pyforge-marshal-test", "scripts-lib-test"} <= set(derived)
    assert GIT_REFS in derived["pyforge-steward-test"]
    assert COMMAND in derived["pyforge-steward-coverage-gate"], "a gate that is told --base origin/main reads refs"
    assert "ruff" not in derived and "mypy" not in derived


def test_a_script_test_tree_is_still_what_the_script_runs() -> None:
    for script, trees in SCRIPT_TEST_TREES.items():
        assert "pytest" in (REPO_ROOT / script).read_text(encoding="utf-8"), f"{script} no longer runs pytest"
        for tree in trees:
            assert (REPO_ROOT / tree).is_dir(), f"{script} names {tree}, which is gone"
    derived = derive(_pixi())
    assert "platform-ci-local-test" in derived, (
        "the platform tests read origin/main; the lane that runs them always runs"
    )


def test_every_lane_in_the_set_is_a_lane_of_the_graph() -> None:
    tasks = {lane.task for lane in preflight.list_preflight_lanes(_pixi(), invoking_env=INVOKING_ENV)}
    assert preflight.READS_PAST_THE_TREE_TASKS <= tasks, sorted(preflight.READS_PAST_THE_TREE_TASKS - tasks)


# ---------------------------------------------------------------------------
# A planted test
# ---------------------------------------------------------------------------

_PLANTED_PIXI: dict[str, Any] = {
    "feature": {
        "guild-tasks": {
            "tasks": {
                "pr-preflight-lanes": {"depends-on": ["planted-test", "calm-test"]},
                "planted-test": {"cmd": "pytest src/planted/tests -q"},
                "calm-test": {"cmd": "pytest src/calm/tests -q"},
            }
        }
    }
}


def _planted(body: str, *, calm: str = "def test_it() -> None:\n    assert True\n") -> dict[str, str]:
    return {"src/planted/tests/test_x.py": body, "src/calm/tests/test_y.py": calm}


@pytest.mark.parametrize(
    ("kind", "body"),
    [
        (GIT_REFS, 'def test_it() -> None:\n    base = "refs/remotes/origin/main"\n    assert base\n'),
        (
            GIT_REFS,
            "from x import changed_paths_since\n\ndef test_it() -> None:\n    assert changed_paths_since\n",
        ),
        (
            GIT_HISTORY,
            'import subprocess\n\ndef test_it() -> None:\n    subprocess.run(["git", "log", "-1"], check=True)\n',
        ),
        (HOME, "from pathlib import Path\n\ndef test_it() -> None:\n    assert Path.home()\n"),
        (HOME, 'def test_it() -> None:\n    loops = "~/.bmad-loops"\n    assert loops\n'),
        (NETWORK, 'def test_it() -> None:\n    url = "https://api.github.com/repos"\n    assert url\n'),
    ],
)
def test_a_planted_test_that_reads_past_the_tree_puts_its_lane_in_the_set(kind: str, body: str) -> None:
    derived = derive(_PLANTED_PIXI, _planted(body))
    assert set(derived) == {"planted-test"}, "the calm lane must stay out"
    assert kind in derived["planted-test"]
    named = problems(derived, frozenset())
    assert len(named) == 1 and "planted-test" in named[0], "a lane the declared set leaves out fails by name"
    assert problems(derived, frozenset({"planted-test"})) == []


def test_a_test_that_reads_a_temporary_repository_it_made_does_not_count() -> None:
    for body in (
        # a tmp_path repository
        'def test_it(tmp_path) -> None:\n    ref = "refs/remotes/origin/main"\n    assert tmp_path and ref\n',
        # a fixture built on one
        "import pytest\n\n@pytest.fixture\ndef repo(tmp_path):\n    return tmp_path\n\n"
        'def test_it(repo) -> None:\n    assert "origin/main" and repo\n',
        # a git init in the body
        'import subprocess\n\ndef test_it() -> None:\n    subprocess.run(["git", "init"])\n'
        '    subprocess.run(["git", "log"])\n    assert "origin/main"\n',
    ):
        assert derive(_PLANTED_PIXI, _planted(body)) == {}, body


def test_the_network_is_never_exempt_for_a_temporary_directory() -> None:
    body = 'def test_it(tmp_path) -> None:\n    assert "api.github.com" and tmp_path\n'
    assert set(derive(_PLANTED_PIXI, _planted(body))) == {"planted-test"}


def test_a_lane_told_a_git_base_by_its_own_command_reads_refs() -> None:
    pixi: dict[str, Any] = {
        "feature": {
            "guild-tasks": {
                "tasks": {
                    "pr-preflight-lanes": {"depends-on": ["gate"]},
                    "gate": {"cmd": "python scripts/gate.py --base origin/main --head HEAD"},
                }
            }
        }
    }
    assert COMMAND in derive(pixi)["gate"]


# ---------------------------------------------------------------------------
# No lane in the set is reusable
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class _Verdicts:
    """A selection that selects no lane at all: whatever is not reused here is held back by something other than
    the change since."""

    all_reason: str | None = None

    def is_selected(self, _lane: object) -> bool:
        return False


def _green_source(lanes: Sequence[preflight.Lane]) -> dict[str, Any]:
    return {
        "run_id": "11111111-1111-4111-8111-111111111111",
        "mode": "full",
        "verdict": "ok",
        "lanes": [{"task": lane.task, "environment": lane.environment, "status": "ok"} for lane in lanes],
    }


def test_no_lane_in_the_set_is_ever_reused() -> None:
    """Whatever CI's rules say about the change since, a lane in the set runs; one outside it is reused."""
    lanes = preflight.list_preflight_lanes(_pixi(), invoking_env=INVOKING_ENV)
    plan = preflight.plan_lane_reuse(lanes, _green_source(lanes), _Verdicts(), withdrawn=frozenset())
    reused_tasks = {task for task, _env in plan}
    named = sorted(reused_tasks & preflight.READS_PAST_THE_TREE_TASKS)
    assert not named, f"lane(s) {named} read past the tree and must always run, but are reusable"
    assert reused_tasks, "non-vacuity: some lane outside the set is reused when the change since selects none"
    assert preflight.PROVE_ROWS_TASK not in reused_tasks
