"""Unit tests for ``sources.general_docs_consistency`` (Story 22.3)."""

from __future__ import annotations

from pathlib import Path

from pyforge.doctor.models import DoctorStatus, Source
from pyforge.doctor.skill_tree import SKILLS_ROOT_REL
from pyforge.doctor.sources import general_docs_consistency

_FIXTURES = Path(__file__).resolve().parents[1] / "fixtures" / "general_docs_consistency"


def _write_station_tree(
    target: Path,
    *,
    station: str,
    readme_text: str,
    skill_brief_text: str,
    link: bool = True,
) -> None:
    """A station's package, and its skill's brief in the real tree ``.agents/skills/`` with, when ``link``, the
    relative link to it under ``.claude/skills/`` (doctor Story 83.14)."""
    package = target / "src" / "shared" / "packages" / f"pyforge-{station}"
    package.mkdir(parents=True, exist_ok=True)
    (package / "README.md").write_text(readme_text, encoding="utf-8")
    brief_dir = target / ".agents" / "skills" / f"pyforge-{station}"
    brief_dir.mkdir(parents=True, exist_ok=True)
    (brief_dir / "skill-brief.yaml").write_text(skill_brief_text, encoding="utf-8")
    if link:
        harness = target / ".claude" / "skills"
        harness.mkdir(parents=True, exist_ok=True)
        (harness / f"pyforge-{station}").symlink_to(
            Path("..", "..", ".agents", "skills", f"pyforge-{station}"), target_is_directory=True
        )


def _write_agents_and_herald_dream(
    target: Path,
    *,
    agents_text: str,
    dream_text: str,
) -> None:
    target.joinpath("AGENTS.md").write_text(agents_text, encoding="utf-8")
    dreams = target / "docs" / "dreams"
    dreams.mkdir(parents=True, exist_ok=True)
    (dreams / "pyforge-herald.md").write_text(dream_text, encoding="utf-8")


def test_pre_story_22_1_doctor_readme_fires_against_skill_brief(tmp_path: Path):
    readme = (_FIXTURES / "pre" / "doctor" / "README.md").read_text(encoding="utf-8")
    brief = (_FIXTURES / "doctor-skill-brief.yaml").read_text(encoding="utf-8")
    _write_station_tree(tmp_path, station="doctor", readme_text=readme, skill_brief_text=brief)

    findings = general_docs_consistency.find_station_gate_advisory_contradictions(tmp_path)
    assert len(findings) == 1
    finding = findings[0]
    assert finding.source == Source.GENERAL_DOCS_CONSISTENCY
    assert finding.check == "general-docs-station-gate-advisory"
    assert finding.status == DoctorStatus.WARN
    assert "exit-code gate" in finding.evidence["readme_quote"]
    assert "not a second PR gate" in finding.evidence["skill_brief_quote"]
    assert finding.evidence["skill_brief_path"] == f"{SKILLS_ROOT_REL}/pyforge-doctor/skill-brief.yaml"


def test_the_skill_brief_check_finds_a_brief_with_no_harness_link(tmp_path: Path):
    readme = (_FIXTURES / "pre" / "doctor" / "README.md").read_text(encoding="utf-8")
    brief = (_FIXTURES / "doctor-skill-brief.yaml").read_text(encoding="utf-8")
    _write_station_tree(tmp_path, station="doctor", readme_text=readme, skill_brief_text=brief, link=False)

    (finding,) = general_docs_consistency.find_station_gate_advisory_contradictions(tmp_path)
    assert finding.evidence["skill_brief_path"] == f"{SKILLS_ROOT_REL}/pyforge-doctor/skill-brief.yaml"


def test_a_brief_only_the_harness_folder_holds_is_no_brief(tmp_path: Path):
    readme = (_FIXTURES / "pre" / "doctor" / "README.md").read_text(encoding="utf-8")
    package = tmp_path / "src" / "shared" / "packages" / "pyforge-doctor"
    package.mkdir(parents=True)
    (package / "README.md").write_text(readme, encoding="utf-8")
    deployed = tmp_path / ".claude" / "skills" / "pyforge-doctor"
    deployed.mkdir(parents=True)
    (deployed / "skill-brief.yaml").write_text(
        (_FIXTURES / "doctor-skill-brief.yaml").read_text(encoding="utf-8"), encoding="utf-8"
    )

    assert general_docs_consistency.iter_pyforge_station_surfaces(tmp_path) == ()


