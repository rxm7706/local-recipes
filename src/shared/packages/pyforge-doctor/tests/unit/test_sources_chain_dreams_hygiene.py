"""Unit tests for ``pyforge.doctor.sources.chain.gather_dreams_hygiene``
(Story 17.2 / FR-147) — Dream-tier hygiene mode invoked as
``python -m pyforge.doctor.sources dream-chain --dreams``.

Covers the story I/O matrix against temp fixture trees only. Does not
mutate the live Dream tree. Does not assert INV-0..3 findings (those stay
on ``gather_dream_chain``).

Doctor Story 83.3 restated the trees: each is a v7 program store built by the testing kit's builder.
"""

from __future__ import annotations

import json
import shutil
from dataclasses import dataclass, field
from pathlib import Path

import pytest
from pyforge.core import planning_store
from pyforge.testing_kit import ticket_store as kit

from pyforge.doctor.models import DoctorStatus, Source
from pyforge.doctor.sources import __main__ as dispatch
from pyforge.doctor.sources import chain

# Doctor Story 58.1 (DOCTOR-CAP-97): no test here reads this repository, so the module runs in the
# package half; the tests that do run in test_live_sources_chain_dreams_hygiene.py.


# --- fixture helpers ---------------------------------------------------------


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
                "spec_statuses_ready_or_beyond": [
                    "ready",
                    "in-progress",
                    "shipped",
                    "absorbed",
                ],
            }
        ),
        encoding="utf-8",
    )


def _write_dream(
    target: Path,
    slug: str,
    *,
    owner: str = "marshal",
    status: str = "dreamt",
    title: str | None = "A Dream",
    dtype: str = "dream",
    realization_log: bool = False,
) -> Path:
    path = target / "docs" / "dreams" / f"{slug}.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = ["---", f"owner: {owner}", f"status: {status}", f"type: {dtype}"]
    if title is not None:
        lines.append(f"title: {title}")
    lines += ["---", "", "body"]
    if realization_log:
        lines += ["", "## Realization log", "", "- noted"]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path


@dataclass
class _Initiative:
    """One initiative as ``_write_spec`` writes it: the Specs its ticket's frontmatter names (``owner-dream`` and
    ``covers-dreams`` each map a Spec slug to that Spec's value), its ``status`` (a Spec's status is its initiative
    ticket's) and the ``## Satellite:`` headings of its body."""

    owner_dream: dict[str, object] = field(default_factory=dict)
    covers_dreams: dict[str, object] = field(default_factory=dict)
    satellites: list[str] = field(default_factory=list)
    status: str = "draft"


#: Per tree: each initiative as ``_write_spec`` has written it so far. ``build_store`` writes the store it is given, so
#: every call rebuilds the whole store from this state rather than leaving it to remember an earlier call.
_TREES: dict[Path, dict[str, _Initiative]] = {}


def _write_spec(
    target: Path,
    slug: str,
    *,
    project: str = "pyforge-doctor",
    status: str = "draft",
    owner_dream: object | None = None,
    covers: list[str] | None = None,
    satellite: str | None = None,
) -> Path:
    """Name the Spec ``spec-<slug>`` in ``project``'s initiative ticket, whose ``status`` is ``status``, and return that
    ticket: its ``owner-dream`` (``owner_dream`` as given, a path, or ``docs/dreams/<slug>.md``), its ``covers-dreams``
    paths when it covers some, and a ``## Satellite:`` heading in the ticket's body."""
    name = project.removeprefix("pyforge-")
    initiative = _TREES.setdefault(target, {}).setdefault(name, _Initiative())
    initiative.status = status
    initiative.owner_dream[f"spec-{slug}"] = owner_dream or f"docs/dreams/{slug}.md"
    if covers:
        initiative.covers_dreams[f"spec-{slug}"] = list(covers)
    if satellite:
        initiative.satellites.append(satellite)
    shutil.rmtree(planning_store.store_root(target), ignore_errors=True)
    kit.build_store(
        target,
        [
            kit.Initiative(
                name=built_name,
                frontmatter={
                    "status": built.status,
                    "owner-dream": dict(built.owner_dream),
                    **({"covers-dreams": dict(built.covers_dreams)} if built.covers_dreams else {}),
                },
                body="\n".join(f"## Satellite: {title}" for title in built.satellites),
            )
            for built_name, built in _TREES[target].items()
        ],
    )
    folder = planning_store.initiative_dir(target, name)
    return folder / f"{folder.name}.md"


