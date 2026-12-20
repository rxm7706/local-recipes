"""steward Story 169.1 (STEWRD-CAP-208): the pre-commit hook fixes ruff's fixable lint in the staged files.

``scripts/precommit_ruff_fix.py`` runs ``ruff check --fix``, ``ruff format`` and ``ruff check`` on each staged Python
file that ``lint-types`` lints, from the folder and with the configuration ``scripts/lint_types.py`` gives its owner.
Under the operator's ruling (fe) of 2026-12-20 it fixes the files in the working tree and stages NOTHING: a file it
changed is named and the commit stops ("files were modified: add them and commit again"), the way pre-commit's own
fixers do, so an unstaged edit can never be lost. Lint ruff cannot fix stops the commit too, naming file and line.

Every case runs the real script on a fixture checkout under ``tmp_path`` with a stand-in ruff (``FAKE_RUFF``) that
records each call and edits by marker: ``check --fix`` drops a line ending ``# fixable``, ``format`` writes ``x=1`` as
``x = 1``, and ``check`` reports a line holding ``UNFIXABLE`` (``F821``) or ``SYNTAX`` (``invalid-syntax``), as
ruff's JSON output does. So no case needs ruff, and none starts pixi. The cases that drive the real ``pre-commit``
(its stash of unstaged changes is what the ruling is about) need that binary, which ``pyforge-guild`` carries and
``pyforge-steward`` does not: they skip, saying so, where it is not found.
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

# The cases run this repository's scripts/precommit_ruff_fix.py and read .pre-commit-config.yaml: outside the package.
pytestmark = pytest.mark.live_tree

REPO = Path(__file__).resolve().parents[6]
HOOK = REPO / "scripts" / "precommit_ruff_fix.py"
CONFIG_CHECK = REPO / "scripts" / "precommit_config_check.py"

PKG = "src/shared/packages/pyforge-a"
PKG_FILE = f"{PKG}/src/pyforge/a/mod.py"
PKG_TEST = f"{PKG}/tests/test_mod.py"
DJANGO_FILE = "src/shared/packages/django-a/src/django_a/views.py"
PLATFORM_FILE = "src/platform/config/app.py"
BMAD_FILE = "_bmad/scripts/estate_tool.py"
MARSHAL_CONFIG = "src/shared/packages/pyforge-marshal/pyproject.toml"

FAKE_RUFF = r"""#!{python}
import json, os, re, sys
argv = sys.argv[1:]
with open(os.environ["FAKE_RUFF_LOG"], "a", encoding="utf-8") as log:
    log.write(json.dumps({{"cwd": os.getcwd(), "argv": argv}}) + "\n")
verb = argv[0]
files = argv[argv.index("--") + 1:] if "--" in argv else []
if verb == "check" and "--fix" in argv:
    for name in files:
        text = open(name, encoding="utf-8").read()
        open(name, "w", encoding="utf-8").write("".join(l for l in text.splitlines(True) if not l.rstrip().endswith("# fixable")))
    sys.exit(0)
if verb == "format":
    code = 0
    for name in files:
        text = open(name, encoding="utf-8").read()
        if "SYNTAX" in text:
            print("error: Failed to parse " + name, file=sys.stderr)
            code = 2
            continue
        open(name, "w", encoding="utf-8").write(text.replace("x=1", "x = 1"))
    sys.exit(code)
if verb == "check":
    if os.environ.get("FAKE_RUFF_CRASH"):
        print("ruff failed: a planted crash", file=sys.stderr)
        sys.exit(2)
    found = []
    for name in files:
        for row, line in enumerate(open(name, encoding="utf-8").read().splitlines(), 1):
            for marker, code, message in (("UNFIXABLE", "F821", "Undefined name `UNFIXABLE`"), ("SYNTAX", "invalid-syntax", "Expected an expression")):
                if marker in line:
                    found.append({{"code": code, "message": message, "filename": os.path.abspath(name), "location": {{"row": row, "column": line.index(marker) + 1}}}})
    print(json.dumps(found))
    sys.exit(1 if found else 0)
