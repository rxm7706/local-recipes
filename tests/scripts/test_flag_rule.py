"""Unit tests for ``scripts/flag_rule.py`` and ``scripts/flag_rule_baseline.py`` -- the flag rule's
machine form (doctor Story 34.1, FTFLAG-CAP-1).

One test per acceptance-criteria row and per I/O-matrix row of the story spec, plus the scan that
pins the roster as the one declared source of the exemption list.

The suite runs from ``pyforge-guild`` (``pixi run -e pyforge-guild python -m pytest
tests/scripts/test_flag_rule.py -q``), and in CI from ``scripts-lib-test`` (the ``scripts-suite`` lane's
``pyforge-guild`` step). ``pyforge-ci`` is stdlib-only (steward Story 103.3), so ``pytest.importorskip("yaml")``
skips the file there under ``pyforge-doctor-scripts-test``; it mirrors ``test_docs_gen_common.py``.
"""

from __future__ import annotations

import ast
import json
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

import pytest

pytest.importorskip("yaml")

REPO_ROOT = Path(__file__).resolve().parents[2]
_SCRIPTS_DIR = REPO_ROOT / "scripts"
if str(_SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS_DIR))

import flag_rule  # noqa: E402
import flag_rule_baseline  # noqa: E402

# The Spec's Q2, in order, then the values the operator added on 2026-12-24 (doctor Story 89.2) and on 2026-12-25
# (doctor Story 89.8), seven in all. The roster owns the list; this literal is the oracle's own copy.
Q2_EXEMPTIONS = [
    "flag-infrastructure",
    "docs-only",
    "recipe-build",
    "planning-ledger-only",
    "detector-or-gate",
    "no-new-user-surface",
    "standalone-product",
]

FLAG_BLOCK = """\
flag:
  key: pyforge.atlas.dependency_history
  provider: openfeature-file
  default: {production: off, staging: on, dev: on}
  scope: global
  fallback: "the legacy behaviour"
  cleanup: 90 days after ON in every environment (Q4)
"""

# A folder a test writes a story's file to; the rule reads a file wherever it is (doctor Story 83.6).
SPECS_DIR = "_bmad-output/fixture/tickets"


def _spec(tmp_path: Path, frontmatter: str, name: str = "spec-1-1-a-story.md") -> Path:
    path = tmp_path / SPECS_DIR / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        f"---\ntitle: a story\ntype: feature\n{frontmatter}---\n\nbody\n",
        encoding="utf-8",
    )
    return path


def _repo(tmp_path: Path, exemptions=("alpha", "beta"), baseline=None) -> Path:
    """A tmp repo root with its own roster and (optionally) baseline."""
    gov = tmp_path / "docs" / "governance"
    gov.mkdir(parents=True, exist_ok=True)
    (gov / "guild-roster.json").write_text(
        json.dumps({"flag_exemptions": list(exemptions)}), encoding="utf-8"
    )
    if baseline is not None:
        (gov / "flag-rule-baseline.json").write_text(
            json.dumps({"specs": list(baseline)}), encoding="utf-8"
        )
    return tmp_path


# --- the roster (AC 1) ---------------------------------------------------------------------


def test_roster_flag_exemptions_are_the_five_of_q2_and_the_two_added_in_order():
    roster = json.loads(
        (REPO_ROOT / "docs/governance/guild-roster.json").read_text(encoding="utf-8")
    )

    assert roster["flag_exemptions"] == Q2_EXEMPTIONS
    assert list(flag_rule.load_exemptions()) == Q2_EXEMPTIONS


def test_roster_comment_names_a_change_a_governance_act():
    roster = json.loads(
        (REPO_ROOT / "docs/governance/guild-roster.json").read_text(encoding="utf-8")
    )

    comment = " ".join(roster["$comment_flag_exemptions"])
    assert "governance act" in comment
    # Each value's meaning is given beside the list (doctor Stories 89.2 and 89.8 added the sixth and the seventh).
    assert [value for value in roster["flag_exemptions"] if f"{value} (" not in comment] == []


def test_neither_added_exemption_covers_a_capability_in_the_flag_inventory():
    roster = json.loads(
        (REPO_ROOT / "docs/governance/guild-roster.json").read_text(encoding="utf-8")
    )

    added = Q2_EXEMPTIONS[5:]  # the sixth and the seventh, after the five of Q2
    assert [
        value for value in added if value in roster["flag_retrofit_cover_exemptions"]
    ] == []


# --- classify ------------------------------------------------------------------------------


def test_a_full_block_is_flag_with_no_reasons(tmp_path: Path):
    root = _repo(tmp_path)

    result = flag_rule.classify(_spec(root, FLAG_BLOCK), repo_root=root)

    assert result.verdict == flag_rule.FLAG
    assert result.reasons == ()


def test_the_live_atlas_block_is_flag():
    # Doctor Story 83.6: atlas Story 25.1's build plan since the move to BMAD v7.
    atlas = REPO_ROOT / (
        "_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/"
        "epic-atlas-keeps-each-scanned-repo-s-dependency-histo/tickets/"
        "story-a-per-repo-dependency-history-dataset-from-git-p-plan.md"
    )

    assert flag_rule.classify(atlas).verdict == flag_rule.FLAG


def test_a_block_missing_cleanup_and_fallback_is_neither_with_one_reason_each(
    tmp_path: Path,
):
    root = _repo(tmp_path)
    block = "".join(
        ln
        for ln in FLAG_BLOCK.splitlines(keepends=True)
        if "fallback" not in ln and "cleanup" not in ln
    )

    result = flag_rule.classify(_spec(root, block), repo_root=root)

    assert result.verdict == flag_rule.NEITHER
    assert len(result.reasons) == 2
    assert any("`cleanup`" in r for r in result.reasons)
    assert any("`fallback`" in r for r in result.reasons)


