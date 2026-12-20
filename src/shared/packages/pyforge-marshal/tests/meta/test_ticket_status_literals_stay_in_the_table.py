"""Meta test -- no marshal module but the status table compares a ticket-status literal (marshal Story 139.11,
MARSHL-CAP-312).

``core/ticket_status.py`` holds the one table that maps each ticket status to what marshal does with it; a reader
asks the table (``row``, ``evaluate``, ``tally``, the named spellings) and keeps no set or comparison of its own. An AST
scan of the installed package counts, in every other module, each string literal that spells a status the table maps
(its ten rows and its v6 spellings) where it is compared (an operand of ``==``, ``!=``, ``in``, ``not in``, ``is`` or
``is not``, alone or inside a tuple, list or set display or a ``frozenset``/``set``/``tuple``/``list`` call), kept for a
comparison (an element of such a display, or a key of a dict display, assigned to a name), named as a constant (a bare
literal assigned to a name) or matched (a ``case`` value).

The spellings ``done``, ``blocked`` and ``backlog`` are also words of other vocabularies (bmad-loop's task phases, the
dispatch journal's verdicts, the v6 ledger), which a scan cannot tell apart; those modules are pinned. ``PINS`` holds
each module that still compares a literal when this test was written, with its count and the Story or the vocabulary
that keeps it. The list only shrinks: a module not in it reds, a count above its pin reds, and a count below its pin, or
a pinned module that is gone, reds until the pin is lowered or removed. The scanner is proved on planted modules first,
so a hollow scan cannot pass.
"""

from __future__ import annotations

import ast
from pathlib import Path

import pyforge.marshal
from pyforge.marshal.core import ticket_status

_PACKAGE_FILE = pyforge.marshal.__file__
assert _PACKAGE_FILE is not None
PACKAGE_DIR = Path(_PACKAGE_FILE).resolve().parent
TABLE_MODULE = PACKAGE_DIR / "core" / "ticket_status.py"
VOCABULARY = frozenset(ticket_status.TABLE) | frozenset(ticket_status.V6_SPELLINGS)
_CONTAINER_CALLS = frozenset({"frozenset", "set", "tuple", "list"})

#: module (relative to the package) -> the literals it may still hold; lower a pin when its module drops one. Measured
#: when Story 139.11 was built (on `e85059205a` plus that Story); each comment names what the literals are and, where
#: they are ticket or ledger statuses, the Story whose Surface moves them.
PINS: dict[str, int] = {
    # Another vocabulary: bmad-loop's stage and task-phase names (`review`, `done`), the challenge and tier stages.
    "adapters/harness_bmadloop.py": 1,
    "cli/benchmark.py": 2,
    "cli/challenge.py": 1,
    "cli/retire.py": 1,
    "core/policy.py": 1,
    "core/tier_routing.py": 2,
    "core/token_economy_benchmark.py": 2,
    "data/bmad_loop_plugins/marshal-recall/marshal_recall_plugin.py": 1,
    "supervisor/durability.py": 1,
    # Another vocabulary: a step's, a report's, a kit item's or a publish's own state (`done`, `blocked`, `planned`).
    "cli/init.py": 5,  # `:286` is the v6 ledger's (the loop homes' preflight; Stories 139.7 and 139.17)
    "cli/refresh.py": 1,
    "core/publish.py": 1,
    "core/refresh.py": 2,
    "seed/verbs/kit.py": 1,
    # Another vocabulary: the dispatch journal's completion verdict (`blocked`).
    "core/dispatch_completion.py": 1,
    # Story 139.18 moved the views' v6 ledger reads onto the table (`cli/status.py` is out; `cli/watch.py` keeps
    # bmad-loop's task phases, `_DONE_PHASES`, another vocabulary). `core/status.py` holds bmad-loop's phases
    # and the completion verdict, another vocabulary (marshal Story 139.25 retired the feed refresh's phase order).
    "cli/watch.py": 1,
    "core/status.py": 5,
    # The feed and the dispatch's reads of a plan's or spec's status, outside this Story's Surface: the lanes of
    # Stories 139.2, 139.4 and 139.5 hold these files (`cli/dispatch.py:3707` is a plan's `done`, `:2886` and `:3821`
    # its `blocked`; `core/dispatch_fleet.py:1063` the statuses `--stories` may not start; `core/spec_deps.py` the
    # ledger's `done`); the supervisor's two `blocked` reads are Story 139.2's second deferral. Marshal Story 139.26
    # lowered `core/dispatch_fleet.py` from 10 to 8: `NON_IMPLEMENT_STATUSES` went with the drain's v6 fallback.
    "cli/dispatch.py": 3,
    "cli/drain_plan.py": 1,
    "core/dispatch_fleet.py": 8,
    "core/spec_deps.py": 1,
    "dispatch_supervisor/__main__.py": 2,
}


def _literals(node: ast.AST | None) -> list[ast.Constant]:
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return [node]
    if isinstance(node, (ast.Tuple, ast.List, ast.Set)):
        return [found for element in node.elts for found in _literals(element)]
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in _CONTAINER_CALLS:
        return [found for argument in node.args for found in _literals(argument)]
    return []