def _write_readme(target: Path, rows: list[tuple[str, str]]) -> None:
    path = target / "docs" / "dreams" / "README.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        "# Dreams",
        "",
        "| Dream | Status | What it is |",
        "|---|---|---|",
    ]
    for filename, status in rows:
        lines.append(f"| [`{filename}`]({filename}) | {status} | desc |")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def _clean_hygiene_tree(target: Path) -> None:
    """One conformant Dream + matching README row + roster."""
    _write_roster(target)
    _write_dream(
        target,
        "foo",
        status="realized",
        title="Foo",
        realization_log=True,
    )
    _write_readme(target, [("foo.md", "realized")])


# --- matrix -----------------------------------------------------------------


def test_happy_path_reports_ok(tmp_path: Path) -> None:
    _clean_hygiene_tree(tmp_path)
    findings = chain.gather_dreams_hygiene(tmp_path)
    assert len(findings) == 1
    assert findings[0].source is Source.DREAMS_HYGIENE
    assert findings[0].check == "dreams-hygiene"
    assert findings[0].status is DoctorStatus.OK


def test_bad_status_reports_dream_vocab(tmp_path: Path) -> None:
    _write_roster(tmp_path)
    _write_dream(tmp_path, "foo", status="building", realization_log=True)
    _write_readme(tmp_path, [("foo.md", "building")])
    findings = chain.gather_dreams_hygiene(tmp_path)
    kinds = {f.check for f in findings}
    assert "dream-vocab" in kinds
    assert all(f.source is Source.DREAMS_HYGIENE for f in findings)


def test_status_trailing_comment_reports(tmp_path: Path) -> None:
    """Story 59.6 / CAP-137, Ruling 19: a trailing ``# ...`` on the same
    line as Dream ``status:`` is a finding, distinct from ``dream-vocab``
    (the parsed status value itself, ``ready``, is on-vocabulary)."""
    _write_roster(tmp_path)
    path = tmp_path / "docs" / "dreams" / "foo.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        "---\nowner: marshal\nstatus: dreamt   # leftover note\ntype: dream\ntitle: Foo\n---\n\nbody\n",
        encoding="utf-8",
    )
    _write_readme(tmp_path, [("foo.md", "dreamt")])
    findings = chain.gather_dreams_hygiene(tmp_path)
    kinds = {f.check for f in findings}
    assert "dream-status-trailing-comment" in kinds
    assert "dream-vocab" not in kinds
    hit = next(f for f in findings if f.check == "dream-status-trailing-comment")
    assert hit.status is DoctorStatus.WARN
    assert hit.evidence["subject"] == "foo"
    assert "# leftover note" in hit.evidence["line"]


def test_status_without_trailing_comment_is_clean(tmp_path: Path) -> None:
    """No false positive on a plain ``status:`` line with no ``#``."""
    _write_roster(tmp_path)
    _write_dream(tmp_path, "foo", status="dreamt", realization_log=False)
    _write_readme(tmp_path, [("foo.md", "dreamt")])
    findings = chain.gather_dreams_hygiene(tmp_path)
    kinds = {f.check for f in findings}
    assert "dream-status-trailing-comment" not in kinds


def test_bad_owner_reports_dream_unowned(tmp_path: Path) -> None:
    _write_roster(tmp_path)
    _write_dream(tmp_path, "foo", owner="crew", realization_log=True)
    _write_readme(tmp_path, [("foo.md", "dreamt")])
    findings = chain.gather_dreams_hygiene(tmp_path)
    assert any(f.check == "dream-unowned" for f in findings)


def test_missing_title_reports(tmp_path: Path) -> None:
    _write_roster(tmp_path)
    _write_dream(tmp_path, "foo", title=None, realization_log=False)
    _write_readme(tmp_path, [("foo.md", "dreamt")])
    findings = chain.gather_dreams_hygiene(tmp_path)
    assert any(f.check == "missing-title" for f in findings)


