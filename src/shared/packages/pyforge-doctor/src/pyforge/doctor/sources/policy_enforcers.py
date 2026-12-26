"""AGENTS.md Policy bullets and their enforcers (Story 86.3, DOCTOR-CAP-112).

AGENTS.md's ``## Policy`` section is the repository's rule list, and nothing says which rule a hook, a detector or a
test holds and which rule only a reader's care holds. A rule can be added with no enforcer and no one is told. This
source reads the map ``docs/governance/policy-enforcers.toml`` against the section, so each rule names what enforces it
or says in writing that nothing does. It is a repo-scope source of ``detectors-ci``: every branch is judged by it, and
it reads files of the tree only, offline.

The map. One ``[[policy]]`` table for each bullet, keyed by the bullet's own text (``bullet``; a bullet carried over
several lines is one line joined with single spaces). A row names its enforcers, each one of

* ``{ kind = "hook", id = "<id>" }``: a row of the roster's ``session_denials`` (``docs/governance/guild-roster.json``);
* ``{ kind = "detector", name = "<name>" }``: a detector that runs at the merge bar, ``detectors-ci``, which runs
  ``repo`` scope only. Either a source ``scripts/detectors.py`` runs (a name of its ``_DOCTOR_SOURCE_TASKS``) whose
  registered scope is ``repo`` and that ``_ADVISORY_SOURCES`` does not soften, or a ``scripts/*_check.py`` /
  ``docs/dashboard/check_*.py`` file whose ``DETECTOR = {"scope": "repo"}`` (named by its file stem). A ``runtime``
  detector, an advisory source and a name nothing registers each FAIL: existence alone is not enforcement;
* ``{ kind = "test", node = "<file>::<function>" }`` (or ``<file>::<Class>::<method>``): a test the tree holds;

or ``prose_only`` with the written reason no enforcer exists. ``gap`` is an optional note, beside the enforcers, of what
the bullet says that they do not cover. A row holds enforcers or ``prose_only``, never both and never neither.

Findings. One FAIL ``policy-bullet-without-row`` for a bullet with no row; one FAIL ``policy-row-without-bullet`` for a
row whose bullet AGENTS.md does not hold (a reworded bullet fails both ways, so its row moves with it); one FAIL
``policy-enforcer-missing`` for each enforcer that does not hold (an id the roster lacks, a detector nothing registers
or one that does not run at the merge bar, a test file or function not found); one FAIL ``policy-row-malformed`` for a
row that breaks the schema above or repeats a bullet; one FAIL ``policy-map-unreadable`` for a map that does not parse;
one FAIL ``policy-section-missing`` for an AGENTS.md that holds no ``- `` bullet under ``## Policy`` (the heading
renamed, the bullets restyled or emptied: the map would be judged against nothing, and no second step re-runs this source
with ``--fail-unevaluable``). One OK ``policy-enforcers`` summary row when nothing fails. A tree with no readable
AGENTS.md is one ``policy-enforcers-unevaluable`` WARN, never an OK.
"""

from __future__ import annotations

import ast
import json
import tomllib
from collections import Counter
from pathlib import Path

from ..models import UNEVALUABLE_EVIDENCE_KEY, DoctorStatus, Finding, Source
from . import degrade_on_exception, scope_for

__all__ = ("MAP_REL", "gather")

_CHECK_NO_ROW = "policy-bullet-without-row"
_CHECK_NO_BULLET = "policy-row-without-bullet"
_CHECK_MISSING = "policy-enforcer-missing"
_CHECK_MALFORMED = "policy-row-malformed"
_CHECK_UNREADABLE = "policy-map-unreadable"
_CHECK_NO_SECTION = "policy-section-missing"
_CHECK_SUMMARY = "policy-enforcers"
_CHECK_UNEVALUABLE = f"{_CHECK_SUMMARY}-unevaluable"

_AGENTS_REL = "AGENTS.md"
MAP_REL = "docs/governance/policy-enforcers.toml"
_ROSTER_REL = "docs/governance/guild-roster.json"
_DETECTORS_REL = "scripts/detectors.py"
_POLICY_HEADING = "## Policy"
_TASKS_NAME = "_DOCTOR_SOURCE_TASKS"
_ADVISORY_NAME = "_ADVISORY_SOURCES"
#: The one scope ``detectors-ci`` (the merge bar) runs: ``python scripts/detectors.py --scope repo``.
_MERGE_BAR_SCOPE = "repo"
#: Where ``scripts/detectors.py`` looks for a detector file (its ``SEARCH``), and the one file it adds by name.
_DETECTOR_GLOBS = (("scripts", "*_check.py"), ("docs/dashboard", "check_*.py"), ("scripts", "ci_surface_gates.py"))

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


