"""Which preflight lanes would CI run for this diff? (Story 71.2, CAP-159.)

Reads ``.github/workflows/*.yml`` at run time and answers, per lane, the question the
workflow files themselves answer: does a ``pull_request`` workflow carrying this lane's
step fire for the changed paths, and does that step's job condition hold?

Nothing here is a copy of CI's rules. There is no path list, no station list and no
lane-to-workflow table in this module:

* a lane's CI counterpart is found by reading each ``pull_request`` workflow's ``run:``
  steps -- ``pixi run … <task>`` where the task is the lane's own or has it in its
  ``depends-on`` closure, or a step carrying the lane's own command line;
* a lane that ``docs/governance/ci-surfaces.yaml`` names as a ``kind: ci-job`` row's
  ``local_twin`` (the twin's first word is the task) takes that whole job as its CI
  counterpart, whatever its steps run (steward Story 153.2): it runs when the workflow's
  own rules would run that job -- its trigger, its ``changes`` outputs, its ``if:`` and its
  matrix -- and is skipped when they would not;
* a twin whose row says ``trigger: main`` stands for a job that runs on the push to ``main``
  a merge makes and never on the pull request (steward Story 117.48): it is judged through
  the workflow's ``on.push`` and the job's ``if:`` read for that push, so a green preflight
  answers for what ``main`` will run (:func:`main_only_jobs` derives the same set from the
  workflows alone, and a steward meta-test holds the registry's marks to it);
* ``on.pull_request.paths`` is matched by GitHub's filter-pattern rules (``*`` stops at
  ``/``, ``**`` crosses it -- never ``fnmatch``);
* ``needs.<job>.outputs.<x>`` comes from running the workflow's own ``changes`` job shell
  in the repository, with ``github.event_name`` = ``pull_request``, ``GITHUB_BASE_REF`` =
  the base branch and a scratch ``GITHUB_OUTPUT``.

The changed paths are ``git diff --name-only refs/remotes/origin/<base>...HEAD`` plus the
working tree's staged, unstaged and untracked paths. A dirty tree can only add lanes: the
workflow rules are evaluated once against the committed diff and, when the tree is dirty,
once more against a throw-away snapshot commit of the working tree; a lane runs if either
evaluation selects it.

The base is ``main`` unless ``PYFORGE_PREFLIGHT_BASE`` names another branch (steward Story 71.15,
operator ruling (co)): a branch bound for that branch is judged as a pull request into it -- its diff
against ``refs/remotes/origin/<base>``, the workflows' branch filters and ``github.base_ref`` read
for it, and a main-only twin judged as the push to it a merge makes. :func:`base_branch` is the one
place the variable is read.

Anything the reader cannot evaluate runs the lane and says so: no
``refs/remotes/origin/<base>``, a ``paths-ignore``, another ``if:`` shape, a matrix it cannot
expand, a ``changes`` step that fails, a lane with no CI counterpart.
"""

from __future__ import annotations

import ast
import functools
import json
import os
import re
import shlex
import shutil
import sys
import tempfile
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass, field
from datetime import UTC, datetime, timedelta
from pathlib import Path
from typing import Any, Protocol

import yaml
from pyforge.core.errors import PyforgeError
from pyforge.core.process import PosixProcess, ProcessError, ProcessResult

from .root_layout import STATION_PACKAGES

BASE_BRANCH = "main"
BASE_REF = f"refs/remotes/origin/{BASE_BRANCH}"
#: Steward Story 71.15 (CAP-159, ruling (co)): the variable that names the branch a run's diff is read against.
BASE_ENV = "PYFORGE_PREFLIGHT_BASE"
#: A branch name as a base: path segments of letters, digits, ``.``, ``_`` and ``-``, each starting with a letter or
#: a digit -- never a revision (``origin/main~2``), a full refname (``refs/...``) or a name git would refuse.
_BASE_NAME = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*(?:/[A-Za-z0-9][A-Za-z0-9._-]*)*")
#: Names git reads as a pseudo-ref, never as a branch: ``refs/remotes/origin/HEAD`` is the remote's default branch, so
#: ``PYFORGE_PREFLIGHT_BASE=HEAD`` would read main's diff and post a ``:HEAD`` receipt (steward Story 71.15's review).
GIT_SPECIAL_NAMES = frozenset(
    {
        "HEAD",
        "FETCH_HEAD",
        "ORIG_HEAD",
        "MERGE_HEAD",
        "CHERRY_PICK_HEAD",
        "REVERT_HEAD",
        "REBASE_HEAD",
        "BISECT_HEAD",
        "AUTO_MERGE",
    }
)
#: Steward Story 117.48: the two events a job is judged on -- a pull request, and the push to main a merge makes --
#: and the ref that push carries.
PULL_REQUEST_EVENT = "pull_request"
PUSH_EVENT = "push"
MAIN_REF = f"refs/heads/{BASE_BRANCH}"
WORKFLOWS_RELATIVE = Path(".github") / "workflows"

_SCRIPT_TIMEOUT_S = 300.0
_SEPARATORS = frozenset({"|", "&&", "||", ";", "&"})
_PIXI_VALUE_FLAGS = frozenset({"--manifest-path", "--color"})
_PYTHON_INTERPRETERS = frozenset({"python", "python3"})
_PR_FIRING_TYPES = frozenset({"opened", "synchronize", "reopened"})
_PR_RECOGNISED_KEYS = frozenset({"paths", "branches", "types"})
_PUSH_RECOGNISED_KEYS = frozenset({"paths", "branches", "tags", "paths-ignore"})

_EXPRESSION = re.compile(r"\$\{\{(.*?)\}\}", re.DOTALL)
_STRING_LITERAL = re.compile(r"'((?:[^']|'')*)'")
_NEEDS_CONDITION = re.compile(r"needs\.([\w-]+)\.outputs\.([\w-]+)\s*(==|!=)\s*'([^']*)'")
_MATRIX_CONDITION = re.compile(r"matrix\.([\w-]+)\s*(==|!=)\s*'([^']*)'")
_FROM_JSON = re.compile(r"\$\{\{\s*fromJSON\(\s*needs\.([\w-]+)\.outputs\.([\w-]+)\s*\)\s*\}\}", re.IGNORECASE)
_STEP_OUTPUT = re.compile(r"\$\{\{\s*steps\.([\w-]+)\.outputs\.([\w-]+)\s*\}\}")
_OUTPUT_HEREDOC = re.compile(r"([^=<\s]+)<<(\S+)")


class LaneLike(Protocol):
    @property
    def task(self) -> str: ...

    @property
    def environment(self) -> str: ...


class _Unevaluable(PyforgeError, Exception):
    """A rule the reader does not recognise; its text is journaled and the lane runs."""


class _SelectAll(Exception):
    """The diff cannot be read; every lane runs and the journal says why."""


class PreflightBaseError(PyforgeError, ValueError):
    """``PYFORGE_PREFLIGHT_BASE`` holds something that is not a branch name (steward Story 71.15)."""


def base_branch(environ: Mapping[str, str] | None = None) -> str:
    """The branch a run's diff is read against (steward Story 71.15, CAP-159, operator ruling (co)).

    ``PYFORGE_PREFLIGHT_BASE`` names it; unset or empty, it is ``main``. A value that is not a plain branch name is
    refused (:class:`PreflightBaseError`), never read as ``main``: the run that asked for another base must not be
    judged against main without saying so. Whether ``refs/remotes/origin/<base>`` exists is the caller's to check.
    """
    raw = os.environ.get(BASE_ENV, "") if environ is None else environ.get(BASE_ENV, "")
    name = raw.strip()
    if not name:
        return BASE_BRANCH
    if not _BASE_NAME.fullmatch(name) or ".." in name or name.endswith(".lock") or name.startswith("refs/"):
        raise PreflightBaseError(
            f"{BASE_ENV}={raw!r} is not a branch name (path segments of letters, digits, '.', '_' and '-'); "
            f"name the branch the pull request targets, or unset it to read the diff against {BASE_BRANCH}"
        )
    if name in GIT_SPECIAL_NAMES:
        raise PreflightBaseError(
            f"{BASE_ENV}={raw!r} is not a branch name: git treats it specially (a pseudo-ref); "
            f"name the branch the pull request targets, or unset it to read the diff against {BASE_BRANCH}"
        )
    return name


def base_ref(branch: str) -> str:
    """The remote-tracking ref a base branch is read from: never a short name a local branch could shadow."""
    return f"refs/remotes/origin/{branch}"


def base_resolves(repo_root: Path, branch: str, *, process: PosixProcess | None = None) -> bool:
    """Whether ``refs/remotes/origin/<branch>`` names a commit in ``repo_root``."""
    probe = _git(
        process or PosixProcess(), repo_root, ["rev-parse", "--verify", "--quiet", base_ref(branch)], _git_env()
    )
    return probe.returncode == 0


#: Story 169.1: how long ``git ls-remote origin`` may take before the base-containment verdict falls back to the local
#: ref, and the local-only refs warning gives up, silently.
_LS_REMOTE_TIMEOUT_S = 30.0

#: Where a containment verdict read the base's tip: ``origin`` itself (``git ls-remote``), or, when ``origin`` cannot be
#: read, the local ``refs/remotes/origin/<base>``, which a fetch may not have moved.
SOURCE_ORIGIN = "origin"
SOURCE_LOCAL = "local"


@dataclass(frozen=True)
class Containment:
    """Whether ``HEAD`` holds the base's tip, and where that tip was read: ``contained`` is ``None`` when git cannot
    tell; ``tip`` the commit compared against, when known; ``why`` a detail for a verdict that is ``None``."""

    contained: bool | None
    source: str
    tip: str = ""
    why: str = ""

    def note(self, branch: str) -> str | None:
        """What a verdict read from the local ref must say, so nobody reads it as ``origin``'s word; ``None`` when
        origin was read, or when the local ref judged nothing (``contained`` is ``None``: ``why`` says so)."""
        if self.source != SOURCE_LOCAL or self.contained is None:
            return None
        return (
            f"origin could not be read, so this was judged against the local {base_ref(branch)}, which may be stale "
            f"(git fetch origin {branch} when online)"
        )


def head_contains_base(repo_root: Path, branch: str, *, process: PosixProcess | None = None) -> Containment:
    """Whether ``HEAD`` contains the tip of ``origin/<branch>`` (``git merge-base --is-ancestor``), judged against the
    tip ``origin`` serves now (``git ls-remote origin refs/heads/<branch>``): CI tests a pull request's merge into
    the base as the base stands, and the local ``refs/remotes/origin/<branch>`` is only as new as the last fetch (steward
    Story 169.1, STEWRD-CAP-208). A tip that is not in this repository is one ``HEAD`` cannot hold.

    Only when ``origin`` cannot be read (offline, no such remote, a timeout) does the local ref stand in, and the
    result says so (:attr:`Containment.source`, :meth:`Containment.note`). ``contained`` is ``None`` when git cannot
    tell: the base has no branch on ``origin``, or no usable local ref in the offline case.
    """
    proc = process or PosixProcess()
    env = {**_git_env(), "GIT_TERMINAL_PROMPT": "0"}
    wanted = f"refs/heads/{branch}"
    remote = _run(proc, ["git", "ls-remote", "origin", wanted], repo_root, env, _LS_REMOTE_TIMEOUT_S)
    if remote.returncode == 0:
        tip = next((line.split("\t", 1)[0] for line in remote.stdout.splitlines() if line.endswith(f"\t{wanted}")), "")
        if not tip:
            return Containment(None, SOURCE_ORIGIN, why=f"origin has no branch {branch}")
        if _git(proc, repo_root, ["cat-file", "-e", f"{tip}^{{commit}}"], env).returncode != 0:
            return Containment(False, SOURCE_ORIGIN, tip)  # origin's tip was never fetched, so HEAD cannot hold it
        return _is_ancestor(proc, repo_root, tip, env, SOURCE_ORIGIN)
    local = _git(proc, repo_root, ["rev-parse", "--verify", "--quiet", f"{base_ref(branch)}^{{commit}}"], env)
    if local.returncode != 0:
        return Containment(None, SOURCE_LOCAL, why=f"origin could not be read and {base_ref(branch)} does not resolve")
    return _is_ancestor(proc, repo_root, local.stdout.strip(), env, SOURCE_LOCAL)


def _is_ancestor(proc: PosixProcess, repo_root: Path, tip: str, env: Mapping[str, str], source: str) -> Containment:
    probe = _git(proc, repo_root, ["merge-base", "--is-ancestor", tip, "HEAD"], env)
    if probe.returncode in (0, 1):
        return Containment(probe.returncode == 0, source, tip)
    return Containment(None, source, tip, why=f"git merge-base exited {probe.returncode}: {probe.stderr.strip()}")


