"""The record-loss check: a pull request must not take a dated record out of the tree."""

from __future__ import annotations

import importlib.util
import os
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


# --- what the first review found -----------------------------------------------------------------------------------------


def commit_base(root: Path, files: dict[str, str | bytes]) -> None:
    """``files`` join the base the check compares with."""
    for rel, content in files.items():
        (root / rel).parent.mkdir(parents=True, exist_ok=True)
        (root / rel).write_bytes(content if isinstance(content, bytes) else content.encode())
    git(root, "add", "-A")
    git(root, "commit", "-qm", "more")
    git(root, "branch", "-f", "base")


@pytest.mark.parametrize("extra", [(), ("--strict",)])
def test_a_record_replaced_by_a_link_is_named(repo: Path, extra: tuple[str, ...]) -> None:
    (repo / "other.md").write_text("x\n", encoding="utf-8")
    (repo / PLAN).unlink()
    (repo / PLAN).symlink_to(repo / "other.md")
    code, out = run(repo, *extra)
    assert code == 1 and "story-s-plan.md" in out


@pytest.mark.parametrize("extra", [(), ("--strict",)])
def test_a_record_moved_out_of_the_records_is_named(repo: Path, extra: tuple[str, ...]) -> None:
    git(repo, "mv", MEMLOG, "notes.md")
    code, out = run(repo, *extra)
    assert code == 1 and "no record" in out


def test_an_emptied_record_is_named(repo: Path) -> None:
    retro = "_bmad-output/program-pyforge/tickets/initiative-x/retros/retro-x.md"
    commit_base(repo, {retro: "# R\n\nwhat happened\n"})
    (repo / retro).write_text("\n", encoding="utf-8")
    code, out = run(repo)
    assert code == 1 and "retro-x.md" in out


def test_a_removed_dream_subsection_is_named(repo: Path) -> None:
    commit_base(repo, {DREAM: BASE[DREAM] + "\n### 2026-01-01 addendum\n\nmore\n"})
    edit(repo, DREAM, "\n### 2026-01-01 addendum\n\nmore\n", "")
    code, out = run(repo)
    assert code == 1 and "2026-01-01 addendum" in out


def test_strict_names_each_removed_line_and_no_other(repo: Path) -> None:
    changelog = "src/shared/packages/x/CHANGELOG.md"
    commit_base(repo, {changelog: "l1\n\nl2\n\nl3\nl4\n"})
    (repo / changelog).write_text("l1\nl2\n\nl3 changed\n", encoding="utf-8")
    code, out = run(repo, "--strict")
    named = [line for line in out.splitlines() if changelog in line]
    assert code == 1 and len(named) == 3, out
    assert not any(line.endswith((": l1", ": l2")) for line in named), out
    assert any(line.endswith(": l3") for line in named) and any(line.endswith(": l4") for line in named)


@pytest.mark.parametrize("base", ["docs", "--cached", "no-such-ref"])
def test_a_base_that_is_no_commit_exits_2(repo: Path, base: str) -> None:
    proc = subprocess.run(
        [sys.executable, str(SCRIPT), "--root", str(repo), f"--base={base}"], capture_output=True, check=False
    )
    assert proc.returncode == 2, proc.stdout


def test_a_record_with_a_name_git_quotes_is_named(repo: Path) -> None:
    name = "docs/dreams/pyforge-caf\u00e9.md"
    commit_base(repo, {name: "# C\n"})
    (repo / name).unlink()
    code, out = run(repo)
    assert code == 1 and "record file deleted" in out


def test_strict_names_a_changed_byte_that_is_not_utf_8(repo: Path) -> None:
    changelog = "CHANGELOG.md"
    commit_base(repo, {changelog: b"a \xff b\n"})
    (repo / changelog).write_bytes(b"a \xfe b\n")
    code, out = run(repo, "--strict")
    assert code == 1 and "record-loss-check: 1 finding(s)" in out, out


def test_one_of_two_equal_entries_that_leaves_is_named(repo: Path) -> None:
    commit_base(repo, {MEMLOG: BASE[MEMLOG] + "- (event) two\n"})
    (repo / MEMLOG).write_text(BASE[MEMLOG], encoding="utf-8")
    code, out = run(repo)
    assert code == 1 and "memlog entry gone" in out


@pytest.mark.parametrize(("status", "expected"), [("in-progress", 0), ("done", 1), ("dropped", 1)])
def test_a_story_file_is_a_record_once_its_story_is_finished(repo: Path, status: str, expected: int) -> None:
    plan = "_bmad-output/p/story-t-plan.md"
    commit_base(repo, {plan: f"---\nstatus: {status}\n---\n"})
    (repo / plan).unlink()
    assert run(repo)[0] == expected


