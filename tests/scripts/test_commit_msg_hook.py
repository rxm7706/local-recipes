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
import re
import subprocess
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = REPO_ROOT / "scripts" / "commit_msg_hook.py"
KIT_CFE_SURFACE = REPO_ROOT / "src" / "shared" / "packages" / "pyforge-testing-kit" / "src" / "pyforge" / "testing_kit" / "cfe_surface.py"


def _load(name: str):
    spec = importlib.util.spec_from_file_location(name, SCRIPT)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


@pytest.fixture(scope="module")
def hook():
    return _load("commit_msg_hook_under_test")


# An address no reserved name covers: what a real committer's looks like.
A_REAL_ADDRESS = "1+someone@users.noreply.github.com"


@pytest.fixture(autouse=True)
def _the_test_decides_the_identity(hook, monkeypatch) -> None:
    """``main()`` reads the identity git will write. A test that calls ``hook.main`` gets this one unless it sets
    its own, so the machine the suite runs on, whose identity may be anything or nothing, decides no verdict. A test
    that loads the script afresh patches its copy or runs it in a scratch repository."""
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
    monkeypatch.setattr(alone, "_commit_identities", lambda: [("author", A_REAL_ADDRESS)])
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
        "fleet@test.local",  # three of the platform's own tests write it; RFC 6762 keeps `.local` off the internet
        "t@example.com.",  # the root's trailing dot
        "t",  # no domain: git writes `<t>`
        "",  # nothing: git writes `<>`
    ],
)
def test_an_address_with_no_domain_or_in_a_reserved_or_single_label_one_is_a_fixtures(hook, email: str) -> None:
    assert hook.is_fixture_email(email)


@pytest.mark.parametrize(
    "email",
    [
        A_REAL_ADDRESS,
        "dev@contest.org",  # ends in `test.org`, not in the reserved `.test`
        "dev@myexample.com",  # not `example.com` and not under it
        "dev@example.co",
        "dev@localhost.dev",
        "dev@local.dev",
        "github-actions[bot]@users.noreply.github.com",
    ],
)
def test_an_address_in_any_other_domain_is_not_a_fixtures(hook, email: str) -> None:
    assert not hook.is_fixture_email(email)


def test_main_refuses_a_commit_whose_author_is_a_fixture_and_lists_the_keys_that_set_an_email(
    hook, tmp_path, monkeypatch, capsys
) -> None:
    monkeypatch.setattr(hook, "_staged_paths", lambda: [])
    monkeypatch.setattr(hook, "_commit_identities", lambda: [("author", "t@example.com"), ("committer", A_REAL_ADDRESS)])
    monkeypatch.setattr(hook, "_email_keys", lambda: ["local\tfile:.git/config\tuser.email t@example.com"])
    msg_file = tmp_path / "COMMIT_EDITMSG"
    msg_file.write_text("Fix the widget\n", encoding="utf-8")
    assert hook.main([str(msg_file)]) == 1
    out = capsys.readouterr().out
    assert "commit refused" in out
    assert "  author: t@example.com\n" in out
    assert "  local\tfile:.git/config\tuser.email t@example.com\n" in out
    assert "committer:" not in out, "the committer's address is real and is not named"


def test_main_refuses_a_commit_whose_committer_alone_is_a_fixture(hook, tmp_path, monkeypatch, capsys) -> None:
    monkeypatch.setattr(hook, "_staged_paths", lambda: [])
    monkeypatch.setattr(hook, "_commit_identities", lambda: [("author", A_REAL_ADDRESS), ("committer", "t@t")])
    monkeypatch.setattr(hook, "_email_keys", lambda: [])
    msg_file = tmp_path / "COMMIT_EDITMSG"
    msg_file.write_text("Fix the widget\n", encoding="utf-8")
    assert hook.main([str(msg_file)]) == 1
    out = capsys.readouterr().out
    assert "  committer: t@t\n" in out
    assert "no configuration key sets an email" in out


