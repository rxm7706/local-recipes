"""Doctor Story 83.1 (DOCTOR-CAP-104): no Doctor source reads a retired planning path, and each one
that still does is named.

The move to BMAD v7 retires the v6 planning store: ``epics.md``, the sprint ledger and its Tier-3 feed, a Spec's
``SPEC.md`` with its memlog and the story spec files (operator rulings 2026-12-06 (a), (e), (f) and (g)), with the
BMAD installer's ``_bmad/_config/`` manifest (CAP-104's list), and the four governance Spec folders fold into the
guild's initiative (rulings 2026-12-07 (ah) and (ai)). Every Doctor source reaches the store through
``sources/store.py`` instead. This guard reads every string constant of the package's ``src/`` and of the scripts this
Spec governs or Doctor's Stories built (``SCRIPTS``): each literal piece of an f-string counts, and a docstring, a bare
string statement and a comment do not, since they read nothing. A constant that holds one of ``RETIRED`` is an offender.

Doctor Story 83.12 widened the reading. A literal counts where it begins a name, so a check code that ends in one
(``hollow-sprint-status``) is no path. A glob piece that names a literal's head counts as that literal (``epics*.md``;
a bare ``*.md`` does not). A path spelled in parts counts as a whole where no part holds the literal alone: a ``+``
or ``/`` chain of string constants, ``os.path.join``, ``Path``/``PurePath`` and ``.joinpath`` (its receiver included).
A part held in a name is not read. The one exemption is by name, ``EXEMPT``: a constant naming ``archive-v6/``, or
joined into a path that does, points at the conversion's archive, never at the store.

Today's offenders are the baseline file beside this module, one row per file and retired literal with the number of
constants that hold it. The baseline only shrinks: a file holding a literal more often than its row counts (or with
no row) fails, naming the file and each line; a row whose file now holds its literal less often fails too, so the
Story that re-points a reader lowers or drops its rows in the same change; and the writer refuses to raise a row.
Stories 83.2 to 83.11 and 83.14 each removed their modules' rows. Story 83.12 counted once more the spelling its wider
reading first saw (``sources/board.py``'s ``epics*.md`` glob, the review of Story 83.1). Story 83.15 moved the flag
inventory's capability join to the ticket tree and removed its six rows (``scripts/flag_inventory.py``,
``board._canonical_epics`` and ``capability_effect``'s v6 planning root). The rows left are the Tier-3 sprint feed
rows of ``sources/factory.py`` and ``scripts/bmad_drift_check.py``, while marshal still writes the feed (ruling (ae));
their owner is marshal Story 139.24.

The guard runs as a test in Doctor's live-tree half (``pixi run -e pyforge-doctor pyforge-doctor-live-test``; the
whole module carries ``live_tree``, since ``SCRIPTS`` names files outside the package and steward's trigger map
places a module's reads by its ``pytestmark``) and as a command, from the repository root:

    pixi run --frozen -e pyforge-doctor python \\
        src/shared/packages/pyforge-doctor/tests/meta/test_no_source_reads_a_retired_planning_path.py --root .

which exits 0 when the tree matches the baseline and 1 with one line per finding; ``--write-baseline`` writes the
baseline from the tree (the first stamp, then only to lower rows).
"""

from __future__ import annotations

import argparse
import ast
import fnmatch
import json
import re
import sys
from collections.abc import Mapping, Sequence
from pathlib import Path

import pytest

pytestmark = pytest.mark.live_tree

#: The literals of the v6 planning layout a Doctor source may not spell (``DOCTOR-CAP-104``'s list,
#: and the governance Spec folders Story 83.3's Then holds this guard to). The Tier-3 folder's name is among them
#: although Tier 3 stays: a source takes that folder from ``sources/store.py`` and spells no part of it.
RETIRED: tuple[str, ...] = (
    "epics.md",
    "sprint-status",
    "SPEC.md",
    "planning-artifacts",
    "implementation-artifacts",
    "specs/spec-",
    "_bmad/_config/",
    "_bmad/scripts/memlog.py",
    "docs/governance/spec-",
)

