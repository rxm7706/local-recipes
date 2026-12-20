"""The ``local-recipes`` empty-plan oracle (Story 12.2, SC-02, NFR-M2, AD-60).

Runs ``marshal seed adopt`` in dry-run mode (``apply=False``) against the
monorepo checkout that hosts this package and asserts the plan carries **zero
actions** for every manifest artifact except the three ``unclassified-deferred``
entries (explicit exclusion below — not silent special-casing).

A non-empty filtered plan fails with a readable diff naming each diverged
artifact id, class, path, states, and rationale — the same fields a human
reviews in ``cli/seed.py``'s plan renderer.

**K-02:** if reaching an empty filtered plan requires excluding anything beyond
``unclassified-deferred``, this test is the escalation surface — do not widen
the exclusion set to greenwash drift.

Story 97.2 adds an ``update`` leg beside it: ``run_update`` in dry-run mode
plans zero actions, and its ``plan.skipped`` equals
``LOCAL_RECIPES_UPDATE_DRY_RUN_SKIPPED``. marshal Story 139.17 retired the two
per-checkout artifact-link entries (and the switch launcher's), so no skip
depends on the checkout any more: the paths the state still records as skips
name no manifest entry, and a fresh clone and a developer checkout plan alike.

The live-repo integration tests is ``@pytest.mark.slow`` (real detect/plan
over the full tree); unit tests below pin the exclusion and diff helpers so
``pyforge-marshal-test`` still exercises the oracle contract without the cost.

Story 116.1 (MARSHL-CAP-305): the module reads the live tree as
a whole, so it is marked ``live_tree``, and a run outside the ``local-recipes``
checkout fails rather than skips -- a skip there false-greened the oracle on a
tree that is not this one.
"""

from __future__ import annotations

import subprocess
from importlib import resources
from pathlib import Path

import pytest

from pyforge.marshal.seed.detect.inventory import ArtifactState
from pyforge.marshal.seed.fs import NeverWrite
from pyforge.marshal.seed.model.manifest import (
    ArtifactClass,
    Manifest,
    load_manifest,
)
from pyforge.marshal.seed.plan.types import NO_PACKAGED_PAYLOAD_SKIP_PATTERN, Action, SkippedArtifact
from pyforge.marshal.seed.state import SeedState, write_state
from pyforge.marshal.seed.verbs.adopt import run_adopt
from pyforge.marshal.seed.verbs.update import run_update

pytestmark = pytest.mark.live_tree

# Explicit exclusion (Story 12.2 AC): the three ``unclassified-deferred`` ids
# from ``seed/templates/manifest.yaml`` — deferral is enumerated, not a gap.
UNCLASSIFIED_DEFERRED_ARTIFACT_IDS: frozenset[str] = frozenset(
    {
        "claude-skills",
        "pixi-toml-tasks",
        "library-llms-full",
    }
)

# Story 86.2: genesis bootstrap records explicit seed skips in
# ``.marshal/seed-state.yml``; reasons live here because skip patterns carry
# no reason field (K-02 — not a silent widening of the deferred-id filter).
# Story 97.2 (AC6): ``update`` dry-run skips on this repo — genesis-recorded
# ``state.skips`` patterns plus ``copied-managed`` entries with no packaged
# payload. Not a widened adopt oracle (K-02).
LOCAL_RECIPES_UPDATE_DRY_RUN_SKIPPED: dict[str, str] = {
    "agents-md": "AGENTS.md",
    "claude-md": "CLAUDE.md",
    "projects-index": "_bmad-output/PROJECTS.md",
    "bmad-loop-worktree": NO_PACKAGED_PAYLOAD_SKIP_PATTERN,
}

LOCAL_RECIPES_GENESIS_RECORDED_SKIP_ARTIFACTS: dict[str, str] = {
    "agents-md": "AGENTS.md already carries instruction-surface content (scribe CAP-27, point-don't-copy)",
    "claude-md": "CLAUDE.md already carries instruction-surface content (scribe CAP-27, point-don't-copy)",
    "projects-index": "_bmad-output/PROJECTS.md already carries the live projects table",
    "gemini-md": "GEMINI.md is a per-tool addendum owned by scribe's instruction-surface parity test",
    "copilot-instructions": (
        ".github/copilot-instructions.md is a per-tool addendum owned by scribe's instruction-surface parity test"
    ),
    "cursor-rules": ".cursor/rules/specs.mdc is a per-tool addendum owned by scribe's instruction-surface parity test",
    "specs-dir-legacy": "docs/specs/ is the retired legacy intake tier (doctor Story 37.1 removed it)",
}