sys.exit(2)
"""


def _write(root: Path, rel: str, text: str) -> Path:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def _git(root: Path, *args: str) -> str:
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env.update(
        GIT_AUTHOR_NAME="t",
        GIT_AUTHOR_EMAIL="t@example.com",
        GIT_COMMITTER_NAME="t",
        GIT_COMMITTER_EMAIL="t@example.com",
    )
    result = subprocess.run(
        ["git", "-c", "commit.gpgsign=false", "-c", "core.hooksPath=/dev/null", *args],
        cwd=root,
        env=env,
        capture_output=True,
        text=True,
        check=True,
    )
    return result.stdout


def _checkout(tmp_path: Path, name: str = "repo") -> Path:
    """A git checkout with each owner ``lint-types`` knows, every one carrying its own ``[tool.ruff]``."""
    root = tmp_path / name
    ruff_table = "[project]\nname = 'x'\n[tool.ruff]\nline-length = 120\n"
    _write(root, f"{PKG}/pyproject.toml", ruff_table)
    _write(root, "src/shared/packages/django-a/pyproject.toml", ruff_table)
    _write(root, MARSHAL_CONFIG, ruff_table)
    _write(root, "src/platform/pyproject.toml", "[tool.ruff]\nline-length = 88\n")
    _write(root, "docs/governance/bmad-estate-scripts.toml", f'[[script]]\npath = "{BMAD_FILE}"\nowner = "marshal"\n')
    _write(root, ".agents/skills/bmad/SKILL.md", "---\nname: bmad\n---\n")
    _write(root, ".agents/skills/bmad/scripts/setup.py", 'SHARED_SCRIPTS = frozenset({"setup_owned.py"})\n')
    _write(root, BMAD_FILE, "x = 1\n")
    _write(root, "README.md", "fixture\n")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "fixture")
    return root


def _fake_ruff(where: Path) -> Path:
    path = where / "ruff"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(FAKE_RUFF.format(python=sys.executable), encoding="utf-8")
    path.chmod(0o755)
    return path


def _run(
    root: Path,
    *files: str,
    ruff: Path | None,
    log: Path,
    extra_env: dict[str, str] | None = None,
) -> subprocess.CompletedProcess[str]:
    argv = [sys.executable, str(HOOK), "--root", str(root)]
    if ruff is not None:
        argv += ["--ruff", str(ruff)]
    git_dir = str(Path(shutil.which("git") or "/usr/bin/git").parent)
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env.update(PATH=git_dir, FAKE_RUFF_LOG=str(log), **(extra_env or {}))
    return subprocess.run([*argv, *files], cwd=root, env=env, capture_output=True, text=True, check=False)


def _calls(log: Path) -> list[dict]:
    if not log.is_file():
        return []
    return [json.loads(line) for line in log.read_text(encoding="utf-8").splitlines()]


def _staged(root: Path, rel: str) -> str:
    return _git(root, "show", f":{rel}")


def _stage(root: Path, rel: str, text: str) -> None:
    _write(root, rel, text)
    _git(root, "add", rel)


def _index_tree(root: Path) -> str:
    """The tree the index would commit: equal before and after a run that staged nothing."""
    return _git(root, "write-tree").strip()


def _dirty(root: Path) -> list[str]:
    return _git(root, "diff", "--name-only").splitlines()


def test_fixable_lint_is_fixed_in_the_working_tree_and_nothing_is_staged(tmp_path: Path) -> None:
    root = _checkout(tmp_path)
    log = tmp_path / "ruff.log"
    _stage(root, PKG_FILE, "import os  # fixable\nx=1\n")
    tree = _index_tree(root)
    result = _run(root, PKG_FILE, ruff=_fake_ruff(tmp_path / "bin"), log=log)
    assert result.returncode == 1, result.stdout + result.stderr
    assert (root / PKG_FILE).read_text(encoding="utf-8") == "x = 1\n"
    assert _staged(root, PKG_FILE) == "import os  # fixable\nx=1\n"
    assert _index_tree(root) == tree
    assert f"fixed {PKG_FILE}" in result.stdout
    assert "files were modified" in result.stdout and "add them and commit again" in result.stdout


def test_every_file_it_changed_is_named(tmp_path: Path) -> None:
    root = _checkout(tmp_path)
    for rel in (PKG_FILE, PKG_TEST, PLATFORM_FILE):
        _stage(root, rel, "x=1\n")
    result = _run(root, PKG_FILE, PKG_TEST, PLATFORM_FILE, ruff=_fake_ruff(tmp_path / "bin"), log=tmp_path / "ruff.log")
    assert result.returncode == 1, result.stdout + result.stderr
    for rel in (PKG_FILE, PKG_TEST, PLATFORM_FILE):
        assert f"fixed {rel}" in result.stdout
    assert "3 file(s)" in result.stdout


def test_a_modified_but_unstaged_file_stays_unstaged_and_a_file_not_named_stays_untouched(tmp_path: Path) -> None:
    root = _checkout(tmp_path)
    other, third = f"{PKG}/src/pyforge/a/other.py", f"{PKG}/src/pyforge/a/third.py"
    for rel in (other, third):
        _stage(root, rel, "y = 2\n")
    _git(root, "commit", "-q", "-m", "two more files")
    _stage(root, PKG_FILE, "import os  # fixable\nx = 1\n")
    _write(root, other, "import sys  # fixable\ny = 3\n")  # modified, never staged
    _write(root, third, "import re  # fixable\ny = 2\n")  # modified, never staged, and not named below
    tree = _index_tree(root)
    result = _run(root, PKG_FILE, other, ruff=_fake_ruff(tmp_path / "bin"), log=tmp_path / "ruff.log")
    assert result.returncode == 1, result.stdout + result.stderr
    assert _index_tree(root) == tree
    assert _staged(root, other) == "y = 2\n"  # the index holds what it held
    assert (root / other).read_text(encoding="utf-8") == "y = 3\n"  # it was named: fixed in the working tree only
    assert (root / third).read_text(encoding="utf-8") == "import re  # fixable\ny = 2\n"  # not named: not touched
    assert sorted(_git(root, "diff", "--cached", "--name-only").split()) == [PKG_FILE]
    assert set(_dirty(root)) == {PKG_FILE, other, third}  # all three still differ from the index: nothing was added


def test_unfixable_lint_refuses_the_commit_naming_file_and_line(tmp_path: Path) -> None:
    root = _checkout(tmp_path)
    log = tmp_path / "ruff.log"
    _stage(root, PKG_TEST, "import os  # fixable\n\nprint(UNFIXABLE)\n")
    result = _run(root, PKG_TEST, ruff=_fake_ruff(tmp_path / "bin"), log=log)
    assert result.returncode == 1, result.stdout + result.stderr
    # The line is the one the fixes left: the fixable import is gone, so the finding moved up.
    assert f"{PKG_TEST}:2:7: F821 Undefined name `UNFIXABLE`" in result.stdout
    assert "ruff cannot fix" in result.stdout


def test_a_syntax_error_is_a_finding_not_a_crash(tmp_path: Path) -> None:
    root = _checkout(tmp_path)
    _stage(root, PKG_FILE, "def f(:\n    SYNTAX\n")
    result = _run(root, PKG_FILE, ruff=_fake_ruff(tmp_path / "bin"), log=tmp_path / "ruff.log")
    assert result.returncode == 1, result.stdout + result.stderr
    assert f"{PKG_FILE}:2:5: invalid-syntax" in result.stdout


def test_each_owner_runs_from_its_folder_with_its_config_and_force_exclude(tmp_path: Path) -> None:
    root = _checkout(tmp_path)
    log = tmp_path / "ruff.log"
    for rel in (PKG_FILE, DJANGO_FILE, PLATFORM_FILE, BMAD_FILE):
        _stage(root, rel, "x = 1\n")
    result = _run(root, PKG_FILE, DJANGO_FILE, PLATFORM_FILE, BMAD_FILE, ruff=_fake_ruff(tmp_path / "bin"), log=log)
    assert result.returncode == 0, result.stdout + result.stderr
    calls = _calls(log)
    assert all("--force-exclude" in call["argv"] for call in calls)
    by_cwd: dict[str, set[str]] = {}
    for call in calls:
        files = call["argv"][call["argv"].index("--") + 1 :]
        by_cwd.setdefault(call["cwd"], set()).update(files)
        config = call["argv"][call["argv"].index("--config") + 1] if "--config" in call["argv"] else None
        if call["cwd"] == str(root):
            assert config == str(root / MARSHAL_CONFIG)
        else:
            assert config is None
    assert by_cwd == {
        str(root / PKG): {"src/pyforge/a/mod.py"},
        str(root / "src/shared/packages/django-a"): {"src/django_a/views.py"},
        str(root / "src/platform"): {"config/app.py"},
        str(root): {BMAD_FILE},
    }
    # Three passes per owner: fix, format, then the check whose findings refuse the commit.
    assert len(calls) == 12


@pytest.mark.parametrize(
    "rel",
    ["scripts/tool.py", "tests/scripts/test_tool.py", f"{PKG}/noxfile.py", "_bmad/scripts/setup_owned.py"],
)
def test_a_file_lint_types_does_not_lint_is_left_as_staged(tmp_path: Path, rel: str) -> None:
    root = _checkout(tmp_path)
    log = tmp_path / "ruff.log"
    _stage(root, rel, "x=1  # fixable\n")
    result = _run(root, rel, ruff=_fake_ruff(tmp_path / "bin"), log=log)
    assert result.returncode == 0, result.stdout + result.stderr
    assert _staged(root, rel) == "x=1  # fixable\n"
    assert _calls(log) == []


def test_clean_staged_files_exit_zero_and_leave_everything_as_it_was(tmp_path: Path) -> None:
    root = _checkout(tmp_path)
    _stage(root, PKG_FILE, "x = 1\n")
    tree = _index_tree(root)
    result = _run(root, PKG_FILE, ruff=_fake_ruff(tmp_path / "bin"), log=tmp_path / "ruff.log")
    assert result.returncode == 0, result.stdout + result.stderr
    assert _index_tree(root) == tree
    assert "files were modified" not in result.stdout


def test_a_ruff_error_is_could_not_run(tmp_path: Path) -> None:
    root = _checkout(tmp_path)
    _stage(root, PKG_FILE, "x = 1\n")
    result = _run(
        root, PKG_FILE, ruff=_fake_ruff(tmp_path / "bin"), log=tmp_path / "ruff.log", extra_env={"FAKE_RUFF_CRASH": "1"}
    )
    assert result.returncode == 2, result.stdout + result.stderr
    assert "planted crash" in result.stdout


def test_ruff_comes_from_the_primary_checkout_s_guild_env_in_a_worktree(tmp_path: Path) -> None:
    """A worktree has no environments of its own; the hook finds the primary checkout's, never pixi."""
    primary = _checkout(tmp_path, "primary")
    _fake_ruff(primary / ".pixi" / "envs" / "pyforge-guild" / "bin")
    worktree = tmp_path / "wt"
    _git(primary, "worktree", "add", "-q", "-b", "side", str(worktree))
    log = tmp_path / "ruff.log"
    _stage(worktree, PKG_FILE, "x=1\n")
    result = _run(worktree, PKG_FILE, ruff=None, log=log)
    assert result.returncode == 1, result.stdout + result.stderr  # it fixed the file, which stops the commit
    assert (worktree / PKG_FILE).read_text(encoding="utf-8") == "x = 1\n"
    assert {call["cwd"] for call in _calls(log)} == {str(worktree / PKG)}


