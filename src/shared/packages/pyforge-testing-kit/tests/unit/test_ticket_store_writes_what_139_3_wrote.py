"""A call that names no field of marshal Story 139.23 writes byte for byte what Story 139.3's builder wrote (Story
139.23, TEST-CAP-8).

The oracle is ``_ticket_store_at_139_3.py`` beside this module: the builder as it stood at ``b04c01cc82``, the commit
Story 139.23 started from, copied byte for byte (``git show b04c01cc82:<path>`` equals it) and never edited. Each
case describes one store with the classes of each module, builds it with each builder under its own folder, and holds
that the two trees hold the same paths, folders among them, with the same bytes, and that the paths
``BuiltStore`` reports are the same. Package half: the module imports nothing but the standard library, ``pytest``, the
kit, ``pyforge-core`` and the oracle beside it.
"""

from __future__ import annotations

from pathlib import Path
from types import ModuleType

import _ticket_store_at_139_3 as before
import pytest

from pyforge.testing_kit import ticket_store as now

FLAG = {
    "key": "pyforge.doctor.example",
    "provider": "openfeature-file",
    "default": {"production": "off", "staging": "on", "dev": "on"},
    "scope": "global",
}


def _review_store(m: ModuleType) -> tuple[list, dict]:
    return (
        [
            m.Initiative(
                "marshal",
                epics=(
                    m.Epic(
                        1,
                        "The resolver",
                        entries=(
                            m.Entry(
                                1,
                                "Build the resolver",
                                ledger_key="1-1-build-the-resolver",
                                risk="low",
                                notes=("needs: doctor:1.1",),
                                story={"surface": ["src/a.py", "src/b.py"], "difficulty": "high", "flag": FLAG},
                                plan=m.Plan("done", {"surface": ["src/a.py"], "flag": FLAG}),
                            ),
                            m.Entry(2, "Build the reader", after=(1,), story={}),
                            m.Entry(3, "Wire the guard", after=(1, "2.1")),
                        ),
                    ),
                    m.Epic(
                        2,
                        "The loop homes",
                        slug="epic-loop-homes",
                        entries=(m.Entry(1, "Park", plan=m.Plan("blocked", {"blocked_reason": "waits"})),),
                    ),
                ),
            ),
            m.Initiative("guild"),
        ],
        {},
    )


def _odd_strings(m: ModuleType) -> tuple[list, dict]:
    entry = m.Entry(
        1,
        'Café: a "quoted" title\\ with\ta tab',
        type="bug",
        after=("2.1", 3),
        notes=("line one\nline two",),
        ledger_key="k\x7f",
        story={"surface": [], "hitl": True, "after": [], "status": "in-review", "nested": {"a": {"b": [1, "x"]}}},
        body="Prose.\n\nMore prose.\n",
        plan=m.Plan(),
    )
    epic = m.Epic(3, "Readers (and more)", slug="epic-x", description="the readers", entries=(entry,))
    return [m.Initiative("pyforge-doctor", title="Doctor", epics=(epic,))], {"title": "Odd strings"}


def _empty_program(m: ModuleType) -> tuple[list, dict]:
    return [], {"title": "Empty"}


def _epics_with_no_entries(m: ModuleType) -> tuple[list, dict]:
    scribe = m.Initiative("scribe", epics=(m.Epic(1, "One"), m.Epic(2, "Two", slug="epic-two-x", description="d")))
    return [scribe, m.Initiative("herald"), m.Initiative("guild")], {}


CASES = {
    "the-review-store": _review_store,
    "odd-strings": _odd_strings,
    "an-empty-program": _empty_program,
    "epics-with-no-entries": _epics_with_no_entries,
}


def _tree(root: Path) -> dict[str, bytes | None]:
    return {p.relative_to(root).as_posix(): p.read_bytes() if p.is_file() else None for p in sorted(root.rglob("*"))}


def _reported(built, root: Path) -> list[dict[str, str]]:
    return [
        {key: path.relative_to(root).as_posix() for key, path in mapping.items()}
        for mapping in (built.initiatives, built.story_files, built.plans)
    ]


@pytest.mark.parametrize("case", list(CASES))
def test_a_call_that_names_no_new_field_writes_what_story_139_3_wrote(tmp_path, case):
    old_root, new_root = tmp_path / "before", tmp_path / "now"
    initiatives, kwargs = CASES[case](before)
    old = before.build_store(old_root, initiatives, **kwargs)
    initiatives, kwargs = CASES[case](now)
    new = now.build_store(new_root, initiatives, **kwargs)
    assert _tree(old_root), "the oracle wrote nothing"
    assert _tree(new_root) == _tree(old_root)
    assert _reported(new, new_root) == _reported(old, old_root)
    assert (new.store.relative_to(new_root), new.root == new_root) == (old.store.relative_to(old_root), True)


def test_the_oracle_is_the_builder_story_139_3_wrote():
    """The copy names itself as Story 139.3's module and holds its two public functions (a stand-in for the byte
    comparison with ``git show``, which the package half cannot run)."""
    assert before.__doc__.startswith("The ticket-store family: the kit writes a small BMAD v7 planning store")
    assert "Story 139.23" not in Path(before.__file__).read_text(encoding="utf-8")
    assert callable(before.build_store) and callable(before.install_tickets_script)