def test_post_story_22_1_doctor_readme_is_silent(tmp_path: Path):
    readme = (_FIXTURES / "post" / "doctor" / "README.md").read_text(encoding="utf-8")
    brief = (_FIXTURES / "doctor-skill-brief.yaml").read_text(encoding="utf-8")
    _write_station_tree(tmp_path, station="doctor", readme_text=readme, skill_brief_text=brief)

    findings = general_docs_consistency.find_station_gate_advisory_contradictions(tmp_path)
    assert findings == ()


def test_pre_story_22_1_agents_herald_fires_against_herald_dream(tmp_path: Path):
    agents = (_FIXTURES / "pre" / "AGENTS.md").read_text(encoding="utf-8")
    dream = (_FIXTURES / "pyforge-herald-dream.md").read_text(encoding="utf-8")
    _write_agents_and_herald_dream(tmp_path, agents_text=agents, dream_text=dream)

    findings = general_docs_consistency.find_agents_herald_marshal_contradiction(tmp_path)
    assert len(findings) == 1
    finding = findings[0]
    assert finding.check == "general-docs-agents-herald-marshal"
    assert finding.status == DoctorStatus.WARN
    assert "Herald's" in finding.evidence["agents_quote"]
    assert "pyforge-marshal" in finding.evidence["dream_quote"]


def test_post_story_22_1_agents_herald_is_silent(tmp_path: Path):
    agents = (_FIXTURES / "post" / "AGENTS.md").read_text(encoding="utf-8")
    dream = (_FIXTURES / "pyforge-herald-dream.md").read_text(encoding="utf-8")
    _write_agents_and_herald_dream(tmp_path, agents_text=agents, dream_text=dream)

    findings = general_docs_consistency.find_agents_herald_marshal_contradiction(tmp_path)
    assert findings == ()


def test_clean_station_warden_does_not_false_positive(tmp_path: Path):
    readme = (_FIXTURES / "clean" / "warden" / "README.md").read_text(encoding="utf-8")
    brief = (_FIXTURES / "clean" / "warden" / "skill-brief.yaml").read_text(encoding="utf-8")
    _write_station_tree(tmp_path, station="warden", readme_text=readme, skill_brief_text=brief)
    agents = (_FIXTURES / "post" / "AGENTS.md").read_text(encoding="utf-8")
    dream = (_FIXTURES / "pyforge-herald-dream.md").read_text(encoding="utf-8")
    _write_agents_and_herald_dream(tmp_path, agents_text=agents, dream_text=dream)

    findings = general_docs_consistency.gather(tmp_path)
    assert len(findings) == 1
    assert findings[0].status == DoctorStatus.OK


def test_unreadable_source_emits_named_finding(tmp_path: Path):
    package = tmp_path / "src" / "shared" / "packages" / "pyforge-doctor"
    package.mkdir(parents=True, exist_ok=True)
    readme = package / "README.md"
    readme.write_text("placeholder", encoding="utf-8")
    brief_dir = tmp_path / ".agents" / "skills" / "pyforge-doctor"
    brief_dir.mkdir(parents=True, exist_ok=True)
    brief = brief_dir / "skill-brief.yaml"
    brief.write_text(
        (_FIXTURES / "doctor-skill-brief.yaml").read_text(encoding="utf-8"),
        encoding="utf-8",
    )
    readme.chmod(0o000)
    try:
        findings = general_docs_consistency.find_station_gate_advisory_contradictions(tmp_path)
    finally:
        readme.chmod(0o644)
    assert len(findings) == 1
    assert findings[0].check == "general-docs-unreadable"
    assert findings[0].status == DoctorStatus.WARN


def test_ambiguous_station_without_comparable_claims_is_silent(tmp_path: Path):
    _write_station_tree(
        tmp_path,
        station="atlas",
        readme_text="# pyforge-atlas\n\nProvides data pipelines.\n",
        skill_brief_text="name: pyforge-atlas\ndescription: Atlas station.\n",
    )

    findings = general_docs_consistency.find_station_gate_advisory_contradictions(tmp_path)
    assert findings == ()