def test_the_checkout_s_own_guild_env_comes_first(tmp_path: Path) -> None:
    root = _checkout(tmp_path)
    own = _fake_ruff(root / ".pixi" / "envs" / "pyforge-guild" / "bin")
    _stage(root, PKG_FILE, "x=1\n")
    result = _run(root, PKG_FILE, ruff=None, log=tmp_path / "ruff.log")
    assert result.returncode == 1, result.stdout + result.stderr  # it fixed the file, which stops the commit
    assert own.is_file() and (root / PKG_FILE).read_text(encoding="utf-8") == "x = 1\n"


def test_no_ruff_anywhere_is_could_not_run_naming_the_install(tmp_path: Path) -> None:
    root = _checkout(tmp_path)
    _stage(root, PKG_FILE, "x=1\n")
    result = _run(root, PKG_FILE, ruff=None, log=tmp_path / "ruff.log")
    assert result.returncode == 2, result.stdout + result.stderr
    assert "pixi install -e pyforge-guild" in result.stdout
    assert _staged(root, PKG_FILE) == "x=1\n"


# ---- the real pre-commit: its stash of unstaged changes is what operator ruling (fe) is about -------------------------

PRE_COMMIT_SKIP = (
    "pre-commit is not installed here (pyforge-guild carries it, pyforge-steward does not): "
    "run `pixi run --frozen -e pyforge-guild python -m pytest` on this file to run the cases that drive it"
)


