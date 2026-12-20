"""Unit tests for ``pyforge.doctor.sources.chain.gather_deferred_work``
(Story 6.6) -- covers every row of the spec's I/O & Edge-Case Matrix that
belongs to Tier-3/tracked-ledger durability against REAL tmp fixture trees,
mirroring ``test_sources_ledger.py``'s own real-fixture discipline.

Every kind below was independently verified, during development, to actually
FIRE its own dedicated test: temporarily removing that finding's
``findings.append(...)`` branch in
``sources/chain.py::_check_project_deferred_work`` and re-running the single
test made it fail. That verification is not re-encoded as a permanent
mutation here -- see the story spec's own Tasks & Acceptance for the
requirement.
"""

from __future__ import annotations

import json
import re
import shutil
from datetime import date, timedelta
from pathlib import Path

import pytest
from pyforge.testing_kit import ticket_store as kit

from pyforge.doctor.models import UNEVALUABLE_EVIDENCE_KEY, DoctorStatus, Source
from pyforge.doctor.sources import chain, store

# Doctor Story 58.1 (DOCTOR-CAP-97): no test here reads this repository, so the module runs in the
# package half; the tests that do run in test_live_sources_chain_deferred_work.py.


def test_nine_plain_headers_do_not_swallow_the_following_bullet() -> None:
    """DW-doctor-58-1-1: nine plain headers, then a headerless bullet, from a tracked fixture."""
    path = Path(__file__).resolve().parents[1] / "fixtures" / "chain" / "nine-plain-headers.md"
    entries = sorted(chain.classify_tier3_entries(path), key=lambda e: e.start_line)
    plain_ids = {f"DW-{n}" for n in range(1, 10)}
    found = {e.id for e in entries if e.shape is chain.Tier3Shape.IDENTIFIED_PLAIN and e.id in plain_ids}
    assert found == plain_ids
    for entry in entries:
        if entry.shape is chain.Tier3Shape.IDENTIFIED_PLAIN and entry.id in plain_ids:
            following = next(item for item in entries if item.start_line > entry.end_line)
            assert following.id is None
            assert following.shape is chain.Tier3Shape.LEGACY_FLAT


# --- fixture helpers ---------------------------------------------------------


@pytest.fixture(autouse=True)
def _empty_planning_store(tmp_path: Path) -> None:
    """Doctor Story 83.6: the follow-up-review check of ``deferred-work`` reads the ticket tree, and a tree with no
    planning store is its unevaluable WARN. Each case here judges something else, so its tree holds an empty store
    (one initiative, no epic) built by the testing kit; the follow-up cases build their own over it."""
    kit.build_store(tmp_path, (kit.Initiative(name="doctor", epics=()),))


#: Doctor Story 83.7: each fixture project of these cases is a station of the planning store: its ledger is the
#: station initiative's ``deferred-work-ledger.md`` and its Tier-3 file the station's ``deferred-work.md``, both where
#: the store adapter puts them, and a finding names it ``pyforge-<station>``.
_STATION = {
    "proj": "doctor",
    "alpha": "atlas",
    "beta": "herald",
    "good": "marshal",
    "other": "steward",
    "zbroken": "warden",
}


def _label(project: str) -> str:
    return store.project_slug(_STATION[project])


def _project_dir(target: Path, project: str) -> Path:
    """The station's initiative folder, made here: the store lists an initiative by its folder."""
    path = target / store.initiative_rel(_STATION[project])
    path.mkdir(parents=True, exist_ok=True)
    return path


def _tier3_path(target: Path, project: str) -> Path:
    _project_dir(target, project)
    return store.tier3_deferred_work(target, _STATION[project])


def _tracked_path(target: Path, project: str) -> Path:
    _project_dir(target, project)
    return store.deferred_work_ledger_path(target, _STATION[project])


def _write_tier3(target: Path, project: str, text: str) -> Path:
    path = _tier3_path(target, project)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def _write_tracked(target: Path, project: str, text: str) -> Path:
    path = _tracked_path(target, project)
    path.write_text(text, encoding="utf-8")
    return path


def _write_baseline(target: Path, data: dict) -> Path:
    """Write the Story 7.2 grandfather baseline (``{project_slug: count}``)
    a test fixture needs so ``gather_deferred_work`` does not degrade to the
    ``no-deferred-work-baseline`` finding -- most tests below are exercising
    something ORTHOGONAL to the baseline itself and want a clean ``{}``."""
    path = target / "scripts" / ".deferred-work-baseline.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data), encoding="utf-8")
    return path


# --- Tier-3-only deferral -------------------------------------------------------


def test_tier3_only_id_reports_fail(tmp_path: Path) -> None:
    _write_tier3(tmp_path, "proj", "## DW-1\nnever promoted\n")
    _write_tracked(tmp_path, "proj", "## DW-other\nstatus: open\n")

    findings = chain.gather_deferred_work(tmp_path)

    kinds = {f.check for f in findings}
    assert "tier3-only-deferral" in kinds
    finding = next(f for f in findings if f.check == "tier3-only-deferral")
    assert finding.source is Source.DEFERRED_WORK
    assert finding.status is DoctorStatus.FAIL
    assert finding.evidence["id"] == "DW-1"
    assert finding.evidence["generic_id"] is True
    assert "a generic id" in finding.message
    # Doctor Story 83.7: the twin is looked for in the initiative's ledger, the Tier-3 file where Tier 3 stays.
    assert finding.evidence["tracked"] == store.deferred_work_ledger_rel("doctor")
    assert finding.evidence["tier3"] == _tier3_path(tmp_path, "proj").relative_to(tmp_path).as_posix()


def test_non_generic_tier3_only_id_carries_no_generic_hint(tmp_path: Path) -> None:
    _write_tier3(tmp_path, "proj", "## DW-story-3-1\nnever promoted\n")
    _write_tracked(tmp_path, "proj", "## DW-other\nstatus: open\n")

    findings = chain.gather_deferred_work(tmp_path)

    finding = next(f for f in findings if f.check == "tier3-only-deferral")
    assert finding.evidence["generic_id"] is False
    assert "a generic id" not in finding.message


def test_promoted_id_reports_no_finding(tmp_path: Path) -> None:
    _write_tier3(tmp_path, "proj", "## DW-1\npromoted already\n")
    _write_tracked(tmp_path, "proj", "## DW-story-1-1\nstatus: open\nDW-1\n")

    findings = chain.gather_deferred_work(tmp_path)

    assert not any(f.check == "tier3-only-deferral" for f in findings)


# --- Content-comparison exemption (2026-08-28) ----------------------------------
#
# Live finding: a Tier-3 entry already reached the tracked ledger by some OTHER
# path (a prior promotion run, a hand-edit) under a DIFFERENT, independently-
# minted id -- an id-only comparison (above) wrongly reports it as missing.
# Two independent signals, mirroring `deferred_work_promote.py`'s own write-side
# collision guard and `frontmatter_deferral_in_tracked`'s own needle search.


def test_tier3_only_id_with_matching_summary_in_tracked_reports_nothing(
    tmp_path: Path,
) -> None:
    """Real shape, confirmed live (pyforge-atlas Tier-3 line 7 vs. its own
    tracked ``DW-A1-6``): a Tier-3 entry's normalized summary already exists
    in the tracked ledger under a completely different id."""
    _write_tier3(
        tmp_path,
        "proj",
        "## DW-1\n- source_spec: `x`\n  summary: The workstation re-lock is blocked.\n",
    )
    _write_tracked(
        tmp_path,
        "proj",
        "## DW-A1-6\nstatus: open\n- source_spec: `x`\n  summary: The workstation re-lock is blocked.\n",
    )

    findings = chain.gather_deferred_work(tmp_path)

    assert not any(f.check == "tier3-only-deferral" for f in findings), findings


def test_tier3_only_id_with_a_different_summary_still_reports_fail(
    tmp_path: Path,
) -> None:
    """The exemption requires a REAL content match -- a merely-present
    ``summary:`` field on both sides, with genuinely different text, must
    not launder every unpromoted entry."""
    _write_tier3(
        tmp_path,
        "proj",
        "## DW-1\n- source_spec: `x`\n  summary: A completely different finding.\n",
    )
    _write_tracked(
        tmp_path,
        "proj",
        "## DW-A1-6\nstatus: open\n- source_spec: `x`\n  summary: The workstation re-lock is blocked.\n",
    )

    findings = chain.gather_deferred_work(tmp_path)

    assert any(f.check == "tier3-only-deferral" for f in findings), findings


def test_tier3_only_id_with_matching_origin_fingerprint_reports_nothing(
    tmp_path: Path,
) -> None:
    """Real shape, confirmed live (pyforge-atlas's own ``DW-10``): a bmad-loop
    harvest-damping entry carries no ``summary:`` field at all (so the check
    above can never fire for it), only an ``origin: spec-deferred
    <fingerprint>`` marker -- already present in the tracked ledger, promoted
    via the spec-frontmatter path under a different id entirely."""
    _write_tier3(
        tmp_path,
        "proj",
        "## DW-10\n- source_spec: `x`\n  origin: spec-deferred 8b4c28559f93\n",
    )
    _write_tracked(
        tmp_path,
        "proj",
        "## DW-FU-17-2\nstatus: open\n- source_spec: `x`\n"
        "  origin: spec-deferred 8b4c28559f93 -- ingested from spec frontmatter\n",
    )

    findings = chain.gather_deferred_work(tmp_path)

    assert not any(f.check == "tier3-only-deferral" for f in findings), findings


def test_tier3_only_id_with_a_different_fingerprint_still_reports_fail(
    tmp_path: Path,
) -> None:
    """A different fingerprint (a different harvested spec-frontmatter
    finding) must not exempt an unrelated entry."""
    _write_tier3(
        tmp_path,
        "proj",
        "## DW-10\n- source_spec: `x`\n  origin: spec-deferred 8b4c28559f93\n",
    )
    _write_tracked(
        tmp_path,
        "proj",
        "## DW-FU-17-2\nstatus: open\n- source_spec: `x`\n"
        "  origin: spec-deferred aaaaaaaaaaaa -- ingested from spec frontmatter\n",
    )

    findings = chain.gather_deferred_work(tmp_path)

    assert any(f.check == "tier3-only-deferral" for f in findings), findings


def test_tier3_only_plain_entry_with_truncated_title_matching_tracked_prefix_reports_nothing(
    tmp_path: Path,
) -> None:
    """Real shape, confirmed live 2026-08-29 (pyforge-atlas's own ``DW-6``,
    fingerprint ``81ca01b1f565``): an ``IDENTIFIED_PLAIN`` entry with NO
    ``summary:`` field of its own -- the heading holds the only summary
    text there is, truncated to a fixed character budget -- and whose
    ``origin:`` fingerprint no longer matches (the underlying spec was
    edited after harvest, changing the hash). The LATER promotion
    (``deferred_work_intake.py``, re-reading the spec's current frontmatter)
    carries the full, untruncated text under a fresh fingerprint the old
    heading predates. Neither check 1 (no ``summary:`` field) nor check 2
    (fingerprint mismatch) can fire; only the truncated-title-prefix check
    (3) recognizes this as already-promoted content."""
    title = (
        'write_ops_canvas: records whose P/Work falls back to the "?" '
        "sentinel are counted in the total but invisible in every "
        "per-bucket breakdown table; build_by_type silently drops recipe "
        "types outside the"
    )
    assert len(title) >= chain._TRUNCATED_TITLE_MIN_LEN
    _write_baseline(tmp_path, {_label("proj"): 0})
    _write_tier3(
        tmp_path,
        "proj",
        f"### DW-6: {title}\n"
        "origin: spec-deferred 81ca01b1f565\n"
        "location: scripts/ot_identity_dashboards.py:write_ops_canvas\n"
        "source_spec: `x`\n"
        "status: open\n",
    )
    _write_tracked(
        tmp_path,
        "proj",
        "### DW-FU-17-2-3: "
        f"{title} fixed RECIPE_TYPE_ORDER list.\n\n"
        "- source_spec: `x`\n"
        f"  summary: {title} fixed RECIPE_TYPE_ORDER list.\n"
        "  origin: spec-deferred 5682282eafff -- ingested from spec frontmatter\n"
        "  status: open\n",
    )

    findings = chain.gather_deferred_work(tmp_path)

    assert not any(f.check == "tier3-only-deferral" for f in findings), findings


def test_tier3_only_plain_entry_with_unrelated_title_still_reports_fail(
    tmp_path: Path,
) -> None:
    """Mutation guard: a Tier-3 ``IDENTIFIED_PLAIN`` entry whose title does
    NOT appear anywhere in the tracked ledger -- even one long enough to
    clear ``_TRUNCATED_TITLE_MIN_LEN`` -- must still report
    ``tier3-only-deferral``. Proves check 3 is a real prefix match against
    genuine tracked content, not a blanket exemption for every
    ``IDENTIFIED_PLAIN`` entry that merely lacks a ``summary:`` field."""
    title = (
        "an entirely unrelated finding about a completely different module "
        "that has never been promoted anywhere, long enough on its own to "
        "clear the truncated-title length floor with room to spare"
    )
    assert len(title) >= chain._TRUNCATED_TITLE_MIN_LEN
    _write_baseline(tmp_path, {_label("proj"): 0})
    _write_tier3(
        tmp_path,
        "proj",
        f"### DW-7: {title}\norigin: spec-deferred ffffffffffff\nsource_spec: `x`\nstatus: open\n",
    )
    _write_tracked(
        tmp_path,
        "proj",
        "### DW-FU-1-1: Something else entirely\n\n"
        "- source_spec: `x`\n"
        "  summary: Something else entirely, sharing no text with the other finding.\n"
        "  status: open\n",
    )

    findings = chain.gather_deferred_work(tmp_path)

    assert any(f.check == "tier3-only-deferral" for f in findings), findings


def test_anonymous_tier3_entry_with_matching_summary_reports_nothing(
    tmp_path: Path,
) -> None:
    """The same content-comparison exemption applies on the
    ``tier3-entry-unidentified`` (anonymous/orphan) path, not just
    ``tier3-only-deferral`` -- the two checks share one helper."""
    _write_baseline(tmp_path, {_label("proj"): 0})
    _write_tier3(
        tmp_path,
        "proj",
        "- source_spec: `x`\n  summary: The workstation re-lock is blocked.\n",
    )
    _write_tracked(
        tmp_path,
        "proj",
        "## DW-A1-6\nstatus: open\n- source_spec: `x`\n  summary: The workstation re-lock is blocked.\n",
    )

    findings = chain.gather_deferred_work(tmp_path)

    assert not any(f.check == "tier3-entry-unidentified" for f in findings), findings


# --- No tracked ledger at all (substantive Tier-3) ------------------------------


def test_substantive_tier3_with_no_tracked_ledger_reports_fail(tmp_path: Path) -> None:
    _write_tier3(tmp_path, "proj", "x" * 4096)  # >= _SUBSTANTIVE_BYTES, no DW- ids

    findings = chain.gather_deferred_work(tmp_path)

    kinds = {f.check for f in findings}
    assert "no-tracked-ledger" in kinds
    finding = next(f for f in findings if f.check == "no-tracked-ledger")
    assert finding.status is DoctorStatus.FAIL
    assert finding.evidence["project"] == _label("proj")
    assert "gitignored" in finding.message


def test_boilerplate_tier3_with_no_tracked_ledger_reports_no_finding(tmp_path: Path) -> None:
    _write_tier3(tmp_path, "proj", "tiny\n")  # well below _SUBSTANTIVE_BYTES

    findings = chain.gather_deferred_work(tmp_path)

    assert not any(f.check == "no-tracked-ledger" for f in findings)


# --- Ledger entry missing status -------------------------------------------------


def test_ledger_entry_without_status_reports_fail(tmp_path: Path) -> None:
    _write_tier3(tmp_path, "proj", "## DW-x\nsomething\n")
    _write_tracked(tmp_path, "proj", "## DW-x\nno status line here\n")

    findings = chain.gather_deferred_work(tmp_path)

    kinds = {f.check for f in findings}
    assert "ledger-entry-unstatused" in kinds
    finding = next(f for f in findings if f.check == "ledger-entry-unstatused")
    assert finding.status is DoctorStatus.FAIL
    assert finding.evidence["id"] == "DW-x"
    assert "cannot be counted as open or closed" in finding.message


def test_ledger_entry_with_status_reports_no_unstatused_finding(tmp_path: Path) -> None:
    _write_tier3(tmp_path, "proj", "## DW-x\nsomething\n")
    _write_tracked(tmp_path, "proj", "## DW-x\nstatus: open\n")

    findings = chain.gather_deferred_work(tmp_path)

    assert not any(f.check == "ledger-entry-unstatused" for f in findings)


# --- Ledger entry unidentified (anonymous) ---------------------------------------


def test_anonymous_ledger_entry_reports_fail(tmp_path: Path) -> None:
    _write_tier3(tmp_path, "proj", "## DW-x\nsomething\n")
    _write_tracked(
        tmp_path,
        "proj",
        "## DW-x\nstatus: open\n- source_spec: foo\n\n- source_spec: bar\n",
    )

    findings = chain.gather_deferred_work(tmp_path)

    kinds = {f.check for f in findings}
    assert "ledger-entry-unidentified" in kinds
    finding = next(f for f in findings if f.check == "ledger-entry-unidentified")
    assert finding.status is DoctorStatus.FAIL
    assert finding.evidence["id"].startswith("line ")
    assert "cannot be cited" in finding.message


# --- Clean project: no Tier-3 ledger at all --------------------------------------


def test_project_with_no_tier3_ledger_reports_ok(tmp_path: Path) -> None:
    """A real projects tree whose projects simply carry no Tier-3 ledger is an
    evaluable, genuinely clean state -- the confident OK is honest here."""
    _write_baseline(tmp_path, {})
    _project_dir(tmp_path, "proj").mkdir(parents=True, exist_ok=True)

    findings = chain.gather_deferred_work(tmp_path)

    assert len(findings) == 1
    finding = findings[0]
    assert finding.source is Source.DEFERRED_WORK
    assert finding.check == "deferred-work"
    assert finding.status is DoctorStatus.OK
    assert finding.evidence == {
        "projects_scanned": 0,
        "grandfathered_uncited_verified_lines": 0,
        "grandfathered_uncited_resolution_lines": 0,
    }


def test_target_with_no_projects_tree_reports_unevaluable_warn(
    tmp_path: Path,
) -> None:
    """A target with no planning store at all is not a monorepo root -- the
    shape `doctor check`'s own ``path="."`` default takes when it is run from a
    SUBDIRECTORY. "Every Tier-3 deferral has a tracked twin" is then a
    true-but-vacuous claim about zero deferrals that reads as a clean bill of
    health, so this must WARN instead (mirrors ``gather_dream_chain``'s own
    guard and ``sources/ledger.py``'s WARN). Doctor Story 83.7: the store, not
    ``_bmad-output/projects/``, is what a checkout root holds."""
    shutil.rmtree(tmp_path / "_bmad-output")
    findings = chain.gather_deferred_work(tmp_path)

    assert len(findings) == 1
    finding = findings[0]
    assert finding.source is Source.DEFERRED_WORK
    assert finding.check == "deferred-work-unevaluable"
    assert finding.status is DoctorStatus.WARN
    assert finding.evidence[UNEVALUABLE_EVIDENCE_KEY] is True
    assert "no planning store" in finding.message


def test_fully_promoted_project_reports_ok(tmp_path: Path) -> None:
    _write_baseline(tmp_path, {})
    _write_tier3(tmp_path, "proj", "## DW-story-1-1\npromoted\n")
    _write_tracked(tmp_path, "proj", "## DW-story-1-1\nstatus: closed\n")

    findings = chain.gather_deferred_work(tmp_path)

    assert len(findings) == 1
    finding = findings[0]
    assert finding.status is DoctorStatus.OK
    assert finding.evidence == {
        "projects_scanned": 1,
        "grandfathered_uncited_verified_lines": 0,
        "grandfathered_uncited_resolution_lines": 0,
    }


# --- Multi-project isolation ------------------------------------------------------


def test_multiple_projects_are_all_reported_independently(tmp_path: Path) -> None:
    _write_baseline(tmp_path, {})
    _write_tier3(tmp_path, "alpha", "## DW-1\nnever promoted\n")
    _write_tracked(tmp_path, "alpha", "## DW-other\nstatus: open\n")
    _write_tier3(tmp_path, "beta", "## DW-story-1-1\npromoted\n")
    _write_tracked(tmp_path, "beta", "## DW-story-1-1\nstatus: closed\n")  # clean

    findings = chain.gather_deferred_work(tmp_path)

    assert len(findings) == 1
    assert findings[0].evidence["project"] == _label("alpha")


