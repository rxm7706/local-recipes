"""``scripts/canonical_names_check.py``: no tracked file holds a term ``docs/governance/canonical-names.toml`` rules out.

Each case builds a git repository of its own under ``tmp_path``, writes the names file, the skills lock and the files
the case needs, tracks them, and runs the check on it. The last cases hold the committed names file to what the check
reads: every pattern compiles, and every path the file skips is one the check can skip.

Stdlib only, so it runs in ``pyforge-ci`` with the rest of ``tests/scripts``.
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import tomllib
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import canonical_names_check as m

NAMES = """
[check]
[[check.skip]]
path = "docs/governance/canonical-names.toml"
reason = "this file holds every pattern it rules out"

[[check.skip]]
path = "skipped.md"
reason = "a file the check never reads"

[[check.skip]]
path = "kept"
reason = "a folder the check never reads"

[[check.skip]]
lock = "skills-lock.json"
reason = "a skill folder the lock pins by content hash is its publisher's text"

[[term]]
id = "old-store"
pattern = 'old[-_ ]store'
use = "the new store"

[[term]]
id = "old-verb"
pattern = '(?i)widget spin'
use = "widget turn"
exempt = ["recipes/", "docs/one-page.md"]
"""

LOCK = {
    "version": 2,
    "skills": {
        "published": {"source": "someone/skills", "computedHash": "0" * 64},
        "unpinned": {"source": "someone/skills"},
    },
}


@pytest.fixture(autouse=True)
def _no_git_variables(monkeypatch: pytest.MonkeyPatch) -> None:
    """Each case reads its own repository: a ``GIT_DIR`` of the caller (a hook's) would name another one."""
    for name in [name for name in os.environ if name.startswith("GIT_")]:
        monkeypatch.delenv(name)


def _git(root: Path, *args: str) -> None:
    subprocess.run(["git", "-C", str(root), *args], check=True, capture_output=True)


def _repo(root: Path, files: dict[str, str | bytes], *, names: str = NAMES) -> Path:
    """A git repository under ``root`` that tracks the names file, the lock and ``files``."""
    held = {
        m.NAMES_REL: names,
        "skills-lock.json": json.dumps(LOCK),
        **files,
    }
    for rel, content in held.items():
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content if isinstance(content, bytes) else content.encode())
    _git(root, "init", "-q")
    _git(root, "add", "-A")
    return root


def _run(
    root: Path, capsys: pytest.CaptureFixture[str], *args: str
) -> tuple[int, list[str], str]:
    code = m.main(["--root", str(root), *args])
    out, err = capsys.readouterr()
    return code, out.splitlines(), err


# --- a match, and none ------------------------------------------------------------------------------------------------