def test_a_partial_block_of_key_and_provider_has_four_reasons(tmp_path: Path):
    root = _repo(tmp_path)
    block = "flag:\n  key: pyforge.x.y\n  provider: openfeature-file\n"

    result = flag_rule.classify(_spec(root, block), repo_root=root)

    assert result.verdict == flag_rule.NEITHER
    assert len(result.reasons) == 4
    for field in ("default", "scope", "fallback", "cleanup"):
        assert any(f"`{field}`" in r for r in result.reasons)


def test_an_empty_field_is_a_reason_but_a_scalar_off_default_is_a_value(tmp_path: Path):
    root = _repo(tmp_path)
    empty = FLAG_BLOCK.replace("scope: global", "scope:")
    # YAML 1.1 reads an unquoted `off` as False; that is a value, not an empty field.
    off = FLAG_BLOCK.replace("{production: off, staging: on, dev: on}", "off")

    assert flag_rule.classify(_spec(root, empty), repo_root=root).reasons == (
        "`flag:` block field `scope` is empty",
    )
    assert (
        flag_rule.classify(_spec(root, off), repo_root=root).verdict == flag_rule.FLAG
    )


def test_a_story_block_with_permanent_cleanup_is_flag(tmp_path: Path):
    root = _repo(tmp_path)
    block = FLAG_BLOCK.replace(
        "cleanup: 90 days after ON in every environment (Q4)",
        "cleanup: permanent, no cleanup clock (decision 1 of 2026-12-29)",
    )

    result = flag_rule.classify(_spec(root, block), repo_root=root)

    assert result == flag_rule.Classification(flag_rule.FLAG, ())


def test_metadata_cleanup_by_permanent_is_a_permanent_tree_flag():
    entry = {
        "metadata": {
            "owner": "doctor",
            "story": "96-1",
            "created": "2026-12-29",
            "on_everywhere": "",
            "cleanup_by": "permanent",
        }
    }

    assert flag_rule.is_permanent_tree_flag(entry)
    assert flag_rule.is_permanent_story_cleanup(
        "permanent, no cleanup clock (decision 1 of 2026-12-29)"
    )
    assert flag_rule.is_permanent_story_cleanup("permanent")
    assert not flag_rule.is_permanent_story_cleanup("permanently-later")


@pytest.mark.parametrize(
    "key",
    ["pyforge.cutover_root", "pyforge.herald.", "pyforge..x", "other.herald.x", "solo"],
)
def test_a_block_key_with_no_station_prefix_is_neither_naming_the_key(
    tmp_path: Path, key: str
):
    """doctor Story 34.7: the block's key is `pyforge.<station>.<capability>`. A key with no station segment has no
    owner once it leaves the tree, so its `done` spec could never be retired; the block is refused at the rule."""
    root = _repo(tmp_path)
    block = FLAG_BLOCK.replace("pyforge.atlas.dependency_history", key)

    result = flag_rule.classify(_spec(root, block), repo_root=root)

    assert result.verdict == flag_rule.NEITHER
    assert result.reasons == (
        f"`flag:` block key `{key}` has no `pyforge.<station>.` prefix",
    )


def test_a_flag_that_is_not_a_mapping_is_neither(tmp_path: Path):
    root = _repo(tmp_path)

    for body in ("flag:\n", "flag: true\n", "flag: [a, b]\n"):
        result = flag_rule.classify(_spec(root, body), repo_root=root)
        assert result.verdict == flag_rule.NEITHER
        assert len(result.reasons) == 1


@pytest.mark.parametrize("value", flag_rule.load_exemptions())
def test_every_listed_exemption_is_exempt(tmp_path: Path, value: str):
    result = flag_rule.classify(
        _spec(tmp_path, f"flag-exempt: {value}   # a trailing comment\n")
    )

    assert result == (flag_rule.EXEMPT, ())


def test_an_unknown_exemption_is_neither_and_names_the_value(tmp_path: Path):
    for value in ("no-flag-needed", "later"):
        result = flag_rule.classify(_spec(tmp_path, f"flag-exempt: {value}\n"))

        assert result.verdict == flag_rule.NEITHER
        assert len(result.reasons) == 1
        assert value in result.reasons[0]


def test_an_empty_exemption_is_neither(tmp_path: Path):
    result = flag_rule.classify(_spec(tmp_path, "flag-exempt:\n"))

    assert result.verdict == flag_rule.NEITHER
    assert len(result.reasons) == 1


def test_a_block_and_an_exemption_together_is_neither_naming_the_conflict(
    tmp_path: Path,
):
    result = flag_rule.classify(
        _spec(tmp_path, FLAG_BLOCK + "flag-exempt: docs-only\n")
    )

    assert result.verdict == flag_rule.NEITHER
    assert len(result.reasons) == 1
    assert "both" in result.reasons[0]


def test_a_spec_with_neither_is_neither(tmp_path: Path):
    result = flag_rule.classify(_spec(tmp_path, ""))

    assert result.verdict == flag_rule.NEITHER
    assert len(result.reasons) == 1


@pytest.mark.parametrize(
    ("text", "reason"),
    [
        ("# just a body, no fence\n", "no frontmatter"),
        ("", "no frontmatter"),
        ("---\ntype: feature\nnever closed\n", "no frontmatter"),
        ("---\n---\n", "empty"),
        ("---\n- a\n- b\n---\n", "not a mapping"),
        ("---\nkey: [unclosed\n---\n", "not valid YAML"),
    ],
)
def test_a_spec_without_usable_frontmatter_is_neither_never_a_crash(
    tmp_path: Path, text: str, reason: str
):
    path = tmp_path / "spec-1-1-x.md"
    path.write_text(text, encoding="utf-8")

    result = flag_rule.classify(path)

    assert result.verdict == flag_rule.NEITHER
    assert reason in result.reasons[0]


