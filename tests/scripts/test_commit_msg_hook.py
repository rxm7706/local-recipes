"""`scripts/commit_msg_hook.py` -- the Co-Authored-By/AI-attribution refusal
(steward Story 66.2, STEWRD-CAP-154) plus the Story 59.6 /
CAP-137 commit-subject shape WARNING (Ruling 17, never a refusal -- see the
module docstring for why it stays advisory), plus the refusal of a commit
under a test fixture's identity (steward Story 171.1, STEWRD-CAP-212).

Runs under `pixi run -e pyforge-ci pyforge-doctor-scripts-test` (`pytest
tests/scripts -q`) -- the hook is stdlib-only by design (``subprocess`` is
stdlib), matching every other `tests/scripts/` fixture's dependency-free env.
"""
from __future__ import annotations

import importlib.util
import os
import subprocess
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = REPO_ROOT / "scripts" / "commit_msg_hook.py"
KIT_CFE_SURFACE = REPO_ROOT / "src" / "shared" / "packages" / "pyforge-testing-kit" / "src" / "pyforge" / "testing_kit" / "cfe_surface.py"


@pytest.fixture(scope="module")
def hook():
    spec = importlib.util.spec_from_file_location("commit_msg_hook_under_test", SCRIPT)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


# An address no reserved name covers: what a real committer's looks like.
A_REAL_ADDRESS = "1+someone@users.noreply.github.com"


@pytest.fixture(autouse=True)
def _the_test_decides_the_identity(hook, monkeypatch) -> None:
    """``main()`` reads the identity git will write. Each test below decides it; the machine the suite runs on,
    whose identity may be anything or nothing, never does."""
    monkeypatch.setattr(hook, "_commit_identities", lambda: [("author", A_REAL_ADDRESS), ("committer", A_REAL_ADDRESS)])


# --- offending_lines (pre-existing Co-Authored-By/AI-attribution rule) -----


def test_clean_message_has_no_offending_lines(hook) -> None:
    assert hook.offending_lines("Fix the widget\n\nBody text here.\n") == []


def test_co_authored_by_is_offending(hook) -> None:
    hits = hook.offending_lines("Fix the widget\n\nCo-Authored-By: Someone <x@example.com>\n")
    assert any(name == "Co-Authored-By trailer" for _n, name, _line in hits)


def test_comment_lines_are_ignored(hook) -> None:
    assert hook.offending_lines("Fix the widget\n\n# Co-Authored-By: not real\n") == []


# --- subject_line -------------------------------------------------------------


def test_subject_line_skips_comments_and_blanks(hook) -> None:
    message = "\n# a leading comment\n\nFix the widget\n\nBody.\n"
    assert hook.subject_line(message) == "Fix the widget"


# --- subject_shape_warning (Story 59.6 / CAP-137, Ruling 17) ----------------


def test_capitalized_no_period_subject_is_clean(hook) -> None:
    assert hook.subject_shape_warning("Fix the widget", staged=[]) is None


def test_lowercase_subject_warns(hook) -> None:
    warning = hook.subject_shape_warning("fix the widget", staged=[])
    assert warning is not None
    assert "Capitalized sentence" in warning


def test_trailing_period_warns(hook) -> None:
    warning = hook.subject_shape_warning("Fix the widget.", staged=[])
    assert warning is not None
    assert "trailing period" in warning


def test_auto_checkpoint_marker_is_exempt(hook) -> None:
    assert hook.subject_shape_warning("wip: 59.6 (auto-checkpoint)", staged=[]) is None


def test_conventional_subject_outside_recipes_warns(hook) -> None:
    warning = hook.subject_shape_warning("fix(scribe): repair the thing", staged=["src/foo.py"])
    assert warning is not None
    assert "recipes/" in warning


def test_conventional_subject_under_recipes_is_clean(hook) -> None:
    staged = ["recipes/foo/recipe.yaml"]
    assert hook.subject_shape_warning("fix(foo): bump version", staged=staged) is None


def test_conventional_subject_mixed_paths_still_warns(hook) -> None:
    staged = ["recipes/foo/recipe.yaml", "docs/dreams/foo.md"]
    warning = hook.subject_shape_warning("fix(foo): bump version", staged=staged)
    assert warning is not None


def test_conventional_subject_cfe_changelog_is_clean(hook) -> None:
    """Steward Story 164.11: the changelog is the testing kit's, under the skill's real folder."""
    staged = [".agents/skills/conda-forge-expert/CHANGELOG.md"]
    assert hook.subject_shape_warning("retro(cfe): note a gotcha", staged=staged) is None
    surface = hook._cfe_surface()
    assert surface is not None and Path(surface.__file__).resolve() == KIT_CFE_SURFACE.resolve()