def test_one_unevaluable_project_does_not_hide_another_projects_real_fail(
    tmp_path: Path,
    monkeypatch,
) -> None:
    """One project's unreadable Tier-3/tracked ledger must not discard a
    DIFFERENT, well-formed project's real ``tier3-only-deferral`` FAIL --
    isolation structured in from the first draft (Design Notes), mirroring
    ``sources/board.py``'s own per-project isolation tests."""
    _write_baseline(tmp_path, {})
    _write_tier3(tmp_path, "good", "## DW-1\nnever promoted\n")  # real FAIL
    _write_tracked(tmp_path, "good", "## DW-other\nstatus: open\n")
    _write_tier3(tmp_path, "zbroken", "## DW-2\nsomething\n")

    real = chain._check_project_deferred_work

    def _explode(target, proj, findings, baseline):
        if proj.name == _label("zbroken"):
            raise RuntimeError("unanticipated shape")
        return real(target, proj, findings, baseline)

    monkeypatch.setattr(chain, "_check_project_deferred_work", _explode)

    findings = chain.gather_deferred_work(tmp_path)

    by_check = {f.check: f for f in findings}
    assert "tier3-only-deferral" in by_check, (
        f"one project's failure hid another's real FAIL: {[f.check for f in findings]}"
    )
    assert by_check["tier3-only-deferral"].status is DoctorStatus.FAIL
    assert by_check["tier3-only-deferral"].evidence["project"] == _label("good")
    warn = by_check["deferred-work-unevaluable"]
    assert warn.status is DoctorStatus.WARN
    assert warn.evidence["project"] == _label("zbroken")


# --- Never raises: non-UTF-8 bytes -----------------------------------------------


def test_non_utf8_tracked_ledger_never_raises(tmp_path: Path) -> None:
    _write_tier3(tmp_path, "proj", "## DW-1\nsomething\n")
    tracked = _tracked_path(tmp_path, "proj")
    tracked.write_bytes(b"## DW-1\nstatus: caf\xe9\n")

    findings = chain.gather_deferred_work(tmp_path)

    assert findings  # returned rather than raised
    assert all(f.source is Source.DEFERRED_WORK for f in findings)


# --- Ported branches that survived mutation (review pass 4) -----------------------
#
# Each test below pins a ported branch the suite did NOT previously kill under
# mutation, which the story's own Acceptance Criteria require. All were
# mutation-confirmed when written.


def test_a_later_entrys_status_does_not_satisfy_an_earlier_one(
    tmp_path: Path,
) -> None:
    """``_entries`` slices the ledger text per entry (heading to next
    heading). Without the slice boundary, ``_STATUS_RE`` searches the whole
    remaining document, so ONE ``status:`` anywhere below silently marks
    every earlier entry as statused. No fixture had two entries where only
    the later one carried a status."""
    _write_tier3(tmp_path, "proj", "## DW-1\nx\n")
    _write_tracked(
        tmp_path,
        "proj",
        "## DW-1\nno status here\n\n## DW-2\nstatus: open\n",
    )

    unstatused = {
        f.evidence["id"] for f in chain.gather_deferred_work(tmp_path) if f.check == "ledger-entry-unstatused"
    }

    assert unstatused == {"DW-1"}, f"a later entry's status: leaked backwards into an earlier one: {unstatused}"


def test_a_plain_heading_ends_the_current_entry_for_anonymity(
    tmp_path: Path,
) -> None:
    """``_anonymous``'s non-``DW-`` heading branch resets the entry state, so
    a ``- source_spec:`` under an ordinary ``## Notes`` heading is an
    anonymous entry rather than a field of the DW entry above it.

    The DW entry deliberately carries NO ``source_spec`` of its own: with one,
    ``field_taken`` is already ``True`` by the time ``## Notes`` arrives and
    the entry below is reported anonymous whether the heading reset ran or
    not -- the mutation survives such a fixture."""
    _write_tier3(tmp_path, "proj", "## DW-1\nx\n")
    _write_tracked(
        tmp_path,
        "proj",
        "## DW-1\nstatus: open\n\n## Notes\n- source_spec: `b`\n",
    )

    anon = [f for f in chain.gather_deferred_work(tmp_path) if f.check == "ledger-entry-unidentified"]

    assert len(anon) == 1, f"expected exactly the entry under ## Notes: {anon}"
    assert anon[0].evidence["id"] == "line 5", anon[0].evidence


def test_only_the_first_source_spec_in_an_entry_is_its_own_field(
    tmp_path: Path,
) -> None:
    """``_anonymous``'s positional ``field_taken`` rule -- the original
    records this one as "proved by mutation". The FIRST ``- source_spec:``
    under a ``## DW-`` heading is that entry's own field; a SECOND one is a
    separate, anonymous entry that lost its heading."""
    _write_tier3(tmp_path, "proj", "## DW-1\nx\n")
    _write_tracked(
        tmp_path,
        "proj",
        "## DW-1\nstatus: open\n- source_spec: `a`\n- source_spec: `b`\n",
    )

    anon = [f.evidence["id"] for f in chain.gather_deferred_work(tmp_path) if f.check == "ledger-entry-unidentified"]

    assert anon == ["line 4"], f"the positional first-field rule did not hold: {anon}"


def test_a_trailing_hyphen_family_prefix_is_not_a_distinct_id(
    tmp_path: Path,
) -> None:
    """``_ids``' ``rstrip("-")``. Prose in a Tier-3 ledger routinely names a
    FAMILY as ``DW-B4-``; without the strip that reads as an id of its own
    and is reported unpromoted forever, because no tracked entry can ever
    match it."""
    _write_tier3(tmp_path, "proj", "## DW-B4\nsee the DW-B4- family\n")
    _write_tracked(tmp_path, "proj", "## DW-B4\nstatus: open\n")

    checks = [f.check for f in chain.gather_deferred_work(tmp_path)]

    assert "tier3-only-deferral" not in checks, f"a family prefix was reported as an unpromoted id: {checks}"


# --- Unreadable inputs are WARNs, never a clean bill of health --------------------


def test_unreadable_tier3_directory_is_a_warn_not_a_confident_ok(
    tmp_path: Path,
) -> None:
    """``Path.is_file()`` answers ``False`` for an unreadable ANCESTOR, so an
    unreadable Tier-3 folder read as "this project defers
    nothing" -- reproduced live during review, two real FAILs became a
    confident ``deferred-work ok``. Empty must never be inferred from
    unreadable."""
    _write_baseline(tmp_path, {})
    _write_tier3(tmp_path, "proj", "## DW-1\nx\n" + "y" * 3000)

    t3_dir = _tier3_path(tmp_path, "proj").parent
    t3_dir.chmod(0o000)
    try:
        findings = chain.gather_deferred_work(tmp_path)
    finally:
        t3_dir.chmod(0o755)

    assert [f.check for f in findings] == ["deferred-work-unevaluable"], findings
    assert findings[0].status is DoctorStatus.WARN
    assert "could not be evaluated here" in findings[0].message


def test_unreadable_tracked_ledger_directory_does_not_claim_the_ledger_is_absent(
    tmp_path: Path,
) -> None:
    """The mirror image: an unreadable initiative folder used to read as
    "the tracked ledger does not exist", asserting the WHOLE record was
    gitignored -- and re-flagging every already-promoted id as Tier-3-only --
    about a project whose ledger is right there."""
    _write_baseline(tmp_path, {})
    _write_tier3(tmp_path, "proj", "## DW-1\nx\n" + "y" * 3000)
    _write_tracked(tmp_path, "proj", "## DW-1\nstatus: open\n")
    assert [f.check for f in chain.gather_deferred_work(tmp_path)] == ["deferred-work"]

    pa_dir = _project_dir(tmp_path, "proj")
    pa_dir.chmod(0o000)
    try:
        findings = chain.gather_deferred_work(tmp_path)
    finally:
        pa_dir.chmod(0o755)

    checks = [f.check for f in findings]
    assert checks == ["deferred-work-unevaluable"], (
        f"an unreadable initiative folder produced confidently wrong FAILs: {checks}"
    )
    assert findings[0].status is DoctorStatus.WARN


# --- Story 7.3: Tier-3-anonymous entries against the grandfather baseline ---------


def test_anonymous_tier3_entries_beyond_baseline_are_reported_fail(
    tmp_path: Path,
) -> None:
    """The core I/O matrix row: N=3 anonymous Tier-3 entries, baseline stamps
    K=1 -- the two entries past the stamped count (positional slice, not a
    lookup) each become one ``tier3-entry-unidentified`` FAIL."""
    _write_baseline(tmp_path, {_label("proj"): 1})
    _write_tier3(
        tmp_path,
        "proj",
        "- source_spec: `a`\n\n- source_spec: `b`\n\n- source_spec: `c`\n",
    )
    _write_tracked(tmp_path, "proj", "## DW-x\nstatus: open\n")

    findings = chain.gather_deferred_work(tmp_path)

    reported = [f for f in findings if f.check == "tier3-entry-unidentified"]
    assert len(reported) == 2, findings
    assert all(f.source is Source.DEFERRED_WORK for f in reported)
    assert all(f.status is DoctorStatus.FAIL for f in reported)
    assert {f.evidence["id"] for f in reported} == {"line 3", "line 5"}
    assert "cannot be cited" in reported[0].message


def test_anonymous_tier3_entries_within_baseline_report_nothing(
    tmp_path: Path,
) -> None:
    """The grandfather row: exactly K=2 anonymous Tier-3 entries, baseline
    stamps K=2 -- entirely grandfathered, zero findings for this project."""
    _write_baseline(tmp_path, {_label("proj"): 2})
    _write_tier3(tmp_path, "proj", "- source_spec: `a`\n\n- source_spec: `b`\n")
    _write_tracked(tmp_path, "proj", "## DW-x\nstatus: open\n")

    findings = chain.gather_deferred_work(tmp_path)

    assert not any(f.check == "tier3-entry-unidentified" for f in findings), findings


def test_project_absent_from_baseline_is_treated_as_count_zero(
    tmp_path: Path,
) -> None:
    """A project present in the Tier-3 tree but with no key in the committed
    baseline is never silently grandfathered -- every one of its current
    anonymous entries is reported."""
    _write_baseline(tmp_path, {"other-project": 5})
    _write_tier3(tmp_path, "proj", "- source_spec: `a`\n")
    _write_tracked(tmp_path, "proj", "## DW-x\nstatus: open\n")

    findings = chain.gather_deferred_work(tmp_path)

    reported = [f for f in findings if f.check == "tier3-entry-unidentified"]
    assert len(reported) == 1, findings
    assert reported[0].evidence["project"] == _label("proj")
    assert reported[0].evidence["id"] == "line 1"


def test_tier3_cap2_mutation_pair_identified_then_anonymous(tmp_path: Path) -> None:
    """CAP-2's proof standard, applied to the Tier-3 side (mirrors the
    tracked-ledger proof ``_anonymous()``'s own docstring already records): a
    claimed ``## DW-1`` entry (its own ``- source_spec:`` field, positionally
    the first under the heading) produces no Tier-3-anonymous finding.
    Deleting the id heading turns the SAME entry anonymous and, being beyond
    the baseline-stamped count of 0, reds the detector where it was
    previously clean -- demonstrated by mutation, not asserted by inspection."""
    _write_baseline(tmp_path, {_label("proj"): 0})
    _write_tier3(tmp_path, "proj", "## DW-1\n- source_spec: `spec-x`\n")
    _write_tracked(tmp_path, "proj", "## DW-1\nstatus: open\n")

    before = chain.gather_deferred_work(tmp_path)
    assert not any(f.check == "tier3-entry-unidentified" for f in before), before

    # Mutation: delete the id heading, leaving a bare anonymous entry behind.
    _write_tier3(tmp_path, "proj", "- source_spec: `spec-x`\n")

    after = chain.gather_deferred_work(tmp_path)
    finding = next(f for f in after if f.check == "tier3-entry-unidentified")
    assert finding.source is Source.DEFERRED_WORK
    assert finding.status is DoctorStatus.FAIL
    assert finding.evidence["id"] == "line 1"


def test_missing_baseline_reports_one_fail_and_suppresses_tier3_anonymous_checks(
    tmp_path: Path,
) -> None:
    """Given no ``scripts/.deferred-work-baseline.json`` at all: exactly one
    ``no-deferred-work-baseline`` FAIL, and the genuinely anonymous Tier-3
    entry present is NOT individually reported -- silently treating a
    missing baseline as count 0 would flood it as a fresh FAIL instead."""
    _write_tier3(tmp_path, "proj", "- source_spec: `a`\n")
    _write_tracked(tmp_path, "proj", "## DW-x\nstatus: open\n")
    # deliberately: no _write_baseline(...) call

    findings = chain.gather_deferred_work(tmp_path)

    kinds = [f.check for f in findings]
    assert kinds.count("no-deferred-work-baseline") == 1, kinds
    assert "tier3-entry-unidentified" not in kinds, kinds
    finding = next(f for f in findings if f.check == "no-deferred-work-baseline")
    assert finding.source is Source.DEFERRED_WORK
    assert finding.status is DoctorStatus.FAIL


def test_malformed_baseline_json_degrades_like_missing(tmp_path: Path) -> None:
    """Invalid JSON is handled, not raised, and degrades exactly like a
    missing file -- one named FAIL, Tier-3-anonymous check skipped repo-wide."""
    baseline_path = tmp_path / "scripts" / ".deferred-work-baseline.json"
    baseline_path.parent.mkdir(parents=True, exist_ok=True)
    baseline_path.write_text("{not valid json", encoding="utf-8")
    _write_tier3(tmp_path, "proj", "- source_spec: `a`\n")
    _write_tracked(tmp_path, "proj", "## DW-x\nstatus: open\n")

    findings = chain.gather_deferred_work(tmp_path)

    kinds = [f.check for f in findings]
    assert kinds.count("no-deferred-work-baseline") == 1, kinds
    assert "tier3-entry-unidentified" not in kinds, kinds


def test_baseline_wrong_top_level_shape_degrades_like_missing(tmp_path: Path) -> None:
    """Valid JSON but the wrong shape (a list, not a ``{project: count}``
    object) is the second malformed-but-parseable failure mode the matrix
    names -- same one-FAIL degrade, not a crash on ``.get()``/``isinstance``."""
    baseline_path = tmp_path / "scripts" / ".deferred-work-baseline.json"
    baseline_path.parent.mkdir(parents=True, exist_ok=True)
    baseline_path.write_text(json.dumps(["proj", 1]), encoding="utf-8")
    _write_tier3(tmp_path, "proj", "- source_spec: `a`\n")
    _write_tracked(tmp_path, "proj", "## DW-x\nstatus: open\n")

    findings = chain.gather_deferred_work(tmp_path)

    kinds = [f.check for f in findings]
    assert kinds.count("no-deferred-work-baseline") == 1, kinds
    assert "tier3-entry-unidentified" not in kinds, kinds


def test_missing_baseline_does_not_suppress_unrelated_finding_kinds(
    tmp_path: Path,
) -> None:
    """A missing baseline only silences the NEW Tier-3-anonymous check --
    every pre-existing finding kind (here, ``tier3-only-deferral``) still
    fires normally, since it is unrelated to this story's grandfathering."""
    _write_tier3(tmp_path, "proj", "## DW-1\nnever promoted\n")
    _write_tracked(tmp_path, "proj", "## DW-other\nstatus: open\n")
    # deliberately: no _write_baseline(...) call

    findings = chain.gather_deferred_work(tmp_path)

    kinds = {f.check for f in findings}
    assert "no-deferred-work-baseline" in kinds
    assert "tier3-only-deferral" in kinds


def test_baseline_count_larger_than_live_entries_reports_nothing(
    tmp_path: Path,
) -> None:
    """Review-pass addition: a stamped count that exceeds the file's current
    number of anonymous entries (e.g. some were later given headings) must
    not crash or under/over-report -- the positional slice is simply empty."""
    _write_baseline(tmp_path, {_label("proj"): 99})
    _write_tier3(tmp_path, "proj", "- source_spec: `a`\n")
    _write_tracked(tmp_path, "proj", "## DW-x\nstatus: open\n")

    findings = chain.gather_deferred_work(tmp_path)

    assert not any(f.check == "tier3-entry-unidentified" for f in findings), findings


def test_baseline_bool_or_negative_value_degrades_like_missing(
    tmp_path: Path,
) -> None:
    """Review-pass addition: ``bool`` is an ``int`` subclass in Python, so
    ``{"proj": true}`` would otherwise pass an ``isinstance(v, int)`` shape
    guard and mis-slice as ``[1:]``; a negative count would mis-slice as a
    tail-only ``[-1:]`` via Python's negative-index semantics. Both must be
    rejected as malformed shape, not silently coerced."""
    for bad_value in (True, -1):
        baseline_path = tmp_path / "scripts" / ".deferred-work-baseline.json"
        baseline_path.parent.mkdir(parents=True, exist_ok=True)
        baseline_path.write_text(json.dumps({"proj": bad_value}), encoding="utf-8")
        _write_tier3(tmp_path, "proj", "- source_spec: `a`\n")
        _write_tracked(tmp_path, "proj", "## DW-x\nstatus: open\n")

        findings = chain.gather_deferred_work(tmp_path)

        kinds = [f.check for f in findings]
        assert kinds.count("no-deferred-work-baseline") == 1, (bad_value, kinds)
        assert "tier3-entry-unidentified" not in kinds, (bad_value, kinds)


# --- Story 7.4: severity parity across ledger/Tier-3 sides -------------------------


def test_ledger_and_tier3_anonymous_entries_carry_the_same_severity(
    tmp_path: Path,
) -> None:
    """CAP-2's closing AC: proof, not an inference from reading the code, that
    the two anonymous-entry finding kinds -- tracked-side
    ``ledger-entry-unidentified`` and Tier-3-side ``tier3-entry-unidentified``
    -- resolve to the same status within ONE run. Neither finding-building
    branch in ``_check_project_deferred_work`` sets the ``"warn"`` key, so
    both must come back FAIL; this pins that fact so a future one-sided edit
    (e.g. adding ``"warn"`` to only one branch) cannot silently desync them."""
    _write_baseline(tmp_path, {_label("proj"): 0})
    _write_tier3(tmp_path, "proj", "- source_spec: `a`\n")
    _write_tracked(
        tmp_path,
        "proj",
        "## DW-x\nstatus: open\n- source_spec: foo\n\n- source_spec: bar\n",
    )

    findings = chain.gather_deferred_work(tmp_path)

    kinds = {f.check for f in findings}
    assert {"ledger-entry-unidentified", "tier3-entry-unidentified"} <= kinds, (
        f"expected both anonymous-entry finding kinds to fire in the same run: {sorted(kinds)}"
    )
    ledger = next(f for f in findings if f.check == "ledger-entry-unidentified")
    tier3 = next(f for f in findings if f.check == "tier3-entry-unidentified")
    assert ledger.source is Source.DEFERRED_WORK
    assert tier3.source is Source.DEFERRED_WORK
    assert ledger.status is DoctorStatus.FAIL
    assert tier3.status is DoctorStatus.FAIL
    assert ledger.status == tier3.status, (
        f"anonymous entries on the two sides diverged in severity: ledger={ledger.status!r} tier3={tier3.status!r}"
    )


# --- Story 8.1: classify_tier3_entries -----------------------------------------
#
# Fixtures below are VERBATIM excerpts from real Tier-3/tracked-ledger files
# (cited file + line range in each test's own docstring, per this repo's own
# convention) -- not paraphrased or invented markdown, per the story spec's
# own requirement.


def test_legacy_flat_shape_from_atlas_real_excerpt(tmp_path: Path) -> None:
    """``_bmad-output/projects/pyforge-atlas/implementation-artifacts/
    deferred-work.md`` lines 1-16 (verbatim) -- three headerless
    ``- source_spec:`` bullets (only an H1 document title sits above them,
    not a ``## Deferred from:`` scoping heading) all classify
    ``LEGACY_FLAT`` with ``id=None``."""
    path = tmp_path / "deferred-work.md"
    path.write_text(
        """# Deferred Work Ledger — pyforge-atlas

<!-- Appended by bmad-dev-auto review passes (step-04 defer category). One entry
     per finding; do not modify existing entries. Triage via bmad-loop-sweep or
     at wave boundaries. -->

- source_spec: `a1-scaffold-the-kedro-pixi-project-via-nebi.md`
  summary: The registered `[verify]` command `pixi run --frozen -e pyforge-atlas kedro-test` cannot run until the workstation re-lock lands pixi.lock entries for the pyforge-atlas env — until then EVERY bmad-loop story (including pyforge-warden ones) fails at the verify step.
  evidence: `pixi.lock` has zero `pyforge-atlas` occurrences; `--frozen` cannot materialize an env absent from the lock; container re-lock is blocked by the stubbed `build_artifacts` channel (bmad-ui/bmad-dashboard co-solve — see Story A1 Dev Agent Record). Workstation re-lock is the recorded precondition; do not weaken the gate (NFR-12).

- source_spec: `a1-scaffold-the-kedro-pixi-project-via-nebi.md`
  summary: `.bmad-loop/policy.toml [scm] worktree_seed` still lists only pyforge-warden's implementation-artifacts path — an atlas loop story's worktree (first: A3) would reproduce the documented missing-artifacts-dir crash until the seed adds `_bmad-output/projects/pyforge-atlas/implementation-artifacts`.
  evidence: policy.toml `worktree_seed = ["_bmad-output/projects/pyforge-warden/implementation-artifacts", "_bmad/custom/.active-project"]` with the adjacent comment citing crash run 20260712-164312; A3 is the designated first loop story (sprint story_meta). A1's scope note: "the worktree bootstrap is A3's to validate, not A1's" (AD-18).

- source_spec: `a1-scaffold-the-kedro-pixi-project-via-nebi.md`
  summary: `[verify].commands` is a flat list — every loop story in either package now materializes BOTH the pyforge-warden and pyforge-atlas envs and runs both suites; a red test in one package blocks the other package's loop, and A3's worktree env-materialization cost measurement will include warden's env. Consider per-project/conditional gating when A3 measures.
""",
        encoding="utf-8",
    )

    entries = chain.classify_tier3_entries(path)

    assert len(entries) == 3
    assert all(e.shape is chain.Tier3Shape.LEGACY_FLAT for e in entries)
    assert all(e.id is None for e in entries)
    assert all(e.fields["source_spec"] == "`a1-scaffold-the-kedro-pixi-project-via-nebi.md`" for e in entries)


