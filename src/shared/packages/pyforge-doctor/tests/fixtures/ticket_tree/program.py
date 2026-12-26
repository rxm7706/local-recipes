"""Doctor's fixture ticket tree (doctor Story 83.1, DOCTOR-CAP-104): a v7 program store of two
initiatives, described with the testing kit's dataclasses and written by its builder (marshal Story 139.3), never by
hand. A test builds it into a folder it owns:

    built = load().build(tmp_path)

``load`` is not here: a test loads this module by its path (``importlib.util.spec_from_file_location``), as warden's
tests load their fixture builder, since ``tests/fixtures/`` is no package.

* ``doctor``, a station's initiative: a first epic whose four entries read ``done``, ``built``, ``blocked`` and no
  plan, and a second epic listed after it, whose folder name sorts before the first's (doctor Story 83.2), with one
  entry at ``done``. The entry with no plan has a story file whose frontmatter declares ``surface`` and
  ``difficulty`` (operator ruling 2026-12-07 (ag)); the ``done`` entry has a story file and a plan. Its ticket's requirement lines hold a capability
  (``DOCTOR-CAP-104``), a PRD-derived requirement with its ``FR`` number (``DOCTOR-REQ-3 (FR-3)``) and a ``verified:``
  line under it, and one in the fold's fall-back form (``R4 (FR-4)``); a deferred-work ledger sits beside the ticket.
* ``guild``, the ninth initiative: no epic, as the guild's has at the cutover (rulings 2026-12-07 (ah) and (ai)), and
  two Specs whose capabilities share a number (``CHNSTN-CAP-1``, ``FTFLAG-CAP-1``); its frontmatter keeps ``surface``
  and ``owner-dream`` as mappings by Spec slug.

The tickets' frontmatter, requirement lines and ledger are the kit's fields of marshal Story 139.23. Each later Story
of Epic 83 builds its passing and failing trees from ``PROGRAM`` with ``dataclasses.replace``.
"""

from __future__ import annotations

from pathlib import Path

from pyforge.testing_kit import ticket_store as kit

#: The doctor initiative's requirement lines: a capability, a PRD-derived requirement with a ``verified:`` line, and
#: one in the fold's fall-back form.
DOCTOR_REQUIREMENTS = """\
## Requirements

- DOCTOR-CAP-104: Every Doctor source reads the planning store through one adapter
- DOCTOR-REQ-3 (FR-3): A PRD-derived requirement keeps its FR number as its provenance
  verified: 2026-12-12 `lib/adapter.py:1` holds it
- R4 (FR-4): A requirement the fold left in its fall-back form
"""

#: The guild's requirement lines: two Specs whose capabilities share a number.
GUILD_REQUIREMENTS = """\
## Requirements

- CHNSTN-CAP-1: Every station's planning reads as one chain
- FTFLAG-CAP-1: Every capability ships behind a flag
"""

#: The guild's frontmatter: keys the fold keeps as mappings by Spec slug.
GUILD_FRONTMATTER: dict[str, object] = {
    "surface": {
        "spec-one-chain-per-station": ["lib/chain_rule.py", "lib/chain-baseline.json"],
        "spec-feature-flag-governance": ["lib/flag_rule.py"],
    },
    "owner-dream": {
        "spec-one-chain-per-station": "dreams/guild.md",
        "spec-feature-flag-governance": "dreams/guild.md",
    },
}

#: The doctor initiative's deferred-work ledger, beside its ticket.
DEFERRED_WORK = """\
---
doc_type: deferred-work-ledger
project: pyforge-doctor
---

# pyforge-doctor: deferred-work ledger (fixture)

| id | summary | severity | status |
|---|---|---|---|
| DW-doctor-1-1-1 | A finding the fixture's first Story deferred | low | open |
"""

#: The station initiative's one epic, as Story 83.1's Then names its entries.
EPIC = kit.Epic(
    id=1,
    title="The store adapter's fixture epic",
    entries=(
        kit.Entry(
            id=1,
            title="A story that is done",
            ledger_key="1-1-a-story-that-is-done",
            story={"surface": ["src/done.py"], "difficulty": "low"},
            plan=kit.Plan(status="done", frontmatter={"spec": "spec-pyforge-doctor", "surface": ["src/done.py"]}),
        ),
        kit.Entry(
            id=2,
            title="A story that is built",
            after=(1,),
            ledger_key="1-2-a-story-that-is-built",
            plan=kit.Plan(status="built"),
        ),
        kit.Entry(
            id=3,
            title="A story that is blocked",
            after=(2,),
            ledger_key="1-3-a-story-that-is-blocked",
            plan=kit.Plan(status="blocked"),
        ),
        kit.Entry(
            id=4,
            title="A story with no plan",
            ledger_key="1-4-a-story-with-no-plan",
            story={"surface": ["src/unstarted.py", "tests/test_unstarted.py"], "difficulty": "medium"},
        ),
    ),
)

#: A second epic, listed after the first, whose folder name sorts before the first's, so a reader that takes the epics
#: in folder order rather than in the order ``tickets.toml`` lists them is caught (doctor Story 83.2, from the review of
#: Story 83.1). Its one entry waits on the first epic's ``done`` entry.
SECOND_EPIC = kit.Epic(
    id=2,
    title="A second epic",
    entries=(
        kit.Entry(
            id=1,
            title="A plan of the second epic",
            after=("1.1",),
            ledger_key="2-1-a-plan-of-the-second-epic",
            plan=kit.Plan(status="done"),
        ),
    ),
)

#: The program: a station's initiative and the guild's.
PROGRAM: tuple[kit.Initiative, ...] = (
    kit.Initiative(name="doctor", epics=(EPIC, SECOND_EPIC), body=DOCTOR_REQUIREMENTS, deferred_work=DEFERRED_WORK),
    kit.Initiative(name="guild", frontmatter=GUILD_FRONTMATTER, body=GUILD_REQUIREMENTS),
)


def build(root: Path) -> kit.BuiltStore:
    """Write ``PROGRAM`` under ``root``, a folder that stands for a checkout's root, and return what was written."""
    return kit.build_store(root, PROGRAM, title="PyForge (Doctor's fixture)")