#: The scripts this Spec governs or Doctor's Stories built, beside the package's ``src/``: the ``scripts/`` entries
#: of the Spec's ``surface:``, the scripts its contract's "Scripts outside the package" table gives Doctor's chain,
#: and the ``scripts/spec_surface_allowlist.txt`` entries whose reason names a Doctor Story. Two of them are also
#: written by marshal Stories (``scripts/bmad_drift_check.py``, 139.15; ``scripts/fleet_picture.py``, 139.18).
SCRIPTS: tuple[str, ...] = (
    "scripts/_docs_gen_common.py",
    "scripts/apply_verification_verdicts.py",
    "scripts/bmad_drift_check.py",
    "scripts/chain_currency_sweep_check.py",
    "scripts/chain_sprawl_baseline.py",
    "scripts/coverage_gate.py",
    "scripts/coverage_gates_ci.py",
    "scripts/deferred_work_baseline.py",
    "scripts/deferred_work_check.py",
    "scripts/deferred_work_intake.py",
    "scripts/deferred_work_promote.py",
    "scripts/detectors.py",
    "scripts/docs_bmad_estate.py",
    "scripts/docs_detectors.py",
    "scripts/docs_environments.py",
    "scripts/docs_github_workflows.py",
    "scripts/docs_map_render.py",
    "scripts/docs_pixi_tasks.py",
    "scripts/docs_skills_catalog.py",
    "scripts/docs_station_cli.py",
    "scripts/docs_station_verify.py",
    "scripts/flag_gate_check.py",
    "scripts/flag_inventory.py",
    "scripts/flag_rule.py",
    "scripts/flag_rule_baseline.py",
    "scripts/fleet_picture.py",
    "scripts/fr_baseline.py",
    "scripts/run_station_coverage_gate.py",
    "scripts/spec_surface_check.py",
)

#: The one name a constant may hold beside a retired literal (doctor Story 83.12): the conversion's archive, where a
#: carried v6 file now sits. A constant that names it points at a record, never at the store, so it is no offender.
EXEMPT: tuple[str, ...] = ("archive-v6/",)

#: A retired literal counts only where it begins a name: a word character or a hyphen before it makes it part of
#: another name, such as the check code ``hollow-sprint-status`` (doctor Story 83.12).
_GLUED = re.compile(r"[A-Za-z0-9_-]")
#: The characters that make a constant a glob pattern (``pa.glob("epics*.md")``).
_GLOB = re.compile(r"[*?\[]")
#: The calls that join their string arguments into one path, as ``/`` does.
_JOIN_CALLS = frozenset({"joinpath", "join", "Path", "PurePath", "PurePosixPath"})

_PACKAGE_DIR = Path(__file__).resolve().parents[2]
REPO_ROOT = _PACKAGE_DIR.parents[3]
#: The package's source tree, relative to a checkout root.
PACKAGE_SRC = (_PACKAGE_DIR / "src" / "pyforge" / "doctor").relative_to(REPO_ROOT)
BASELINE = Path(__file__).with_name("retired_planning_path_baseline.json")
_FINDING = "retired-planning-path"

Key = tuple[str, str]


def literals_in(value: str) -> set[str]:
    """The retired literals ``value`` holds (doctor Story 83.12): written out where each begins a name, or matched
    by a glob piece of ``value`` that names the literal's own head (``epics*.md``; never a bare ``*.md``); none when
    ``value`` names an exempt archive."""
    if any(name in value for name in EXEMPT):
        return set()
    held = {
        literal
        for literal in RETIRED
        if any(at == 0 or not _GLUED.match(value[at - 1]) for at in _starts(value, literal))
    }
    if _GLOB.search(value):
        pieces = [piece for piece in value.split("/") if _GLOB.search(piece)]
        held |= {
            literal
            for literal in RETIRED
            if "/" not in literal
            and any(
                _head(piece) and literal.startswith(_head(piece)) and fnmatch.fnmatchcase(literal, piece)
                for piece in pieces
            )
        }
    return held


def _head(piece: str) -> str:
    """The text of a glob piece before its first wildcard, when it is three characters or more."""
    head = _GLOB.split(piece, maxsplit=1)[0]
    return head if len(head) >= 3 else ""


def _starts(value: str, literal: str) -> list[int]:
    starts, at = [], value.find(literal)
    while at != -1:
        starts.append(at)
        at = value.find(literal, at + 1)
    return starts


def _string(node: ast.AST) -> str | None:
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return node.value
    return None


def _operands(node: ast.BinOp, op: type[ast.operator]) -> list[ast.AST]:
    """The operands of a chain of one operator, left to right (``a / b / c`` is three)."""
    out: list[ast.AST] = []
    for side in (node.left, node.right):
        if isinstance(side, ast.BinOp) and isinstance(side.op, op):
            out += _operands(side, op)
        else:
            out.append(side)
    return out


