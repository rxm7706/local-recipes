"""Unit tests for ``pyforge.doctor.sources.chain.gather_dream_chain`` (Story
6.6) -- covers every row of the spec's I/O & Edge-Case Matrix that belongs to
the Dream-to-Code chain (INV-0..3) against REAL tmp fixture trees (Dreams, and
a planning store whose initiative tickets name the Specs and whose initiative
folders hold the sharded ``prd-*`` and ``architecture-*`` companions),
mirroring ``test_sources_board_chain_completeness.py``'s own real-fixture
discipline.

Doctor Story 83.3 restated the trees: each is a v7 program store built by the testing kit's builder.

Every invariant below was independently verified, during development, to
actually FIRE its own dedicated test: temporarily removing that invariant's
``findings.append(...)`` branch in ``sources/chain.py::_check_dream_chain``
(or, for INV-3, ``_check_initiative_sharded``) and re-running the single test
made it fail. That verification is not re-encoded as a permanent mutation
here -- see the story spec's own Tasks & Acceptance for the requirement.
"""

from __future__ import annotations

import json
import shutil
from dataclasses import dataclass, field
from pathlib import Path

from pyforge.core import planning_store
from pyforge.testing_kit import ticket_store as kit

from pyforge.doctor.models import DoctorStatus, Source
from pyforge.doctor.sources import chain

# --- fixture helpers ---------------------------------------------------------


@dataclass
class _Initiative:
    """One initiative as the helpers below write it: the Specs its ticket's frontmatter names (``owner-dream``,
    ``covers-dreams`` and ``surface`` each map a Spec slug to that Spec's value), the ``## Satellite:`` headings of its
    body, and which of its ``prd-*`` and ``architecture-*`` folders and its ``tickets/tickets.toml`` it holds."""

    owner_dream: dict[str, object] = field(default_factory=dict)
    covers_dreams: dict[str, object] = field(default_factory=dict)
    surface: dict[str, object] = field(default_factory=dict)
    satellites: list[str] = field(default_factory=list)
    prd: bool = False
    architecture: bool = False
    epics: bool = False


#: Per tree: each initiative as the helpers have written it so far. ``build_store`` writes the store it is given, so
#: every helper call rebuilds the whole store from this state rather than leaving it to remember an earlier call.
_TREES: dict[Path, dict[str, _Initiative]] = {}


def _initiative_name(project: str) -> str:
    """The initiative a project name stands for: ``pyforge-<station>`` is that station's initiative, and
    ``docs/governance`` the guild's."""
    return "guild" if project == "docs/governance" else project.removeprefix("pyforge-")


def _initiative_folder(target: Path, project: str) -> Path:
    return planning_store.initiative_dir(target, _initiative_name(project))


def _ticket_path(target: Path, project: str) -> Path:
    folder = _initiative_folder(target, project)
    return folder / f"{folder.name}.md"


def _initiative(target: Path, project: str) -> _Initiative:
    return _TREES.setdefault(target, {}).setdefault(_initiative_name(project), _Initiative())


def _rebuild(target: Path) -> None:
    """Write the tree's whole store anew, with the testing kit's builder, from the state the helpers hold."""
    shutil.rmtree(planning_store.store_root(target), ignore_errors=True)
    built = []
    for name, initiative in _TREES[target].items():
        frontmatter: dict[str, object] = {}
        for key, by_spec in (
            ("owner-dream", initiative.owner_dream),
            ("covers-dreams", initiative.covers_dreams),
            ("surface", initiative.surface),
        ):
            if by_spec:
                frontmatter[key] = dict(by_spec)
        files = {}
        if initiative.prd:
            files["prd-x/prd-x.md"] = "prd\n"
        if initiative.architecture:
            files["architecture-x/architecture-x.md"] = "arch\n"
        epics = (kit.Epic(id=1, title="E", entries=(kit.Entry(id=1, title="S"),)),) if initiative.epics else ()
        built.append(
            kit.Initiative(
                name=name,
                frontmatter=frontmatter,
                body="\n".join(f"## Satellite: {title}" for title in initiative.satellites),
                files=files,
                epics=epics,
            )
        )
    kit.build_store(target, built)


def _write_roster(target: Path) -> None:
    path = target / "docs" / "governance" / "guild-roster.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(
            {
                "stations": [
                    "herald",
                    "marshal",
                    "atlas",
                    "warden",
                    "mason",
                    "doctor",
                    "scribe",
                    "steward",
                ],
                "guild_dreams": ["pyforge-charter"],
                "dream_statuses": [
                    "dreamt",
                    "pitched",
                    "specified",
                    "realized",
                    "archived",
                ],
                "dream_types": ["dream", "practice"],
            }
        ),
        encoding="utf-8",
    )


def _write_dream(target: Path, slug: str, owner: str, *, status: str = "draft", title: str = "") -> Path:
    path = target / "docs" / "dreams" / f"{slug}.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = ["---", f"owner: {owner}", f"status: {status}"]
    if title:
        lines.append(f"title: {title}")
    lines += ["---", "", "body"]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path


def _write_spec(
    target: Path,
    project: str,
    spec_dir: str,
    *,
    owner_dream: str | None = None,
    covers: list[str] | None = None,
    satellite: str | None = None,
) -> Path:
    """Name the Spec ``spec_dir`` in ``project``'s initiative ticket and return that ticket: its ``owner-dream`` when
    it has one, else ``surface`` (a Spec with no owner-dream is named through ``surface: {spec: []}``), its
    ``covers-dreams`` when it covers some, and a ``## Satellite:`` heading in the ticket's body."""
    initiative = _initiative(target, project)
    if owner_dream:
        initiative.owner_dream[spec_dir] = f"docs/dreams/{owner_dream}.md"
    else:
        initiative.surface[spec_dir] = []
    if covers:
        initiative.covers_dreams[spec_dir] = [f"docs/dreams/{c}.md" for c in covers]
    if satellite:
        initiative.satellites.append(satellite)
    _rebuild(target)
    return _ticket_path(target, project)


