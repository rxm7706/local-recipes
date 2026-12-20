"""Unit coverage for `pyforge.atlas.dashboard.factory_status` (Story 25.1; the ticket tree, Story 54.2).

The integration `dashboard-dryrun` gate exercises this module too, but that suite
does not count toward the diff-scoped `unit` coverage gate
(`scripts/coverage_gates_ci.py` maps `unit` -> `tests/unit` + `tests/meta` only).
These tests exercise the module directly and offline: a ticket tree written by
`pyforge.testing_kit.ticket_store` under `tmp_path`, real frontmatter parsing, no network.
"""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml
from pyforge.core import ticket_tree
from pyforge.testing_kit import ticket_store as kit

from pyforge.atlas.dashboard import factory_status as fs

# Story 48.1 (a relay of STEWRD-CAP-175): this module reads the live tree outside its package (the
# repository's git root and atlas's own initiative under _bmad-output), so it runs in atlas's live-tree half and
# fires on what it reads, not on every edit of the package.
pytestmark = pytest.mark.live_tree

STAMP = "2026-09-09T00:00:00Z"


def _atlas_store(root: Path, *, status: str | None = "in-progress") -> kit.BuiltStore:
    """One ``atlas`` initiative with two epics; its entries are ``done``, ``in-progress`` and ``backlog``."""
    return kit.build_store(
        root,
        [
            kit.Initiative(
                name="atlas",
                frontmatter={"status": status} if status is not None else {},
                epics=[
                    kit.Epic(
                        id=1,
                        title="The first epic",
                        entries=[
                            kit.Entry(id=1, title="A finished story", plan=kit.Plan(status="done")),
                            kit.Entry(id=2, title="A story under way", plan=kit.Plan(status="in-progress")),
                        ],
                    ),
                    kit.Epic(
                        id=2, title="The second epic", entries=[kit.Entry(id=1, title="A waiting story", story={})]
                    ),
                ],
            )
        ],
    )


def test_default_repo_root_finds_the_real_git_root():
    root = fs.default_repo_root()
    assert (root / ".git").exists() or (root / "_bmad-output").is_dir()


def test_strict_safe_loader_rejects_aliases():
    text = "a: &anchor foo\nb: *anchor\n"
    with pytest.raises(yaml.YAMLError):
        yaml.load(text, Loader=fs._StrictSafeLoader)


def test_strict_safe_loader_rejects_duplicate_keys():
    text = "status: ready\nstatus: shipped\n"
    with pytest.raises(yaml.YAMLError):
        yaml.load(text, Loader=fs._StrictSafeLoader)


def test_strict_safe_loader_accepts_well_formed_yaml():
    text = "status: ready\nother: 1\n"
    assert yaml.load(text, Loader=fs._StrictSafeLoader) == {"status": "ready", "other": 1}


@pytest.mark.parametrize(
    "text",
    [
        "no frontmatter here at all",
        "---\nonly one delimiter",
        "---\na: &x 1\nb: *x\n---\nbody",  # malformed (alias) -> {}
    ],
)
def test_parse_frontmatter_degrades_to_empty(text):
    assert fs._parse_frontmatter(text) == {}


def test_parse_frontmatter_non_dict_yaml_degrades_to_empty():
    text = "---\n- a\n- b\n---\nbody\n"
    assert fs._parse_frontmatter(text) == {}


def test_parse_frontmatter_well_formed():
    text = "---\nstatus: ready\nowner: amelia\n---\n# Body\n"
    assert fs._parse_frontmatter(text) == {"status": "ready", "owner": "amelia"}


def test_the_frame_is_the_build_stamp_then_every_ticket_then_the_initiative(tmp_path: Path):
    """Story 54.2: row 0 is the AD-17 stamp, then one row for each ticket the tree holds in build order, then the
    initiative ticket's own status."""
    _atlas_store(tmp_path)

    frame = fs.build_factory_status_frame(build_stamp=STAMP, planning_root=tmp_path)

    assert list(frame.columns) == fs.FRAME_COLUMNS
    assert frame.iloc[0].to_dict() == {
        "source": "build",
        "artifact": "build_stamp",
        "key": "generated_at",
        "status": STAMP,
    }
    tickets = ticket_tree.read_statuses(tmp_path, "atlas")
    assert [(t.ref, t.status) for t in tickets] == [("1.1", "done"), ("1.2", "in-progress"), ("2.1", "backlog")]
    ticket_rows = frame.iloc[1:-1]
    assert list(zip(ticket_rows["key"], ticket_rows["status"])) == [(t.ref, t.status) for t in tickets]
    assert set(ticket_rows["source"]) == {"ticket-tree"}
    assert set(ticket_rows["artifact"]) == {"ticket"}
    assert frame.iloc[-1].to_dict() == {
        "source": "initiative-pyforge-atlas.md",
        "artifact": "frontmatter",
        "key": "status",
        "status": "in-progress",
    }
    assert len(frame) == 1 + len(tickets) + 1