def _call_name(node: ast.Call) -> str:
    func = node.func
    return func.attr if isinstance(func, ast.Attribute) else func.id if isinstance(func, ast.Name) else ""


def _join_parts(node: ast.Call) -> list[ast.AST]:
    """The parts a join call joins: its arguments, after the receiver of a ``.joinpath`` (itself a join call's
    parts when it is one, as in ``Path("docs").joinpath("x")``)."""
    parts: list[ast.AST] = []
    if _call_name(node) == "joinpath" and isinstance(node.func, ast.Attribute):
        receiver = node.func.value
        is_join = isinstance(receiver, ast.Call) and _call_name(receiver) in _JOIN_CALLS
        parts += _join_parts(receiver) if is_join else [receiver]
    return parts + list(node.args)


def _split_spellings(tree: ast.AST) -> list[tuple[int, list[ast.Constant], str]]:
    """Each path or string a chain of string constants spells (doctor Story 83.12): ``"planning-" + "artifacts"``,
    ``root / "_bmad" / "_config"``, ``Path("specs", "spec-x")``, ``os.path.join(...)`` and ``.joinpath(...)``, as
    ``(line, the constants it joins, the joined text)``. A part that is not a string constant breaks the text there."""
    spelled: list[tuple[int, list[ast.Constant], str]] = []
    outer: set[int] = set()
    for node in ast.walk(tree):
        parts: list[ast.AST] | None = None
        glue = ""
        if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Add, ast.Div)) and id(node) not in outer:
            parts = _operands(node, type(node.op))
            glue = "/" if isinstance(node.op, ast.Div) else ""
            outer.update(id(each) for each in ast.walk(node) if isinstance(each, ast.BinOp))
        elif isinstance(node, ast.Call) and _call_name(node) in _JOIN_CALLS:
            parts = _join_parts(node)
            glue = "/"
        if not parts:
            continue
        constants = [part for part in parts if isinstance(part, ast.Constant) and isinstance(part.value, str)]
        if len(constants) < 2:
            continue
        text = glue.join(value if (value := _string(part)) is not None else "\0" for part in parts)
        spelled.append((node.lineno, constants, text + glue))
    return spelled


def constant_hits(text: str) -> list[tuple[int, str]]:
    """``(line, literal)`` for each retired literal each string constant of ``text`` holds, a docstring and a bare
    string statement excepted, and for each one a chain of constants spells that none of its constants holds alone
    (doctor Story 83.12). Raises ``SyntaxError`` on a file that does not parse."""
    tree = ast.parse(text)
    statements = {
        id(node.value)
        for node in ast.walk(tree)
        if isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant) and isinstance(node.value.value, str)
    }
    spelled = _split_spellings(tree)
    # A constant joined into a path that names an exempt archive is that path's part, exempt with it.
    archived = {
        id(node) for _line, constants, joined in spelled if any(n in joined for n in EXEMPT) for node in constants
    }
    hits: list[tuple[int, str]] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, str) and id(node) not in statements:
            if id(node) not in archived:
                hits.extend((node.lineno, literal) for literal in literals_in(node.value))
    for line, constants, joined in spelled:
        alone = set().union(*(literals_in(node.value) for node in constants))
        hits.extend((line, literal) for literal in literals_in(joined) - alone)
    return sorted(hits)


def scan(files: Mapping[str, Path]) -> tuple[dict[Key, list[int]], list[str]]:
    """The offenders among ``files`` (a path relative to the root, mapped to the file): each ``(path, literal)`` with
    the lines of the constants that hold it; and a finding for each file that does not parse."""
    found: dict[Key, list[int]] = {}
    unreadable: list[str] = []
    for rel, path in sorted(files.items()):
        try:
            hits = constant_hits(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError, SyntaxError) as exc:
            unreadable.append(f"{_FINDING}-unreadable: {rel}: {exc}")
            continue
        for line, literal in hits:
            found.setdefault((rel, literal), []).append(line)
    return found, unreadable


def scope(root: Path) -> dict[str, Path]:
    """The files this guard reads under ``root``: every ``*.py`` of the package's source tree, and each of
    ``SCRIPTS`` that exists there."""
    files = {path.relative_to(root).as_posix(): path for path in sorted((root / PACKAGE_SRC).rglob("*.py"))}
    files.update({rel: root / rel for rel in SCRIPTS if (root / rel).is_file()})
    return files


