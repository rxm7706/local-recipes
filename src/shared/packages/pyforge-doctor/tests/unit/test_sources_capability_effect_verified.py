"""Unit tests for ``sources.capability_effect`` verified-line pass (Story 21.10).

Every test reads an initiative ticket's requirement lines, the one place a capability line lives since doctor Story
83.3: each tree is a v7 program store built by the testing kit's builder. Doctor Story 84.5 removed the v6 ``SPEC.md``
reader and restated its tests over the ticket tree.
"""

from __future__ import annotations

from pathlib import Path

import pytest
from pyforge.core import planning_store
from pyforge.testing_kit import ticket_store as kit

from pyforge.doctor.models import DoctorStatus, Source
from pyforge.doctor.sources import board, capability_effect


def _doctor_store(root: Path, *, status: str, requirements: str) -> Path:
    """A checkout root holding the doctor initiative's ticket, its Spec status ``status`` and ``requirements`` under
    its ``## Requirements`` section."""
    kit.build_store(
        root,
        [kit.Initiative(name="doctor", frontmatter={"status": status}, body=f"## Requirements\n\n{requirements}")],
    )
    return root


def _id_map(root: Path, *, spec: str) -> None:
    """The id map's prefix table at ``root``, giving the ``DOCTOR`` prefix the Spec ``spec``."""
    folder = planning_store.initiative_dir(root, "doctor").name
    path = root / "docs" / "foundry" / "capability-id-map.yaml"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        'schema: "pyforge.capability-id-map/v1"\n'
        "prefixes:\n"
        f'  - {{prefix: "DOCTOR", spec: "{spec}", space: "CAP", initiative: "{folder}", companions: ".",'
        ' ledger_prefix: "pyforge-doctor"}\n'
        "capabilities: []\n",
        encoding="utf-8",
    )


def _rows(root: Path, *, status: str, requirements: str) -> tuple[capability_effect.CapabilityVerifiedRow, ...]:
    """The verified rows of a doctor initiative whose ticket reads ``status`` and holds ``requirements``."""
    return capability_effect.iter_capability_verified_rows(
        _doctor_store(root, status=status, requirements=requirements)
    )


def _snapshot(root: Path) -> dict[str, bytes]:
    return {path.relative_to(root).as_posix(): path.read_bytes() for path in sorted(root.rglob("*")) if path.is_file()}


def test_present_verified_line_is_rendered_and_silent(tmp_path: Path):
    rows = _rows(
        tmp_path,
        status="shipped",
        requirements=(
            "- DOCTOR-CAP-1: example\n"
            "  - **intent:** do thing\n"
            "  - **verified:** 2026-09-05 — exercised in tests/unit/test_x.py\n"
        ),
    )
    assert len(rows) == 1
    row = rows[0]
    assert row.verified_text == "2026-09-05 — exercised in tests/unit/test_x.py"
    assert row.rendered == ("CAP-1 — verified: 2026-09-05 — exercised in tests/unit/test_x.py")
    findings = capability_effect.missing_verified_findings(rows, source=Source.CAPABILITY_EFFECT)
    assert findings == ()


def test_plain_verified_line_is_parsed(tmp_path: Path):
    rows = _rows(
        tmp_path,
        status="realized",
        requirements="- DOCTOR-CAP-2: other\n  verified: 2026-08-01 — live check at src/foo.py:10\n",
    )
    assert rows[0].verified_text == "2026-08-01 — live check at src/foo.py:10"
    assert capability_effect.missing_verified_findings(rows, source=Source.CAPABILITY_EFFECT) == ()


def test_missing_verified_on_terminal_spec_emits_warn(tmp_path: Path):
    rows = _rows(
        tmp_path,
        status="shipped",
        requirements="- DOCTOR-CAP-3: no evidence\n  - **intent:** something\n  - **success:** measurable outcome\n",
    )
    findings = capability_effect.missing_verified_findings(rows, source=Source.CAPABILITY_EFFECT)
    assert len(findings) == 1
    finding = findings[0]
    assert finding.source == Source.CAPABILITY_EFFECT
    assert finding.check == "capability-effect-verified"
    assert finding.status == DoctorStatus.WARN
    assert "CAP-3" in finding.message
    assert "no `verified:` line" in finding.message
    assert finding.evidence["rendered"] == "CAP-3 — (no verified line)"


def test_missing_verified_on_non_terminal_spec_is_silent(tmp_path: Path):
    rows = _rows(
        tmp_path, status="in-progress", requirements="- DOCTOR-CAP-1: draft cap\n  - **intent:** not done yet\n"
    )
    assert capability_effect.missing_verified_findings(rows, source=Source.CAPABILITY_EFFECT) == ()


def test_realized_status_triggers_missing_verified_finding(tmp_path: Path):
    rows = _rows(tmp_path, status="realized", requirements="- DOCTOR-CAP-4: realized but unverified\n")
    findings = capability_effect.missing_verified_findings(rows, source=Source.CAPABILITY_EFFECT)
    assert len(findings) == 1
    assert findings[0].evidence["spec_status"] == "realized"