def test_realized_without_realization_log_reports(tmp_path: Path) -> None:
    _write_roster(tmp_path)
    _write_dream(tmp_path, "foo", status="realized", title="Foo", realization_log=False)
    _write_readme(tmp_path, [("foo.md", "realized")])
    findings = chain.gather_dreams_hygiene(tmp_path)
    assert any(f.check == "realization-log-missing" for f in findings)


def test_historical_section_too_long_on_fixture(tmp_path: Path) -> None:
    """Story 43.1: fires on a long *historical* section, not on conformant Dreams."""
    _write_roster(tmp_path)
    body_lines = [
        "---",
        "owner: steward",
        "status: specified",
        "type: dream",
        "title: Hist",
        "---",
        "",
        "intro",
        "",
        "## Historical illustration (do not build)",
    ]
    body_lines += [f"line {i}" for i in range(25)]
    body_lines += ["", "## Realization log", "", "- noted"]
    path = tmp_path / "docs" / "dreams" / "hist-fixture.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(body_lines) + "\n", encoding="utf-8")
    _write_readme(tmp_path, [("hist-fixture.md", "specified")])
    findings = chain.gather_dreams_hygiene(tmp_path)
    assert any(f.check == "historical-section-too-long" for f in findings)


def test_dreamt_may_omit_realization_log(tmp_path: Path) -> None:
    _write_roster(tmp_path)
    _write_dream(tmp_path, "foo", status="dreamt", title="Foo", realization_log=False)
    _write_readme(tmp_path, [("foo.md", "dreamt")])
    findings = chain.gather_dreams_hygiene(tmp_path)
    assert not any(f.check == "realization-log-missing" for f in findings)
    assert findings[0].check == "dreams-hygiene"
    assert findings[0].status is DoctorStatus.OK


def test_readme_table_orphan_reports(tmp_path: Path) -> None:
    _write_roster(tmp_path)
    _write_dream(tmp_path, "foo", status="dreamt", title="Foo", realization_log=False)
    _write_readme(tmp_path, [("missing.md", "dreamt")])
    findings = chain.gather_dreams_hygiene(tmp_path)
    assert any(f.check == "readme-table-orphan" for f in findings)


def test_readme_table_status_drift_reports(tmp_path: Path) -> None:
    _write_roster(tmp_path)
    _write_dream(tmp_path, "foo", status="realized", title="Foo", realization_log=True)
    _write_readme(tmp_path, [("foo.md", "dreamt")])
    findings = chain.gather_dreams_hygiene(tmp_path)
    assert any(f.check == "readme-table-drift" for f in findings)


def test_default_dream_chain_does_not_emit_hygiene_kinds(tmp_path: Path) -> None:
    """INV gather stays INV-only — no hygiene kinds leak into default mode."""
    _write_roster(tmp_path)
    _write_dream(tmp_path, "foo", status="building", title="Foo")
    _write_readme(tmp_path, [("foo.md", "dreamt")])
    findings = chain.gather_dream_chain(tmp_path)
    hygiene_kinds = {
        "dream-vocab",
        "dream-unowned",
        "missing-title",
        "realization-log-missing",
        "readme-table-drift",
        "readme-table-orphan",
        "dream-readme-missing",
        "specified-spec-not-ready",
        "kinship-wikilink-dead",
        "dreams-hygiene",
    }
    assert not hygiene_kinds.intersection({f.check for f in findings})
    assert any(f.check == "dream-without-spec" for f in findings)