def _write_raw_spec(
    target: Path, project: str, spec_dir: str, *, owner_dream: object, covers_dreams: object = None
) -> Path:
    """Name the Spec ``spec_dir`` with its ``owner-dream`` and ``covers-dreams`` values written VERBATIM --
    ``_write_spec`` only emits ``covers-dreams`` as a list of paths, and these tests are about the other shapes a human
    writes (a bare scalar, a mapping, an ``owner-dream`` that is a list)."""
    initiative = _initiative(target, project)
    initiative.owner_dream[spec_dir] = owner_dream
    if covers_dreams is not None:
        initiative.covers_dreams[spec_dir] = covers_dreams
    _rebuild(target)
    return _ticket_path(target, project)


def _write_sharded_project(
    target: Path, project: str, *, prd: bool = True, architecture: bool = True, epics: bool = True
) -> None:
    """Make ``project``'s initiative hold (or lack) a ``prd-x/`` and an ``architecture-x/`` folder beside its ticket
    and a ``tickets/tickets.toml``; with all three off it is an initiative with nothing sharded in it."""
    initiative = _initiative(target, project)
    initiative.prd, initiative.architecture, initiative.epics = prd, architecture, epics
    _rebuild(target)


def _clean_chain(target: Path) -> None:
    """A fully consistent one-Dream, one-Spec, one-sharded-initiative chain --
    the baseline every "does NOT fire" test starts from."""
    _write_dream(target, "foo", "doctor")
    _write_spec(target, "pyforge-doctor", "spec-foo", owner_dream="foo")
    _write_sharded_project(target, "pyforge-doctor")


# --- INV-0: every Spec declares owner-dream -----------------------------------


def test_spec_without_dream_link_reports_fail(tmp_path: Path) -> None:
    # `_write_spec` also builds the initiative with no `prd-*`/`architecture-*`
    # folder and no `tickets/tickets.toml`, which would independently trip
    # INV-3 (not sharded) -- shard it here so this test isolates INV-0 alone,
    # matching every other single-invariant test in this file.
    _write_spec(tmp_path, "pyforge-doctor", "spec-foo")  # no owner-dream
    _write_sharded_project(tmp_path, "pyforge-doctor")

    findings = chain.gather_dream_chain(tmp_path)

    assert len(findings) == 1
    finding = findings[0]
    assert finding.source is Source.DREAM_CHAIN
    assert finding.check == "spec-without-dream-link"
    assert finding.status is DoctorStatus.FAIL
    assert finding.evidence["inv"] == "INV-0"
    assert finding.evidence["subject"] == "spec-foo"
    assert "owner-dream" in finding.message


def test_spec_with_dream_link_reports_no_inv0_finding(tmp_path: Path) -> None:
    _clean_chain(tmp_path)

    findings = chain.gather_dream_chain(tmp_path)

    assert not any(f.check == "spec-without-dream-link" for f in findings)


# --- INV-1: every Dream has a Spec --------------------------------------------


def test_dream_without_spec_reports_fail(tmp_path: Path) -> None:
    _write_dream(tmp_path, "orphan", "doctor")

    findings = chain.gather_dream_chain(tmp_path)

    assert len(findings) == 1
    finding = findings[0]
    assert finding.check == "dream-without-spec"
    assert finding.status is DoctorStatus.FAIL
    assert finding.evidence["inv"] == "INV-1"
    assert finding.evidence["subject"] == "orphan"
    assert finding.evidence["owner"] == "doctor"


def test_dream_with_spec_reports_no_inv1_finding(tmp_path: Path) -> None:
    _clean_chain(tmp_path)

    findings = chain.gather_dream_chain(tmp_path)

    assert not any(f.check == "dream-without-spec" for f in findings)


def test_satellite_consolidation_via_covers_dreams_frontmatter_covers_the_dream(
    tmp_path: Path,
) -> None:
    """A consolidating Spec's ``covers-dreams:`` frontmatter satisfies INV-1
    for a Dream whose whole chain was folded in -- no Spec of its own."""
    _write_dream(tmp_path, "satellite-a", "doctor")
    _write_dream(tmp_path, "host", "doctor")
    _write_spec(
        tmp_path,
        "pyforge-doctor",
        "spec-host",
        owner_dream="host",
        covers=["satellite-a"],
    )

    findings = chain.gather_dream_chain(tmp_path)

    assert not any(f.check == "dream-without-spec" for f in findings)


def test_satellite_consolidation_via_heading_covers_the_dream(tmp_path: Path) -> None:
    """The fallback mechanism: a ``## Satellite: <Title>`` heading matching
    the Dream's own ``title:`` covers it without a ``covers-dreams:``
    declaration."""
    _write_dream(tmp_path, "satellite-b", "doctor", title="The Satellite Dream")
    _write_dream(tmp_path, "host2", "doctor")
    _write_spec(
        tmp_path,
        "pyforge-doctor",
        "spec-host2",
        owner_dream="host2",
        satellite="The Satellite Dream",
    )

    findings = chain.gather_dream_chain(tmp_path)

    assert not any(f.check == "dream-without-spec" for f in findings)


# --- INV-2a: owner-unassigned (guild, non-constitutive) -----------------------