def load_baseline(path: Path) -> dict[Key, int]:
    """The baseline's rows, ``(path, literal) -> count``; an absent file is an empty baseline."""
    if not path.is_file():
        return {}
    data = json.loads(path.read_text(encoding="utf-8"))
    return {(row["path"], row["literal"]): int(row["count"]) for row in data["offenders"]}


def judge(found: Mapping[Key, Sequence[int]], baseline: Mapping[Key, int]) -> list[str]:
    """One line per finding: a file holding a literal more often than its row counts, named with each line; and a
    row whose file holds its literal less often than the row counts."""
    out: list[str] = []
    for (rel, literal), lines in sorted(found.items()):
        allowed = baseline.get((rel, literal), 0)
        if len(lines) > allowed:
            where = ", ".join(f"{rel}:{line}" for line in lines)
            out.append(
                f"{_FINDING}: {where}: {len(lines)} string constant(s) hold {literal!r}, the baseline allows "
                f"{allowed}; reach the store through sources/store.py"
            )
    for (rel, literal), allowed in sorted(baseline.items()):
        held = len(found.get((rel, literal), ()))
        if held < allowed:
            state = "no longer holds its literal" if held == 0 else f"holds it {held} time(s)"
            out.append(
                f"{_FINDING}-stale: {rel}: the baseline row counts {allowed} constant(s) holding {literal!r}, and the "
                f"file {state}; lower the row (the baseline only shrinks)"
            )
    return out


def baseline_document(found: Mapping[Key, Sequence[int]]) -> str:
    rows = [{"path": rel, "literal": literal, "count": len(lines)} for (rel, literal), lines in sorted(found.items())]
    document = {
        "about": (
            "Doctor Story 83.1 (DOCTOR-CAP-104): the string constants of Doctor's code that still hold a retired "
            "planning path, per file and literal. Only shrinks. The rows left are the Tier-3 sprint-feed rows "
            "(scripts/bmad_drift_check.py and sources/factory.py); their owner is marshal Story 139.24, and they go "
            "when it stops marshal writing the sprint feed (ruling (ae)). Doctor Story 83.15 removed the flag "
            "inventory's capability join rows. Written by test_no_source_reads_a_retired_planning_path.py "
            "--write-baseline."
        ),
        "offenders": rows,
    }
    return json.dumps(document, indent=2) + "\n"


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Doctor's guard on retired planning paths (Story 83.1).")
    parser.add_argument("--root", type=Path, required=True, help="the checkout root to read")
    parser.add_argument("--baseline", type=Path, default=BASELINE, help="the baseline file")
    parser.add_argument("--write-baseline", action="store_true", help="write the baseline from the tree")
    args = parser.parse_args(argv)
    found, unreadable = scan(scope(args.root))
    for line in unreadable:
        print(line)
    if unreadable:
        return 1
    baseline = load_baseline(args.baseline)
    if args.write_baseline:
        raised = [key for key, lines in found.items() if baseline and len(lines) > baseline.get(key, 0)]
        if raised:
            for rel, literal in sorted(raised):
                print(f"{_FINDING}: refused: {rel} holds {literal!r} more often than its row counts")
            return 1
        args.baseline.write_text(baseline_document(found), encoding="utf-8")
        print(f"wrote {len(found)} row(s), {sum(len(lines) for lines in found.values())} constant(s)")
        return 0
    findings = judge(found, baseline)
    for line in findings:
        print(line)
    return 1 if findings else 0


# -- the live tree ---------------------------------------------------------------------------------------------------


def _live_files() -> dict[str, Path]:
    files = {
        path.relative_to(REPO_ROOT).as_posix(): path for path in sorted(_PACKAGE_DIR.joinpath("src").rglob("*.py"))
    }
    files.update({rel: REPO_ROOT / rel for rel in SCRIPTS})
    return files


def test_doctors_code_reads_no_retired_planning_path_outside_the_baseline() -> None:
    found, unreadable = scan(_live_files())
    findings = [*unreadable, *judge(found, load_baseline(BASELINE))]
    assert not findings, "\n".join(findings)


def test_every_script_the_guard_reads_exists() -> None:
    missing = [rel for rel in SCRIPTS if not (REPO_ROOT / rel).is_file()]
    assert not missing, f"SCRIPTS names a script that is gone; remove it: {missing}"


