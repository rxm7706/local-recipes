"""The ticket tree scribe's compile and recall tests read (scribe Story 44.1, SCRIBE-CAP-2).

Every ticket tree a scribe test reads is written by the testing kit's builder, ``pyforge.testing_kit.ticket_store``
(marshal Stories 139.3 and 139.23); this module only names what to build, and no scribe test hand-writes a
``tickets.toml``, an initiative, an epic, a story file or a plan. The store holds four initiatives: scribe's and
marshal's (two stations), the guild's, which is no station's, and warden's, whose initiative ticket reads ``done``.
Scribe's one epic holds one entry with a plan for each status (the first with an entry ``description`` and
``verify``), one entry whose story file reads ``in-progress`` and that has no plan, and one entry with neither;
marshal's, the guild's and warden's epics each hold one plan.

Scribe's initiative also holds the parts the compile reads beside the tickets: a memlog on the initiative and on its
epic folder, the epic's retrospective, a PRD run folder (its main file, and an addendum that is no pointer), a research
run folder that is no pointer, a dated retro in the initiative's own ``retros/`` folder that is no epic's
retrospective, and an ``archive-v6/`` folder with a memlog and a retro the compile never reads. The guild's initiative
holds a memlog too.

Scribe's initiative also holds a capabilities companion of three sections (the third starts past the first 20,000
characters of the file), and warden's, which reads ``done``, holds one too. Marshal's and the guild's hold none.

Each body, description and title carries a marker a test can look for in a node's text.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from pyforge.testing_kit import ticket_store as kit

#: The plan statuses that compile as one node (CAP-10 as amended 2026-12-06), and the ones that do not.
IN_FLIGHT = ("ready-for-dev", "in-progress", "in-review", "built")
NOT_IN_FLIGHT = ("done", "dropped", "blocked", "draft")

EPIC_DESCRIPTION_MARKER = "EPICDESCRIPTIONMARKERUNIQUE"
STORY_BODY_MARKER = "STORYBODYMARKERUNIQUE"
NO_PLAN_TITLE = "a story file that reads in-progress and has no plan"
NO_FILE_TITLE = "an entry with no story file and no plan"
SCRIBE_EPIC_TITLE = "The compile reads the ticket tree"
#: The epic's folder, named here so a file beside the epic ticket can be keyed by it.
SCRIBE_EPIC_FOLDER = "epic-the-compile-reads-the-ticket-tree"
ENTRY_DESCRIPTION_MARKER = "ENTRYDESCRIPTIONMARKERUNIQUE"
ENTRY_VERIFY_MARKER = "ENTRYVERIFYMARKERUNIQUE"
INITIATIVE_MEMLOG_TEXT = "# scribe initiative memlog\n\n- 2026-12-12: the initiative's own memlog line\n"
EPIC_MEMLOG_TEXT = "# scribe epic memlog\n\n- 2026-12-12: the epic folder's memlog line\n"
GUILD_MEMLOG_TEXT = "# guild initiative memlog\n\n- 2026-12-12: the guild's memlog line\n"
RETROSPECTIVE_TEXT = "# Retrospective: the compile reads the ticket tree\n\nWhat went well.\n"
#: The PRD run folder: its main file carries ``FR-1`` and a body marker a pointer must not carry.
PRD_FOLDER = "prd-scribe"
PRD_BODY_MARKER = "PRDBODYMARKERUNIQUE"
PRD_TEXT = f"---\ntitle: The scribe PRD\nstatus: ready\n---\n\n# The scribe PRD\n\nFR-1: the compile reads the store. {PRD_BODY_MARKER}\n"
#: The capabilities companion run folder (operator ruling (dm) of 2026-12-18): the former text of each capability line
#: under an exact ``## <PREFIX>-CAP-n`` heading. Its first two sections hold 24,500 characters of filler, so the third
#: starts past the first 20,000 characters of the file; the text before the first heading and under the heading that
#: follows the last section is no section's.
CAPABILITIES_FOLDER = "capabilities-scribe"
CAPABILITY_IDS = ("SCRIBE-CAP-1", "SCRIBE-CAP-2", "SCRIBE-CAP-3")
CAPABILITY_SUCCESS = {cap: f"CAPSUCCESSMARKER{number}UNIQUE" for number, cap in enumerate(CAPABILITY_IDS, start=1)}
COMPANION_INTRO_MARKER = "COMPANIONINTROMARKERUNIQUE"
COMPANION_AFTER_MARKER = "COMPANIONAFTERMARKERUNIQUE"
WARDEN_COMPANION_FOLDER = "capabilities-warden"
WARDEN_COMPANION_MARKER = "WARDENCOMPANIONMARKERUNIQUE"
#: Text the compile must never read: the archive's memlog and retro, and the parts of a run folder that are no pointer.
ARCHIVE_MARKER = "ARCHIVEVSIXMARKERUNIQUE"
UNREAD_MARKER = "UNREADPARTMARKERUNIQUE"


def capabilities_companion_text() -> str:
    """Scribe's companion: an introduction, three sections (the first holds 7,000 characters of filler and the second
    17,500 and a ``verified:`` sub-bullet, each within a doc node's bound; the third starts past the first 20,000
    characters of the file), and a heading that is no capability's after them."""
    first, second, third = CAPABILITY_IDS
    return (
        '---\ntitle: "scribe: the former text of each capability line"\ntype: companion\n'
        "created: '2026-12-19'\n---\n\n"
        f"# scribe: the former text of each capability line\n\nThe companion's introduction. {COMPANION_INTRO_MARKER}\n\n"
        f"## {first}\n\nThe compile reads the store. {'filler ' * 1000}Success: {CAPABILITY_SUCCESS[first]} holds.\n\n"
        f"## {second}\n\nA recall answers from the graph. {'filler ' * 2500}Success: {CAPABILITY_SUCCESS[second]} holds.\n\n"
        "  - **verified:** 2026-12-19 — PASS — `pytest` exits 0\n\n"
        f"## {third}\n\nThe compile reads each companion. Success: {CAPABILITY_SUCCESS[third]} holds.\n\n"
        f"## Notes\n\nNo capability's text. {COMPANION_AFTER_MARKER}\n"
    )