def test_owner_unassigned_guild_dream_reports_fail(tmp_path: Path) -> None:
    _write_dream(tmp_path, "unassigned", "guild")

    findings = chain.gather_dream_chain(tmp_path)

    kinds = {f.check for f in findings}
    assert "owner-unassigned" in kinds
    finding = next(f for f in findings if f.check == "owner-unassigned")
    assert finding.status is DoctorStatus.FAIL
    assert finding.evidence["inv"] == "INV-2"
    assert finding.evidence["owner"] == "guild"


def test_constitutive_guild_dream_is_exempt(tmp_path: Path) -> None:
    """``pyforge-charter`` is the one Dream ``guild`` is terminal for."""
    _write_dream(tmp_path, "pyforge-charter", "guild")
    _write_spec(tmp_path, "docs/governance", "spec-pyforge-charter", owner_dream="pyforge-charter")

    findings = chain.gather_dream_chain(tmp_path)

    assert not any(f.check == "owner-unassigned" for f in findings)


# --- INV-2: the chain lives where its owner lives ------------------------------


def test_spec_location_mismatch_reports_fail(tmp_path: Path) -> None:
    _write_dream(tmp_path, "foo", "doctor")
    _write_spec(tmp_path, "pyforge-herald", "spec-foo", owner_dream="foo")  # a Spec doctor's Dream names, in herald's

    findings = chain.gather_dream_chain(tmp_path)

    kinds = {f.check for f in findings}
    assert "spec-location-mismatch" in kinds
    finding = next(f for f in findings if f.check == "spec-location-mismatch")
    assert finding.status is DoctorStatus.FAIL
    assert finding.evidence["inv"] == "INV-2"
    assert finding.evidence["owner"] == "doctor"
    assert "pyforge-herald" in finding.message


def test_spec_in_owners_project_reports_no_location_mismatch(tmp_path: Path) -> None:
    _clean_chain(tmp_path)

    findings = chain.gather_dream_chain(tmp_path)

    assert not any(f.check == "spec-location-mismatch" for f in findings)


def test_guild_owned_spec_lives_in_docs_governance(tmp_path: Path) -> None:
    _write_dream(tmp_path, "pyforge-charter", "guild")
    _write_spec(tmp_path, "docs/governance", "spec-pyforge-charter", owner_dream="pyforge-charter")

    findings = chain.gather_dream_chain(tmp_path)

    assert not any(f.check == "spec-location-mismatch" for f in findings)


# --- INV-3: sharded build tree --------------------------------------------------


def test_flat_prd_reports_prd_not_sharded_fail(tmp_path: Path) -> None:
    _clean_chain(tmp_path)
    folder = _initiative_folder(tmp_path, "pyforge-doctor")

    shutil.rmtree(folder / "prd-x")
    (folder / "prd.md").write_text("flat\n", encoding="utf-8")

    findings = chain.gather_dream_chain(tmp_path)

    kinds = {f.check for f in findings}
    assert "prd-not-sharded" in kinds
    finding = next(f for f in findings if f.check == "prd-not-sharded")
    assert finding.status is DoctorStatus.FAIL
    assert finding.evidence["inv"] == "INV-3"
    assert finding.evidence["status"] == "flat prd.md"


def test_absent_prd_reports_prd_not_sharded_fail(tmp_path: Path) -> None:
    _clean_chain(tmp_path)

    shutil.rmtree(_initiative_folder(tmp_path, "pyforge-doctor") / "prd-x")

    findings = chain.gather_dream_chain(tmp_path)

    finding = next(f for f in findings if f.check == "prd-not-sharded")
    assert finding.evidence["status"] == "absent"


def test_flat_architecture_reports_fail(tmp_path: Path) -> None:
    _clean_chain(tmp_path)
    folder = _initiative_folder(tmp_path, "pyforge-doctor")

    shutil.rmtree(folder / "architecture-x")
    (folder / "architecture.md").write_text("flat\n", encoding="utf-8")

    findings = chain.gather_dream_chain(tmp_path)

    kinds = {f.check for f in findings}
    assert "architecture-not-sharded" in kinds
    finding = next(f for f in findings if f.check == "architecture-not-sharded")
    assert finding.status is DoctorStatus.FAIL
    assert finding.evidence["inv"] == "INV-3"
    assert finding.evidence["status"] == "flat architecture.md"


def test_missing_epics_reports_fail(tmp_path: Path) -> None:
    _clean_chain(tmp_path)
    (_initiative_folder(tmp_path, "pyforge-doctor") / "tickets" / "tickets.toml").unlink()

    findings = chain.gather_dream_chain(tmp_path)

    kinds = {f.check for f in findings}
    assert "epics-missing" in kinds
    finding = next(f for f in findings if f.check == "epics-missing")
    assert finding.status is DoctorStatus.FAIL
    assert finding.evidence["inv"] == "INV-3"


def _remedies_of_the_three_inv3_fails(tmp_path: Path) -> dict[str, str]:
    """A chain whose initiative has no PRD, no architecture and no ``tickets.toml``: each INV-3 FAIL's remedy."""
    _clean_chain(tmp_path)
    folder = _initiative_folder(tmp_path, "pyforge-doctor")
    shutil.rmtree(folder / "prd-x")
    shutil.rmtree(folder / "architecture-x")
    (folder / "tickets" / "tickets.toml").unlink()
    findings = chain.gather_dream_chain(tmp_path)
    kinds = ("prd-not-sharded", "architecture-not-sharded", "epics-missing")
    return {f.check: str(f.evidence["remedy"]) for f in findings if f.check in kinds}


