"""Doctor Story 89.1 (GLDCHR-CAP-3): a hand-typed copy of a list ``docs/governance/guild-roster.json`` fixes is a finding.

The scan reads every tracked ``*.py`` file, tests included, for a literal that holds exactly the names of one roster
list, in any order, each name bare or as ``pyforge-<name>``: a tuple, a list, a set (so ``frozenset({...})`` too), the
keys of a dict, or one string whose words are the names (``"a b c"``, ``"a,b,c"``, ``"a|b|c"``). The lists are the
roster's own top-level lists of two or more strings, so a list added there is scanned for with no edit here.

``KEPT`` names the copies that stay, by file and list. The two are compared both ways, which is what holds a kept copy
to the roster: a copy that gains, loses or renames a name no longer holds the list's names, so its row fails, and so do
the rows of a list whose names the roster changes.

A string's words are its runs of letters, digits, ``_`` and ``-``. A pattern is therefore read when the names are all
of its runs, as in ``(a|b|c)/`` or ``^(?:a|b|c)$``, and is not read when it holds one more: an escape (``\\d``,
``\\b``, ``\\s``), a group name, a flag letter, a word such as ``pyforge-``, or a hyphen standing alone
(``-(a|b|c)``).

Not read: a literal with a name missing or one more beside the list's, a list joined with ``+``, ``dict(name=...)``
keywords, a list of pairs, the members of a class, and a file that is not ``*.py``.
"""

from __future__ import annotations

import ast
import json
import re
from collections import Counter, defaultdict
from collections.abc import Callable, Iterator, Mapping
from pathlib import Path

import pytest

from pyforge.doctor.cli_bridge import run_git

pytestmark = pytest.mark.live_tree

_PKG = "src/shared/packages"