def _entry(number: int, status: str, *, described: bool = False) -> kit.Entry:
    return kit.Entry(
        id=number,
        title=f"a {status} story",
        story={},
        body=f"{STORY_BODY_MARKER} {status}",
        plan=kit.Plan(status=status),
        description=f"{ENTRY_DESCRIPTION_MARKER} what the story is for" if described else None,
        verify=f"{ENTRY_VERIFY_MARKER} how the story is checked" if described else None,
    )


@dataclass(frozen=True)
class FixtureStore:
    """What ``build_fixture_store`` wrote: the kit's record, the plan path of each status in scribe's epic, and the
    in-flight plan of marshal's and of the guild's initiative (warden's one plan reads ``done``)."""

    built: kit.BuiltStore
    scribe_plans: dict[str, Path]
    other_plans: dict[str, Path]


def build_fixture_store(root: Path) -> FixtureStore:
    """Write the fixture's program store under ``root`` (a checkout's root) with the kit's builder."""
    statuses = (*IN_FLIGHT, *NOT_IN_FLIGHT)
    scribe_entries = [_entry(number, status, described=number == 1) for number, status in enumerate(statuses, start=1)]
    scribe_entries.append(
        kit.Entry(
            id=len(statuses) + 1,
            title=NO_PLAN_TITLE,
            story={"status": "in-progress"},
            body=f"{STORY_BODY_MARKER} no plan",
        )
    )
    scribe_entries.append(kit.Entry(id=len(statuses) + 2, title=NO_FILE_TITLE))
    built = kit.build_store(
        root,
        [
            kit.Initiative(
                name="scribe",
                title="Scribe (fixture)",
                frontmatter={"status": "in-progress"},
                memlog=INITIATIVE_MEMLOG_TEXT,
                files={
                    f"{CAPABILITIES_FOLDER}/{CAPABILITIES_FOLDER}.md": capabilities_companion_text(),
                    f"{PRD_FOLDER}/{PRD_FOLDER}.md": PRD_TEXT,
                    f"{PRD_FOLDER}/addendum.md": f"# Addendum\n\nFR-2. {UNREAD_MARKER}\n",
                    "research-scribe/research-scribe.md": f"# Research\n\n{UNREAD_MARKER}\n",
                    "retros/retro-2026-01-01.md": f"# A dated station retro\n\n{UNREAD_MARKER}\n",
                    "archive-v6/.memlog.md": f"# archived memlog\n\n- {ARCHIVE_MARKER}\n",
                    "archive-v6/retros/retro-2025-01-01.md": f"# archived retro\n\n{ARCHIVE_MARKER}\n",
                },
                epics=[
                    kit.Epic(
                        id=1,
                        title=SCRIBE_EPIC_TITLE,
                        slug=SCRIBE_EPIC_FOLDER,
                        description=f"{EPIC_DESCRIPTION_MARKER} what the epic is for",
                        entries=scribe_entries,
                        files={
                            ".memlog.md": EPIC_MEMLOG_TEXT,
                            f"{SCRIBE_EPIC_FOLDER}-retrospective.md": RETROSPECTIVE_TEXT,
                        },
                    )
                ],
            ),
            kit.Initiative(
                name="marshal",
                title="Marshal (fixture)",
                epics=[kit.Epic(id=1, title="Marshal runs the loop", entries=[_entry(1, "in-progress")])],
            ),
            kit.Initiative(
                name="guild",
                title="Guild (fixture)",
                memlog=GUILD_MEMLOG_TEXT,
                epics=[kit.Epic(id=1, title="The governance every station shares", entries=[_entry(1, "in-review")])],
            ),
            kit.Initiative(
                name="warden",
                title="Warden (fixture)",
                frontmatter={"status": "done"},
                files={
                    f"{WARDEN_COMPANION_FOLDER}/{WARDEN_COMPANION_FOLDER}.md": (
                        f"# warden companion\n\n## WARDEN-CAP-1\n\nA scan runs. Success: {WARDEN_COMPANION_MARKER} holds.\n"
                    )
                },
                epics=[kit.Epic(id=1, title="Warden finished its work", entries=[_entry(1, "done")])],
            ),
        ],
    )
    scribe_plans = {status: built.plans[f"scribe:1.{number}"] for number, status in enumerate(statuses, start=1)}
    other_plans = {"marshal": built.plans["marshal:1.1"], "guild": built.plans["guild:1.1"]}
    return FixtureStore(built=built, scribe_plans=scribe_plans, other_plans=other_plans)