def test_legacy_flat_and_legacy_header_freeform_skip_from_warden_real_excerpt(
    tmp_path: Path,
) -> None:
    """``_bmad-output/projects/pyforge-warden/implementation-artifacts/
    deferred-work.md`` lines 1-20 (verbatim) -- two headerless
    ``- source_spec:`` bullets (``LEGACY_FLAT``) followed by TWO
    ``## Deferred from: ...`` headings whose own bullets are all freeform
    prose with no ``source_spec:`` field -- both headings own zero entries,
    proving the freeform-skip case: a bullet with no ``source_spec:`` field
    is never returned, and never misread as an owned entry."""
    path = tmp_path / "deferred-work.md"
    path.write_text(
        """# Deferred Work

- source_spec: `_bmad-output/projects/python-deptry-osv-scanner/implementation-artifacts/spec-1-1-frozen-contract-verdict-lattice-projection-safety.md`
  summary: The loop's exact `[verify]` command (`pixi run -e python-deptry-osv-scanner python-deptry-osv-scanner-test`, unfrozen) fails environmentally in every bmad-loop worktree — pixi-build-python 0.8.3 panics (`tools.rs:461` byte-index underflow) when the build `workDirectory` exceeds ~250 chars (run-worktree roots are ~162 chars), and behind it any successful unfrozen re-solve in a worktree rewrites `pixi.lock` with worktree-absolute paths for the gitignored `file://…/build_artifacts` channel (toxic to commit via the loop's `git add -A` squash-merge); switch `.bmad-loop/policy.toml` `[verify]` to `pixi run --frozen -e python-deptry-osv-scanner python-deptry-osv-scanner-test` (or export `PIXI_FROZEN=true` in the engine env / shorten the runs-dir path / pin pixi-build-python past the underflow), and note the related risk that a stale pixi build cache can resolve the package to non-worktree sources, so the verify gate should always run `--frozen` from the worktree root.
  evidence: Reproduced at baseline (before this story's changes) and re-confirmed after — the unfrozen solve dies with "the build backend (pixi-build-python) exited prematurely" during the `python-deptry-osv-scanner` env solve, while `pixi run --frozen -e python-deptry-osv-scanner python-deptry-osv-scanner-test` passes the identical suite (111 passed at implementation, all green at review patch close); a controlled experiment showed the same package solves at a 149-char root and panics at 162 (path-length-driven), and the `detached-environments = true` + `build_artifacts` symlink workaround made the exact unfrozen command pass 111/111 before both tracked files were reverted to keep the story diff clean.

- source_spec: `docs/specs/bmad-loop-adoption.md`
  summary: "`scm.isolation = \"worktree\"` + `cleanup.trim_artifacts = true` silently lose any dev/review-session update to a gitignored `implementation-artifacts/` file (`sprint-status.yaml`, `deferred-work.md`, a newly-authored `spec-{story-key}.md`) once the run's worktree is torn down after a successful merge. `scm.worktree_seed` copies these files INTO a fresh worktree at start, but nothing copies the worktree's updated copies back OUT before cleanup deletes it — only git-tracked source changes survive the squash-merge, because `implementation-artifacts/` is gitignored by design (CLAUDE.md Tier 3). Net effect: the code ships correctly, but the BMAD paper trail (the sprint-status flip to `done`, the story's own `spec-*.md`, any `deferred-work.md` append the session made) silently vanishes unless a human happens to have a copy in hand and manually reconstructs it. Not story-scoped — will recur for every future bmad-loop-driven story until fixed at the orchestrator level. Fix candidates: (a) sync the worktree's `implementation-artifacts/` back to the main checkout before merge/cleanup (the `worktree_seed` copy, in reverse); (b) don't trim/delete a run's worktree until its gitignored-artifact delta is reconciled; (c) have the merge step in `bmad-loop resume` explicitly copy `implementation-artifacts/` back regardless of git-tracked status."
  evidence: Run `20260716-043830-a9bb` (story `1-5-osv-scanner-as-the-second-engine`, 2026-07-16) — after `bmad-loop resume` completed the merge (`ce2ed97bc4`) and the worktree was torn down, the main checkout's `sprint-status.yaml` still read `1-5-osv-scanner-as-the-second-engine: backlog`, and the worktree's updated `deferred-work.md` (8682 bytes, one new section appended by the review session) plus the newly-authored `spec-1-5-osv-scanner-as-the-second-engine.md` (25308 bytes) were both gone — `.bmad-loop/archive/` had no copy for this run, and `trim_artifacts=true` had already removed `worktrees/`. All three were manually reconstructed from conversation context (the spec had been read in full during the pre-merge spec-approval review) rather than recovered from disk.

## Deferred from: code review of spec-1-1-frozen-contract-verdict-lattice-projection-safety (2026-07-13)

- `status_driver.finding_id` has no referential integrity against `findings[]` (models.py:281) — a `policy-violation` report whose driver names a finding absent from `findings[]` validates at both the model and schema layers; blanket enforcement is not safely expressible in 1.1 because the error-driver grammar is owned by Story 1.7 and waiver-suppression semantics by Epic 3. Revisit when 1.7 lands the error-driver grammar.
- PEP-440-equal version spellings (`2.31` vs `2.31.0`) split component identity, double-count inventory, and fork finding IDs across runs whose extractor source flips (inventory.py:94) — `packaging` is already a declared dep that could canonicalize, but changing frozen identity semantics needs spec grounding; owned by the extractor/producer stories (1.3+/2.x).

## Deferred from: code review of spec-1-2-interfaces-null-engine-regression-harness-socket-deny (2026-07-13, Opus cycle 3)

- Poetry/PDM `pyproject.toml` whose dependencies live outside `[project].dependencies` (`[tool.poetry.dependencies]`, `[tool.pdm]`, optional-dependencies, dependency-groups) currently scans as `not-applicable`/exit-0 — a residual false-green for exit-code-only CI consumers (the only signal is a stderr line an exit-code check never sees). The single-manifest `[project].dependencies`-only extractor is by-design for 1.2; **section-aware discovery + the D2 fail-closed split is owned by Story 1.9.** When 1.9 lands, a dependency-bearing Poetry manifest must resolve to `indeterminate`/exit-1 (or a parsed inventory), never `not-applicable`. A CHARACTERIZATION test (`test_poetry_only_deps_scan_as_not_applicable_KNOWN_GAP` in tests/unit/test_discovery_extract_cli.py) pins the current behavior so 1.9 must consciously flip it. (Also raised — and already recorded — in the dev-session review's defer; re-confirmed by the Opus cycle-3 Blind Hunter.)

## Deferred from: code review of spec-1-3-deptry-as-the-first-engine (2026-07-14, independent Opus cycle)
""",
        encoding="utf-8",
    )

    entries = chain.classify_tier3_entries(path)

    assert len(entries) == 2
    assert all(e.shape is chain.Tier3Shape.LEGACY_FLAT for e in entries)
    assert all(e.id is None for e in entries)
    assert entries[0].fields["source_spec"] == (
        "`_bmad-output/projects/python-deptry-osv-scanner/implementation-artifacts/"
        "spec-1-1-frozen-contract-verdict-lattice-projection-safety.md`"
    )
    assert entries[1].fields["source_spec"] == "`docs/specs/bmad-loop-adoption.md`"


def test_legacy_header_shape_from_warden_real_excerpt(tmp_path: Path) -> None:
    """``_bmad-output/projects/pyforge-warden/implementation-artifacts/
    deferred-work.md`` lines 26-32 (verbatim) -- a non-DW
    ``## Deferred from: code review of spec-1-4-...`` heading immediately
    owning a bulleted ``- source_spec:`` field classifies ``LEGACY_HEADER``
    with ``id=None``; the SECOND, freeform bullet under the very same
    heading (no ``source_spec:`` field of its own) is correctly skipped,
    not merged into the first entry and not returned as a second one."""
    path = tmp_path / "deferred-work.md"
    path.write_text(
        """## Deferred from: code review of spec-1-4-osv-db-offline-provisioning-spike (2026-07-14, Blind Hunter + Edge Case Hunter, Opus)

- source_spec: `_bmad-output/projects/python-deptry-osv-scanner/implementation-artifacts/spec-1-4-osv-db-offline-provisioning-spike.md`
  summary: The 1.4 fixture proves offline OSV matching only for the literal pin `pdos-vuln-fixture==1.0.0`; PEP-503 name-normalization (e.g. `pdos_vuln_fixture` / `PDOS.Vuln.Fixture`) and PEP-440 version-equivalence (`1.0` vs `1.0.0`) matching against the offline DB are unexercised — Story 1.5's osv-input synthesis + Story 2.1's conda↔pypi identity map must ensure a differently-spelled-but-equivalent package still matches, or a real CVE could be silently missed.
  evidence: osv-scanner matches by normalized package name + version; the spike deliberately used a synthetic exact-name/exact-version fixture for hermeticity, so the normalization paths never ran. Raised by the Edge Case Hunter (EC11) and reflected in the decision record's Residual risks § (version-exact matching only).
- **RESOLVED (Story 5.2, 2026-07-24):** The 1.4 proof test establishes offline behavior by passing `--offline` and pointing at the fixture DB, but does NOT observe the osv-scanner subprocess's network (the in-process socket-deny harness cannot patch a child process) — a future osv that egressed under `--offline` (telemetry, transitive resolution) would pass silently; NFR-S2's central "never fetch silently" claim was trusted, not measured, for the subprocess.
  evidence: `conftest.py`'s socket-deny harness is in-process only (its own docstring notes engine subprocesses are outside it); nothing asserted zero connections occurred. Closed via the lighter "egress counter" alternative this item itself named: `tests/conformance/test_corpus_egress_counter.py` wraps the WHOLE `warden scan` process tree (CLI + every forked engine subprocess) in `strace -f -e trace=network` over the full 5.2 corpus, asserting 0 `connect`/`sendto` syscalls (Linux-only, skip-if-`strace`-unavailable — never a hard requirement elsewhere); live-verified green. Originally: source_spec `_bmad-output/projects/python-deptry-osv-scanner/implementation-artifacts/spec-1-4-osv-db-offline-provisioning-spike.md`, raised by the Blind Hunter (finding 7).
""",
        encoding="utf-8",
    )

    entries = chain.classify_tier3_entries(path)

    assert len(entries) == 1
    entry = entries[0]
    assert entry.shape is chain.Tier3Shape.LEGACY_HEADER
    assert entry.id is None
    assert entry.fields["source_spec"] == (
        "`_bmad-output/projects/python-deptry-osv-scanner/implementation-artifacts/"
        "spec-1-4-osv-db-offline-provisioning-spike.md`"
    )
    assert "PEP-503 name-normalization" in entry.fields["summary"]


def test_identified_bulleted_shape_from_doctor_tracked_ledger_real_excerpt(
    tmp_path: Path,
) -> None:
    """``_bmad-output/projects/pyforge-doctor/planning-artifacts/
    deferred-work-ledger.md`` lines 120-127 (verbatim) -- CAP-1's current
    shape, a ``### DW-FU-7-1: ...`` header with an immediate bulleted
    ``- source_spec:`` field, classifies ``IDENTIFIED_BULLETED`` and
    carries its real id."""
    path = tmp_path / "deferred-work-ledger.md"
    path.write_text(
        """### DW-FU-7-1: The Review Triage Log's `addressed_findings` never itemizes `defer` entries by the id they were just minted
- source_spec: `_bmad-output/implementation-artifacts/spec-7-1-the-emitter-mints-identity-at-defer-time.md`
  summary: The Review Triage Log's `addressed_findings` never itemizes `defer` entries by the id they were just minted, unlike `patch`/`bad_spec`, so a review pass and the DW id(s) it produced aren't linked anywhere in the spec file itself.
  evidence: Found by review pass 1 (Blind Hunter, independent adversarial pass on this story's own diff). Confirmed by inspection of `step-04-review.md`'s Classify section (step 4): the triage-log template records only `intent_gap`/`bad_spec`/`patch`/`defer`/`reject` counts plus a free-text `addressed_findings` list, and only the `patch`/`bad_spec` triage branches (step 5) actually instruct listing specifics under `addressed_findings` — the `defer` branch never did, before or after this story's edit. Pre-existing (not introduced by this story's change to the `defer` bullet itself), but now more valuable to close since `defer` entries carry real, citable ids going forward. Deferred rather than patched in this pass: fixing it means extending the Classify section's shared triage-log format and step 5's `defer` branch — a change to a different part of the file than this story's own scoped edit — and deserves its own focused pass.
  severity: medium
  status: open
  promoted: 2026-08-11 (landing pass for doctor 7-1)

""",
        encoding="utf-8",
    )

    entries = chain.classify_tier3_entries(path)

    assert len(entries) == 1
    entry = entries[0]
    assert entry.shape is chain.Tier3Shape.IDENTIFIED_BULLETED
    assert entry.id == "DW-FU-7-1"
    assert entry.fields["severity"] == "medium"
    assert entry.fields["status"] == "open"
    assert entry.fields["promoted"] == "2026-08-11 (landing pass for doctor 7-1)"


def test_identified_bulleted_shape_with_every_field_as_its_own_dashed_bullet_real_excerpt(
    tmp_path: Path,
) -> None:
    """``_bmad-output/projects/pyforge-doctor/implementation-artifacts/
    deferred-work.md`` lines 573-580 (verbatim) -- a real, live shape the
    doctor tracked-ledger excerpt above does NOT cover: every field of an
    ``IDENTIFIED_BULLETED`` entry written as its OWN top-level
    ``- <key>: value`` bullet (``- origin:``, ``- source_spec:``,
    ``- summary:``, ``- status:``), never as 2-space-indented
    continuations. Before the 2026-08-28 fix, the block-ending "sibling
    bulleted line" rule fired on ``- source_spec:`` even inside a
    header-owned block, truncating this entry to just its ``origin``
    field and misreading the rest (``source_spec``/``summary``/``status``)
    as a spurious, unrelated ``LEGACY_FLAT`` orphan with no ``summary`` of
    its own -- live-confirmed as 3 of the 4 real "blank/whitespace-only
    summary" collisions ``deferred_work_promote.py --fix`` reported
    fleet-wide that session (the other 1 was steward's ``DW-FU-11-4``,
    the identical shape)."""
    path = tmp_path / "deferred-work.md"
    path.write_text(
        """### DW-FU-12-4: A glob-less, trailing-slash spec-surface entry that can never match — foreign defect surfaced by Story 12.4's review

- origin: review-deferred (Story 12.4 pass 2, Blind Hunter, low)
- source_spec: `spec-12-4-dream-chain-gap-count-surfaces-in-the-ambient-attention-block.md`
- summary: `spec-dream-to-code-model-self-verification/SPEC.md:13` declares the glob-less, trailing-slash surface entry `.claude/skills/conda-forge-expert/tests/meta/`, which `chain.py::_glob_to_re`'s exact-match rule can never match — the directory is actually governed by pyforge-mason's `spec-packaging-factory` blanket glob. Pre-existing foreign defect (that spec is marshal-owned), surfaced incidentally; not this story's fix to make.
- status: open
- relayed: 2026-08-21 — minted in the story worktree's ephemeral Tier-3 file, re-appended to the shared checkout at landing per the spec's Auto Run Result instruction.

### DW-FU-12-5: A corrupt/hand-mangled committed baseline dies with a raw JSONDecodeError on scoped stamps

- origin: review-deferred (Story 12.5, low, both hunters)
- source_spec: `spec-12-5-the-spec-surface-baseline-write-race-is-closed.md`
- summary: `_read_baseline()` (and the pre-fix expression before it) raises a raw `json.JSONDecodeError` when `scripts/.spec-surface-baseline.json` is corrupt — pre-existing; a friendly diagnostic naming the file and the recover path (re-stamp) is the remedy. Deliberately NOT an `except -> {}` fallback, which would reintroduce the drop-every-other-spec hazard the review rejected.
- status: open
- relayed: 2026-08-21 — re-appended to the shared checkout at landing (story-worktree Tier-3 is ephemeral).
""",
        encoding="utf-8",
    )

    entries = chain.classify_tier3_entries(path)

    assert len(entries) == 2, entries
    first, second = entries
    assert first.shape is chain.Tier3Shape.IDENTIFIED_BULLETED
    assert first.id == "DW-FU-12-4"
    assert list(first.fields.keys()) == [
        "origin",
        "source_spec",
        "summary",
        "status",
    ]  # "relayed:" is not in _KNOWN_FIELD_KEYS, correctly ends the block there (pre-existing, deliberate)
    assert "chain.py::_glob_to_re" in first.fields["summary"]
    assert first.fields["status"] == "open"

    assert second.shape is chain.Tier3Shape.IDENTIFIED_BULLETED
    assert second.id == "DW-FU-12-5"
    assert "JSONDecodeError" in second.fields["summary"]

    # The regression proof: neither entry's real content spilled out as a
    # separate, spurious LEGACY_FLAT orphan.
    assert not any(e.id is None for e in entries), entries


def test_identified_bulleted_all_dashed_fields_does_not_swallow_a_real_trailing_orphan(
    tmp_path: Path,
) -> None:
    """The header-owned block's own claim must still end at the next
    HEADING (per ``_consume_identified_entry``'s own documented promise) --
    not run away and swallow a genuinely separate, TRAILING headerless
    entry that also happens to use the all-dashed-fields shape. Mirrors
    ``_bmad-output/projects/pyforge-steward/implementation-artifacts/
    deferred-work.md`` lines 702-712 (verbatim): ``DW-FU-11-4`` (all-dashed)
    immediately followed by a headerless ``- source_spec:`` orphan using
    the ORIGINAL, correct (indented-continuation) shape."""
    path = tmp_path / "deferred-work.md"
    path.write_text(
        """### DW-FU-11-4: `langflow_integration/tests.py` keeps an unguarded `cursor.fetchone()[0]`

- origin: review-deferred (Story 11.4, low)
- source_spec: `spec-11-4-isolation-and-statelessness-proven.md`
- summary: the identical `cursor.fetchone()[0]` pattern Story 11.4's own gates forced a None-guard for (mypy `[index]`) survives unguarded in `langflow_integration/tests.py` — latent only because that file sits outside the `mypy platformapp config tests` surface. Pre-existing; the story treated the file as read-only.
- status: open
- relayed: 2026-08-21 — re-appended to the shared checkout at landing (story-worktree Tier-3 is ephemeral).

- source_spec: `_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-34-1-read-only-live-attach.md`
  summary: Federated-read and write-refused tests skip when the DuckDB `postgres` extension is not already in the local cache, so a CI image without that cache can stay green without proving FR-46 live ATTACH.
  evidence: `requires_postgres_ext` skipif in `test_read_only_live_attach.py`. Spec allowed AST/string gates for INSTALL; live ATTACH still needs a provisioned cache. Not a 34.1 product-path change.
""",
        encoding="utf-8",
    )

    entries = chain.classify_tier3_entries(path)

    assert len(entries) == 2, entries
    header, trailing_orphan = entries

    assert header.shape is chain.Tier3Shape.IDENTIFIED_BULLETED
    assert header.id == "DW-FU-11-4"
    assert list(header.fields.keys()) == [
        "origin",
        "source_spec",
        "summary",
        "status",
    ]  # "relayed:" is not in _KNOWN_FIELD_KEYS, correctly ends the block there (pre-existing, deliberate)
    assert "cursor.fetchone()[0]" in header.fields["summary"]

    # The genuinely separate trailing entry is its OWN orphan, not absorbed.
    assert trailing_orphan.shape is chain.Tier3Shape.LEGACY_FLAT
    assert trailing_orphan.id is None
    assert "spec-34-1-read-only-live-attach" in trailing_orphan.fields["source_spec"]
    assert "FR-46 live ATTACH" in trailing_orphan.fields["summary"]


def test_headerless_stacked_entries_still_end_at_the_next_dashed_bullet(
    tmp_path: Path,
) -> None:
    """The fix is scoped to HEADER-owned blocks only -- a headerless
    (LEGACY_FLAT) block has no heading to bound its own span, so a dashed
    ``- source_spec:`` bullet must still, deliberately, end it exactly as
    before. Two back-to-back headerless entries (the dominant real shape
    fleet-wide, e.g. atlas's own Tier-3) must classify as TWO separate
    entries, never merged into one."""
    path = tmp_path / "deferred-work.md"
    path.write_text(
        """- source_spec: `spec-one.md`
  summary: First entry's summary.
  evidence: First entry's evidence.
- source_spec: `spec-two.md`
  summary: Second entry's summary.
  evidence: Second entry's evidence.
""",
        encoding="utf-8",
    )

    entries = chain.classify_tier3_entries(path)

    assert len(entries) == 2, entries
    assert all(e.shape is chain.Tier3Shape.LEGACY_FLAT for e in entries)
    assert all(e.id is None for e in entries)
    assert entries[0].fields["summary"] == "First entry's summary."
    assert entries[1].fields["summary"] == "Second entry's summary."