def test_a_result_whose_story_status_sits_in_its_plan_is_a_record(repo: Path) -> None:
    result = "_bmad-output/p/story-t-result.md"
    commit_base(repo, {"_bmad-output/p/story-t-plan.md": "---\nstatus: done\n---\n", result: "# R\n\nproof\n"})
    (repo / result).unlink()
    code, out = run(repo)
    assert code == 1 and "story-t-result.md" in out


def test_an_archived_file_is_a_record_and_trailing_space_is_no_change(repo: Path) -> None:
    commit_base(repo, {"archive/a.txt": "kept\n", "CHANGELOG.md": "line   \n"})
    (repo / "CHANGELOG.md").write_text("line\n", encoding="utf-8")
    assert run(repo, "--strict")[0] == 0
    (repo / "archive/a.txt").unlink()
    assert run(repo)[0] == 1


def test_without_a_base_the_merge_base_with_origin_main_is_used(repo: Path) -> None:
    git(repo, "update-ref", "refs/remotes/origin/main", "HEAD")
    git(repo, "rm", "-q", DREAM)
    git(repo, "commit", "-qm", "gone")
    proc = subprocess.run(
        [sys.executable, str(SCRIPT), "--root", str(repo)], capture_output=True, text=True, check=False
    )
    assert proc.returncode == 1 and "pyforge-x.md" in proc.stdout, proc.stderr


def test_a_skill_named_for_retrospectives_is_no_record(repo: Path) -> None:
    skill = ".agents/skills/bmad-retrospective/SKILL.md"
    commit_base(repo, {skill: "how to run one\n"})
    (repo / skill).unlink()
    assert run(repo)[0] == 0


def test_a_removed_line_that_continues_a_memlog_entry_is_named(repo: Path) -> None:
    commit_base(repo, {MEMLOG: BASE[MEMLOG] + "- (event) two\n  and its reason\n"})
    edit(repo, MEMLOG, "  and its reason\n", "")
    code, out = run(repo)
    assert code == 1 and "its reason" in out


@pytest.mark.parametrize("extra", [(), ("--strict",)])
def test_a_link_that_follows_a_renamed_dream_is_no_change(repo: Path, extra: tuple[str, ...]) -> None:
    commit_base(repo, {"docs/dreams/old-name.md": "# Old\n\nbody\n", "docs/dreams/points.md": "## See [[old-name]]\n"})
    git(repo, "mv", "docs/dreams/old-name.md", "docs/dreams/new-name.md")
    (repo / "docs/dreams/points.md").write_text("## See [[new-name]]\n", encoding="utf-8")
    code, out = run(repo, *extra)
    assert code == 0, out


# --- what the second review found ----------------------------------------------------------------------------------------

RETROS = "_bmad-output/program-pyforge/tickets/initiative-x/retros"
RETRO = "# Retro\n\nwhat went well\nwhat went badly\nwhat changes\nwho does it\nby when\n"


@pytest.mark.parametrize("extra", [(), ("--strict",)])
def test_a_record_that_keeps_the_old_link_to_a_renamed_dream_is_clean(repo: Path, extra: tuple[str, ...]) -> None:
    memlog = MEMLOG.replace(".memlog.md", "sub/.memlog.md")
    commit_base(repo, {"docs/dreams/old-name.md": "# Old\n\nbody\n", memlog: "- (event) see [[old-name]]\n"})
    git(repo, "mv", "docs/dreams/old-name.md", "docs/dreams/new-name.md")
    (repo / memlog).write_text("- (event) see [[old-name]]\n- (event) renamed\n", encoding="utf-8")
    code, out = run(repo, *extra)
    assert code == 0, out


@pytest.mark.parametrize("extra", [(), ("--strict",)])
def test_a_record_swapped_for_one_like_it_is_named(repo: Path, extra: tuple[str, ...]) -> None:
    commit_base(repo, {f"{RETROS}/retro-a.md": RETRO})
    git(repo, "rm", "-q", f"{RETROS}/retro-a.md")
    (repo / RETROS).mkdir(parents=True, exist_ok=True)
    (repo / RETROS / "retro-b.md").write_text(RETRO.replace("by when", "by friday"), encoding="utf-8")
    git(repo, "add", "-A")
    code, out = run(repo, *extra)
    assert code == 1 and "retro-a.md" in out and "by when" in out, out


@pytest.mark.parametrize("extra", [(), ("--strict",)])
def test_a_moved_record_may_gain_entries_and_a_new_stamp(repo: Path, extra: tuple[str, ...]) -> None:
    memlog = "_bmad-output/p/a/.memlog.md"
    text = "---\ntopic: t\nupdated: 2026-01-01T00:00\n---\n\n- (event) one\n- (event) two\n- (event) three\n"
    commit_base(repo, {memlog: text})
    git(repo, "mv", "_bmad-output/p/a", "_bmad-output/p/b")
    (repo / "_bmad-output/p/b/.memlog.md").write_text(
        text.replace("2026-01-01", "2026-02-02") + "- (event) four\n", encoding="utf-8"
    )
    code, out = run(repo, *extra)
    assert code == 0, out