def _pre_commit_binary() -> str | None:
    """The real ``pre-commit``: on ``PATH``, else the primary checkout's ``pyforge-guild`` environment's."""
    found = shutil.which("pre-commit")
    if found:
        return found
    common = subprocess.run(
        ["git", "rev-parse", "--path-format=absolute", "--git-common-dir"],
        cwd=REPO,
        capture_output=True,
        text=True,
        check=False,
    )
    if common.returncode == 0 and common.stdout.strip():
        candidate = Path(common.stdout.strip()).parent / ".pixi" / "envs" / "pyforge-guild" / "bin" / "pre-commit"
        if candidate.is_file() and os.access(candidate, os.X_OK):
            return str(candidate)
    return None


HOOK_CONFIG = """\
repos:
  - repo: local
    hooks:
      - id: ruff-fix-staged
        name: ruff-fix-staged
        entry: scripts/precommit_ruff_fix.py
        language: script
        stages: [pre-commit]
        files: '\\.pyi?$'
        pass_filenames: true
        require_serial: true
"""


class _Pc:
    """A fixture checkout carrying the real hook script, a stand-in ruff and ``.pre-commit-config.yaml``, driven by the
    real ``pre-commit`` (own ``PRE_COMMIT_HOME``, no global git configuration)."""

    def __init__(self, tmp_path: Path, binary: str) -> None:
        self.binary = binary
        self.root = _checkout(tmp_path)
        _fake_ruff(self.root / ".pixi" / "envs" / "pyforge-guild" / "bin")
        for name in ("precommit_ruff_fix.py", "lint_types.py"):
            target = self.root / "scripts" / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(REPO / "scripts" / name, target)
        _write(self.root, ".pre-commit-config.yaml", HOOK_CONFIG)
        _write(self.root, ".gitignore", ".pixi/\n")
        git_dir = str(Path(shutil.which("git") or "/usr/bin/git").parent)
        self.env = {k: v for k, v in os.environ.items() if not k.startswith(("GIT_", "PRE_COMMIT"))}
        self.env.update(
            PATH=os.pathsep.join([str(Path(sys.executable).parent), git_dir, "/usr/bin", "/bin"]),
            PRE_COMMIT_HOME=str(tmp_path / "pc-home"),
            FAKE_RUFF_LOG=str(tmp_path / "ruff.log"),
            GIT_CONFIG_GLOBAL="/dev/null",
            GIT_CONFIG_NOSYSTEM="1",
            GIT_AUTHOR_NAME="t",
            GIT_AUTHOR_EMAIL="t@example.com",
            GIT_COMMITTER_NAME="t",
            GIT_COMMITTER_EMAIL="t@example.com",
        )
        _git(self.root, "add", "-A")
        _git(self.root, "commit", "-q", "-m", "the hook and its config")
        self.run("install", "--install-hooks", "-t", "pre-commit")

    def run(self, *args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [self.binary, *args], cwd=self.root, env=self.env, capture_output=True, text=True, check=False
        )

    def commit(self) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            ["git", "commit", "-q", "-m", "work"],
            cwd=self.root,
            env=self.env,
            capture_output=True,
            text=True,
            check=False,
        )

    def head(self) -> str:
        return _git(self.root, "rev-parse", "HEAD").strip()