def test_main_passes_a_clean_message_with_no_identity_to_judge(hook, tmp_path, monkeypatch) -> None:
    """That git's own failure to resolve an identity reaches ``main`` as no identity is the scratch-repository
    test's below."""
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
    monkeypatch.setattr(hook, "_email_keys", lambda: [])
    msg_file = tmp_path / "COMMIT_EDITMSG"
    msg_file.write_text("Fix the widget\n\nCo-Authored-By: Someone <x@example.com>\n", encoding="utf-8")
    assert hook.main([str(msg_file)]) == 1
    out = capsys.readouterr().out
    assert "Co-Authored-By trailer" in out and "  author: t@example.com\n" in out


# The scratch repository below is the test's own. Git hands a hook its locator variables (`GIT_DIR` names
# `.git/worktrees/<name>` from a linked worktree), and with one set `git -C <scratch> config user.email ...` writes
# the shared config of the repository it names: that is how a fixture's pair reached the clone on 2026-09-20. So
# every git call here runs without them, and reads no configuration but the scratch repository's.
def _scratch_git_env(home: Path) -> dict[str, str]:
    # `EMAIL` too: git takes it as an address someone gave.
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_") and k != "EMAIL"}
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


def test_git_refuses_a_commit_under_the_fixture_pair_and_lists_the_repositorys_key(tmp_path: Path) -> None:
    repo, env = _scratch_repo_with_the_hook(tmp_path)
    _config(repo, env, "user.email", "t@example.com")
    _config(repo, env, "user.name", "t")
    refused = _commit(repo, env)
    said = refused.stdout + refused.stderr
    assert refused.returncode != 0, said
    assert "  author: t@example.com\n" in said and "  committer: t@example.com\n" in said
    assert "  local\tfile:.git/config\tuser.email t@example.com\n" in said
    assert "no configuration key sets an email" not in said
    log = subprocess.run(["git", "-C", str(repo), "log", "--oneline"], capture_output=True, text=True, env=env)
    assert log.stdout == "", "no commit was made"

    _config(repo, env, "user.email", A_REAL_ADDRESS)
    _config(repo, env, "user.name", "Someone")
    made = _commit(repo, env)
    assert made.returncode == 0, made.stdout + made.stderr


def test_git_refuses_a_fixture_author_given_on_the_command_line_and_lists_the_key_that_did_not_set_it(
    tmp_path: Path,
) -> None:
    repo, env = _scratch_repo_with_the_hook(tmp_path)
    _config(repo, env, "user.email", A_REAL_ADDRESS)
    _config(repo, env, "user.name", "Someone")
    refused = _commit(repo, env, "--author", "t <t@example.com>")
    said = refused.stdout + refused.stderr
    assert refused.returncode != 0, said
    assert "  author: t@example.com\n" in said
    assert f"  local\tfile:.git/config\tuser.email {A_REAL_ADDRESS}\n" in said
    assert "committer:" not in said
    assert "`--reset-author`" in said, "an amended or picked fixture commit is refused until its author is reset"


def test_git_refuses_the_pair_though_the_name_holds_a_carriage_return(tmp_path: Path) -> None:
    """Read as text, a carriage return inside the name would break git's line in two, and the address with it."""
    repo, env = _scratch_repo_with_the_hook(tmp_path)
    _config(repo, env, "user.email", "t@example.com")
    _config(repo, env, "user.name", "a\rb")
    refused = _commit(repo, env)
    said = refused.stdout + refused.stderr
    assert refused.returncode != 0, said
    assert "  author: t@example.com\n" in said and "  committer: t@example.com\n" in said


