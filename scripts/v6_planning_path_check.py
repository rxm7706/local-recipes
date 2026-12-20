#!/usr/bin/env python3
"""Name every reference to a v6 planning path outside the store (steward Story 165.4, STEWRD-CAP-197).

The BMAD v7 move converts the eight v6 projects into one program tree (steward Story 164.3), folds each Spec into
its initiative (Story 164.4) and makes every skill a real folder under ``.agents/skills/`` (Story 164.9, operator
ruling 2026-12-07 (bd): 'One real tree for everything'). Upstream's guide lists a reference outside the store and
never edits it, and five lanes each re-point a share; this check holds that every share is done.

It reads the executable and configuration text of every tracked file (``git ls-files``) and names, by file and line:

* a path of the v6 store (``planning-artifacts``, written out, in a glob, a format pattern or an f-string);
* an ``epics.md`` or a ``sprint-status`` file;
* a store ``SPEC.md`` (``spec-<name>/SPEC.md``);
* a ``_bmad/`` file the cleanup of Story 164.2 or a Skill Forge apply removed (``REMOVED_BMAD``);
* a skill path under a harness folder (``.claude/skills`` or ``.devin/skills``), written out or, in Python, built from
  string constants: joined by ``/`` (``ROOT / ".claude" / "skills"``, ``Path(".claude") / "skills"``), by a ``Path``,
  ``PurePath``, ``os.path.join`` or ``joinpath`` call (``Path(".claude").joinpath("skills")``, the receiver of a
  ``.joinpath`` included), by ``+`` (``".claude" + "/skills/x"``), or listed (``(".claude", "skills")``). A part held
  in a name (``H = ".claude"``), a ``.format`` or a ``%`` pattern is not read.

A Python file that spells a store path, an ``epics.md`` or a ``sprint-status`` by ``+`` (``"epics" + ".md"``,
``"planning" + "-artifacts"``, ``"sprint" + "-status"``) is read too, though no needle of ``PREFILTER`` is in it: every
tracked Python file is a candidate, and it is parsed when its text holds the ends of such a spelling (``_may_spell``).
A spelling whose first piece holds fewer than three of the word's opening characters, or whose last piece holds fewer
than three of its closing ones (``"epic" + "s.m" + "d"``), does not make a file a candidate, nor one built from a name,
a ``.format`` or a ``%`` pattern; in a file that is a candidate already, such a spelling is read and named.

A Python file is read with ``ast``: its string constants, f-strings and path joins, never its comments or docstrings
(prose about the past, as ``test_no_station_assumes_local_recipes.py`` holds). Every other text file is read line by
line, comments included (a workflow's filter, a task's command or description, an ignore file, governance data, a
skill or persona file). It never reads a dated record: anything under an ``archive``, ``archive-*`` or ``retros``
folder, a file or folder named by its date (``2026-10-14.json``), a Dream, a memlog, a changelog, or the program store
itself (``pyforge.core.planning_store.store_root``), whose plans and initiatives are the record the move keeps. A file
is not a dated record for having ``retro`` in its name: a memory record or a skill reference named so is read.

It starts from a baseline of the files that held such a reference when it landed (``BASELINE_REL``), grouped by the lane
that owns each file. A file in the baseline may hold any number of references; a file outside it may hold none. An
entry whose file no longer holds one, or is no longer tracked, is a finding too, so the baseline only shrinks: each
lane's Stories remove their own entries (``--prune`` removes every such entry and never adds one). An entry's value is
its written reason, empty until one is given; Story 165.9 requires the baseline empty except entries with a reason.

Exit 0: no finding. Exit 1: a finding, each named ``path:line: what`` (a stale entry ``baseline: path: ...``).
Exit 2: it cannot judge (not a git work tree, or a baseline that does not parse or names a file twice).
"""

from __future__ import annotations

import argparse
import ast
import itertools
import re
import subprocess
import sys
import tomllib
from dataclasses import dataclass
from pathlib import Path, PurePosixPath

# The check also runs where pyforge-core is not installed (pyforge-ci, where its test runs it); the resolver uses only
# the standard library, so it is loaded from the tree.
_CORE_SRC = (
    Path(__file__).resolve().parent.parent
    / "src"
    / "shared"
    / "packages"
    / "pyforge-core"
    / "src"
)
if str(_CORE_SRC) not in sys.path:
    sys.path.insert(0, str(_CORE_SRC))

from pyforge.core import planning_store

DETECTOR = {"scope": "repo"}