#: file -> roster list -> the number of copies it keeps.
KEPT: dict[str, dict[str, int]] = {
    # The one recorded copy, for station code that must not read a file to name its siblings.
    f"{_PKG}/pyforge-core/src/pyforge/core/roster.py": {"stations": 1},
    # django-pyforge declares no dependency on pyforge-core, and the mcp-host image copies its source without core's.
    f"{_PKG}/django-pyforge/src/django_pyforge/events/constants.py": {"stations": 1},
    # What Doctor's chain sources read when the roster itself cannot be read.
    f"{_PKG}/pyforge-doctor/src/pyforge/doctor/sources/chain.py": {
        "guild_dreams": 1,
        "spec_statuses_ready_or_beyond": 1,
    },
    # The tools that moved the planning store from BMAD v6 to v7, and the check of that move.
    "scripts/bmad_v7_convert.py": {"stations": 1},
    "scripts/bmad_v7_fold.py": {"stations": 2},
    "scripts/bmad_v7_verify.py": {"stations": 1},
    # Tests: an expected value the test states for itself, or a roster written into a made-up tree.
    "src/platform/tests/test_station_portal_shells.py": {"stations": 1},
    f"{_PKG}/pyforge-core/tests/unit/test_dispatch.py": {"stations": 1},
    f"{_PKG}/pyforge-doctor/tests/meta/test_coverage_gate_stays_outside_every_station.py": {"stations": 1},
    f"{_PKG}/pyforge-doctor/tests/meta/test_flag_gate_stays_outside_every_station.py": {"stations": 1},
    f"{_PKG}/pyforge-doctor/tests/unit/test_live_sources_one_chain.py": {"fold_exemptions": 1},
    f"{_PKG}/pyforge-doctor/tests/unit/test_sources_chain.py": {
        "dream_statuses": 1,
        "dream_types": 1,
        "stations": 1,
    },
    f"{_PKG}/pyforge-doctor/tests/unit/test_sources_chain_dream_chain.py": {
        "dream_statuses": 1,
        "dream_types": 1,
        "stations": 1,
    },
    f"{_PKG}/pyforge-doctor/tests/unit/test_sources_chain_dreams_hygiene.py": {
        "dream_statuses": 2,
        "dream_types": 2,
        "spec_statuses_ready_or_beyond": 1,
        "stations": 2,
    },
    f"{_PKG}/pyforge-doctor/tests/unit/test_sources_factory.py": {"dream_statuses": 1, "dream_types": 1},
    f"{_PKG}/pyforge-doctor/tests/unit/test_sources_one_chain.py": {"stations": 1},
    f"{_PKG}/pyforge-doctor/tests/unit/test_sources_status_body_consistency.py": {
        "spec_statuses_ended_acts": 1,
        "spec_statuses_terminal": 1,
    },
    f"{_PKG}/pyforge-doctor/tests/unit/test_sources_status_body_promissory.py": {
        "spec_statuses_ended_acts": 1,
        "spec_statuses_terminal": 1,
    },
    f"{_PKG}/pyforge-herald/tests/meta/pages_astro.py": {"stations": 1},
    f"{_PKG}/pyforge-herald/tests/unit/test_dossier_structure.py": {"stations": 1},
    f"{_PKG}/pyforge-herald/tests/unit/test_status_pages_flag_states.py": {"stations": 1},
    f"{_PKG}/pyforge-marshal/tests/meta/test_tea_architecture_generator.py": {"stations": 1},
    f"{_PKG}/pyforge-marshal/tests/unit/test_dispatch_fleet.py": {"stations": 1},
    f"{_PKG}/pyforge-marshal/tests/unit/test_dispatch_retry.py": {"stations": 1},
    f"{_PKG}/pyforge-scribe/tests/meta/test_instruction_surface_parity.py": {"stations": 1},
    f"{_PKG}/pyforge-steward/tests/meta/test_adoption_register.py": {"stations": 1},
    f"{_PKG}/pyforge-steward/tests/meta/test_five_tier_check.py": {"stations": 1},
    f"{_PKG}/pyforge-steward/tests/meta/test_guild_covers_name_enforcing_work.py": {"stations": 1},
    f"{_PKG}/pyforge-steward/tests/meta/test_station_tests_trigger_map.py": {"stations": 1},
    f"{_PKG}/pyforge-steward/tests/meta/test_steward_persona.py": {"stations": 1},
    f"{_PKG}/pyforge-steward/tests/unit/test_bmad_v7_fold_guild.py": {"guild_dreams": 1},
    f"{_PKG}/pyforge-steward/tests/unit/test_preflight_selection.py": {"stations": 1},
    "tests/packaging/test_containerfile_gates_present.py": {"stations": 1},
    "tests/packaging/test_dependency_completeness.py": {"stations": 1},
    "tests/scripts/test_bmad_cross_walk_is_declared.py": {"dream_statuses": 1},
    "tests/scripts/test_flag_inventory.py": {"spec_statuses_ended_acts": 1},
    "tests/scripts/test_flag_rule.py": {"flag_exemptions": 1},
    "tests/scripts/test_spec_ladder_is_declared.py": {"spec_statuses": 1, "spec_statuses_ended_acts": 1},
    "tests/scripts/test_v6_planning_path_check.py": {"stations": 1},
}


def _repo_root() -> Path:
    """Computed per call, never at import: the package half imports this module too (steward Story 117.4)."""
    return Path(__file__).resolve().parents[6]


def roster_lists() -> dict[str, frozenset[str]]:
    roster = json.loads((_repo_root() / "docs" / "governance" / "guild-roster.json").read_text(encoding="utf-8"))
    return {
        key: frozenset(value)
        for key, value in roster.items()
        if not key.startswith("$")
        and isinstance(value, list)
        and len(value) > 1
        and all(isinstance(item, str) for item in value)
    }


def _names(node: ast.AST) -> frozenset[str]:
    """The names a literal holds; empty for anything else."""
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return frozenset(re.findall(r"[\w-]+", node.value))
    if isinstance(node, ast.Dict):
        items: list[ast.expr | None] = list(node.keys)
    elif isinstance(node, ast.Tuple | ast.List | ast.Set):
        items = list(node.elts)
    else:
        return frozenset()
    names = [item.value for item in items if isinstance(item, ast.Constant) and isinstance(item.value, str)]
    return frozenset(names) if len(names) == len(items) else frozenset()


def copies(text: str, lists: Mapping[str, frozenset[str]]) -> Iterator[tuple[int, str]]:
    """The line and the roster list of each copy in one file's source."""
    possible = {key: names for key, names in lists.items() if all(name in text for name in names)}
    if not possible:
        return
    for node in ast.walk(ast.parse(text)):
        if names := _names(node):
            bare = frozenset(name.removeprefix("pyforge-") for name in names)
            yield from ((node.lineno, key) for key, listed in possible.items() if listed in (names, bare))