def _assigned_literal(tree: ast.Module, name: str) -> object | None:
    """The literal a module-level ``name = ...`` (or ``name: T = ...``) assigns, read from the syntax tree; ``None``
    when the module assigns no such literal."""
    for node in tree.body:
        if isinstance(node, ast.Assign):
            targets, value = node.targets, node.value
        elif isinstance(node, ast.AnnAssign) and node.value is not None:
            targets, value = [node.target], node.value
        else:
            continue
        if any(isinstance(t, ast.Name) and t.id == name for t in targets):
            try:
                return ast.literal_eval(value)
            except ValueError:
                return None
    return None


def _parse(path: Path) -> ast.Module | None:
    text = _read(path)
    if text is None:
        return None
    try:
        return ast.parse(text)
    except SyntaxError:
        return None


def _doctor_source_detectors(target: Path) -> dict[str, str | None]:
    """The sources ``scripts/detectors.py`` runs, each with ``None`` when it fails the merge bar or the reason it does
    not: the first element of each row of the file's ``_DOCTOR_SOURCE_TASKS`` (read from its syntax tree, never
    imported), judged by the scope the doctor registry gives the source and by the file's ``_ADVISORY_SOURCES``."""
    tree = _parse(target / _DETECTORS_REL)
    if tree is None:
        return {}
    rows = _assigned_literal(tree, _TASKS_NAME)
    advisory = _assigned_literal(tree, _ADVISORY_NAME)
    softened = set(advisory) if isinstance(advisory, dict) else set()
    found: dict[str, str | None] = {}
    for row in rows if isinstance(rows, tuple | list) else ():
        if not (isinstance(row, tuple | list) and row and isinstance(row[0], str)):
            continue
        name = row[0]
        try:
            scope = scope_for(Source(name))
        except ValueError:
            found[name] = f"{name!r} is no doctor Source, so {_DETECTORS_REL} cannot run it"
            continue
        if scope != _MERGE_BAR_SCOPE:
            found[name] = f"the source has scope {scope!r}, and detectors-ci runs {_MERGE_BAR_SCOPE!r} scope only"
        elif name in softened:
            found[name] = f"the source is advisory (in {_ADVISORY_NAME}): a FAIL is counted and fails no run"
        else:
            found[name] = None
    return found


def _declared_scope(path: Path) -> str | None:
    """The ``scope`` of a script's module-level ``DETECTOR = {"scope": ...}``, or ``None`` when it declares none (it is
    absent, ``None``, or carries a scope ``scripts/detectors.py`` does not know)."""
    tree = _parse(path)
    declared = _assigned_literal(tree, "DETECTOR") if tree is not None else None
    scope = declared.get("scope") if isinstance(declared, dict) else None
    return scope if scope in ("repo", "runtime") else None


def _registered_detectors(target: Path) -> dict[str, str | None]:
    """The detector names ``scripts/detectors.py`` would run, each with ``None`` when it runs at the merge bar or the
    reason it does not: a doctor source of its ``_DOCTOR_SOURCE_TASKS`` and the stem of each detector file it
    discovers that declares ``DETECTOR = {"scope": ...}``."""
    found = _doctor_source_detectors(target)
    for folder, pattern in _DETECTOR_GLOBS:
        for path in sorted((target / folder).glob(pattern)):
            scope = _declared_scope(path)
            if scope is None:
                continue
            found[path.stem] = (
                None
                if scope == _MERGE_BAR_SCOPE
                else f"{path.relative_to(target).as_posix()} declares scope {scope!r}, and detectors-ci runs "
                f"{_MERGE_BAR_SCOPE!r} scope only"
            )
    return found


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
    # A pytest node id names a module-level function, or a method written directly in a module-level class: a
    # method asked for as a function, and a function nested in another, are no node.
    body: list[ast.stmt] = tree.body
    if len(path) == 2:
        classes = [n for n in body if isinstance(n, ast.ClassDef) and n.name == path[0]]
        if not classes:
            return f"{file_part} holds no class {path[0]}"
        body = classes[0].body
    if any(isinstance(n, ast.FunctionDef | ast.AsyncFunctionDef) and n.name == path[-1] for n in body):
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
            if ref not in self.detectors:
                return f"{_DETECTORS_REL} registers no detector {ref!r}"
            return self.detectors[ref]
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
        return (
            _finding(
                _CHECK_NO_SECTION,
                DoctorStatus.FAIL,
                f"{_AGENTS_REL} holds no '- ' bullet under {_POLICY_HEADING!r}: the heading is renamed or the "
                f"bullets are restyled, and {MAP_REL} would be judged against nothing",
                {"path": _AGENTS_REL, "heading": _POLICY_HEADING},
            ),
        )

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
                        f"{label}: {kind} enforcer {ref!r} does not hold: {reason}",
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