def test_the_inv3_remedies_name_the_v7_route(tmp_path: Path) -> None:
    """BMAD v7 removed the ``bmad-prd``, ``bmad-architecture`` and ``bmad-create-epics-and-stories`` skills (steward Story
    164.1; the estate's skills are listed in ``docs/governance/bmad-module-set.toml``), so the remedies, which named
    them, now name the v7 route: John (``bmad-agent-pm``) writes the PRD and Winston (``bmad-agent-architect``) the
    architecture into their ``prd-*`` and ``architecture-*`` folders beside the initiative ticket, and Sofia
    (``bmad-agent-po``) slices the initiative into epics in its ``tickets/tickets.toml``."""
    remedies = _remedies_of_the_three_inv3_fails(tmp_path)

    assert set(remedies) == {"prd-not-sharded", "architecture-not-sharded", "epics-missing"}
    assert "bmad-agent-pm" in remedies["prd-not-sharded"]
    assert (
        "prd-<slug>/" in remedies["prd-not-sharded"] and "beside the initiative ticket" in remedies["prd-not-sharded"]
    )
    assert "bmad-agent-architect" in remedies["architecture-not-sharded"]
    assert "architecture-<slug>/" in remedies["architecture-not-sharded"]
    assert "beside the initiative ticket" in remedies["architecture-not-sharded"]
    assert "bmad-agent-po" in remedies["epics-missing"] and "tickets/tickets.toml" in remedies["epics-missing"]
    for remedy in remedies.values():
        for removed in ("bmad-prd", "bmad-architecture", "bmad-create-epics-and-stories"):
            assert removed not in remedy


def test_the_inv3_remedy_is_in_the_message_a_person_reads(tmp_path: Path) -> None:
    """The finding's message carries the same remedy as its evidence, so the v7 route is what is printed."""
    _clean_chain(tmp_path)
    shutil.rmtree(_initiative_folder(tmp_path, "pyforge-doctor") / "prd-x")
    finding = next(f for f in chain.gather_dream_chain(tmp_path) if f.check == "prd-not-sharded")
    assert str(finding.evidence["remedy"]) in finding.message
    assert "bmad-agent-pm" in finding.message


# --- Clean chain: one OK Finding -----------------------------------------------


def test_clean_chain_reports_ok(tmp_path: Path) -> None:
    _clean_chain(tmp_path)

    findings = chain.gather_dream_chain(tmp_path)

    assert len(findings) == 1
    finding = findings[0]
    assert finding.source is Source.DREAM_CHAIN
    assert finding.check == "dream-chain"
    assert finding.status is DoctorStatus.OK
    assert finding.evidence == {"dreams": 1, "specs": 1}


def test_project_tree_with_no_dreams_dir_still_reports_ok(tmp_path: Path) -> None:
    """A monorepo root that HAS a planning store but no Dreams yet is a real,
    evaluable state -- the confident OK is honest here (contrast with
    ``test_target_with_neither_input_tree_reports_unevaluable_warn``)."""
    _write_sharded_project(tmp_path, "pyforge-doctor")

    findings = chain.gather_dream_chain(tmp_path)

    assert len(findings) == 1
    assert findings[0].status is DoctorStatus.OK
    assert findings[0].evidence == {"dreams": 0, "specs": 0}


def test_target_with_neither_input_tree_reports_unevaluable_warn(
    tmp_path: Path,
) -> None:
    """A target holding neither ``docs/dreams/`` nor a planning store
    (``_bmad-output/program-pyforge/``) is not a monorepo root -- the shape `doctor check`'s own ``path="."``
    default takes when it is run from a SUBDIRECTORY. Claiming "every Dream
    has a Spec" there is a clean bill of health for a question never asked,
    so this must WARN rather than report the vacuous OK (mirrors
    ``sources/ledger.py``'s own honest "cannot be evaluated" WARN)."""
    findings = chain.gather_dream_chain(tmp_path)

    assert len(findings) == 1
    finding = findings[0]
    assert finding.source is Source.DREAM_CHAIN
    assert finding.check == "dream-chain-unevaluable"
    assert finding.status is DoctorStatus.WARN
    assert finding.evidence == {"target": str(tmp_path), "unevaluable": True}


# --- Never raises ---------------------------------------------------------------


def test_non_utf8_dream_frontmatter_surfaces_unparseable_finding(tmp_path: Path) -> None:
    dream = tmp_path / "docs" / "dreams" / "bad.md"
    dream.parent.mkdir(parents=True, exist_ok=True)
    dream.write_bytes(b"---\nowner: doctor\ntitle: caf\xe9\n---\n\nbody\n")

    findings = chain.gather_dream_chain(tmp_path)

    assert findings
    assert all(f.source is Source.DREAM_CHAIN for f in findings)
    unparsed = next(f for f in findings if f.check == "unparseable-frontmatter")
    assert unparsed.status is DoctorStatus.WARN
    assert unparsed.evidence["subject"] == "bad"


def test_non_dict_frontmatter_surfaces_unparseable_finding(tmp_path: Path) -> None:
    """A frontmatter block that parses to a YAML list (structurally valid,
    wrong shape) must surface as ``unparseable-frontmatter``, never silently
    degrade to absent metadata."""
    dream = tmp_path / "docs" / "dreams" / "listlike.md"
    dream.parent.mkdir(parents=True, exist_ok=True)
    dream.write_text("---\n- just\n- a\n- list\n---\n\nbody\n", encoding="utf-8")

    findings = chain.gather_dream_chain(tmp_path)

    unparsed = next(f for f in findings if f.check == "unparseable-frontmatter")
    assert unparsed.status is DoctorStatus.WARN
    assert unparsed.evidence["subject"] == "listlike"


# --- Multi-project isolation: INV-3 -------------------------------------------