def test_git_lists_every_key_that_sets_an_email_with_the_scope_and_file_git_reports(tmp_path: Path) -> None:
    """A key of the user's own file and three of the repository's: each line carries its own scope and file, so the
    listing is git's and nothing the hook made up."""
    repo, env = _scratch_repo_with_the_hook(tmp_path)
    own = tmp_path / "own-gitconfig"
    own.write_text("[user]\n\tname = Someone\n\temail = someone@example.org\n", encoding="utf-8")
    env = {**env, "GIT_CONFIG_GLOBAL": str(own)}
    _config(repo, env, "user.email", A_REAL_ADDRESS)
    _config(repo, env, "author.email", "t@example.com")
    _config(repo, env, "committer.email", "t@example.net")
    refused = _commit(repo, env)
    said = refused.stdout + refused.stderr
    assert refused.returncode != 0, said
    assert "  author: t@example.com\n" in said and "  committer: t@example.net\n" in said
    assert f"  global\tfile:{own}\tuser.email someone@example.org\n" in said
    assert f"  local\tfile:.git/config\tuser.email {A_REAL_ADDRESS}\n" in said
    assert "  local\tfile:.git/config\tauthor.email t@example.com\n" in said
    assert "  local\tfile:.git/config\tcommitter.email t@example.net\n" in said
    assert "no configuration key sets an email" not in said


def test_git_lists_the_repositorys_key_though_git_config_is_pointed_at_another_file(tmp_path: Path) -> None:
    """``GIT_CONFIG`` names the one file ``git config`` reads, and a commit does not read it. The listing is of what
    the commit read."""
    repo, env = _scratch_repo_with_the_hook(tmp_path)
    _config(repo, env, "user.email", "t@example.com")
    _config(repo, env, "user.name", "t")
    elsewhere = tmp_path / "elsewhere-gitconfig"
    elsewhere.write_text("", encoding="utf-8")
    refused = _commit(repo, {**env, "GIT_CONFIG": str(elsewhere)})
    said = refused.stdout + refused.stderr
    assert refused.returncode != 0, said
    assert "  local\tfile:.git/config\tuser.email t@example.com\n" in said
    assert "no configuration key sets an email" not in said


def test_git_refuses_the_empty_address_a_value_of_marks_leaves(tmp_path: Path) -> None:
    """``<>`` is a value; git strips the marks and writes an empty address, which is no person's."""
    repo, env = _scratch_repo_with_the_hook(tmp_path)
    _config(repo, env, "user.email", "<>")
    _config(repo, env, "user.name", "t")
    refused = _commit(repo, env)
    said = refused.stdout + refused.stderr
    assert refused.returncode != 0, said
    assert "  author: (empty)\n" in said
    assert "  local\tfile:.git/config\tuser.email <>\n" in said


def test_a_value_holding_a_line_tabulation_is_listed_as_one_line(hook, monkeypatch) -> None:
    monkeypatch.setattr(hook, "_git_line", lambda *args, env=None: "local\tfile:.git/config\tuser.email a\x0bb@example.com")
    assert hook._email_keys() == ["local\tfile:.git/config\tuser.email a\x0bb@example.com"]


def test_git_says_no_key_sets_an_email_when_none_does(tmp_path: Path) -> None:
    repo, env = _scratch_repo_with_the_hook(tmp_path)
    identity = {
        "GIT_AUTHOR_NAME": "t",
        "GIT_AUTHOR_EMAIL": "t@example.com",
        "GIT_COMMITTER_NAME": "Someone",
        "GIT_COMMITTER_EMAIL": A_REAL_ADDRESS,
    }
    refused = _commit(repo, {**env, **identity})
    said = refused.stdout + refused.stderr
    assert refused.returncode != 0, said
    assert "  author: t@example.com\n" in said and "committer:" not in said
    assert "no configuration key sets an email" in said


def test_git_refuses_an_address_with_no_domain(tmp_path: Path) -> None:
    repo, env = _scratch_repo_with_the_hook(tmp_path)
    _config(repo, env, "user.email", "t")
    _config(repo, env, "user.name", "t")
    refused = _commit(repo, env)
    said = refused.stdout + refused.stderr
    assert refused.returncode != 0, said
    assert "  author: t\n" in said
    assert "  local\tfile:.git/config\tuser.email t\n" in said