@pytest.fixture
def pc(tmp_path: Path) -> _Pc:
    binary = _pre_commit_binary()
    if binary is None:
        pytest.skip(PRE_COMMIT_SKIP)
    return _Pc(tmp_path, binary)


FIXABLE_INDEX = "import os  # fixable\n" + "".join(f"a{n} = {n}\n" for n in range(10))


def test_a_commit_with_an_unstaged_hunk_far_from_the_fix_stops_and_keeps_both(pc: _Pc) -> None:
    """Partial staging, the unstaged hunk away from the fixed line: the hook's fix lands in the working tree beside the
    unstaged edit, nothing is staged, and the commit stops; staging the file and committing again commits the fix."""
    before = pc.head()
    _stage(pc.root, PKG_FILE, FIXABLE_INDEX)
    _write(pc.root, PKG_FILE, FIXABLE_INDEX + "unstaged = 1\n")
    result = pc.commit()
    output = result.stdout + result.stderr
    assert result.returncode != 0, output
    assert "An unexpected error" not in output, output
    assert f"fixed {PKG_FILE}" in output and "files were modified" in output
    assert pc.head() == before
    assert _staged(pc.root, PKG_FILE) == FIXABLE_INDEX  # nothing was staged
    worked = (pc.root / PKG_FILE).read_text(encoding="utf-8")
    assert "# fixable" not in worked and worked.endswith("unstaged = 1\n")  # the fix and the unstaged edit both survive
    _git(pc.root, "add", PKG_FILE)
    again = pc.commit()
    assert again.returncode == 0, again.stdout + again.stderr
    assert "# fixable" not in _git(pc.root, "show", f"HEAD:{PKG_FILE}")