def test_multiple_projects_inv3_findings_are_all_reported_independently(
    tmp_path: Path,
) -> None:
    _write_sharded_project(tmp_path, "pyforge-atlas", epics=False)
    _write_sharded_project(tmp_path, "pyforge-warden", epics=False)

    findings = chain.gather_dream_chain(tmp_path)

    epics_findings = [f for f in findings if f.check == "epics-missing"]
    assert {f.evidence["subject"] for f in epics_findings} == {
        "pyforge-atlas",
        "pyforge-warden",
    }


def test_one_unevaluable_project_does_not_hide_another_projects_real_fail(
    tmp_path: Path,
    monkeypatch,
) -> None:
    """One initiative whose INV-3 check raises (``pyforge-warden``, which the
    roster lists AFTER the good one) must not discard a DIFFERENT, well-formed
    initiative's real INV-3 FAIL -- the isolation Design Notes calls for,
    structured in from the first draft rather than rediscovered across review
    passes (mirrors ``sources/board.py``'s own
    ``test_a_project_that_cannot_be_evaluated_at_all_warns_without_hiding_others``)."""
    _write_sharded_project(tmp_path, "pyforge-atlas", epics=False)  # real epics-missing
    _write_sharded_project(tmp_path, "pyforge-warden", prd=False, architecture=False, epics=False)

    real = chain._check_initiative_sharded

    def _explode(target, initiative, findings):
        if initiative == "warden":
            raise RuntimeError("unanticipated shape")
        return real(target, initiative, findings)

    monkeypatch.setattr(chain, "_check_initiative_sharded", _explode)

    findings = chain.gather_dream_chain(tmp_path)

    by_check = {f.check: f for f in findings}
    assert "epics-missing" in by_check, f"one project's failure hid another's real FAIL: {[f.check for f in findings]}"
    assert by_check["epics-missing"].status is DoctorStatus.FAIL
    warn = by_check["dream-chain-unevaluable"]
    assert warn.status is DoctorStatus.WARN
    assert warn.evidence["subject"] == "pyforge-warden"


def test_non_string_dream_title_does_not_hide_another_dreams_real_fail(
    tmp_path: Path,
) -> None:
    """``title:`` with no value parses to YAML ``null`` and ``title: 2026`` to
    an ``int``; both reach ``_normalize_title``'s ``.lower()`` in
    ``_check_dream_chain``'s satellite loop -- which runs over ALREADY-
    COLLECTED in-memory data and so sits outside every per-unit try/except in
    the module. Reproduced live during review: the ``AttributeError`` escaped
    to ``degrade_on_exception`` and replaced an unrelated Dream's real
    ``dream-without-spec`` FAIL with one vacuous WARN. The loop only runs at
    all when some Spec carries a ``## Satellite:`` heading, so the fixture
    below needs one. Regression: the real FAILs now survive."""
    _write_dream(tmp_path, "orphan", "doctor")  # real dream-without-spec FAIL
    (tmp_path / "docs" / "dreams" / "nulltitle.md").write_text(
        "---\nowner: doctor\nstatus: draft\ntitle:\n---\n\nbody\n", encoding="utf-8"
    )
    (tmp_path / "docs" / "dreams" / "inttitle.md").write_text(
        "---\nowner: doctor\nstatus: draft\ntitle: 2026\n---\n\nbody\n",
        encoding="utf-8",
    )
    _write_dream(tmp_path, "host", "doctor")
    _write_spec(
        tmp_path,
        "pyforge-doctor",
        "spec-host",
        owner_dream="host",
        satellite="Some Other Dream",
    )
    _write_sharded_project(tmp_path, "pyforge-doctor")

    findings = chain.gather_dream_chain(tmp_path)

    subjects = {f.evidence["subject"] for f in findings if f.check == "dream-without-spec"}
    assert "orphan" in subjects, (
        f"a non-string Dream title collapsed every real finding: {[(f.check, f.status) for f in findings]}"
    )
    # The two malformed-title Dreams are themselves spec-less, so they FAIL
    # on their own merits -- what matters is that they FAIL rather than crash.
    assert {"nulltitle", "inttitle"} <= subjects


def test_one_malformed_spec_does_not_hide_another_specs_real_fail(
    tmp_path: Path,
) -> None:
    """A Spec whose ``owner-dream:`` value in its initiative ticket is written
    as a YAML list (a plausible typo next to the legitimately-list-shaped
    ``covers-dreams:``) parses cleanly via ``yaml.safe_load`` and then raises
    ``AttributeError`` out of ``_spec_entry``'s own ``.split("/")`` call --
    reproduced live during review, where this collapsed a well-formed,
    unrelated Dream's real ``dream-without-spec`` FAIL behind one vacuous
    WARN. Regression for that fix: the malformed spec now degrades to its own
    WARN while the real FAIL for the untouched Dream survives in the same
    run."""
    _write_dream(tmp_path, "orphan", "doctor")  # real dream-without-spec FAIL
    _write_sharded_project(tmp_path, "pyforge-doctor")
    _write_raw_spec(tmp_path, "pyforge-doctor", "spec-malformed", owner_dream=["docs/dreams/foo.md"])

    findings = chain.gather_dream_chain(tmp_path)

    by_check = {f.check: f for f in findings}
    assert "dream-without-spec" in by_check, (
        f"the malformed spec hid the unrelated dream's real FAIL: {[f.check for f in findings]}"
    )
    assert by_check["dream-without-spec"].status is DoctorStatus.FAIL
    assert by_check["dream-without-spec"].evidence["subject"] == "orphan"
    warn = by_check["dream-chain-unevaluable"]
    assert warn.status is DoctorStatus.WARN
    assert warn.evidence["subject"] == "spec-malformed"


