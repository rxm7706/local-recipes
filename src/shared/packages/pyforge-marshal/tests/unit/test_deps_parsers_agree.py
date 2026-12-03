"""Marshal reads a story's ``**Deps:**`` field through ONE grammar.

``spec_deps`` (the gate: ``ready_backlog``) and ``dispatch_fleet`` (the serial queue's order:
``parse_epics_dependencies``) each carried their own regex, and they disagreed: the fleet parser
required the ``S-`` prefix, so a bare id (``159.1``, the form 207 of the fleet's Deps fields use)
read as no dependency and a serial drain ordered by nothing, while the gate parsed it.
spec-pyforge-marshal CAP-187 (the drain's order never violates a declared edge) and CAP-152 (one
shared dependency helper, never a second one).
"""

from __future__ import annotations

from pathlib import Path

import pytest

from pyforge.marshal.core.dispatch_fleet import ParsedStoryDeps, parse_epics_dependencies
from pyforge.marshal.core.identity import StoryKey, normalize, render_feed_key
from pyforge.marshal.core.spec_deps import parse_deps_field, story_deps_from_epics

_MIXED = """
### Story 12.1: The first
**Type:** chore • **Effort:** S • **Deps:** —

### Story 12.2: Bare id
**Type:** chore • **Effort:** S • **Deps:** 12.1

### Story 12.3: Prefixed id
**Type:** chore • **Effort:** S • **Deps:** S-12.1

### Story 12.4: Two ids, one bare and one prefixed
**Type:** chore • **Effort:** S • **Deps:** 12.2, S-12.3

### Story 12.5: A foreign station named with a space
**Type:** chore • **Effort:** S • **Deps:** 12.1, steward 102.2 (the Guild step that writes the file)

### Story 12.6: A foreign station named with a colon, bare and prefixed
**Type:** chore • **Effort:** S • **Deps:** marshal:136.3, atlas:S-30.1, 12.4

### Story 12.7: A whole-epic dependency
**Type:** chore • **Effort:** S • **Deps:** S-11.*, 12.6

### Story 12.8: A lettered story
**Type:** chore • **Effort:** S • **Deps:** 12.5a

### Story 12.5a: Lettered
**Type:** chore • **Effort:** S • **Deps:** 12.5
"""


_STATION = "herald"


def _fleet(text: str) -> dict[str, tuple[StoryKey, ...]]:
    parsed = parse_epics_dependencies(text, station=_STATION)
    return {render_feed_key(key): value.story_keys for key, value in parsed.items()}


def _gate(text: str) -> dict[str, tuple[StoryKey, ...]]:
    return story_deps_from_epics(text, station=_STATION)


def test_a_bare_id_and_a_prefixed_id_are_the_same_dependency_in_both_parsers() -> None:
    for graph in (_gate(_MIXED), _fleet(_MIXED)):
        assert graph[render_feed_key(normalize("12.2"))] == (normalize("12.1"),)
        assert graph[render_feed_key(normalize("12.3"))] == (normalize("12.1"),)
        assert graph[render_feed_key(normalize("12.4"))] == (normalize("12.2"), normalize("12.3"))


def test_a_dependency_on_another_station_is_not_this_stations_dependency_in_either_parser() -> None:
    for graph in (_gate(_MIXED), _fleet(_MIXED)):
        assert graph[render_feed_key(normalize("12.5"))] == (normalize("12.1"),)
        assert graph[render_feed_key(normalize("12.6"))] == (normalize("12.4"),)


def test_both_parsers_read_every_story_of_a_mixed_document_alike() -> None:
    gate = _gate(_MIXED)
    fleet = _fleet(_MIXED)
    assert set(gate) == set(fleet)
    assert {key: gate[key] for key in gate} == {key: fleet[key] for key in gate}


def test_a_whole_epic_dependency_is_kept_for_the_fleet_and_not_a_story_key() -> None:
    parsed = parse_epics_dependencies(_MIXED, station=_STATION)[StoryKey(12, 7)]
    assert parsed == ParsedStoryDeps(story_keys=(normalize("12.6"),), whole_epics=(11,))
    assert parse_deps_field("S-11.*, 12.6").whole_epics == (11,)
    assert parse_deps_field("S-11.*, 12.6").story_keys == (normalize("12.6"),)


@pytest.mark.parametrize(
    ("text", "station", "expected"),
    [
        ("159.1", "steward", ("159.1",)),
        ("S-159.1", "steward", ("159.1",)),
        ("158.1, marshal 136.3 (the Codex profile)", "steward", ("158.1",)),
        ("Steward S-2.1", "atlas", ()),
        ("pyforge-steward 102.2, 43.1", "herald", ("43.1",)),
        ("the act steward Story 158.5 names, 136.1", "marshal", ("136.1",)),
        ("marshal:136.3, atlas:S-30.1, 12.4", "herald", ("12.4",)),
        # a station's own name in front of its own ids is an own dependency
        ("herald 58.1, herald Story 59.1", "herald", ("58.1", "59.1")),
        ("herald 58.1, herald Story 59.1", "pyforge-herald", ("58.1", "59.1")),
        ("herald 58.1", "steward", ()),
        # a station name inside a longer word or a hyphenated word is not a station named in front of an id
        ("poststeward 3.1", "herald", ("3.1",)),
        ("my-steward 3.1", "herald", ("3.1",)),
        # without the owning station the id is read as the file's own, as the gate always did
        ("herald 58.1", None, ("58.1",)),
        ("—", "herald", ()),
        ("none", "herald", ()),
        ("", "herald", ()),
    ],
)
def test_one_grammar_reads_the_deps_field_text(text: str, station: str | None, expected: tuple[str, ...]) -> None:
    assert parse_deps_field(text, station=station).story_keys == tuple(normalize(key) for key in expected)


def _write_epics(repo_root: Path, slug: str, text: str) -> None:
    path = repo_root / "_bmad-output" / "projects" / slug / "planning-artifacts" / "epics.md"
    path.parent.mkdir(parents=True)
    path.write_text(text, encoding="utf-8")


class _LocalFs:
    """The read half of ``FsPort`` the loader uses."""

    def read_text(self, path: Path) -> str | None:
        try:
            return path.read_text(encoding="utf-8")
        except OSError:
            return None


def test_the_gates_loader_passes_the_station_so_another_stations_id_is_skipped(tmp_path: Path) -> None:
    """``cli/dispatch._load_station_deps_graph`` passes its slug; without it ``steward 102.2`` reads as an own id."""
    from pyforge.marshal.cli.dispatch import _load_station_deps_graph

    _write_epics(tmp_path, "pyforge-herald", _MIXED)

    graph = _load_station_deps_graph(tmp_path, "pyforge-herald")

    assert graph[render_feed_key(normalize("12.5"))] == (normalize("12.1"),)


def test_the_queues_loader_passes_the_station_so_another_stations_id_is_skipped(tmp_path: Path) -> None:
    """``cli/dispatch._load_station_story_deps`` passes its slug, as the gate's loader does."""
    from pyforge.marshal.cli.dispatch import _load_station_story_deps

    _write_epics(tmp_path, "pyforge-herald", _MIXED)

    deps = _load_station_story_deps(_LocalFs(), tmp_path, "pyforge-herald")  # type: ignore[arg-type]

    assert deps is not None
    assert deps[StoryKey(12, 5)].story_keys == (normalize("12.1"),)
