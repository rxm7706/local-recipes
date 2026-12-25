"""Steward Story 165.13 (STEWRD-CAP-195): the check that no live file cites a capability in a form of before the move.

Every fixture is a scratch git repository under ``tmp_path`` built by the rewrite's own tests' helpers; the one live
test runs the check on this checkout. The planted texts cite capabilities in the earlier forms on purpose, so the list
sets this file aside (``[kept]``).
"""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

pytest.importorskip("yaml")

REPO_ROOT = Path(__file__).resolve().parents[2]
_SCRIPTS_DIR = REPO_ROOT / "scripts"
_TESTS_DIR = Path(__file__).resolve().parent
for _path in (_SCRIPTS_DIR, _TESTS_DIR):
    if str(_path) not in sys.path:
        sys.path.insert(0, str(_path))

import cap_citation_check as m
from test_cap_citation_rewrite import _git, _repo

PAGE = "docs/how-to/page.md"
PLANTED = (
    "Story 1.1 cites spec-pyforge-steward CAP-195 here.\n"
    "The pin holds fnd:CAP-12.\n"
    "The steward Spec (`spec-pyforge-steward`), CAP-7.\n"
)


def _run(root: Path, capsys: pytest.CaptureFixture[str]) -> tuple[int, list[str]]:
    code = m.main(["--root", str(root)])
    return code, capsys.readouterr().out.splitlines()


