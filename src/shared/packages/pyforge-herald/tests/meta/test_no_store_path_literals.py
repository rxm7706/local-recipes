"""Herald names the planning store only through ``pyforge.core.planning_store`` and ``pyforge.core.ticket_tree``
(Epic 74's first HARD boundary; herald Story 74.1 adds this check, Stories 74.2 to 74.4 extend ``LISTED``).

Marshal Story 139.1's guard (``tests/scripts/test_planning_store_has_one_resolver.py``) reads Python files under
``src/shared/packages/*/src/``, ``scripts/`` and ``.agents/hooks/``, tests excluded. This check holds the files of
herald's that guard does not read -- its tests and their fixtures, the docs site's TypeScript and Astro files, and the
scripts a herald Story re-points, listed again here so a file moved out of the guard's reach stays held: a listed file
fails, naming the file and line, when it names the program's folder, an initiative folder's prefix or the ticket tree
script's path outside ``PINS``."""

from __future__ import annotations

import re
from pathlib import Path

import pytest

# The module reads files of the tree outside the package (the files it holds): it runs in the live half.
pytestmark = pytest.mark.live_tree

REPO_ROOT = Path(__file__).resolve().parents[6]

#: The store's names a listed file must not hold: build them through the resolver instead.
LITERALS = ("program-" + "pyforge", "initiative-" + "pyforge-", "method/scripts/" + "tickets.py")

#: The files this check holds, relative to the repository root, each with the Story that listed it.
LISTED = {
    "scripts/docs_roadmap.py": "74.1",
    "src/shared/packages/pyforge-herald/tests/meta/test_roadmap.py": "74.1 (the test and its fixture)",
    "docs-site/src/loaders/roadmap-loader.ts": "74.1",
    "docs-site/src/lib/status.ts": "74.1 and 74.2",
    "docs-site/scripts/verify_claims.py": "74.2 (the dossier's measurer)",
    "docs-site/src/pages/status/[...index].astro": "74.2 (the fleet board)",
    "src/shared/packages/pyforge-herald/tests/unit/test_verify_claims_emit.py": "74.2 (the measurer's test and fixture)",
    "src/shared/packages/pyforge-herald/tests/meta/test_dossier_cutover_claims.py": "74.2 (the asserts' resolver)",
    "src/shared/packages/pyforge-herald/tests/meta/pages_astro.py": "74.2 (the built-site fixture's ticket tree)",
    "src/shared/packages/pyforge-herald/tests/unit/test_status_pages_flag_states.py": "74.2 (the board's tests)",
    "scripts/deck_facts.py": "74.3",
    "tests/scripts/test_deck_facts.py": "74.3 (the test and its fixture)",
    "scripts/deck_currency.py": "74.4",
    "tests/scripts/test_deck_currency.py": "74.4 (the test and its fixtures)",
}

#: The ten decks whose ``facts.yaml`` the deriver of herald Story 74.3 writes.
DECKS = ("atlas", "doctor", "genesis", "herald", "marshal", "mason", "scribe", "steward", "unifying-strategy", "warden")
LISTED.update({f"presentations/pyforge-{deck}/facts.yaml": "74.3 (re-derived by deck-facts)" for deck in DECKS})

#: ``(file, literal)`` a listed file may hold, each with its reason, and only on a line ``PINNED_LINE`` matches. A
#: ``facts.yaml`` row's ``source`` names the store path the deriver read (herald Story 74.3): a resolved path written
#: as data, never a path a program builds.
PINS: dict[tuple[str, str], str] = {
    (f"presentations/pyforge-{deck}/facts.yaml", literal): "a derived row's source names the store path it read"
    for deck in DECKS
    for literal in LITERALS[:2]
}


#: The two lines of a deck's ``facts.yaml`` the deriver writes a store path on: a row's ``source`` and the header's
#: pointer to the ledger's catalog. A pin holds on these and on no other line (DW-herald-74-3-4).
PINNED_LINE = re.compile(r"^\s*(?:source:|# Shape \+ source catalog:)")


def findings(root: Path, files: list[str]) -> list[str]:
    """One line per store literal a listed file holds outside ``PINS``: ``<file>:<line>: names '<literal>' ...``."""
    out = []
    for rel in files:
        for number, line in enumerate((root / rel).read_text(encoding="utf-8").splitlines(), start=1):
            for literal in LITERALS:
                if literal in line and not ((rel, literal) in PINS and PINNED_LINE.match(line)):
                    out.append(
                        f"{rel}:{number}: names {literal!r}; reach the store through pyforge.core.planning_store"
                    )
    return out