def test_a_commit_whose_unstaged_hunk_touches_the_fix_keeps_the_unstaged_edit(pc: _Pc) -> None:
    """Partial staging, the unstaged hunk beside the fixed line: pre-commit cannot restore its stash over the fix, rolls
    the fix back and stops the commit. The unstaged edit is in the working tree afterwards, never only in a patch."""
    before = pc.head()
    staged = "import os  # fixable\nx = 1\n"
    _stage(pc.root, PKG_FILE, staged)
    unstaged = staged + "y = 2  # unstaged\n"
    _write(pc.root, PKG_FILE, unstaged)
    result = pc.commit()
    output = result.stdout + result.stderr
    assert result.returncode != 0, output
    assert "An unexpected error" not in output and "CalledProcessError" not in output, output
    assert pc.head() == before
    assert _staged(pc.root, PKG_FILE) == staged
    assert (pc.root / PKG_FILE).read_text(encoding="utf-8") == unstaged


def test_pre_commit_run_files_never_stages_an_unstaged_edit(pc: _Pc) -> None:
    """``pre-commit run --files`` does not stash, so the working tree holds the unstaged edit while the hook runs: the
    hook fixes the file there and the index stays as it was."""
    other = f"{PKG}/src/pyforge/a/other.py"
    _stage(pc.root, other, "y = 2\n")
    _git(pc.root, "commit", "-q", "-m", "other")
    _stage(pc.root, PKG_FILE, "import os  # fixable\nx = 1\n")
    _write(pc.root, PKG_FILE, "import os  # fixable\nx = 1\nunstaged = 1\n")
    _write(pc.root, other, "import sys  # fixable\ny = 3\n")
    tree = _index_tree(pc.root)
    result = pc.run("run", "--files", PKG_FILE, other)
    output = result.stdout + result.stderr
    assert result.returncode == 1, output
    assert _index_tree(pc.root) == tree, output
    assert _git(pc.root, "diff", "--cached", "--name-only").split() == [PKG_FILE]
    assert (pc.root / PKG_FILE).read_text(encoding="utf-8") == "x = 1\nunstaged = 1\n"
    assert (pc.root / other).read_text(encoding="utf-8") == "y = 3\n"
    assert f"fixed {PKG_FILE}" in output and f"fixed {other}" in output


def test_the_tracked_config_runs_the_hook_on_staged_python_serially() -> None:
    """The hook is a ``language: script`` (never pixi), serial (one ``git add`` at a time), on ``.py`` and ``.pyi``."""
    data = yaml.safe_load((REPO / ".pre-commit-config.yaml").read_text(encoding="utf-8"))
    hooks = {hook["id"]: hook for repo in data["repos"] for hook in repo["hooks"]}
    hook = hooks["ruff-fix-staged"]
    assert hook["entry"] == "scripts/precommit_ruff_fix.py"
    assert hook["language"] == "script"
    assert hook["stages"] == ["pre-commit"]
    assert hook["require_serial"] is True
    assert hook["pass_filenames"] is True
    import re

    pattern = re.compile(hook["files"])
    assert pattern.search("a/b.py") and pattern.search("a/b.pyi") and not pattern.search("a/b.pyc")
    assert os.access(HOOK, os.X_OK)


def test_precommit_config_check_holds_the_hook() -> None:
    result = subprocess.run([sys.executable, str(CONFIG_CHECK)], cwd=REPO, capture_output=True, text=True, check=False)
    assert result.returncode == 0, result.stdout
    assert "4 policy hooks" in result.stdout