def test_a_frame_from_an_empty_tree_is_the_build_stamp_alone(tmp_path: Path):
    frame = fs.build_factory_status_frame(build_stamp=STAMP, planning_root=tmp_path)
    assert list(frame["source"]) == ["build"]
    assert frame.iloc[0]["status"] == STAMP
    assert "None" not in set(frame["status"])


def test_the_frame_with_no_planning_root_reads_the_repository_it_sits_in():
    """Story 54.2: the default root is this repository's, so the real ticket 54.1 reads `done`."""
    root = fs.default_repo_root()
    frame = fs.build_factory_status_frame(build_stamp=STAMP)
    tickets = frame[frame["artifact"] == "ticket"]
    assert dict(zip(tickets["key"], tickets["status"]))["54.1"] == "done"
    assert list(tickets["key"]) == [t.ref for t in ticket_tree.read_statuses(root, "atlas")]
    assert frame.equals(fs.build_factory_status_frame(build_stamp=STAMP, planning_root=root))


def test_a_planning_root_may_be_given_as_text(tmp_path: Path):
    _atlas_store(tmp_path)
    given = fs.build_factory_status_frame(build_stamp=STAMP, planning_root=str(tmp_path))
    assert given.equals(fs.build_factory_status_frame(build_stamp=STAMP, planning_root=tmp_path))
    assert (given["artifact"] == "ticket").sum() == 3


def test_an_initiative_ticket_without_a_status_adds_no_row(tmp_path: Path):
    _atlas_store(tmp_path, status=None)
    frame = fs.build_factory_status_frame(build_stamp=STAMP, planning_root=tmp_path)
    assert (frame["artifact"] == "frontmatter").sum() == 0
    assert (frame["artifact"] == "ticket").sum() == 3
    assert "None" not in set(frame["status"])


def test_a_tree_that_does_not_parse_adds_no_ticket_rows_and_never_crashes(tmp_path: Path):
    built = _atlas_store(tmp_path)
    breakdown = built.epics["atlas:1"] / "tickets" / "tickets.toml"
    breakdown.write_text("[[entry]\nid = : :\n", encoding="utf-8")
    frame = fs.build_factory_status_frame(build_stamp=STAMP, planning_root=tmp_path)
    assert (frame["artifact"] == "ticket").sum() == 0
    assert list(frame["artifact"]) == ["build_stamp", "frontmatter"]  # the initiative's own status still reads


def test_a_breakdown_that_is_not_utf_8_adds_no_ticket_rows_and_never_crashes(tmp_path: Path):
    """atlas 54.2's review: the UnicodeDecodeError catch of the tree read is held, not only the parse error's."""
    built = _atlas_store(tmp_path)
    breakdown = built.epics["atlas:1"] / "tickets" / "tickets.toml"
    breakdown.write_bytes(b'[[entry]]\nid = 1\ntitle = "\xff\xfe not utf-8"\n')
    frame = fs.build_factory_status_frame(build_stamp=STAMP, planning_root=tmp_path)
    assert (frame["artifact"] == "ticket").sum() == 0
    assert list(frame["artifact"]) == ["build_stamp", "frontmatter"]


def test_an_initiative_ticket_that_is_a_directory_adds_no_row_and_never_crashes(tmp_path: Path):
    """atlas 54.2's review: the OSError catch of the initiative ticket's read is held (a directory where the file is)."""
    built = _atlas_store(tmp_path)
    ticket = built.initiatives["atlas"] / "initiative-pyforge-atlas.md"
    ticket.unlink()
    ticket.mkdir()
    frame = fs.build_factory_status_frame(build_stamp=STAMP, planning_root=tmp_path)
    assert (frame["artifact"] == "frontmatter").sum() == 0
    assert "None" not in set(frame["status"])


def test_an_initiative_ticket_that_does_not_parse_adds_no_row(tmp_path: Path):
    built = _atlas_store(tmp_path)
    ticket = built.initiatives["atlas"] / "initiative-pyforge-atlas.md"
    ticket.write_text("---\nstatus: &a done\nother: *a\n---\n# Atlas\n", encoding="utf-8")
    frame = fs.build_factory_status_frame(build_stamp=STAMP, planning_root=tmp_path)
    assert (frame["artifact"] == "frontmatter").sum() == 0
    assert (frame["artifact"] == "ticket").sum() == 3


def test_a_ticket_tree_with_no_initiative_folder_degrades_to_the_stamp(tmp_path: Path):
    """A store that holds only another station's initiative is not atlas's tree."""
    kit.build_store(tmp_path, [kit.Initiative(name="doctor", frontmatter={"status": "in-progress"})])
    frame = fs.build_factory_status_frame(build_stamp=STAMP, planning_root=tmp_path)
    assert list(frame["source"]) == ["build"]