def _local_recipes_root() -> Path | None:
    """Return the ``local-recipes`` monorepo root when this test runs in-tree."""
    here = Path(__file__).resolve()
    for candidate in here.parents:
        if (candidate / "pixi.toml").is_file() and (candidate / "recipes").is_dir():
            package_root = candidate / "src" / "shared" / "packages" / "pyforge-marshal"
            if package_root.is_dir():
                return candidate
    return None


def _resolve_project_slug(repo_root: Path) -> str:
    """``BMAD_ACTIVE_PROJECT``, else marshal: the active-project marker retired with the move to BMAD v7 (marshal
    Story 139.17), so it is not read."""
    del repo_root
    from_env = __import__("os").environ.get("BMAD_ACTIVE_PROJECT", "").strip()
    if from_env:
        return from_env
    return "pyforge-marshal"


def _load_packaged_manifest() -> Manifest:
    manifest_ref = resources.files("pyforge.marshal.seed.templates") / "manifest.yaml"
    with resources.as_file(manifest_ref) as manifest_path:
        return load_manifest(manifest_path)


def assertable_adopt_actions(
    actions: tuple[Action, ...],
    *,
    deferred_ids: frozenset[str] = UNCLASSIFIED_DEFERRED_ARTIFACT_IDS,
) -> tuple[Action, ...]:
    """Manifest-scoped actions only — drops ``unclassified-deferred`` by id."""
    unknown_deferred = deferred_ids - {
        entry.id
        for entry in _load_packaged_manifest().entries
        if entry.artifact_class is ArtifactClass.UNCLASSIFIED_DEFERRED
    }
    if unknown_deferred:
        raise AssertionError(
            "UNCLASSIFIED_DEFERRED_ARTIFACT_IDS lists ids no longer "
            f"unclassified-deferred in the packaged manifest: {sorted(unknown_deferred)}"
        )
    return tuple(action for action in actions if action.artifact_id not in deferred_ids)


def assertable_update_skipped(
    skipped: tuple[SkippedArtifact, ...],
    *,
    expected: dict[str, str] = LOCAL_RECIPES_UPDATE_DRY_RUN_SKIPPED,
) -> None:
    """Every skip ``update`` emits on this repo, with the expected pattern."""
    actual = {item.artifact_id: item.pattern for item in skipped}
    if actual != expected:
        missing = set(expected) - set(actual)
        extra = set(actual) - set(expected)
        wrong = {
            artifact_id: (expected[artifact_id], actual[artifact_id])
            for artifact_id in set(expected) & set(actual)
            if actual[artifact_id] != expected[artifact_id]
        }
        raise AssertionError(
            "update dry-run skip set drifted — reconcile LOCAL_RECIPES_UPDATE_DRY_RUN_SKIPPED."
            f" missing={sorted(missing)!r} extra={sorted(extra)!r} wrong_pattern={wrong!r}"
        )


def assertable_skipped_artifact_ids(
    skipped: tuple[SkippedArtifact, ...],
    *,
    expected: dict[str, str] = LOCAL_RECIPES_GENESIS_RECORDED_SKIP_ARTIFACTS,
) -> frozenset[str]:
    """The skip set the oracle expects after genesis bootstrap — ids only."""
    unknown = set(expected) - {entry.id for entry in _load_packaged_manifest().entries}
    if unknown:
        raise AssertionError(
            f"LOCAL_RECIPES_GENESIS_RECORDED_SKIP_ARTIFACTS lists ids absent from the manifest: {sorted(unknown)}"
        )
    actual = frozenset(item.artifact_id for item in skipped)
    if actual != frozenset(expected):
        missing = frozenset(expected) - actual
        extra = actual - frozenset(expected)
        raise AssertionError(
            "genesis skip set drifted — update LOCAL_RECIPES_GENESIS_RECORDED_SKIP_ARTIFACTS or"
            f" reconcile seed state. missing={sorted(missing)!r} extra={sorted(extra)!r}"
        )
    return actual