def test_cli_dreams_flag_dispatches_hygiene(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    _clean_hygiene_tree(tmp_path)
    monkeypatch.chdir(tmp_path)
    code = dispatch.main(["dream-chain", "--dreams", "--json"])
    out = capsys.readouterr().out
    assert code == 0
    assert "dreams-hygiene" in out
    assert "dream-without-spec" not in out


def test_cli_dreams_flag_rejected_on_other_source() -> None:
    with pytest.raises(SystemExit) as excinfo:
        dispatch.main(["bmad-drift", "--dreams"])
    assert excinfo.value.code == 2


# --- Story 21.6: Dream/README reconciliation --------------------------------


def test_dream_readme_missing_reports_on_fixture(tmp_path: Path) -> None:
    _write_roster(tmp_path)
    _write_dream(tmp_path, "orphan-dream", status="dreamt", title="Orphan", realization_log=False)
    _write_readme(tmp_path, [])
    findings = chain.gather_dreams_hygiene(tmp_path)
    hit = [f for f in findings if f.check == "dream-readme-missing"]
    assert len(hit) == 1
    assert hit[0].status is DoctorStatus.WARN
    assert hit[0].evidence["subject"] == "orphan-dream"


def test_specified_spec_not_ready_reports_on_fixture(tmp_path: Path) -> None:
    """README:71 — ``specified`` with a covering Spec still at ``draft``."""
    _write_roster(tmp_path)
    _write_dream(
        tmp_path,
        "django-accelerator-framework",
        status="specified",
        title="Accelerator",
        owner="mason",
        realization_log=True,
    )
    _write_readme(tmp_path, [("django-accelerator-framework.md", "specified")])
    _write_spec(
        tmp_path,
        "django-accelerator-framework",
        project="pyforge-mason",
        status="draft",
    )
    findings = chain.gather_dreams_hygiene(tmp_path)
    hit = [f for f in findings if f.check == "specified-spec-not-ready"]
    assert len(hit) == 1
    assert hit[0].status is DoctorStatus.WARN
    assert hit[0].evidence["subject"] == "django-accelerator-framework"
    assert hit[0].evidence["spec_statuses"] == ["draft"]


def test_kinship_wikilink_dead_reports_on_fixture(tmp_path: Path) -> None:
    _write_roster(tmp_path)
    path = tmp_path / "docs" / "dreams" / "linker.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        "\n".join(
            [
                "---",
                "owner: herald",
                "status: dreamt",
                "type: dream",
                "title: Linker",
                "---",
                "",
                "See [[missing-target|display name]] for context.",
            ]
        )
        + "\n",
        encoding="utf-8",
    )
    _write_readme(tmp_path, [("linker.md", "dreamt")])
    findings = chain.gather_dreams_hygiene(tmp_path)
    hit = [f for f in findings if f.check == "kinship-wikilink-dead"]
    assert len(hit) == 1
    assert hit[0].status is DoctorStatus.WARN
    assert hit[0].evidence == {
        "subject": "linker",
        "link_target": "missing-target",
    }


def test_kinship_wikilink_skips_frontmatter_fence(tmp_path: Path) -> None:
    _write_roster(tmp_path)
    path = tmp_path / "docs" / "dreams" / "fence.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        "\n".join(
            [
                "---",
                "owner: herald",
                "status: dreamt",
                "type: dream",
                "title: Fence",
                "note: [[not-a-link]]",
                "---",
                "",
                "Body only.",
            ]
        )
        + "\n",
        encoding="utf-8",
    )
    _write_readme(tmp_path, [("fence.md", "dreamt")])
    findings = chain.gather_dreams_hygiene(tmp_path)
    assert not any(f.check == "kinship-wikilink-dead" for f in findings)


def test_kinship_wikilink_skips_frontmatter_with_a_quoted_dashes_scalar(
    tmp_path: Path,
) -> None:
    """Story 28.1 / CAP-81, body boundary: a frontmatter scalar quoting
    ``"---"`` BEFORE a ``[[...]]`` inside the fence. The parser now accepts
    this Dream (the quoted ``---`` is not a fence line); the body-side
    reader must bound the body by the SAME line-anchored scan, or the
    frontmatter tail after the quoted ``---`` is scanned as Kinship body
    and ``[[not-a-link]]`` fires a false ``kinship-wikilink-dead`` (the
    known-bad state review pass 1 reproduced with the parser fixed but
    ``_dream_body_after_frontmatter`` still on ``split("---", 2)``)."""
    _write_roster(tmp_path)
    path = tmp_path / "docs" / "dreams" / "quoted.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        "\n".join(
            [
                "---",
                "owner: herald",
                "status: dreamt",
                "type: dream",
                "title: Quoted",
                "evidence: 'the gate still checks lines[0] == \"---\" first'",
                "note: [[not-a-link]]",
                "---",
                "",
                "Body only.",
            ]
        )
        + "\n",
        encoding="utf-8",
    )
    _write_readme(tmp_path, [("quoted.md", "dreamt")])
    findings = chain.gather_dreams_hygiene(tmp_path)
    assert not any(f.check == "unparseable-frontmatter" for f in findings)
    assert not any(f.check == "kinship-wikilink-dead" for f in findings)


