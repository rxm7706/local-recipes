"""Unit tests for pyforge.scribe.promote — the promotion boundary (Story 1.3).

Every test uses `tmp_path` for both the fake user-local source directory and
the `.agents/memory/` target — never the real
`~/.claude/projects/<encoded-path>/memory/` tree — matching the I/O &
Edge-Case Matrix in
spec-1-3-promotion-workflow-proposal-then-confirm-team-voice-rewrite.md.
"""

from __future__ import annotations

import os
import re
import subprocess
from pathlib import Path

import pytest

from pyforge.scribe.promote import (
    apply_promotion,
    classify_and_draft,
    default_user_local_root,
    rewrite_team_voice,
    write_pointer_stub,
)
from pyforge.scribe.secret_scan import SecretRefusedError

_MEMORY_MD_STARTER = """# Team Memory Index

## Feedback

## Project

## Reference
"""


@pytest.fixture()
def repo_root(tmp_path: Path) -> Path:
    root = tmp_path / "repo"
    root.mkdir()
    return root


@pytest.fixture()
def memory_root(repo_root: Path) -> Path:
    root = repo_root / ".agents" / "memory"
    root.mkdir(parents=True)
    (root / "MEMORY.md").write_text(_MEMORY_MD_STARTER, encoding="utf-8")
    (root / "hubs").mkdir()
    for hub in ("feedback", "project", "reference"):
        (root / "hubs" / f"{hub}.md").write_text(f"# {hub.title()}\n\n## Entries\n", encoding="utf-8")
    return root


@pytest.fixture()
def source_root(tmp_path: Path) -> Path:
    root = tmp_path / "source"
    root.mkdir()
    return root


def _write(source_root: Path, filename: str, content: str) -> Path:
    path = source_root / filename
    path.write_text(content, encoding="utf-8")
    return path


# --- classification -----------------------------------------------------


def test_classify_team_relevant_flat_frontmatter(source_root: Path, memory_root: Path, repo_root: Path) -> None:
    _write(
        source_root,
        "feedback_run_tests_first.md",
        "---\n"
        "name: run-tests-first\n"
        "description: Run the test suite before opening a PR.\n"
        "type: feedback\n"
        "---\n"
        "Always run the full test suite before opening a PR.\n",
    )

    proposal = classify_and_draft(source_root, memory_root, repo_root)

    assert len(proposal.entries) == 1
    entry = proposal.entries[0]
    assert entry.classification == "team-relevant"
    assert entry.capture_type == "feedback"
    assert entry.slug == "run-tests-first"
    assert entry.target_path == memory_root / "feedback" / "run-tests-first.md"
    assert "Always run the full test suite" in entry.rewritten_text
    assert entry.memory_index_line.startswith("- [run-tests-first](../feedback/run-tests-first.md)")


def test_classify_team_relevant_nested_metadata_frontmatter(
    source_root: Path, memory_root: Path, repo_root: Path
) -> None:
    _write(
        source_root,
        "project_widget_status.md",
        "---\n"
        "name: widget-status\n"
        "description: Widget project is in progress.\n"
        "metadata:\n"
        "  node_type: memory\n"
        "  type: project\n"
        "  originSessionId: abc-123\n"
        "---\n"
        "Widget project status: in progress, resume at wave B.\n",
    )

    proposal = classify_and_draft(source_root, memory_root, repo_root)

    assert len(proposal.entries) == 1
    entry = proposal.entries[0]
    assert entry.classification == "team-relevant"
    assert entry.capture_type == "project"
    assert entry.slug == "widget-status"


def test_classify_mixed_shapes_in_one_source_dir(source_root: Path, memory_root: Path, repo_root: Path) -> None:
    _write(
        source_root,
        "feedback_flat_shape.md",
        "---\nname: a\ndescription: A flat-shape rule.\ntype: feedback\n---\nBody A.\n",
    )
    _write(
        source_root,
        "feedback_nested_shape.md",
        "---\nname: b\ndescription: A nested-shape rule.\nmetadata:\n  type: feedback\n---\nBody B.\n",
    )

    proposal = classify_and_draft(source_root, memory_root, repo_root)

    assert len(proposal.entries) == 2
    classifications = {e.source_path.name: e.classification for e in proposal.entries}
    assert classifications == {
        "feedback_flat_shape.md": "team-relevant",
        "feedback_nested_shape.md": "team-relevant",
    }


def test_classify_already_promoted_flat(source_root: Path, memory_root: Path, repo_root: Path) -> None:
    _write(
        source_root,
        "feedback_done.md",
        "---\n"
        "name: done\n"
        "description: Already handled.\n"
        "type: feedback\n"
        "promoted: true\n"
        "---\n"
        "Promoted to .agents/memory/feedback/done.md.\n",
    )

    proposal = classify_and_draft(source_root, memory_root, repo_root)

    assert len(proposal.entries) == 1
    assert proposal.entries[0].classification == "already-promoted"
    assert proposal.promotable == ()


def test_classify_already_promoted_nested_any_indentation(
    source_root: Path, memory_root: Path, repo_root: Path
) -> None:
    _write(
        source_root,
        "feedback_done2.md",
        "---\n"
        "name: done2\n"
        "description: Already handled too.\n"
        "metadata:\n"
        "    type: feedback\n"
        "    promoted: true\n"
        "---\n"
        "Promoted to .agents/memory/feedback/done2.md.\n",
    )

    proposal = classify_and_draft(source_root, memory_root, repo_root)

    assert proposal.entries[0].classification == "already-promoted"


def test_classify_personal_description_keyword(source_root: Path, memory_root: Path, repo_root: Path) -> None:
    _write(
        source_root,
        "feedback_tone.md",
        "---\n"
        "name: tone\n"
        "description: Keep responses terse and to the point.\n"
        "type: feedback\n"
        "---\n"
        "Personal preference about response length.\n",
    )

    proposal = classify_and_draft(source_root, memory_root, repo_root)

    assert len(proposal.entries) == 1
    entry = proposal.entries[0]
    assert entry.classification == "personal"
    assert "terse" in entry.reason
    assert proposal.promotable == ()