def local_only_refs(repo_root: Path, *, process: PosixProcess | None = None) -> tuple[str, ...] | None:
    """The local branches and tags ``origin`` lacks, by name (``git for-each-ref`` against ``git ls-remote origin``),
    the checked-out branch excepted, since a push is about to carry it; ``None`` when either side cannot be read.

    A check that reads git history sees these refs here and never in CI's two-commit checkout (Story 169.1)."""
    proc = process or PosixProcess()
    env = {**_git_env(), "GIT_TERMINAL_PROMPT": "0"}
    local = _run(proc, ["git", "for-each-ref", "--format=%(refname)", "refs/heads", "refs/tags"], repo_root, env)
    if local.returncode != 0:
        return None
    remote = _run(proc, ["git", "ls-remote", "--heads", "--tags", "origin"], repo_root, env, _LS_REMOTE_TIMEOUT_S)
    if remote.returncode != 0:
        return None
    on_origin = {line.split("\t", 1)[1].removesuffix("^{}") for line in remote.stdout.splitlines() if "\t" in line}
    current = _run(proc, ["git", "symbolic-ref", "--quiet", "HEAD"], repo_root, env).stdout.strip()
    return tuple(ref for ref in local.stdout.split() if ref not in on_origin and ref != current)


@dataclass(frozen=True)
class LaneVerdict:
    task: str
    environment: str
    selected: bool
    reason: str = ""  # why it runs
    workflow: str = ""  # why it is skipped: the workflow(s) ...
    rule: str = ""  # ... and the rule(s)


@dataclass(frozen=True)
class Selection:
    base_ref: str
    all_reason: str | None
    changed_paths: tuple[str, ...]
    dirty_paths: tuple[str, ...]
    verdicts: tuple[LaneVerdict, ...]

    def is_selected(self, lane: LaneLike) -> bool:
        return any(v.selected for v in self.verdicts if v.task == lane.task and v.environment == lane.environment)

    def to_journal(self) -> dict[str, Any]:
        return {
            "mode": "all" if self.all_reason else "diff",
            "all_reason": self.all_reason,
            "base_ref": self.base_ref,
            "changed_paths": len(self.changed_paths),
            "dirty_paths": len(self.dirty_paths),
            "selected": [
                {"lane": v.task, "environment": v.environment, "reason": v.reason} for v in self.verdicts if v.selected
            ],
            "skipped": [
                {"lane": v.task, "environment": v.environment, "workflow": v.workflow, "rule": v.rule}
                for v in self.verdicts
                if not v.selected
            ],
        }


# ---------------------------------------------------------------------------
# GitHub's filter-pattern rules (never fnmatch)
# ---------------------------------------------------------------------------


def _glob_to_regex(pattern: str) -> re.Pattern[str]:
    """GitHub Actions filter pattern -> regex: ``*`` stops at ``/``, ``**`` crosses it,
    ``?`` / ``+`` quantify the preceding character, ``[...]`` is a class (``[!`` negates)."""
    atoms: list[str] = []
    i, n = 0, len(pattern)
    while i < n:
        char = pattern[i]
        if char == "*":
            j = i
            while j < n and pattern[j] == "*":
                j += 1
            atoms.append(".*" if j - i >= 2 else "[^/]*")
            i = j
            continue
        if char in "?+" and atoms:
            atoms[-1] = f"(?:{atoms[-1]}){char}"
        elif char == "[" and (close := pattern.find("]", i + 2)) != -1:
            body = pattern[i + 1 : close]
            body = "^" + body[1:] if body.startswith("!") else body
            atoms.append("[" + body.replace("\\", "\\\\") + "]")
            i = close
        elif char == "\\" and i + 1 < n:
            i += 1
            atoms.append(re.escape(pattern[i]))
        else:
            atoms.append(re.escape(char))
        i += 1
    return re.compile("".join(atoms), re.DOTALL)


def filter_matches(patterns: Sequence[str], path: str) -> bool:
    """True when ``path`` passes a GitHub ``paths`` / ``branches`` filter: the last pattern
    that matches it decides, a ``!`` pattern excludes."""
    matched = False
    for pattern in patterns:
        negated = pattern.startswith("!")
        if _glob_to_regex(pattern[1:] if negated else pattern).fullmatch(path):
            matched = not negated
    return matched


# ---------------------------------------------------------------------------
# Workflows
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Workflow:
    file: str
    data: dict[Any, Any]

    @property
    def jobs(self) -> dict[str, Any]:
        jobs = self.data.get("jobs")
        return jobs if isinstance(jobs, dict) else {}

    @property
    def pull_request(self) -> dict[str, Any] | None:
        """The ``on.pull_request`` block (``{}`` for a bare trigger), or ``None`` without one."""
        # PyYAML (YAML 1.1) reads the bare `on:` key as the boolean True.
        trigger = self.data.get("on", self.data.get(True))
        if trigger == "pull_request":
            return {}
        if isinstance(trigger, list):
            return {} if "pull_request" in trigger else None
        if isinstance(trigger, dict) and "pull_request" in trigger:
            block = trigger["pull_request"]
            if block is None:
                return {}
            return dict(block) if isinstance(block, dict) else {"<not a mapping>": block}
        return None

    @property
    def push(self) -> dict[str, Any] | None:
        """The ``on.push`` block, or ``None`` when the workflow has no push trigger."""
        trigger = self.data.get("on", self.data.get(True))
        if trigger == "push":
            return {}
        if isinstance(trigger, list):
            return {} if "push" in trigger else None
        if isinstance(trigger, dict) and "push" in trigger:
            block = trigger["push"]
            if block is None:
                return {}
            return dict(block) if isinstance(block, dict) else {"<not a mapping>": block}
        return None


def load_workflows(repo_root: Path) -> list[Workflow]:
    directory = repo_root / WORKFLOWS_RELATIVE
    workflows: list[Workflow] = []
    for path in sorted([*directory.glob("*.yml"), *directory.glob("*.yaml")]):
        try:
            data = yaml.safe_load(path.read_text(encoding="utf-8"))
        except (OSError, yaml.YAMLError) as exc:
            raise _SelectAll(f"{path.name} cannot be read: {exc}") from exc
        if isinstance(data, dict):
            workflows.append(Workflow(file=path.name, data=data))
    return workflows


def _as_list(value: Any) -> list[str]:
    if isinstance(value, str):
        return [value]
    if isinstance(value, list):
        return [str(item) for item in value]
    raise _Unevaluable(f"filter {value!r} is neither a string nor a list")


def _pull_request_fires(config: dict[str, Any], paths: Sequence[str], *, base: str = BASE_BRANCH) -> tuple[bool, str]:
    """Whether a pull request into ``base`` (Story 71.15) that changes ``paths`` starts the workflow."""
    unknown = sorted(str(key) for key in config if key not in _PR_RECOGNISED_KEYS)
    if unknown:
        raise _Unevaluable(f"on.pull_request.{', '.join(unknown)} is not recognised")
    if "types" in config and not _PR_FIRING_TYPES.intersection(_as_list(config["types"])):
        raise _Unevaluable(f"on.pull_request.types {config['types']!r} holds none of {sorted(_PR_FIRING_TYPES)}")
    if "branches" in config and not filter_matches(_as_list(config["branches"]), base):
        return False, f"on.pull_request.branches {config['branches']!r} excludes {base}"
    if "paths" in config:
        patterns = _as_list(config["paths"])
        if not patterns:
            raise _Unevaluable("on.pull_request.paths is empty")
        if any(filter_matches(patterns, path) for path in paths):
            return True, "on.pull_request.paths matches a changed path"
        return False, f"on.pull_request.paths: none of the {len(paths)} changed paths matches"
    return True, "on.pull_request has no paths filter"


def _push_fires(config: dict[str, Any], paths: Sequence[str], *, base: str = BASE_BRANCH) -> tuple[bool, str]:
    """Whether the push to ``base`` that changes ``paths`` starts the workflow (Story 71.15: the merge's push)."""
    unknown = sorted(str(key) for key in config if key not in _PUSH_RECOGNISED_KEYS)
    if unknown:
        raise _Unevaluable(f"on.push.{', '.join(unknown)} is not recognised")
    if "branches" in config and not filter_matches(_as_list(config["branches"]), base):
        return False, f"on.push.branches {config['branches']!r} excludes {base}"
    if "paths" in config:
        patterns = _as_list(config["paths"])
        if not patterns:
            raise _Unevaluable("on.push.paths is empty")
        if any(filter_matches(patterns, path) for path in paths):
            return True, "on.push.paths matches a changed path"
        return False, f"on.push.paths: none of the {len(paths)} changed paths matches"
    return True, "on.push has no paths filter"


# ---------------------------------------------------------------------------
# Expressions and run: text
# ---------------------------------------------------------------------------


def _eval_expression(expression: str, context: Mapping[str, str]) -> str:
    """``a.b || 'literal'`` chains over known context names -- nothing else."""
    for part in (p.strip() for p in expression.split("||")):
        literal = _STRING_LITERAL.fullmatch(part)
        if literal:
            value = literal.group(1).replace("''", "'")
        elif part in context:
            value = context[part]
        else:
            raise _Unevaluable(f"expression ${{{{ {part} }}}} is not evaluable")
        if value:
            return value
    return ""


def _expand(text: str, context: Mapping[str, str], *, strict: bool) -> str:
    def replace(match: re.Match[str]) -> str:
        try:
            return _eval_expression(match.group(1), context)
        except _Unevaluable:
            if strict:
                raise
            return match.group(0)

    return _EXPRESSION.sub(replace, text)


@functools.lru_cache(maxsize=None)
def _tokens_of(text: str) -> tuple[str, ...]:
    lines = [line for line in text.replace("\\\n", " ").splitlines() if not line.lstrip().startswith("#")]
    body = "\n".join(lines)
    try:
        return tuple(shlex.split(body))
    except ValueError:
        return tuple(body.split())


def _tokens(text: str) -> list[str]:
    """A ``run:`` text's shell words. Split once per text (steward Story 117.15): the selection asks for every step
    of every workflow once per lane, some two hundred thousand splits of the same few hundred texts in one run."""
    return list(_tokens_of(text))


def _task_def(pixi_data: Mapping[str, Any], name: str) -> Mapping[str, Any] | None:
    for feature in pixi_data.get("feature", {}).values():
        tasks = feature.get("tasks")
        if isinstance(tasks, dict) and name in tasks:
            task = tasks[name]
            return task if isinstance(task, dict) else None
    return None


def _closure(pixi_data: Mapping[str, Any], name: str) -> set[str]:
    seen: set[str] = set()
    pending = [name]
    while pending:
        current = pending.pop()
        if current in seen:
            continue
        seen.add(current)
        task = _task_def(pixi_data, current)
        for dep in (task or {}).get("depends-on", []):
            pending.append(dep if isinstance(dep, str) else str(dep.get("task", "")))
    return seen


@dataclass(frozen=True)
class _PixiRun:
    start: int
    env: str | None
    task: str | None
    task_index: int


def _pixi_runs(tokens: Sequence[str]) -> list[_PixiRun]:
    runs: list[_PixiRun] = []
    for i, token in enumerate(tokens):
        if token != "pixi" or tokens[i + 1 : i + 2] != ["run"]:
            continue
        j, env = i + 2, None
        while j < len(tokens):
            current = tokens[j]
            if current in ("-e", "--environment") and j + 1 < len(tokens):
                env, j = tokens[j + 1], j + 2
            elif current.startswith("--environment="):
                env, j = current.split("=", 1)[1], j + 1
            elif current in _PIXI_VALUE_FLAGS:
                j += 2
            elif current.startswith("-"):
                j += 1
            else:
                break
        task = tokens[j] if j < len(tokens) and tokens[j] not in _SEPARATORS else None
        runs.append(_PixiRun(start=i, env=env, task=task, task_index=j))
    return runs


def _split_segments(tokens: Sequence[str]) -> list[list[str]]:
    segments: list[list[str]] = [[]]
    for token in tokens:
        if token in _SEPARATORS:
            segments.append([])
        else:
            segments[-1].append(token)
    return [segment for segment in segments if segment]


def _lane_segments(cmd: Any) -> list[tuple[list[str], list[tuple[str, str | None]]]]:
    """The lane's own command line as (words, [(flag, value)]) per ``&&`` segment, without
    its leading interpreter. Parsed once per command line (steward Story 117.15); each caller gets its own lists."""
    if isinstance(cmd, list):
        cmd = " ".join(str(part) for part in cmd)
    if not isinstance(cmd, str):
        return []
    return [(list(words), list(flags)) for words, flags in _lane_segments_of(cmd)]