def test_each_listed_file_names_no_store_path() -> None:
    assert findings(REPO_ROOT, sorted(LISTED)) == []


def test_each_listed_file_exists() -> None:
    assert [rel for rel in sorted(LISTED) if not (REPO_ROOT / rel).is_file()] == []


def test_no_listed_file_is_dropped() -> None:
    """The list only grows: dropping an entry (a file that then goes unread) fails here, and a Story that lists one
    more file raises the count with it. Fourteen files by name, then the ten decks' ``facts.yaml``: the ten is written
    here and not taken from ``DECKS``, so a deck dropped from ``DECKS`` fails here (DW-herald-74-2-3)."""
    assert len(LISTED) == 14 + 10


@pytest.mark.parametrize("literal", LITERALS)
@pytest.mark.parametrize("name", ["test_planted.py", "planted-loader.ts"])
def test_a_planted_literal_is_named_with_its_file_and_line(tmp_path: Path, name: str, literal: str) -> None:
    (tmp_path / name).write_text(f"const a = 1;\nconst where = '_bmad-output/{literal}/x';\n", encoding="utf-8")
    assert findings(tmp_path, [name]) == [
        f"{name}:2: names {literal!r}; reach the store through pyforge.core.planning_store"
    ]


@pytest.mark.parametrize(
    "rel",
    ["docs-site/scripts/verify_claims.py", "src/shared/packages/pyforge-herald/tests/unit/test_verify_claims_emit.py"],
)
def test_74_2_a_literal_planted_in_the_measurer_or_its_test_is_named_with_its_line(tmp_path: Path, rel: str) -> None:
    """Story 74.2: the measurer and a test it lists, each copied with one store literal planted after its last line."""
    assert rel in LISTED  # the file stays held: removing its entry from LISTED fails here, where nothing else would
    text = (REPO_ROOT / rel).read_text(encoding="utf-8")
    planted = tmp_path / rel
    planted.parent.mkdir(parents=True)
    planted.write_text(f"{text}where = '_bmad-output/{LITERALS[0]}/tickets'\n", encoding="utf-8")
    line = len(text.splitlines()) + 1
    assert findings(tmp_path, [rel]) == [
        f"{rel}:{line}: names {LITERALS[0]!r}; reach the store through pyforge.core.planning_store"
    ]


LEDGER = "presentations/pyforge-atlas/facts.yaml"


@pytest.mark.parametrize("literal", LITERALS[:2])
@pytest.mark.parametrize(
    "line",
    [
        '    source: "_bmad-output/{literal}/tickets/x"',
        "# Shape + source catalog: _bmad-output/{literal}/tickets/x/facts-ledger.md",
    ],
)
def test_a_deck_ledger_may_name_the_store_in_a_source_line_and_in_its_header(
    tmp_path: Path, line: str, literal: str
) -> None:
    """The pin of herald Story 74.3's ledgers holds the two lines the deriver writes a store path on."""
    (tmp_path / "presentations/pyforge-atlas").mkdir(parents=True)
    (tmp_path / LEDGER).write_text(f"deck: pyforge-atlas\n{line.format(literal=literal)}\n", encoding="utf-8")
    assert findings(tmp_path, [LEDGER]) == []


@pytest.mark.parametrize("literal", LITERALS[:2])
@pytest.mark.parametrize(
    "line",
    [
        '    method: "read from _bmad-output/{literal}/tickets/x"',
        '    value: "_bmad-output/{literal}/x"',
        "# a comment that names _bmad-output/{literal}/x",
    ],
)
def test_a_deck_ledger_naming_the_store_outside_a_source_line_is_named(tmp_path: Path, line: str, literal: str) -> None:
    """DW-herald-74-3-4: the pin held the first two literals anywhere in a ledger; only a row's ``source`` and the
    generated header may name the store."""
    (tmp_path / "presentations/pyforge-atlas").mkdir(parents=True)
    (tmp_path / LEDGER).write_text(f"deck: pyforge-atlas\n{line.format(literal=literal)}\n", encoding="utf-8")
    assert findings(tmp_path, [LEDGER]) == [
        f"{LEDGER}:2: names {literal!r}; reach the store through pyforge.core.planning_store"
    ]