def _stand_in_the_scratch_repo(monkeypatch: pytest.MonkeyPatch, repo: Path, env: dict[str, str]) -> None:
    """Make this process's own git calls the scratch repository's: its directory, and the scratch environment."""
    for name in [k for k in os.environ if k.startswith("GIT_") or k == "EMAIL"]:
        monkeypatch.delenv(name)
    for name in ("HOME", "GIT_CONFIG_GLOBAL", "GIT_CONFIG_NOSYSTEM"):
        monkeypatch.setenv(name, env[name])
    monkeypatch.chdir(repo)


def test_an_identity_git_cannot_resolve_reaches_the_hook_as_none_and_passes(tmp_path: Path, monkeypatch) -> None:
    """Git refuses that commit itself. The script as shipped, in a repository that gives git no identity and
    forbids guessing one, reads no role and refuses nothing."""
    repo, env = _scratch_repo_with_the_hook(tmp_path)
    _config(repo, env, "user.useConfigOnly", "true")
    _stand_in_the_scratch_repo(monkeypatch, repo, env)
    shipped = _load("commit_msg_hook_as_shipped_no_identity")
    assert shipped._commit_identities() == []
    monkeypatch.setattr(shipped, "_staged_paths", lambda: [])
    msg_file = tmp_path / "COMMIT_EDITMSG"
    msg_file.write_text("Fix the widget\n", encoding="utf-8")
    assert shipped.main([str(msg_file)]) == 0


def test_a_name_in_another_encoding_does_not_stop_the_hook_reading_the_address(tmp_path: Path, monkeypatch) -> None:
    """A name git holds as Latin-1 bytes is not UTF-8. The hook judges the address, and reads it all the same."""
    repo, env = _scratch_repo_with_the_hook(tmp_path)
    _stand_in_the_scratch_repo(monkeypatch, repo, env)
    for role in ("AUTHOR", "COMMITTER"):
        monkeypatch.setenv(f"GIT_{role}_NAME", "J\udcf6rg")  # the one byte 0xF6
        monkeypatch.setenv(f"GIT_{role}_EMAIL", "t@example.com")
    shipped = _load("commit_msg_hook_as_shipped_latin1")
    assert shipped._commit_identities() == [("author", "t@example.com"), ("committer", "t@example.com")]


# A net, not a proof. The scan reads each line where a tracked test names one of the identity keys below, and the two
# lines under it, for anything shaped like an address. An address handed to git any other way is not read: through a
# constant defined away from every such line, built at run time, through a helper's own keyword, more than two lines
# under its key, or in a form not listed here.
_IDENTITY_KEY = re.compile(
    r"""user\.email|author\.email|committer\.email|GIT_AUTHOR_EMAIL|GIT_COMMITTER_EMAIL|--author\b|["']EMAIL["']"""
    r"""|\[user\]|\b(?:author|committer) [^<>\n]{0,60}<"""
)
_ADDRESS = re.compile(r"[A-Za-z0-9._+\-\[\]]+@[A-Za-z0-9_\-]+(?:\.[A-Za-z0-9_\-]+)*")
_LINES_UNDER_A_KEY = 2


def _addresses_by_identity_keys(text: str) -> list[tuple[int, str]]:
    """``(line number, address)`` for each address on a line that names an identity key or on the two lines under."""
    lines = text.splitlines()
    found: set[tuple[int, str]] = set()
    for at, line in enumerate(lines):
        if _IDENTITY_KEY.search(line):
            for number in range(at, min(at + _LINES_UNDER_A_KEY + 1, len(lines))):
                found.update((number + 1, address) for address in _ADDRESS.findall(lines[number]))
    return sorted(found)


@pytest.mark.parametrize(
    "source",
    [
        'run("git", "config", "user.email", "bot@example.com")',
        'run("git", "-c", "user.email=bot@example.com", "commit")',
        'env = {"GIT_AUTHOR_EMAIL": "bot@example.com"}',
        'run(cmd, GIT_AUTHOR_EMAIL="bot@example.com")',
        'env["GIT_COMMITTER_EMAIL"] = "bot@example.com"',
        'run("git", "commit", "--author", "Bot <bot@example.com>")',
        'run(\n    "git", "config", "user.email",\n    "bot@example.com",\n)',
        'sh("git config user.email bot@example.com")',
        'env = {"EMAIL": "bot@example.com"}',
        "git config author.email bot@example.com",
        'config.write_text("[user]\\n\tname = Bot\\n\temail = bot@example.com\\n")',
        "[user]\n    name = Bot\n    email = bot@example.com\n",
        'stream = "committer Bot <bot@example.com> 0 +0000\\n"',
    ],
)
def test_the_scan_reads_these_ways_of_handing_git_an_address(source: str) -> None:
    assert [address for _, address in _addresses_by_identity_keys(source)] == ["bot@example.com"]