# --- Unreadable input directories ------------------------------------------------
#
# `Path.glob` swallows `OSError` mid-traversal and yields nothing, so an
# unreadable input directory used to be indistinguishable from an empty one --
# and "empty" reads as a clean chain. These pin the honest degradation.


def test_unreadable_dreams_dir_is_unevaluable_not_a_clean_chain(
    tmp_path: Path,
) -> None:
    """``chmod 000 docs/dreams/`` must not read as "there are no Dreams", which
    the confident OK would then report as a clean chain. Reproduced during
    review: a real ``dream-without-spec`` FAIL vanished behind ``dream-chain
    ok``."""
    _write_dream(tmp_path, "orphan", "doctor")
    _write_sharded_project(tmp_path, "pyforge-doctor")
    dreams_dir = tmp_path / "docs" / "dreams"
    dreams_dir.chmod(0o000)
    try:
        findings = chain.gather_dream_chain(tmp_path)
    finally:
        dreams_dir.chmod(0o755)

    # The whole-gather `degrade_on_exception` fallback keeps `check` at the
    # source's own label, so the OK is told apart by STATUS, not by name.
    assert not any(f.status is DoctorStatus.OK for f in findings), (
        f"an unreadable dreams/ was reported as a clean chain: {findings}"
    )
    assert [f.status for f in findings] == [DoctorStatus.WARN]
    assert "PermissionError" in findings[0].message


def test_one_projects_unlistable_specs_dir_does_not_hide_another_projects_finding(
    tmp_path: Path,
) -> None:
    """An unreadable initiative ticket (the file that names the initiative's
    Specs) degrades to a WARN naming THAT project only -- it must neither
    silently read as "this project has no Specs" (which INV-1 would report as
    its Dreams being spec-less) nor discard another project's real finding."""
    _write_dream(tmp_path, "orphan", "doctor")
    _write_sharded_project(tmp_path, "pyforge-doctor")
    _write_sharded_project(tmp_path, "pyforge-mason")
    blind = _ticket_path(tmp_path, "pyforge-mason")
    blind.chmod(0o000)
    try:
        findings = chain.gather_dream_chain(tmp_path)
    finally:
        blind.chmod(0o644)

    by_check = {f.check: f for f in findings}
    assert "dream-without-spec" in by_check, (
        f"one project's unreadable specs/ hid an unrelated real FAIL: {[f.check for f in findings]}"
    )
    warn = by_check["dream-chain-unevaluable"]
    assert warn.status is DoctorStatus.WARN
    assert "pyforge-mason" in warn.message


def test_empty_dreams_dir_with_no_project_tree_is_unevaluable(
    tmp_path: Path,
) -> None:
    """The unevaluable guard tests what was COLLECTED, not merely whether both
    directories exist: a present-but-empty ``docs/dreams/`` alongside no
    projects tree passed the old both-must-be-missing test and still produced
    the confident OK, asserting "every project uses the sharded planning tree"
    about zero projects."""
    (tmp_path / "docs" / "dreams").mkdir(parents=True)
    (tmp_path / "docs" / "dreams" / "README.md").write_text("x\n", encoding="utf-8")

    findings = chain.gather_dream_chain(tmp_path)

    assert [f.check for f in findings] == ["dream-chain-unevaluable"]
    assert findings[0].status is DoctorStatus.WARN
    assert findings[0].source is Source.DREAM_CHAIN


# --- Ported branches that survived mutation (review pass 4) -----------------------
#
# Each test below pins a ported branch that the suite did NOT previously kill
# under mutation, which the story's own Acceptance Criteria require ("a
# mutation of that invariant's branch makes the corresponding test fail").
# Every one was mutation-confirmed when written.


def test_guild_spec_is_collected_from_docs_governance(tmp_path: Path) -> None:
    """The REAL governance-Spec location -- the guild's initiative ticket,
    which names the four governance Specs, not a station's.

    ``_collect_specs`` must read the ninth initiative along with the eight
    stations': the two existing guild tests assert only the ABSENCE of a
    finding, which a never-collected Spec satisfies trivially. A gather that
    skipped the guild's initiative left them green.

    The roster is written in ``docs/governance/`` (where it still lives), the
    Spec in the guild's initiative -- through ``_write_spec``'s
    ``docs/governance`` project, which stands for it."""
    _write_roster(tmp_path)
    _write_dream(tmp_path, "pyforge-charter", "guild")
    _write_spec(tmp_path, "docs/governance", "spec-pyforge-charter", owner_dream="pyforge-charter")

    findings = chain.gather_dream_chain(tmp_path)

    assert [f.check for f in findings] == ["dream-chain"], (
        f"the guild Spec in the guild's initiative was not collected: {findings}"
    )


def test_guild_dream_remedy_names_the_flat_governance_path(tmp_path: Path) -> None:
    """``_expected_spec_dir`` names the Dream OWNER's initiative: a guild
    Dream's remedy points at the guild's initiative folder
    (``initiative-pyforge-guild/``), not a station's, and says what to write
    there -- the Spec's ``owner-dream`` frontmatter. Sending guild Dreams a
    station's folder was a wrong remedy no test noticed."""
    _write_dream(tmp_path, "pyforge-charter", "guild")

    findings = chain.gather_dream_chain(tmp_path)

    remedy = next(f for f in findings if f.check == "dream-without-spec").evidence["remedy"]
    home = planning_store.initiative_dir(Path(), "guild").as_posix()
    assert remedy == (
        f"author a Spec under {home}/ (`owner-dream: {{pyforge-charter: docs/dreams/pyforge-charter.md}}`)"
    ), remedy