def test_a_tree_with_no_match_exits_0_and_counts_each_term(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    code, out, _ = _run(_repo(tmp_path, {"docs/page.md": "The new store.\n"}), capsys)
    assert code == 0
    assert out == ["old-store: 0", "old-verb: 0", "canonical-names-check: ok"]


def test_each_match_is_named_by_path_line_term_and_text(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    files = {
        "docs/page.md": "one\nthe old-store and the old store\n",
        "src/tool.py": '"""Runs Widget Spin."""\n',
    }
    code, out, _ = _run(_repo(tmp_path, files), capsys)
    assert code == 1
    assert out == [
        "docs/page.md:2: old-store: old-store",
        "docs/page.md:2: old-store: old store",
        "src/tool.py:1: old-verb: Widget Spin",
        "old-store: 2",
        "old-verb: 1",
        "canonical-names-check: 3 match(es) in 2 file(s)",
    ]


def test_a_path_that_holds_a_term_is_named_at_line_0(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """A file or folder name is read as content is: a path that holds a term is one match, at line 0, and a binary
    file's name is read though its bytes are not."""
    files: dict[str, str | bytes] = {
        "docs/old-store/page.md": "clean\n",
        "docs/old_store.bin": b"\0\1",
        "recipes/widget spin/meta.txt": "clean\n",
    }
    code, out, _ = _run(_repo(tmp_path, files), capsys)
    assert code == 1
    assert out == [
        "docs/old-store/page.md:0: old-store: old-store",
        "docs/old_store.bin:0: old-store: old_store",
        "old-store: 2",
        "old-verb: 0",
        "canonical-names-check: 2 match(es) in 2 file(s)",
    ]


RECORD_NAMES = (
    NAMES.replace("[check]\n", '[check]\nrecords = ["*.memlog.md", "docs/log/*"]\n', 1)
    + """
[[term]]
id = "telling-the-past"
pattern = 'no longer'
use = "say what is true now"
state_only = true
"""
)


def test_a_state_only_term_is_not_judged_in_a_dated_record(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """A term marked ``state_only`` is judged in a state document and left alone in a file the ``records`` list names;
    every other term is judged in both."""
    files: dict[str, str | bytes] = {
        "docs/log/2026.md": "It no longer runs, and it names the old-store.\n",
        "docs/page.md": "It no longer runs.\n",
        "plan/.memlog.md": "- (event) it no longer runs\n",
    }
    code, out, _ = _run(_repo(tmp_path, files, names=RECORD_NAMES), capsys)
    assert code == 1
    assert out[:2] == [
        "docs/log/2026.md:1: old-store: old-store",
        "docs/page.md:1: telling-the-past: no longer",
    ]
    assert out[-1] == "canonical-names-check: 2 match(es) in 2 file(s)"


SECTION_NAMES = (
    RECORD_NAMES
    + """
[[check.skip]]
glob = "vendor/*/runtime.js"
reason = "a vendored file, kept as its publisher wrote it"

[[check.record_section]]
path = "docs/skill.md"
heading = "## Version History"
reason = "a changelog inside a state document"

[[check.quote]]
path = "docs/skill.md"
text = "is no longer read by the tool"
reason = "the tool's own warning, word for word"
"""
)


def test_a_skip_glob_a_record_section_and_a_quote_are_set_aside(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """A ``glob`` skip row sets a file aside whole. A record section is a dated record inside a state document, from its
    heading to the next heading of its level or above: a ``state_only`` term is not judged in it, any other term is. A
    quote is one line of one file that holds a tool's own words: a ``state_only`` term is not judged on it."""
    files: dict[str, str | bytes] = {
        "docs/skill.md": (
            "# Skill\n"
            "It no longer runs.\n"
            "[WARN] The field is no longer read by the tool.\n"
            "## Version History\n"
            "- v2: it no longer runs, and the old-store went.\n"
            "### v1\n"
            "- it no longer runs\n"
            "## Use\n"
            "It no longer runs here either.\n"
        ),
        "vendor/a/runtime.js": "// no longer used, old-store\n",
    }
    code, out, _ = _run(_repo(tmp_path, files, names=SECTION_NAMES), capsys)
    assert code == 1
    assert out[:3] == [
        "docs/skill.md:2: telling-the-past: no longer",
        "docs/skill.md:5: old-store: old-store",
        "docs/skill.md:9: telling-the-past: no longer",
    ]
    assert out[-1] == "canonical-names-check: 3 match(es) in 1 file(s)"


def test_more_than_one_process_finds_what_one_finds(tmp_path: Path) -> None:
    files = {f"docs/page-{n:03}.md": "x\nold-store\n" * (n % 3) for n in range(150)}
    root = _repo(tmp_path, files)
    rules = m.read_rules(root)
    alone = m.scan(root, rules, workers=1)
    assert len(alone) == 150
    assert m.scan(root, rules, workers=2) == alone


def test_an_untracked_file_is_not_read(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    root = _repo(tmp_path, {"docs/page.md": "clean\n"})
    (root / "docs" / "draft.md").write_text("old-store\n", encoding="utf-8")
    assert _run(root, capsys)[0] == 0


def test_a_tracked_file_gone_from_the_work_tree_is_not_read(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    root = _repo(tmp_path, {"docs/page.md": "old-store\n"})
    (root / "docs" / "page.md").unlink()
    assert _run(root, capsys)[0] == 0


def test_a_binary_file_is_not_read_and_a_text_file_that_is_not_utf_8_is(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    files = {"a.bin": b"\x00old-store\n", "b.txt": b"caf\xe9\nold-store\n"}
    code, out, _ = _run(_repo(tmp_path, files), capsys)
    assert code == 1 and out[0] == "b.txt:2: old-store: old-store", out
    assert "old-store: 1" in out


def test_a_link_is_not_read_through(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """The file a link leads to is read where it is tracked, once."""
    (tmp_path / "docs").mkdir()
    (tmp_path / "docs" / "link.md").symlink_to("page.md")
    code, out, _ = _run(_repo(tmp_path, {"docs/page.md": "old-store\n"}), capsys)
    assert code == 1 and "old-store: 1" in out, out


# --- what the names file sets aside -----------------------------------------------------------------------------------


@pytest.mark.parametrize("rel", ["skipped.md", "kept/deep/page.md"])
def test_a_skipped_path_is_not_read(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], rel: str
) -> None:
    assert _run(_repo(tmp_path, {rel: "old-store\n"}), capsys)[0] == 0


@pytest.mark.parametrize("rel", ["skipped.md.txt", "kept-not/page.md", "a/skipped.md"])
def test_a_path_that_only_looks_like_a_skipped_one_is_read(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], rel: str
) -> None:
    code, out, _ = _run(_repo(tmp_path, {rel: "old-store\n"}), capsys)
    assert code == 1 and out[0] == f"{rel}:1: old-store: old-store"


def test_a_terms_exempt_prefix_covers_that_term_alone(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    files = {
        "recipes/tool/recipe.yaml": "widget spin, old-store\n",
        "docs/one-page.md": "widget spin\n",
        "docs/other.md": "widget spin\n",
    }
    code, out, _ = _run(_repo(tmp_path, files), capsys)
    assert code == 1
    assert out[:2] == [
        "docs/other.md:1: old-verb: widget spin",
        "recipes/tool/recipe.yaml:1: old-store: old-store",
    ]


def test_a_skill_folder_the_lock_pins_by_hash_is_not_read(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """``published`` has a content hash in the lock; ``unpinned`` has none, and ``ours`` is not in the lock."""
    files = {
        ".agents/skills/published/SKILL.md": "old-store\n",
        ".agents/skills/published/references/a.md": "old-store\n",
        ".agents/skills/published-too/SKILL.md": "old-store\n",
        ".agents/skills/unpinned/SKILL.md": "old-store\n",
        ".agents/skills/ours/SKILL.md": "old-store\n",
    }
    code, out, _ = _run(_repo(tmp_path, files), capsys)
    assert code == 1
    assert out[:3] == [
        f".agents/skills/{name}/SKILL.md:1: old-store: old-store"
        for name in ("ours", "published-too", "unpinned")
    ]
    assert "old-store: 3" in out


def test_a_compiled_skill_version_that_is_not_active_is_not_read(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """``active`` names the version in use; an earlier one is a snapshot of its day."""
    names = NAMES + '\n[[check.skip]]\ninactive_versions = ".agents/skills"\nreason = "a snapshot"\n'
    repo = _repo(
        tmp_path,
        {
            ".agents/skills/station/0.1.0/SKILL.md": "old-store\n",
            ".agents/skills/station/0.1.1/SKILL.md": "old-store\n",
            ".agents/skills/plain/0.1.0/SKILL.md": "old-store\n",
        },
        names=names,
    )
    (repo / ".agents/skills/station/active").symlink_to("0.1.1")
    _git(repo, "add", "-A")
    code, out, _ = _run(repo, capsys)
    assert code == 1
    assert out[:2] == [
        ".agents/skills/plain/0.1.0/SKILL.md:1: old-store: old-store",
        ".agents/skills/station/0.1.1/SKILL.md:1: old-store: old-store",
    ]
    assert "old-store: 2" in out


# --- the options ------------------------------------------------------------------------------------------------------


def test_summary_prints_the_counts_alone(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    root = _repo(tmp_path, {"docs/page.md": "old-store\nold store\nwidget spin\n"})
    code, out, _ = _run(root, capsys, "--summary")
    assert (code, out) == (1, ["old-store: 2", "old-verb: 1"])


def test_term_checks_one_term(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    root = _repo(tmp_path, {"docs/page.md": "old-store\nwidget spin\n"})
    code, out, _ = _run(root, capsys, "--term", "old-verb")
    assert code == 1
    assert out[:2] == ["docs/page.md:2: old-verb: widget spin", "old-verb: 1"]
    clean = _repo(tmp_path / "clean", {"docs/page.md": "old-store\n"})
    assert _run(clean, capsys, "--term", "old-verb", "--summary")[:2] == (
        0,
        ["old-verb: 0"],
    )


def test_one_term_sets_aside_what_a_full_run_sets_aside(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """``--term`` narrows the terms alone: a skip glob still holds."""
    names = NAMES + '\n[[check.skip]]\nglob = "docs/scan-*.md"\nreason = "a dated scan"\n'
    repo = _repo(
        tmp_path,
        {"docs/scan-1.md": "old-store\n", "docs/live.md": "old-store\n"},
        names=names,
    )
    _, out, _ = _run(repo, capsys, "--term", "old-store")
    assert out[0] == "docs/live.md:1: old-store: old-store"
    assert "old-store: 1" in out


# --- it cannot judge ---------------------------------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("names", "args", "why"),
    [
        (
            NAMES.replace("'old[-_ ]store'", "'old[store'"),
            (),
            "term old-store: its pattern does not compile",
        ),
        (NAMES.replace("[[term]]", "[[terms]]"), (), "names no [[term]]"),
        (NAMES.replace('id = "old-verb"\n', ""), (), "a [[term]] has no id"),
        (NAMES + "\n[[", (), "does not parse"),
        (NAMES, ("--term", "nobody"), "no term `nobody`"),
        (NAMES.replace('"skills-lock.json"', '"gone.json"'), (), "gone.json"),
    ],
    ids=["pattern", "no-term", "no-id", "toml", "unknown-term", "no-lock"],
)
def test_what_it_cannot_judge_is_named_and_exits_2(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
    names: str,
    args: tuple[str, ...],
    why: str,
) -> None:
    code, out, err = _run(_repo(tmp_path, {}, names=names), capsys, *args)
    assert code == 2 and out == [] and why in err, (out, err)


def test_a_folder_that_is_no_git_work_tree_exits_2(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("GIT_CEILING_DIRECTORIES", str(tmp_path.parent))
    names = tmp_path / m.NAMES_REL
    names.parent.mkdir(parents=True)
    names.write_text(NAMES, encoding="utf-8")
    (tmp_path / "skills-lock.json").write_text(json.dumps(LOCK), encoding="utf-8")
    code, _, err = _run(tmp_path, capsys)
    assert code == 2 and "git ls-files" in err, err


@pytest.mark.skipif(os.geteuid() == 0, reason="root reads a file whatever its mode")
@pytest.mark.parametrize("locked", ["pages/page.md", "pages"])
def test_a_tracked_file_it_cannot_read_exits_2(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], locked: str
) -> None:
    root = _repo(tmp_path, {"pages/page.md": "old-store\n"})
    mode = (root / locked).stat().st_mode
    (root / locked).chmod(0)
    try:
        code, _, err = _run(root, capsys)
    finally:
        (root / locked).chmod(mode)
    assert code == 2 and "cannot be read" in err, err


@pytest.mark.parametrize(
    ("names", "why"),
    [
        (NAMES + '\n[[check.skip]]\nreason = "no path"\n', "malformed"),
        (NAMES + '\n[[check.record_section]]\npath = "a.md"\n', "malformed"),
        (NAMES + '\n[[check.quote]]\npath = "a.md"\n', "malformed"),
        (NAMES.replace('exempt = ["recipes/", "docs/one-page.md"]', 'exempt = "recipes/"'), "exempt"),
    ],
    ids=["skip", "section", "quote", "exempt-string"],
)
def test_a_malformed_row_is_named_and_exits_2(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], names: str, why: str
) -> None:
    code, out, err = _run(_repo(tmp_path, {}, names=names), capsys)
    assert code == 2 and out == [] and why in err, (out, err)


@pytest.mark.parametrize("held", [None, b"\xff\xfe not text"], ids=["missing", "not-utf-8"])
def test_a_names_file_it_cannot_read_exits_2(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], held: bytes | None
) -> None:
    root = _repo(tmp_path, {})
    if held is None:
        (root / m.NAMES_REL).unlink()
    else:
        (root / m.NAMES_REL).write_bytes(held)
    code, _, err = _run(root, capsys)
    assert code == 2 and m.NAMES_REL in err, err


def test_a_quote_and_a_section_set_aside_their_own_file_alone(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    text = "[WARN] The field is no longer read by the tool.\n## Version History\nit no longer runs\n"
    code, out, _ = _run(_repo(tmp_path, {"docs/other.md": text}, names=SECTION_NAMES), capsys)
    assert code == 1
    assert out[:2] == ["docs/other.md:1: telling-the-past: no longer", "docs/other.md:3: telling-the-past: no longer"]


@pytest.mark.parametrize(
    ("names", "why"),
    [
        (NAMES.replace('exempt = ["recipes/", "docs/one-page.md"]', "exempt = [1]"), "exempt"),
        (NAMES.replace("[check]\n", '[check]\nrecords = "*"\n'), "records"),
    ],
    ids=["exempt-number", "records-string"],
)
def test_a_list_of_the_wrong_kind_is_named_and_exits_2(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], names: str, why: str
) -> None:
    code, out, err = _run(_repo(tmp_path, {}, names=names), capsys)
    assert code == 2 and out == [] and why in err, (out, err)


def test_a_file_whose_name_is_not_utf_8_is_judged(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    root = _repo(tmp_path, {})
    with open(os.fsencode(root) + b"/caf\xff.md", "wb") as handle:
        handle.write(b"old-store\n")
    _git(root, "add", "-A")
    code, out, _ = _run(root, capsys)
    assert code == 1 and out[0] == "caf\\udcff.md:1: old-store: old-store", out


# --- the committed names file ------------------------------------------------------------------------------------------


def _committed() -> dict:
    return tomllib.loads((REPO_ROOT / m.NAMES_REL).read_text(encoding="utf-8"))


def test_the_committed_names_file_is_one_the_check_reads() -> None:
    rules = m.read_rules(REPO_ROOT)
    assert [term.id for term in rules.terms] == [t["id"] for t in _committed()["term"]]
    assert len({term.id for term in rules.terms}) == len(rules.terms)
    assert "tests/scripts/test_canonical_names_check.py" in rules.skip


def test_the_committed_lock_pins_skill_folders_that_are_tracked() -> None:
    """The lock's folders are where the check looks for them: an empty reading would read every publisher's text."""
    pinned = m.pinned_skill_folders(REPO_ROOT / "skills-lock.json")
    assert pinned
    missing = [folder for folder in pinned if not (REPO_ROOT / folder).is_dir()]
    assert missing == []


def test_the_task_runs_the_check() -> None:
    pixi = tomllib.loads((REPO_ROOT / "pixi.toml").read_text(encoding="utf-8"))
    task = pixi["feature"]["guild-tasks"]["tasks"]["canonical-names-check"]
    assert re.fullmatch(r"python scripts/canonical_names_check\.py", task["cmd"])


def test_a_planted_old_skill_name_fails(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    """Story 246.1: older_skill_name_check folds into this detector."""
    names = (REPO_ROOT / m.NAMES_REL).read_text(encoding="utf-8")
    root = _repo(tmp_path, {"AGENTS.md": "Build with `bmad-quick-dev`.\n"}, names=names)
    code, out, err = _run(root, capsys)
    assert code == 1, (out, err)
    assert any("bmad-quick-dev" in line for line in out)