def format_plan_diff(actions: tuple[Action, ...]) -> str:
    """Readable, line-oriented diff of non-empty adopt plan actions."""
    if not actions:
        return "plan is empty"
    lines = [f"non-empty adopt plan ({len(actions)} action(s)):"]
    for action in actions:
        lines.append(
            "  "
            f"{action.artifact_id} ({action.target_path}): "
            f"{action.current_state.value} -> {action.target_state.value}; "
            f"{action.rationale}"
        )
    return "\n".join(lines)


def test_unclassified_deferred_exclusion_is_explicit_and_manifest_aligned():
    packaged = _load_packaged_manifest()
    deferred_in_manifest = {
        entry.id for entry in packaged.entries if entry.artifact_class is ArtifactClass.UNCLASSIFIED_DEFERRED
    }
    assert deferred_in_manifest == UNCLASSIFIED_DEFERRED_ARTIFACT_IDS

    actions = (
        Action(
            artifact_id="claude-skills",
            artifact_class=ArtifactClass.UNCLASSIFIED_DEFERRED,
            current_state=ArtifactState.ABSENT,
            target_state=ArtifactState.PRESENT_CONFORMANT,
            target_path=".claude/skills/**",
            rationale="deferred",
            chosen_anchor=(),
        ),
        Action(
            artifact_id="agents-md",
            artifact_class=ArtifactClass.HYBRID_MANAGED_REGION,
            current_state=ArtifactState.PRESENT_DIVERGENT,
            target_state=ArtifactState.PRESENT_CONFORMANT,
            target_path="AGENTS.md",
            rationale="missing region",
            chosen_anchor=(("## The tiers",),),
        ),
    )
    filtered = assertable_adopt_actions(actions, deferred_ids=UNCLASSIFIED_DEFERRED_ARTIFACT_IDS)
    assert [action.artifact_id for action in filtered] == ["agents-md"]


def test_genesis_recorded_skip_artifact_ids_are_manifest_backed():
    packaged = _load_packaged_manifest()
    by_id = {entry.id: entry for entry in packaged.entries}
    for artifact_id, reason in LOCAL_RECIPES_GENESIS_RECORDED_SKIP_ARTIFACTS.items():
        assert artifact_id in by_id, reason
        assert reason.strip()


#: The per-checkout paths `.marshal/seed-state.yml` still records as skips (Story 86.2 genesis). marshal Story 139.17
#: retired the two link entries they belonged to and leaves the skips unchanged.
_RECORDED_LINK_SKIPS = ("_bmad-output/planning-artifacts", "_bmad-output/implementation-artifacts")
_RETIRED_LINK_IDS = frozenset({"planning-artifacts-symlink", "implementation-artifacts-symlink"})


def _link_bmad_artifacts(repo_root: Path) -> None:
    """Both v6 per-checkout links, as a pre-move checkout or a parked loop home still holds them."""
    for link_path in _RECORDED_LINK_SKIPS:
        link = repo_root / link_path
        target = Path("projects") / "demo" / link.name
        (link.parent / target).mkdir(parents=True)
        link.symlink_to(target, target_is_directory=True)


def test_the_retired_link_entries_left_the_manifest_and_the_recorded_skips_do_not_name_one():
    by_id = {entry.id: entry for entry in _load_packaged_manifest().entries}
    assert not _RETIRED_LINK_IDS & set(by_id)
    assert not {entry.path for entry in by_id.values()} & set(_RECORDED_LINK_SKIPS)
    assert not _RETIRED_LINK_IDS & set(LOCAL_RECIPES_GENESIS_RECORDED_SKIP_ARTIFACTS)