def test_identified_plain_shape_and_marshal_swallow_regression_real_excerpt(
    tmp_path: Path,
) -> None:
    """``_bmad-output/projects/pyforge-marshal/implementation-artifacts/
    deferred-work.md`` lines 47-58 (verbatim) -- the exact fleet-wide bug
    case this story exists to not repeat. ``### DW-1: ...`` (line 47) uses
    plain, non-bulleted ``origin:``/``source_spec:``/``severity:``/
    ``reason:``/``status:`` keys -- ``_anonymous()`` never satisfies
    ``_ANON_RE`` against any of them, so its in-entry/field-taken state
    never advances past this header. The very next, topically UNRELATED
    headerless ``- source_spec:`` bullet (line 54, about a completely
    different spec) is what ``_anonymous()`` then wrongly treats as
    DW-1's own field (swallowed -- dropped from the anonymous count).

    ``classify_tier3_entries`` must not repeat that: DW-1 classifies
    ``IDENTIFIED_PLAIN`` with its real id, and the line-54 bullet classifies
    ``LEGACY_FLAT`` with ``id=None``, proving it is read as its own, unowned
    entry rather than absorbed into DW-1."""
    path = tmp_path / "deferred-work.md"
    path.write_text(
        """### DW-1: Follow-up review still recommended for 1-1-package-spine-verdict-lattice-findings-registry-and-the-meta-tests-that-enforce-them after the damping cap was spent
origin: review-budget-followup
source_spec: `spec-1-1-package-spine-verdict-lattice-findings-registry-and-the-meta-tests-that-enforce-them.md`
severity: low
reason: The follow-up-review damping cap (limits.max_followup_reviews = 1) was spent with the story finalized (status: done, verify green) while the review pass still recommended an independent follow-up. The work was committed by bmad-loop run 20260725-234618-4c9d; this entry preserves the lingering recommendation for a deliberate later review.
status: open

- source_spec: `_bmad-output/projects/pyforge-marshal/implementation-artifacts/spec-1-2-story-identity-merge-subject-rendering-and-feed-completeness.md`
  summary: `architecture-pyforge-marshal-2026-07-25/ARCHITECTURE-SPINE.md`'s AD-23 rule text still literally says the canonical story key is "purely numeric on both parts," directly contradicting AD-38 (added the same day), which requires an optional ordered suffix to be preserved on read.
  evidence: Confirmed live by reading the architecture file during Story 1.2's implementation: AD-23's rule sentence is unamended even though the 2026-07-25 adversarial review (`architecture-pyforge-marshal-2026-07-25/reviews/review-ad25-39-adversarial-2026-07-25.md`, finding F-12) already flagged this exact contradiction as HIGH and noted the harness's own `bmad-loop run --story` documents accepting a split suffix (`2-6a`). Story 1.2's `core/identity.py` implements the epics.md-and-AD-38-correct behavior (suffix preserved, lowercased) per its own Design Notes, but the architecture document itself was left self-contradictory for the next reader who trusts AD-23's rule text without also reading identity.py's docstring. Pre-existing in already-final planning artifacts, outside this story's declared surface (`core/identity.py`, `core/findings.py`, `core/verdict.py`, their tests).

- source_spec: `_bmad-output/projects/pyforge-marshal/implementation-artifacts/spec-1-3-layered-policy-composition-with-provenance-and-validation.md`
""",
        encoding="utf-8",
    )

    entries = chain.classify_tier3_entries(path)

    assert len(entries) == 3
    header, swallow_victim, truncated_tail = entries

    # DW-1 itself: IDENTIFIED_PLAIN, its own five plain keys, real id.
    assert header.shape is chain.Tier3Shape.IDENTIFIED_PLAIN
    assert header.id == "DW-1"
    assert header.fields["origin"] == "review-budget-followup"
    assert header.fields["status"] == "open"

    # The regression proof: the very next, unrelated bullet is NOT swallowed
    # into DW-1 -- it is its own LEGACY_FLAT entry with id=None.
    assert swallow_victim.shape is chain.Tier3Shape.LEGACY_FLAT
    assert swallow_victim.id is None
    assert "spec-1-2-story-identity-merge" in swallow_victim.fields["source_spec"]

    # DW-FU-8-1: `_anonymous()` agrees with `classify_tier3_entries` now.
    # It used to disagree: a plain-keyed `### DW-n:` header never satisfied
    # `_ANON_RE`, so its claim on "the next anonymous field block I see"
    # stayed open across the blank line and swallowed this topically
    # unrelated bullet, dropping it from the anonymous count -- a Tier-3
    # entry that no `tier3-entry-unidentified` row ever named, and so an
    # entry nothing ever asked anyone to give an id. A header's claim now
    # closes at the blank line that ends its own field block, so both
    # headerless bullets in this excerpt are counted.
    assert chain._anonymous(path) == [swallow_victim.start_line, truncated_tail.start_line]

    assert truncated_tail.shape is chain.Tier3Shape.LEGACY_FLAT
    assert truncated_tail.id is None


def test_wrapped_summary_and_evidence_continuation_lines_join_from_herald_real_excerpt(
    tmp_path: Path,
) -> None:
    """``_bmad-output/projects/pyforge-herald/implementation-artifacts/
    deferred-work.md`` lines 125-151 (verbatim) -- a LEGACY_FLAT entry whose
    ``summary:``/``evidence:`` fields each wrap several physical lines with
    no per-line key. ``fields["summary"]``/``fields["evidence"]`` must hold
    the FULL joined text, not just each field's first physical line."""
    path = tmp_path / "deferred-work.md"
    path.write_text(
        """- source_spec: `_bmad-output/implementation-artifacts/spec-13-2-the-serverless-intermediate-decision-recorded.md`
  summary: `herald snapshot` -- a single command consolidating the three currently-separate,
  mostly-unwired dashboard exporters (`scripts/export_web_snapshot.py`,
  `scripts/export_notices_snapshot.py`, `web/scripts/sync-progress.mjs`) into one, stamping
  `generated_at` on each -- should be built as near-term follow-up, not skipped: it would close
  the shipped v1's real "three hand-cranked snapshot hops" staleness risk (technical research
  risk #1 of 6). Worth prioritizing over routine low-priority ledger sweeps -- the fix candidate
  below is small and fully scoped, not exploratory.
  evidence: `export_web_snapshot.py`'s own docstring (lines 3-8) already designs itself as the
  shared exporter and explicitly anticipates "a future Epic 8/10 snapshot adds a sibling
  export_*_snapshot function here rather than a duplicate script"; `export_notices_snapshot.py`'s
  docstring likewise says "a later story can fold all three into one generic... script once the
  shape each Moment needs is settled" -- deferred there deliberately (Simplicity First,
  YAGNI-until-second-confirmed-use), not because of architectural uncertainty. That uncertainty
  is now resolved: all three exporters exist, ship working output, and their shapes are
  individually stable (confirmed 2026-08-11) -- the deferred precondition ("once the shape... is
  settled") is met. This work is independent of Epic 13's DB/webhook/cron scope (LB-1/2/3): it
  would close a real risk in the CURRENTLY-SHIPPED v1 dashboard regardless of whether or when the
  live backend lands, so it is not gated on any Epic 13 story and does not need insertion into
  Epic 13's own numbering -- it is overdue Epics 9/10 follow-up (whose own Stories 9.4/10.5
  shipped with a docstring explicitly deferring exactly this consolidation "to a later story"),
  not a claim that Epic 9 or 10 is reopened. Currently only `web/scripts/sync-progress.mjs` is
  wired into npm `predev`/`prebuild` (`web/package.json:8-11`); no snapshot JSON anywhere carries
  a `generated_at` field. Fix candidate: add `export_progress_snapshot`/`export_notices_snapshot`
  functions to `export_web_snapshot.py` alongside the existing `export_success_snapshot`, stamp
  `generated_at` in each, expose all three via one `herald snapshot` CLI subcommand (`cli.py`),
  and decide whether it supersedes or complements `sync-progress.mjs`'s npm-hook wiring.
""",
        encoding="utf-8",
    )

    entries = chain.classify_tier3_entries(path)

    assert len(entries) == 1
    entry = entries[0]
    assert entry.shape is chain.Tier3Shape.LEGACY_FLAT
    # `summary:` spans lines 126-132 of the real file (7 physical lines) --
    # only the first is `  summary: ...`, the rest are unmarked wrapped text.
    summary = entry.fields["summary"]
    assert "a single command consolidating the three currently-separate," in summary
    assert "mostly-unwired dashboard exporters" in summary
    assert "not exploratory." in summary
    # `evidence:` spans lines 133-151 (19 physical lines) similarly.
    evidence = entry.fields["evidence"]
    assert "own docstring (lines 3-8) already designs itself as the shared" in evidence
    assert "sync-progress.mjs`'s npm-hook wiring." in evidence


def test_all_four_shapes_plus_one_freeform_bullet_combined_fixture(tmp_path: Path) -> None:
    """Acceptance Criteria row 2: a fixture combining all four shapes plus
    one freeform-prose bullet -- each shape returns its correct
    ``Tier3Shape`` and id-or-None, and the freeform bullet is absent from
    the result."""
    path = tmp_path / "deferred-work.md"
    path.write_text(
        "# Deferred Work\n"
        "\n"
        "- source_spec: `flat-one.md`\n"
        "  summary: a headerless entry\n"
        "\n"
        "## Deferred from: code review of spec-x (2026-01-01)\n"
        "\n"
        "- freeform bullet with no source_spec field at all, skip me\n"
        "\n"
        "- source_spec: `legacy-header-one.md`\n"
        "  summary: owned by the Deferred-from heading above\n"
        "\n"
        "### DW-FU-8-x: a CAP-1-shaped entry\n"
        "- source_spec: `bulleted-one.md`\n"
        "  summary: identified and bulleted\n"
        "\n"
        "### DW-9: a review-budget-followup-shaped entry\n"
        "origin: review-budget-followup\n"
        "source_spec: `plain-one.md`\n"
        "status: open\n",
        encoding="utf-8",
    )

    entries = {e.id or e.fields.get("source_spec"): e for e in chain.classify_tier3_entries(path)}

    assert len(entries) == 4
    flat = entries["`flat-one.md`"]
    assert flat.shape is chain.Tier3Shape.LEGACY_FLAT
    assert flat.id is None

    header = entries["`legacy-header-one.md`"]
    assert header.shape is chain.Tier3Shape.LEGACY_HEADER
    assert header.id is None

    bulleted = entries["DW-FU-8-x"]
    assert bulleted.shape is chain.Tier3Shape.IDENTIFIED_BULLETED
    assert bulleted.fields["source_spec"] == "`bulleted-one.md`"

    plain = entries["DW-9"]
    assert plain.shape is chain.Tier3Shape.IDENTIFIED_PLAIN
    assert plain.fields["source_spec"] == "`plain-one.md`"
    assert plain.fields["origin"] == "review-budget-followup"

    assert not any("freeform bullet" in v for e in entries.values() for v in e.fields.values())


# --- classify_tier3_entries: I/O & Edge-Case Matrix rows not already covered ------


def test_classify_tier3_entries_missing_file_returns_empty_tuple(tmp_path: Path) -> None:
    entries = chain.classify_tier3_entries(tmp_path / "does-not-exist.md")

    assert entries == ()


def test_classify_tier3_entries_never_raises_on_non_utf8_bytes(tmp_path: Path) -> None:
    path = tmp_path / "deferred-work.md"
    path.write_bytes(b"### DW-1: caf\xe9 header\norigin: review-budget-followup\n")

    entries = chain.classify_tier3_entries(path)

    assert len(entries) == 1
    assert entries[0].id == "DW-1"


# --- Story 8.2: mint_id_for_entry --------------------------------------------
#
# Covers every row of the story spec's I/O & Edge-Case Matrix. Where the
# fleet's real tracked ledgers exercise the same edge-case SHAPE the spec's
# own anecdote names, the real ids are used (embedded as verbatim excerpts,
# mirroring this file's own real-excerpt discipline above) rather than
# fabricated ones -- see each test's docstring for exactly which real file
# and ids it reproduces. Two of the spec's own anecdotal ids
# (`DW-10-5-1..8`, `DW-13-3-1`) had already moved by the time this story was
# implemented (2026-08-15 same-day ledger churn); the real ids used here
# exercise the identical shape instead -- see docstrings.


def _entry_with_source_spec(source_spec: str, start_line: int = 1) -> chain.LegacyEntry:
    return chain.LegacyEntry(
        chain.Tier3Shape.LEGACY_FLAT,
        None,
        start_line,
        start_line,
        {"source_spec": source_spec},
    )


# _derive_story_key ------------------------------------------------------------


def test_derive_story_key_two_digit_groups() -> None:
    assert chain._derive_story_key("`spec-6-1-something.md`") == "6-1"


def test_derive_story_key_multi_digit_groups_both_multi_digit_real_excerpt() -> None:
    """step-04-review.md's own worked example: both numeric groups can be
    multi-digit (`6-10`, not `6-1`). Real `source_spec` value, from
    `_bmad-output/projects/pyforge-marshal/planning-artifacts/
    deferred-work-ledger.md`."""
    real = (
        "`_bmad-output/projects/pyforge-marshal/implementation-artifacts/"
        "spec-1-10-render-the-harness-policy-from-the-canonical-effectivepolicy.md`"
    )
    assert chain._derive_story_key(real) == "1-10"


def test_derive_story_key_stops_at_second_numeric_group() -> None:
    """step-04-review.md's own worked example: `spec-2-1-3-way-merge-....md`
    -> `2-1`, never `2-1-3` -- matching stops at the second numeric group."""
    assert chain._derive_story_key("`spec-2-1-3-way-merge-of-something.md`") == "2-1"


def test_derive_story_key_keeps_a_letter_suffix() -> None:
    """I/O matrix row 6. No letter-suffixed spec file exists live in the
    fleet today -- step-04-review.md's own step 2 admits this is "a latent
    shape, not a live one" -- so this is necessarily synthetic. A letter
    suffix must be kept, and must mint under a base distinct from the
    unsuffixed story."""
    assert chain._derive_story_key("`spec-6-1a-something.md`") == "6-1a"
    assert chain._derive_story_key("`spec-6-1a-something.md`") != chain._derive_story_key("`spec-6-1-something.md`")


def test_derive_story_key_falls_back_to_parent_dir_for_generic_stem_real_excerpt() -> None:
    """Real excerpt: `_bmad-output/projects/pyforge-doctor/planning-artifacts/
    deferred-work-ledger.md`'s `DW-CHAIN-COMPLETENESS-1` entry cites a
    durable story spec at `planning-artifacts/specs/
    spec-deferred-work-visibility/SPEC.md` -- stem `SPEC` is one of the
    generic container names step-04-review.md step 2 names by name, so the
    PARENT directory name (`spec-` stripped) is used instead, exactly its
    own worked fallback-slug example ("a fallback slug
    (`deferred-work-visibility`, whose trailing segment is not an
    integer)")."""
    real = (
        "`archive/_bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-deferred-work-visibility/SPEC.md`"
    )
    assert chain._derive_story_key(real) == "deferred-work-visibility"


def test_derive_story_key_bare_filename_with_no_directory_uses_whole_stem_real_excerpt() -> None:
    """Real excerpt: `_bmad-output/projects/pyforge-atlas/
    implementation-artifacts/deferred-work.md`'s real `source_spec` value
    (also used by this file's own
    ``test_legacy_flat_shape_from_atlas_real_excerpt`` above) has no
    `spec-<digits>-<digits>` key and no directory to fall back to -- the
    whole sanitized stem is used verbatim."""
    assert (
        chain._derive_story_key("`a1-scaffold-the-kedro-pixi-project-via-nebi.md`")
        == "a1-scaffold-the-kedro-pixi-project-via-nebi"
    )


def test_derive_story_key_raises_on_empty_or_blank_source_spec() -> None:
    with pytest.raises(ValueError):
        chain._derive_story_key("")
    with pytest.raises(ValueError):
        chain._derive_story_key("   ")
    with pytest.raises(ValueError):
        chain._derive_story_key("``")


# _collect_dw_tokens -------------------------------------------------------------


def test_collect_dw_tokens_missing_files_contribute_nothing(tmp_path: Path) -> None:
    assert (
        chain._collect_dw_tokens(
            tmp_path / "tier3-missing.md",
            tmp_path / "tracked-missing.md",
        )
        == set()
    )


def test_collect_dw_tokens_unions_both_files_and_harvests_prose_not_just_headings(
    tmp_path: Path,
) -> None:
    """Boundaries: collect every `DW-` token anywhere in the text, from
    BOTH files -- not just headings, and not just one file."""
    tier3 = tmp_path / "deferred-work.md"
    tier3.write_text("### DW-FU-6-1\nsee also DW-FU-6-2 in prose, no heading of its own\n", encoding="utf-8")
    tracked = tmp_path / "deferred-work-ledger.md"
    tracked.write_text("### DW-FU-5-1\n", encoding="utf-8")

    assert chain._collect_dw_tokens(tier3, tracked) == {"DW-FU-6-1", "DW-FU-6-2", "DW-FU-5-1"}


def test_collect_dw_tokens_unreadable_file_degrades_visibly_not_silently(
    tmp_path: Path,
) -> None:
    """Review Triage Log 2026-08-15, item 1 (HIGH): an unreadable file used
    to degrade SILENTLY to "contributes nothing" (`except Exception:
    continue`), which can mask an already-minted id and produce a duplicate
    mint -- exactly the failure this whole module exists to prevent
    (`_probe`/`_is_file`'s own masking-prevention philosophy). Narrowed to
    `except OSError`, and the degrade is now VISIBLE: it raises, mirroring
    `_load_deferred_work_baseline`'s own "visible on failure" precedent,
    rather than the removed docstring's now-incorrect "residual risk
    accepted" framing."""
    d = tmp_path / "locked"
    d.mkdir()
    tier3 = d / "deferred-work.md"
    tier3.write_text("### DW-FU-6-1\n", encoding="utf-8")
    d.chmod(0o000)
    try:
        with pytest.raises(OSError):
            chain._collect_dw_tokens(tier3, tmp_path / "does-not-exist.md")
    finally:
        d.chmod(0o755)


def test_mint_id_for_entry_unreadable_ledger_propagates_not_silently_empty(
    tmp_path: Path,
) -> None:
    """The same visible-degrade fix, exercised end-to-end through
    `mint_id_for_entry` itself -- the caller must not silently proceed as
    if an unreadable ledger were simply empty."""
    d = tmp_path / "locked"
    d.mkdir()
    tier3 = d / "deferred-work.md"
    tier3.write_text("### DW-FU-6-1\n", encoding="utf-8")
    d.chmod(0o000)
    try:
        with pytest.raises(OSError):
            chain.mint_id_for_entry(
                _entry_with_source_spec("`spec-6-1-something.md`"),
                "doctor",
                tier3,
                tmp_path / "does-not-exist.md",
            )
    finally:
        d.chmod(0o755)


# _next_free_suffix ---------------------------------------------------------------


def test_next_free_suffix_returns_none_when_nothing_collected() -> None:
    assert chain._next_free_suffix("DW-FU-7-1", set()) is None


def test_next_free_suffix_bare_base_id_counts_as_one() -> None:
    assert chain._next_free_suffix("DW-FU-6-1", {"DW-FU-6-1"}) == 2


def test_next_free_suffix_numeric_not_lexicographic_comparison() -> None:
    """`9 < 10` numerically but `"9" > "10"` lexicographically -- the
    highest counting suffix must be picked numerically."""
    collected = {"DW-FU-1-1-2", "DW-FU-1-1-9", "DW-FU-1-1-10"}
    assert chain._next_free_suffix("DW-FU-1-1", collected) == 11


def test_next_free_suffix_ignores_non_integer_remainder() -> None:
    """A `-draft` suffix and a longer dotted/multi-segment tail both reserve
    nothing."""
    collected = {"DW-FU-1-1-draft", "DW-FU-1-1-2-3"}
    assert chain._next_free_suffix("DW-FU-1-1", collected) is None


def test_next_free_suffix_whole_remainder_must_be_integer_not_last_segment() -> None:
    """step-04-review.md's own worked example: mason's real `DW-1-10-1`
    must not count toward base `DW-1-1`'s suffix, even though its LAST
    segment (`1`) looks like a valid suffix number -- the WHOLE remainder
    (`0-1`) is judged, and it is not a plain integer."""
    assert chain._next_free_suffix("DW-1-1", {"DW-1-10-1"}) is None


# mint_id_for_entry ----------------------------------------------------------------


def test_mint_id_for_entry_non_mason_no_collision(tmp_path: Path) -> None:
    """I/O matrix row 1: station=doctor, nothing collected for `DW-doctor-
    7-1*` -> bare `DW-doctor-7-1` (vocabulary Dream Ruling 14: every new
    mint carries the real station token, replacing the old generic `FU`
    placeholder)."""
    entry = _entry_with_source_spec("`spec-7-1-something-brand-new.md`")
    result = chain.mint_id_for_entry(
        entry,
        "doctor",
        tmp_path / "no-tier3.md",
        tmp_path / "no-tracked.md",
    )
    assert result == "DW-doctor-7-1"