def test_uses_last_verified_line_when_reconciled(tmp_path: Path):
    rows = _rows(
        tmp_path,
        status="shipped",
        requirements=(
            "- DOCTOR-CAP-1: reconciled\n"
            "  verified: 2026-01-01 — first check\n"
            "  verified: 2026-09-10 — re-checked recently\n"
        ),
    )
    assert rows[0].verified_text == "2026-09-10 — re-checked recently"
    assert capability_effect.missing_verified_findings(rows, source=Source.CAPABILITY_EFFECT) == ()


def test_iter_rows_from_fixture_tree(tmp_path: Path):
    _doctor_store(tmp_path, status="shipped", requirements="- DOCTOR-CAP-1: fixture\n  verified: 2026-09-10 — ok\n")
    _id_map(tmp_path, spec="fixture")
    rows = capability_effect.iter_capability_verified_rows(tmp_path)
    assert len(rows) == 1
    assert rows[0].project == "pyforge-doctor"
    assert rows[0].spec_slug == "fixture"
    assert (rows[0].cap, rows[0].cap_n) == ("DOCTOR-CAP-1", 1)
    assert (rows[0].spec_status, rows[0].verified_text) == ("shipped", "2026-09-10 — ok")


def test_a_prefix_of_another_id_space_reads_under_its_spec_slug(tmp_path: Path):
    """Doctor Story 84.5 (DW-doctor-83-15-3): the unifying strategy's ``pap`` and ``daf`` id spaces give their prefixes
    (``PLTFRM``, ``ACCEL``) to a Spec as the ``CAP`` space does, so their capability lines read under that Spec's slug,
    not under the bare prefix."""
    _doctor_store(tmp_path, status="shipped", requirements="- PLTFRM-CAP-1: a platform capability\n")
    folder = planning_store.initiative_dir(tmp_path, "doctor").name
    path = tmp_path / "docs" / "foundry" / "capability-id-map.yaml"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        'schema: "pyforge.capability-id-map/v1"\n'
        "prefixes:\n"
        f'  - {{prefix: "PLTFRM", spec: "pyforge-unifying-strategy", space: "pap", initiative: "{folder}",'
        ' companions: ".", ledger_prefix: "pap"}\n'
        "capabilities: []\n",
        encoding="utf-8",
    )
    (row,) = capability_effect.iter_capability_verified_rows(tmp_path)
    assert (row.cap, row.spec_slug) == ("PLTFRM-CAP-1", "pyforge-unifying-strategy")


def test_multi_cap_spec_parses_each_block_independently(tmp_path: Path):
    rows = _rows(
        tmp_path,
        status="shipped",
        requirements=(
            "- DOCTOR-CAP-1: first\n"
            "  verified: 2026-09-01 — ok\n"
            "- DOCTOR-CAP-2: second\n"
            "  - **intent:** still unverified\n"
        ),
    )
    assert len(rows) == 2
    assert rows[0].cap_n == 1
    assert rows[0].verified_text is not None
    assert rows[1].cap_n == 2
    assert rows[1].verified_text is None
    findings = capability_effect.missing_verified_findings(rows, source=Source.CAPABILITY_EFFECT)
    assert len(findings) == 1
    assert findings[0].evidence["cap_n"] == 2


@pytest.mark.parametrize(
    "name",
    [
        "parse_spec_capability_verified_rows",
        "_parse_spec_frontmatter_status",
        "_capabilities_section_body",
        "_parse_cap_blocks",
        "_SPEC_STATUS_RE",
        "_CAP_SECTION_HEADING_RE",
        "_CAP_DECL_LINE_RE",
        "_HEADING_RE",
    ],
)
def test_the_v6_spec_md_reader_is_gone(name: str):
    """Doctor Story 84.5 (DW-doctor-83-15-2): no source reads a v6 ``SPEC.md`` since doctor Story 83.3 moved the
    verified-line read to the initiative ticket, so neither ``capability_effect`` nor ``board``, which held its heading
    patterns, keeps the reader."""
    assert not hasattr(capability_effect, name), f"capability_effect.{name} reads a v6 SPEC.md"
    assert not hasattr(board, name), f"board.{name} is a pattern of the v6 SPEC.md reader"


def test_gather_verified_line_is_read_only(tmp_path: Path):
    _doctor_store(tmp_path, status="shipped", requirements="- DOCTOR-CAP-1: stays unchanged\n")
    before = _snapshot(tmp_path)
    findings = capability_effect.gather_verified_line(tmp_path)
    assert _snapshot(tmp_path) == before
    assert len(findings) == 1
    assert findings[0].check == "capability-effect-verified"
    assert findings[0].status == DoctorStatus.WARN
    assert findings[0].evidence["rendered"] == "CAP-1 — (no verified line)"
    # No id map here: the Spec is the prefix itself, and the message names the prefixed id.
    assert findings[0].evidence["cap"] == "DOCTOR-CAP-1"
    assert "pyforge-doctor/DOCTOR DOCTOR-CAP-1 is in a 'shipped' Spec" in findings[0].message