ROOT = Path(__file__).resolve().parents[1]
BASELINE_REL = "scripts/v6_planning_path_baseline.toml"

#: The ``_bmad/`` paths removed from the tree (``git log --no-renames --diff-filter=D -- _bmad``): Story 164.2's
#: cleanup (the first twelve) and the Skill Forge applies of 2026-10-13 and 2026-12-06 (the ``_bmad/skf/`` files, the
#: last three the apply's flattening of ``references/sub/``). The guard's test holds that none of them is tracked, so a
#: path that comes back leaves this list. ``_bmad/render/.gitignore`` is not here: it is untracked, but setup writes it
#: into the ignored render folder and ``scripts/bmad_override_check.py`` requires it.
REMOVED_BMAD = (
    "_bmad/bmm",
    "_bmad/core",
    "_bmad/_config/manifest.yaml",
    "_bmad/_config/files-manifest.csv",
    "_bmad/_config/skill-manifest.csv",
    "_bmad/_config/bmad-help.csv",
    "_bmad/scripts/memlog.py",
    "_bmad/scripts/bmad_tea_playwright.py",
    "_bmad/custom/bmad-spec.toml",
    "_bmad/custom/bmad-prd.toml",
    "_bmad/custom/bmad-architecture.toml",
    "_bmad/custom/bmad-cis-design-thinking.toml",
    "_bmad/skf/skf-audit-skill/references/step-doc-drift.md",
    "_bmad/skf/skf-brief-skill/references/headless-source-authority-detection.md",
    "_bmad/skf/skf-campaign/manifest.yaml",
    "_bmad/skf/skf-create-skill/assets/tessl-dismissal-rules.md",
    "_bmad/skf/skf-create-skill/references/ecosystem-check.md",
    "_bmad/skf/skf-create-skill/references/sub/ccc-discover.md",
    "_bmad/skf/skf-create-skill/references/sub/fetch-docs.md",
    "_bmad/skf/skf-create-skill/references/sub/fetch-temporal.md",
    "_bmad/skf/skf-drop-skill/references/headless-contract.md",
    "_bmad/skf/skf-export-skill/references/multi-skill-mode.md",
    "_bmad/skf/skf-export-skill/references/package.md",
    "_bmad/skf/skf-quick-skill/references/registry-resolution.md",
    "_bmad/skf/skf-update-skill/references/manual-section-rules.md",
    "_bmad/skf/skf-update-skill/references/merge-conflict-rules.md",
    "_bmad/skf/skf-update-skill/references/remote-source-resolution.md",
    "_bmad/skf/skf-update-skill/references/validate.md",
    "_bmad/skf/skf-verify-stack/references/coverage-patterns.md",
)

_NOT_PATH = r"(?![\w.-])"
#: What each kind of reference looks like in text. Order is the order a line's findings are named in.
KINDS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("v6 store path", re.compile(r"planning-artifacts")),
    ("epics.md", re.compile(r"(?<![\w-])epics\.md" + _NOT_PATH)),
    ("sprint-status file", re.compile(r"sprint-status")),
    ("store SPEC.md", re.compile(r"spec-[\w.{}*-]+/SPEC\.md")),
    (
        "removed _bmad/ file",
        re.compile(
            r"_bmad/(?:"
            + "|".join(re.escape(p[len("_bmad/") :]) for p in REMOVED_BMAD)
            + r")"
            + _NOT_PATH
        ),
    ),
    (
        "skill path under a harness folder",
        re.compile(r"\.(?:claude|devin)/skills" + _NOT_PATH),
    ),
)

#: A file that holds none of these strings names no v6 planning path, unless it is Python that spells one by ``+``:
#: ``git grep`` finds the candidates among the ~30,000 tracked files, every tracked Python file is one too, and only
#: those are read (every kind above, and every part a join of a harness folder or a ``_bmad`` path is built from,
#: holds a needle).
PREFILTER = (
    "planning-artifacts",
    "epics.md",
    "sprint-status",
    "SPEC.md",
    "_bmad",
    ".claude",
    ".devin",
)

#: Python calls whose string arguments are joined as path parts.
_JOIN_CALLS = frozenset(
    {"Path", "PurePath", "PurePosixPath", "PosixPath", "join", "joinpath"}
)
_HARNESS = frozenset({".claude", ".devin"})


@dataclass(frozen=True)
class Finding:
    path: str
    line: int
    what: str

    def __str__(self) -> str:
        return f"{self.path}:{self.line}: {self.what}"


class CannotJudge(Exception):
    """The check cannot judge (exit 2)."""