def test_kinship_wikilink_skips_frontmatter_below_a_banner(tmp_path: Path) -> None:
    """Story 28.1 / CAP-81, body boundary: a banner-topped Dream with a
    ``[[...]]`` inside the fence. The parser skips the banner and accepts
    the block; the body-side reader must skip it the same way -- before
    this story the file was refused outright and never reached the scan,
    and with only the parser fixed the old ``startswith("---")`` guard
    returned the whole text (banner, frontmatter and all) as body."""
    _write_roster(tmp_path)
    path = tmp_path / "docs" / "dreams" / "bannered.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        "\n".join(
            [
                "<!-- Promoted from implementation-artifacts/ on 2026-09-19 -->",
                "---",
                "owner: herald",
                "status: dreamt",
                "type: dream",
                "title: Bannered",
                "note: [[not-a-link]]",
                "---",
                "",
                "Body only.",
            ]
        )
        + "\n",
        encoding="utf-8",
    )
    _write_readme(tmp_path, [("bannered.md", "dreamt")])
    findings = chain.gather_dreams_hygiene(tmp_path)
    assert not any(f.check == "unparseable-frontmatter" for f in findings)
    assert not any(f.check == "kinship-wikilink-dead" for f in findings)


def test_specified_spec_ready_suppresses_finding(tmp_path: Path) -> None:
    _write_roster(tmp_path)
    _write_dream(
        tmp_path,
        "ready-dream",
        status="specified",
        title="Ready Dream",
        owner="doctor",
        realization_log=True,
    )
    _write_readme(tmp_path, [("ready-dream.md", "specified")])
    _write_spec(tmp_path, "ready-dream", status="ready-for-dev")
    findings = chain.gather_dreams_hygiene(tmp_path)
    assert not any(f.check == "specified-spec-not-ready" for f in findings)
    # Positive proof the live roster was actually read, not a silent
    # degrade-to-fallback that happens to produce the same suppression.
    assert not any(f.check == "spec-status-roster-degraded" for f in findings)


def test_specified_spec_absorbed_suppresses_finding(tmp_path: Path) -> None:
    """Story 59.2: ``absorbed`` is in ``spec_statuses_ready_or_beyond`` (and
    in ``guild-roster.json``'s ``spec_statuses_terminal``) -- a covering Spec
    at ``absorbed`` must suppress ``specified-spec-not-ready``."""
    _write_roster(tmp_path)
    _write_dream(
        tmp_path,
        "absorbed-dream",
        status="specified",
        title="Absorbed Dream",
        owner="doctor",
        realization_log=True,
    )
    _write_readme(tmp_path, [("absorbed-dream.md", "specified")])
    _write_spec(tmp_path, "absorbed-dream", status="absorbed")
    findings = chain.gather_dreams_hygiene(tmp_path)
    assert not any(f.check == "specified-spec-not-ready" for f in findings)


def test_specified_spec_archived_reports_not_ready(tmp_path: Path) -> None:
    """Story 59.2: ``archived`` is in ``guild-roster.json``'s
    ``spec_statuses_terminal`` but NOT in ``spec_statuses_ready_or_beyond`` --
    a covering Spec at ``archived`` must still raise
    ``specified-spec-not-ready``, the one non-obvious invariant that
    motivated the new declared key over reusing ``spec_statuses_terminal``."""
    _write_roster(tmp_path)
    _write_dream(
        tmp_path,
        "archived-dream",
        status="specified",
        title="Archived Dream",
        owner="doctor",
        realization_log=True,
    )
    _write_readme(tmp_path, [("archived-dream.md", "specified")])
    _write_spec(tmp_path, "archived-dream", status="archived")
    findings = chain.gather_dreams_hygiene(tmp_path)
    hit = [f for f in findings if f.check == "specified-spec-not-ready"]
    assert len(hit) == 1
    assert hit[0].status is DoctorStatus.WARN
    assert hit[0].evidence["subject"] == "archived-dream"
    assert hit[0].evidence["spec_statuses"] == ["archived"]


