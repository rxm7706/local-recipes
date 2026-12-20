"""AGENTS.md Policy bullets and their enforcers (Story 86.3, DOCTOR-CAP-112).

AGENTS.md's ``## Policy`` section is the repository's rule list, and nothing says which rule a hook, a detector or a
test holds and which rule only a reader's care holds. A rule can be added with no enforcer and no one is told. This
source reads the map ``docs/governance/policy-enforcers.toml`` against the section, so each rule names what enforces it
or says in writing that nothing does. It is a repo-scope source of ``detectors-ci``: every branch is judged by it, and
it reads files of the tree only, offline.

The map. One ``[[policy]]`` table for each bullet, keyed by the bullet's own text (``bullet``; a bullet carried over
several lines is one line joined with single spaces). A row names its enforcers, each one of

* ``{ kind = "hook", id = "<id>" }``: a row of the roster's ``session_denials`` (``docs/governance/guild-roster.json``);
* ``{ kind = "detector", name = "<name>" }``: a source ``scripts/detectors.py`` runs (a name of its
  ``_DOCTOR_SOURCE_TASKS``), or a ``scripts/*_check.py`` / ``docs/dashboard/check_*.py`` file that declares
  ``DETECTOR = {...}`` (named by its file stem);
* ``{ kind = "test", node = "<file>::<function>" }`` (or ``<file>::<Class>::<method>``): a test the tree holds;

or ``prose_only`` with the written reason no enforcer exists. ``gap`` is an optional note, beside the enforcers, of what
the bullet says that they do not cover. A row holds enforcers or ``prose_only``, never both and never neither.

Findings. One FAIL ``policy-bullet-without-row`` for a bullet with no row; one FAIL ``policy-row-without-bullet`` for a
row whose bullet AGENTS.md no longer holds (a reworded bullet fails both ways, so its row moves with it); one FAIL
``policy-enforcer-missing`` for each enforcer that does not exist (an id the roster lacks, a name nothing registers, a
test file or function not found); one FAIL ``policy-row-malformed`` for a row that breaks the schema above or repeats a
bullet; one FAIL ``policy-map-unreadable`` for a map that does not parse. One OK ``policy-enforcers`` summary row when
nothing fails. A tree with no AGENTS.md, or no bullet under ``## Policy``, is one ``policy-enforcers-unevaluable`` WARN,
never an OK.
"""

from __future__ import annotations

import ast
import json
import re
import tomllib
from collections import Counter
from pathlib import Path

from ..models import UNEVALUABLE_EVIDENCE_KEY, DoctorStatus, Finding, Source
from . import degrade_on_exception

__all__ = ("MAP_REL", "gather")

_CHECK_NO_ROW = "policy-bullet-without-row"
_CHECK_NO_BULLET = "policy-row-without-bullet"
_CHECK_MISSING = "policy-enforcer-missing"
_CHECK_MALFORMED = "policy-row-malformed"
_CHECK_UNREADABLE = "policy-map-unreadable"
_CHECK_SUMMARY = "policy-enforcers"
_CHECK_UNEVALUABLE = f"{_CHECK_SUMMARY}-unevaluable"

_AGENTS_REL = "AGENTS.md"
MAP_REL = "docs/governance/policy-enforcers.toml"
_ROSTER_REL = "docs/governance/guild-roster.json"
_DETECTORS_REL = "scripts/detectors.py"
_POLICY_HEADING = "## Policy"
_TASKS_NAME = "_DOCTOR_SOURCE_TASKS"
#: Where ``scripts/detectors.py`` looks for a detector file (its ``SEARCH``), and the one file it adds by name.
_DETECTOR_GLOBS = (("scripts", "*_check.py"), ("docs/dashboard", "check_*.py"), ("scripts", "ci_surface_gates.py"))
_DETECTOR_DECLARATION = re.compile(r"^DETECTOR\s*=\s*\{", re.MULTILINE)

_KINDS = {"hook": "id", "detector": "name", "test": "node"}
_ROW_KEYS = frozenset({"bullet", "enforcers", "prose_only", "gap"})


def _read(path: Path) -> str | None:
    try:
        return path.read_text(encoding="utf-8")
    except OSError, UnicodeDecodeError:
        return None


def _bullets(text: str) -> tuple[str, ...] | None:
    """The bullets of the ``## Policy`` section, each as one line; ``None`` when the heading is absent."""
    lines = text.splitlines()
    try:
        start = next(i for i, line in enumerate(lines) if line.strip() == _POLICY_HEADING)
    except StopIteration:
        return None
    bullets: list[list[str]] = []
    for line in lines[start + 1 :]:
        if line.startswith("## "):
            break
        if line.startswith("- "):
            bullets.append([line[2:].strip()])
        elif line.strip() and line[:1].isspace() and bullets:
            bullets[-1].append(line.strip())
    return tuple(" ".join(parts) for parts in bullets)


