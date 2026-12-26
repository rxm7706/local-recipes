"""Story 21.5: ``source_spec`` resolves from the repository root, else from the owning initiative's folder."""

from __future__ import annotations

from pathlib import Path

from pyforge.core import planning_store

from pyforge.doctor.sources import chain

# Doctor Story 58.1 (DOCTOR-CAP-97): no test here reads this repository, so the module runs in the
# package half.

#: A plan's path relative to its initiative's folder, the form a ledger row may write in ``source_spec``.
_PLAN_REL = "tickets/epic-a-template-is-filled/tickets/story-template-parse-then-fill-plan.md"


def _plan(target: Path, initiative: str) -> Path:
    path = planning_store.initiative_dir(target, initiative) / _PLAN_REL
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("# plan\n", encoding="utf-8")
    return path


def test_an_initiative_relative_source_spec_resolves(tmp_path: Path) -> None:
    plan = _plan(tmp_path, "herald")

    resolution = chain.resolve_source_spec(f"`{_PLAN_REL}`", repo_root=tmp_path, project="pyforge-herald")

    assert resolution.status is chain.SourceSpecResolutionStatus.PRESENT
    assert resolution.resolution_basis == "initiative_folder"
    assert resolution.resolved_path == plan.resolve()
    assert chain.source_spec_verdict_phrase(resolution) == "source_spec present"
    assert chain.source_spec_mechanical_still_open_eligible(resolution) is False


def test_a_repo_root_relative_source_spec_resolves(tmp_path: Path) -> None:
    plan = _plan(tmp_path, "herald")

    resolution = chain.resolve_source_spec(
        f"`{plan.relative_to(tmp_path).as_posix()}`", repo_root=tmp_path, project="pyforge-herald"
    )

    assert resolution.status is chain.SourceSpecResolutionStatus.PRESENT
    assert resolution.resolution_basis == "repo_root"
    assert resolution.resolved_path == plan.resolve()


def test_genuinely_absent_source_spec_reports_absent(tmp_path: Path) -> None:
    """I/O matrix: neither the repository root nor the initiative's folder holds the file."""
    resolution = chain.resolve_source_spec(
        "`tickets/epic-x/tickets/story-missing-entirely-plan.md`",
        repo_root=tmp_path,
        project="pyforge-herald",
    )

    assert resolution.status is chain.SourceSpecResolutionStatus.ABSENT
    assert resolution.resolved_path is None
    assert chain.source_spec_verdict_phrase(resolution) == "spec absent at HEAD"
    assert chain.source_spec_mechanical_still_open_eligible(resolution) is True


def test_an_initiative_relative_path_without_project_context_is_not_located(tmp_path: Path) -> None:
    """An initiative-relative path with no ``project`` is a resolver miss, not absent."""
    _plan(tmp_path, "herald")

    resolution = chain.resolve_source_spec(f"`{_PLAN_REL}`", repo_root=tmp_path, project=None)

    assert resolution.status is chain.SourceSpecResolutionStatus.NOT_LOCATED
    assert chain.source_spec_verdict_phrase(resolution) == ("spec not located by this resolver")
    assert chain.source_spec_mechanical_still_open_eligible(resolution) is False


def test_tier3_source_spec_is_neither_present_nor_absent(tmp_path: Path) -> None:
    tier3_rel = "_bmad-output/projects/pyforge-marshal/implementation-artifacts/spec-1-2-story-identity.md"
    spec_path = tmp_path / tier3_rel
    spec_path.parent.mkdir(parents=True, exist_ok=True)
    spec_path.write_text("# tier3\n", encoding="utf-8")

    resolution = chain.resolve_source_spec(
        f"`{tier3_rel}`",
        repo_root=tmp_path,
        project="pyforge-marshal",
    )

    assert resolution.status is chain.SourceSpecResolutionStatus.TIER3
    assert chain.source_spec_verdict_phrase(resolution) == ("source_spec is Tier-3 (gitignored, not in clone)")
    assert chain.source_spec_mechanical_still_open_eligible(resolution) is False