def test_classify_stale_missing_referenced_path(source_root: Path, memory_root: Path, repo_root: Path) -> None:
    _write(
        source_root,
        "feedback_stale_path.md",
        "---\n"
        "name: stale-path\n"
        "description: References a module that no longer exists.\n"
        "type: feedback\n"
        "---\n"
        "See `src/pyforge/scribe/nonexistent_module.py` for details.\n",
    )

    proposal = classify_and_draft(source_root, memory_root, repo_root)

    assert len(proposal.entries) == 1
    entry = proposal.entries[0]
    assert entry.classification == "stale"
    assert "src/pyforge/scribe/nonexistent_module.py" in entry.reason


def test_classify_stale_when_referenced_path_exists_is_not_stale(
    source_root: Path, memory_root: Path, repo_root: Path
) -> None:
    (repo_root / "src").mkdir()
    (repo_root / "src" / "real_module.py").write_text("# real\n", encoding="utf-8")
    _write(
        source_root,
        "feedback_real_path.md",
        "---\n"
        "name: real-path\n"
        "description: References a module that exists.\n"
        "type: feedback\n"
        "---\n"
        "See `src/real_module.py` for details.\n",
    )

    proposal = classify_and_draft(source_root, memory_root, repo_root)

    assert proposal.entries[0].classification == "team-relevant"


def test_classify_malformed_frontmatter_missing_closing_delimiter_never_crashes(
    source_root: Path, memory_root: Path, repo_root: Path
) -> None:
    _write(
        source_root,
        "feedback_broken.md",
        "---\nname: broken\ndescription: no closing delimiter\ntype: feedback\nBody text.\n",
    )

    proposal = classify_and_draft(source_root, memory_root, repo_root)

    assert len(proposal.entries) == 1
    entry = proposal.entries[0]
    assert entry.classification == "stale"
    assert "malformed" in entry.reason


def test_classify_malformed_frontmatter_missing_type_never_crashes(
    source_root: Path, memory_root: Path, repo_root: Path
) -> None:
    _write(
        source_root,
        "feedback_no_type.md",
        "---\nname: no-type\ndescription: has no type field\n---\nBody text.\n",
    )

    proposal = classify_and_draft(source_root, memory_root, repo_root)

    assert len(proposal.entries) == 1
    entry = proposal.entries[0]
    assert entry.classification == "stale"
    assert "malformed" in entry.reason


def test_classify_missing_source_dir_raises_value_error_before_any_read(
    memory_root: Path, repo_root: Path, tmp_path: Path
) -> None:
    missing = tmp_path / "does-not-exist"
    with pytest.raises(ValueError, match="does not exist"):
        classify_and_draft(missing, memory_root, repo_root)


def test_classify_slug_collision_within_one_batch_previews_distinct_slugs(
    source_root: Path, memory_root: Path, repo_root: Path
) -> None:
    """Two different filenames whose Q9 transform derives the *same* base
    slug (`dup-case`) must preview as distinct slugs, in filename-sort
    order, matching what `apply_promotion()` will actually do."""
    _write(
        source_root,
        "feedback_dup-case.md",
        "---\nname: a\ndescription: First entry.\ntype: feedback\n---\nFirst body.\n",
    )
    _write(
        source_root,
        "feedback_dup_case.md",
        "---\nname: b\ndescription: Second entry.\ntype: feedback\n---\nSecond body.\n",
    )

    proposal = classify_and_draft(source_root, memory_root, repo_root)

    slugs = [e.slug for e in proposal.entries]
    assert slugs == ["dup-case", "dup-case-2"]


# --- team-voice rewrite ---------------------------------------------------


def test_rewrite_strips_i_prefer_framing() -> None:
    result = rewrite_team_voice("I prefer to keep the build script simple.")
    assert "I prefer" not in result
    assert "keep the build script simple" in result


def test_rewrite_strips_i_want_framing() -> None:
    result = rewrite_team_voice("I want new contributors to run tests first.")
    assert "I want" not in result
    assert "new contributors to run tests first" in result


def test_rewrite_drops_user_prefers_framing() -> None:
    result = rewrite_team_voice("The user prefers no upstream commitment yet.")
    assert "user prefers" not in result
    assert "no upstream commitment yet" in result


def test_rewrite_drops_bare_user_prefers_without_the() -> None:
    result = rewrite_team_voice("user prefers a smaller batch size.")
    assert "user prefers" not in result
    assert "a smaller batch size" in result


def test_rewrite_drops_parenthetical_git_short_hash() -> None:
    result = rewrite_team_voice("Confirmed cleanly (commit `31eb4e6bba`) and shipped.")
    assert "31eb4e6bba" not in result
    assert result == "Confirmed cleanly and shipped."


def test_rewrite_preserves_paths_commands_and_labels() -> None:
    text = (
        "**Why:** keeps CI green.\n\n"
        "**How to apply:** run `pixi run -e pyforge-scribe pyforge-scribe-test` "
        "and check `src/pyforge/scribe/capture.py`."
    )
    result = rewrite_team_voice(text)
    assert result == text


def test_rewrite_does_not_touch_unrelated_parenthetical() -> None:
    text = "Use the fast path (see the README) when possible."
    assert rewrite_team_voice(text) == text


# --- apply_promotion ------------------------------------------------------


def test_apply_promotion_writes_via_capture_and_stubs_the_source(
    source_root: Path, memory_root: Path, repo_root: Path
) -> None:
    source_path = _write(
        source_root,
        "feedback_run_tests_first.md",
        "---\n"
        "name: run-tests-first\n"
        "description: I prefer running tests before opening a PR.\n"
        "type: feedback\n"
        "---\n"
        "I prefer that contributors run the full test suite (commit `31eb4e6bba`) "
        "before opening a PR.\n",
    )

    proposal = classify_and_draft(source_root, memory_root, repo_root)
    results = apply_promotion(memory_root, proposal)

    assert len(results) == 1
    written_path = results[0].path
    assert written_path == memory_root / "feedback" / "run-tests-first.md"
    content = written_path.read_text(encoding="utf-8")
    assert "I prefer" not in content
    assert "31eb4e6bba" not in content
    assert "run the full test suite" in content

    hub = (memory_root / "hubs" / "feedback.md").read_text(encoding="utf-8")
    assert hub.count(results[0].memory_index_line) == 1
    assert "run-tests-first" not in (memory_root / "MEMORY.md").read_text(encoding="utf-8")

    # Source is rewritten to a pointer stub (Story 1.4, FR-5) that keeps the original body below its
    # pointer line (Story 46.2, SCRIBE-CAP-40): the team-voice rewrite is the record's, the note's own text stays.
    stub = source_path.read_text(encoding="utf-8")
    assert "promoted: true" in stub
    assert ".agents/memory/feedback/run-tests-first.md" in stub
    assert stub.endswith(
        "I prefer that contributors run the full test suite (commit `31eb4e6bba`) before opening a PR.\n"
    )