def test_a_missing_spec_file_is_neither_never_a_crash(tmp_path: Path):
    result = flag_rule.classify(tmp_path / "spec-9-9-absent.md")

    assert result.verdict == flag_rule.NEITHER
    assert "cannot read" in result.reasons[0]


def test_an_impossible_frontmatter_date_is_neither_never_a_raise(tmp_path: Path):
    # yaml.safe_load builds the date eagerly: `2026-02-30` raises ValueError, not YAMLError.
    path = tmp_path / "spec-1-1-x.md"
    path.write_text(
        "---\ntype: feature\ncreated: 2026-02-30\nflag-exempt: docs-only\n---\n",
        encoding="utf-8",
    )

    result = flag_rule.classify(path)

    assert result.verdict == flag_rule.NEITHER
    assert "not valid YAML" in result.reasons[0]
    assert flag_rule.in_scope(path) is False


def test_a_relative_path_is_read_against_the_repo_root(tmp_path: Path):
    root = _repo(tmp_path)
    spec = _spec(root, FLAG_BLOCK)

    assert (
        flag_rule.classify(spec.relative_to(root), repo_root=root).verdict
        == flag_rule.FLAG
    )


def test_read_frontmatter_returns_the_mapping_for_a_readable_spec(tmp_path: Path):
    root = _repo(tmp_path)
    spec = _spec(root, FLAG_BLOCK)

    mapping, why = flag_rule.read_frontmatter(spec)

    assert why == ""
    assert mapping is not None
    assert mapping["type"] == "feature"
    assert mapping["flag"]["key"] == "pyforge.atlas.dependency_history"


def test_read_frontmatter_takes_a_repo_relative_path_against_the_repo_root(
    tmp_path: Path,
):
    root = _repo(tmp_path)
    spec = _spec(root, "flag-exempt: alpha\n")

    mapping, why = flag_rule.read_frontmatter(spec.relative_to(root), repo_root=root)

    assert why == ""
    assert mapping is not None
    assert mapping["flag-exempt"] == "alpha"


def test_read_frontmatter_feeds_the_same_verdict_as_classify(tmp_path: Path):
    root = _repo(tmp_path)
    spec = _spec(root, FLAG_BLOCK)
    mapping, _ = flag_rule.read_frontmatter(spec)

    assert mapping is not None
    assert flag_rule.classify_frontmatter(mapping, ("alpha",)) == flag_rule.classify(
        spec, exemptions=("alpha",)
    )
    assert flag_rule.in_scope(mapping) is flag_rule.in_scope(spec)


@pytest.mark.parametrize(
    ("text", "reason"),
    [
        ("# just a body, no fence\n", "no frontmatter"),
        ("---\n---\n", "empty"),
        ("---\nkey: [unclosed\n---\n", "not valid YAML"),
        ("---\ncreated: 2026-02-30\n---\n", "not valid YAML"),
    ],
)
def test_read_frontmatter_reports_why_it_is_unreadable_and_never_raises(
    tmp_path: Path, text: str, reason: str
):
    path = tmp_path / "spec-1-1-x.md"
    path.write_text(text, encoding="utf-8")

    mapping, why = flag_rule.read_frontmatter(path)

    assert mapping is None
    assert reason in why


def test_read_frontmatter_of_a_missing_file_is_unreadable_never_a_raise(tmp_path: Path):
    mapping, why = flag_rule.read_frontmatter(tmp_path / "spec-9-9-absent.md")

    assert mapping is None
    assert "cannot read" in why


def test_the_roster_is_the_only_source_of_the_exemption_list(tmp_path: Path):
    root = _repo(tmp_path, exemptions=("alpha", "beta"))

    assert (
        flag_rule.classify(_spec(root, "flag-exempt: beta\n"), repo_root=root).verdict
        == flag_rule.EXEMPT
    )
    result = flag_rule.classify(
        _spec(root, "flag-exempt: docs-only\n", "spec-1-2-x.md"), repo_root=root
    )
    assert result.verdict == flag_rule.NEITHER
    assert "alpha, beta" in result.reasons[0]


def test_passed_exemptions_skip_the_roster_read(tmp_path: Path):
    # No roster under tmp_path: with `exemptions` given, classify never reads it.
    spec = _spec(tmp_path, "flag-exempt: whatever\n")

    assert (
        flag_rule.classify(spec, exemptions=("whatever",), repo_root=tmp_path).verdict
        == flag_rule.EXEMPT
    )


# --- an unreadable roster or baseline (named errors, never exit codes) ---------------------


def test_a_missing_roster_raises_a_named_error(tmp_path: Path):
    with pytest.raises(flag_rule.RosterUnreadable) as info:
        flag_rule.classify(_spec(tmp_path, FLAG_BLOCK), repo_root=tmp_path)

    assert isinstance(info.value, flag_rule.FlagRuleError)


@pytest.mark.parametrize(
    "content",
    [
        "not json",
        "[]",
        '{"other": 1}',
        '{"flag_exemptions": []}',
        '{"flag_exemptions": [1]}',
    ],
)
def test_a_roster_without_a_usable_list_raises_a_named_error(
    tmp_path: Path, content: str
):
    gov = tmp_path / "docs" / "governance"
    gov.mkdir(parents=True)
    (gov / "guild-roster.json").write_text(content, encoding="utf-8")

    with pytest.raises(flag_rule.RosterUnreadable):
        flag_rule.load_exemptions(tmp_path)