@functools.lru_cache(maxsize=None)
def _lane_segments_of(cmd: str) -> tuple[tuple[tuple[str, ...], tuple[tuple[str, str | None], ...]], ...]:
    try:
        tokens = shlex.split(cmd)
    except ValueError:
        return ()
    parsed: list[tuple[tuple[str, ...], tuple[tuple[str, str | None], ...]]] = []
    for segment in _split_segments(tokens):
        if segment[0] in _PYTHON_INTERPRETERS:
            segment = segment[1:]
        i, words = 0, []
        if segment[:1] == ["-m"]:
            words, i = segment[:2], 2
        while i < len(segment) and not segment[i].startswith("-"):
            words.append(segment[i])
            i += 1
        flags: list[tuple[str, str | None]] = []
        while i < len(segment):
            if segment[i].startswith("-"):
                has_value = i + 1 < len(segment) and not segment[i + 1].startswith("-")
                flags.append((segment[i], segment[i + 1] if has_value else None))
                i += 2 if has_value else 1
            else:
                i += 1
        if not words:
            return ()  # no program words to anchor on: never a vacuous match
        parsed.append((tuple(words), tuple(flags)))
    return tuple(parsed)


def _dynamic(value: str) -> bool:
    return "$" in value or "{{" in value


def _segment_in_run(lane: LaneLike, words: list[str], flags: list[tuple[str, str | None]], tokens: list[str]) -> bool:
    runs = _pixi_runs(tokens)
    for i in range(len(tokens) - len(words) + 1):
        if tokens[i : i + len(words)] != words:
            continue
        end = i + len(words)
        while end < len(tokens) and tokens[end] not in _SEPARATORS:
            end += 1
        window = tokens[i + len(words) : end]
        if not all(_flag_present(window, flag, value) for flag, value in flags):
            continue
        env = _env_before(tokens, runs, i)
        if env is not None and not _dynamic(env) and env != lane.environment:
            continue
        return True
    return False


def _flag_present(window: Sequence[str], flag: str, value: str | None) -> bool:
    for k, token in enumerate(window):
        if token != flag:
            continue
        if value is None:
            return True
        found = window[k + 1] if k + 1 < len(window) else ""
        if found == value or _dynamic(found):
            return True
    return False


def _env_before(tokens: Sequence[str], runs: Sequence[_PixiRun], index: int) -> str | None:
    for run in reversed(runs):
        if run.task_index <= index:
            if any(token in _SEPARATORS for token in tokens[run.start : index]):
                return None
            return run.env
    return None


def _step_matches(lane: LaneLike, text: str, pixi_data: Mapping[str, Any]) -> bool:
    """Does this ``run:`` text run the lane: its task, a task holding it in ``depends-on``,
    or its own command line?

    A ``pixi run <task>`` step matches by task whatever its ``-e``: a bare ``depends-on`` lane runs in
    the environment ``pr-preflight`` was invoked from (the Guild), which need not be
    the one CI names. Its verdict is still the lane's own, keyed by ``(task, environment)``; only the
    command-line match compares environments (Story 103.5 kept this rule)."""
    tokens = _tokens(text)
    for run in _pixi_runs(tokens):
        if run.task and lane.task in _closure(pixi_data, run.task):
            return True
    task = _task_def(pixi_data, lane.task)
    segments = _lane_segments((task or {}).get("cmd"))
    return bool(segments) and all(_segment_in_run(lane, words, flags, tokens) for words, flags in segments)


def _normalize_condition(condition: Any) -> str:
    text = str(condition).strip()
    if text.startswith("${{") and text.endswith("}}"):
        text = text[3:-2].strip()
    return text


# ---------------------------------------------------------------------------
# Git
# ---------------------------------------------------------------------------


def _run(
    process: PosixProcess, argv: Sequence[str], cwd: Path, env: Mapping[str, str] | None, timeout_s: float | None = None
) -> ProcessResult:
    try:
        return process.run(argv, cwd=cwd, env=env, timeout_s=timeout_s)
    except ProcessError as exc:
        return ProcessResult(returncode=127, stdout="", stderr=str(exc))


def _git(process: PosixProcess, root: Path, args: Sequence[str], env: Mapping[str, str]) -> ProcessResult:
    return _run(process, ["git", *args], root, env)


def _git_ok(process: PosixProcess, root: Path, args: Sequence[str], env: Mapping[str, str], what: str) -> str:
    result = _git(process, root, args, env)
    if result.returncode != 0:
        raise _SelectAll(f"{what} failed (git {' '.join(args)} exited {result.returncode}): {result.stderr.strip()}")
    return result.stdout


def _nul_paths(output: str) -> list[str]:
    return [path for path in output.split("\0") if path]


def _git_env() -> dict[str, str]:
    env = dict(os.environ)
    env.pop("GIT_INDEX_FILE", None)
    return env


def _snapshot_env(
    process: PosixProcess, root: Path, scratch: Path, env: dict[str, str], base_sha: str, ref: str = BASE_REF
) -> dict[str, str]:
    """A git dir whose ``HEAD`` is a snapshot commit of the working tree (tracked + untracked
    files, ignores honoured) on top of ``HEAD``, and whose base ref (``ref``, the run's
    ``refs/remotes/origin/<base>``) is the real one -- so a workflow's ``git diff "$BASE"...HEAD``
    sees the dirty tree too. The real repository's refs, index and working tree are never touched."""
    index_src = Path(
        _git_ok(process, root, ["rev-parse", "--path-format=absolute", "--git-path", "index"], env, "snapshot").strip()
    )
    objects = _git_ok(process, root, ["rev-parse", "--path-format=absolute", "--git-path", "objects"], env, "snapshot")
    head = _git_ok(process, root, ["rev-parse", "HEAD"], env, "snapshot").strip()
    snapshot_index = scratch / "snapshot.index"
    index_env = {**env, "GIT_INDEX_FILE": str(snapshot_index)}
    if index_src.is_file():
        shutil.copyfile(index_src, snapshot_index)
    else:
        _git_ok(process, root, ["read-tree", head], index_env, "snapshot")
    _git_ok(process, root, ["add", "-A"], index_env, "snapshot")
    tree = _git_ok(process, root, ["write-tree"], index_env, "snapshot").strip()
    identity = {
        **env,
        "GIT_AUTHOR_NAME": "preflight",
        "GIT_AUTHOR_EMAIL": "preflight@localhost",
        "GIT_COMMITTER_NAME": "preflight",
        "GIT_COMMITTER_EMAIL": "preflight@localhost",
    }
    commit = _git_ok(
        process, root, ["commit-tree", tree, "-p", head, "-m", "preflight snapshot"], identity, "snapshot"
    ).strip()

    bare = scratch / "snapshot.git"
    clean = {k: v for k, v in env.items() if k not in ("GIT_DIR", "GIT_WORK_TREE")}
    _git_ok(process, scratch, ["init", "--bare", "-q", str(bare)], clean, "snapshot")
    (bare / "objects" / "info").mkdir(parents=True, exist_ok=True)
    (bare / "objects" / "info" / "alternates").write_text(objects.strip() + "\n", encoding="utf-8")
    bare_args = ["--git-dir", str(bare)]
    _git_ok(process, scratch, [*bare_args, "update-ref", ref, base_sha], clean, "snapshot")
    _git_ok(process, scratch, [*bare_args, "update-ref", "refs/heads/snapshot", commit], clean, "snapshot")
    _git_ok(process, scratch, [*bare_args, "symbolic-ref", "HEAD", "refs/heads/snapshot"], clean, "snapshot")
    return {**clean, "GIT_DIR": str(bare), "GIT_WORK_TREE": str(root)}


# ---------------------------------------------------------------------------
# CI pause fragment grammar (Story 99.2 / CAP-166)
# ---------------------------------------------------------------------------


def _load_ci_surfaces_registry(root: Path) -> dict[str, Any]:
    from pyforge.steward.shared_registries import load_ci_surfaces

    loaded = load_ci_surfaces(root)
    if loaded:
        return loaded
    path = root / "docs/governance/ci-surfaces.yaml"
    if not path.is_file():
        return {}
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    return data if isinstance(data, dict) else {}


def _declared_ci_var(name: str, registry: Mapping[str, Any]) -> str:
    master = str((registry.get("conventions") or {}).get("master") or "")
    if name == master:
        return ""
    for row in registry.get("surfaces") or []:
        if isinstance(row, dict) and str(row.get("switch") or "") == name:
            return "true" if str(row.get("state") or "") == "paused" else ""
    return ""


def _empty_ci_var(_name: str) -> str:
    """Simulate every pause switch unset (Story 99.5 — compare selection without pauses)."""
    return ""


CI_VARS_REL = Path(".steward/ci-vars.json")
#: Story 99.8: the envelope ``steward ci status`` saves (``ci.CI_STATUS_REL``); read for red ``main`` runs.
CI_STATUS_REL = Path(".steward/ci-status.json")
#: A ``main`` run that ended in any other conclusion is red for the banner. ``cancelled`` is not: a push-triggered
#: workflow with ``cancel-in-progress`` cancels the run a newer push superseded, which says nothing about ``main``.
NOT_RED_CONCLUSIONS = frozenset({"success", "skipped", "neutral", "cancelled"})
#: A ``fetched_at`` this far past the clock is not trusted as fresh.
_SNAPSHOT_CLOCK_SKEW = timedelta(minutes=5)
CI_FLAG_KEY = "pyforge.steward.ci_pause_control"
SNAPSHOT_MAX_AGE = timedelta(hours=24)

TWIN_CI_SURFACE_IDS: dict[str, tuple[str, ...]] = {
    "platform-ci-local": ("platform-ci.container", "platform-ci.container-dbgpt"),
    "guild_image_ci": ("station-tests.guild-container",),
}


@dataclass(frozen=True)
class CiVarResolution:
    """How ``vars.*`` terms resolve during lane selection (Story 99.5)."""

    source: str  # printed once per run, e.g. ``snapshot 1h`` or ``declared``
    lookup: Callable[[str], str]
    note: str = ""  # e.g. unreadable snapshot