def test_mint_id_for_entry_non_mason_bare_already_taken(tmp_path: Path) -> None:
    """I/O matrix row 2, new-grammar shape (Ruling 14): a `DW-doctor-10-1`
    sibling already collected for the same story (`10-1`) must be suffixed
    past: `DW-doctor-10-1-2`. `_bmad-output/projects/pyforge-steward/
    planning-artifacts/deferred-work-ledger.md` line 222 carries the
    pre-ruling `DW-FU-10-1` shape for this same story (proof the "harvest
    prose, not just headings" rule still applies) -- that id is untouched
    on disk (no retro-rename) and, by construction, no longer shares a
    prefix with any new-grammar base, so it cannot suffix-collide with a
    fresh mint; this test's fixture uses the new shape instead to prove the
    suffix-continuation logic still holds under it."""
    tracked = tmp_path / "deferred-work-ledger.md"
    tracked.write_text(
        "  promoted: 2026-08-15 — promoted from Tier-3 "
        "`implementation-artifacts/deferred-work.md` (id `DW-doctor-10-1` there) "
        "during the pre-shutdown deferred-work audit.\n",
        encoding="utf-8",
    )
    entry = _entry_with_source_spec("`spec-10-1-something.md`")
    result = chain.mint_id_for_entry(entry, "doctor", tmp_path / "no-tier3.md", tracked)
    assert result == "DW-doctor-10-1-2"


def test_mint_id_for_entry_non_mason_suffix_continuation(tmp_path: Path) -> None:
    """I/O matrix row 3, new-grammar shape (Ruling 14). `_bmad-output/
    projects/pyforge-steward/planning-artifacts/deferred-work-ledger.md`
    carries the pre-ruling shape for story `9-3` (`DW-FU-9-3` bare plus
    `DW-FU-9-3-2` through `DW-FU-9-3-10`, untouched on disk); this fixture
    mirrors that same suffix run under the new `DW-doctor-9-3...` shape to
    prove minting for the same story continues past the highest, `-10`, to
    `-11` -- numerically, never by re-using the bare id or restarting at
    `-1`."""
    tracked = tmp_path / "deferred-work-ledger.md"
    tracked.write_text(
        "  promoted: 2026-08-15 — promoted from Tier-3 "
        "`implementation-artifacts/deferred-work.md` (id `DW-doctor-9-3` there) "
        "during the pre-shutdown deferred-work audit.\n"
        "  promoted: 2026-08-15 — promoted from Tier-3 "
        "`implementation-artifacts/deferred-work.md` (id `DW-doctor-9-3-2` there) "
        "during the pre-shutdown deferred-work audit.\n"
        "  promoted: 2026-08-15 — promoted from Tier-3 "
        "`implementation-artifacts/deferred-work.md` (id `DW-doctor-9-3-3` there) "
        "during the pre-shutdown deferred-work audit.\n"
        "  promoted: 2026-08-15 — promoted from Tier-3 "
        "`implementation-artifacts/deferred-work.md` (id `DW-doctor-9-3-4` there) "
        "during the pre-shutdown deferred-work audit.\n"
        "  promoted: 2026-08-15 — promoted from Tier-3 "
        "`implementation-artifacts/deferred-work.md` (id `DW-doctor-9-3-5` there) "
        "during the pre-shutdown deferred-work audit.\n"
        "  promoted: 2026-08-15 — promoted from Tier-3 "
        "`implementation-artifacts/deferred-work.md` (id `DW-doctor-9-3-6` there) "
        "during the pre-shutdown deferred-work audit.\n"
        "  promoted: 2026-08-15 — promoted from Tier-3 "
        "`implementation-artifacts/deferred-work.md` (id `DW-doctor-9-3-7` there) "
        "during the pre-shutdown deferred-work audit.\n"
        "  promoted: 2026-08-15 — promoted from Tier-3 "
        "`implementation-artifacts/deferred-work.md` (id `DW-doctor-9-3-8` there) "
        "during the pre-shutdown deferred-work audit.\n"
        "  promoted: 2026-08-15 — promoted from Tier-3 "
        "`implementation-artifacts/deferred-work.md` (id `DW-doctor-9-3-9` there) "
        "during the pre-shutdown deferred-work audit.\n"
        "  promoted: 2026-08-15 — promoted from Tier-3 "
        "`implementation-artifacts/deferred-work.md` (id `DW-doctor-9-3-10` there) "
        "during the pre-shutdown deferred-work audit.\n",
        encoding="utf-8",
    )
    entry = _entry_with_source_spec("`spec-9-3-something.md`")
    result = chain.mint_id_for_entry(entry, "doctor", tmp_path / "no-tier3.md", tracked)
    assert result == "DW-doctor-9-3-11"


def test_mint_id_for_entry_mason_no_suffix_collected(tmp_path: Path) -> None:
    """I/O matrix row 4, post-Ruling-14: mason now mints under the same
    bare-when-free convention as every other station -- `DW-mason-2-1`,
    with the real station token where mason previously had none and
    every other station carried the generic `FU` placeholder instead.
    Mason's old always-suffixed special case (`DW-{story}-<n>`, never
    bare) is retired for new mints; the 1338 existing ids it already
    produced are untouched."""
    entry = _entry_with_source_spec("`spec-2-1-something-brand-new.md`")
    result = chain.mint_id_for_entry(
        entry,
        "mason",
        tmp_path / "no-tier3.md",
        tmp_path / "no-tracked.md",
    )
    assert result == "DW-mason-2-1"


def test_mint_id_for_entry_mason_dw_1_10_1_does_not_count_toward_1_1_real_excerpt(
    tmp_path: Path,
) -> None:
    """I/O matrix row 5 and this story's Acceptance Criteria row 2, against
    a VERBATIM excerpt of `_bmad-output/projects/pyforge-mason/
    planning-artifacts/deferred-work-ledger.md` lines 57-64 -- mason's real
    pre-ruling `DW-1-10-1` entry (untouched on disk; no retro-rename).
    Minting for a NEW orphan whose derived story is `1-1` must not be
    skipped past it: under the new grammar the mint is `DW-mason-1-1`,
    mason's normal bare-when-free mint for a story with nothing collected
    under the NEW shape -- the old-shaped `DW-1-10-1` shares no prefix with
    it at all, so it trivially cannot count toward its suffix either way."""
    tracked = tmp_path / "deferred-work-ledger.md"
    tracked.write_text(
        "### DW-1-10-1\n"
        "\n"
        "- source_spec: `_bmad-output/implementation-artifacts/"
        "spec-1-10-configuration-surface-logging-and-child-output-streaming.md`\n"
        "  summary: follow-up review still recommended for 1-10 after the "
        "damping cap was spent — an independent pass is owed on the "
        "configuration surface, logging, and child-output streaming.\n"
        "  evidence: the follow-up-review damping cap "
        "(`limits.max_followup_reviews = 2`) was spent with the story "
        "finalized (status `done`, verify green) while the review pass "
        "still recommended an independent follow-up. Committed by bmad-loop "
        "run `20260809-231234-a3cb`. 1-10 also ran to both ceilings — dev "
        "attempt 2/2 and review cycle 3/3 — and cleared on its LAST cycle "
        "rather than escalating, which is exactly the profile where an "
        "independent pass is worth spending.\n"
        "  promoted: 2026-08-10 — promoted from Tier-3 "
        "`implementation-artifacts/deferred-work.md` (id `DW-1` there) under "
        "THIS ledger's own `DW-<story>-<n>` convention (`DW-1-3-1`, "
        "`DW-1-4-1`, `DW-1-4-2`), which differs from doctor's and atlas's "
        "`DW-FU-<story>`; the station's own precedent wins. A generic `DW-1` "
        "would collide with the next damped story, and Tier-3 is gitignored "
        "so the entry would not survive a clone. Marshal Story 4.13 — "
        "landed earlier today in PR #381 — exists to make this promotion an "
        "obligation of the story rather than archaeology someone performs "
        "later.\n"
        "  status: open\n",
        encoding="utf-8",
    )
    entry = _entry_with_source_spec("`spec-1-1-something-brand-new.md`")
    result = chain.mint_id_for_entry(entry, "mason", tmp_path / "no-tier3.md", tracked)
    assert result == "DW-mason-1-1"


def test_mint_id_for_entry_letter_suffixed_story_key_distinct_from_unsuffixed(
    tmp_path: Path,
) -> None:
    """I/O matrix row 6 -- necessarily synthetic (no letter-suffixed spec
    file exists live in the fleet today, step-04-review.md's own
    admission)."""
    no_tier3 = tmp_path / "no-tier3.md"
    no_tracked = tmp_path / "no-tracked.md"
    result_a = chain.mint_id_for_entry(
        _entry_with_source_spec("`spec-6-1a-something.md`"),
        "doctor",
        no_tier3,
        no_tracked,
    )
    result_plain = chain.mint_id_for_entry(
        _entry_with_source_spec("`spec-6-1-something.md`"),
        "doctor",
        no_tier3,
        no_tracked,
    )
    assert result_a == "DW-doctor-6-1a"
    assert result_plain == "DW-doctor-6-1"


def test_mint_id_for_entry_raises_on_missing_source_spec_field(tmp_path: Path) -> None:
    """I/O matrix row 7 and this story's Acceptance Criteria row 3: no
    `source_spec` field at all -> raise, never mint a phantom
    `DW-`-prefixed-nothing id."""
    entry = chain.LegacyEntry(chain.Tier3Shape.LEGACY_FLAT, None, 12, 12, {})
    with pytest.raises(ValueError, match="line 12"):
        chain.mint_id_for_entry(
            entry,
            "doctor",
            tmp_path / "no-tier3.md",
            tmp_path / "no-tracked.md",
        )


def test_mint_id_for_entry_raises_on_blank_source_spec_field(tmp_path: Path) -> None:
    entry = _entry_with_source_spec("   ")
    with pytest.raises(ValueError):
        chain.mint_id_for_entry(
            entry,
            "doctor",
            tmp_path / "no-tier3.md",
            tmp_path / "no-tracked.md",
        )


def test_mint_id_for_entry_never_writes_to_either_path(tmp_path: Path) -> None:
    """Boundaries: 'Never write to tier3_path/tracked_path' -- pure
    computation, no side effects."""
    tier3 = tmp_path / "deferred-work.md"
    tracked = tmp_path / "deferred-work-ledger.md"
    tier3.write_text("### DW-FU-3-1\n", encoding="utf-8")
    tracked.write_text("### DW-FU-3-1\n", encoding="utf-8")
    tier3_before = tier3.read_bytes()
    tracked_before = tracked.read_bytes()

    chain.mint_id_for_entry(
        _entry_with_source_spec("`spec-3-1-something.md`"),
        "doctor",
        tier3,
        tracked,
    )

    assert tier3.read_bytes() == tier3_before
    assert tracked.read_bytes() == tracked_before


def test_mint_id_for_entry_station_is_never_derived_from_ambient_state(tmp_path: Path) -> None:
    """Design Notes: `station` is an explicit caller-supplied parameter,
    never resolved from ambient active-project state -- an arbitrary KNOWN
    station string mints under its OWN token, never a generic placeholder
    (updated 2026-08-15: the original used a garbage `"unknown"` value, but
    Review Triage Log item 3 now requires an unrecognized station to raise
    rather than silently fall through -- see
    `test_mint_id_for_entry_unrecognized_station_raises` for that case;
    `"atlas"` here is a real, known station)."""
    result = chain.mint_id_for_entry(
        _entry_with_source_spec("`spec-11-1-something.md`"),
        "atlas",
        tmp_path / "no-tier3.md",
        tmp_path / "no-tracked.md",
    )
    assert result == "DW-atlas-11-1"


# Review Triage Log 2026-08-15, item 3 (HIGH): station-string robustness ----------


def test_mint_id_for_entry_mason_station_variants_normalize_to_mason_branch(
    tmp_path: Path,
) -> None:
    """`"pyforge-mason"`, `"Mason"`, and `" mason "` must all normalize to
    the same literal `mason` station token in the minted id -- normalizing
    common variants defensively is zero-cost and the safer choice given
    `station` is caller-supplied."""
    no_tier3, no_tracked = tmp_path / "no-tier3.md", tmp_path / "no-tracked.md"
    for station in ("pyforge-mason", "Mason", " mason "):
        result = chain.mint_id_for_entry(
            _entry_with_source_spec("`spec-2-1-something-brand-new.md`"),
            station,
            no_tier3,
            no_tracked,
        )
        assert result == "DW-mason-2-1", station


def test_mint_id_for_entry_unrecognized_station_raises(tmp_path: Path) -> None:
    """An unrecognized or empty/blank station must raise, never silently
    fall through to the generic FU-prefixed branch -- the exact defect
    Blind Hunter + Edge Case Hunter found live (a garbage value silently
    corrupting mason's id shape with no symptom)."""
    entry = _entry_with_source_spec("`spec-1-1-something.md`")
    for bad_station in ("", "   ", "not-a-station", "pyforge-unknown"):
        with pytest.raises(ValueError):
            chain.mint_id_for_entry(
                entry,
                bad_station,
                tmp_path / "no-tier3.md",
                tmp_path / "no-tracked.md",
            )


def test_mint_id_for_entry_mason_bare_legacy_id_already_collected_real_excerpt(
    tmp_path: Path,
) -> None:
    """Review Triage Log 2026-08-15, item 9: no end-to-end test previously
    exercised mason's BARE (non-suffixed) legacy id already-collected case
    through `mint_id_for_entry` itself -- only unit-tested directly against
    `_next_free_suffix`. Post-Ruling-14, that pre-existing bare legacy id
    (`DW-1-1`, no station token, untouched on disk) shares no prefix with
    the new-grammar base (`DW-mason-1-1`), so it cannot suffix-collide with
    a fresh mint for the same story: the new mint comes out bare too,
    exactly as it would for any other story with nothing collected under
    the new shape."""
    tracked = tmp_path / "deferred-work-ledger.md"
    tracked.write_text("### DW-1-1\n\n- status: open\n", encoding="utf-8")
    entry = _entry_with_source_spec("`spec-1-1-something-else.md`")
    result = chain.mint_id_for_entry(entry, "mason", tmp_path / "no-tier3.md", tracked)
    assert result == "DW-mason-1-1"


# Review Triage Log 2026-08-15, item 4 (medium): guard against re-minting ---------


def test_mint_id_for_entry_raises_if_entry_already_has_an_id(tmp_path: Path) -> None:
    """A plausible Story 8.3 caller mistake: minting a fresh id for an entry
    that already carries one (an `IDENTIFIED_*` shape) must raise rather
    than produce a redundant, orphaned id."""
    entry = chain.LegacyEntry(
        chain.Tier3Shape.IDENTIFIED_PLAIN,
        "DW-FU-5-1",
        10,
        10,
        {"source_spec": "`spec-5-1-something.md`"},
    )
    with pytest.raises(ValueError, match="DW-FU-5-1"):
        chain.mint_id_for_entry(
            entry,
            "doctor",
            tmp_path / "no-tier3.md",
            tmp_path / "no-tracked.md",
        )


# vocabulary Dream Ruling 13: `mint_sweep_id` -- the second of the two blessed
# `DW-` families, mirroring `mint_id_for_entry`'s own test shapes above rather
# than a second test pattern.


def test_mint_sweep_id_no_collision_mints_bare(tmp_path: Path) -> None:
    """Nothing collected for `DW-doctor-vocab-2026-09-25*` -> bare
    `DW-doctor-vocab-2026-09-25` (Ruling 14: every new mint, sweep-scoped or
    story-scoped, carries the real station token)."""
    result = chain.mint_sweep_id(
        "vocab",
        "doctor",
        "2026-09-25",
        tmp_path / "no-tier3.md",
        tmp_path / "no-tracked.md",
    )
    assert result == "DW-doctor-vocab-2026-09-25"


def test_mint_sweep_id_bare_already_taken_suffixes_past_it(tmp_path: Path) -> None:
    """A `DW-doctor-vocab-2026-09-25` sibling already collected must be
    suffixed past: `DW-doctor-vocab-2026-09-25-2` -- same counting rule as
    `mint_id_for_entry`, reused via `_next_free_suffix`, never reimplemented."""
    tracked = tmp_path / "deferred-work-ledger.md"
    tracked.write_text("- `DW-doctor-vocab-2026-09-25` — first of this sweep.\n", encoding="utf-8")
    result = chain.mint_sweep_id(
        "vocab",
        "doctor",
        "2026-09-25",
        tmp_path / "no-tier3.md",
        tracked,
    )
    assert result == "DW-doctor-vocab-2026-09-25-2"


def test_mint_sweep_id_suffix_continuation(tmp_path: Path) -> None:
    """A run of `DW-doctor-vocab-2026-09-25-2`..`-9` already collected mints
    `-10` next -- numeric, not lexicographic, comparison."""
    tracked = tmp_path / "deferred-work-ledger.md"
    ids = [f"DW-doctor-vocab-2026-09-25-{n}" for n in range(2, 10)]
    tracked.write_text("\n".join(f"- `{i}`" for i in ids) + "\n", encoding="utf-8")
    result = chain.mint_sweep_id(
        "vocab",
        "doctor",
        "2026-09-25",
        tmp_path / "no-tier3.md",
        tracked,
    )
    assert result == "DW-doctor-vocab-2026-09-25-10"


def test_mint_sweep_id_already_minted_accumulator_prevents_batch_collision(
    tmp_path: Path,
) -> None:
    """`already_minted` folds in exactly as it does for `mint_id_for_entry` --
    a caller minting several sweep ids in one batch, before any is written to
    either ledger file, never collides within that batch."""
    already_minted: set[str] = set()
    first = chain.mint_sweep_id(
        "vocab",
        "doctor",
        "2026-09-25",
        tmp_path / "no-tier3.md",
        tmp_path / "no-tracked.md",
        already_minted=already_minted,
    )
    already_minted.add(first)
    second = chain.mint_sweep_id(
        "vocab",
        "doctor",
        "2026-09-25",
        tmp_path / "no-tier3.md",
        tmp_path / "no-tracked.md",
        already_minted=already_minted,
    )
    assert first == "DW-doctor-vocab-2026-09-25"
    assert second == "DW-doctor-vocab-2026-09-25-2"


def test_mint_sweep_id_unrecognized_station_raises(tmp_path: Path) -> None:
    """`_normalize_station` rejects an unknown station just as it does for
    `mint_id_for_entry` -- reused, not reimplemented."""
    with pytest.raises(ValueError, match="unrecognized station"):
        chain.mint_sweep_id(
            "vocab",
            "not-a-real-station",
            "2026-09-25",
            tmp_path / "no-tier3.md",
            tmp_path / "no-tracked.md",
        )


def test_mint_sweep_id_empty_slug_after_sanitizing_raises(tmp_path: Path) -> None:
    """A slug that sanitizes to nothing (all-punctuation) must raise rather
    than mint a phantom `DW-doctor--2026-09-25` id with an empty segment."""
    with pytest.raises(ValueError, match="non-empty sweep slug"):
        chain.mint_sweep_id(
            "***",
            "doctor",
            "2026-09-25",
            tmp_path / "no-tier3.md",
            tmp_path / "no-tracked.md",
        )


@pytest.mark.parametrize("bad_date", ["2026-9-25", "09-25-2026", "2026-09-25T00:00:00", "not-a-date", ""])
def test_mint_sweep_id_non_iso_date_raises(tmp_path: Path, bad_date: str) -> None:
    """`date_str` must already be a zero-padded ISO date (AGENTS.md "Dates,
    tags and versions") -- this function mints for a caller-supplied sweep
    date, it does not stamp "today" itself, so an unpadded or malformed value
    is rejected rather than silently embedded in a `DW-` id."""
    with pytest.raises(ValueError, match="zero-padded ISO date"):
        chain.mint_sweep_id(
            "vocab",
            "doctor",
            bad_date,
            tmp_path / "no-tier3.md",
            tmp_path / "no-tracked.md",
        )


# vocabulary Dream Ruling 12: `slugify_title` / `mint_story_identity` /
# `StoryIdentity` -- one mint-time slugify for a NEW story's heading, ledger
# key, and spec filename.


@pytest.mark.parametrize(
    ("title", "expected"),
    [
        ("One Mint-Time Slugify", "one-mint-time-slugify"),
        ("Two DW- Families", "two-dw-families"),
        ("  leading and trailing spaces  ", "leading-and-trailing-spaces"),
        ("Apostrophe's Typographic ’Quote’", "apostrophe-s-typographic-quote"),
        ("snake_case_already", "snake-case-already"),
        ("UPPER-CASE", "upper-case"),
    ],
)
def test_slugify_title_closed_alphabet(title: str, expected: str) -> None:
    """Lowercase, collapse every run outside `[a-z0-9]` to one `-`, trim
    leading/trailing `-` -- closed over `^[a-z0-9]+(-[a-z0-9]+)*$` by
    construction, unlike the 14 of 952 existing ledger keys a looser regex
    let an underscore, non-ASCII character, or collapsed apostrophe through
    (Dream "The shapes", finding 3)."""
    result = chain.slugify_title(title)
    assert result == expected
    assert re.match(r"^[a-z0-9]+(-[a-z0-9]+)*$", result)


def test_slugify_title_all_punctuation_raises() -> None:
    """A title that slugifies to nothing (all-punctuation) must raise rather
    than mint an empty slug segment."""
    with pytest.raises(ValueError, match="non-empty slug"):
        chain.slugify_title("***")


def test_mint_story_identity_derives_all_three_spellings_from_one_pair() -> None:
    """Ruling 12: heading is human-canonical; ledger key and spec filename
    both derive from it mechanically via `slugify_title` -- the exact gap
    the Dream measured (53 of 842 existing number-pairs carry a different
    slug in their ledger key than in their spec filename)."""
    result = chain.mint_story_identity("59.5", "One Mint-Time Slugify And Two DW- Families")
    assert result == chain.StoryIdentity(
        heading="### Story 59.5: One Mint-Time Slugify And Two DW- Families",
        ledger_key="59-5-one-mint-time-slugify-and-two-dw-families",
        spec_filename="spec-59-5-one-mint-time-slugify-and-two-dw-families.md",
    )


