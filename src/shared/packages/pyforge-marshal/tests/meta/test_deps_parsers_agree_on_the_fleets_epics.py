"""Marshal's two Deps parsers agree on every Story of every station's real epics files.

The unit test pins the grammar on a synthetic document; this one reads the live tree, so a Deps
field written in a shape one parser reads and the other does not fails here the day it is
committed (spec-pyforge-marshal CAP-187 and CAP-152). It reads every station's planning artifacts,
so it runs in the station's live-tree half.
"""

from __future__ import annotations

from pathlib import Path

import pytest

from pyforge.marshal.core.dispatch_fleet import parse_epics_dependencies
from pyforge.marshal.core.identity import StoryKey, render_feed_key
from pyforge.marshal.core.spec_deps import story_deps_from_epics

pytestmark = pytest.mark.live_tree


def _epics_files() -> list[Path]:
    root = Path(__file__).resolve().parents[6] / "_bmad-output" / "projects"
    return sorted(root.glob("*/planning-artifacts/epics*.md"))


def test_the_tree_holds_epics_files_to_judge() -> None:
    assert len(_epics_files()) >= 8


def test_both_parsers_read_every_story_of_every_epics_file_alike() -> None:
    disagreements: list[str] = []
    for path in _epics_files():
        text = path.read_text(encoding="utf-8")
        station = path.parent.parent.name
        gate = story_deps_from_epics(text, station=station)
        fleet = {
            render_feed_key(key): parsed.story_keys
            for key, parsed in parse_epics_dependencies(text, station=station).items()
        }
        for story in sorted(set(gate) | set(fleet)):
            if gate.get(story) != fleet.get(story):
                disagreements.append(
                    f"{path.parent.parent.name} {story}: gate {gate.get(story)} fleet {fleet.get(story)}"
                )
    assert not disagreements, f"{len(disagreements)} Stories read differently by the two parsers:\n" + "\n".join(
        disagreements[:20]
    )


def test_the_grammar_reads_edges_out_of_the_fleets_epics() -> None:
    """The agreement test above would also pass for a grammar that read nothing; this holds it to a floor."""
    edges = 0
    for path in _epics_files():
        parsed = parse_epics_dependencies(path.read_text(encoding="utf-8"), station=path.parent.parent.name)
        edges += sum(len(deps.story_keys) for deps in parsed.values())
    assert edges > 1000, f"only {edges} dependency edges read across the fleet's epics files"


def test_steward_epic_159_reads_as_one_chain_in_the_queue_order() -> None:
    """Epic 159's Deps are bare ids; before spec-pyforge-marshal Story 138.1 the queue's parser read none of them."""
    path = _epics_files()[0].parent.parent.parent / "pyforge-steward" / "planning-artifacts" / "epics.md"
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