def test_a_roster_error_is_raised_even_for_a_spec_with_no_frontmatter(tmp_path: Path):
    path = tmp_path / "spec-1-1-x.md"
    path.write_text("no fence\n", encoding="utf-8")

    with pytest.raises(flag_rule.RosterUnreadable):
        flag_rule.classify(path, repo_root=tmp_path)


def test_a_missing_baseline_raises_a_named_error(tmp_path: Path):
    with pytest.raises(flag_rule.BaselineUnreadable) as info:
        flag_rule.is_post_rule("spec-1-1-x.md", repo_root=tmp_path)

    assert isinstance(info.value, flag_rule.FlagRuleError)


@pytest.mark.parametrize(
    "content", ["not json", "[]", '{"specs": "a"}', '{"specs": [1]}']
)
def test_a_baseline_without_a_usable_list_raises_a_named_error(
    tmp_path: Path, content: str
):
    gov = tmp_path / "docs" / "governance"
    gov.mkdir(parents=True)
    (gov / "flag-rule-baseline.json").write_text(content, encoding="utf-8")

    with pytest.raises(flag_rule.BaselineUnreadable):
        flag_rule.load_baseline(tmp_path)


# --- is_post_rule --------------------------------------------------------------------------


def test_a_baselined_spec_is_pre_rule_and_any_other_is_post_rule(tmp_path: Path):
    old = f"{SPECS_DIR}/spec-1-1-old.md"
    root = _repo(tmp_path, baseline=[old])

    assert flag_rule.is_post_rule(old, repo_root=root) is False
    assert flag_rule.is_post_rule(root / old, repo_root=root) is False
    assert (
        flag_rule.is_post_rule(f"{SPECS_DIR}/spec-1-2-new.md", repo_root=root) is True
    )
    assert flag_rule.is_post_rule("./" + old, repo_root=root) is False


def test_the_specs_own_created_date_never_decides_post_rule(tmp_path: Path):
    old = f"{SPECS_DIR}/spec-1-1-old.md"
    root = _repo(tmp_path, baseline=[old])
    spec = _spec(root, "created: '2020-01-01'\n", "spec-1-2-claims-to-be-old.md")

    assert flag_rule.is_post_rule(spec, repo_root=root) is True


def test_is_post_rule_reads_the_live_baseline():
    baselined = flag_rule.read_baseline()["specs"][0]
    # Doctor Story 83.6: doctor Story 34.1's build plan, minted after the ruling commit.
    this_story = (
        "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/"
        "epic-every-capability-ships-behind-a-flag-the-rule-th/tickets/"
        "story-the-flag-rule-has-a-closed-exemption-list-a-rule-plan.md"
    )

    assert flag_rule.is_post_rule(baselined) is False
    assert flag_rule.is_post_rule(REPO_ROOT / baselined) is False
    assert flag_rule.is_post_rule(this_story) is True


def test_repo_relative_normalises_the_forms_a_caller_passes(tmp_path: Path):
    assert flag_rule.repo_relative(tmp_path / "a" / "b.md", tmp_path) == "a/b.md"
    assert flag_rule.repo_relative("a/../a/b.md", tmp_path) == "a/b.md"
    assert flag_rule.repo_relative("/elsewhere/b.md", tmp_path) == "/elsewhere/b.md"


# --- in_scope (Q1) -------------------------------------------------------------------------


@pytest.mark.parametrize("kind", ["fix", "chore", "docs"])
def test_fix_chore_and_docs_are_out_of_scope(tmp_path: Path, kind: str):
    path = tmp_path / "spec-1-1-x.md"
    path.write_text(f"---\ntype: {kind}\n---\n", encoding="utf-8")

    assert flag_rule.in_scope(path) is False
    assert flag_rule.in_scope({"type": kind}) is False


def test_a_feature_is_in_scope_by_path_or_by_mapping(tmp_path: Path):
    path = tmp_path / "spec-1-1-x.md"
    path.write_text("---\ntype: 'feature'\n---\n", encoding="utf-8")

    assert flag_rule.in_scope(path) is True
    assert flag_rule.in_scope({"type": "feature"}) is True


def test_a_spec_with_no_type_or_no_frontmatter_is_out_of_scope(tmp_path: Path):
    bare = tmp_path / "spec-1-1-x.md"
    bare.write_text("no fence\n", encoding="utf-8")

    assert flag_rule.in_scope(bare) is False
    assert flag_rule.in_scope({}) is False
    assert flag_rule.in_scope(tmp_path / "absent.md") is False


# --- the population ------------------------------------------------------------------------


def test_a_story_files_build_type_is_its_v6_type_not_its_ticket_kind(tmp_path: Path):
    """Doctor Story 83.6: a story file's `type` names its ticket's kind (`story`); a converted one keeps the build
    type of its v6 story spec as `v6_type`, which the rule reads first."""
    assert flag_rule.in_scope({"type": "story", "v6_type": "feature"}) is True
    assert flag_rule.in_scope({"type": "story", "v6_type": "chore"}) is False
    assert flag_rule.in_scope({"type": "story"}) is False
    assert flag_rule.in_scope({"type": "feature"}) is True
    story = tmp_path / "story-a.md"
    story.write_text("---\nid: 1\ntype: story\nv6_type: feature\n---\n\n# A\n", encoding="utf-8")
    assert flag_rule.in_scope(story) is True


def test_a_v7_story_is_in_scope_unless_the_baseline_lists_it_or_it_came_from_v6():
    """Doctor Story 89.2 (FTFLAG-CAP-1): under BMAD v7 a Story of `type: story` is in the rule's scope from
    2026-12-24. The baseline lists the ones of before by reference; a spike and a bug are not in it."""
    listed = frozenset({"doctor:88.1"})

    assert flag_rule.in_v7_scope("story", ref="doctor:89.2", from_v6=False, listed=listed) is True
    assert flag_rule.in_v7_scope("story", ref="doctor:88.1", from_v6=False, listed=listed) is False
    assert flag_rule.in_v7_scope("story", ref="doctor:89.2", from_v6=True, listed=listed) is False
    for kind in ("spike", "bug"):
        assert flag_rule.in_v7_scope(kind, ref="doctor:89.2", from_v6=False, listed=listed) is False
    # A kind v7 does not write is judged as a Story's is, and not passed over.
    for kind in ("Story", "task", ""):
        assert flag_rule.in_v7_scope(kind, ref="doctor:89.2", from_v6=False, listed=listed) is True