_DATE = re.compile(
    r"\d{4}-\d{2}-\d{2}"
)  # a file or folder named by its date is a dated record


def _store_prefix(root: Path) -> str:
    return planning_store.store_root(root).relative_to(root).as_posix() + "/"


def is_dated(rel: str, store: str) -> bool:
    """True for a dated record the check never reads (``store``: the program store's path, ending in ``/``)."""
    parts = PurePosixPath(rel).parts
    name = parts[-1]
    if any(
        p == "archive" or p.startswith("archive-") or p == "retros" for p in parts[:-1]
    ):
        return True
    if rel.startswith(("docs/dreams/", store)) or any(_DATE.match(p) for p in parts):
        return True
    return name.endswith(".memlog.md") or name.upper().startswith("CHANGELOG")


def _kinds_in(text: str) -> list[str]:
    return [kind for kind, rx in KINDS if rx.search(text)]


def _parts(node: ast.AST) -> list[str]:
    """The path parts an expression builds, as text: a string constant as written, anything else a placeholder.

    ``a / b``, ``Path(a, b)``, ``os.path.join(a, b)`` and ``x.joinpath(a, b)`` (``x`` is a part too) give their parts
    in order, each flattened in turn (``Path(".claude") / "skills"``); ``a + b`` gives one part, the two sides run
    together."""
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return [node.value]
    if isinstance(node, ast.JoinedStr):
        return [_joined(node)]
    if isinstance(node, ast.BinOp):
        if isinstance(node.op, ast.Div):
            return [*_parts(node.left), *_parts(node.right)]
        if isinstance(node.op, ast.Add):
            return ["".join((_part(node.left), _part(node.right)))]
    if isinstance(node, ast.Call) and _call_name(node) in _JOIN_CALLS:
        receiver = (
            _parts(node.func.value)
            if isinstance(node.func, ast.Attribute) and node.func.attr == "joinpath"
            else []
        )
        return [*receiver, *(p for arg in node.args for p in _parts(arg))]
    return ["{}"]


def _part(node: ast.AST) -> str:
    """One path part, or the parts of a joined expression, as text."""
    return "/".join(_parts(node))


def _joined(node: ast.JoinedStr) -> str:
    return "".join(
        v.value if isinstance(v, ast.Constant) and isinstance(v.value, str) else "{}"
        for v in node.values
    )


def _call_name(node: ast.Call) -> str:
    func = node.func
    return (
        func.attr
        if isinstance(func, ast.Attribute)
        else func.id
        if isinstance(func, ast.Name)
        else ""
    )


def _joins(node: ast.AST) -> bool:
    """True for an expression that joins two or more path parts: ``a / b``, ``a + b``, ``Path(a, b)``,
    ``os.path.join(a, b)`` or ``x.joinpath(a)``. (``Path(a)`` alone joins nothing: its constant is judged where it
    stands.)"""
    if isinstance(node, ast.BinOp):
        return isinstance(node.op, (ast.Div, ast.Add))
    if isinstance(node, ast.Call):
        name = _call_name(node)
        return name == "joinpath" or (name in _JOIN_CALLS and len(node.args) > 1)
    return False


def _addends(node: ast.AST) -> list[ast.AST]:
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
        return [*_addends(node.left), *_addends(node.right)]
    return [node]


def _harness_pair(parts: list[str]) -> bool:
    return any(
        a.strip("/") in _HARNESS and b.strip("/") == "skills"
        for a, b in itertools.pairwise(parts)
    )


#: What a ``+`` of string constants can spell out whole, by a kind's text.
_SPELLED = ("planning-artifacts", "epics.md", "sprint-status")
#: The fewest characters of a spelled word that its first and its last piece each hold.
_MIN_PIECE = 3


def _may_spell(text: str) -> bool:
    """True when a Python file could spell one of ``_SPELLED`` by ``+``: a string ends with the first characters of
    the word and a string starts with the last ones, at least ``_MIN_PIECE`` each and no more than the word holds
    (``"epics" + ".md"``; the pieces between are for the parse to judge)."""
    for word in _SPELLED:
        if word[:_MIN_PIECE] not in text or word[-_MIN_PIECE:] not in text:
            continue  # the cheap miss: most files hold neither end
        size = len(word)
        first = next(
            (
                n
                for n in range(_MIN_PIECE, size)
                if word[:n] + '"' in text or word[:n] + "'" in text
            ),
            size,
        )
        last = next(
            (
                n
                for n in range(_MIN_PIECE, size)
                if '"' + word[-n:] in text or "'" + word[-n:] in text
            ),
            size,
        )
        if first + last <= size:
            return True
    return False