def test_mint_story_identity_letter_suffixed_story_number() -> None:
    """The fleet's own real shape includes an optional single trailing
    letter on the story half (e.g. `22.4a`) -- carried through to both the
    heading and the ledger key, lowercased in the ledger key."""
    result = chain.mint_story_identity("22.4A", "Some Title")
    assert result.heading == "### Story 22.4A: Some Title"
    assert result.ledger_key == "22-4a-some-title"
    assert result.spec_filename == "spec-22-4a-some-title.md"


@pytest.mark.parametrize("bad_number", ["59", "59.", ".5", "59.5.1", "fifty-nine.5", ""])
def test_mint_story_identity_malformed_number_raises(bad_number: str) -> None:
    """A number that doesn't match the fleet's own `\\d+\\.\\d+[A-Za-z]?`
    shape (952/952) must raise rather than mint a malformed heading."""
    with pytest.raises(ValueError, match="dotted"):
        chain.mint_story_identity(bad_number, "Some Title")


def test_mint_story_identity_blank_title_raises() -> None:
    """A blank title carries no information to slugify -- raise rather than
    mint an identity with an empty title segment."""
    with pytest.raises(ValueError, match="blank"):
        chain.mint_story_identity("59.5", "   ")


def test_mint_story_identity_all_punctuation_title_raises() -> None:
    """A title that slugifies to nothing must raise via `slugify_title`,
    surfaced through `mint_story_identity` rather than swallowed."""
    with pytest.raises(ValueError, match="non-empty slug"):
        chain.mint_story_identity("59.5", "***")


# Review Triage Log 2026-08-15, item 5 (medium): backtick/`.md`-stripping boundaries -


def test_derive_story_key_single_leading_backtick_no_matching_pair() -> None:
    """Item 5a: a lone LEADING backtick with no matching trailing one must
    still be handled sensibly, not garbled into the fallback whole-stem
    path with the backtick still attached."""
    assert chain._derive_story_key("`spec-6-1-something.md") == "6-1"


def test_derive_story_key_single_trailing_backtick_immediately_after_md() -> None:
    """Item 5a/5b: a lone TRAILING backtick glued immediately after `.md`
    (no matching leading backtick) must not defeat the `.md`-suffix check --
    the un-stripped backtick used to make `filename.lower().endswith(".md")`
    false, leaving the whole `"...md`"` string as the stem."""
    assert chain._derive_story_key("spec-6-1-something.md`") == "6-1"


def test_derive_story_key_trailing_parenthetical_prose_after_backtick_span_real_excerpt() -> None:
    """Item 5c, VERBATIM real excerpt: `_bmad-output/projects/pyforge-atlas/
    planning-artifacts/deferred-work-ledger.md` line 398's `source_spec`
    value -- a backtick-quoted filename followed by trailing parenthetical
    prose OUTSIDE the backticks (19 lines fleet-wide carry this exact
    shape). Only the backtick-quoted span must be isolated; the trailing
    prose must never reach the derivation."""
    real = "`cfe-atlas-datapipeline-kedro-migration.md` (Story E1, FR-11)"
    assert chain._derive_story_key(real) == "cfe-atlas-datapipeline-kedro-migration"


# Review Triage Log 2026-08-15, item 6 (low): case-insensitive generic stems ------


def test_derive_story_key_generic_stems_are_case_insensitive() -> None:
    """`Spec.md`/`Readme.md`/`INDEX.md` are the same generic container as
    `SPEC.md`/`README.md`/`index.md` under a different casing -- all must
    fall back to the parent directory name, not be treated as a distinct
    (wrong) story key."""
    assert (
        chain._derive_story_key(
            "`archive/_bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-deferred-work-visibility/Spec.md`"
        )
        == "deferred-work-visibility"
    )
    assert (
        chain._derive_story_key(
            "`archive/_bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-deferred-work-visibility/Readme.md`"
        )
        == "deferred-work-visibility"
    )
    assert (
        chain._derive_story_key(
            "`archive/_bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-deferred-work-visibility/INDEX.md`"
        )
        == "deferred-work-visibility"
    )


# Review Triage Log 2026-08-15, item 2 (HIGH): batch-minting accumulator ----------
#
# Fixture below is a VERBATIM excerpt (the `- source_spec:` bullet line,
# repeated -- summary/evidence prose omitted as immaterial to minting, same
# discipline as this file's other real-excerpt tests trimming unrelated
# prose) of `_bmad-output/projects/pyforge-doctor/implementation-artifacts/
# deferred-work.md`'s real 24 `LEGACY_FLAT` orphan entries, all sharing
# `source_spec` `spec-6-4-the-ledger-verdicts-come-home.md` (story key
# `6-4`) -- this IS the SAME live scenario Blind Hunter used, live-verified
# again in this review pass (24 real entries, all 8 real fleet ledgers hold
# 76 total). The tracked-ledger heading line is the identical real
# `### DW-FU-6-4: ...` heading from `_bmad-output/projects/pyforge-doctor/
# planning-artifacts/deferred-work-ledger.md`.

_REAL_6_4_ORPHAN_BULLET = (
    "- source_spec: `_bmad-output/implementation-artifacts/spec-6-4-the-ledger-verdicts-come-home.md`\n"
)
_REAL_6_4_TRACKED_HEADING = (
    "### DW-FU-6-4: Follow-up review still recommended for "
    "6-4-the-ledger-verdicts-come-home after the damping cap was spent\n"
)


def test_mint_id_for_entry_batch_minting_without_accumulator_collides_real_data(
    tmp_path: Path,
) -> None:
    """Regression proof for the ORIGINAL bug, against real data: minting
    repeatedly for entries that share a derived story key, with no
    accumulator threaded through, collides every time -- confirming the
    defect the companion test below then fixes. The tracked heading still
    carries the real pre-ruling `DW-FU-6-4` id (untouched on disk); under
    the new grammar it shares no prefix with the fresh `DW-doctor-6-4`
    base, so nothing is collected for it and every one of the 24 real
    orphans mints the identical bare `DW-doctor-6-4` without an
    accumulator."""
    tier3 = tmp_path / "deferred-work.md"
    tier3.write_text("# Deferred Work\n\n" + _REAL_6_4_ORPHAN_BULLET * 24, encoding="utf-8")
    tracked = tmp_path / "deferred-work-ledger.md"
    tracked.write_text(_REAL_6_4_TRACKED_HEADING, encoding="utf-8")

    entries = chain.classify_tier3_entries(tier3)
    orphans = [e for e in entries if e.id is None]
    assert len(orphans) == 24

    results = [chain.mint_id_for_entry(e, "doctor", tier3, tracked) for e in orphans]
    assert results == ["DW-doctor-6-4"] * 24


def test_mint_id_for_entry_batch_minting_with_accumulator_no_collisions_real_data(
    tmp_path: Path,
) -> None:
    """The fix, against the identical real data above: threading a shared
    `already_minted` accumulator through each call in the batch -- adding
    every returned id to it immediately, matching the source prose's own
    "mint one at a time, write before minting next" discipline -- produces
    24 UNIQUE ids with zero duplicates, where the unfixed code minted
    bare `DW-doctor-6-4` 24 times over."""
    tier3 = tmp_path / "deferred-work.md"
    tier3.write_text("# Deferred Work\n\n" + _REAL_6_4_ORPHAN_BULLET * 24, encoding="utf-8")
    tracked = tmp_path / "deferred-work-ledger.md"
    tracked.write_text(_REAL_6_4_TRACKED_HEADING, encoding="utf-8")

    entries = chain.classify_tier3_entries(tier3)
    orphans = [e for e in entries if e.id is None]
    assert len(orphans) == 24

    already_minted: set[str] = set()
    results = []
    for e in orphans:
        minted = chain.mint_id_for_entry(e, "doctor", tier3, tracked, already_minted)
        already_minted.add(minted)
        results.append(minted)

    assert len(results) == 24
    assert len(set(results)) == 24, "batch minting must not collide within one batch"
    assert results == ["DW-doctor-6-4"] + [f"DW-doctor-6-4-{n}" for n in range(2, 25)]


def test_mint_id_for_entry_accumulator_folds_in_like_a_collected_ledger_id(
    tmp_path: Path,
) -> None:
    """`already_minted` must be treated exactly as if its contents had
    already been read from the ledger files -- a synthetic, minimal proof
    alongside the real-data regression tests above."""
    entry = _entry_with_source_spec("`spec-4-1-something.md`")
    no_tier3, no_tracked = tmp_path / "no-tier3.md", tmp_path / "no-tracked.md"

    first = chain.mint_id_for_entry(entry, "doctor", no_tier3, no_tracked)
    assert first == "DW-doctor-4-1"

    already_minted = {first}
    second = chain.mint_id_for_entry(entry, "doctor", no_tier3, no_tracked, already_minted)
    assert second == "DW-doctor-4-1-2"


# --- Story 25.6, moved by doctor Story 83.7: a plan's deferred list ---------------------------------------------------
#
# A v7 build writes its deferrals as a ``deferred:`` list in its plan's frontmatter, and the initiative's ledger is the
# tracked twin. Each tree is a program store built by the testing kit.

_CANARY_DEFERRAL = {
    "summary": "GitHub-releases fallback for npm-invisible packages",
    "evidence": "bmad-loop 404 on npm",
    "location": "src/pyforge/doctor/sources/bmad_method.py",
    "severity": "medium",
}


def _plan_store(
    target: Path,
    deferred: list[dict[str, str]],
    *,
    ledger: str | None = None,
    plan: bool = True,
    before: dict[str, object] | None = None,
) -> Path:
    """A store whose doctor initiative holds one entry, ``Canary`` (ref 14.1, v6 key ``14-1-canary``), whose plan's
    ``deferred:`` list is ``deferred`` (with ``plan`` False, the story file holds it and there is no plan);
    ``ledger`` is the initiative's ledger, and ``before`` holds frontmatter keys written above ``deferred:``. Returns
    the file that holds the list."""
    frontmatter: dict[str, object] = {"title": "canary", **(before or {}), "deferred": deferred}
    entry = kit.Entry(
        id=1,
        title="Canary",
        v6_key="14-1-canary",
        plan=kit.Plan(status="done", frontmatter=frontmatter) if plan else None,
        story=None if plan else frontmatter,
    )
    built = kit.build_store(
        target,
        (
            kit.Initiative(
                name="doctor",
                epics=(kit.Epic(id=14, title="Canary fixture", entries=(entry,)),),
                deferred_work=ledger,
            ),
        ),
    )
    return built.plans["doctor:14.1"] if plan else built.story_files["doctor:14.1"]


def _intake_block(target: Path) -> str:
    """The ledger block intake writes for the store's one plan deferral: its id minted from the entry's story key."""
    (finding,) = chain.discover_plan_deferrals(target, "doctor")
    new_id = chain.mint_id_for_entry(
        chain.legacy_entry_for_frontmatter_deferral(finding),
        "doctor",
        target / "missing-tier3.md",
        target / "missing-tracked.md",
    )
    return chain.format_frontmatter_intake_entry(new_id, finding)


def test_a_plans_deferral_with_no_twin_fails_deferred_work(tmp_path: Path) -> None:
    """Then (doctor Story 83.7): a plan whose ``deferred:`` entry has no twin in its initiative's ledger FAILs."""
    _write_baseline(tmp_path, {})
    plan = _plan_store(tmp_path, [_CANARY_DEFERRAL], ledger="# empty\n")

    findings = chain.gather_deferred_work(tmp_path)

    only = [f for f in findings if f.check == "spec-frontmatter-only-deferral"]
    assert len(only) == 1, findings
    assert only[0].status is DoctorStatus.FAIL
    assert only[0].evidence["project"] == _label("proj")
    assert only[0].evidence["tier3"] == plan.relative_to(tmp_path).as_posix()


def test_a_plans_deferral_passes_once_intake_has_run(tmp_path: Path) -> None:
    """Then (doctor Story 83.7): the same deferral passes once intake has written its block to the ledger."""
    _write_baseline(tmp_path, {})
    _plan_store(tmp_path, [_CANARY_DEFERRAL], ledger="# empty\n")
    block = _intake_block(tmp_path)
    assert block.startswith("### DW-doctor-14-1"), block
    _write_tracked(tmp_path, "proj", "# empty\n\n" + block + "\n")

    findings = chain.gather_deferred_work(tmp_path)

    assert not any(f.check == "spec-frontmatter-only-deferral" for f in findings), findings


def test_a_ledger_row_naming_the_v6_story_spec_is_the_plans_twin(tmp_path: Path) -> None:
    """A row the v6 intake wrote names the story spec the entry was converted from; the conversion left the
    ledger's lines as they were, so that row is still the plan's twin."""
    _write_baseline(tmp_path, {})
    _plan_store(tmp_path, [_CANARY_DEFERRAL])
    (finding,) = chain.discover_plan_deferrals(tmp_path, "doctor")
    assert finding.aliases == ("spec-14-1-canary.md",)
    legacy = chain.replace(finding, spec_rel="_bmad-output/projects/pyforge-doctor/x/spec-14-1-canary.md")
    _write_tracked(tmp_path, "proj", chain.format_frontmatter_intake_entry("DW-doctor-14-1", legacy) + "\n")

    findings = chain.gather_deferred_work(tmp_path)

    assert not any(f.check == "spec-frontmatter-only-deferral" for f in findings), findings


def test_a_story_files_deferral_with_no_plan_is_read_too(tmp_path: Path) -> None:
    """An entry with no plan yet keeps its frontmatter in its story file; its ``deferred:`` list is read the same."""
    _write_baseline(tmp_path, {})
    story = _plan_store(tmp_path, [_CANARY_DEFERRAL], ledger="# empty\n", plan=False)

    only = [f for f in chain.gather_deferred_work(tmp_path) if f.check == "spec-frontmatter-only-deferral"]

    assert [f.evidence["tier3"] for f in only] == [story.relative_to(tmp_path).as_posix()]


def test_a_deferred_list_after_a_long_surface_is_still_read(tmp_path: Path) -> None:
    """Fix after the review of doctor Story 83.7 (DEFER 2): a plan's ``surface:`` list can run past 9 KB, and the
    ``deferred:`` list below it is read all the same, so ``deferred-work`` sees its finding and intake can clear it."""
    _write_baseline(tmp_path, {})
    surface = [f"src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/module_{n:03}.py" for n in range(130)]
    plan = _plan_store(tmp_path, [_CANARY_DEFERRAL], ledger="# empty\n", before={"surface": surface})
    assert plan.read_text(encoding="utf-8").index("deferred:") > 9 * 1024  # the plant: past the old 8 KB read

    (finding,) = chain.discover_plan_deferrals(tmp_path, "doctor")
    only = [f for f in chain.gather_deferred_work(tmp_path) if f.check == "spec-frontmatter-only-deferral"]

    assert finding.summary == _CANARY_DEFERRAL["summary"]
    assert [f.evidence["tier3"] for f in only] == [plan.relative_to(tmp_path).as_posix()]


def test_flatten_deferred_scalar_marks_truncation_and_records_original_length() -> None:
    # DW-FU-21-8-6: a scalar longer than the limit used to be hard-sliced with no
    # marker (silent, mid-sentence/mid-word data loss). It must now say so, and the
    # original (untruncated) length must be recoverable from the marker itself.
    long_text = "word " * 200  # 1000 chars, well past the 500-char summary limit
    flat = " ".join(long_text.split())
    out = chain._flatten_deferred_scalar(long_text, 500)
    assert "[truncated" in out
    assert str(len(flat)) in out  # original length is recorded, not silently lost
    assert out.startswith(flat[:20])  # the surviving head is real content, not mangled


def test_flatten_deferred_scalar_short_value_is_returned_unmarked() -> None:
    # No truncation occurred -> no marker, exact value preserved (regression guard
    # against over-eagerly appending the marker to values under the limit).
    assert chain._flatten_deferred_scalar("short summary", 500) == "short summary"


def test_spec_frontmatter_deferral_long_summary_is_marked_not_silently_corrupted(
    tmp_path: Path,
) -> None:
    # DW-FU-21-8-6 end-to-end: a spec frontmatter `summary:` over 500 chars must not
    # be silently corrupted mid-sentence in the ingested finding (which becomes both
    # the ledger's `###` heading AND its `summary:` line).
    long_summary = "The widget subsystem silently drops every third request. " * 12
    assert len(long_summary) > 500
    spec_body = (
        "---\n"
        "title: canary\n"
        "status: done\n"
        "deferred:\n"
        f"  - summary: {long_summary.strip()!r}\n"
        "    evidence: seen in prod logs\n"
        "    location: src/pyforge/doctor/sources/widget.py\n"
        "    severity: medium\n"
        "---\n\n# Canary\n"
    )
    spec_path = tmp_path / "spec-long-summary.md"
    spec_path.write_text(spec_body, encoding="utf-8")
    findings, malformed = chain.parse_spec_frontmatter_deferrals(spec_path, project_dir=tmp_path)
    assert not malformed
    assert len(findings) == 1
    summary = findings[0].summary
    assert "[truncated" in summary
    assert str(len(" ".join(long_summary.split()).strip())) in summary


# --- Story 28.1 / CAP-81: line-anchored fences, not the first `---` ------------

_CHAIN_FIXTURES = Path(__file__).resolve().parents[1] / "fixtures" / "chain"


def test_marshal_50_5_fixture_parses_both_deferrals() -> None:
    """The bug that motivated Story 28.1: marshal's tracked
    ``spec-50-5-the-promoter-reads-a-spec-through-its-banner.md`` declares
    TWO ``deferred:`` frontmatter items, but the first item's own
    ``evidence:`` block quotes the literal text ``lines[0] == "---"`` --
    a ``"---"`` substring embedded mid-block. The old
    ``_frontmatter_parse`` (``text.split("---", 2)``) truncated the YAML at
    THAT occurrence instead of the real closing fence, silently losing the
    first item's ``location:`` and the second item entirely (verified,
    during development: before this story's fix, this exact fixture
    produced one deferral with no ``location:`` and fingerprint
    ``fdd6bce25c09``; reverting ``_frontmatter_parse`` to the old
    split-based form and re-running this test reproduces that failure).

    Reads a byte-verbatim SNAPSHOT under ``tests/fixtures/chain/`` -- NOT
    marshal's live planning tree. Provenance: copied from
    ``_bmad-output/projects/pyforge-marshal/planning-artifacts/specs/
    spec-50-5-the-promoter-reads-a-spec-through-its-banner.md`` as landed
    on ``main`` at ``62c09c2e27`` (24,222 bytes), 2026-09-19. A live read
    would let a marshal-only edit to that spec's ``deferred:`` red doctor's
    suite on the next unrelated doctor PR, and CI's ``src/shared/packages/**``
    paths filter cannot fire this lane on the marshal edit (the
    MRS-GATE-001 live-baseline class that blocked this story at pass 0).
    Fingerprints/location/severity cross-checked against the same entries'
    already-hand-reconciled ``origin:``/``severity:`` fields in marshal's
    ``deferred-work-ledger.md`` (``DW-FU-50-5``/``DW-FU-50-6``), which is how
    both were independently verified correct outside this parser."""
    spec_path = _CHAIN_FIXTURES / "spec-50-5-the-promoter-reads-a-spec-through-its-banner.md"
    assert spec_path.is_file()

    fm, unparseable = chain._frontmatter_parse(spec_path)
    assert unparseable is False
    assert len(fm.get("deferred") or []) == 2

    findings, malformed = chain.parse_spec_frontmatter_deferrals(spec_path)
    assert malformed == ()
    assert len(findings) == 2

    first, second = findings
    assert first.location == (
        "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/spec_low_risk.py::parse_declared_low_risk"
    )
    assert first.severity == "medium"
    assert first.fingerprint == "3bc3d91bdf95"  # matches the ledger's own `origin:` line

    assert second.location == (
        "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/promotion.py::_skip_leading_banner"
    )
    assert second.severity == "high"
    assert second.fingerprint == "5434eca8c9e5"


def test_tier3_only_deferral_still_reports_fail(tmp_path: Path) -> None:
    """Loop-run bridge regression: Tier-3-only ids still fire."""
    _write_baseline(tmp_path, {})
    _write_tier3(tmp_path, "proj", "## DW-99\nloop harvest placeholder\n")
    _write_tracked(tmp_path, "proj", "## DW-other\nstatus: open\n")

    findings = chain.gather_deferred_work(tmp_path)

    assert any(f.check == "tier3-only-deferral" for f in findings)


# --- Intake location gate (Story 21.8 / CAP-9) ---------------------------------


def _finding(summary: str, evidence: str, location: str = "") -> chain.SpecDeferredFinding:
    return chain.SpecDeferredFinding(
        summary=summary,
        evidence=evidence,
        location=location,
        severity="",
        fingerprint="fp1",
        spec_path=Path("specs/spec-x/SPEC.md"),
        spec_rel="_bmad-output/projects/p/planning-artifacts/specs/spec-x/SPEC.md",
    )


def test_intake_entry_citing_no_code_has_no_resolvable_location() -> None:
    finding = _finding("deferred to a later story", "out of scope for this pass")
    assert not chain.finding_has_resolvable_location(finding)
    assert "missing resolvable `location:`" in chain.format_intake_location_refusal(finding)