def test_the_kinds_of_a_v7_ticket_are_the_ones_the_ticket_tree_reads():
    """The gate refuses a Story file of another type, so its list must be the reader's own."""
    ticket_tree = pytest.importorskip("pyforge.core.ticket_tree")

    assert set(flag_rule.V7_KINDS) == ticket_tree._LEAF_TYPES
    assert flag_rule.V7_KINDS_OUT_OF_SCOPE < set(flag_rule.V7_KINDS)


def test_a_baseline_with_no_v7_list_puts_every_v7_story_in_scope(tmp_path: Path):
    root = _repo(tmp_path, baseline=[])
    assert flag_rule.load_v7_baseline(root) == frozenset()

    for malformed in ("doctor:88.1", [1], None):
        (root / flag_rule.BASELINE_REL).write_text(
            json.dumps({"specs": [], "v7_stories": malformed}), encoding="utf-8"
        )
        with pytest.raises(flag_rule.BaselineUnreadable, match="v7_stories"):
            flag_rule.load_v7_baseline(root)


# --- one declared source, and outside every station ----------------------------------------


def _hardcoded(source: str, values) -> list[str]:
    return [v for v in values if v in source]


def test_no_exemption_value_is_hard_coded_in_the_scripts():
    values = flag_rule.load_exemptions()

    for script in ("flag_rule.py", "flag_rule_baseline.py"):
        source = (_SCRIPTS_DIR / script).read_text(encoding="utf-8")
        assert _hardcoded(source, values) == [], (
            f"{script} holds a copy of the roster's exemption list"
        )


def test_the_hard_coded_scan_catches_a_copy():
    values = flag_rule.load_exemptions()

    assert _hardcoded('EXEMPT = {"docs-only"}\n', values) == ["docs-only"]
    assert _hardcoded("# nothing to see\n", values) == []


def test_the_scripts_import_no_station_module():
    for script in ("flag_rule.py", "flag_rule_baseline.py"):
        tree = ast.parse((_SCRIPTS_DIR / script).read_text(encoding="utf-8"))
        imported = [
            alias.name if isinstance(node, ast.Import) else (node.module or "")
            for node in ast.walk(tree)
            if isinstance(node, (ast.Import, ast.ImportFrom))
            for alias in (node.names if isinstance(node, ast.Import) else [node])
        ]
        assert not [
            m for m in imported if m == "pyforge" or m.startswith("pyforge.")
        ], script


def test_flag_rule_never_exits():
    tree = ast.parse((_SCRIPTS_DIR / "flag_rule.py").read_text(encoding="utf-8"))

    calls = [ast.unparse(n.func) for n in ast.walk(tree) if isinstance(n, ast.Call)]
    assert not [c for c in calls if c in {"sys.exit", "exit", "quit", "os._exit"}]


# --- the stamper (doctor Story 83.6: the v6 baseline is stamped once in the v7 form) --------


import flag_gate_check  # noqa: E402

kit = pytest.importorskip("pyforge.testing_kit.ticket_store")

_V6_ROOT = "_bmad-output/projects/{project}/planning-artifacts/specs/spec-{key}.md"


def _v6_row(project: str, key: str) -> str:
    return _V6_ROOT.format(project=project, key=key)


def _store_repo(tmp_path: Path, rows: list[str]) -> tuple[Path, object]:
    """A repo whose v6 baseline holds ``rows`` and whose store holds doctor entries 1.1 (plan, v6 key ``1-1-old``),
    1.2 (story file only, ``1-2-unstarted``), 1.3 (plan, ``1-3-minted-after``, no v6 row) and marshal 1.1 (plan,
    ``1-1-old``)."""
    root = _repo(tmp_path, baseline=rows)
    doctor = kit.Initiative(
        name="doctor",
        epics=(
            kit.Epic(
                id=1,
                title="E",
                entries=(
                    kit.Entry(id=1, title="Old", v6_key="1-1-old", plan=kit.Plan(status="done")),
                    kit.Entry(id=2, title="Unstarted", v6_key="1-2-unstarted", story={"v6_type": "feature"}),
                    kit.Entry(id=3, title="Minted after", v6_key="1-3-minted-after", plan=kit.Plan()),
                ),
            ),
        ),
    )
    marshal = kit.Initiative(
        name="marshal",
        epics=(kit.Epic(id=1, title="E", entries=(kit.Entry(id=1, title="Old", v6_key="1-1-old", plan=kit.Plan()),)),),
    )
    data = json.loads((root / flag_rule.BASELINE_REL).read_text(encoding="utf-8"))
    data.update(ruling_sha="0" * 40, rule_date="2026-09-28")
    (root / flag_rule.BASELINE_REL).write_text(json.dumps(data), encoding="utf-8")
    return root, kit.build_store(root, (doctor, marshal))