def test_the_scan_reads_an_address_whole_when_a_label_holds_an_underscore() -> None:
    assert _addresses_by_identity_keys('"user.email", "bot@ci_runner.example.com"') == [(1, "bot@ci_runner.example.com")]


def test_the_scan_reads_no_address_away_from_an_identity_key() -> None:
    source = 'PACKAGE = "requests@2.31.0"\nREMOTE = "git@github.com:o/r.git"\n\n\nrun("git", "config", "user.name", "t")\n'
    assert _addresses_by_identity_keys(source) == []


def _is_a_test_file(rel: str) -> bool:
    parts = rel.split("/")
    in_tests = "tests" in parts[:-1] or "pyforge-testing-kit" in parts
    named = parts[-1].startswith("test_") or parts[-1] == "conftest.py"
    return rel.endswith((".py", ".sh")) and not rel.startswith(("archive/", "recipes/")) and (in_tests or named)


@pytest.mark.parametrize(
    ("rel", "is_one"),
    [
        ("tests/scripts/test_commit_msg_hook.py", True),
        ("src/shared/packages/pyforge-steward/tests/machine_baseline_testkit.py", True),
        ("src/platform/tests/test_warden_fleet_run.py", True),
        ("src/shared/packages/pyforge-testing-kit/src/pyforge/testing_kit/cfe_surface.py", True),
        ("scripts/tests/fixtures/make_repo.sh", True),
        ("evals/review-catches-planted-defect/test_driver.py", True),
        ("scripts/commit_msg_hook.py", False),
        ("archive/tests/test_old.py", False),
        ("recipes/a-package/tests/test_import.py", False),
        ("tests/scripts/fixture.json", False),
    ],
)
def test_the_scan_takes_test_files_and_leaves_the_rest(rel: str, is_one: bool) -> None:
    assert _is_a_test_file(rel) is is_one


def test_no_address_the_scan_reads_in_the_tracked_tests_is_one_the_hook_passes(hook) -> None:
    """The hook is worth what it recognises. A test that hands git an address the hook would pass is the next pair
    to sit in a clone's config unseen: write the fixture an address in a reserved domain (``@example.com``,
    ``.invalid``, ``.test``), which this scan and the hook both read as a fixture's. A real-looking address a test
    needs goes through a constant defined away from the identity key, as ``A_REAL_ADDRESS`` is here."""
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    listed = subprocess.run(
        ["git", "-C", str(REPO_ROOT), "ls-files", "-z"], capture_output=True, text=True, check=True, env=env
    ).stdout.split("\0")
    written: dict[str, list[str]] = {}
    for rel in filter(_is_a_test_file, listed):
        path = REPO_ROOT / rel
        if not path.is_file():
            continue  # listed and deleted in the working tree
        for number, address in _addresses_by_identity_keys(path.read_text(encoding="utf-8", errors="replace")):
            written.setdefault(address, []).append(f"{rel}:{number}")
    # The scan reached the three places most of the tree's tests live, or it means little.
    reached = {site.split("/", 1)[0] for sites in written.values() for site in sites}
    assert {"tests", "src", ".agents"} <= reached, f"the scan read tests under {sorted(reached)} only"
    assert len(written) >= 10, f"the scan found too few addresses to mean anything: {sorted(written)}"
    passed = {address: sites[:3] for address, sites in written.items() if not hook.is_fixture_email(address)}
    assert not passed, f"the commit-msg hook would pass these fixture addresses: {passed}"