def test_without_the_kit_beside_it_the_attribution_rule_still_refuses(tmp_path, monkeypatch, capsys) -> None:
    """Steward Story 164.11: the session hook and marshal's dispatch load this script into a tree that may not hold the
    testing kit. The attribution rule never waits on the kit; the shape rule then grants no changelog exemption."""
    scripts = tmp_path / "scripts"
    scripts.mkdir()
    (scripts / "commit_msg_hook.py").write_bytes(SCRIPT.read_bytes())
    spec = importlib.util.spec_from_file_location("commit_msg_hook_without_the_kit", scripts / "commit_msg_hook.py")
    assert spec is not None and spec.loader is not None
    alone = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(alone)
    assert alone._cfe_surface() is None
    staged = [".agents/skills/conda-forge-expert/CHANGELOG.md"]
    assert alone.subject_shape_warning("retro(cfe): note a gotcha", staged=staged) is not None
    monkeypatch.setattr(alone, "_staged_paths", lambda: [])
    msg_file = tmp_path / "COMMIT_EDITMSG"
    msg_file.write_text("Fix the widget\n\nCo-Authored-By: Someone <x@example.com>\n", encoding="utf-8")
    assert alone.main([str(msg_file)]) == 1


def test_conventional_subject_no_staged_info_warns(hook) -> None:
    warning = hook.subject_shape_warning("fix(foo): bump version", staged=None)
    assert warning is not None


def test_empty_subject_is_not_warned(hook) -> None:
    assert hook.subject_shape_warning("", staged=[]) is None


# --- main() end-to-end: shape rule warns but never refuses ------------------


def test_main_warns_on_bad_shape_but_exits_zero(hook, tmp_path, monkeypatch, capsys) -> None:
    monkeypatch.setattr(hook, "_staged_paths", lambda: [])
    msg_file = tmp_path / "COMMIT_EDITMSG"
    msg_file.write_text("fix the widget\n", encoding="utf-8")
    rc = hook.main([str(msg_file)])
    assert rc == 0
    out = capsys.readouterr().out
    assert "commit-msg warning" in out


def test_main_still_refuses_co_authored_by(hook, tmp_path, monkeypatch) -> None:
    monkeypatch.setattr(hook, "_staged_paths", lambda: [])
    msg_file = tmp_path / "COMMIT_EDITMSG"
    msg_file.write_text("Fix the widget\n\nCo-Authored-By: Someone <x@example.com>\n", encoding="utf-8")
    rc = hook.main([str(msg_file)])
    assert rc == 1


# --- a commit under a test fixture's identity (Story 171.1, STEWRD-CAP-212) ---


@pytest.mark.parametrize(
    "email",
    [
        "t@example.com",  # the pair that sat in the clone's config from 2026-09-20 to 2026-12-23
        "T@EXAMPLE.ORG",
        "doctor-test@example.net",
        "dev@mail.example.com",
        "t@example.invalid",
        "runner@build.test",
        "someone@corp.example",
        "preflight@localhost",
        "svc@db.localhost",
        "t@t",
        "eval@local",
    ],
)
def test_an_address_in_a_reserved_or_single_label_domain_is_a_fixtures(hook, email: str) -> None:
    assert hook.is_fixture_email(email)


@pytest.mark.parametrize(
    "email",
    [
        A_REAL_ADDRESS,
        "dev@contest.org",  # ends in `test.org`, not in the reserved `.test`
        "dev@myexample.com",  # not `example.com` and not under it
        "dev@example.co",
        "dev@localhost.dev",
    ],
)
def test_an_address_in_any_other_domain_is_not_a_fixtures(hook, email: str) -> None:
    assert not hook.is_fixture_email(email)


def test_main_refuses_a_commit_whose_author_is_a_fixture_and_names_where_git_read_it(
    hook, tmp_path, monkeypatch, capsys
) -> None:
    monkeypatch.setattr(hook, "_staged_paths", lambda: [])
    monkeypatch.setattr(hook, "_commit_identities", lambda: [("author", "t@example.com"), ("committer", A_REAL_ADDRESS)])
    monkeypatch.setattr(hook, "_where_git_read", lambda email: "file:.git/config (local scope)")
    msg_file = tmp_path / "COMMIT_EDITMSG"
    msg_file.write_text("Fix the widget\n", encoding="utf-8")
    assert hook.main([str(msg_file)]) == 1
    out = capsys.readouterr().out
    assert "commit refused" in out
    assert "author: t@example.com" in out
    assert "file:.git/config (local scope)" in out
    assert "committer:" not in out, "the committer's address is real and is not named"