def test_convert_stamps_each_v6_row_as_the_story_of_its_entry_and_drops_the_rest(tmp_path: Path, capsys):
    rows = [
        _v6_row("pyforge-doctor", "1-1-old"),
        _v6_row("pyforge-doctor", "1-2-unstarted"),
        _v6_row("pyforge-doctor", "9-9-gone"),
        _v6_row("pyforge-herald", "1-1-old"),
    ]
    root, built = _store_repo(tmp_path, rows)
    rel = {ref: path.relative_to(root).as_posix() for ref, path in {**built.plans, **built.story_files}.items()}

    assert flag_rule_baseline.main(["--convert"], repo_root=root) == 0

    data = json.loads((root / flag_rule.BASELINE_REL).read_text(encoding="utf-8"))
    assert data["specs"] == sorted([rel["doctor:1.1"], rel["doctor:1.2"]])
    assert data["converted_from"] == {rel["doctor:1.1"]: rows[0], rel["doctor:1.2"]: rows[1]}
    assert (data["ruling_sha"], data["rule_date"]) == ("0" * 40, "2026-09-28")
    out = capsys.readouterr().out
    assert "2 of 4" in out and rows[2] in out and rows[3] in out
    # No row for a story the v6 baseline did not hold, nor for another station's entry with the same key.
    assert flag_rule.is_post_rule(rel["doctor:1.3"], repo_root=root) is True
    assert flag_rule.is_post_rule(rel["marshal:1.1"], repo_root=root) is True
    assert flag_rule.is_post_rule(rel["doctor:1.1"], repo_root=root) is False