def test_apply_promotion_reinvocation_is_idempotent_no_duplicate_no_rewrite(
    source_root: Path, memory_root: Path, repo_root: Path
) -> None:
    """The FR-6 proof: promote once, then re-scan + re-apply against the
    same source dir must be a complete no-op -- no new `.agents/memory/`
    file, no duplicate `MEMORY.md` line, stub untouched a second time."""
    source_path = _write(
        source_root,
        "feedback_run_tests_first.md",
        "---\nname: run-tests-first\ndescription: Run tests first.\ntype: feedback\n---\n"
        "Run the full test suite before opening a PR.\n",
    )

    first_proposal = classify_and_draft(source_root, memory_root, repo_root)
    first_results = apply_promotion(memory_root, first_proposal)
    assert len(first_results) == 1
    stub_after_first = source_path.read_text(encoding="utf-8")
    memory_md_after_first = (memory_root / "MEMORY.md").read_text(encoding="utf-8")
    written_files_after_first = sorted((memory_root / "feedback").glob("*.md"))

    second_proposal = classify_and_draft(source_root, memory_root, repo_root)
    assert len(second_proposal.entries) == 1
    assert second_proposal.entries[0].classification == "already-promoted"
    assert second_proposal.promotable == ()

    second_results = apply_promotion(memory_root, second_proposal)

    assert second_results == []
    assert source_path.read_text(encoding="utf-8") == stub_after_first
    assert (memory_root / "MEMORY.md").read_text(encoding="utf-8") == memory_md_after_first
    assert sorted((memory_root / "feedback").glob("*.md")) == written_files_after_first


# --- write_pointer_stub -----------------------------------------------------


def test_write_pointer_stub_format(tmp_path: Path) -> None:
    source_path = tmp_path / "feedback_example.md"
    source_path.write_text("---\ntype: feedback\n---\noriginal body\n", encoding="utf-8")

    write_pointer_stub(source_path, "feedback", "example-slug", promoted_date="2026-08-07")

    # Story 46.2 (SCRIBE-CAP-40, AC4): the original body is kept, byte for byte, below the pointer line.
    assert source_path.read_bytes() == (
        b"---\n"
        b"type: feedback\n"
        b"promoted: true\n"
        b"promoted_date: 2026-08-07\n"
        b"---\n"
        b"Promoted to `.agents/memory/feedback/example-slug.md` on 2026-08-07.\n"
        b"original body\n"
    )


def test_write_pointer_stub_keeps_the_original_body_byte_for_byte(tmp_path: Path) -> None:
    """AC4: blank lines, a trailing space, a bare `---` rule and non-ASCII text all survive the stub."""
    body = "\nFirst line  \n\n---\n**Why:** caf\u00e9, na\u00efve.\n\n\nLast line without a newline"
    source_path = tmp_path / "feedback_example.md"
    source_path.write_bytes(
        b"---\nname: example\ndescription: A rule.\ntype: feedback\n---" + b"\n" + body.encode("utf-8")
    )

    write_pointer_stub(source_path, "feedback", "example-slug", promoted_date="2026-08-07")

    stub = source_path.read_bytes()
    pointer = b"Promoted to `.agents/memory/feedback/example-slug.md` on 2026-08-07.\n"
    assert stub.endswith(pointer + body.encode("utf-8"))
    assert stub.startswith(b"---\ntype: feedback\npromoted: true\npromoted_date: 2026-08-07\n---\n" + pointer)


def test_write_pointer_stub_called_twice_is_byte_identical(tmp_path: Path) -> None:
    """The idempotence proof for the writer itself: same arguments twice
    produces the exact same bytes both times -- a full overwrite, never an
    append or a duplicate section."""
    source_path = tmp_path / "feedback_example.md"
    source_path.write_text("---\ntype: feedback\n---\noriginal body\n", encoding="utf-8")

    write_pointer_stub(source_path, "feedback", "example-slug", promoted_date="2026-08-07")
    first_bytes = source_path.read_bytes()

    write_pointer_stub(source_path, "feedback", "example-slug", promoted_date="2026-08-07")
    second_bytes = source_path.read_bytes()

    assert first_bytes == second_bytes
    assert second_bytes.count(b"original body") == 1  # the stub is never nested inside a second stub


def test_write_pointer_stub_uses_actual_written_slug_not_stale_preview(
    source_root: Path, memory_root: Path, repo_root: Path
) -> None:
    """If another writer claims the previewed slug between `classify_and_draft()`
    and `apply_promotion()`, the stub must name the file `capture()` actually
    wrote, not the stale preview -- proven by forcing that exact collision."""
    source_path = _write(
        source_root,
        "feedback_dup-case.md",
        "---\nname: a\ndescription: A rule.\ntype: feedback\n---\nBody text.\n",
    )

    proposal = classify_and_draft(source_root, memory_root, repo_root)
    assert proposal.entries[0].slug == "dup-case"

    # Simulate a concurrent writer claiming the previewed slug first.
    (memory_root / "feedback").mkdir(parents=True, exist_ok=True)
    (memory_root / "feedback" / "dup-case.md").write_text("someone else got here first\n", encoding="utf-8")

    results = apply_promotion(memory_root, proposal)

    assert len(results) == 1
    actual_path = results[0].path
    assert actual_path.name == "dup-case-2.md"  # capture()'s own collision suffix

    stub = source_path.read_text(encoding="utf-8")
    assert ".agents/memory/feedback/dup-case-2.md" in stub
    assert ".agents/memory/feedback/dup-case.md" not in stub


def test_apply_promotion_is_a_no_op_when_nothing_is_promotable(
    source_root: Path, memory_root: Path, repo_root: Path
) -> None:
    _write(
        source_root,
        "feedback_tone.md",
        "---\nname: tone\ndescription: Keep responses terse.\ntype: feedback\n---\nBody.\n",
    )

    proposal = classify_and_draft(source_root, memory_root, repo_root)
    results = apply_promotion(memory_root, proposal)

    assert results == []
    assert list((memory_root / "feedback").glob("*.md")) == []