def test_unlinked_spec_matching_a_dream_slug_is_not_also_dream_without_spec(
    tmp_path: Path,
) -> None:
    """INV-1's slug fallback. The original records why it exists: without it
    a Spec that merely forgot ``owner-dream:`` is counted TWICE -- once as
    ``spec-without-dream-link`` (correct) and again as its Dream being
    spec-less (wrong; the Spec is right there)."""
    _write_dream(tmp_path, "foo", "doctor")
    _write_spec(tmp_path, "pyforge-doctor", "spec-foo")  # no owner-dream

    checks = [f.check for f in chain.gather_dream_chain(tmp_path)]

    assert "spec-without-dream-link" in checks
    assert "dream-without-spec" not in checks, (
        f"an unlinked Spec whose slug matches its Dream was double-counted: {checks}"
    )


def test_satellite_heading_matches_across_punctuation_drift(tmp_path: Path) -> None:
    """``_normalize_title`` lowercases and strips punctuation so a
    consolidating Spec's ``## Satellite:`` heading still matches a Dream's
    own ``title:`` through ordinary wording drift -- the whole point of
    normalizing rather than comparing raw strings. Every existing satellite
    test used titles that matched exactly, so dropping either transform
    changed nothing.

    Note the tolerance is punctuation-and-case only, NOT whitespace: stripping
    a SPACE-DELIMITED hyphen leaves a double space, so ``A - B`` does not
    match ``A B``. This test pins the behaviour that exists, not a wider
    one."""
    _write_dream(tmp_path, "sat", "doctor", title="The Seed (Part 1)")
    _write_dream(tmp_path, "host", "doctor")
    _write_spec(tmp_path, "pyforge-doctor", "spec-host", owner_dream="host", satellite="the SEED part 1")

    subjects = {f.evidence["subject"] for f in chain.gather_dream_chain(tmp_path) if f.check == "dream-without-spec"}

    assert "sat" not in subjects, f"punctuation drift broke satellite matching: {subjects}"


def test_markdown_without_a_leading_frontmatter_fence_is_absent_not_unparseable(
    tmp_path: Path,
) -> None:
    """A complete ``---``/YAML/``---`` block displaced below prose -- no
    leading opener -- is absent metadata, not malformed frontmatter
    (Story 28.1 / CAP-81): ``_frontmatter_parse`` requires the opening
    fence to be LINE-ANCHORED on the very first line of the document, so
    prose preceding a ``---``-delimited block is simply a Dream with no
    recognized frontmatter at all -- same as any other Dream missing it --
    and reports ``dream-without-spec`` (owner unknown) rather than an
    elevated ``unparseable-frontmatter`` WARN.

    Story 28.1's Always clause ("a prose file with a ``---`` rule and no
    leading fence is ``({}, False)``") supersedes the Story 17-1 / FR-144
    pin this exact fixture used to carry. That story's concern -- a
    malformed block must not silently masquerade as ``owner: (none)`` --
    still holds for a block that legitimately OPENS with ``---`` but never
    closes, and for an attempted-but-unbounded opener such as a glued
    ``---title:`` (see ``test_sources_chain_frontmatter_parse.py``); it no
    longer extends to a ``---`` that merely appears somewhere in the body
    with no leading fence."""
    path = tmp_path / "docs" / "dreams" / "nofence.md"
    path.parent.mkdir(parents=True)
    path.write_text(
        "Prose that precedes the fence.\n---\nowner: marshal\nstatus: shipped\n---\n",
        encoding="utf-8",
    )

    findings = chain.gather_dream_chain(tmp_path)
    checks = {f.check for f in findings}

    assert "unparseable-frontmatter" not in checks
    assert "dream-without-spec" in checks
    gap = next(f for f in findings if f.check == "dream-without-spec")
    assert gap.evidence["subject"] == "nofence"
    assert gap.evidence["owner"] == "(none)"


def test_spec_unparseable_frontmatter_does_not_report_spec_without_owner_dream(
    tmp_path: Path,
) -> None:
    """The 2026-07-28 INV-0 incident: unparseable Spec frontmatter must not
    masquerade as a missing ``owner-dream:`` HARD finding. The Specs now live
    in their initiative ticket's frontmatter, so the ticket is the file whose
    frontmatter is a list rather than a mapping; the gather names its project
    in the same ``unparseable-frontmatter`` WARN."""
    _write_dream(tmp_path, "host", "doctor")
    _write_sharded_project(tmp_path, "pyforge-doctor")
    # the kit writes only frontmatter that parses, so the broken ticket is written over the one it built
    _ticket_path(tmp_path, "pyforge-doctor").write_text("---\n- not\n- a\n- mapping\n---\n", encoding="utf-8")

    findings = chain.gather_dream_chain(tmp_path)
    checks = {f.check for f in findings}

    assert "unparseable-frontmatter" in checks
    unparseable = next(f for f in findings if f.check == "unparseable-frontmatter")
    assert unparseable.status is DoctorStatus.WARN
    assert unparseable.evidence["subject"] == "pyforge-doctor"
    assert "spec-without-dream-link" not in checks
    assert "spec-without-owner-dream" not in checks


# --- Unreadable input trees must not discard unrelated findings -------------------