def test_main_refuses_a_commit_whose_committer_alone_is_a_fixture(hook, tmp_path, monkeypatch, capsys) -> None:
    monkeypatch.setattr(hook, "_staged_paths", lambda: [])
    monkeypatch.setattr(hook, "_commit_identities", lambda: [("author", A_REAL_ADDRESS), ("committer", "t@t")])
    monkeypatch.setattr(hook, "_where_git_read", lambda email: "the environment or the command line")
    msg_file = tmp_path / "COMMIT_EDITMSG"
    msg_file.write_text("Fix the widget\n", encoding="utf-8")
    assert hook.main([str(msg_file)]) == 1
    assert "committer: t@t" in capsys.readouterr().out


def test_main_passes_a_commit_whose_identity_git_cannot_resolve(hook, tmp_path, monkeypatch) -> None:
    """Git refuses that commit itself; the hook names no address it did not read."""
    monkeypatch.setattr(hook, "_staged_paths", lambda: [])
    monkeypatch.setattr(hook, "_commit_identities", lambda: [])
    msg_file = tmp_path / "COMMIT_EDITMSG"
    msg_file.write_text("Fix the widget\n", encoding="utf-8")
    assert hook.main([str(msg_file)]) == 0


def test_main_names_both_refusals_when_the_message_and_the_identity_both_fail(
    hook, tmp_path, monkeypatch, capsys
) -> None:
    monkeypatch.setattr(hook, "_staged_paths", lambda: [])
    monkeypatch.setattr(hook, "_commit_identities", lambda: [("author", "t@example.com")])
    monkeypatch.setattr(hook, "_where_git_read", lambda email: "file:.git/config (local scope)")
    msg_file = tmp_path / "COMMIT_EDITMSG"
    msg_file.write_text("Fix the widget\n\nCo-Authored-By: Someone <x@example.com>\n", encoding="utf-8")
    assert hook.main([str(msg_file)]) == 1
    out = capsys.readouterr().out
    assert "Co-Authored-By trailer" in out and "author: t@example.com" in out


# The scratch repository below is the test's own. Git hands a hook its locator variables (`GIT_DIR` names
# `.git/worktrees/<name>` from a linked worktree), and with one set `git -C <scratch> config user.email ...` writes
# the shared config of the repository it names: that is how a fixture's pair reached the clone on 2026-09-20. So
# every git call here runs without them, and reads no configuration but the scratch repository's.
def _scratch_git_env(home: Path) -> dict[str, str]:
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    return {**env, "HOME": str(home), "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1"}


def _scratch_repo_with_the_hook(tmp_path: Path) -> tuple[Path, dict[str, str]]:
    repo = tmp_path / "scratch"
    env = _scratch_git_env(tmp_path)
    subprocess.run(["git", "init", "-q", "-b", "main", str(repo)], check=True, env=env)
    hook_file = repo / ".git" / "hooks" / "commit-msg"
    hook_file.write_text(f'#!/bin/sh\nexec "{sys.executable}" "{SCRIPT}" "$1"\n', encoding="utf-8")
    hook_file.chmod(0o755)
    (repo / "a.txt").write_text("a\n", encoding="utf-8")
    subprocess.run(["git", "-C", str(repo), "add", "a.txt"], check=True, env=env)
    return repo, env


def _config(repo: Path, env: dict[str, str], key: str, value: str) -> None:
    subprocess.run(["git", "-C", str(repo), "config", key, value], check=True, env=env)


def _commit(repo: Path, env: dict[str, str], *extra: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", "-C", str(repo), "commit", "-q", "-m", "Add a file", *extra], capture_output=True, text=True, env=env
    )


def test_git_refuses_a_commit_under_the_fixture_pair_and_names_the_repositorys_config(tmp_path: Path) -> None:
    repo, env = _scratch_repo_with_the_hook(tmp_path)
    _config(repo, env, "user.email", "t@example.com")
    _config(repo, env, "user.name", "t")
    refused = _commit(repo, env)
    said = refused.stdout + refused.stderr
    assert refused.returncode != 0, said
    assert "author: t@example.com" in said and "committer: t@example.com" in said
    assert ".git/config (local scope)" in said
    log = subprocess.run(["git", "-C", str(repo), "log", "--oneline"], capture_output=True, text=True, env=env)
    assert log.stdout == "", "no commit was made"

    _config(repo, env, "user.email", A_REAL_ADDRESS)
    _config(repo, env, "user.name", "Someone")
    made = _commit(repo, env)
    assert made.returncode == 0, made.stdout + made.stderr


def test_git_refuses_a_fixture_author_given_on_the_command_line_and_says_no_file_set_it(tmp_path: Path) -> None:
    repo, env = _scratch_repo_with_the_hook(tmp_path)
    _config(repo, env, "user.email", A_REAL_ADDRESS)
    _config(repo, env, "user.name", "Someone")
    refused = _commit(repo, env, "--author", "t <t@example.com>")
    said = refused.stdout + refused.stderr
    assert refused.returncode != 0, said
    assert "author: t@example.com" in said
    assert "the environment or the command line" in said
    assert "committer:" not in said
