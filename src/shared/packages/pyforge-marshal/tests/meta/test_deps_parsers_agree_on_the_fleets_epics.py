"""Marshal's two Deps parsers agree on every Story of every station's real epics files.

The unit test pins the grammar on a synthetic document; this one reads the live tree, so a Deps
field written in a shape one parser reads and the other does not fails here the day it is
committed (MARSHL-CAP-187 and MARSHL-CAP-152). It reads every station's planning artifacts,
so it runs in the station's live-tree half.

Restated for the v7 store (green-fix g7, 2026-12-17). A live Story's dependencies are the ``after`` lists of its
initiative's ``tickets.toml`` now, read through ``pyforge.core.ticket_tree`` (marshal Story 139.4); the two parsers
below stay for a checkout that holds no initiative folder (the v6 drain fixtures), and Story 139.6 retires that read
or names the Story that does. They are not retired, so they are still held to the one grammar, on the fleet's epics
files as the conversion carried them: ``archive-v6/epics.md`` of each initiative, and the chain-scoped ``epics-*.md``
files that stayed beside the initiative ticket (the v6 ``planning-artifacts/epics*.md`` set, 11 files)."""

from __future__ import annotations

from pathlib import Path

import pytest

from pyforge.marshal.core.dispatch_fleet import parse_epics_dependencies
from pyforge.marshal.core.identity import StoryKey, render_feed_key
from pyforge.marshal.core.spec_deps import story_deps_from_epics

pytestmark = pytest.mark.live_tree


def _tickets_root() -> Path:
    return Path(__file__).resolve().parents[6] / "_bmad-output" / "program-pyforge" / "tickets"


def _epics_files() -> list[Path]:
    root = _tickets_root()
    return sorted([*root.glob("initiative-*/archive-v6/epics*.md"), *root.glob("initiative-*/epics*.md")])


def _station(path: Path) -> str:
    """The station slug (``pyforge-steward``) of the initiative folder an epics file sits in."""
    return path.relative_to(_tickets_root()).parts[0].removeprefix("initiative-")


def test_the_tree_holds_epics_files_to_judge() -> None:
    assert len(_epics_files()) >= 8


def test_both_parsers_read_every_story_of_every_epics_file_alike() -> None:
    disagreements: list[str] = []
    for path in _epics_files():
        text = path.read_text(encoding="utf-8")
        station = _station(path)
        gate = story_deps_from_epics(text, station=station)
        fleet = {
            render_feed_key(key): parsed.story_keys
            for key, parsed in parse_epics_dependencies(text, station=station).items()
        }
        for story in sorted(set(gate) | set(fleet)):
            if gate.get(story) != fleet.get(story):
                disagreements.append(f"{station} {story}: gate {gate.get(story)} fleet {fleet.get(story)}")
    assert not disagreements, f"{len(disagreements)} Stories read differently by the two parsers:\n" + "\n".join(
        disagreements[:20]
    )


def test_the_grammar_reads_edges_out_of_the_fleets_epics() -> None:
    """The agreement test above would also pass for a grammar that read nothing; this holds it to a floor."""
    edges = 0
    for path in _epics_files():
        parsed = parse_epics_dependencies(path.read_text(encoding="utf-8"), station=_station(path))
        edges += sum(len(deps.story_keys) for deps in parsed.values())
    assert edges > 1000, f"only {edges} dependency edges read across the fleet's epics files"


def test_steward_epic_159_reads_as_one_chain_in_the_queue_order() -> None:
    """Epic 159's Deps are bare ids; before spec-pyforge-marshal Story 138.1 the queue's parser read none of them."""
    path = _tickets_root() / "initiative-pyforge-steward" / "archive-v6" / "epics.md"
    parsed = parse_epics_dependencies(path.read_text(encoding="utf-8"), station="pyforge-steward")

    chain = {
        1: (),
        2: (1,),
        3: (2,),
        4: (2, 3),
        5: (4,),
        6: (5,),
    }
    for seq, deps in chain.items():
        assert parsed[StoryKey(159, seq)].story_keys == tuple(StoryKey(159, dep) for dep in deps), seq