# -- planted trees ---------------------------------------------------------------------------------------------------


def _plant(root: Path, name: str, text: str) -> Path:
    path = root / PACKAGE_SRC / "sources" / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def _baseline(tmp_path: Path, rows: Sequence[tuple[str, str, int]] = ()) -> Path:
    path = tmp_path / "baseline.json"
    offenders = [{"path": rel, "literal": literal, "count": count} for rel, literal, count in rows]
    path.write_text(json.dumps({"about": "planted", "offenders": offenders}), encoding="utf-8")
    return path


def _run(root: Path, baseline: Path, capsys: pytest.CaptureFixture[str], *extra: str) -> tuple[int, str]:
    code = main(["--root", str(root), "--baseline", str(baseline), *extra])
    return code, capsys.readouterr().out


def test_a_planted_constant_fails_naming_file_and_line(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    root = tmp_path / "root"
    _plant(root, "planted.py", '"""A planted reader."""\n\nEPICS = "planning-artifacts/epics.md"\n')
    code, out = _run(root, _baseline(tmp_path), capsys)
    rel = f"{PACKAGE_SRC.as_posix()}/sources/planted.py"
    assert code == 1
    assert f"retired-planning-path: {rel}:3: 1 string constant(s) hold 'epics.md'" in out
    assert f"retired-planning-path: {rel}:3: 1 string constant(s) hold 'planning-artifacts'" in out


def test_the_same_text_in_a_docstring_or_a_comment_passes(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    root = tmp_path / "root"
    _plant(
        root,
        "documented.py",
        '"""Reads planning-artifacts/epics.md no more."""\n\n'
        "# planning-artifacts/epics.md was read here\n"
        "def f() -> None:\n"
        '    """planning-artifacts/epics.md, in a docstring."""\n',
    )
    assert _run(root, _baseline(tmp_path), capsys) == (0, "")


def test_an_f_string_piece_is_a_constant(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    root = tmp_path / "root"
    _plant(root, "joined.py", 'def path(p: str) -> str:\n    return f"{p}/specs/spec-x/SPEC.md"\n')
    code, out = _run(root, _baseline(tmp_path), capsys)
    assert code == 1
    assert "joined.py:2: 1 string constant(s) hold 'SPEC.md'" in out
    assert "joined.py:2: 1 string constant(s) hold 'specs/spec-'" in out


def test_a_row_whose_file_no_longer_holds_its_literal_fails(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    root = tmp_path / "root"
    _plant(root, "moved.py", 'TICKETS = "tickets.toml"\n')
    rel = f"{PACKAGE_SRC.as_posix()}/sources/moved.py"
    code, out = _run(root, _baseline(tmp_path, [(rel, "sprint-status", 1)]), capsys)
    assert code == 1
    assert (
        f"retired-planning-path-stale: {rel}: the baseline row counts 1 constant(s) holding 'sprint-status', and "
        "the file no longer holds its literal" in out
    )


def test_a_row_that_counts_more_than_its_file_holds_fails(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    """Doctor Story 83.2 (from the review of Story 83.1): a row that says 2 where the file holds the literal once is
    stale too, not only a row whose file no longer holds it; the baseline only shrinks."""
    root = tmp_path / "root"
    _plant(root, "shrunk.py", 'LEDGER = "sprint-status-ledger.yaml"\n')
    rel = f"{PACKAGE_SRC.as_posix()}/sources/shrunk.py"
    code, out = _run(root, _baseline(tmp_path, [(rel, "sprint-status", 2)]), capsys)
    assert code == 1
    assert (
        f"retired-planning-path-stale: {rel}: the baseline row counts 2 constant(s) holding 'sprint-status', and "
        "the file holds it 1 time(s)" in out
    )


def test_a_baselined_offender_passes_and_one_more_fails(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    root = tmp_path / "root"
    rel = f"{PACKAGE_SRC.as_posix()}/sources/old.py"
    _plant(root, "old.py", 'LEDGER = "sprint-status-ledger.yaml"\n')
    baseline = _baseline(tmp_path, [(rel, "sprint-status", 1)])
    assert _run(root, baseline, capsys) == (0, "")
    _plant(root, "old.py", 'LEDGER = "sprint-status-ledger.yaml"\nFEED = "sprint-status.yaml"\n')
    code, out = _run(root, baseline, capsys)
    assert code == 1
    assert (
        f"retired-planning-path: {rel}:1, {rel}:2: 2 string constant(s) hold 'sprint-status', the baseline allows 1"
        in out
    )


def test_the_writer_refuses_to_raise_a_row(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    root = tmp_path / "root"
    rel = f"{PACKAGE_SRC.as_posix()}/sources/old.py"
    _plant(root, "old.py", 'A = "SPEC.md"\nB = "SPEC.md"\n')
    baseline = _baseline(tmp_path, [(rel, "SPEC.md", 1)])
    code, out = _run(root, baseline, capsys, "--write-baseline")
    assert code == 1
    assert f"refused: {rel} holds 'SPEC.md' more often than its row counts" in out
    assert load_baseline(baseline) == {(rel, "SPEC.md"): 1}


def test_the_writer_lowers_a_row_and_writes_the_first_stamp(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    root = tmp_path / "root"
    rel = f"{PACKAGE_SRC.as_posix()}/sources/old.py"
    _plant(root, "old.py", 'A = "SPEC.md"\n')
    baseline = _baseline(tmp_path, [(rel, "SPEC.md", 2)])
    assert _run(root, baseline, capsys, "--write-baseline")[0] == 0
    assert load_baseline(baseline) == {(rel, "SPEC.md"): 1}
    first = tmp_path / "first.json"
    assert _run(root, first, capsys, "--write-baseline")[0] == 0
    assert load_baseline(first) == {(rel, "SPEC.md"): 1}


# -- the readings of doctor Story 83.12 -------------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("text", "literal"),
    [
        ('def f(pa):\n    return sorted(pa.glob("epics*.md"))\n', "epics.md"),
        ('def f(root):\n    return root.glob("planning-*/x.md")\n', "planning-artifacts"),
        ('FOLDER = "planning-" + "artifacts"\n', "planning-artifacts"),
        ('def f(root):\n    return root / "_bmad" / "_config" / "manifest.yaml"\n', "_bmad/_config/"),
        ('import os\n\nP = os.path.join("specs", "spec-x")\n', "specs/spec-"),
        ('from pathlib import Path\n\nP = Path("docs/governance").joinpath("spec-x")\n', "docs/governance/spec-"),
    ],
    ids=["glob", "glob-folder", "plus", "slash", "os-path-join", "joinpath"],
)
def test_a_glob_or_split_spelling_fails_naming_file_and_line(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], text: str, literal: str
) -> None:
    root = tmp_path / "root"
    _plant(root, "spelled.py", text)
    code, out = _run(root, _baseline(tmp_path), capsys)
    rel = f"{PACKAGE_SRC.as_posix()}/sources/spelled.py"
    line = len(text.rstrip("\n").splitlines())
    assert code == 1
    assert f"retired-planning-path: {rel}:{line}: 1 string constant(s) hold {literal!r}" in out


@pytest.mark.parametrize(
    "text",
    [
        'CHECK = "hollow-sprint-status"\n',
        'ARCHIVED = "archive-v6/specs/spec-x/SPEC.md"\n',
        'def f(root):\n    return root.glob("*.md")\n',
        'def f(root):\n    return root / "archive-v6" / "epics.md"\n',
    ],
    ids=["check-code", "archive", "bare-glob", "archive-join"],
)
def test_a_check_code_an_archived_path_and_a_bare_glob_pass(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], text: str
) -> None:
    root = tmp_path / "root"
    _plant(root, "kept.py", text)
    assert _run(root, _baseline(tmp_path), capsys) == (0, "")


def test_a_split_spelling_is_not_counted_twice(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    root = tmp_path / "root"
    _plant(root, "joined.py", 'def f(root):\n    return root / "planning-artifacts" / "epics.md"\n')
    code, out = _run(root, _baseline(tmp_path), capsys)
    assert code == 1
    assert "joined.py:2: 1 string constant(s) hold 'epics.md'" in out
    assert "joined.py:2: 1 string constant(s) hold 'planning-artifacts'" in out


def test_a_scope_script_is_read(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    root = tmp_path / "root"
    script = root / SCRIPTS[0]
    script.parent.mkdir(parents=True)
    script.write_text('LEDGER = "implementation-artifacts/deferred-work.md"\n', encoding="utf-8")
    code, out = _run(root, _baseline(tmp_path), capsys)
    assert code == 1
    assert f"retired-planning-path: {SCRIPTS[0]}:1: 1 string constant(s) hold 'implementation-artifacts'" in out


if __name__ == "__main__":
    sys.exit(main())