def _roster_hook_ids(target: Path) -> tuple[frozenset[str], str | None]:
    """The ids of the roster's ``session_denials``, and the reason they could not be read (else ``None``)."""
    text = _read(target / _ROSTER_REL)
    if text is None:
        return frozenset(), f"{_ROSTER_REL} cannot be read"
    try:
        rows = json.loads(text)["session_denials"]
    except ValueError, KeyError, TypeError:
        return frozenset(), f"{_ROSTER_REL} holds no session_denials list"
    if not isinstance(rows, list):
        return frozenset(), f"{_ROSTER_REL} holds no session_denials list"
    return frozenset(row["id"] for row in rows if isinstance(row, dict) and isinstance(row.get("id"), str)), None


def _registered_detectors(target: Path) -> frozenset[str]:
    """The detector names ``scripts/detectors.py`` would run: the first element of each row of its
    ``_DOCTOR_SOURCE_TASKS``, read from the file's syntax tree (never imported), and the stem of each detector file it
    discovers that declares ``DETECTOR = {...}``."""
    names: set[str] = set()
    text = _read(target / _DETECTORS_REL)
    if text is not None:
        try:
            tree = ast.parse(text)
        except SyntaxError:
            tree = None
        for node in tree.body if tree is not None else ():
            if isinstance(node, ast.Assign):
                targets, value = node.targets, node.value
            elif isinstance(node, ast.AnnAssign) and node.value is not None:
                targets, value = [node.target], node.value
            else:
                continue
            if not any(isinstance(t, ast.Name) and t.id == _TASKS_NAME for t in targets):
                continue
            try:
                rows = ast.literal_eval(value)
            except ValueError:
                continue
            names.update(row[0] for row in rows if isinstance(row, tuple) and row and isinstance(row[0], str))
    for folder, pattern in _DETECTOR_GLOBS:
        for path in sorted((target / folder).glob(pattern)):
            declared = _read(path)
            if declared is not None and _DETECTOR_DECLARATION.search(declared):
                names.add(path.stem)
    return frozenset(names)


def _test_node_exists(target: Path, node: str) -> str | None:
    """``None`` when the test node is in the tree, else the reason it is not."""
    file_part, *path = node.split("::")
    if not file_part or not path or not all(path) or len(path) > 2:
        return f"{node!r} is not <file>::<function> or <file>::<Class>::<method>"
    resolved = (target / file_part).resolve()
    if not resolved.is_relative_to(target.resolve()):
        return f"{file_part} is outside the tree"
    text = _read(resolved)
    if text is None:
        return f"{file_part} is not a readable file of the tree"
    try:
        tree = ast.parse(text)
    except SyntaxError:
        return f"{file_part} does not parse"
    scope: ast.AST = tree
    if len(path) == 2:
        classes = [n for n in ast.walk(tree) if isinstance(n, ast.ClassDef) and n.name == path[0]]
        if not classes:
            return f"{file_part} holds no class {path[0]}"
        scope = classes[0]
    if any(isinstance(n, ast.FunctionDef | ast.AsyncFunctionDef) and n.name == path[-1] for n in ast.walk(scope)):
        return None
    return f"{file_part} holds no function {path[-1]}"


class _Context:
    """What the enforcers are judged against, each read once."""

    def __init__(self, target: Path) -> None:
        self.target = target
        self.hook_ids, self.roster_problem = _roster_hook_ids(target)
        self.detectors = _registered_detectors(target)

    def missing(self, kind: str, ref: str) -> str | None:
        """The reason the enforcer is not there, or ``None`` when it is."""
        if kind == "hook":
            if ref in self.hook_ids:
                return None
            return f"no session_denials row with id {ref!r}" + (
                f" ({self.roster_problem})" if self.roster_problem else ""
            )
        if kind == "detector":
            return None if ref in self.detectors else f"{_DETECTORS_REL} registers no detector {ref!r}"
        return _test_node_exists(self.target, ref)


def _row_problem(row: object) -> str | None:
    """Why a map row breaks the schema, or ``None``."""
    if not isinstance(row, dict):
        return "the row is not a table"
    unknown = sorted(set(row) - _ROW_KEYS)
    if unknown:
        return f"unknown key(s) {', '.join(unknown)}"
    if not isinstance(row.get("bullet"), str) or not row["bullet"].strip():
        return "no bullet text"
    if "gap" in row and not (isinstance(row["gap"], str) and row["gap"].strip()):
        return "gap is blank"
    enforcers = row.get("enforcers", [])
    if not isinstance(enforcers, list):
        return "enforcers is not a list"
    for item in enforcers:
        if not isinstance(item, dict) or item.get("kind") not in _KINDS:
            return f"an enforcer has no kind of {', '.join(_KINDS)}"
        key = _KINDS[item["kind"]]
        if set(item) != {"kind", key} or not isinstance(item[key], str) or not item[key].strip():
            return f"a {item['kind']} enforcer holds exactly kind and a non-blank {key}"
    prose = row.get("prose_only")
    if prose is not None and not (isinstance(prose, str) and prose.strip()):
        return "prose_only is blank"
    if enforcers and prose is not None:
        return "a row holds enforcers or prose_only, not both"
    if not enforcers and prose is None:
        return "a row holds enforcers or a prose_only reason"
    return None