def test_apply_promotion_resolves_in_batch_collision_to_distinct_files(
    source_root: Path, memory_root: Path, repo_root: Path
) -> None:
    _write(
        source_root,
        "feedback_dup-case.md",
        "---\nname: a\ndescription: First entry.\ntype: feedback\n---\nFirst body.\n",
    )
    _write(
        source_root,
        "feedback_dup_case.md",
        "---\nname: b\ndescription: Second entry.\ntype: feedback\n---\nSecond body.\n",
    )

    proposal = classify_and_draft(source_root, memory_root, repo_root)
    results = apply_promotion(memory_root, proposal)

    written = sorted(p.name for p in (memory_root / "feedback").glob("*.md"))
    assert written == ["dup-case-2.md", "dup-case.md"]
    assert [r.path.name for r in results] == ["dup-case.md", "dup-case-2.md"]


# --- default_user_local_root ----------------------------------------------


def test_default_user_local_root_encodes_non_alnum_chars(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    fake_home = tmp_path / "fakehome"
    fake_home.mkdir()
    project_dir = tmp_path / "work" / ".bmad-loop" / "my-repo"
    project_dir.mkdir(parents=True)
    monkeypatch.setattr(Path, "home", lambda: fake_home)
    monkeypatch.chdir(project_dir)

    result = default_user_local_root()

    expected_encoded = re.sub(r"[^A-Za-z0-9]", "-", str(Path.cwd()))
    assert result == fake_home / ".claude" / "projects" / expected_encoded / "memory"
    # The '/' immediately before the dotted ".bmad-loop" segment doubles up
    # with the '.' itself -- both become '-', landing as "--bmad-loop-".
    assert "--bmad-loop-" in expected_encoded


# --- the default source from any worktree (Story 46.2, SCRIBE-CAP-40, AC3) ----------------------------------------

_GIT_ENV = {
    **{k: v for k, v in os.environ.items() if not k.startswith(("GIT_", "PRE_COMMIT_"))},
    "GIT_AUTHOR_NAME": "t",
    "GIT_AUTHOR_EMAIL": "t@example.invalid",
    "GIT_COMMITTER_NAME": "t",
    "GIT_COMMITTER_EMAIL": "t@example.invalid",
    "GIT_CONFIG_GLOBAL": os.devnull,
    "GIT_CONFIG_NOSYSTEM": "1",
}


def _git(cwd: Path, *args: str) -> None:
    subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, env=_GIT_ENV)


def _encoded(path: Path) -> str:
    return re.sub(r"[^A-Za-z0-9]", "-", str(path))