def test_exits_0_on_a_tree_that_cites_only_prefixed_ids(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    root = _repo(
        tmp_path,
        {
            PAGE: "Story 1.1 cites STEWRD-CAP-195 and CUTOVR-CAP-12; a bare CAP-7 names no Spec.\n"
        },
    )
    code, out = _run(root, capsys)
    assert code == 0, out
    assert out == [
        "[cap-citation-check] ok: no live file cites a capability in a form of before the move"
    ]


def test_exits_1_naming_file_and_line_on_each_planted_form(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    code, out = _run(_repo(tmp_path, {PAGE: PLANTED}), capsys)
    assert code == 1
    assert out[:3] == [
        f"[cap-citation-check] {PAGE}:1: `spec-pyforge-steward CAP-195` is a form of before the move: write STEWRD-CAP-195",
        f"[cap-citation-check] {PAGE}:2: `fnd:CAP-12` is a form of before the move: write CUTOVR-CAP-12",
        f"[cap-citation-check] {PAGE}:3: `CAP-7` is a form of before the move: write STEWRD-CAP-7",
    ]
    assert out[3].startswith("[cap-citation-check] 3 finding(s)")


def test_exits_1_on_a_new_citation_by_a_stations_bare_name(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """Steward bug 164.21: `steward CAP-195` and `doctor's CAP-93` in a live file, and a number doctor does not have."""
    text = (
        "Story 74.1 (steward CAP-195).\nAs doctor's CAP-93 asks.\nSee doctor CAP-999.\n"
    )
    root = _repo(tmp_path, {PAGE: text, "docs/dreams/pyforge-steward.md": text})
    code, out = _run(root, capsys)
    assert code == 1
    assert out[:3] == [
        f"[cap-citation-check] {PAGE}:1: `steward CAP-195` is a form of before the move: write STEWRD-CAP-195",
        f"[cap-citation-check] {PAGE}:2: `doctor's CAP-93` is a form of before the move: write the prefixed id by hand: "
        + "DOCTOR-CAP-93 is one reading, another Spec's capability the station carries out the other",
        f"[cap-citation-check] {PAGE}:3: `doctor CAP-999` names no capability of the map: the map has no row for "
        + "pyforge-doctor:CAP-999",
    ]
    assert out[3].startswith("[cap-citation-check] 3 finding(s)")
    # `--write` takes the first and leaves the other two, so the check still fails on them
    assert m.rewrite.main(["--root", str(root), "--write"]) == 0
    assert (root / PAGE).read_text() == text.replace("steward CAP", "STEWRD-CAP")
    capsys.readouterr()
    assert _run(root, capsys) == (1, [*out[1:3], out[3].replace("3 f", "2 f")])


def test_exits_1_on_a_split_citation_and_on_a_list_a_stations_name_begins(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """Review of steward bug 164.21: both stay as written, so the check names them; a list a Spec's name begins and
    the map cannot place is no finding, as before."""
    text = (
        "(Story 1.1, spec-pyforge-\nmarshal CAP-93).\nSee steward CAP-195, CAP-999.\n"
        "See spec-pyforge-steward CAP-195, CAP-999.\n"
    )
    root = _repo(tmp_path, {PAGE: text})
    assert m.rewrite.main(["--root", str(root), "--write"]) == 0
    assert (root / PAGE).read_text() == text
    capsys.readouterr()
    code, out = _run(root, capsys)
    assert code == 1
    assert out[:2] == [
        f"[cap-citation-check] {PAGE}:2: `spec-pyforge-marshal CAP-93` is a form of before the move: "
        + "write MARSHL-CAP-93 by hand, without the name: the citation stands on two lines",
        f"[cap-citation-check] {PAGE}:3: `steward CAP-195` is a form of before the move: "
        + "its list holds `CAP-999`, which the map cannot place, so the list stays as written",
    ]
    assert out[2].startswith("[cap-citation-check] 2 finding(s)")


@pytest.mark.parametrize(
    "rel",
    [
        "docs/dreams/pyforge-steward.md",  # a Dream entry
        "docs/x/.memlog.md",  # a memlog
        "docs/retros/epic-1.md",  # a retro
        "archive/docs/how-to/page.md",  # an archive copy
        "x/archive-v6/specs/one-spec/archived.md",  # an initiative's archived copy
    ],
)
def test_exits_0_on_the_same_text_in_a_dated_record(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], rel: str
) -> None:
    code, out = _run(_repo(tmp_path, {rel: PLANTED}), capsys)
    assert code == 0, out


def test_the_store_is_not_read(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    store = m.rewrite.planning_store.store_root(Path()).as_posix()
    code, out = _run(
        _repo(tmp_path, {f"{store}/tickets/x/story-x-plan.md": PLANTED}), capsys
    )
    assert code == 0, out


def test_names_a_qualified_form_the_map_lacks_until_the_list_records_it(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    root = _repo(
        tmp_path,
        {PAGE: "spec-pyforge-steward CAP-999 has no row; then a bare CAP-998 there.\n"},
    )
    code, out = _run(root, capsys)
    assert code == 1
    assert out[0] == (
        f"[cap-citation-check] {PAGE}:1: `spec-pyforge-steward CAP-999` names no capability of the map: "
        "the map has no row for spec-pyforge-steward:CAP-999"
    )
    assert (
        len(out) == 2
    )  # the bare CAP-998 the rewrite cannot place stays bare: no finding
    listed = root / "scripts" / "cap_citation_files.toml"
    listed.write_text(
        listed.read_text()
        + f'\n[unresolved."{PAGE}"]\n"spec-pyforge-steward CAP-999" = "planted"\n'
    )
    assert _run(root, capsys)[0] == 0


def test_names_a_spec_left_before_a_prefixed_id_and_not_one_a_bracket_separates(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    root = _repo(
        tmp_path,
        {
            PAGE: "Story 1.1 (spec-python-foundry-cutover CUTOVR-CAP-12): the gate.\n"
            "The Spec spec-pyforge-steward (STEWRD-CAP-195), as the fold wrote it.\n"
        },
    )
    code, out = _run(root, capsys)
    assert code == 1
    assert out[0] == (
        f"[cap-citation-check] {PAGE}:1: `spec-python-foundry-cutover CUTOVR-CAP-12` "
        "names its Spec before the prefixed id: write CUTOVR-CAP-12"
    )
    assert out[1].startswith("[cap-citation-check] 1 finding(s)"), out
    assert m.rewrite.main(["--root", str(root), "--write"]) == 0
    _git(root, "add", "-A")
    capsys.readouterr()
    assert _run(root, capsys)[0] == 0


def test_a_list_the_rewrite_holds_whole_is_no_finding(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    root = _repo(
        tmp_path,
        {
            PAGE: "Story 110.31 (spec-feature-flag-governance CAP-7; CAP-282): the kill\n"
        },
    )
    code, out = _run(root, capsys)
    assert code == 0, out


def test_names_a_list_entry_whose_file_is_not_tracked(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    root = _repo(
        tmp_path,
        {PAGE: "STEWRD-CAP-7\n"},
        kept={"docs/gone.md": "a file that was removed"},
    )
    code, out = _run(root, capsys)
    assert code == 1
    assert (
        out[0]
        == "[cap-citation-check] list: docs/gone.md: [kept] names a file that is not tracked"
    )


def test_a_rewritten_tree_passes(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    root = _repo(tmp_path, {PAGE: PLANTED})
    assert m.rewrite.main(["--root", str(root), "--write"]) == 0
    _git(root, "add", "-A")
    capsys.readouterr()
    assert _run(root, capsys)[0] == 0


def test_cannot_judge_outside_a_git_work_tree(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
) -> None:
    root = _repo(tmp_path, {PAGE: PLANTED})
    (root / ".git").rename(root / "not-git")
    monkeypatch.setenv("GIT_CEILING_DIRECTORIES", str(root.parent))
    assert m.main(["--root", str(root)]) == 2
    assert "cannot judge" in capsys.readouterr().err


def test_the_check_exits_0_on_this_checkout(capsys: pytest.CaptureFixture[str]) -> None:
    code, out = _run(REPO_ROOT, capsys)
    assert code == 0, "\n".join(out[-20:])