def _finding(check: str, status: DoctorStatus, message: str, evidence: dict[str, object]) -> Finding:
    return Finding(source=Source.POLICY_ENFORCERS, check=check, status=status, message=message, evidence=evidence)


def _unevaluable(reason: str) -> tuple[Finding, ...]:
    return (
        _finding(
            _CHECK_UNEVALUABLE,
            DoctorStatus.WARN,
            f"{_CHECK_SUMMARY}: cannot evaluate: {reason}",
            {UNEVALUABLE_EVIDENCE_KEY: True, "reason": reason},
        ),
    )


def _gather_all(target: Path) -> tuple[Finding, ...]:
    agents = _read(target / _AGENTS_REL)
    if agents is None:
        return _unevaluable(f"{_AGENTS_REL} cannot be read under {target}")
    bullets = _bullets(agents)
    if not bullets:
        return _unevaluable(f"{_AGENTS_REL} holds no bullet under {_POLICY_HEADING!r}")

    map_text = _read(target / MAP_REL)
    rows: list[object] = []
    if map_text is not None:
        try:
            loaded = tomllib.loads(map_text).get("policy", [])
        except tomllib.TOMLDecodeError as exc:
            return (
                _finding(_CHECK_UNREADABLE, DoctorStatus.FAIL, f"{MAP_REL} does not parse: {exc}", {"path": MAP_REL}),
            )
        if not isinstance(loaded, list):
            return (
                _finding(
                    _CHECK_UNREADABLE,
                    DoctorStatus.FAIL,
                    f"{MAP_REL}: policy is not an array of tables",
                    {"path": MAP_REL},
                ),
            )
        rows = loaded

    fails: list[Finding] = []
    context = _Context(target)
    held = frozenset(bullets)
    seen: Counter[str] = Counter()
    by_kind: Counter[str] = Counter()
    prose_only = 0
    for index, row in enumerate(rows, start=1):
        problem = _row_problem(row)
        text = row["bullet"] if isinstance(row, dict) and isinstance(row.get("bullet"), str) else ""
        label = f"{MAP_REL} row {index}" + (f" ({text[:60]!r})" if text else "")
        if problem is not None:
            fails.append(
                _finding(
                    _CHECK_MALFORMED,
                    DoctorStatus.FAIL,
                    f"{label}: {problem}",
                    {"path": MAP_REL, "row": index, "reason": problem},
                )
            )
        if text:
            # A malformed row is still the row of its bullet: the finding above says what to fix, not "no row".
            seen[text] += 1
            if seen[text] == 2:
                fails.append(
                    _finding(
                        _CHECK_MALFORMED,
                        DoctorStatus.FAIL,
                        f"{label}: a second row for a bullet that already has one",
                        {"path": MAP_REL, "row": index, "reason": "duplicate bullet", "bullet": text},
                    )
                )
            if text not in held:
                fails.append(
                    _finding(
                        _CHECK_NO_BULLET,
                        DoctorStatus.FAIL,
                        f"{label}: {_AGENTS_REL} holds no such Policy bullet; move the row with the reworded bullet or drop it",
                        {"path": MAP_REL, "row": index, "bullet": text},
                    )
                )
        if problem is not None or not isinstance(row, dict):
            continue
        if "prose_only" in row:
            prose_only += 1
        for item in row.get("enforcers", []):
            kind, ref = item["kind"], item[_KINDS[item["kind"]]]
            by_kind[kind] += 1
            reason = context.missing(kind, ref)
            if reason is not None:
                fails.append(
                    _finding(
                        _CHECK_MISSING,
                        DoctorStatus.FAIL,
                        f"{label}: {kind} enforcer {ref!r} does not exist: {reason}",
                        {"path": MAP_REL, "row": index, "bullet": text, "kind": kind, "ref": ref, "reason": reason},
                    )
                )
    for bullet in bullets:
        if bullet not in seen:
            fails.append(
                _finding(
                    _CHECK_NO_ROW,
                    DoctorStatus.FAIL,
                    f"{_AGENTS_REL} Policy bullet has no row in {MAP_REL}: {bullet!r}",
                    {"path": _AGENTS_REL, "bullet": bullet},
                )
            )
    if fails:
        return tuple(fails)
    return (
        _finding(
            _CHECK_SUMMARY,
            DoctorStatus.OK,
            f"{len(bullets)} Policy bullet(s), {len(rows)} map row(s); {prose_only} prose-only; "
            f"enforcers: {', '.join(f'{n} {k}' for k, n in sorted(by_kind.items())) or 'none'}",
            {"bullets": len(bullets), "rows": len(rows), "prose_only": prose_only, "enforcers_by_kind": dict(by_kind)},
        ),
    )


def gather(target: Path) -> tuple[Finding, ...]:
    """Each AGENTS.md Policy bullet against ``docs/governance/policy-enforcers.toml`` and the enforcers it names
    (Story 86.3)."""
    return degrade_on_exception(
        Source.POLICY_ENFORCERS,
        _CHECK_MALFORMED,
        lambda: _gather_all(target),
    )
