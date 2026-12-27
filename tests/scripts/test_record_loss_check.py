"""The record-loss check: a pull request must not take a dated record out of the tree."""

from __future__ import annotations

import importlib.util
import subprocess
import sys
import tomllib
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[2] / "scripts" / "record_loss_check.py"
MEMLOG = "_bmad-output/program-pyforge/tickets/initiative-x/.memlog.md"
LEDGER = "_bmad-output/program-pyforge/tickets/initiative-x/deferred-work-ledger.md"
DREAM = "docs/dreams/pyforge-x.md"
PLAN = "_bmad-output/program-pyforge/tickets/initiative-x/tickets/epic-a/tickets/story-s-plan.md"

BASE = {
    MEMLOG: "---\ntopic: x\n---\n\n- (decision) one\n- (event) two\n",
    LEDGER: "### DW-1: a\n- status: open\n\n### DW-2: b\n- status: resolved\n",
    DREAM: "# D\n\n## First\n\ntext\n\n## Second\n\ntext\n",
    PLAN: "---\nstatus: done\n---\n\n## Result\n\nchecks passed\n",
}


def git(root: Path, *args: str) -> None:
    subprocess.run(["git", "-C", str(root), *args], check=True, capture_output=True)


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    git(tmp_path, "init", "-q")
    git(tmp_path, "config", "user.email", "t@example.invalid")
    git(tmp_path, "config", "user.name", "t")
    for rel, text in BASE.items():
        (tmp_path / rel).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / rel).write_text(text, encoding="utf-8")
    git(tmp_path, "add", "-A")
    git(tmp_path, "commit", "-qm", "base")
    git(tmp_path, "branch", "-f", "base")
    return tmp_path


def run(root: Path, *extra: str) -> tuple[int, str]:
    proc = subprocess.run(
        [sys.executable, str(SCRIPT), "--root", str(root), "--base", "base", *extra],
        capture_output=True,
        text=True,
        check=False,
    )
    return proc.returncode, proc.stdout


def edit(root: Path, rel: str, old: str, new: str) -> None:
    path = root / rel
    path.write_text(
        path.read_text(encoding="utf-8").replace(old, new), encoding="utf-8"
    )


def test_appending_is_clean(repo: Path) -> None:
    (repo / MEMLOG).write_text(BASE[MEMLOG] + "- (decision) three\n", encoding="utf-8")
    assert run(repo)[0] == 0
    assert run(repo, "--strict")[0] == 0


@pytest.mark.parametrize(
    ("rel", "old", "new", "needle"),
    [
        (MEMLOG, "- (event) two\n", "", "memlog entry"),
        (LEDGER, "### DW-2: b\n- status: resolved\n", "", "DW-2"),
        (DREAM, "## Second\n\ntext\n", "", "Second"),
    ],
)
def test_a_record_that_leaves_is_named(
    repo: Path, rel: str, old: str, new: str, needle: str
) -> None:
    edit(repo, rel, old, new)
    code, out = run(repo)
    assert code == 1
    assert needle in out


def test_a_deleted_record_file_fails(repo: Path) -> None:
    (repo / PLAN).unlink()
    code, out = run(repo)
    assert code == 1
    assert "story-s-plan.md" in out


def test_a_reworded_record_line_passes_normal_mode_and_fails_strict(repo: Path) -> None:
    edit(repo, PLAN, "checks passed", "checks were green")
    assert run(repo)[0] == 0
    code, out = run(repo, "--strict")
    assert code == 1
    assert "story-s-plan.md" in out


def test_a_moved_record_keeps_its_content(repo: Path) -> None:
    git(repo, "mv", DREAM, "docs/dreams/pyforge-y.md")
    assert run(repo, "--strict")[0] == 0


def test_an_unresolvable_base_cannot_be_judged(repo: Path) -> None:
    proc = subprocess.run(
        [sys.executable, str(SCRIPT), "--root", str(repo), "--base", "no-such-ref"],
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 2


def test_the_dream_index_is_not_a_record(repo: Path) -> None:
    """docs/dreams/README.md lists the Dreams and follows their file names: its lines change with them."""
    (repo / "docs/dreams/README.md").write_text("| [`a.md`](a.md) | x |\n", encoding="utf-8")
    git(repo, "add", "-A")
    git(repo, "commit", "-qm", "index")
    git(repo, "branch", "-f", "base")
    (repo / "docs/dreams/README.md").write_text("| [`b.md`](b.md) | x |\n", encoding="utf-8")
    assert run(repo, "--strict")[0] == 0


def test_a_link_in_a_record_may_follow_its_renamed_target(repo: Path) -> None:
    """A Dream file that the operator renames takes the wiki links to it along; nothing else in the line may change."""
    (repo / "docs/dreams/old-name.md").write_text("# O\n", encoding="utf-8")
    edit(repo, DREAM, "text\n\n## Second", "see [[old-name]] here\n\n## Second")
    git(repo, "add", "-A")
    git(repo, "commit", "-qm", "link")
    git(repo, "branch", "-f", "base")
    git(repo, "mv", "docs/dreams/old-name.md", "docs/dreams/new-name.md")
    edit(repo, DREAM, "[[old-name]]", "[[new-name]]")
    assert run(repo, "--strict")[0] == 0
    edit(repo, DREAM, "here", "there")
    assert run(repo, "--strict")[0] == 1


NAMES = Path(__file__).resolve().parents[2] / "docs" / "governance" / "canonical-names.toml"
#: A Story plan or result is a record here only once its Story is finished.
JUDGED_APART = {"*-plan.md", "*-result.md"}


def test_every_record_the_name_check_lists_is_a_record_here() -> None:
    """A file whose old names the name check lets stand is one whose lines this check must hold still."""
    spec = importlib.util.spec_from_file_location("record_loss_check", SCRIPT)
    check = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(check)
    globs = tomllib.loads(NAMES.read_text(encoding="utf-8"))["check"]["records"]
    unheld = [g for g in globs if g not in JUDGED_APART and not check.is_record(g.replace("*", "x"), "")]

    assert unheld == []