def _may_join(text: str) -> bool:
    """True when a Python file could build a reference from parts: it holds a harness folder and ``skills``,
    ``_bmad`` and a removed path's first part, ``spec-`` and ``SPEC.md``, or the ends of a spelled word."""
    if "skills" in text and (".claude" in text or ".devin" in text):
        return True
    if "_bmad" in text and any(f"{p.split('/')[1]}" in text for p in REMOVED_BMAD):
        return True
    if "spec-" in text and "SPEC.md" in text:
        return True  # a store SPEC.md joined from its folder and its name
    return _may_spell(text)


def python_findings(rel: str, text: str) -> list[Finding]:
    if not _kinds_in(text) and not _may_join(text):
        return []  # nothing a constant, an f-string or a join could name: the parse is the check's cost
    try:
        tree = ast.parse(text)
    except SyntaxError:
        return line_findings(rel, text)
    docstrings: set[int] = set()  # id() of each docstring constant
    in_fstring: set[int] = (
        set()
    )  # id() of each constant part of an f-string, judged with its f-string
    constants: list[ast.Constant] = []
    seen: set[tuple[int, str]] = set()

    def add(line: int, kinds: list[str]) -> None:
        seen.update((line, kind) for kind in kinds)

    for node in ast.walk(tree):  # one walk: a large tree costs most of the check's time
        if isinstance(
            node, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)
        ):
            first = node.body[0] if node.body else None
            if isinstance(first, ast.Expr) and isinstance(first.value, ast.Constant):
                docstrings.add(id(first.value))
        if isinstance(node, ast.Constant):
            if isinstance(node.value, str):
                constants.append(node)
        elif isinstance(node, ast.JoinedStr):
            in_fstring.update(id(v) for v in node.values)
            add(node.lineno, _kinds_in(_joined(node)))
        elif _joins(node):
            parts = _parts(node)
            kinds = _kinds_in("/".join(parts))
            if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
                # a reference one addend holds whole is judged where that addend stands, on its own line
                held = {k for a in _addends(node) for k in _kinds_in(_part(a))}
                kinds = [k for k in kinds if k not in held]
            if _harness_pair(parts):
                kinds.append("skill path under a harness folder")
            add(getattr(node, "lineno", 0), kinds)  # every join has a line
        elif (
            isinstance(node, (ast.List, ast.Tuple))
            and len(node.elts) > 1
            and _harness_pair([_part(e) for e in node.elts])
        ):
            add(node.lineno, ["skill path under a harness folder"])
    for const in constants:
        if id(const) not in docstrings and id(const) not in in_fstring:
            add(const.lineno, _kinds_in(str(const.value)))  # str constants only
    return [Finding(rel, line, kind) for line, kind in sorted(seen)]


def line_findings(rel: str, text: str) -> list[Finding]:
    found: list[Finding] = []
    for number, line in enumerate(text.splitlines(), start=1):
        found.extend(Finding(rel, number, kind) for kind in _kinds_in(line))
    return found


def file_findings(root: Path, rel: str) -> list[Finding]:
    path = root / rel
    if path.is_symlink() or not path.is_file():
        return []
    try:
        text = path.read_text(encoding="utf-8")
    except (UnicodeDecodeError, OSError):
        return []
    if rel.endswith(".py"):
        return python_findings(rel, text)
    return line_findings(rel, text)


def tracked(root: Path) -> list[str]:
    """Every tracked file that holds one of ``PREFILTER`` (``git grep``, binary files left out), and every tracked
    Python file (``python_findings`` parses only one whose text could spell a path)."""
    argv = ["git", "-C", str(root), "grep", "-l", "-z", "-I", "-F"]
    for needle in PREFILTER:
        argv += ["-e", needle]
    proc = subprocess.run(argv, capture_output=True, text=True, check=False)
    if proc.returncode not in (0, 1):
        raise CannotJudge(f"git grep failed in {root}: {proc.stderr.strip()}")
    listed = subprocess.run(
        ["git", "-C", str(root), "ls-files", "-z", "--", "*.py"],
        capture_output=True,
        text=True,
        check=False,
    )
    if listed.returncode != 0:
        raise CannotJudge(f"git ls-files failed in {root}: {listed.stderr.strip()}")
    return sorted(
        {p for p in [*proc.stdout.split("\0"), *listed.stdout.split("\0")] if p}
    )