def test_unreadable_dreams_dir_does_not_discard_unrelated_inv3_findings(
    tmp_path: Path,
) -> None:
    """``docs/dreams/`` is not an input to INV-3 at all, so an unreadable one
    must not take INV-3's findings down with it.

    ``_listdir``'s ``PermissionError`` used to escape ``_collect_dreams``
    entirely, past ``_check_dream_chain``, to the outer
    ``degrade_on_exception`` -- reproduced live during review: three real
    ``prd-not-sharded``/``architecture-not-sharded``/``epics-missing`` FAILs
    plus a ``dream-without-spec`` FAIL collapsed into one vacuous WARN. That
    is the story's own AC inverted."""
    _write_dream(tmp_path, "orphan", "doctor")
    _write_sharded_project(tmp_path, "pyforge-mason", prd=False, architecture=False, epics=False)

    dreams_dir = tmp_path / "docs" / "dreams"
    dreams_dir.chmod(0o000)
    try:
        findings = chain.gather_dream_chain(tmp_path)
    finally:
        dreams_dir.chmod(0o755)

    checks = [f.check for f in findings]
    assert "prd-not-sharded" in checks and "epics-missing" in checks, (
        f"an unreadable docs/dreams/ discarded unrelated INV-3 FAILs: {checks}"
    )
    warn = next(f for f in findings if f.check == "dream-chain-unevaluable")
    assert warn.status is DoctorStatus.WARN
    assert "docs/dreams/" in warn.message


def test_unreadable_docs_parent_is_a_warn_not_a_silent_zero(tmp_path: Path) -> None:
    """``Path.is_dir()`` answers ``False`` for an unreadable ANCESTOR, so
    ``chmod 000 docs/`` used to zero every Dream silently and a real
    ``dream-without-spec`` FAIL simply vanished -- no WARN, no trace. The
    ``_listdir`` honesty rule only covered LISTING; ``_is_dir`` extends it to
    the existence probe that decides whether to list."""
    _write_dream(tmp_path, "orphan", "doctor")
    _write_sharded_project(tmp_path, "pyforge-mason")

    docs = tmp_path / "docs"
    docs.chmod(0o000)
    try:
        findings = chain.gather_dream_chain(tmp_path)
    finally:
        docs.chmod(0o755)

    # Named specifically, so a bare "some WARN exists" assertion cannot pass
    # when the Dreams probe silently answers "absent".
    messages = [f.message for f in findings if f.check == "dream-chain-unevaluable"]
    assert any("docs/dreams/" in m for m in messages), (
        f"an unreadable docs/ zeroed the Dreams with no WARN naming them: {messages}"
    )
    assert all(f.status is DoctorStatus.WARN for f in findings)


def test_unreadable_spec_dir_names_the_project_not_the_literal_specs_dir(
    tmp_path: Path,
) -> None:
    """Two projects with unreadable initiative tickets must be tellable
    apart by a machine consumer: ``evidence["subject"]`` names the project,
    not the ticket's file (or, before the move, the literal ``specs``
    directory every project had), which made both WARNs identical."""
    _write_dream(tmp_path, "foo", "doctor")
    tickets = [
        _write_spec(tmp_path, project, "spec-foo", owner_dream="foo") for project in ("pyforge-doctor", "pyforge-mason")
    ]
    for ticket in tickets:
        ticket.chmod(0o000)
    try:
        findings = chain.gather_dream_chain(tmp_path)
    finally:
        for ticket in tickets:
            ticket.chmod(0o644)

    subjects = {f.evidence["subject"] for f in findings if f.check == "dream-chain-unevaluable"}
    assert subjects == {"pyforge-doctor", "pyforge-mason"}, subjects


# === Story 41.1: covers-dreams is read, not iterated =========================


def test_a_bare_covers_dreams_scalar_covers_that_one_dream(tmp_path: Path) -> None:
    """DW-FU-6-6-6: `covers-dreams:` was iterated directly, so a bare scalar
    -- the shape a Spec folding in exactly ONE satellite naturally writes --
    was walked CHARACTER BY CHARACTER. The folded Dream was still reported
    FAIL `dream-without-spec`, a false gating failure, while any
    one-character slug would have been silently marked covered."""
    _write_dream(tmp_path, "satellite-scalar", "doctor")
    _write_dream(tmp_path, "host-scalar", "doctor")
    # The control: a Dream with neither a Spec of its own nor a covering
    # declaration, so this fixture is known to be able to produce the
    # finding the assertion below says is absent.
    _write_dream(tmp_path, "uncovered-scalar", "doctor")
    _write_raw_spec(
        tmp_path,
        "pyforge-doctor",
        "spec-host-scalar",
        owner_dream="docs/dreams/host-scalar.md",
        covers_dreams="docs/dreams/satellite-scalar.md",
    )

    findings = chain.gather_dream_chain(tmp_path)

    without_spec = {f.evidence["subject"] for f in findings if f.check == "dream-without-spec"}
    assert without_spec == {"uncovered-scalar"}


def test_a_covers_dreams_shape_nobody_writes_is_one_warn_not_a_crash(tmp_path: Path) -> None:
    """DW-FU-6-6-6's other half: any OTHER non-list shape RAISES, and
    `_collect_specs`'s own per-spec isolation turns that into one named
    `dream-chain-unevaluable` WARN for that Spec. Guessing at a shape nobody
    writes deliberately is how the character-by-character read happened."""
    _write_dream(tmp_path, "host-mapping", "doctor")
    _write_raw_spec(
        tmp_path,
        "pyforge-doctor",
        "spec-host-mapping",
        owner_dream="docs/dreams/host-mapping.md",
        covers_dreams={"a": 1},
    )

    findings = chain.gather_dream_chain(tmp_path)

    unevaluable = [f for f in findings if f.check == "dream-chain-unevaluable"]
    assert len(unevaluable) == 1, [f.check for f in findings]
    assert unevaluable[0].status is DoctorStatus.WARN
    assert "spec-host-mapping" in unevaluable[0].message