def problems(sources: Mapping[str, str], kept: Mapping[str, Mapping[str, int]]) -> list[str]:
    lists = roster_lists()
    found: defaultdict[tuple[str, str], list[int]] = defaultdict(list)
    for path, text in sources.items():
        for line, key in copies(text, lists):
            found[path, key].append(line)
    rows = Counter({(path, key): count for path, keys in kept.items() for key, count in keys.items()})
    out = []
    for path, key in sorted(found.keys() | rows.keys()):
        lines = found.get((path, key), [])
        if len(lines) > rows[path, key]:
            out.append(
                f"{path}:{','.join(map(str, lines))}: a hand-typed copy of the roster's `{key}` ({rows[path, key]} kept): "
                "import pyforge.core.roster, or read docs/governance/guild-roster.json"
            )
        elif len(lines) < rows[path, key]:
            out.append(
                f"{path}: KEPT names {rows[path, key]} of the roster's `{key}` and the file holds {len(lines)}: "
                "bring the copy to the roster, or drop the row"
            )
    return out


def test_every_copy_of_a_roster_list_in_tracked_python_is_a_kept_one() -> None:
    root = _repo_root()
    tracked = run_git(root, ["ls-files", "-z", "--", "*.py"]).split("\0")
    sources = {path: (root / path).read_text(encoding="utf-8") for path in tracked if (root / path).is_file()}
    found = problems(sources, KEPT)
    assert not found, "\n" + "\n".join(found)


_READ: dict[str, Callable[[list[str]], str]] = {
    "tuple": lambda names: repr(tuple(names)),
    "list": lambda names: repr(names),
    "set": lambda names: repr(set(names)),
    "frozenset": lambda names: repr(frozenset(names)),
    "dict keys": lambda names: repr(dict.fromkeys(names, 1)),
    "words split at run time": lambda names: repr(" ".join(names)) + ".split()",
    "commas split at run time": lambda names: repr(", ".join(names)) + ".split(',')",
    "regex alternation": lambda names: repr("|".join(names)),
    "pattern, a group before a slash": lambda names: repr(f"({'|'.join(names)})/"),
    "pattern, a group between anchors": lambda names: repr(f"^(?:{'|'.join(names)})$"),
    "package names": lambda names: repr(tuple(f"pyforge-{name}" for name in names)),
    "the whole list, then more": lambda names: repr(tuple(names)) + " + ('core',)",
}
_NOT_READ: dict[str, Callable[[list[str]], str]] = {
    "a name missing": lambda names: repr(tuple(names[1:])),
    "one name more": lambda names: repr((*names, "core")),
    "two halves joined": lambda names: f"{tuple(names[:4])!r} + {tuple(names[4:])!r}",
    "dict keywords": lambda names: f"dict({', '.join(f'{name}=1' for name in names)})",
    "pairs": lambda names: repr([(name, 1) for name in names]),
    "pattern, a hyphen standing alone": lambda names: repr(f"-({'|'.join(names)})"),
    "pattern, a word boundary": lambda names: repr(rf"\b(?:{'|'.join(names)})\b"),
    "pattern, a named group": lambda names: repr(f"(?P<station>{'|'.join(names)})"),
    "pattern, a word before the group": lambda names: repr(f"dispatch/pyforge-({'|'.join(names)})/"),
    "pattern, workspace.py's branch form": lambda names: repr(rf"-({'|'.join(names)})-(\d+)-(\d+)"),
    "class members": lambda names: "class S:\n" + "\n".join(f"    {name.upper()} = {name!r}" for name in names),
}


@pytest.mark.parametrize("shape", [*_READ, *_NOT_READ])
def test_which_shapes_of_copy_the_scan_reads(shape: str) -> None:
    source = (_READ | _NOT_READ)[shape](sorted(roster_lists()["stations"], reverse=True))
    assert len(problems({"new.py": source}, {})) == (shape in _READ), source


def test_a_kept_copy_that_changes_fails() -> None:
    for key, listed in roster_lists().items():
        names = sorted(listed)
        kept = {"kept.py": {key: 1}}
        assert problems({"kept.py": repr(names)}, kept) == []
        (found,) = problems({"kept.py": repr([*names[1:], "renamed"])}, kept)
        assert found.startswith(f"kept.py: KEPT names 1 of the roster's `{key}`")