def test_strict_takes_no_new_stamp_for_a_change(repo: Path) -> None:
    memlog = "_bmad-output/p/a/.memlog.md"
    text = "---\nupdated: 2026-01-01T00:00\n---\n\n- (event) one\n"
    commit_base(repo, {memlog: text})
    (repo / memlog).write_text(text.replace("2026-01-01", "2026-02-02") + "- (event) two\n", encoding="utf-8")
    code, out = run(repo, "--strict")
    assert code == 0, out


@pytest.mark.skipif(os.geteuid() == 0, reason="root reads a file whatever its mode")
@pytest.mark.parametrize("locked", [f"{RETROS}/retro-a.md", RETROS])
def test_a_record_it_cannot_read_exits_2(repo: Path, locked: str) -> None:
    commit_base(repo, {f"{RETROS}/retro-a.md": RETRO})
    (repo / RETROS / "retro-a.md").write_text(RETRO + "more\n", encoding="utf-8")
    mode = (repo / locked).stat().st_mode
    (repo / locked).chmod(0)
    try:
        code, out = run(repo)
    finally:
        (repo / locked).chmod(mode)
    assert code == 2, out


def test_a_link_record_is_read_as_the_link_it_is(repo: Path) -> None:
    link = f"{RETROS}/retro-link.md"
    (repo / RETROS).mkdir(parents=True, exist_ok=True)
    (repo / link).symlink_to("one.txt")
    commit_base(repo, {f"{RETROS}/two.txt": "one.txt\n"})
    (repo / link).unlink()
    (repo / link).symlink_to("two.txt")
    code, out = run(repo, "--strict")
    assert code == 1 and "retro-link.md" in out, out


@pytest.mark.parametrize(("plan", "result", "expected"), [("done", "built", 1), ("in-progress", "done", 0)])
def test_the_plan_tells_whether_a_result_is_a_record(repo: Path, plan: str, result: str, expected: int) -> None:
    commit_base(
        repo,
        {
            "docs/s/story-t-plan.md": f"---\nstatus: {plan}\n---\n",
            "docs/s/story-t-result.md": f"---\nstatus: {result}\n---\n",
        },
    )
    (repo / "docs/s/story-t-result.md").unlink()
    code, out = run(repo)
    assert code == expected, out


# --- what the third review found -----------------------------------------------------------------------------------------


@pytest.mark.parametrize("extra", [(), ("--strict",)])
def test_a_link_with_a_label_or_a_section_follows_a_renamed_dream(repo: Path, extra: tuple[str, ...]) -> None:
    text = "- (event) see [[old-name|the dream]] and [[old-name#part]]\n"
    commit_base(repo, {"docs/dreams/old-name.md": "# Old\n\nbody\n", MEMLOG: text})
    git(repo, "mv", "docs/dreams/old-name.md", "docs/dreams/new-name.md")
    (repo / MEMLOG).write_text(text.replace("old-name", "new-name"), encoding="utf-8")
    code, out = run(repo, *extra)
    assert code == 0, out


def test_only_a_memlog_has_a_stamp_to_set_aside(repo: Path) -> None:
    retro = "_bmad-output/p/retros/retro-a.md"
    commit_base(repo, {retro: "---\nupdated: 2026-01-01\n---\n"})
    (repo / retro).write_text("---\nupdated: 2026-02-02\n---\n", encoding="utf-8")
    assert run(repo, "--strict")[0] == 1


def test_an_indented_frontmatter_line_is_no_memlog_entry(repo: Path) -> None:
    memlog = "_bmad-output/p/.memlog.md"
    commit_base(repo, {memlog: "---\ncompanions:\n  - one.md\n---\n\n- (event) a\n"})
    (repo / memlog).write_text("---\ncompanions:\n  - two.md\n---\n\n- (event) a\n", encoding="utf-8")
    code, out = run(repo)
    assert code == 0, out


def test_strict_takes_lines_that_moved_down_in_order_for_kept(repo: Path) -> None:
    changelog = "CHANGELOG.md"
    commit_base(repo, {changelog: "a\nb\nc\n"})
    (repo / changelog).write_text("b\nc\na\nx\nb\nx\nc\n", encoding="utf-8")
    code, out = run(repo, "--strict")
    assert code == 0, out


def test_strict_names_the_one_changed_line_among_many_alike(repo: Path) -> None:
    changelog = "CHANGELOG.md"
    commit_base(repo, {changelog: "h\n" + "x\n" * 300})
    (repo / changelog).write_text("i\n" + "x\n" * 300, encoding="utf-8")
    code, out = run(repo, "--strict")
    assert code == 1 and "record-loss-check: 1 finding(s)" in out, out