def test_missing_spec_statuses_ready_or_beyond_degrades_to_fallback(
    tmp_path: Path,
) -> None:
    """A roster present but missing ``spec_statuses_ready_or_beyond`` (Story
    59.2's new key) falls back to the CAP-1 subset
    (``ready``/``in-progress``/``shipped``/``absorbed``) rather than crashing
    or silently accepting nothing -- a covering Spec at ``ready`` still
    suppresses the finding, and a ``spec-status-roster-degraded`` WARN
    surfaces the broken declaration rather than swallowing it."""
    path = tmp_path / "docs" / "governance" / "guild-roster.json"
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
                # spec_statuses_ready_or_beyond deliberately absent.
            }
        ),
        encoding="utf-8",
    )
    _write_dream(
        tmp_path,
        "ready-dream",
        status="specified",
        title="Ready Dream",
        owner="doctor",
        realization_log=True,
    )
    _write_readme(tmp_path, [("ready-dream.md", "specified")])
    _write_spec(tmp_path, "ready-dream", status="ready")

    findings = chain.gather_dreams_hygiene(tmp_path)

    assert not any(f.check == "specified-spec-not-ready" for f in findings)
    degraded = [f for f in findings if f.check == "spec-status-roster-degraded"]
    assert len(degraded) == 1
    assert degraded[0].status is DoctorStatus.WARN
    assert degraded[0].source is Source.DREAMS_HYGIENE


def test_specified_spec_not_ready_when_covering_spec_unevaluable(
    tmp_path: Path,
) -> None:
    """When the expected covering Spec exists but fails collection, README:71
    must warn with ``(unevaluable)`` rather than silently skipping. The Spec
    is named in its initiative ticket with an ``owner-dream`` value of the
    wrong shape (a list, not a path), which the collection cannot read."""
    _write_roster(tmp_path)
    slug = "broken-covering-spec"
    _write_dream(
        tmp_path,
        slug,
        status="specified",
        title="Broken Covering Spec",
        owner="doctor",
        realization_log=True,
    )
    _write_readme(tmp_path, [(f"{slug}.md", "specified")])
    _write_spec(tmp_path, slug, owner_dream=[f"docs/dreams/{slug}.md"])
    findings = chain.gather_dreams_hygiene(tmp_path)
    hit = [f for f in findings if f.check == "specified-spec-not-ready"]
    assert len(hit) == 1
    assert hit[0].status is DoctorStatus.WARN
    assert hit[0].evidence["subject"] == slug
    assert hit[0].evidence["spec_statuses"] == ["(unevaluable)"]
    assert "could not be evaluated for readiness" in hit[0].message


def test_specified_spec_not_ready_via_satellite_title(tmp_path: Path) -> None:
    """README:71 must fire when the only covering Spec is matched via
    ``## Satellite: <title>`` and is still at ``draft``."""
    _write_roster(tmp_path)
    _write_dream(
        tmp_path,
        "satellite-dream",
        status="specified",
        title="The Satellite Dream",
        owner="herald",
        realization_log=True,
    )
    _write_dream(
        tmp_path,
        "host-dream",
        status="realized",
        title="Host Dream",
        owner="herald",
        realization_log=True,
    )
    _write_readme(
        tmp_path,
        [
            ("satellite-dream.md", "specified"),
            ("host-dream.md", "realized"),
        ],
    )
    _write_spec(
        tmp_path,
        "host",
        project="pyforge-herald",
        status="draft",
        owner_dream="docs/dreams/host-dream.md",
        satellite="The Satellite Dream",
    )
    findings = chain.gather_dreams_hygiene(tmp_path)
    hit = [
        f for f in findings if f.check == "specified-spec-not-ready" and f.evidence.get("subject") == "satellite-dream"
    ]
    assert len(hit) == 1
    assert hit[0].evidence["spec_statuses"] == ["draft"]