def test_intake_entry_prose_with_slash_is_not_resolvable() -> None:
    finding = _finding(
        "deferred to a later story",
        "out of scope / follow-up pass",
    )
    assert not chain.finding_has_resolvable_location(finding)


def test_intake_entry_citing_code_in_summary_is_resolvable() -> None:
    finding = _finding(
        "fix `scripts/deferred_work_intake.py` gate ordering",
        "out of scope for this pass",
    )
    assert chain.finding_has_resolvable_location(finding)


def test_intake_entry_citing_code_in_evidence_is_resolvable() -> None:
    finding = _finding(
        "tighten the parser",
        "`src/pyforge/doctor/sources/chain.py` over-matches",
    )
    assert chain.finding_has_resolvable_location(finding)


@pytest.mark.parametrize(
    ("location", "resolvable"),
    [
        ("pixi.toml:1248", True),
        ("pixi.toml:1248-1250", True),
        ("pixi.toml", True),
        ("os.replace", False),
        ("os.replace:12", False),
    ],
)
def test_intake_location_that_is_a_bare_file_name_with_a_line_is_resolvable(location: str, resolvable: bool) -> None:
    """Doctor Story 84.5 (DW-doctor-83-7-6): a ``location:`` naming a bare file with its line, ``pixi.toml:1248``, names
    the file as ``pixi.toml`` alone does; a dotted symbol with a line is still none."""
    finding = _finding("a thing", "some prose", location=location)
    assert chain.finding_has_resolvable_location(finding) is resolvable


def test_intake_entry_with_explicit_location_is_resolvable() -> None:
    finding = _finding(
        "a thing",
        "some prose",
        # a join: a bare literal naming a tracked script would read as a live read (steward's scan_strings)
        location="/".join(("scripts", "detectors.py")),
    )
    assert chain.finding_has_resolvable_location(finding)
    block = chain.format_frontmatter_intake_entry("DW-1-3", finding)
    assert "location: scripts/detectors.py" in block


def test_intake_entry_citing_only_a_dotted_symbol_is_not_resolvable() -> None:
    finding = _finding("a thing", "`os.replace` is not atomic on Windows")
    assert not chain.finding_has_resolvable_location(finding)


def test_intake_entry_source_spec_path_does_not_count_as_a_citation() -> None:
    finding = _finding("a thing", "no code named here at all")
    assert not chain.finding_has_resolvable_location(finding)


# --- Story 38.1: a `verified:` line written from now on cites what it read -----------
#
# CAP-29's success clause: every `verified:` line cites a `file:line` or a
# reproduced/measured fact. The deferred-work source FAILs a `verified:` line
# dated on or after `chain.VERIFIED_CITATION_CUTOFF` that cites neither a
# `path:line` nor a backtick-quoted command with its exit code; earlier lines
# are grandfathered and only counted on the OK finding.

_CUTOFF = chain.VERIFIED_CITATION_CUTOFF
_POST = _CUTOFF.isoformat()
_PRE = (_CUTOFF - timedelta(days=1)).isoformat()


def _gather_verified(tmp_path: Path, ledger: str) -> tuple:
    """Gather the deferred-work source over a single ``proj`` whose tracked
    ledger is ``ledger`` (no Tier-3 file, a clean ``{}`` baseline)."""
    _write_baseline(tmp_path, {})
    _write_tracked(tmp_path, "proj", ledger)
    return chain.gather_deferred_work(tmp_path)


def _uncited(findings: tuple) -> list:
    return [f for f in findings if f.check == "verified-line-uncited"]


def test_verified_citation_cutoff_is_the_day_after_the_burn_down() -> None:
    """Design Notes: 937 lines are dated 2026-10-01 (the burn-down's bulk
    pass) and 374 of them cite nothing (measured with the shipped predicate)
    -- a 2026-10-01 cutoff would red ``main``. Pinned so moving it is a
    deliberate, reviewed act."""
    assert date(2026, 10, 2) == chain.VERIFIED_CITATION_CUTOFF


def test_post_cutoff_line_citing_path_and_line_reports_no_finding(tmp_path: Path) -> None:
    findings = _gather_verified(
        tmp_path,
        f"## DW-x-1\nstatus: open\nverified: {_POST} STANDS `chain.py:4344` still keys on the date alone\n",
    )

    assert len(findings) == 1
    assert findings[0].check == "deferred-work"
    assert findings[0].status is DoctorStatus.OK


def test_post_cutoff_bare_line_reports_one_fail_naming_the_entry(tmp_path: Path) -> None:
    findings = _gather_verified(
        tmp_path,
        f"## DW-x-1\nstatus: open\nverified: {_POST} STANDS\n",
    )

    assert len(findings) == 1
    finding = findings[0]
    assert finding.source is Source.DEFERRED_WORK
    assert finding.check == "verified-line-uncited"
    assert finding.status is DoctorStatus.FAIL
    assert finding.evidence["project"] == _label("proj")
    assert finding.evidence["id"] == "DW-x-1"
    assert finding.evidence["uncited_lines"] == 1
    assert f"{_label('proj')}/DW-x-1" in finding.message
    assert _POST in finding.message


def test_a_bare_line_above_the_first_entry_heading_is_judged_too(tmp_path: Path) -> None:
    """Story 41.1 (found while implementing it). The citation walk used to start
    at the FIRST ``DW-`` heading, so a bare post-cutoff line written into a
    ledger's preamble was neither failed nor counted as grandfathered -- it
    read as clean. It is now judged under a named pseudo-id."""
    findings = _gather_verified(
        tmp_path,
        f"# Deferred work\n\nverified: {_POST} STANDS\n\n"
        f"## DW-x-1\nstatus: open\nverified: {_POST} FIXED `chain.py:4344` reads it\n",
    )

    uncited = _uncited(findings)
    assert len(uncited) == 1
    assert uncited[0].evidence["id"] == "(before the first entry)"
    assert uncited[0].evidence["uncited_lines"] == 1


def test_a_pre_cutoff_line_above_the_first_heading_is_grandfathered_not_failed(
    tmp_path: Path,
) -> None:
    """The preamble span obeys the SAME cutoff as an entry span: judging it
    must not retro-fail the lines the burn-down grandfathered."""
    findings = _gather_verified(
        tmp_path,
        f"# Deferred work\n\nverified: {_PRE} STANDS\n\n## DW-x-1\nstatus: open\n",
    )

    assert not _uncited(findings)
    assert findings[0].status is DoctorStatus.OK
    assert "1 pre-cutoff" in findings[0].message


def test_pre_cutoff_bare_line_is_grandfathered_and_counted_on_the_ok_finding(tmp_path: Path) -> None:
    findings = _gather_verified(
        tmp_path,
        f"## DW-x-1\nstatus: open\nverified: {_PRE} STANDS\n"
        f"## DW-x-2\nstatus: open\nverified: {_PRE} still-open\n"
        f"## DW-x-3\nstatus: open\nverified: {_PRE} STANDS `chain.py:4344`\n",
    )

    assert len(findings) == 1
    finding = findings[0]
    assert finding.check == "deferred-work"
    assert finding.status is DoctorStatus.OK
    # Two bare pre-cutoff lines; the cited one is not "grandfathered", it is fine.
    assert finding.evidence["grandfathered_uncited_verified_lines"] == 2


def test_post_cutoff_line_citing_a_command_and_its_exit_code_reports_no_finding(tmp_path: Path) -> None:
    findings = _gather_verified(
        tmp_path,
        f"## DW-x-1\nstatus: open\n"
        f"verified: {_POST} FIXED `pixi run -e pyforge-guild lint-types` exit 0 on this head\n",
    )

    assert [f.check for f in findings] == ["deferred-work"]
    assert findings[0].status is DoctorStatus.OK


def test_post_cutoff_line_citing_a_path_line_range_reports_no_finding(tmp_path: Path) -> None:
    findings = _gather_verified(
        tmp_path,
        f"## DW-x-1\nstatus: open\nverified: {_POST} STANDS .github/workflows/platform-ci.yml:168-236 reads it\n",
    )

    assert [f.check for f in findings] == ["deferred-work"]


def test_cutoff_day_itself_is_judged_and_the_day_before_is_not(tmp_path: Path) -> None:
    """The boundary row: ``>= cutoff`` is judged, ``< cutoff`` is grandfathered."""
    findings = _gather_verified(
        tmp_path,
        f"## DW-x-1\nstatus: open\nverified: {_PRE} STANDS\n## DW-x-2\nstatus: open\nverified: {_POST} STANDS\n",
    )

    uncited = _uncited(findings)
    assert [f.evidence["id"] for f in uncited] == ["DW-x-2"]


def test_a_later_cited_line_does_not_launder_an_earlier_bare_post_cutoff_line(tmp_path: Path) -> None:
    """Reconciliation APPENDS a fresh ``verified:`` line, so every line in the
    entry is judged -- not just the latest one (11.1's ``_verification``)."""
    findings = _gather_verified(
        tmp_path,
        f"## DW-x-1\nstatus: open\n"
        f"verified: {_POST} STANDS\n"
        f"verified: {_POST} STANDS\n"
        f"verified: {_POST} STANDS `chain.py:4344`\n",
    )

    uncited = _uncited(findings)
    assert len(uncited) == 1, "one FAIL per entry, not per line"
    assert uncited[0].evidence["uncited_lines"] == 2


def test_the_fail_names_the_entry_that_owns_the_bare_line(tmp_path: Path) -> None:
    """Entry boundaries: a bare line is attributed to ITS heading, and a
    project/id pair is named per entry."""
    _write_baseline(tmp_path, {})
    _write_tracked(
        tmp_path,
        "alpha",
        f"## DW-a-1\nstatus: open\nverified: {_POST} STANDS `chain.py:4344`\n"
        f"## DW-a-2\nstatus: open\nverified: {_POST} STANDS\n",
    )
    _write_tracked(
        tmp_path,
        "beta",
        f"## DW-b-1\nstatus: open\nverified: {_POST} STANDS\n",
    )

    uncited = _uncited(chain.gather_deferred_work(tmp_path))

    assert sorted((f.evidence["project"], f.evidence["id"]) for f in uncited) == [
        (_label("alpha"), "DW-a-2"),
        (_label("beta"), "DW-b-1"),
    ]


def test_each_entry_is_judged_on_its_own_lines_only(tmp_path: Path) -> None:
    """The per-entry bare-line counter resets at every heading: DW-1's one bare
    line is not carried into DW-2 (cited) or DW-3 (no ``verified:`` at all)."""
    findings = _gather_verified(
        tmp_path,
        f"## DW-1\nstatus: open\nverified: {_POST} STANDS\n"
        f"## DW-2\nstatus: open\nverified: {_POST} STANDS `chain.py:4344`\n"
        "## DW-3\nstatus: open\nsummary: never re-checked\n",
    )

    assert [(f.evidence["project"], f.evidence["id"], f.evidence["uncited_lines"]) for f in _uncited(findings)] == [
        (_label("proj"), "DW-1", 1)
    ]


def test_grandfathered_count_sums_across_projects(tmp_path: Path) -> None:
    """The OK finding carries the FLEET-wide grandfathered count: one project's
    bare pre-cutoff lines are added to the next's, never replaced by them."""
    _write_baseline(tmp_path, {})
    _write_tracked(tmp_path, "alpha", f"## DW-a-1\nstatus: open\nverified: {_PRE} STANDS\n")
    _write_tracked(
        tmp_path,
        "beta",
        f"## DW-b-1\nstatus: open\nverified: {_PRE} STANDS\n## DW-b-2\nstatus: open\nverified: {_PRE} still-open\n",
    )

    findings = chain.gather_deferred_work(tmp_path)

    assert len(findings) == 1
    assert findings[0].check == "deferred-work"
    assert findings[0].status is DoctorStatus.OK
    assert findings[0].evidence["grandfathered_uncited_verified_lines"] == 3


def test_ok_message_carries_the_grandfathered_count_only_when_nonzero(tmp_path: Path) -> None:
    """The plain-text CLI line prints ``message`` alone, so the count must be
    in it -- and a clean tree's message stays byte-identical."""
    clean = _gather_verified(tmp_path, f"## DW-x-1\nstatus: open\nverified: {_POST} STANDS `chain.py:4344`\n")
    assert clean[0].message == "every Tier-3 deferral has a tracked twin"

    grandfathered = _gather_verified(
        tmp_path,
        f"## DW-x-1\nstatus: open\nverified: {_PRE} STANDS\n## DW-x-2\nstatus: open\nverified: {_PRE} STANDS\n",
    )
    assert grandfathered[0].status is DoctorStatus.OK
    assert grandfathered[0].message == (
        "every Tier-3 deferral has a tracked twin (2 pre-cutoff verified: lines cite nothing; grandfathered)"
    )


def test_a_line_with_no_leading_date_is_neither_failed_nor_counted(tmp_path: Path) -> None:
    """Design Notes: it already reads as never-verified in 11.1 -- the live
    ledgers carry ``verified: Story ...`` and ``verified: The ...`` lines."""
    findings = _gather_verified(
        tmp_path,
        "## DW-x-1\nstatus: open\nverified: Story 3.1 reads this as done\n"
        "## DW-x-2\nstatus: open\nverified: not-a-date STANDS\n",
    )

    assert [f.check for f in findings] == ["deferred-work"]
    assert findings[0].evidence["grandfathered_uncited_verified_lines"] == 0


def test_an_entry_with_no_verified_line_reports_no_finding(tmp_path: Path) -> None:
    findings = _gather_verified(tmp_path, "## DW-x-1\nstatus: open\nsummary: never re-checked\n")

    assert [f.check for f in findings] == ["deferred-work"]


def test_a_bare_post_cutoff_line_does_not_hide_another_findings_kind(tmp_path: Path) -> None:
    """The new check joins the per-project loop: it neither replaces nor
    suppresses a sibling kind in the same project."""
    findings = _gather_verified(
        tmp_path,
        f"## DW-x-1\nstatus: open\nverified: {_POST} STANDS\n## DW-x-2\nno status line here\n",
    )

    assert {f.check for f in findings} == {"verified-line-uncited", "ledger-entry-unstatused"}


@pytest.mark.parametrize(
    "raw",
    [
        "STANDS `chain.py:4344`",
        "STANDS chain.py:4344",
        "STANDS src/a/b/chain.py:4344-4350",
        "STANDS `supervisor/__main__.py:1648`: not deferred",
        "STANDS ../tests/test_x.py:9",
        "STANDS .github/workflows/platform-ci.yml:168-236",
        "FIXED `pixi run -e pyforge-guild lint-types` exit 0",
        "FIXED `pytest -q` exit code 1",
        "FIXED `pytest -q` -> exits 2",
        "FIXED `cmd` (exit=0)",
        "FIXED `cmd` exit status 3",
        "FIXED `cmd` rc=0",
        "FIXED `a` and `b` exit 0",
        "FIXED `cmd`. Exit 0",
        "FIXED `cmd` EXIT CODE 1",
        "FIXED `cmd` exited with code 1",
        "FIXED `cmd` exited with 1",
        "FIXED `cmd` exit_code 0",
        # DW-doctor-38-1-2: shapes the ledgers already use. An
        # extensionless path is still followable, and so is an anchor.
        "STANDS .gitignore:3",
        "STANDS Makefile:12",
        "STANDS `docs/MAP:3`",
        "STANDS chain.py::_glob_to_re",
        "STANDS `scripts/detectors.py::_DOCTOR_SOURCE_TASKS`",
        # Story 41.1: this repo has a root
        # `Containerfile`, so a line citing it is followable.
        "STANDS Containerfile:7",
        # The `/` alternative's documented over-acceptance. Pinned as a
        # KNOWN limit, not an aspiration: `docs/MAP:3` above and
        # `Phase 2/3:1` here are the same shape to this grammar, and no
        # live `verified:` line writes the prose form (measured 2026-10-03).
        "STANDS Phase 2/3:1",
        "STANDS and/or:1",
    ],
)
def test_verified_line_cites_accepts_a_path_line_or_a_command_with_its_exit_code(raw: str) -> None:
    assert chain.verified_line_cites(raw), raw


@pytest.mark.parametrize(
    "raw",
    [
        "STANDS",
        "still-open",
        "STANDS `chain.py` (no line given)",
        "STANDS chain.py: reads it",
        "STANDS on python 3.14:5 and 127.0.0.1:8080",
        "FIXED `pytest -q`",
        "FIXED `pytest -q` exit",
        "FIXED exit 0 with no quoted command",
        "FIXED `cmd` returned 0",
        "FIXED `cmd` returns 0",
        "FIXED `pytest -q` was run; see `notes` for the outcome and a long gap before the final exit 0",
        "FIXED `cmd` exited with 3 retries",
        # DW-doctor-38-1-2 stays NARROW: without an extension, a `/`, or
        # a name on the closed extensionless list, nothing distinguishes
        # a filename from an ordinary capitalised word.
        "STANDS Note: 12 lines of it",
        "STANDS see AD-23 and Epic 44",
    ],
)
def test_verified_line_cites_rejects_a_bare_verdict(raw: str) -> None:
    assert not chain.verified_line_cites(raw), raw


# === Story 41.1: baseline freshness is checked, not assumed ==================


def test_a_stale_high_baseline_is_warned_about(tmp_path: Path) -> None:
    """DW-7-3-1: the Tier-3-anonymous check is a POSITIONAL slice -- entries
    beyond the stamped count are "new". That is only sound while the stamp
    EQUALS the count it was taken from. A stamp left higher than the live
    count grandfathers entries that are not there, and keeps grandfathering
    the next few appended to the file -- new work nothing will ever name. So
    freshness is checked on every run, and the WARN says how to re-stamp."""
    _write_tier3(tmp_path, "proj", "- source_spec: `a`\n")
    _write_tracked(tmp_path, "proj", "")
    _write_baseline(tmp_path, {_label("proj"): 5})

    findings = chain.gather_deferred_work(tmp_path)

    stale = [f for f in findings if f.check == "stale-deferred-work-baseline"]
    assert len(stale) == 1, [f.check for f in findings]
    assert stale[0].status is DoctorStatus.WARN
    assert stale[0].evidence["stamped"] == 5
    assert stale[0].evidence["live"] == 1
    assert "deferred_work_baseline.py" in stale[0].message
    assert f"--project {_label('proj')}" in stale[0].message


def test_a_baseline_matching_the_live_count_is_not_warned_about(tmp_path: Path) -> None:
    """The WARN is one-directional and narrow: a stamp EQUAL to the live
    count is exactly what a fresh stamp looks like, and a stamp BELOW it is
    the ordinary case the slice exists to serve -- the entries past it are
    the new ones, reported as `tier3-entry-unidentified`."""
    _write_tier3(tmp_path, "proj", "- source_spec: `a`\n")
    _write_tracked(tmp_path, "proj", "")
    _write_baseline(tmp_path, {_label("proj"): 1})

    findings = chain.gather_deferred_work(tmp_path)

    assert [f for f in findings if f.check == "stale-deferred-work-baseline"] == []


# --- Story 33.1 / CAP-86: follow-up review carry on every PR -------------------
#
# Doctor Story 83.6 moved the check to the ticket tree: a ``done`` plan (or, with no plan, the story file) flagged for
# a follow-up review is carried by a row of its initiative's ledger naming the plan's file, or the v6 story spec its
# entry was converted from. Each tree is a program store built by the testing kit.

_PLAN = "story-demo-plan.md"
_V6_SPEC = "spec-1-1-demo.md"


def _followup_store(
    target: Path,
    *,
    ledgers: dict[str, str] | None = None,
    plan: dict[str, object] | None = None,
    story: dict[str, object] | None = None,
    initiative: str = "doctor",
) -> kit.BuiltStore:
    """A store whose ``initiative`` holds one entry, ``Demo`` (v6 key ``1-1-demo``), with a plan whose frontmatter is
    ``plan`` (``status: done`` and the follow-up flag by default) or, with ``plan`` None and ``story`` given, a
    story file holding ``story``; ``ledgers`` maps an initiative to its deferred-work ledger's text."""
    ledgers = ledgers or {}
    if plan is None and story is None:
        plan = {"status": "done", "followup_review_recommended": True}
    entry = kit.Entry(
        id=1,
        title="Demo",
        v6_key="1-1-demo",
        plan=kit.Plan(status=str(plan.pop("status", "done")), frontmatter=plan) if plan is not None else None,
        story=story,
    )
    names = dict.fromkeys((initiative, *ledgers))
    return kit.build_store(
        target,
        tuple(
            kit.Initiative(
                name=name,
                epics=(kit.Epic(id=1, title="Follow-up fixture", entries=(entry,)),) if name == initiative else (),
                deferred_work=ledgers.get(name),
            )
            for name in names
        ),
    )


def _assert_one_followup_review_uncarried(findings: tuple, *, initiative: str = "doctor", name: str = _PLAN) -> None:
    uncarried = [f for f in findings if f.check == "followup-review-uncarried"]
    assert len(uncarried) == 1, findings
    assert uncarried[0].status is DoctorStatus.FAIL
    # Doctor Story 84.5 (DW-doctor-83-7-4): the project as every other deferred-work finding names it, the key the
    # grandfather baseline is stamped by, not the initiative's folder.
    assert uncarried[0].evidence["project"] == f"pyforge-{initiative}"
    assert uncarried[0].evidence["id"] == name