def _format_snapshot_age(fetched_at: datetime, now: datetime) -> str:
    hours = max(0, int((now - fetched_at).total_seconds() // 3600))
    if hours < 1:
        return "snapshot <1h"
    return f"snapshot {hours}h"


def _read_ci_vars_snapshot(root: Path) -> tuple[dict[str, str] | None, str | None]:
    path = root / CI_VARS_REL
    if not path.is_file():
        return None, None
    try:
        doc = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return None, "unreadable"
    if not isinstance(doc, dict):
        return None, "unreadable"
    variables = doc.get("variables")
    if not isinstance(variables, dict):
        return None, "unreadable"
    flat = {str(k): "" if v is None else str(v) for k, v in variables.items()}
    fetched = doc.get("fetched_at")
    if not isinstance(fetched, str):
        return flat, None
    try:
        ts = datetime.fromisoformat(fetched.replace("Z", "+00:00"))
    except ValueError:
        return flat, None
    return flat, ts.isoformat()


def _flag_on(root: Path) -> bool:
    try:
        from pyforge.core.flags import read_boolean
    except ImportError:
        return False
    return read_boolean(CI_FLAG_KEY, default=False)


def resolve_ci_vars(
    repo_root: Path,
    *,
    flag_on: bool | None = None,
    now: datetime | None = None,
) -> CiVarResolution:
    """Snapshot (<24 h) wins when the flag is on; otherwise declared registry state."""
    root = repo_root.resolve()
    registry = _load_ci_surfaces_registry(root)
    if flag_on is None:
        flag_on = _flag_on(root)
    if not flag_on:
        return CiVarResolution("declared", lambda name: _declared_ci_var(name, registry))

    moment = now or datetime.now(tz=UTC)
    variables, fetched_raw = _read_ci_vars_snapshot(root)
    if variables is None and fetched_raw == "unreadable":
        return CiVarResolution(
            "declared",
            lambda name: _declared_ci_var(name, registry),
            note="snapshot unreadable",
        )
    if variables is not None and fetched_raw is not None:
        try:
            fetched = datetime.fromisoformat(fetched_raw.replace("Z", "+00:00"))
            if fetched.tzinfo is None:
                fetched = fetched.replace(tzinfo=UTC)
            age = moment - fetched
            if age <= SNAPSHOT_MAX_AGE:

                def _snapshot_lookup(name: str, v: dict[str, str] = variables) -> str:
                    return v.get(name, "")

                return CiVarResolution(
                    _format_snapshot_age(fetched, moment),
                    _snapshot_lookup,
                )
        except ValueError:
            pass
    if variables is not None and fetched_raw is None:

        def _snapshot_lookup_no_ts(name: str, v: dict[str, str] = variables) -> str:
            return v.get(name, "")

        return CiVarResolution(
            "snapshot (no fetched_at)",
            _snapshot_lookup_no_ts,
        )
    return CiVarResolution("declared", lambda name: _declared_ci_var(name, registry))


def twin_jobs(registry: Mapping[str, Any], lane_task: str) -> dict[tuple[str, str], str]:
    """The CI jobs the CI-surfaces registry names ``lane_task`` the local twin of (steward Story 153.2, CAP-159).

    Maps ``(workflow file name, job id)`` to the row's id, for each ``kind: ci-job`` row whose ``local_twin``'s first
    word is the task. A twin's CI counterpart is that whole job: the lane runs when the workflow's own rules would run
    the job. Rows of another kind, and rows with no or a blank twin, name no job.
    """
    found: dict[tuple[str, str], str] = {}
    for row in registry.get("surfaces") or []:
        if not isinstance(row, dict) or str(row.get("kind") or "") != "ci-job":
            continue
        twin_words = str(row.get("local_twin") or "").split()
        workflow = str(row.get("workflow") or "")
        job = str(row.get("job") or "")
        if twin_words[:1] == [lane_task] and workflow and job:
            found[(Path(workflow).name, job)] = str(row.get("id") or "")
    return found


def _twin_rows(registry: Mapping[str, Any], lane_task: str) -> list[dict[str, Any]]:
    """The ``kind: ci-job`` rows whose ``local_twin``'s first word is ``lane_task``, in registry order."""
    rows: list[dict[str, Any]] = []
    for row in registry.get("surfaces") or []:
        if isinstance(row, dict) and str(row.get("kind") or "") == "ci-job":
            if str(row.get("local_twin") or "").split()[:1] == [lane_task]:
                rows.append(row)
    return rows


#: The registry's mark for a CI job that runs on the push to main and never on a pull request (steward Stories 117.6 /
#: 117.8, ruling D1; ``scripts/ci_canary.py`` reads the same key).
MAIN_ONLY_TRIGGER = "main"


def main_only_twin_jobs(registry: Mapping[str, Any], lane_task: str) -> frozenset[tuple[str, str]]:
    """The ``(workflow file name, job id)`` of each of ``lane_task``'s twin rows that says ``trigger: main``.

    Steward Story 117.48: such a job runs on the push to ``main`` a merge makes, never on the pull request, so the lane
    is judged through the workflow's ``on.push`` and the job's ``if:`` read for that push. A row that says
    ``local_twin_waived`` is left out: its job is one no lane answers for (a container build, a publisher), so a lane
    sharing its twin's first word -- ``platform-ci-local`` without the image flags -- never stands for it.
    """
    return frozenset(
        (Path(str(row.get("workflow") or "")).name, str(row.get("job") or ""))
        for row in _twin_rows(registry, lane_task)
        if str(row.get("trigger") or "") == MAIN_ONLY_TRIGGER and not str(row.get("local_twin_waived") or "").strip()
    )


def main_only_twin_pushes(
    registry: Mapping[str, Any], workflows: Sequence[Workflow], lane_task: str
) -> tuple[tuple[str, dict[str, Any]], ...]:
    """The ``on.push`` block of each workflow holding one of :func:`main_only_twin_jobs`, with its file name.

    A touched run keeps such a twin when the diff fires that block (steward Story 117.48): the pull request never runs
    its job, so deferring the lane to CI would leave it to ``main``.
    """
    files = {name for name, _ in main_only_twin_jobs(registry, lane_task)}
    return tuple((w.file, w.push) for w in workflows if w.file in files and w.push is not None)


def main_only_twin_pushes_by_task(
    repo_root: Path, tasks: Sequence[str]
) -> dict[str, tuple[tuple[str, dict[str, Any]], ...]]:
    """:func:`main_only_twin_pushes` for each of ``tasks``, reading the registry and the workflows once."""
    registry = _load_ci_surfaces_registry(repo_root)
    try:
        workflows = load_workflows(repo_root)
    except _SelectAll:
        workflows = []
    return {task: main_only_twin_pushes(registry, workflows, task) for task in tasks}


def twin_environments(repo_root: Path, tasks: Sequence[str]) -> list[str]:
    """The pixi environments the twins among ``tasks`` install for themselves (steward Story 153.2's review).

    Each twin row may declare ``local_twin_environments``: the environments its twin's own script installs (the
    platform twin's ``platform-ci-test`` and ``platform-dev``). ``pr-preflight`` installs them in its serial install
    phase, before any lane starts (CAP-159), so no lane builds an environment while others run. Read from the registry
    alone; a meta-test holds each declaration to the script's own install lines.
    """
    registry = _load_ci_surfaces_registry(repo_root)
    found: list[str] = []
    for task in tasks:
        for row in _twin_rows(registry, task):
            for environment in row.get("local_twin_environments") or []:
                if str(environment) not in found:
                    found.append(str(environment))
    return found


def _working_directory(block: Any) -> str:
    run = (block.get("defaults") or {}).get("run") if isinstance(block, dict) else None
    directory = str((run or {}).get("working-directory") or "") if isinstance(run, dict) else ""
    return os.path.normpath(directory).replace(os.sep, "/").strip("/") if directory else ""


def twin_working_directories(
    registry: Mapping[str, Any], workflows: Sequence[Workflow], lane_task: str
) -> tuple[str, ...]:
    """The directories a twin's CI jobs run in: each job's ``defaults.run.working-directory``, else its workflow's.

    A touched run keeps a registered twin when the diff touches a path under one of them (steward Story 153.2's
    review): those are the files the job itself works on. A job that names none adds nothing.
    """
    by_file = {workflow.file: workflow for workflow in workflows}
    found: list[str] = []
    for row in _twin_rows(registry, lane_task):
        workflow = by_file.get(Path(str(row.get("workflow") or "")).name)
        if workflow is None:
            continue
        job = workflow.jobs.get(str(row.get("job") or ""))
        directory = _working_directory(job) or _working_directory(workflow.data)
        if directory and directory not in (".", "") and directory not in found:
            found.append(directory)
    return tuple(found)


def twin_working_directories_by_task(repo_root: Path, tasks: Sequence[str]) -> dict[str, tuple[str, ...]]:
    """:func:`twin_working_directories` for each of ``tasks``, reading the registry and the workflows once."""
    registry = _load_ci_surfaces_registry(repo_root)
    try:
        workflows = load_workflows(repo_root)
    except _SelectAll:
        workflows = []
    return {task: twin_working_directories(registry, workflows, task) for task in tasks}


def _registry_row_by_id(registry: Mapping[str, Any], row_id: str) -> dict[str, Any] | None:
    for row in registry.get("surfaces") or []:
        if isinstance(row, dict) and str(row.get("id") or "") == row_id:
            return row
    return None


@dataclass(frozen=True)
class PausedLane:
    task: str
    environment: str
    switch: str
    since: str
    review_by: str

    def banner_line(self) -> str:
        return f"paused in CI: {self.task} ({self.switch} since {self.since}, review_by {self.review_by})"

    def journal_verdict(self) -> str:
        return f"skipped: paused in CI ({self.switch} since {self.since}, review_by {self.review_by})"


def _pause_switch_live(name: str, resolution: CiVarResolution) -> bool:
    return resolution.lookup(name).lower() == "true"


def list_paused_ci_surfaces(repo_root: Path, resolution: CiVarResolution) -> list[PausedLane]:
    """Registry pause rows whose switch reads live in ``resolution`` (Story 99.5 banner)."""
    registry = _load_ci_surfaces_registry(repo_root)
    paused: list[PausedLane] = []
    seen: set[str] = set()
    for row in registry.get("surfaces") or []:
        if not isinstance(row, dict):
            continue
        switch = str(row.get("switch") or "")
        if not switch or str(row.get("switch_class") or "") != "pause":
            continue
        if not _pause_switch_live(switch, resolution):
            continue
        label = str(row.get("local_twin") or row.get("job") or row.get("id") or switch).split()[0]
        if label in seen:
            continue
        seen.add(label)
        since = str(row.get("paused_since") or "unknown")
        review = str(row.get("review_by") or "unknown")
        paused.append(PausedLane(label, "", switch, since, review))
    return paused


def discover_paused_lanes(
    repo_root: Path,
    lanes: Sequence[LaneLike],
    pixi_data: Mapping[str, Any],
    resolution: CiVarResolution,
    *,
    process: PosixProcess | None = None,
) -> list[PausedLane]:
    """Lanes CI would not run solely because pause switches are on (Story 99.5)."""
    registry = _load_ci_surfaces_registry(repo_root)
    with_pause = select_lanes(repo_root, lanes, pixi_data, process=process, var_lookup=resolution.lookup)
    without_pause = select_lanes(repo_root, lanes, pixi_data, process=process, var_lookup=_empty_ci_var)
    paused: list[PausedLane] = []
    for lane in lanes:
        if with_pause.is_selected(lane):
            continue
        if not without_pause.is_selected(lane):
            continue
        row = _pause_row_for_lane(registry, lane.task, resolution)
        if row is None:
            continue
        switch = str(row.get("switch") or "")
        since = str(row.get("paused_since") or "unknown")
        review = str(row.get("review_by") or "unknown")
        paused.append(PausedLane(lane.task, lane.environment, switch, since, review))
    return paused


def _pause_row_for_lane(
    registry: Mapping[str, Any], lane_task: str, resolution: CiVarResolution
) -> dict[str, Any] | None:
    """The registry row whose live pause switch holds ``lane_task`` back: a row naming it as its local twin, or --
    when that job row carries no switch -- the row of the workflow it belongs to (Platform CI's ``checks`` and
    ``test`` rows have none; ``PAUSE_PLATFORM_CI`` sits on the ``platform-ci`` workflow row). Steward Story 153.2's
    review."""
    # Most rows declare no local twin; an absent or blank one matches no lane (``[:1]``, never ``[0]``: 2026-10-15).
    rows = [
        row
        for row in registry.get("surfaces") or []
        if isinstance(row, dict) and str(row.get("local_twin") or "").split()[:1] == [lane_task]
    ]
    for row in rows:
        holder = row
        if not str(row.get("switch") or ""):
            workflow = str(row.get("workflow") or "")
            holder = next(
                (
                    candidate
                    for candidate in registry.get("surfaces") or []
                    if isinstance(candidate, dict)
                    and str(candidate.get("kind") or "") == "workflow"
                    and str(candidate.get("workflow") or "") == workflow
                ),
                row,
            )
        switch = str(holder.get("switch") or "")
        if switch and _pause_switch_live(switch, resolution):
            return holder
    return None


def print_ci_pause_banner(
    repo_root: Path,
    paused: Sequence[PausedLane],
    *,
    resolution: CiVarResolution | None = None,
) -> None:
    if resolution is not None and resolution.source:
        note = f" ({resolution.note})" if resolution.note else ""
        print(f"preflight: ci vars from {resolution.source}{note}", file=sys.stderr)
    for entry in paused:
        print(f"preflight: {entry.banner_line()}", file=sys.stderr)


@dataclass(frozen=True)
class RedMainRun:
    """One workflow run on ``main`` that did not succeed, and the CI surfaces it covers (Story 99.8)."""

    surfaces: tuple[str, ...]
    conclusion: str
    run_id: int | None
    created_at: str | None

    def banner_line(self) -> str:
        run = f"run {self.run_id}" if self.run_id is not None else "run ?"
        when = f" ({self.created_at})" if self.created_at else ""
        return f"main is red on {', '.join(self.surfaces)}: {self.conclusion or 'unknown'}, {run}{when}"


def red_main_runs(repo_root: Path, *, now: datetime | None = None) -> tuple[list[RedMainRun], str | None]:
    """The red ``main`` runs the last ``steward ci status`` saw, or a note naming why there is no answer.

    The snapshot counts while it is no older than ``SNAPSHOT_MAX_AGE``, as the ci-vars snapshot does, and no newer
    than the clock allows. Rows that share one workflow run share one entry. Advisory only: nothing here selects,
    skips or fails a lane.
    """
    path = repo_root / CI_STATUS_REL
    hint = "run `pyforge steward ci status` to refresh it"
    if not path.is_file():
        return [], f"no ci status snapshot ({hint})"
    try:
        doc = json.loads(path.read_bytes().decode("utf-8"))
    except OSError, ValueError:  # UnicodeDecodeError and JSONDecodeError are ValueErrors
        return [], f"the ci status snapshot is unreadable ({hint})"
    if not isinstance(doc, dict) or not isinstance(doc.get("rows"), list):
        return [], f"the ci status snapshot is unreadable ({hint})"
    try:
        fetched = datetime.fromisoformat(str(doc.get("fetched_at") or "").replace("Z", "+00:00"))
    except ValueError:
        return [], f"the ci status snapshot has no readable fetched_at ({hint})"
    if fetched.tzinfo is None:
        fetched = fetched.replace(tzinfo=UTC)
    moment = now or datetime.now(tz=UTC)
    if moment - fetched > SNAPSHOT_MAX_AGE:
        hours = int((moment - fetched).total_seconds() // 3600)
        return [], f"the ci status snapshot is {hours}h old ({hint})"
    if fetched - moment > _SNAPSHOT_CLOCK_SKEW:
        return [], f"the ci status snapshot's fetched_at is in the future ({hint})"
    by_run: dict[object, RedMainRun] = {}
    for row in doc["rows"]:
        if not isinstance(row, dict):
            continue
        run = row.get("latest_main_run")
        if not isinstance(run, dict) or str(run.get("conclusion") or "") in NOT_RED_CONCLUSIONS:
            continue
        raw_id = run.get("run_id")
        run_id = raw_id if isinstance(raw_id, int) and not isinstance(raw_id, bool) else None
        surface = str(row.get("id") or "")
        key: object = run_id if run_id is not None else ("row", surface)
        if key in by_run:
            entry = by_run[key]
            by_run[key] = RedMainRun((*entry.surfaces, surface), entry.conclusion, entry.run_id, entry.created_at)
        else:
            created = run.get("created_at")
            by_run[key] = RedMainRun(
                (surface,), str(run.get("conclusion") or ""), run_id, str(created) if created else None
            )
    return list(by_run.values()), None


def print_main_red_banner(repo_root: Path, *, now: datetime | None = None) -> None:
    """Print one advisory line per red ``main`` run, or one line saying the snapshot cannot answer (Story 99.8).

    Never raises: a snapshot it cannot judge prints one line, so the banner cannot change a preflight's exit code.
    """
    try:
        red, note = red_main_runs(repo_root, now=now)
    except Exception as exc:  # noqa: BLE001 -- advisory: a snapshot it cannot judge never stops the preflight
        red, note = [], f"the ci status snapshot could not be judged ({type(exc).__name__})"
    if note is not None:
        print(f"preflight: main CI state unknown: {note}", file=sys.stderr)
        return
    for entry in red:
        print(f"preflight: {entry.banner_line()}", file=sys.stderr)


def emit_twin_banner(repo_root: Path, twin_key: str) -> None:
    """Print pause banner lines for a manual CI twin script (Story 99.5 AC4)."""
    if not _flag_on(repo_root):
        return
    resolution = resolve_ci_vars(repo_root, flag_on=True)
    registry = _load_ci_surfaces_registry(repo_root)
    surface_ids = TWIN_CI_SURFACE_IDS.get(twin_key, ())
    paused: list[PausedLane] = []
    for row_id in surface_ids:
        row = _registry_row_by_id(registry, row_id)
        if row is None:
            continue
        switch = str(row.get("switch") or "")
        if not switch or not _pause_switch_live(switch, resolution):
            continue
        twin = str(row.get("local_twin") or "").split()[0] or row_id
        since = str(row.get("paused_since") or "unknown")
        review = str(row.get("review_by") or "unknown")
        paused.append(PausedLane(twin, "", switch, since, review))
    if paused:
        print_ci_pause_banner(repo_root, paused, resolution=resolution)


#: The evaluator's context key naming the trigger a site is judged through (``pull_request``, or
#: ``push`` for a push-only workflow); ``github.ref`` is evaluable on a pull request site, and on the push to main a
#: main-only twin is judged as (Story 117.48), whose context names the ref.
_TRIGGER_KEY = "preflight.trigger"


def _split_top_level(text: str, op: str) -> list[str]:
    parts: list[str] = []
    depth = 0
    start = 0
    i = 0
    while i < len(text):
        ch = text[i]
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
        elif depth == 0 and text.startswith(op, i):
            parts.append(text[start:i].strip())
            i += len(op)
            start = i
            continue
        i += 1
    parts.append(text[start:].strip())
    return [p for p in parts if p]


def _eval_ci_atom(
    atom: str,
    *,
    registry: Mapping[str, Any],
    context: Mapping[str, str],
    state: Any,
    workflow: Workflow,
    job_id: str,
    job: dict[str, Any],
) -> bool:
    text = _unwrap_parens(atom.strip())
    event = re.match(r"^github\.event_name\s*(==|!=)\s*'([^']*)'$", text)
    if event:
        op, literal = event.groups()
        value = context.get("github.event_name", "")
        return (value == literal) if op == "==" else (value != literal)
    ref = re.match(r"^github\.ref\s*(==|!=)\s*'([^']*)'$", text)
    if ref:  # the pause-only gate's `github.ref == 'refs/heads/main'` (steward 102.3's re-review)
        op, literal = ref.groups()
        if "github.ref" in context:  # Story 117.48: a main-only twin's site is the push to main, whose ref is known
            return (context["github.ref"] == literal) if op == "==" else (context["github.ref"] != literal)
        # A pull request site's ref is refs/pull/<number>/merge: never a branch or tag ref. The number is
        # unknown here, so a literal naming a pull request's ref is unevaluable, and so is any ref on a
        # site judged through `on.push` (a push-only workflow), whose ref after the merge is the branch's
        # own (`_TRIGGER_KEY`; 102.3's lane-B re-review).
        pull_request_site = context.get(_TRIGGER_KEY, "pull_request") == "pull_request"
        if (
            context.get("github.event_name") != "pull_request"
            or not pull_request_site
            or literal.startswith("refs/pull/")
        ):
            raise _Unevaluable(f"job {job_id!r} if: atom {atom!r} needs the run's own ref")
        return op == "!="
    var = re.match(r"^vars\.([A-Z0-9_]+)\s*(==|!=)\s*'([^']*)'$", text)
    if var:
        name, op, literal = var.groups()
        lookup = getattr(state, "ci_var_lookup", None)
        value = lookup(name) if lookup is not None else _declared_ci_var(name, registry)
        return (value == literal) if op == "==" else (value != literal)
    match = _NEEDS_CONDITION.fullmatch(text)
    if match:
        dep, name, operator, literal = match.groups()
        value = state._needs_output(workflow, job, dep, name)
        return value == literal if operator == "==" else value != literal
    raise _Unevaluable(f"job {job_id!r} if: atom {atom!r} is outside the CI pause fragment grammar")


def _unwrap_parens(text: str) -> str:
    text = text.strip()
    while text.startswith("(") and text.endswith(")"):
        depth = 0
        for index, ch in enumerate(text):
            if ch == "(":
                depth += 1
            elif ch == ")":
                depth -= 1
                if depth == 0 and index != len(text) - 1:
                    return text
        text = text[1:-1].strip()
    return text


def _eval_ci_if_expression(
    text: str,
    *,
    registry: Mapping[str, Any],
    context: Mapping[str, str],
    state: Any,
    workflow: Workflow,
    job_id: str,
    job: dict[str, Any],
) -> bool:
    text = _unwrap_parens(text)
    for part in _split_top_level(text, "||"):
        part = _unwrap_parens(part)
        if all(
            _eval_ci_term(
                piece,
                registry=registry,
                context=context,
                state=state,
                workflow=workflow,
                job_id=job_id,
                job=job,
            )
            for piece in _split_top_level(part, "&&")
        ):
            return True
    return False


def _eval_ci_term(
    piece: str,
    *,
    registry: Mapping[str, Any],
    context: Mapping[str, str],
    state: Any,
    workflow: Workflow,
    job_id: str,
    job: dict[str, Any],
) -> bool:
    """One ``&&`` operand: a parenthesised ``||`` / ``&&`` group recurses (the pause-only gate,
    ``(dispatch || (pauses)) && (inner)``, steward 102.3's re-review), anything else is an atom."""
    inner = _unwrap_parens(piece)
    if len(_split_top_level(inner, "||")) > 1 or len(_split_top_level(inner, "&&")) > 1:
        return _eval_ci_if_expression(
            inner, registry=registry, context=context, state=state, workflow=workflow, job_id=job_id, job=job
        )
    return _eval_ci_atom(
        inner, registry=registry, context=context, state=state, workflow=workflow, job_id=job_id, job=job
    )


# ---------------------------------------------------------------------------
# Which jobs run on main and never on a pull request (steward Story 117.48)
# ---------------------------------------------------------------------------

#: A condition calling one of these can run the job when its needs never ran (``always()``, ``cancelled()`` and
#: ``!cancelled()``), so its needs do not decide it. ``failure()`` is not one: it needs a job that ran and failed.
_STATUS_FUNCTIONS = ("always()", "cancelled()")
_EVENT_ATOM = re.compile(r"^github\.event_name\s*(==|!=)\s*'([^']*)'$")
_REF_ATOM = re.compile(r"^github\.ref\s*(==|!=)\s*'([^']*)'$")


def _trigger_block(workflow: Workflow, name: str) -> dict[str, Any] | None:
    """The ``on.<name>`` block (``{}`` for a bare trigger), or ``None`` when the workflow has no such trigger."""
    trigger = workflow.data.get("on", workflow.data.get(True))
    if trigger == name:
        return {}
    if isinstance(trigger, list):
        return {} if name in trigger else None
    if isinstance(trigger, dict) and name in trigger:
        block = trigger[name]
        return dict(block) if isinstance(block, dict) else {}
    return None


def _branch_filter_admits(block: dict[str, Any], *, tag_only_blocks: bool) -> bool:
    """Whether a trigger block's branch filters take ``main``. With ``tag_only_blocks`` (a push), a block that filters
    tags and names no branch filter runs for tag pushes alone, never for a push to a branch."""
    if "branches" in block:
        return filter_matches(_as_list(block["branches"]), BASE_BRANCH)
    if "branches-ignore" in block:
        return not filter_matches(_as_list(block["branches-ignore"]), BASE_BRANCH)
    if tag_only_blocks and ("tags" in block or "tags-ignore" in block):
        return False
    return True


def _trigger_admits(workflow: Workflow, event: str) -> bool:
    """Whether the workflow's ``on:`` starts a run for ``event``: a pull request into main (``pull_request`` or
    ``pull_request_target``), or a push to main. Paths and activity types narrow which runs start, never whether one
    can; branch filters and a tag-only push filter decide it."""
    if event == PULL_REQUEST_EVENT:
        blocks = [_trigger_block(workflow, name) for name in ("pull_request", "pull_request_target")]
        return any(block is not None and _branch_filter_admits(block, tag_only_blocks=False) for block in blocks)
    push = _trigger_block(workflow, "push")
    return push is not None and _branch_filter_admits(push, tag_only_blocks=True)


def _maybe_atom(text: str, event: str) -> bool | None:
    """One atom of a job's ``if:`` on ``event``: ``github.event_name`` and ``github.ref`` are known (a push to main
    has ref ``refs/heads/main``; a pull request's is ``refs/pull/<n>/merge``, never a branch ref); anything else --
    ``vars.*``, ``inputs.*``, ``needs.*``, a status function -- can be either, so it is ``None``."""
    event_match = _EVENT_ATOM.match(text)
    if event_match:
        op, literal = event_match.groups()
        return (event == literal) if op == "==" else (event != literal)
    ref_match = _REF_ATOM.match(text)
    if ref_match:
        op, literal = ref_match.groups()
        if event == PUSH_EVENT:
            holds = literal == MAIN_REF
        elif literal.startswith("refs/pull/"):
            return None  # the pull request's number is not known here
        else:
            holds = False
        return holds if op == "==" else not holds
    return None


def _maybe(text: str, event: str) -> bool | None:
    """A job's ``if:`` on ``event`` in three values (``None``: it depends on what this reader does not know).

    ``||`` is true when one side is, false when every side is; ``&&`` is false when one side is, true when every
    side is; anything else is ``None``.
    """
    text = _unwrap_parens(text)
    alternatives = _split_top_level(text, "||")
    if len(alternatives) > 1:
        values = [_maybe(part, event) for part in alternatives]
        return True if True in values else (False if all(v is False for v in values) else None)
    terms = _split_top_level(text, "&&")
    if len(terms) > 1:
        values = [_maybe(part, event) for part in terms]
        return False if False in values else (True if all(v is True for v in values) else None)
    return _maybe_atom(text.strip(), event)


def job_can_run(workflow: Workflow, job_id: str, event: str, _seen: frozenset[str] = frozenset()) -> bool:
    """Whether ``job_id`` can run on ``event`` -- ``pull_request``, or the ``push`` to main a merge makes -- read from
    the workflow alone (steward Story 117.48).

    The trigger must start a run for the event (a push only when its branch filter takes ``main``); the job's ``if:``
    must not be false for it, read with every ``vars.*``, ``inputs.*`` and ``needs.*`` value unknown (a pause or an
    opt-in is a switch, not what the job is); and each job it needs must be able to run too, unless its ``if:`` calls
    a status function. A job the workflow does not hold cannot run.
    """
    job = workflow.jobs.get(job_id)
    if not isinstance(job, dict) or job_id in _seen or not _trigger_admits(workflow, event):
        return False
    condition = _normalize_condition(job["if"]) if "if" in job else ""
    if condition and _maybe(condition, event) is False:
        return False
    if any(function in condition for function in _STATUS_FUNCTIONS):
        return True
    needs = job.get("needs")
    needed = [needs] if isinstance(needs, str) else list(needs or [])
    return all(job_can_run(workflow, str(dep), event, _seen | {job_id}) for dep in needed)


def main_only_jobs(workflows: Sequence[Workflow]) -> frozenset[tuple[str, str]]:
    """Each ``(workflow file name, job id)`` that can run on the push to main and never on a pull request.

    Steward Story 117.48: the registry marks these ``trigger: main`` by hand; a steward meta-test holds the marks to
    this set, so a job that leaves the pull-request path is seen whatever its row says.
    """
    return frozenset(
        (workflow.file, str(job_id))
        for workflow in workflows
        for job_id in workflow.jobs
        if job_can_run(workflow, str(job_id), PUSH_EVENT) and not job_can_run(workflow, str(job_id), PULL_REQUEST_EVENT)
    )


# ---------------------------------------------------------------------------
# Evaluating one state of the tree
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class _Site:
    workflow: str
    job: str
    outcome: str  # run | skip | unknown
    rule: str
    twin: str = ""  # Story 153.2: the registry row that names the lane this job's local twin, or "" for a step match


@dataclass
class _State:
    """One view of the tree (committed, or committed + dirty): its changed paths and the
    environment its workflow shells run in."""

    root: Path
    process: PosixProcess
    workflows: Sequence[Workflow]
    pixi_data: Mapping[str, Any]
    paths: Sequence[str]
    env: dict[str, str]
    scratch: Path
    ci_registry: Mapping[str, Any] = field(default_factory=dict)
    ci_var_lookup: Callable[[str], str] | None = None
    #: Story 71.15: the branch the pull request targets; its merge pushes to it.
    base: str = BASE_BRANCH
    _outputs: dict[tuple[str, str], dict[str, str]] = field(default_factory=dict)
    _counter: int = 0

    # -- per lane ----------------------------------------------------------

    def sites_for(self, lane: LaneLike) -> list[_Site]:
        sites: list[_Site] = []
        twins = twin_jobs(self.ci_registry, lane.task)  # Story 153.2: the jobs the registry names it the twin of
        main_only = main_only_twin_jobs(self.ci_registry, lane.task)  # Story 117.48: those that run only on main
        for workflow in self.workflows:
            trigger_blocks: list[tuple[dict[str, Any], Any]] = []
            if workflow.pull_request is not None:
                trigger_blocks.append((workflow.pull_request, _pull_request_fires))
            elif workflow.push is not None:
                # Pre-push simulates pull_request; push-only workflows (pages.yml) use on.push.
                trigger_blocks.append((workflow.push, _push_fires))
            for job_id, job in workflow.jobs.items():
                if (workflow.file, job_id) in main_only and isinstance(job, dict):
                    # Story 117.48: the pull request never runs this job, the push to main after the merge does. The
                    # lane is judged as that push -- its on.push paths and the job's if: read with event_name push and
                    # ref refs/heads/main -- so the preflight answers for what main will run. Story 71.15: the merge
                    # pushes to the base, so a pull request into another branch is judged as the push to it.
                    row_id = twins[(workflow.file, job_id)]
                    if workflow.push is None:
                        sites.append(_Site(workflow.file, job_id, "skip", "the workflow has no on.push", row_id))
                    else:
                        sites.append(
                            self._site(
                                lane,
                                workflow,
                                job_id,
                                job,
                                None,
                                workflow.push,
                                _push_fires,
                                twin=row_id,
                                event=PUSH_EVENT,
                            )
                        )
                    continue
                if not trigger_blocks:
                    continue
                if (workflow.file, job_id) in twins and isinstance(job, dict):
                    # The whole job is the twin's counterpart, whatever its steps run: judged by the same rules.
                    row_id = twins[(workflow.file, job_id)]
                    for config, fires in trigger_blocks:
                        sites.append(self._site(lane, workflow, job_id, job, None, config, fires, twin=row_id))
                    continue
                steps = job.get("steps") if isinstance(job, dict) else None
                if not isinstance(steps, list):
                    continue
                matched = [
                    index
                    for index, step in enumerate(steps)
                    if isinstance(step, dict)
                    and isinstance(step.get("run"), str)
                    and _step_matches(lane, step["run"], self.pixi_data)
                ]
                if matched:
                    for config, fires in trigger_blocks:
                        sites.append(self._site(lane, workflow, job_id, job, matched, config, fires))
        return sites

    def _site(
        self,
        lane: LaneLike,
        workflow: Workflow,
        job_id: str,
        job: dict[str, Any],
        matched: list[int] | None,
        trigger_config: dict[str, Any],
        fires_fn: Any,
        *,
        twin: str = "",
        event: str | None = None,
    ) -> _Site:
        """One job's verdict for the lane: its ``matched`` steps, or -- ``None``, for a registered local twin -- the
        job itself, which runs when any matrix leg does. ``event`` ``push`` judges the job as the push to the base a
        merge makes (a main-only twin, Story 117.48; the base, Story 71.15); ``None`` keeps the workflow's own
        trigger."""
        try:
            fires, rule = fires_fn(trigger_config or {}, self.paths, base=self.base)
            if not fires:
                return _Site(workflow.file, job_id, "skip", rule, twin)
            if event == PUSH_EVENT and ("needs." in str(job.get("if", "")) or job.get("strategy") is not None):
                # Story 117.48's review: a `changes` job's outputs and a fromJSON matrix are computed as a pull
                # request's, never as the push's, so a push-judged job that reads them cannot be decided here.
                raise _Unevaluable(
                    f"job {job_id!r} is judged as the push to {self.base}, but its needs' outputs and matrix are read "
                    "as a pull request's"
                )
            holds, rule = self._job_holds(workflow, job_id, job, event=event)
            if not holds:
                return _Site(workflow.file, job_id, "skip", rule, twin)
            legs = self._legs(workflow, job)
            if not legs:
                return _Site(workflow.file, job_id, "skip", "strategy.matrix expands to no legs", twin)
            if matched is None:
                registered = f"its local twin in docs/governance/ci-surfaces.yaml (row {twin or '?'})"
                when = f" on the push to {self.base} after the merge" if event == PUSH_EVENT else ""
                return _Site(
                    workflow.file, job_id, "run", f"{workflow.file} job {job_id!r} fires{when}; {registered}", twin
                )
            reasons: list[str] = []
            for leg in legs:
                for index in matched:
                    step = job["steps"][index]
                    holds, why = _step_holds(step, leg)
                    if not holds:
                        reasons.append(why)
                        continue
                    text = _expand(step["run"], {f"matrix.{k}": v for k, v in leg.items()}, strict=False)
                    if _step_matches(lane, text, self.pixi_data):
                        return _Site(workflow.file, job_id, "run", f"{workflow.file} job {job_id!r} fires")
                    reasons.append(f"no matrix leg {leg} runs this lane")
            return _Site(workflow.file, job_id, "skip", "; ".join(dict.fromkeys(reasons)) or "no matrix leg runs it")
        except _Unevaluable as exc:
            return _Site(workflow.file, job_id, "unknown", str(exc), twin)

    # -- job conditions, matrix --------------------------------------------

    def _job_holds(
        self, workflow: Workflow, job_id: str, job: dict[str, Any], *, event: str | None = None
    ) -> tuple[bool, str]:
        if "if" not in job:
            return True, ""
        text = _normalize_condition(job["if"])
        if "vars." in text or "github.event_name" in text or "github.ref" in text:
            trigger = "pull_request" if workflow.pull_request is not None else "push"  # as `sites_for` picks it
            context: dict[str, str] = {**self._context(), _TRIGGER_KEY: trigger}
            if event == PUSH_EVENT:  # Story 117.48: the push to the base a merge makes (Story 71.15)
                context.update(
                    {"github.event_name": PUSH_EVENT, _TRIGGER_KEY: PUSH_EVENT, "github.ref": f"refs/heads/{self.base}"}
                )
            holds = _eval_ci_if_expression(
                text,
                registry=self.ci_registry,
                context=context,
                state=self,
                workflow=workflow,
                job_id=job_id,
                job=job,
            )
            return holds, f"job {job_id!r} if: {text} evaluates to {holds!r}"
        match = _NEEDS_CONDITION.fullmatch(text)
        if not match:
            raise _Unevaluable(f"job {job_id!r} if: {job['if']!r} is not a needs.<job>.outputs.<x> comparison")
        dep, name, operator, literal = match.groups()
        value = self._needs_output(workflow, job, dep, name)
        holds = value == literal if operator == "==" else value != literal
        return holds, f"job {job_id!r} if: {text} is false (needs.{dep}.outputs.{name} = {value!r})"

    def _needs_output(self, workflow: Workflow, job: dict[str, Any], dep: str, name: str) -> str:
        needs = job.get("needs")
        needed = [needs] if isinstance(needs, str) else list(needs or [])
        if dep not in needed:
            raise _Unevaluable(f"needs.{dep}.outputs.{name}: job does not need {dep!r}")
        outputs = self._job_outputs(workflow, dep)
        if name not in outputs:
            raise _Unevaluable(f"needs.{dep}.outputs.{name}: job {dep!r} declares no output {name!r}")
        return outputs[name]

    def _legs(self, workflow: Workflow, job: dict[str, Any]) -> list[dict[str, str]]:
        strategy = job.get("strategy")
        matrix = strategy.get("matrix") if isinstance(strategy, dict) else None
        if matrix is None:
            return [{}]
        if not isinstance(matrix, dict):
            raise _Unevaluable(f"strategy.matrix {matrix!r} is not a mapping")
        legs: list[dict[str, str]] = [{}]
        for key, values in matrix.items():
            if key in ("include", "exclude"):
                raise _Unevaluable(f"strategy.matrix.{key} is not evaluated")
            options = self._matrix_values(workflow, job, key, values)
            legs = [{**leg, key: option} for leg in legs for option in options]
        return legs

    def _matrix_values(self, workflow: Workflow, job: dict[str, Any], key: str, values: Any) -> list[str]:
        if isinstance(values, str):
            match = _FROM_JSON.fullmatch(values.strip())
            if not match:
                raise _Unevaluable(f"strategy.matrix.{key}: {values!r} is not fromJSON(needs.<job>.outputs.<x>)")
            raw = self._needs_output(workflow, job, match.group(1), match.group(2))
            try:
                values = yaml.safe_load(raw) if raw else []
            except yaml.YAMLError as exc:
                raise _Unevaluable(f"strategy.matrix.{key}: {raw!r} is not JSON: {exc}") from exc
        if not isinstance(values, list) or not all(isinstance(v, (str, int)) for v in values):
            raise _Unevaluable(f"strategy.matrix.{key}: {values!r} is not a list of scalars")
        return [str(v) for v in values]

    # -- the workflow's own `changes` job -----------------------------------

    def _context(self) -> dict[str, str]:
        return {
            "github.event_name": "pull_request",
            "github.base_ref": self.base,
            "github.workspace": str(self.root),
            # Story 241.1: a workflow env may name github.sha; expanding that env must not
            # make the changes job unevaluable. The changes job does not use the value.
            "github.sha": "0" * 40,
        }

    def _job_outputs(self, workflow: Workflow, job_id: str) -> dict[str, str]:
        key = (workflow.file, job_id)
        if key not in self._outputs:
            self._outputs[key] = self._run_job(workflow, job_id)
        return self._outputs[key]

    def _run_job(self, workflow: Workflow, job_id: str) -> dict[str, str]:
        job = workflow.jobs.get(job_id)
        if not isinstance(job, dict) or not isinstance(job.get("steps"), list):
            raise _Unevaluable(f"job {job_id!r} has no steps to run")
        if job.get("needs"):
            raise _Unevaluable(f"job {job_id!r} has its own needs; its outputs are not evaluated")
        if "if" in job:
            holds, _ = self._job_holds(workflow, job_id, job)
            if not holds:
                return {}
        context = self._context()
        step_outputs: dict[str, dict[str, str]] = {}
        for step in job["steps"]:
            if not isinstance(step, dict) or not isinstance(step.get("run"), str):
                continue  # `uses:` steps (checkout, setup) produce no outputs we read
            if "if" in step:
                raise _Unevaluable(f"job {job_id!r}: a step has an if: {step['if']!r}")
            shell = step.get("shell")
            if shell not in (None, "bash"):
                raise _Unevaluable(f"job {job_id!r}: shell {shell!r} is not bash")
            self._counter += 1
            output_file = self.scratch / f"output-{self._counter}"
            output_file.write_text("", encoding="utf-8")
            env = dict(self.env)
            for source in (workflow.data.get("env"), job.get("env"), step.get("env")):
                if isinstance(source, dict):
                    env.update({str(k): _expand(str(v), context, strict=True) for k, v in source.items()})
            env.update(
                {
                    "GITHUB_OUTPUT": str(output_file),
                    "GITHUB_ENV": str(self.scratch / "github-env"),
                    "GITHUB_PATH": str(self.scratch / "github-path"),
                    "GITHUB_STEP_SUMMARY": str(self.scratch / "github-summary"),
                    "GITHUB_EVENT_NAME": "pull_request",
                    "GITHUB_BASE_REF": env.get("GITHUB_BASE_REF") or self.base,
                    "GITHUB_WORKSPACE": str(self.root),
                }
            )
            argv = ["bash", "--noprofile", "--norc", "-e"]
            if shell == "bash":
                argv += ["-o", "pipefail"]
            argv += ["-c", _expand(step["run"], context, strict=True)]
            result = _run(self.process, argv, self.root, env, _SCRIPT_TIMEOUT_S)
            if result.returncode != 0:
                tail = (result.stderr.strip().splitlines() or [""])[-1]
                raise _Unevaluable(f"job {job_id!r} step {step.get('id', '?')!r} exited {result.returncode}: {tail}")
            if isinstance(step.get("id"), str):
                step_outputs[step["id"]] = _parse_github_output(output_file.read_text(encoding="utf-8"), job_id)
        resolved: dict[str, str] = {}
        for name, expression in (job.get("outputs") or {}).items():
            match = _STEP_OUTPUT.fullmatch(str(expression).strip())
            if not match or match.group(1) not in step_outputs:
                raise _Unevaluable(f"job {job_id!r} output {name!r} = {expression!r} is not a run step's output")
            resolved[str(name)] = step_outputs[match.group(1)].get(match.group(2), "")
        return resolved


def _step_holds(step: dict[str, Any], leg: Mapping[str, str]) -> tuple[bool, str]:
    if "if" not in step:
        return True, ""
    text = _normalize_condition(step["if"])
    match = _MATRIX_CONDITION.fullmatch(text)
    if not match or match.group(1) not in leg:
        raise _Unevaluable(f"step if: {step['if']!r} is not a matrix.<key> comparison")
    key, operator, literal = match.groups()
    holds = leg[key] == literal if operator == "==" else leg[key] != literal
    return holds, f"step if: {text} is false"


def _parse_github_output(text: str, job_id: str) -> dict[str, str]:
    outputs: dict[str, str] = {}
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        i += 1
        if not line.strip():
            continue
        heredoc = _OUTPUT_HEREDOC.fullmatch(line.strip())
        if heredoc:
            name, delimiter = heredoc.groups()
            body: list[str] = []
            while i < len(lines) and lines[i] != delimiter:
                body.append(lines[i])
                i += 1
            if i >= len(lines):
                raise _Unevaluable(f"job {job_id!r}: unterminated GITHUB_OUTPUT heredoc {name!r}")
            i += 1
            outputs[name] = "\n".join(body)
        elif "=" in line:
            name, value = line.split("=", 1)
            outputs[name] = value
        else:
            raise _Unevaluable(f"job {job_id!r}: unreadable GITHUB_OUTPUT line {line!r}")
    return outputs


# ---------------------------------------------------------------------------
# The selection
# ---------------------------------------------------------------------------


def _outcome(sites: Sequence[_Site]) -> tuple[bool, str, list[_Site]]:
    if not sites:
        return True, "no CI counterpart in .github/workflows (always runs)", []
    firing = [s for s in sites if s.outcome == "run"]
    if firing:
        return True, firing[0].rule, []
    unknown = [s for s in sites if s.outcome == "unknown"]
    if unknown:
        detail = "; ".join(f"{s.workflow} job {s.job!r}: {s.rule}" for s in unknown)
        return True, f"cannot evaluate, so it runs: {detail}", []
    return False, "", list(sites)


def _select_all(
    lanes: Sequence[LaneLike],
    reason: str,
    changed: Sequence[str] = (),
    dirty: Sequence[str] = (),
    ref: str = BASE_REF,
) -> Selection:
    return Selection(
        base_ref=ref,
        all_reason=reason,
        changed_paths=tuple(changed),
        dirty_paths=tuple(dirty),
        verdicts=tuple(LaneVerdict(lane.task, lane.environment, True, f"every lane runs: {reason}") for lane in lanes),
    )


def select_lanes(
    repo_root: Path,
    lanes: Sequence[LaneLike],
    pixi_data: Mapping[str, Any],
    *,
    process: PosixProcess | None = None,
    var_lookup: Callable[[str], str] | None = None,
    base: str | None = None,
) -> Selection:
    """The lanes CI would run for this diff -- a pull request into ``base`` (:func:`base_branch` when ``None``) --
    read from ``.github/workflows/*.yml``.

    Never raises: a diff or workflow the reader cannot read selects every lane and says why.
    """
    repo_root = repo_root.resolve()
    proc = process or PosixProcess()
    changed: list[str] = []
    dirty: list[str] = []
    ref = BASE_REF
    try:
        branch = base if base is not None else base_branch()
        ref = base_ref(branch)
        with tempfile.TemporaryDirectory(prefix="preflight-select-") as scratch_name:
            return _select(
                repo_root,
                lanes,
                pixi_data,
                proc,
                Path(scratch_name),
                changed,
                dirty,
                var_lookup=var_lookup,
                base=branch,
            )
    except _SelectAll as exc:
        return _select_all(lanes, str(exc), changed, dirty, ref)
    except Exception as exc:  # noqa: BLE001 -- a lane that cannot decide runs
        return _select_all(lanes, f"selection failed ({type(exc).__name__}: {exc})", changed, dirty, ref)


def _select(
    root: Path,
    lanes: Sequence[LaneLike],
    pixi_data: Mapping[str, Any],
    process: PosixProcess,
    scratch: Path,
    changed: list[str],
    dirty: list[str],
    *,
    var_lookup: Callable[[str], str] | None = None,
    base: str = BASE_BRANCH,
) -> Selection:
    env = _git_env()
    ref = base_ref(base)
    probe = _git(process, root, ["rev-parse", "--verify", "--quiet", ref], env)
    if probe.returncode != 0:
        raise _SelectAll(f"{ref} does not exist")
    base_sha = probe.stdout.strip()
    workflows = load_workflows(root)

    changed.extend(
        _nul_paths(
            _git_ok(
                process,
                root,
                ["diff", "--name-only", "-z", "--no-renames", f"{ref}...HEAD"],
                env,
                "reading the diff",
            )
        )
    )
    for args in (
        ["diff", "--name-only", "-z", "--no-renames", "--cached"],
        ["diff", "--name-only", "-z", "--no-renames"],
        ["ls-files", "-z", "--others", "--exclude-standard"],
    ):
        dirty.extend(
            p for p in _nul_paths(_git_ok(process, root, args, env, "reading the working tree")) if p not in dirty
        )

    ci_registry = _load_ci_surfaces_registry(root)
    states = [
        _State(
            root,
            process,
            workflows,
            pixi_data,
            tuple(changed),
            env,
            scratch,
            ci_registry,
            ci_var_lookup=var_lookup,
            base=base,
        )
    ]
    if dirty:
        snapshot_env = _snapshot_env(process, root, scratch, env, base_sha, ref)
        union = tuple(dict.fromkeys([*changed, *dirty]))
        states.append(
            _State(
                root,
                process,
                workflows,
                pixi_data,
                union,
                snapshot_env,
                scratch,
                ci_registry,
                ci_var_lookup=var_lookup,
                base=base,
            )
        )

    verdicts: list[LaneVerdict] = []
    for lane in lanes:
        outcomes = [_outcome(state.sites_for(lane)) for state in states]
        chosen = next((o for o in outcomes if o[0]), None)
        if chosen is not None:
            verdicts.append(LaneVerdict(lane.task, lane.environment, True, reason=chosen[1]))
            continue
        skipped = outcomes[-1][2]  # the most complete view of the tree decides the journaled rule
        verdicts.append(
            LaneVerdict(
                lane.task,
                lane.environment,
                False,
                workflow="; ".join(dict.fromkeys(s.workflow for s in skipped)),
                rule="; ".join(f"{s.workflow} job {s.job!r}: {s.rule}" for s in skipped),
            )
        )
    return Selection(
        base_ref=ref,
        all_reason=None,
        changed_paths=tuple(changed),
        dirty_paths=tuple(dirty),
        verdicts=tuple(verdicts),
    )


def select_lanes_for_paths(
    repo_root: Path,
    lanes: Sequence[LaneLike],
    pixi_data: Mapping[str, Any],
    changed_paths: Sequence[str],
    *,
    process: PosixProcess | None = None,
) -> Selection:
    """Like :func:`select_lanes`, but evaluates workflow rules against explicit paths.

    Used by ``estate verify`` to ask which lanes CI would run for a ``pixi.toml`` diff
    without requiring that diff on the current branch (Story 100.4 / CAP-167).
    """
    repo_root = repo_root.resolve()
    proc = process or PosixProcess()
    changed = tuple(changed_paths)
    ref = BASE_REF
    try:
        branch = base_branch()
        ref = base_ref(branch)
        with tempfile.TemporaryDirectory(prefix="preflight-select-") as scratch_name:
            scratch = Path(scratch_name)
            env = _git_env()
            probe = _git(proc, repo_root, ["rev-parse", "--verify", "--quiet", ref], env)
            if probe.returncode != 0:
                raise _SelectAll(f"{ref} does not exist")
            workflows = load_workflows(repo_root)
            ci_registry = _load_ci_surfaces_registry(repo_root)
            states = [_State(repo_root, proc, workflows, pixi_data, changed, env, scratch, ci_registry, base=branch)]
            verdicts: list[LaneVerdict] = []
            for lane in lanes:
                outcomes = [_outcome(state.sites_for(lane)) for state in states]
                chosen = next((o for o in outcomes if o[0]), None)
                if chosen is not None:
                    verdicts.append(LaneVerdict(lane.task, lane.environment, True, reason=chosen[1]))
                    continue
                skipped = outcomes[-1][2]
                verdicts.append(
                    LaneVerdict(
                        lane.task,
                        lane.environment,
                        False,
                        workflow="; ".join(dict.fromkeys(s.workflow for s in skipped)),
                        rule="; ".join(f"{s.workflow} job {s.job!r}: {s.rule}" for s in skipped),
                    )
                )
            return Selection(
                base_ref=ref,
                all_reason=None,
                changed_paths=changed,
                dirty_paths=(),
                verdicts=tuple(verdicts),
            )
    except _SelectAll as exc:
        return _select_all(lanes, str(exc), changed, (), ref)
    except Exception as exc:  # noqa: BLE001
        return _select_all(lanes, f"selection failed ({type(exc).__name__}: {exc})", changed, (), ref)


def _evaluation_states(
    root: Path,
    pixi_data: Mapping[str, Any],
    process: PosixProcess,
    scratch: Path,
) -> list[_State]:
    """Build the same workflow-evaluation states ``_select`` uses (for service mutex keys)."""
    changed: list[str] = []
    dirty: list[str] = []
    env = _git_env()
    try:
        base = base_branch()
    except PreflightBaseError as exc:
        raise _SelectAll(str(exc)) from exc
    ref = base_ref(base)
    probe = _git(process, root, ["rev-parse", "--verify", "--quiet", ref], env)
    if probe.returncode != 0:
        raise _SelectAll(f"{ref} does not exist")
    base_sha = probe.stdout.strip()
    workflows = load_workflows(root)
    changed.extend(
        _nul_paths(
            _git_ok(
                process,
                root,
                ["diff", "--name-only", "-z", "--no-renames", f"{ref}...HEAD"],
                env,
                "reading the diff",
            )
        )
    )
    for args in (
        ["diff", "--name-only", "-z", "--no-renames", "--cached"],
        ["diff", "--name-only", "-z", "--no-renames"],
        ["ls-files", "-z", "--others", "--exclude-standard"],
    ):
        dirty.extend(
            p for p in _nul_paths(_git_ok(process, root, args, env, "reading the working tree")) if p not in dirty
        )
    ci_registry = _load_ci_surfaces_registry(root)
    states = [_State(root, process, workflows, pixi_data, tuple(changed), env, scratch, ci_registry, base=base)]
    if dirty:
        snapshot_env = _snapshot_env(process, root, scratch, env, base_sha, ref)
        union = tuple(dict.fromkeys([*changed, *dirty]))
        states.append(_State(root, process, workflows, pixi_data, union, snapshot_env, scratch, ci_registry, base=base))
    return states


def _firing_site(states: Sequence[_State], lane: LaneLike) -> _Site | None:
    for state in states:
        sites = state.sites_for(lane)
        selected, _, _ = _outcome(sites)
        if not selected:
            continue
        firing = next((s for s in sites if s.outcome == "run"), None)
        if firing is not None:
            return firing
        if not sites:
            return None
    return None


def _service_mutex_key_from_states(states: Sequence[_State], lane: LaneLike) -> str | None:
    site = _firing_site(states, lane)
    if site is None or site.twin:
        # Story 153.2: a registered local twin brings up its own services on its own ports, so the job's do not bind
        # it (the static key, read from the steps, gives it none either).
        return None
    workflows = states[0].workflows
    workflow = next((w for w in workflows if w.file == site.workflow), None)
    if workflow is None:
        return None
    job = workflow.jobs.get(site.job)
    if not isinstance(job, dict):
        return None
    services = job.get("services")
    if not isinstance(services, dict) or not services:
        return None
    return f"services:{','.join(sorted(str(k) for k in services))}"


def lane_service_mutex_key(
    repo_root: Path,
    lane: LaneLike,
    pixi_data: Mapping[str, Any],
    *,
    process: PosixProcess | None = None,
) -> str | None:
    """Mutex key when the lane's CI counterpart job declares ``services:``, else ``None``."""
    keys = service_mutex_keys(repo_root, [lane], pixi_data, process=process)
    return keys.get((lane.task, lane.environment))


def _static_service_mutex_key(
    lane: LaneLike,
    workflows: Sequence[Workflow],
    pixi_data: Mapping[str, Any],
) -> str | None:
    for workflow in workflows:
        if workflow.pull_request is None:
            continue
        for job_id, job in workflow.jobs.items():
            if not isinstance(job, dict):
                continue
            steps = job.get("steps")
            if not isinstance(steps, list):
                continue
            if not any(
                isinstance(step, dict)
                and isinstance(step.get("run"), str)
                and _step_matches(lane, step["run"], pixi_data)
                for step in steps
            ):
                continue
            services = job.get("services")
            if isinstance(services, dict) and services:
                return f"services:{','.join(sorted(str(k) for k in services))}"
    return None


def static_service_mutex_keys(
    repo_root: Path,
    lanes: Sequence[LaneLike],
    pixi_data: Mapping[str, Any],
) -> dict[tuple[str, str], str | None]:
    """Map ``(task, environment)`` to a service mutex key by reading workflow YAML only."""
    try:
        workflows = load_workflows(repo_root.resolve())
    except _SelectAll:
        return {(lane.task, lane.environment): None for lane in lanes}
    return {(lane.task, lane.environment): _static_service_mutex_key(lane, workflows, pixi_data) for lane in lanes}


def firing_workflows_for_lane(
    repo_root: Path,
    lane: LaneLike,
    pixi_data: Mapping[str, Any],
    *,
    process: PosixProcess | None = None,
) -> tuple[str, ...]:
    """Workflow files whose rules would run this lane for the current diff."""
    repo_root = repo_root.resolve()
    proc = process or PosixProcess()
    try:
        with tempfile.TemporaryDirectory(prefix="preflight-firing-") as scratch_name:
            states = _evaluation_states(repo_root, pixi_data, proc, Path(scratch_name))
            names: set[str] = set()
            for state in states:
                names.update(s.workflow for s in state.sites_for(lane) if s.outcome == "run")
            return tuple(sorted(names))
    except _SelectAll:
        return ()


def service_mutex_keys(
    repo_root: Path,
    lanes: Sequence[LaneLike],
    pixi_data: Mapping[str, Any],
    *,
    process: PosixProcess | None = None,
) -> dict[tuple[str, str], str | None]:
    """Map ``(task, environment)`` to a service mutex key (or ``None``).

    Uses the same firing-site logic as lane selection (runs workflow ``changes`` jobs).
    ``run_preflight`` prefers :func:`static_service_mutex_keys` to avoid a second evaluation pass.
    """
    repo_root = repo_root.resolve()
    proc = process or PosixProcess()
    try:
        with tempfile.TemporaryDirectory(prefix="preflight-services-") as scratch_name:
            states = _evaluation_states(repo_root, pixi_data, proc, Path(scratch_name))
            return {(lane.task, lane.environment): _service_mutex_key_from_states(states, lane) for lane in lanes}
    except _SelectAll:
        return {(lane.task, lane.environment): None for lane in lanes}


# ---------------------------------------------------------------------------
# The touched scope (Story 103.6): does the diff itself change what a lane checks?
# ---------------------------------------------------------------------------

LINT_TYPES_TASK = "lint-types"
_STATION_ENVIRONMENT_PREFIX = "pyforge-"
_STATION_PACKAGE_PREFIXES = ("pyforge-", "django-")
_PYTHON_SUFFIXES = (".py", ".pyi")
#: Story 71.14: ``pyforge-deps-test`` runs ``tests/packaging``. The dependency-completeness test there reads each
#: ``pyforge-*`` package's two manifests and every ``.py`` under its ``src/``; the others read the root ``pixi.toml``
#: and the root ``Containerfile*``. Those paths keep its lane in a touched run.
PACKAGING_TESTS_TASK = "pyforge-deps-test"
_PACKAGE_MANIFESTS = ("pyproject.toml", "pixi.toml")


@dataclass(frozen=True)
class TouchVerdict:
    """Whether the diff changes what one lane checks, and which rule said so."""

    touched: bool
    reason: str = ""


def touched_paths(selection: Selection) -> tuple[str, ...]:
    """The paths the selection read: the committed diff, then the working tree's, each once."""
    return tuple(dict.fromkeys([*selection.changed_paths, *selection.dirty_paths]))


def _under(path: str, root: str) -> bool:
    return path == root or path.startswith(root.rstrip("/") + "/")


def is_packaging_test_input(path: str) -> bool:
    """Whether ``path`` is one ``tests/packaging`` reads (Story 71.14): a ``pyforge-*`` package's ``pyproject.toml``
    or ``pixi.toml``, a ``.py`` file under the package's ``src/``, the root ``pixi.toml`` or a root ``Containerfile*``."""
    if path == "pixi.toml" or ("/" not in path and path.startswith("Containerfile")):
        return True
    prefix = f"{STATION_PACKAGES}/{_STATION_ENVIRONMENT_PREFIX}"
    if not path.startswith(prefix):
        return False
    parts = path[len(STATION_PACKAGES) + 1 :].split("/")
    if len(parts) == 2:
        return parts[1] in _PACKAGE_MANIFESTS
    return len(parts) > 2 and parts[1] == "src" and path.endswith(".py")


def station_package_dirs(repo_root: Path, environment: str) -> tuple[str, ...]:
    """The station packages of a lane in environment ``pyforge-<x>``: ``src/shared/packages/pyforge-<x>`` and
    ``src/shared/packages/django-<x>``, each only when the directory exists. Any other environment has none."""
    if not environment.startswith(_STATION_ENVIRONMENT_PREFIX):
        return ()
    name = environment[len(_STATION_ENVIRONMENT_PREFIX) :]
    if not name:
        return ()
    found: list[str] = []
    for prefix in _STATION_PACKAGE_PREFIXES:
        relative = f"{STATION_PACKAGES}/{prefix}{name}"
        if (repo_root / relative).is_dir():
            found.append(relative)
    return tuple(found)


def command_paths(repo_root: Path, pixi_data: Mapping[str, Any], task: str) -> tuple[str, ...]:
    """The repository paths a task's own ``cmd`` names, as POSIX paths relative to the root.

    Each word of the command is read relative to the task's ``cwd`` (the root when it has none), and counts when
    it names an existing file or directory inside the repository other than the root itself. A pytest node id
    counts as its file. Options, ``$`` expansions and the ``cwd`` itself are not paths the command names.
    """
    definition = _task_def(pixi_data, task)
    if definition is None:
        return ()
    cmd = definition.get("cmd")
    if isinstance(cmd, list):
        cmd = " ".join(str(part) for part in cmd)
    if not isinstance(cmd, str):
        return ()
    cwd = definition.get("cwd")
    base = cwd if isinstance(cwd, str) and cwd else "."
    try:
        words = shlex.split(cmd)
    except ValueError:
        words = cmd.split()
    found: list[str] = []
    for word in words:
        if word in _SEPARATORS or word.startswith("-") or "$" in word:
            continue
        candidate = word.split("::", 1)[0]
        relative = os.path.normpath(os.path.join(base, candidate)).replace(os.sep, "/")
        if relative in (".", "") or relative == ".." or relative.startswith("../") or os.path.isabs(relative):
            continue
        if (repo_root / relative).exists() and relative not in found:
            found.append(relative)
    return tuple(found)


#: The constant in the lint runner (``scripts/lint_types.py``) naming the platform tree its ruff verbs also check
#: (steward Story 153.1); a touched run keeps the lint lanes when the diff touches that tree (Story 153.2's review).
LINT_PLATFORM_CONSTANT = "PLATFORM_DIR"


def _root_relative(node: ast.expr) -> str | None:
    """``ROOT / "a" / "b"`` as ``a/b``; anything else ``None``."""
    parts: list[str] = []
    while isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
        if not (isinstance(node.right, ast.Constant) and isinstance(node.right.value, str)):
            return None
        parts.append(node.right.value)
        node = node.left
    if not (isinstance(node, ast.Name) and node.id == "ROOT") or not parts:
        return None
    return "/".join(reversed(parts))


def lint_types_platform_roots(repo_root: Path, pixi_data: Mapping[str, Any]) -> tuple[str, ...]:
    """The trees the lint runner's :data:`LINT_PLATFORM_CONSTANT` names, read from the runner itself.

    The runner is each script the ``lint-types`` closure's commands name (``scripts/lint_types.py``); its module-level
    ``PLATFORM_DIR = ROOT / "src" / "platform"`` is the one declaration, parsed, never imported or copied here.
    """
    found: list[str] = []
    for task in sorted(lint_types_tasks(pixi_data)):
        for named in command_paths(repo_root, pixi_data, task):
            if not named.endswith(".py"):
                continue
            try:
                tree = ast.parse((repo_root / named).read_text(encoding="utf-8"))
            except OSError, SyntaxError, ValueError:
                continue
            for node in tree.body:
                if not isinstance(node, ast.Assign):
                    continue
                if not any(
                    isinstance(target, ast.Name) and target.id == LINT_PLATFORM_CONSTANT for target in node.targets
                ):
                    continue
                root = _root_relative(node.value)
                if root and root not in found:
                    found.append(root)
    return tuple(found)


def lint_types_tasks(pixi_data: Mapping[str, Any]) -> frozenset[str]:
    """The tasks of the ``lint-types`` lane, read from its ``depends-on`` closure in ``pixi.toml``."""
    if _task_def(pixi_data, LINT_TYPES_TASK) is None:
        return frozenset()
    return frozenset(_closure(pixi_data, LINT_TYPES_TASK) - {LINT_TYPES_TASK})


def touch_verdict(
    repo_root: Path,
    lane: LaneLike,
    pixi_data: Mapping[str, Any],
    changed: Sequence[str],
    *,
    lint_tasks: frozenset[str] | None = None,
    lint_roots: tuple[str, ...] | None = None,
    twin_dirs: tuple[str, ...] | None = None,
    main_only_pushes: tuple[tuple[str, dict[str, Any]], ...] | None = None,
) -> TouchVerdict:
    """Whether ``changed`` touches ``lane`` (Story 103.6): its station package, a path its command names, for the
    packaging-tests lane a path ``tests/packaging`` reads (Story 71.14), for a lane of the ``lint-types``
    closure a Python file under ``src/`` or any path under the platform tree its runner checks
    (:func:`lint_types_platform_roots`), for a registered local twin a path under the working directory of
    the CI job it stands for (:func:`twin_working_directories`; steward Story 153.2's review), or -- for the twin of a
    job that runs only on main -- a path that fires the push to main its job runs on (:func:`main_only_twin_pushes`;
    steward Story 117.48: the pull request never runs that job, so CI cannot arbitrate it before the merge). The lane
    is its task and its environment: a station's lanes are told apart by environment alone (each coverage gate runs
    one command). ``lint_roots``, ``twin_dirs`` and ``main_only_pushes`` are read from the tree when not given."""
    for package in station_package_dirs(repo_root, lane.environment):
        hit = next((path for path in changed if _under(path, package)), None)
        if hit is not None:
            return TouchVerdict(True, f"its station package {package}/ changed ({hit})")
    for named in command_paths(repo_root, pixi_data, lane.task):
        hit = next((path for path in changed if _under(path, named)), None)
        if hit is not None:
            return TouchVerdict(True, f"its command names {named}, which changed ({hit})")
    if lane.task == PACKAGING_TESTS_TASK:
        hit = next((path for path in changed if is_packaging_test_input(path)), None)
        if hit is not None:
            return TouchVerdict(True, f"tests/packaging reads {hit}, which changed")
    tasks = lint_types_tasks(pixi_data) if lint_tasks is None else lint_tasks
    if lane.task in tasks:
        hit = next((path for path in changed if path.startswith("src/") and path.endswith(_PYTHON_SUFFIXES)), None)
        if hit is not None:
            return TouchVerdict(True, f"lint and types: Python under src/ changed ({hit})")
        roots = lint_types_platform_roots(repo_root, pixi_data) if lint_roots is None else lint_roots
        for root in roots:
            hit = next((path for path in changed if _under(path, root)), None)
            if hit is not None:
                return TouchVerdict(True, f"lint and types: its ruff verbs check {root}/, which changed ({hit})")
    if twin_dirs is None:
        twin_dirs = twin_working_directories_by_task(repo_root, [lane.task])[lane.task]
    for directory in twin_dirs:
        hit = next((path for path in changed if _under(path, directory)), None)
        if hit is not None:
            return TouchVerdict(
                True, f"its CI job runs in {directory}/ (defaults.run.working-directory), which changed ({hit})"
            )
    if main_only_pushes is None:
        main_only_pushes = main_only_twin_pushes_by_task(repo_root, [lane.task])[lane.task]
    for file_name, push in main_only_pushes:
        try:
            fires, rule = _push_fires(push, changed)
        except _Unevaluable as exc:
            return TouchVerdict(True, f"its CI job in {file_name} runs only on main, and {exc}, so it runs")
        if fires:
            return TouchVerdict(True, f"its CI job in {file_name} runs only on main, on this push: {rule}")
    return TouchVerdict(False)