@pytest.mark.parametrize("shape", ["fresh-clone", "pre-move-checkout"])
def test_update_plans_and_skips_nothing_for_the_recorded_link_paths_in_either_checkout_shape(
    tmp_path: Path, shape: str
):
    """marshal Story 139.17: the state keeps its two recorded link-path skips, the manifest names neither path, so
    ``run_update`` plans nothing and skips nothing for them whether the links exist or not."""
    # Rung 1 needs a git repo even for a dry run; rung 2 (a clean tree) does not.
    subprocess.run(["git", "-C", str(tmp_path), "init", "-q", "-b", "main"], check=True, capture_output=True)
    if shape == "pre-move-checkout":
        _link_bmad_artifacts(tmp_path)
    packaged = _load_packaged_manifest()
    manifest = Manifest(
        model_version=packaged.model_version,
        never_write=packaged.never_write,
        entries=tuple(entry for entry in packaged.entries if entry.id == "gitignore"),
    )
    (tmp_path / ".gitignore").write_text("", encoding="utf-8")
    write_state(
        SeedState(
            model_version=packaged.model_version,
            seed_model_version="0.1.0",
            adopted_at="2026-10-11T08:57:57Z",
            last_update="2026-10-11T08:57:57Z",
            mode="adopt",
            agents=(),
            managed=(),
            skips=(*_RECORDED_LINK_SKIPS, ".gitignore"),
            legacy=(),
            migrations_applied=(),
            opted_out=(),
        ),
        repo_root=tmp_path,
        never_write=NeverWrite(patterns=()),
    )

    def _unreachable_confirm() -> bool:
        raise AssertionError("dry-run must not confirm")

    result = run_update(tmp_path, manifest, confirm=_unreachable_confirm, in_loop_home=False)

    assert result.plan.actions == (), format_plan_diff(result.plan.actions)
    assert {item.pattern for item in result.plan.skipped} <= {".gitignore"}


def test_format_plan_diff_names_diverged_artifacts():
    actions = (
        Action(
            artifact_id="gitignore",
            artifact_class=ArtifactClass.HYBRID_MANAGED_REGION,
            current_state=ArtifactState.PRESENT_DIVERGENT,
            target_state=ArtifactState.PRESENT_CONFORMANT,
            target_path=".gitignore",
            rationale="missing model-ignores region",
            chosen_anchor=(("<top>",),),
        ),
    )
    text = format_plan_diff(actions)
    assert "gitignore (.gitignore):" in text
    assert "missing model-ignores region" in text


@pytest.mark.slow
def test_local_recipes_adopt_dry_run_yields_empty_plan_excluding_deferred():
    repo_root = _local_recipes_root()
    if repo_root is None:
        pytest.fail("not inside the local-recipes monorepo checkout: this live-tree oracle reads that checkout")

    manifest = _load_packaged_manifest()
    plan_path = repo_root / ".marshal" / "plan.json"
    had_plan = plan_path.is_file()
    prior_plan_bytes = plan_path.read_bytes() if had_plan else None

    try:

        def _unreachable_confirm() -> bool:
            raise AssertionError("dry-run must not confirm")

        slug = _resolve_project_slug(repo_root)
        result = run_adopt(
            repo_root,
            manifest,
            apply=False,
            confirm=_unreachable_confirm,
            slug=slug or None,
            in_loop_home=False,
        )
        filtered = assertable_adopt_actions(result.plan.actions)
        assert filtered == (), format_plan_diff(filtered)
        assertable_skipped_artifact_ids(result.plan.skipped)
    finally:
        if had_plan:
            plan_path.write_bytes(prior_plan_bytes)  # type: ignore[arg-type]
        elif plan_path.is_file():
            plan_path.unlink()
            marshal_dir = plan_path.parent
            if marshal_dir.is_dir() and not any(marshal_dir.iterdir()):
                marshal_dir.rmdir()


@pytest.mark.slow
def test_local_recipes_update_dry_run_yields_empty_plan_with_documented_skips():
    repo_root = _local_recipes_root()
    if repo_root is None:
        pytest.fail("not inside the local-recipes monorepo checkout: this live-tree oracle reads that checkout")

    manifest = _load_packaged_manifest()
    plan_path = repo_root / ".marshal" / "plan.json"
    had_plan = plan_path.is_file()
    prior_plan_bytes = plan_path.read_bytes() if had_plan else None

    try:

        def _unreachable_confirm() -> bool:
            raise AssertionError("dry-run must not confirm")

        slug = _resolve_project_slug(repo_root)
        result = run_update(
            repo_root,
            manifest,
            confirm=_unreachable_confirm,
            slug=slug or None,
            in_loop_home=False,
        )
        assert result.plan.actions == (), format_plan_diff(result.plan.actions)
        assertable_update_skipped(result.plan.skipped, expected=LOCAL_RECIPES_UPDATE_DRY_RUN_SKIPPED)
    finally:
        if had_plan:
            plan_path.write_bytes(prior_plan_bytes)  # type: ignore[arg-type]
        elif plan_path.is_file():
            plan_path.unlink()
            marshal_dir = plan_path.parent
            if marshal_dir.is_dir() and not any(marshal_dir.iterdir()):
                marshal_dir.rmdir()