def status_literals(source: str) -> list[tuple[int, str]]:
    """``(line, literal)`` for every status literal ``source`` compares, keeps for a comparison, names or matches."""
    found: list[ast.Constant] = []
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Compare):
            for operand in (node.left, *node.comparators):
                found += _literals(operand)
        elif isinstance(node, (ast.Assign, ast.AnnAssign)) and node.value is not None:
            value = node.value
            if isinstance(value, ast.Dict):
                found += [literal for key in value.keys if key is not None for literal in _literals(key)]
            else:
                found += _literals(value)
        elif isinstance(node, ast.MatchValue):
            found += _literals(node.value)
    unique = {(literal.lineno, literal.col_offset): literal for literal in found if literal.value in VOCABULARY}
    return sorted((literal.lineno, literal.value) for literal in unique.values())


def literal_counts(package_dir: Path, table_module: Path) -> dict[str, list[tuple[int, str]]]:
    counts: dict[str, list[tuple[int, str]]] = {}
    for path in sorted(package_dir.rglob("*.py")):
        if path.resolve() == table_module.resolve():
            continue
        literals = status_literals(path.read_text(encoding="utf-8"))
        if literals:
            counts[path.relative_to(package_dir).as_posix()] = literals
    return counts


def pin_violations(counts: dict[str, list[tuple[int, str]]], pins: dict[str, int]) -> list[str]:
    """One line per module whose count differs from its pin, naming the module and each literal it holds."""
    out: list[str] = []
    for module in sorted(set(counts) | set(pins)):
        literals = counts.get(module, [])
        held = ", ".join(f"{line}:{value}" for line, value in literals)
        pin = pins.get(module)
        if pin is None:
            out.append(
                f"{module} compares a ticket-status literal outside the table ({held}); ask core/ticket_status.py"
            )
        elif len(literals) > pin:
            out.append(f"{module} holds {len(literals)} ticket-status literals, above its pin {pin} ({held})")
        elif len(literals) < pin:
            out.append(f"{module} holds {len(literals)} ticket-status literals, below its pin {pin}: lower the pin")
    return out


def test_the_scanner_finds_every_form(tmp_path: Path) -> None:
    planted = {
        "a.py": 'def f(s):\n    return s == "built"\n',
        "b.py": 'def f(s):\n    return s in ("done", "other")\n',
        "c.py": '_FINAL = frozenset({"blocked", "dropped"})\n',
        "d.py": '_RANK = {"in-review": 1, "x": 2}\n',
        "e.py": 'LANDED = "done"\n',
        "f.py": 'def f(s):\n    match s:\n        case "superseded":\n            return 1\n',
        "g.py": 'def f(s):\n    return s not in ["backlog"]\n',
        "h.py": '"""The status done and built are words in a docstring."""\nCALL = print("built")\n',
    }
    for name, source in planted.items():
        (tmp_path / name).write_text(source, encoding="utf-8")
    table = tmp_path / "table.py"
    table.write_text('DONE = "done"\n', encoding="utf-8")
    counts = literal_counts(tmp_path, table)
    assert counts == {
        "a.py": [(2, "built")],
        "b.py": [(2, "done")],
        "c.py": [(1, "blocked"), (1, "dropped")],
        "d.py": [(1, "in-review")],
        "e.py": [(1, "done")],
        "f.py": [(3, "superseded")],
        "g.py": [(2, "backlog")],
    }


def test_a_planted_second_module_is_named(tmp_path: Path) -> None:
    (tmp_path / "planted.py").write_text('def awaiting(s):\n    return s == "built"\n', encoding="utf-8")
    table = tmp_path / "table.py"
    table.write_text('BUILT = "built"\n', encoding="utf-8")
    [violation] = pin_violations(literal_counts(tmp_path, table), {})
    assert violation.startswith("planted.py compares a ticket-status literal outside the table (2:built)")


def test_the_pin_list_only_shrinks() -> None:
    counts = {"held.py": [(3, "done"), (9, "built")], "dropped_one.py": [(1, "done")]}
    pins = {"held.py": 1, "dropped_one.py": 2, "gone.py": 1}
    assert pin_violations(counts, pins) == [
        "dropped_one.py holds 1 ticket-status literals, below its pin 2: lower the pin",
        "gone.py holds 0 ticket-status literals, below its pin 1: lower the pin",
        "held.py holds 2 ticket-status literals, above its pin 1 (3:done, 9:built)",
    ]


def test_the_table_spells_every_status_it_maps() -> None:
    literals = {value for _line, value in status_literals(TABLE_MODULE.read_text(encoding="utf-8"))}
    assert literals == set(VOCABULARY)


def test_no_module_but_the_table_compares_a_status_literal_beyond_its_pin() -> None:
    violations = pin_violations(literal_counts(PACKAGE_DIR, TABLE_MODULE), PINS)
    assert violations == [], "\n".join(violations)