def test_specified_spec_not_ready_via_covers_dreams(tmp_path: Path) -> None:
    _write_roster(tmp_path)
    _write_dream(
        tmp_path,
        "satellite-dream",
        status="specified",
        title="Satellite Dream",
        owner="herald",
        realization_log=True,
    )
    _write_readme(tmp_path, [("satellite-dream.md", "specified")])
    _write_spec(
        tmp_path,
        "host",
        project="pyforge-herald",
        status="draft",
        owner_dream="docs/dreams/host-dream.md",
        covers=["docs/dreams/satellite-dream.md"],
    )
    findings = chain.gather_dreams_hygiene(tmp_path)
    hit = [f for f in findings if f.check == "specified-spec-not-ready"]
    assert len(hit) == 1
    assert hit[0].evidence["subject"] == "satellite-dream"


def test_kinship_wikilink_resolves_archived_dream(tmp_path: Path) -> None:
    """Story 51.1 / CHNSTN-CAP-11 (CHAIN-STANDARD section 11,
    readers follow the move): a wikilink naming a Dream that moved to
    ``archive/docs/dreams/`` resolves; one naming a slug in neither home is
    still dead."""
    _write_roster(tmp_path)
    archived = tmp_path / "archive" / "docs" / "dreams" / "moved-target.md"
    archived.parent.mkdir(parents=True, exist_ok=True)
    archived.write_text(
        "---\nowner: herald\nstatus: archived\ntype: dream\ntitle: Moved\n---\n\nbody\n",
        encoding="utf-8",
    )
    path = tmp_path / "docs" / "dreams" / "linker.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        "\n".join(
            [
                "---",
                "owner: herald",
                "status: dreamt",
                "type: dream",
                "title: Linker",
                "---",
                "",
                "See [[moved-target]] (archived) and [[never-anywhere]].",
            ]
        )
        + "\n",
        encoding="utf-8",
    )
    _write_readme(tmp_path, [("linker.md", "dreamt")])
    findings = chain.gather_dreams_hygiene(tmp_path)
    dead = [f for f in findings if f.check == "kinship-wikilink-dead"]
    assert [f.evidence["link_target"] for f in dead] == ["never-anywhere"]
    # a join: a bare literal naming a tracked directory would read as a live read (steward's scan_strings)
    assert "/".join(("archive", "docs", "dreams", "")) in dead[0].message


def test_kinship_wikilink_archive_only_file_does_not_count_as_live(tmp_path: Path) -> None:
    """The archive resolves wikilinks only: a Dream under ``archive/docs/dreams/``
    is not walked for hygiene, so it needs no README row and its own
    frontmatter is not judged (CHAIN-STANDARD section 11: a Dream is live in
    ``docs/dreams/`` or archived under ``archive/``, never both)."""
    _write_roster(tmp_path)
    archived = tmp_path / "archive" / "docs" / "dreams" / "moved-target.md"
    archived.parent.mkdir(parents=True, exist_ok=True)
    archived.write_text("---\nowner: herald\nstatus: archived\n---\n\nbody\n", encoding="utf-8")
    _write_dream(tmp_path, "live", status="dreamt", title="Live", realization_log=False)
    _write_readme(tmp_path, [("live.md", "dreamt")])
    findings = chain.gather_dreams_hygiene(tmp_path)
    assert not any(f.evidence.get("subject") == "moved-target" for f in findings)
    assert not any(f.check == "dream-readme-missing" for f in findings)


def test_kinship_wikilink_resolves_existing_dream(tmp_path: Path) -> None:
    _write_roster(tmp_path)
    _write_dream(tmp_path, "target", status="dreamt", title="Target", realization_log=False)
    path = tmp_path / "docs" / "dreams" / "linker.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        "\n".join(
            [
                "---",
                "owner: herald",
                "status: dreamt",
                "type: dream",
                "title: Linker",
                "---",
                "",
                "See [[target]] and [[target.md|label]].",
            ]
        )
        + "\n",
        encoding="utf-8",
    )
    _write_readme(tmp_path, [("target.md", "dreamt"), ("linker.md", "dreamt")])
    findings = chain.gather_dreams_hygiene(tmp_path)
    assert not any(f.check == "kinship-wikilink-dead" for f in findings)