def test_convert_records_the_day_it_ran(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    class _Day(date):
        @classmethod
        def today(cls) -> "_Day":
            return cls(2027, 1, 2)

    monkeypatch.setattr(flag_rule_baseline, "date", _Day)
    root, _built = _store_repo(tmp_path, [_v6_row("pyforge-doctor", "1-1-old")])

    assert flag_rule_baseline.main(["--convert"], repo_root=root) == 0
    assert json.loads((root / flag_rule.BASELINE_REL).read_text(encoding="utf-8"))["converted_on"] == "2027-01-02"


def test_convert_is_stamped_once(tmp_path: Path, capsys):
    root, _built = _store_repo(tmp_path, [_v6_row("pyforge-doctor", "1-1-old")])
    assert flag_rule_baseline.main(["--convert"], repo_root=root) == 0
    before = (root / flag_rule.BASELINE_REL).read_text(encoding="utf-8")
    capsys.readouterr()

    assert flag_rule_baseline.main(["--convert"], repo_root=root) == 1
    assert "already converted" in capsys.readouterr().out
    assert (root / flag_rule.BASELINE_REL).read_text(encoding="utf-8") == before


def test_convert_with_no_planning_store_exits_2_and_writes_nothing(tmp_path: Path, capsys):
    root = _repo(tmp_path, baseline=[_v6_row("pyforge-doctor", "1-1-old")])
    before = (root / flag_rule.BASELINE_REL).read_text(encoding="utf-8")

    assert flag_rule_baseline.main(["--convert"], repo_root=root) == 2
    assert "planning store cannot be read" in capsys.readouterr().out
    assert (root / flag_rule.BASELINE_REL).read_text(encoding="utf-8") == before


def test_prune_only_removes_a_path_that_no_longer_exists_and_its_v6_row(tmp_path: Path, capsys):
    root, built = _store_repo(
        tmp_path, [_v6_row("pyforge-doctor", "1-1-old"), _v6_row("pyforge-doctor", "1-2-unstarted")]
    )
    flag_rule_baseline.main(["--convert"], repo_root=root)
    capsys.readouterr()

    assert flag_rule_baseline.main(["--prune"], repo_root=root) == 0
    assert "nothing to remove" in capsys.readouterr().out

    built.story_files["doctor:1.2"].unlink()
    assert flag_rule_baseline.main(["--prune"], repo_root=root) == 0
    data = json.loads((root / flag_rule.BASELINE_REL).read_text(encoding="utf-8"))
    kept = built.plans["doctor:1.1"].relative_to(root).as_posix()
    assert (data["specs"], list(data["converted_from"])) == ([kept], [kept])


def test_prune_never_adds_a_path(tmp_path: Path):
    root, built = _store_repo(tmp_path, [_v6_row("pyforge-doctor", "1-1-old")])
    flag_rule_baseline.main(["--convert"], repo_root=root)

    flag_rule_baseline.main(["--prune"], repo_root=root)

    assert built.plans["doctor:1.3"].relative_to(root).as_posix() not in flag_rule.load_baseline(root)


def test_prune_without_a_baseline_exits_2(tmp_path: Path):
    assert flag_rule_baseline.main(["--prune"], repo_root=tmp_path) == 2


# --- the v7 list (doctor Story 89.2) --------------------------------------------------------


def _git(root: Path, *args: str) -> str:
    identity = ("-c", "user.name=Test", "-c", "user.email=test@example.invalid")
    return subprocess.run(
        ["git", *identity, "-C", str(root), *args], capture_output=True, check=True, text=True
    ).stdout.strip()


def _v7_epic(*entries):
    return (kit.Initiative(name="doctor", epics=(kit.Epic(id=1, title="E", entries=entries),)),)


def _v7_repo(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """A repository whose first commit holds doctor 1.1 (a v7 Story), 1.2 (a v7 entry with no file), 1.3 (from v6),
    1.4 (a spike) and 1.5 (a bug), and whose working tree holds 1.6 too; the stamp's commit is the first one."""
    root = _repo(tmp_path, baseline=["a/pre-rule.md"])
    before = (
        kit.Entry(id=1, title="Before", story={}),
        kit.Entry(id=2, title="Bare before"),
        kit.Entry(id=3, title="From v6", v6_key="1-3-from-v6", story={}),
        kit.Entry(id=4, title="Spike", type="spike", story={}),
        kit.Entry(id=5, title="Bug", type="bug", story={}),
    )
    kit.build_store(root, _v7_epic(*before))
    _git(root, "init", "-q")
    _git(root, "add", "-A")
    _git(root, "commit", "-qm", "before")
    monkeypatch.setattr(flag_rule_baseline, "V7_SHA", _git(root, "rev-parse", "HEAD"))
    kit.build_store(root, _v7_epic(*before, kit.Entry(id=6, title="After", story={})))
    return root


def test_stamp_v7_lists_the_v7_stories_of_the_commits_tree_once(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys
):
    root = _v7_repo(tmp_path, monkeypatch)

    assert flag_rule_baseline.main(["--stamp-v7"], repo_root=root) == 0
    data = json.loads((root / flag_rule.BASELINE_REL).read_text(encoding="utf-8"))
    assert data["v7_stories"] == ["doctor:1.1", "doctor:1.2"]
    assert (data["v7_sha"], data["v7_rule_date"]) == (flag_rule_baseline.V7_SHA, "2026-12-24")
    assert data["specs"] == ["a/pre-rule.md"]  # the pre-rule list is not touched
    assert "2 v7 Stories" in capsys.readouterr().out

    before = (root / flag_rule.BASELINE_REL).read_text(encoding="utf-8")
    assert flag_rule_baseline.main(["--stamp-v7"], repo_root=root) == 1
    assert "stamped once" in capsys.readouterr().out
    assert (root / flag_rule.BASELINE_REL).read_text(encoding="utf-8") == before


def test_stamp_v7_with_no_such_commit_exits_2_and_writes_nothing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys
):
    root = _v7_repo(tmp_path, monkeypatch)
    monkeypatch.setattr(flag_rule_baseline, "V7_SHA", "0" * 40)
    before = (root / flag_rule.BASELINE_REL).read_text(encoding="utf-8")

    assert flag_rule_baseline.main(["--stamp-v7"], repo_root=root) == 2
    assert "0" * 40 in capsys.readouterr().out
    assert (root / flag_rule.BASELINE_REL).read_text(encoding="utf-8") == before


def test_prune_removes_a_v7_story_that_is_gone_and_adds_none(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys
):
    root = _v7_repo(tmp_path, monkeypatch)
    (root / "a").mkdir()
    (root / "a/pre-rule.md").write_text("", encoding="utf-8")
    flag_rule_baseline.main(["--stamp-v7"], repo_root=root)
    capsys.readouterr()

    assert flag_rule_baseline.main(["--prune"], repo_root=root) == 0
    assert "nothing to remove" in capsys.readouterr().out

    kit.build_store(root, _v7_epic(kit.Entry(id=2, title="Bare before"), kit.Entry(id=6, title="After", story={})))
    assert flag_rule_baseline.main(["--prune"], repo_root=root) == 0
    assert "doctor:1.1" in capsys.readouterr().out
    data = json.loads((root / flag_rule.BASELINE_REL).read_text(encoding="utf-8"))
    assert (data["v7_stories"], data["specs"]) == (["doctor:1.2"], ["a/pre-rule.md"])


def test_the_live_v7_list_is_what_the_stamped_commit_holds():
    """A hand-added reference is a finding: the list is sorted, holds each reference once, and holds none that the
    tree of its commit does not give."""
    data = flag_rule.read_baseline()
    listed = data["v7_stories"]

    assert (data["v7_sha"], data["v7_rule_date"]) == (flag_rule_baseline.V7_SHA, flag_rule_baseline.V7_RULE_DATE)
    assert listed == sorted(set(listed))
    probe = subprocess.run(
        ["git", "cat-file", "-e", f"{data['v7_sha']}^{{commit}}"], cwd=REPO_ROOT, capture_output=True, check=False
    )
    if probe.returncode:
        pytest.skip(f"commit {data['v7_sha']} is not in this clone")
    assert sorted(set(listed) - set(flag_rule_baseline.v7_stories_at(REPO_ROOT, data["v7_sha"]))) == []


def test_the_live_baseline_records_the_ruling_sha_and_a_sorted_population_each_row_from_a_v6_row():
    data = flag_rule.read_baseline()

    assert data["ruling_sha"] == flag_rule_baseline.RULING_SHA
    assert data["rule_date"] == flag_rule_baseline.RULE_DATE
    assert data["specs"] == sorted(data["specs"])
    assert len(set(data["specs"])) == len(data["specs"])
    assert sorted(data["converted_from"]) == data["specs"]
    v6 = re.compile(r"^_bmad-output/projects/[^/]+/planning-artifacts/specs/spec-\d+-\d+-[^/]*\.md$")
    assert [row for row in data["converted_from"].values() if not v6.match(row)] == []


def test_each_live_row_is_the_story_of_the_entry_its_v6_row_names():
    """Each row is justified against the v6 baseline: the row is the story the gate judges for the entry of the v6
    row's station whose `v6_key` names the v6 row's file; and each v6 row was in the ruling commit's tree."""
    data = flag_rule.read_baseline()
    by_rel = {subject.rel: subject for subject in flag_gate_check.subjects(REPO_ROOT)}
    unjustified = [
        rel
        for rel, row in data["converted_from"].items()
        if rel not in by_rel
        or flag_rule_baseline.v6_identity(row) != (by_rel[rel].station, by_rel[rel].v6_key)
    ]
    assert unjustified == []
    sha = flag_rule_baseline.RULING_SHA
    probe = subprocess.run(
        ["git", "cat-file", "-e", f"{sha}^{{commit}}"], cwd=REPO_ROOT, capture_output=True, check=False
    )
    if probe.returncode:
        pytest.skip(f"ruling commit {sha} is not in this clone")
    names = set(
        subprocess.run(
            ["git", "ls-tree", "-r", "-z", "--name-only", sha], cwd=REPO_ROOT, capture_output=True, check=True
        ).stdout.decode("utf-8").split("\0")
    )
    assert [row for row in data["converted_from"].values() if row not in names] == [], "a v6 row was hand-added"


def test_the_reference_pages_yaml_examples_classify_as_written(tmp_path: Path):
    page = (REPO_ROOT / "docs/reference/story-spec-flag-block.md").read_text(
        encoding="utf-8"
    )
    blocks = re.findall(r"```yaml\n(.*?)```", page, flags=re.DOTALL)
    # doctor Story 34.7 added the third: a removal story, itself exempt, that names the key it retires
    assert len(blocks) == 3, (
        "the page carries one flagged, one exempt and one retiring example"
    )

    verdicts = []
    for i, block in enumerate(blocks):
        path = tmp_path / f"spec-1-{i}-example.md"
        path.write_text(block, encoding="utf-8")
        assert flag_rule.in_scope(path) is True
        verdicts.append(flag_rule.classify(path))

    assert verdicts == [
        (flag_rule.FLAG, ()),
        (flag_rule.EXEMPT, ()),
        (flag_rule.EXEMPT, ()),
    ]
    retiring, _why = flag_rule.read_frontmatter(
        tmp_path / "spec-1-2-example.md", repo_root=tmp_path
    )
    assert retiring is not None
    assert str(retiring.get("retires-flag", "")).startswith("pyforge.")


# --- doctor Story 70.1: the readers the gate and the inventory call thousands of times ------------------------------

_LEXICAL_CASES = ["/", "/a", "/a/b", "/a/b/c", "/a/bc", "/ab", "a", "a/b", ".", "/a/b/../c", "a/../b", "//a"]


@pytest.mark.parametrize("path", _LEXICAL_CASES)
@pytest.mark.parametrize("base", _LEXICAL_CASES)
def test_lexical_tail_agrees_with_relative_to(path: str, base: str):
    def reference(p: Path, b: Path) -> tuple[str, ...] | None:
        try:
            return p.relative_to(b).parts
        except ValueError:
            return None

    assert flag_rule.lexical_tail(Path(path), Path(base)) == reference(Path(path), Path(base))


def test_repo_relative_keeps_its_answers(tmp_path: Path):
    root = tmp_path / "repo"
    (root / "a").mkdir(parents=True)
    (tmp_path / "link").symlink_to(root, target_is_directory=True)
    assert flag_rule.repo_relative(root / "a" / "b.md", root) == "a/b.md"
    assert flag_rule.repo_relative(root / "x" / ".." / "a" / "b.md", root) == "a/b.md"
    assert flag_rule.repo_relative(root, root) == "."
    assert flag_rule.repo_relative("a/./b.md", root) == "a/b.md"
    # Under the root only once resolved: the fallback still answers.
    assert flag_rule.repo_relative(tmp_path / "link" / "a" / "b.md", root) == "a/b.md"
    outside = tmp_path / "elsewhere" / "c.md"
    assert flag_rule.repo_relative(outside, root) == outside.as_posix()


def test_read_frontmatter_gives_each_caller_its_own_mapping(tmp_path: Path):
    spec = tmp_path / "spec.md"
    spec.write_text("---\ntype: feature\nflag:\n  key: pyforge.atlas.x\n---\nbody\n", encoding="utf-8")
    first, why = flag_rule.read_frontmatter(spec)
    assert why == "" and first == {"type": "feature", "flag": {"key": "pyforge.atlas.x"}}
    first["flag"]["key"] = "changed"
    second, _ = flag_rule.read_frontmatter(spec)
    assert second == {"type": "feature", "flag": {"key": "pyforge.atlas.x"}}
    # A changed file is read as it now is: the parse is kept by the block's text, not by the path.
    spec.write_text("---\ntype: chore\n---\nbody\n", encoding="utf-8")
    assert flag_rule.read_frontmatter(spec) == ({"type": "chore"}, "")


def test_read_frontmatter_keeps_each_refusal(tmp_path: Path):
    bad = tmp_path / "bad.md"
    for text, why in (
        ("---\ncreated: 2026-02-30\n---\n", "frontmatter is not valid YAML"),
        ("---\n---\n", "frontmatter is empty"),
        ("---\n- a\n---\n", "frontmatter is not a mapping"),
    ):
        bad.write_text(text, encoding="utf-8")
        for _ in range(2):  # the second read comes from the kept parse
            mapping, reason = flag_rule.read_frontmatter(bad)
            assert mapping is None and reason.startswith(why), reason


# --- Story 96.2 (DOCTOR-CAP-124): several keys on one Story ---------------------------------------

TWO_KEY_BLOCK = """\
flag:
  key:
    - pyforge.atlas.one
    - pyforge.atlas.two
  provider: openfeature-file
  default: {production: off, staging: on, dev: on}
  scope: global
  fallback: "the legacy behaviour"
  cleanup: 90 days after ON in every environment (Q4)
"""


def test_a_story_with_two_keys_is_flag(tmp_path: Path):
    """DOCTOR-CAP-124 several: a Story with two keys, the block is valid."""
    root = _repo(tmp_path)

    result = flag_rule.classify(_spec(root, TWO_KEY_BLOCK), repo_root=root)

    assert result.verdict == flag_rule.FLAG
    assert result.reasons == ()
    keys = flag_rule.flag_keys({"key": ["pyforge.atlas.one", "pyforge.atlas.two"]})
    assert keys == ("pyforge.atlas.one", "pyforge.atlas.two")


def test_a_two_key_block_whose_second_key_has_no_station_prefix_is_neither(tmp_path: Path):
    root = _repo(tmp_path)
    block = TWO_KEY_BLOCK.replace("pyforge.atlas.two", "atlas.two")

    result = flag_rule.classify(_spec(root, block), repo_root=root)

    assert result.verdict == flag_rule.NEITHER
    assert any("atlas.two" in reason for reason in result.reasons)