def _followup_carry_row(
    spec_name: str,
    *,
    origin: str = "dispatch-followup-review",
    row_id: str = "DW-FRR-1-1",
    source_spec: str | None = None,
) -> str:
    cited = source_spec if source_spec is not None else spec_name
    return (
        f"# Ledger\n\n### {row_id}: Follow-up review still recommended for story 1.1\n\n"
        f"- source_spec: `{cited}`\n  origin: {origin}\n  status: open\n"
    )


def test_followup_review_uncarried_orphan_reports_fail(tmp_path: Path) -> None:
    _write_baseline(tmp_path, {})
    _followup_store(tmp_path, ledgers={"doctor": "# empty\n"})

    _assert_one_followup_review_uncarried(chain.gather_deferred_work(tmp_path))


@pytest.mark.parametrize(
    ("origin", "source_spec"),
    [
        ("dispatch-followup-review", _PLAN),
        ("review-budget-followup", _PLAN),
        ("dispatch-followup-review", "tickets/epic-follow-up-fixture/tickets/" + _PLAN),
        # A row written before the move names the v6 story spec the entry was converted from.
        ("dispatch-followup-review", _V6_SPEC),
        ("review-budget-followup", _V6_SPEC),
    ],
)
def test_followup_review_carried_by_dispatch_or_loop_origin_reports_nothing(
    tmp_path: Path, origin: str, source_spec: str
) -> None:
    _write_baseline(tmp_path, {})
    row_id = "DW-FU-1-1" if origin == "review-budget-followup" else "DW-FRR-1-1"
    _followup_store(tmp_path, ledgers={"doctor": _followup_carry_row(source_spec, origin=origin, row_id=row_id)})

    findings = chain.gather_deferred_work(tmp_path)

    assert not any(f.check == "followup-review-uncarried" for f in findings), findings


def test_followup_review_a_v6_name_carries_only_the_entry_it_was_converted_from(tmp_path: Path) -> None:
    _write_baseline(tmp_path, {})
    _followup_store(tmp_path, ledgers={"doctor": _followup_carry_row("spec-1-2-another.md")})

    _assert_one_followup_review_uncarried(chain.gather_deferred_work(tmp_path))


def test_followup_review_spec_deferred_origin_does_not_carry(tmp_path: Path) -> None:
    _write_baseline(tmp_path, {})
    _followup_store(
        tmp_path,
        ledgers={
            "doctor": (
                f"# Ledger\n\n### DW-X-1: x\n\n- source_spec: `{_PLAN}`\n"
                "  origin: spec-deferred abcdef012345\n  status: open\n"
            )
        },
    )

    findings = chain.gather_deferred_work(tmp_path)

    assert any(f.check == "followup-review-uncarried" for f in findings)


def test_followup_review_carry_in_another_initiative_ledger_does_not_clear(tmp_path: Path) -> None:
    _write_baseline(tmp_path, {})
    _followup_store(tmp_path, ledgers={"doctor": "# empty\n", "marshal": _followup_carry_row(_PLAN)})

    _assert_one_followup_review_uncarried(chain.gather_deferred_work(tmp_path))


@pytest.mark.parametrize("flag_value", ["yes", "1"])
def test_followup_review_explicit_yes_and_one_truthy_report_orphan(tmp_path: Path, flag_value: str) -> None:
    _write_baseline(tmp_path, {})
    _followup_store(
        tmp_path, ledgers={"doctor": "# empty\n"}, plan={"status": "done", "followup_review_recommended": flag_value}
    )

    _assert_one_followup_review_uncarried(chain.gather_deferred_work(tmp_path))


@pytest.mark.parametrize(
    "plan",
    [
        {"status": "done", "followup_review_recommended": False},
        {"status": "done", "followup_review_recommended": "no"},
        {"status": "done"},
        {"status": "in-review", "followup_review_recommended": True},
    ],
)
def test_followup_review_out_of_scope_plans_report_nothing(tmp_path: Path, plan: dict[str, object]) -> None:
    _write_baseline(tmp_path, {})
    _followup_store(tmp_path, ledgers={"doctor": "# empty\n"}, plan=dict(plan))

    findings = chain.gather_deferred_work(tmp_path)

    assert not any(f.check == "followup-review-uncarried" for f in findings)


def test_followup_review_an_entry_with_no_plan_is_read_from_its_story_file(tmp_path: Path) -> None:
    _write_baseline(tmp_path, {})
    _followup_store(
        tmp_path, ledgers={"doctor": "# empty\n"}, story={"status": "done", "followup_review_recommended": True}
    )

    _assert_one_followup_review_uncarried(chain.gather_deferred_work(tmp_path), name="story-demo.md")


def test_followup_review_an_entry_with_a_plan_and_a_story_file_is_read_from_its_plan(tmp_path: Path) -> None:
    """The plan is the build's record; the story file beside it is read only while the entry has no plan."""
    flagged_plan = tmp_path / "flagged-plan"
    _write_baseline(flagged_plan, {})
    _followup_store(
        flagged_plan,
        ledgers={"doctor": "# empty\n"},
        plan={"status": "done", "followup_review_recommended": True},
        story={"status": "done"},
    )

    _assert_one_followup_review_uncarried(chain.gather_deferred_work(flagged_plan))

    flagged_story = tmp_path / "flagged-story"
    _write_baseline(flagged_story, {})
    _followup_store(
        flagged_story,
        ledgers={"doctor": "# empty\n"},
        plan={"status": "done"},
        story={"status": "done", "followup_review_recommended": True},
    )

    assert not any(f.check == "followup-review-uncarried" for f in chain.gather_deferred_work(flagged_story))


def test_followup_review_a_ledger_that_is_not_utf8_is_unevaluable_beside_the_others(tmp_path: Path) -> None:
    _write_baseline(tmp_path, {})
    built = _followup_store(tmp_path, ledgers={"doctor": "# empty\n", "marshal": "# empty\n"})
    (built.initiatives["marshal"] / "deferred-work-ledger.md").write_bytes(b"# a \x93quoted\x94 ledger\n")

    findings = chain.gather_deferred_work(tmp_path)

    _assert_one_followup_review_uncarried(findings)
    followup = [f for f in findings if f.check == "deferred-work-unevaluable" and "follow-up-review" in f.message]
    assert len(followup) == 1, findings
    assert followup[0].status is DoctorStatus.WARN
    assert "utf-8" in followup[0].evidence["reason"].lower()


def test_followup_review_a_tree_with_no_planning_store_is_unevaluable(tmp_path: Path) -> None:
    bare = tmp_path / "bare"
    _write_baseline(bare, {})

    findings = chain.gather_deferred_work(bare)

    unevaluable = [f for f in findings if f.check == "deferred-work-unevaluable"]
    assert len(unevaluable) == 1, findings
    assert unevaluable[0].status is DoctorStatus.WARN
    assert unevaluable[0].evidence[UNEVALUABLE_EVIDENCE_KEY] is True
    assert "follow-up-review" in unevaluable[0].message
    assert not any(f.status is DoctorStatus.OK for f in findings)


def test_followup_review_an_unreadable_initiative_is_unevaluable_beside_the_others(tmp_path: Path) -> None:
    _write_baseline(tmp_path, {})
    built = _followup_store(tmp_path, ledgers={"doctor": "# empty\n", "marshal": "# empty\n"})
    (built.initiatives["marshal"] / "tickets" / "tickets.toml").write_text("[[epic]\n", encoding="utf-8")

    findings = chain.gather_deferred_work(tmp_path)

    _assert_one_followup_review_uncarried(findings)
    # Doctor Story 83.7: marshal's plans cannot be listed either, so its own deferral comparison says so too; no
    # other WARN is raised and doctor's initiative is still judged.
    warns = [f for f in findings if f.status is DoctorStatus.WARN]
    assert {f.check for f in warns} == {"deferred-work-unevaluable"}
    assert [f.evidence.get("project") for f in warns if "follow-up-review" not in f.message] == [_label("good")]


def test_followup_review_uncarried_names_its_project_as_every_deferred_work_finding_does(tmp_path: Path) -> None:
    """Doctor Story 84.5 (DW-doctor-83-7-4): ``pyforge-<station>``, the project every other ``deferred-work`` finding
    names and the grandfather baseline's key, never the initiative's folder ``initiative-pyforge-<station>``."""
    _write_baseline(tmp_path, {})
    _followup_store(tmp_path, ledgers={"doctor": "# empty\n"})
    (uncarried,) = [f for f in chain.gather_deferred_work(tmp_path) if f.check == "followup-review-uncarried"]
    assert uncarried.evidence["project"] == "pyforge-doctor"
    assert uncarried.message.startswith("pyforge-doctor: plan ")


def test_followup_review_names_which_read_failed_and_whose(tmp_path: Path) -> None:
    """Doctor Story 84.5 (DW-doctor-83-6-9): tickets that cannot be read and a ledger that cannot be are two causes,
    and the follow-up-review check's WARN names which, and whose, rather than one message for both."""
    _write_baseline(tmp_path, {})
    built = _followup_store(tmp_path, ledgers={"doctor": "# empty\n", "marshal": "# empty\n"})
    (built.initiatives["marshal"] / "deferred-work-ledger.md").write_bytes(b"# a \x93quoted\x94 ledger\n")
    followup = [
        f
        for f in chain.gather_deferred_work(tmp_path)
        if f.check == "deferred-work-unevaluable" and "follow-up-review" in f.message
    ]
    assert len(followup) == 1, followup
    assert "pyforge-marshal's deferred-work ledger cannot be read" in followup[0].message

    other = tmp_path / "other"
    _write_baseline(other, {})
    built = _followup_store(other, ledgers={"doctor": "# empty\n", "marshal": "# empty\n"})
    (built.initiatives["marshal"] / "tickets" / "tickets.toml").write_text("[[epic]\n", encoding="utf-8")
    followup = [
        f
        for f in chain.gather_deferred_work(other)
        if f.check == "deferred-work-unevaluable" and "follow-up-review" in f.message
    ]
    assert len(followup) == 1, followup
    assert "pyforge-marshal's tickets cannot be read" in followup[0].message


def test_followup_review_uncarried_mutation_guard(tmp_path: Path, monkeypatch) -> None:
    """Removing the check must make the orphan fixture fail (AC mutation)."""
    _write_baseline(tmp_path, {})
    _followup_store(tmp_path, ledgers={"doctor": "# empty\n"})

    monkeypatch.setattr(chain, "_followup_review_findings", lambda _target: [])

    with pytest.raises(AssertionError):
        _assert_one_followup_review_uncarried(chain.gather_deferred_work(tmp_path))


def test_parse_followup_review_carried_source_specs_matches_marshal_fixture_shapes() -> None:
    spec_name = "spec-1-1-demo.md"
    for origin in ("dispatch-followup-review", "review-budget-followup"):
        ledger = _followup_carry_row(spec_name, origin=origin)
        carried = chain.parse_followup_review_carried_source_specs(ledger)
        assert spec_name in carried
    wrong = f"# Ledger\n\n### DW-X-1: x\n\n- source_spec: `{spec_name}`\n  origin: spec-deferred fp1\n"
    assert spec_name not in chain.parse_followup_review_carried_source_specs(wrong)


# --- Story 77.1: a `resolution:` line written from now on carries its verdict's evidence --------
#
# CAP-29, amended 2026-11-29. The burn-down of PR #2460 wrote 486 resolution lines dated 2026-11-29;
# 365 cite neither a path:line nor a commit. The deferred-work source now FAILs a `resolution:` line
# dated on or after `chain.RESOLUTION_CITATION_CUTOFF` that lacks the evidence its verdict needs, as
# `resolution-line-uncited`; earlier lines are grandfathered and counted on the OK finding.


def _res_post() -> str:
    """The cutoff date itself, the first day a resolution line is judged (read at call time, so a
    missing constant fails each test rather than the module's collection)."""
    return chain.RESOLUTION_CITATION_CUTOFF.isoformat()


def _res_pre() -> str:
    return (chain.RESOLUTION_CITATION_CUTOFF - timedelta(days=1)).isoformat()


def _resolution_uncited(findings: tuple) -> list:
    return [f for f in findings if f.check == "resolution-line-uncited"]


def _gather_resolution(tmp_path: Path, ledger: str) -> tuple:
    """Gather the deferred-work source over one ``proj`` whose tracked ledger is ``ledger``."""
    _write_baseline(tmp_path, {})
    _write_tracked(tmp_path, "proj", ledger)
    return chain.gather_deferred_work(tmp_path)


def _one_row(resolution: str, ident: str = "DW-x-1") -> str:
    return f"## {ident}\nstatus: closed\nresolution: {resolution}\n"


def test_resolution_citation_cutoff_is_the_landing_date() -> None:
    """Pinned so that moving it is a reviewed act: every resolution line on ``main`` is dated
    2026-11-29 or earlier, and 365 of that day's lines cite nothing, so a 2026-11-29 cutoff would
    red ``main`` at once."""
    assert date(2026, 11, 30) == chain.RESOLUTION_CITATION_CUTOFF


def test_a_bare_post_cutoff_resolution_line_fails_naming_its_row_verdict_and_what_is_missing(
    tmp_path: Path,
) -> None:
    findings = _gather_resolution(tmp_path, _one_row(f"{_res_post()} — already fixed: re-checked against the tree"))

    uncited = _resolution_uncited(findings)
    assert len(uncited) == 1
    finding = uncited[0]
    assert finding.source is Source.DEFERRED_WORK
    assert finding.status is DoctorStatus.FAIL
    assert finding.evidence["project"] == _label("proj")
    assert finding.evidence["id"] == "DW-x-1"
    assert finding.evidence["verdict"] == "already fixed"
    assert finding.evidence["missing"] == "a path:line or a commit SHA"
    assert finding.evidence["cutoff"] == _res_post()
    assert f"{_label('proj')}/DW-x-1" in finding.message
    assert "already fixed" in finding.message
    assert "a path:line or a commit SHA" in finding.message


@pytest.mark.parametrize(
    ("body", "missing"),
    [
        # fixed: a path:line or SHA, plus a test node.
        ("fixed: `render.py:65`; `tests/unit/test_render.py::test_render_json_stringifies_a_path`", None),
        ("fixed: landed in 2b332228b6; `test_render_json_stringifies_a_path`", None),
        ("fixed (test only): `tests/x.py:40` pins it; `tests/x.py::TestA::test_b[case-1]`", None),
        ("fixed: `render.py:65` stringifies a Path", "a test node"),
        (
            "fixed: the warning names the widened epic-28 surface. (deferral burn-down, Story 134.2)",
            "a path:line or a commit SHA, and a test node",
        ),
        # One test node is not also the fix's location: the path:line or SHA is a second citation.
        ("fixed: `tests/unit/test_render.py::test_render_json_stringifies_a_path`", "a path:line or a commit SHA"),
        # A test FILE is not a test node.
        ("fixed: `render.py:65`; three tests in `tests/unit/test_render.py`", "a test node"),
        ("fixed: `render.py:65`; `test_render.py` covers it", "a test node"),
        # already fixed: a path:line or SHA; a command with its exit code is not enough.
        ("already fixed: ci.py:321 reads conventions.master", None),
        ("already fixed: merged as a6cf663539", None),
        ("already fixed: `pixi run -e pyforge-guild lint-types` exit 0", "a path:line or a commit SHA"),
        # obsolete: a path:line, a SHA or a command with its exit code.
        ("obsolete: `git grep -n REDIS_SSL` exits 1", None),
        ("obsolete: the Design bridge left in 5e7549297e", None),
        (
            "obsolete: the Design-project registry left with the Design bridge.",
            "a path:line, a commit SHA or a backticked command with its exit code",
        ),
        # any other verdict word: one cited fact.
        ("closed: the operator ruled it out; docs/how-to/pause-ci.md:12", None),
        ("closed: the operator ruled it out.", "one cited fact"),
    ],
)
def test_each_resolution_verdict_is_held_to_its_own_evidence(tmp_path: Path, body: str, missing: str | None) -> None:
    findings = _gather_resolution(tmp_path, _one_row(f"{_res_post()} — {body}"))

    uncited = _resolution_uncited(findings)
    if missing is None:
        assert not uncited, uncited[0].message
        assert findings[0].status is DoctorStatus.OK
    else:
        assert len(uncited) == 1, findings
        assert uncited[0].evidence["missing"] == missing


def test_a_duplicate_resolution_names_an_existing_row_and_one_cited_fact(tmp_path: Path) -> None:
    post = _res_post()
    findings = _gather_resolution(
        tmp_path,
        "## DW-x-9\nstatus: open\n"
        + _one_row(f"{post} — duplicate of DW-x-9: same fault (`workspace.py:637-638`)", "DW-x-1")
        + _one_row(f"{post} — duplicate of DW-x-404: same fault (`workspace.py:637-638`)", "DW-x-2")
        + _one_row(f"{post} — duplicate of DW-x-9: the same follow-up recommendation.", "DW-x-3")
        + _one_row(f"{post} — duplicate of DW-x-404: the same follow-up recommendation.", "DW-x-4"),
    )

    missing = {f.evidence["id"]: f.evidence["missing"] for f in _resolution_uncited(findings)}
    assert missing == {
        "DW-x-2": "an existing target row",
        "DW-x-3": "one cited fact",
        "DW-x-4": "an existing target row, and one cited fact",
    }
    assert {f.evidence["verdict"] for f in _resolution_uncited(findings)} == {
        "duplicate of DW-x-404",
        "duplicate of DW-x-9",
    }


def test_a_duplicate_resolution_may_name_a_row_of_another_station_s_ledger(tmp_path: Path) -> None:
    _write_tracked(tmp_path, "other", "## DW-other-1\nstatus: open\n")
    findings = _gather_resolution(
        tmp_path, _one_row(f"{_res_post()} — duplicate of DW-other-1: same posture, checked at 29ed526669")
    )

    assert not _resolution_uncited(findings)


def test_a_resolution_line_s_continuation_lines_count_toward_its_evidence(tmp_path: Path) -> None:
    findings = _gather_resolution(
        tmp_path,
        f"## DW-x-1\n- source_spec: `s.md`\n  status: closed\n  resolution: {_res_post()} — fixed: the consume loop backs off\n"
        "    (`consume_events.py:98-118`), pinned by\n    `test_cloudevents_redis_broker.py::test_once_reraises`\n"
        "  severity: low\n",
    )

    assert not _resolution_uncited(findings)


def test_a_resolution_line_s_continuation_stops_at_the_next_field(tmp_path: Path) -> None:
    """The next field's citation is not the resolution's evidence."""
    findings = _gather_resolution(
        tmp_path,
        f"## DW-x-1\n- source_spec: `s.md`\n  status: closed\n  resolution: {_res_post()} — already fixed: re-checked\n"
        "  location: `chain.py:5054`\n",
    )

    assert len(_resolution_uncited(findings)) == 1


def test_every_resolution_line_of_a_row_is_judged_and_the_preamble_too(tmp_path: Path) -> None:
    post = _res_post()
    findings = _gather_resolution(
        tmp_path,
        f"# Deferred work\n\nresolution: {post} — fixed: it works now\n\n"
        f"## DW-x-1\n- source_spec: `s.md`\n  status: closed\n  resolution: {post} — already fixed: re-checked\n"
        f"  resolution: {post} — already fixed: `chain.py:5054` reads it\n",
    )

    assert sorted(f.evidence["id"] for f in _resolution_uncited(findings)) == ["(before the first entry)", "DW-x-1"]


def test_a_pre_cutoff_bare_resolution_line_is_grandfathered_and_counted_on_the_ok_finding(tmp_path: Path) -> None:
    pre = _res_pre()
    findings = _gather_resolution(
        tmp_path,
        _one_row(f"{pre} — fixed: MARSHAL_REPO_ROOT names the checkout.", "DW-x-1")
        + _one_row(f"{pre} — obsolete: the registry left with the bridge.", "DW-x-2")
        + _one_row(f"{pre} — already fixed: `chain.py:5054` reads it", "DW-x-3")
        + _one_row("Story 27.2 closed it", "DW-x-4"),
    )

    assert not _resolution_uncited(findings)
    assert len(findings) == 1
    finding = findings[0]
    assert finding.check == "deferred-work"
    assert finding.status is DoctorStatus.OK
    assert finding.evidence["grandfathered_uncited_resolution_lines"] == 2
    assert "2 pre-cutoff resolution: lines" in finding.message


def test_an_unreadable_ledger_leaves_a_duplicate_target_unjudged_never_reported_missing(tmp_path: Path) -> None:
    """Story 77.1: the target of a ``duplicate of`` line may sit in a ledger that cannot be read; a partial id set
    must not report it as no such row. The unreadable project is reported by its own scan."""
    _write_tracked(tmp_path, "other", "## DW-other-1\nstatus: open\n")
    findings = _gather_resolution(tmp_path, _one_row(f"{_res_post()} — duplicate of DW-other-1: checked at 29ed526669"))
    assert not _resolution_uncited(findings)

    other_dir = _project_dir(tmp_path, "other")
    other_dir.chmod(0o000)
    try:
        findings = chain.gather_deferred_work(tmp_path)
    finally:
        other_dir.chmod(0o755)

    assert not _resolution_uncited(findings)
    assert chain.resolution_line_gap(f"{_res_post()} — duplicate of DW-nowhere-1: checked at 29ed526669", None) is None
    assert chain.resolution_line_gap(f"{_res_post()} — duplicate of DW-nowhere-1.", None) == (
        "duplicate of DW-nowhere-1",
        "one cited fact",
    )