def scan(root: Path) -> dict[str, list[Finding]]:
    """Every tracked file outside the dated records that names a v6 planning path, with its findings."""
    dated = _store_prefix(root)
    result: dict[str, list[Finding]] = {}
    for rel in tracked(root):
        if rel == BASELINE_REL or is_dated(rel, dated):
            continue
        found = file_findings(root, rel)
        if found:
            result[rel] = found
    return result


def read_baseline(path: Path) -> dict[str, dict[str, str]]:
    """``{lane: {file: reason}}``; a file named twice, or a value that is not text, cannot be judged."""
    if not path.is_file():
        return {}
    try:
        data = tomllib.loads(path.read_text(encoding="utf-8"))
    except (tomllib.TOMLDecodeError, UnicodeDecodeError) as exc:
        raise CannotJudge(f"{path}: does not parse: {exc}") from exc
    lanes = data.get("lane", {})
    if not isinstance(lanes, dict):
        raise CannotJudge(f"{path}: [lane] is not a table")
    seen: dict[str, str] = {}
    for lane, entries in lanes.items():
        if not isinstance(entries, dict) or not all(
            isinstance(v, str) for v in entries.values()
        ):
            raise CannotJudge(
                f"{path}: [lane.{lane}] must map each file to its reason (text, empty for none)"
            )
        for rel in entries:
            if rel in seen:
                raise CannotJudge(
                    f"{path}: {rel} is named in [lane.{seen[rel]}] and [lane.{lane}]"
                )
            seen[rel] = lane
    return lanes


def _toml_key(text: str) -> str:
    return '"' + text.replace("\\", "\\\\").replace('"', '\\"') + '"'


def render_baseline(lanes: dict[str, dict[str, str]], header: str) -> str:
    out = [header.rstrip("\n"), ""]
    for lane in sorted(lanes):
        out.append(f"[lane.{lane}]")
        out.extend(
            f"{_toml_key(rel)} = {_toml_key(reason)}"
            for rel, reason in sorted(lanes[lane].items())
        )
        out.append("")
    return "\n".join(out)


def _header(path: Path) -> str:
    if not path.is_file():
        return ""
    lines = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("[lane."):
            break
        lines.append(line)
    return "\n".join(lines).rstrip("\n") + "\n"


def judge(root: Path, baseline: Path) -> tuple[list[Finding], list[str]]:
    """(findings in files outside the baseline, stale baseline entries)."""
    lanes = read_baseline(baseline)
    allowed = {rel for entries in lanes.values() for rel in entries}
    found = scan(root)
    new = [f for rel, fs in sorted(found.items()) if rel not in allowed for f in fs]
    stale = sorted(rel for rel in allowed if rel not in found)
    return new, stale


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--root",
        type=Path,
        default=ROOT,
        help="the work tree to judge (default: this checkout)",
    )
    parser.add_argument(
        "--baseline", type=Path, help=f"the baseline (default: <root>/{BASELINE_REL})"
    )
    parser.add_argument(
        "--prune",
        action="store_true",
        help="remove each baseline entry whose file no longer names a v6 planning path; adds none",
    )
    args = parser.parse_args(argv)
    root = args.root.resolve()
    baseline = args.baseline or root / BASELINE_REL
    try:
        new, stale = judge(root, baseline)
        if args.prune and stale:
            lanes = read_baseline(baseline)
            kept = {
                lane: {r: why for r, why in entries.items() if r not in stale}
                for lane, entries in lanes.items()
            }
            baseline.write_text(
                render_baseline(
                    {k: v for k, v in kept.items() if v}, _header(baseline)
                ),
                encoding="utf-8",
            )
            print(
                f"pruned {len(stale)} baseline entr{'y' if len(stale) == 1 else 'ies'}: "
                + ", ".join(stale)
            )
            stale = []
    except CannotJudge as exc:
        print(f"v6-planning-path-check: cannot judge: {exc}", file=sys.stderr)
        return 2
    for finding in new:
        print(f"{finding}: a v6 planning reference in a file outside the baseline")
    for rel in stale:
        print(
            f"baseline: {rel}: no longer names a v6 planning path (or is untracked); remove its entry, "
            "the baseline only shrinks (--prune)"
        )
    if new or stale:
        print(
            f"v6-planning-path-check: {len(new)} reference(s) outside the baseline, {len(stale)} stale entr"
            f"{'y' if len(stale) == 1 else 'ies'}",
            file=sys.stderr,
        )
        return 1
    print("v6-planning-path-check: ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())