def test_default_user_local_root_from_a_linked_worktree_is_the_primary_checkouts(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Every worktree of a repository shares the one auto-memory folder the primary checkout's path names; the
    folder a linked worktree's own path would name does not exist, so the cwd-derived default failed there."""
    fake_home = tmp_path / "fakehome"
    fake_home.mkdir()
    primary = (tmp_path / "work" / "my-repo").resolve()
    primary.mkdir(parents=True)
    _git(primary, "init", "-q", "-b", "main")
    _git(primary, "commit", "-q", "--allow-empty", "-m", "base")
    linked = primary.parent / "my-repo-wt-lane"
    _git(primary, "worktree", "add", "-q", "-b", "lane", str(linked))
    (linked / "docs" / "deep").mkdir(parents=True)
    monkeypatch.setattr(Path, "home", lambda: fake_home)
    expected = fake_home / ".claude" / "projects" / _encoded(primary) / "memory"

    monkeypatch.chdir(primary)
    assert default_user_local_root() == expected
    monkeypatch.chdir(linked)
    assert default_user_local_root() == expected
    monkeypatch.chdir(linked / "docs" / "deep")
    assert default_user_local_root() == expected


def test_default_user_local_root_outside_a_repository_is_the_cwd_derived_folder(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    fake_home = tmp_path / "fakehome"
    fake_home.mkdir()
    plain = (tmp_path / "plain").resolve()
    plain.mkdir()
    monkeypatch.setattr(Path, "home", lambda: fake_home)
    monkeypatch.chdir(plain)

    assert default_user_local_root() == fake_home / ".claude" / "projects" / _encoded(plain) / "memory"


# --- receipts and spent state (Story 46.2, SCRIBE-CAP-40, AC1) -----------------------------------------------------


def _note(source_root: Path, filename: str, description: str, body: str, capture_type: str = "project") -> Path:
    return _write(
        source_root,
        filename,
        f'---\nname: {filename[:-3]}\ndescription: "{description}"\nmetadata:\n  type: {capture_type}\n---\n{body}',
    )


def test_a_landing_receipt_is_classified_receipt(source_root: Path, memory_root: Path, repo_root: Path) -> None:
    _note(
        source_root,
        "project_widget_landing.md",
        "PR #4242 merged 2031-02-03 (merge `0ab12cd34e`): the widget job runs in two minutes",
        "Landed in one PR, #4242, merged as `0ab12cd34e` on 2031-02-03.\n",
    )

    entry = classify_and_draft(source_root, memory_root, repo_root).entries[0]

    assert entry.classification == "receipt"
    assert "description-is-a-receipt" in entry.reason


def test_a_project_note_whose_body_is_mostly_receipts_is_classified_receipt(
    source_root: Path, memory_root: Path, repo_root: Path
) -> None:
    _note(
        source_root,
        "project_widget_history.md",
        "What the widget work did, in order.",
        "PR #11 merged as `abc1234def`.\nPR #12 landed on main.\nStory 9.9 closed; row DW-widget-9-9-1 closed.\n"
        "One closing remark about the rollout.\n",
    )

    entry = classify_and_draft(source_root, memory_root, repo_root).entries[0]

    assert entry.classification == "receipt"
    assert "body-is-mostly-receipts" in entry.reason


def test_a_feedback_note_with_receipt_lines_stays_team_relevant(
    source_root: Path, memory_root: Path, repo_root: Path
) -> None:
    """Only a project note is a receipt on its body: a feedback rule may quote the pull requests that taught it."""
    _note(
        source_root,
        "feedback_widget_history.md",
        "What the widget work did, in order.",
        "PR #11 merged as `abc1234def`.\nPR #12 landed on main.\nStory 9.9 closed; row DW-widget-9-9-1 closed.\n"
        "One closing remark about the rollout.\n",
        capture_type="feedback",
    )

    entry = classify_and_draft(source_root, memory_root, repo_root).entries[0]

    assert entry.classification == "team-relevant"


def test_a_short_feedback_rule_about_pull_requests_without_a_number_stays_team_relevant(
    source_root: Path, memory_root: Path, repo_root: Path
) -> None:
    """The bare words `PR` and `pull request` are not a pull-request id: only `#NNN` and a commit id are."""
    _note(
        source_root,
        "feedback_check_the_pr.md",
        "Check a PR is merged before deleting its branch.",
        "Always check the PR is merged before deleting its branch.\n"
        "A closed PR is not a merged PR; read its state, never the title.\n"
        "**Why:** a closed PR once looked merged.\n",
        capture_type="feedback",
    )

    entry = classify_and_draft(source_root, memory_root, repo_root).entries[0]

    assert entry.classification == "team-relevant"


def test_a_project_note_that_says_merged_pr_without_a_number_is_not_a_receipt(
    source_root: Path, memory_root: Path, repo_root: Path
) -> None:
    _note(
        source_root,
        "project_merge_rule.md",
        "Operator ruling (zz): a PR is merged only after the operator reads its checks.",
        "The ruling stands until it is withdrawn in chat.\n",
    )

    entry = classify_and_draft(source_root, memory_root, repo_root).entries[0]

    assert entry.classification == "team-relevant"


def test_a_finished_project_note_is_classified_spent(source_root: Path, memory_root: Path, repo_root: Path) -> None:
    _note(
        source_root,
        "project_widget_migration.md",
        "DONE 2031-02-03: the widget migration finished and the old service is retired",
        "Nothing is left to do here.\n",
    )

    entry = classify_and_draft(source_root, memory_root, repo_root).entries[0]

    assert entry.classification == "spent"
    assert "finished-status" in entry.reason


def test_an_in_flight_handoff_note_is_classified_spent(source_root: Path, memory_root: Path, repo_root: Path) -> None:
    _note(
        source_root,
        "project_session_close.md",
        "2031-02-03 session close handoff (READ FIRST): what to do next and the local state left behind",
        "Resume at step four.\n",
    )

    entry = classify_and_draft(source_root, memory_root, repo_root).entries[0]

    assert entry.classification == "spent"
    assert "in-flight-handoff" in entry.reason


def test_a_rule_note_stays_team_relevant(source_root: Path, memory_root: Path, repo_root: Path) -> None:
    _note(
        source_root,
        "feedback_merge_commit.md",
        "Merge with gh pr merge --merge, never --rebase.",
        "**Why:** a rebase merge lost the merge commit once (PR #4242 was merged that way).\n\n"
        "**How to apply:** run `gh pr merge --merge`.\n",
        capture_type="feedback",
    )

    entry = classify_and_draft(source_root, memory_root, repo_root).entries[0]

    assert entry.classification == "team-relevant"


def test_a_feedback_rule_that_cites_a_merged_pr_in_its_description_stays_team_relevant(
    source_root: Path, memory_root: Path, repo_root: Path
) -> None:
    """Only a project note is a receipt on its description alone: a rule may name the PR that taught it."""
    _note(
        source_root,
        "feedback_merge_commit.md",
        "Merge with --merge, never --rebase (PR #4242 was merged with --rebase and lost history).",
        "Use `gh pr merge --merge`.\n",
        capture_type="feedback",
    )

    entry = classify_and_draft(source_root, memory_root, repo_root).entries[0]

    assert entry.classification == "team-relevant"


def test_an_in_progress_project_note_stays_team_relevant(source_root: Path, memory_root: Path, repo_root: Path) -> None:
    _note(
        source_root,
        "project_widget_ruling.md",
        "Operator ruling (zz): the widget service stays on its current runtime until the operator says otherwise",
        "In progress; the ruling stands until it is withdrawn in chat.\n",
    )

    entry = classify_and_draft(source_root, memory_root, repo_root).entries[0]

    assert entry.classification == "team-relevant"


def test_a_finished_status_in_a_feedback_note_is_not_spent(
    source_root: Path, memory_root: Path, repo_root: Path
) -> None:
    """`spent` is a project note's class: a feedback rule has no state to be past."""
    _note(
        source_root,
        "feedback_done_means_built.md",
        "DONE in a plan means marshal marked it; a build ends at built.",
        "Never write done by hand.\n",
        capture_type="feedback",
    )

    entry = classify_and_draft(source_root, memory_root, repo_root).entries[0]

    assert entry.classification == "team-relevant"


def test_receipts_and_spent_notes_are_never_promoted(source_root: Path, memory_root: Path, repo_root: Path) -> None:
    receipt = _note(
        source_root,
        "project_a_receipt.md",
        "PR #4242 merged (merge `0ab12cd34e`)",
        "Merged.\n",
    )
    spent = _note(source_root, "project_b_spent.md", "DONE: finished", "Finished.\n")

    proposal = classify_and_draft(source_root, memory_root, repo_root)
    results = apply_promotion(memory_root, proposal)

    assert proposal.promotable == ()
    assert results == []
    assert "promoted: true" not in receipt.read_text(encoding="utf-8")
    assert "promoted: true" not in spent.read_text(encoding="utf-8")


# --- the topic hub (Story 46.2, SCRIBE-CAP-40, AC2) ----------------------------------------------------------------


@pytest.fixture()
def topic_hubs(memory_root: Path) -> Path:
    hubs = memory_root / "hubs"
    (hubs / "widget-builds.md").write_text(
        "# Widget builds\n\nRead when: editing the widget pipeline, or reading a widget build log.\n\n## Entries\n",
        encoding="utf-8",
    )
    (hubs / "release-trains.md").write_text(
        "# Release trains\n\nRead when: cutting a release train or tagging a release.\n\n## Entries\n",
        encoding="utf-8",
    )
    return memory_root


def test_a_note_that_names_a_hub_in_its_frontmatter_lands_in_that_hub(
    source_root: Path, topic_hubs: Path, repo_root: Path
) -> None:
    _write(
        source_root,
        "feedback_named_hub.md",
        "---\nname: named-hub\ndescription: Tag a release train only from a clean tree.\ntype: feedback\n"
        "hub: release-trains\n---\nTag from a clean tree.\n",
    )

    proposal = classify_and_draft(source_root, topic_hubs, repo_root)
    entry = proposal.entries[0]
    results = apply_promotion(topic_hubs, proposal)

    assert entry.classification == "team-relevant"
    assert entry.hub == "release-trains"
    assert "frontmatter" in entry.hub_reason
    hub = (topic_hubs / "hubs" / "release-trains.md").read_text(encoding="utf-8")
    assert hub.split("## Entries")[1].count(results[0].memory_index_line) == 1
    assert "- [" not in (topic_hubs / "hubs" / "feedback.md").read_text(encoding="utf-8")


def test_a_note_without_a_named_hub_lands_in_the_hub_its_triggers_match(
    source_root: Path, topic_hubs: Path, repo_root: Path
) -> None:
    _write(
        source_root,
        "feedback_widget_log.md",
        "---\nname: widget-log\ndescription: Read the widget build log before editing the widget pipeline.\n"
        "type: feedback\n---\nThe widget build log names the failing step.\n",
    )

    proposal = classify_and_draft(source_root, topic_hubs, repo_root)
    entry = proposal.entries[0]
    results = apply_promotion(topic_hubs, proposal)

    assert entry.hub == "widget-builds"
    assert "Read when" in entry.hub_reason
    hub = (topic_hubs / "hubs" / "widget-builds.md").read_text(encoding="utf-8")
    assert hub.split("## Entries")[1].count(results[0].memory_index_line) == 1
    assert "- [" not in (topic_hubs / "hubs" / "feedback.md").read_text(encoding="utf-8")
    assert (topic_hubs / "feedback" / "widget-log.md").is_file()


def test_a_note_no_topic_fits_lands_in_its_type_hub(source_root: Path, topic_hubs: Path, repo_root: Path) -> None:
    _write(
        source_root,
        "feedback_unrelated.md",
        "---\nname: unrelated\ndescription: Water the plants on Fridays.\ntype: feedback\n---\nWater them.\n",
    )

    proposal = classify_and_draft(source_root, topic_hubs, repo_root)
    entry = proposal.entries[0]
    results = apply_promotion(topic_hubs, proposal)

    assert entry.hub == "feedback"
    assert "no topic hub fits" in entry.hub_reason
    assert (topic_hubs / "hubs" / "feedback.md").read_text(encoding="utf-8").count(results[0].memory_index_line) == 1


def test_a_note_that_names_an_unknown_hub_is_classified_stale_naming_the_hubs(
    source_root: Path, topic_hubs: Path, repo_root: Path
) -> None:
    _write(
        source_root,
        "feedback_bad_hub.md",
        "---\nname: bad-hub\ndescription: A rule.\ntype: feedback\nhub: nowhere\n---\nBody.\n",
    )

    proposal = classify_and_draft(source_root, topic_hubs, repo_root)

    assert proposal.entries[0].classification == "stale"
    assert "unknown hub 'nowhere'" in proposal.entries[0].reason
    assert "release-trains" in proposal.entries[0].reason
    assert proposal.promotable == ()


def test_the_proposals_index_line_is_shown_for_the_chosen_hub(
    source_root: Path, topic_hubs: Path, repo_root: Path
) -> None:
    _write(
        source_root,
        "feedback_named_hub.md",
        "---\nname: named-hub\ndescription: Tag a release train only from a clean tree.\ntype: feedback\n"
        "hub: release-trains\n---\nTag from a clean tree.\n",
    )

    entry = classify_and_draft(source_root, topic_hubs, repo_root).entries[0]

    assert entry.memory_index_line == (
        "- [named-hub](../feedback/named-hub.md) — Tag a release train only from a clean tree."
    )


# --- a promotion that holds a secret-shaped value writes nothing (Story 46.2, SCRIBE-CAP-40, AC5) -----------------


def _token() -> str:
    """A secret-shaped value assembled at run time, so no file of the repository holds one."""
    return "gh" + "p_" + "aB1" * 14


def _tree(root: Path) -> dict[str, bytes]:
    return {str(p.relative_to(root)): p.read_bytes() for p in sorted(root.rglob("*")) if p.is_file()}


def test_a_promotion_of_a_note_that_holds_a_secret_writes_nothing(
    source_root: Path, memory_root: Path, repo_root: Path
) -> None:
    clean = _write(
        source_root,
        "feedback_clean.md",
        "---\nname: clean\ndescription: A clean rule.\ntype: feedback\n---\nRun the tests first.\n",
    )
    leaky = _write(
        source_root,
        "feedback_leaky.md",
        f"---\nname: leaky\ndescription: A rule.\ntype: feedback\n---\nLog in with {_token()} first.\n",
    )
    memory_before = _tree(memory_root)
    source_before = {path.name: path.read_bytes() for path in (clean, leaky)}

    proposal = classify_and_draft(source_root, memory_root, repo_root)
    with pytest.raises(SecretRefusedError) as raised:
        apply_promotion(memory_root, proposal)

    message = str(raised.value)
    assert "feedback_leaky.md: the note matches the 'github-token' secret pattern (line 6)" in message
    assert message.count("feedback_leaky.md") == 1  # one finding for the note, not one per scan of it
    assert "feedback_clean.md" not in message
    assert _token() not in message
    assert _tree(memory_root) == memory_before  # the clean note, sorted first, was not written either
    assert {path.name: path.read_bytes() for path in (clean, leaky)} == source_before


def test_a_secret_only_in_a_notes_description_refuses_the_promotion(
    source_root: Path, memory_root: Path, repo_root: Path
) -> None:
    _write(
        source_root,
        "feedback_leaky.md",
        f"---\nname: leaky\ndescription: Log in with {_token()}\ntype: feedback\n---\nRun the tests first.\n",
    )

    proposal = classify_and_draft(source_root, memory_root, repo_root)

    with pytest.raises(SecretRefusedError) as raised:
        apply_promotion(memory_root, proposal)

    assert "the note matches the 'github-token' secret pattern (line 3)" in str(raised.value)
    assert str(raised.value).count("github-token") == 1


def test_a_note_that_is_not_promoted_is_not_scanned(source_root: Path, memory_root: Path, repo_root: Path) -> None:
    """A personal, receipt or spent note never lands, so a secret in it refuses nothing."""
    _write(
        source_root,
        "feedback_tone.md",
        f"---\nname: tone\ndescription: Keep responses terse.\ntype: feedback\n---\nOld token {_token()}.\n",
    )

    proposal = classify_and_draft(source_root, memory_root, repo_root)

    assert apply_promotion(memory_root, proposal) == []


# --- a note opts out of the receipt and spent checks (Story 46.2 review, MEDIUM-1) ---------------------------------


def test_a_project_note_that_names_its_hub_is_not_hidden_as_spent(
    source_root: Path, topic_hubs: Path, repo_root: Path
) -> None:
    """A rule about done stories carries a capital DONE in its description: its author files it on purpose."""
    _write(
        source_root,
        "project_done_stories.md",
        '---\nname: done-stories\ndescription: "DONE stories are read from the ledger, never from the PR title"\n'
        "metadata:\n  type: project\nhub: release-trains\n---\nRead the ledger.\n",
    )

    entry = classify_and_draft(source_root, topic_hubs, repo_root).entries[0]

    assert entry.classification == "team-relevant"
    assert entry.hub == "release-trains"
    assert "receipt and spent checks skipped" in entry.reason
    assert "hub:" in entry.reason


def test_a_receipt_shaped_note_that_names_its_hub_is_not_hidden(
    source_root: Path, topic_hubs: Path, repo_root: Path
) -> None:
    _write(
        source_root,
        "project_landing_rule.md",
        '---\nname: landing-rule\ndescription: "PR #4242 merged (merge `0ab12cd34e`): tag only from a clean tree"\n'
        "metadata:\n  type: project\nhub: release-trains\n---\nTag from a clean tree.\n",
    )

    entry = classify_and_draft(source_root, topic_hubs, repo_root).entries[0]

    assert entry.classification == "team-relevant"
    assert entry.hub == "release-trains"


def test_a_note_with_promote_true_is_not_hidden_and_the_reason_says_so(
    source_root: Path, memory_root: Path, repo_root: Path
) -> None:
    _write(
        source_root,
        "project_done_stories.md",
        '---\nname: done-stories\ndescription: "DONE stories are read from the ledger, never from the PR title"\n'
        "metadata:\n  type: project\npromote: true\n---\nRead the ledger.\n",
    )

    entry = classify_and_draft(source_root, memory_root, repo_root).entries[0]

    assert entry.classification == "team-relevant"
    assert "receipt and spent checks skipped" in entry.reason
    assert "promote: true" in entry.reason


def test_promote_false_does_not_opt_out(source_root: Path, memory_root: Path, repo_root: Path) -> None:
    _write(
        source_root,
        "project_done_stories.md",
        '---\nname: done-stories\ndescription: "DONE: finished"\nmetadata:\n  type: project\npromote: false\n---\nDone.\n',
    )

    assert classify_and_draft(source_root, memory_root, repo_root).entries[0].classification == "spent"


def test_the_opt_out_does_not_rescue_a_personal_or_stale_note(
    source_root: Path, topic_hubs: Path, repo_root: Path
) -> None:
    _write(
        source_root,
        "feedback_tone.md",
        "---\nname: tone\ndescription: Keep responses terse.\ntype: feedback\npromote: true\n---\nBody.\n",
    )
    _write(
        source_root,
        "feedback_stale.md",
        "---\nname: stale\ndescription: A rule.\ntype: feedback\npromote: true\n---\nSee `src/never/existed.py`.\n",
    )

    classes = {
        e.source_path.name: e.classification for e in classify_and_draft(source_root, topic_hubs, repo_root).entries
    }

    assert classes == {"feedback_tone.md": "personal", "feedback_stale.md": "stale"}


# --- a promoted record carries its Enforcement line (Story 46.2 review round) ---------------------------------------


def test_a_promoted_feedback_record_ends_with_a_prose_enforcement_line_naming_its_description(
    source_root: Path, memory_root: Path, repo_root: Path
) -> None:
    _write(
        source_root,
        "feedback_run_tests_first.md",
        "---\nname: run-tests-first\ndescription: Run tests first.\ntype: feedback\n---\nRun the full suite first.\n",
    )
    _write(
        source_root,
        "project_ruling.md",
        '---\nname: ruling\ndescription: "Operator ruling (zz): the service stays."\nmetadata:\n  type: project\n---\n'
        "The ruling stands.\n",
    )

    results = apply_promotion(memory_root, classify_and_draft(source_root, memory_root, repo_root))

    texts = {r.path.name: r.path.read_text(encoding="utf-8") for r in results}
    assert texts["run-tests-first.md"].endswith("Run the full suite first.\n\nEnforcement: prose — Run tests first.\n")
    assert texts["run-tests-first.md"].count("\nEnforcement: ") == 1
    assert "Enforcement:" not in texts["ruling.md"]


# --- the hub bar (Story 46.2 review round, LOW-1): a thin match falls back to the type hub ------------------------------


def test_a_note_whose_hub_words_sit_mostly_in_its_body_lands_in_its_type_hub(
    source_root: Path, topic_hubs: Path, repo_root: Path
) -> None:
    """One description word and one body word match `widget-builds`: that is score 4, below the bar."""
    _write(
        source_root,
        "feedback_thin_match.md",
        "---\nname: thin-match\ndescription: Notes about the pipeline.\ntype: feedback\n---\n"
        "The widget is mentioned once in passing.\n",
    )

    entry = classify_and_draft(source_root, topic_hubs, repo_root).entries[0]

    assert entry.hub == "feedback"
    assert "no topic hub fits" in entry.hub_reason


def test_a_note_whose_body_alone_matches_many_hub_words_lands_in_its_type_hub(
    source_root: Path, topic_hubs: Path, repo_root: Path
) -> None:
    """Body words alone never reach the bar: at least one match must sit in the note's own description or name."""
    _write(
        source_root,
        "feedback_body_only.md",
        "---\nname: body-only\ndescription: Water the plants on Fridays.\ntype: feedback\n---\n"
        "The widget pipeline writes a build log; read the widget build log, and the release train, and its tag.\n",
    )

    entry = classify_and_draft(source_root, topic_hubs, repo_root).entries[0]

    assert entry.hub == "feedback"


def test_a_note_with_two_description_words_matching_a_hub_still_lands_there(
    source_root: Path, topic_hubs: Path, repo_root: Path
) -> None:
    _write(
        source_root,
        "feedback_two_words.md",
        "---\nname: two-words\ndescription: Read the widget log first.\ntype: feedback\n---\nBody.\n",
    )

    entry = classify_and_draft(source_root, topic_hubs, repo_root).entries[0]

    assert entry.hub == "widget-builds"


def test_a_note_with_one_description_word_and_a_body_full_of_hub_words_lands_in_its_type_hub(
    source_root: Path, topic_hubs: Path, repo_root: Path
) -> None:
    """Weight 6 from one description word and three body words is still thin: two description words are the bar."""
    _write(
        source_root,
        "feedback_one_word.md",
        "---\nname: one-word\ndescription: Notes on the widget.\ntype: feedback\n---\n"
        "The pipeline, the build and the log are listed in the notes.\n",
    )

    entry = classify_and_draft(source_root, topic_hubs, repo_root).entries[0]

    assert entry.hub == "feedback"


def test_a_word_two_hubs_share_names_no_topic(source_root: Path, memory_root: Path, repo_root: Path) -> None:
    """`release` and `notes` are in both triggers, so they pick neither hub; `pipeline` alone is one word."""
    hubs = memory_root / "hubs"
    (hubs / "alpha-builds.md").write_text(
        "# Alpha builds\n\nRead when: building the alpha pipeline, or writing release notes.\n\n## Entries\n",
        encoding="utf-8",
    )
    (hubs / "beta-trains.md").write_text(
        "# Beta trains\n\nRead when: cutting a beta train, or writing release notes.\n\n## Entries\n",
        encoding="utf-8",
    )
    _write(
        source_root,
        "feedback_shared_words.md",
        "---\nname: shared-words\ndescription: Write the release notes pipeline.\ntype: feedback\n---\nBody.\n",
    )
    _write(
        source_root,
        "feedback_own_words.md",
        "---\nname: own-words\ndescription: Check the alpha pipeline.\ntype: feedback\n---\nBody.\n",
    )

    entries = {e.source_path.name: e for e in classify_and_draft(source_root, memory_root, repo_root).entries}

    assert entries["feedback_shared_words.md"].hub == "feedback"
    assert entries["feedback_own_words.md"].hub == "alpha-builds"


# --- an unreadable note is named and skipped (Story 46.2 review round, LOW-5) ---------------------------------------


def test_a_note_that_is_not_utf8_is_reported_by_name_and_skipped(
    source_root: Path, memory_root: Path, repo_root: Path
) -> None:
    (source_root / "feedback_binary.md").write_bytes(b"---\nname: x\n---\n\xff\xfe not text\n")
    _write(
        source_root,
        "feedback_fine.md",
        "---\nname: fine\ndescription: A rule.\ntype: feedback\n---\nRun the tests first.\n",
    )

    proposal = classify_and_draft(source_root, memory_root, repo_root)

    classes = {e.source_path.name: e for e in proposal.entries}
    assert classes["feedback_binary.md"].classification == "stale"
    assert classes["feedback_binary.md"].reason.startswith("unreadable: ")
    assert "UTF-8" in classes["feedback_binary.md"].reason
    assert classes["feedback_fine.md"].classification == "team-relevant"
    assert [e.source_path.name for e in proposal.promotable] == ["feedback_fine.md"]


def test_a_folder_named_like_a_note_is_reported_unreadable_not_raised(
    source_root: Path, memory_root: Path, repo_root: Path
) -> None:
    (source_root / "feedback_folder.md").mkdir()

    entry = classify_and_draft(source_root, memory_root, repo_root).entries[0]

    assert entry.classification == "stale"
    assert entry.reason.startswith("unreadable: ")


# --- a bad Enforcement line refuses the whole promotion (re-review, MEDIUM-A.2 and A.3) -----------------------------


def _feedback_note(source_root: Path, filename: str, body: str) -> Path:
    return _write(
        source_root,
        filename,
        f"---\nname: {filename[:-3]}\ndescription: A rule.\ntype: feedback\n---\n{body}",
    )


def test_a_bad_enforcement_line_in_the_middle_note_writes_and_stubs_nothing_and_names_the_note(
    source_root: Path, memory_root: Path, repo_root: Path
) -> None:
    first = _feedback_note(source_root, "feedback_a_first.md", "Run the tests first.\n")
    middle = _feedback_note(source_root, "feedback_b_middle.md", "Run them twice.\n\nEnforcement: none\n")
    last = _feedback_note(source_root, "feedback_c_last.md", "Run them thrice.\n")
    memory_before = _tree(memory_root)
    sources_before = {path.name: path.read_bytes() for path in (first, middle, last)}

    proposal = classify_and_draft(source_root, memory_root, repo_root)
    with pytest.raises(ValueError) as raised:
        apply_promotion(memory_root, proposal)

    message = str(raised.value)
    assert "feedback_b_middle.md" in message
    assert "feedback_a_first.md" not in message and "feedback_c_last.md" not in message
    assert "Enforcement:" in message
    assert "nothing was written" in message
    assert _tree(memory_root) == memory_before
    assert {path.name: path.read_bytes() for path in (first, middle, last)} == sources_before


def test_one_error_names_every_note_with_a_bad_enforcement_line(
    source_root: Path, memory_root: Path, repo_root: Path
) -> None:
    _feedback_note(source_root, "feedback_a_bad.md", "Rule one.\n\nEnforcement: advice \u2014 x\n")
    _feedback_note(source_root, "feedback_b_fine.md", "Rule two.\n")
    _feedback_note(
        source_root, "feedback_c_two.md", "Rule three.\n\nEnforcement: prose \u2014 a\nEnforcement: prose \u2014 b\n"
    )
    memory_before = _tree(memory_root)

    with pytest.raises(ValueError) as raised:
        apply_promotion(memory_root, classify_and_draft(source_root, memory_root, repo_root))

    message = str(raised.value)
    assert "feedback_a_bad.md" in message and "feedback_c_two.md" in message
    assert "feedback_b_fine.md" not in message
    assert _tree(memory_root) == memory_before


def test_a_note_whose_enforcement_line_is_typed_with_a_hyphen_is_drafted_and_promoted_in_canonical_form(
    source_root: Path, memory_root: Path, repo_root: Path
) -> None:
    _feedback_note(source_root, "feedback_hyphen.md", "Run the tests first.\n\nEnforcement: prose - this note\n")

    proposal = classify_and_draft(source_root, memory_root, repo_root)
    results = apply_promotion(memory_root, proposal)

    assert proposal.entries[0].rewritten_text.endswith("Enforcement: prose \u2014 this note")
    assert results[0].path.read_text(encoding="utf-8").endswith("\n\nEnforcement: prose \u2014 this note\n")
    assert results[0].path.read_text(encoding="utf-8").count("Enforcement:") == 1
