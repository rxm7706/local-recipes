"""``herald deck history`` (herald Story 69.1; spec-pyforge-herald CAP-67, FR-16.7): every version git
holds of a deck's outputs is listed, and one is written out byte for byte, behind
``pyforge.herald.deck_history``.

Every test plants its own git repository under ``tmp_path`` (a demo deck with a poster changed over
three commits, a dated Marp source renamed, a binary pptx replaced by a newly dated one, a prototype
the deck no longer tracks) and reads nothing of this repository. The tests fail by name when the
listing misses a commit that changed a tracked output, when a written version differs from
``git show <commit>:<path>``, or when the verb runs with its flag off.
"""

from __future__ import annotations

import json
import os
import subprocess
from dataclasses import dataclass
from pathlib import Path

import pytest
from pyforge.core.process import PosixProcess
from pyforge.testing_kit import make_flag_provider_fixture
from pyforge.testing_kit.flags import flag_states, flagd_tree

from pyforge.herald import cli, errors, history, pages_env

SLUG = "pyforge-demo"
POSTER = "Demo Infographic standalone.html"
PROTOTYPE = "Demo.dc.html"
SUMMARY = "Demo - Executive Summary.dc.html"
INFOGRAPHIC_DECK = "Demo - Infographic Deck.dc.html"
RETIRED = "Demo - Infographic.dc.html"
MARP_OLD = f"{SLUG}-deck-2026-01-01.md"
MARP_NEW = f"{SLUG}-deck-2026-03-01.md"
PPTX_OLD = f"{SLUG}-deck-2026-01-01.pptx"
PPTX_NEW = f"{SLUG}-deck-2026-03-01.pptx"
PPTX_BYTES_OLD = b"PK\x03\x04\x00\x00\xff\xfe\r\n\x00binary one\x00" * 64
PPTX_BYTES_NEW = bytes(range(256)) * 32


# --- the planted repository -----------------------------------------------------------------------


def _git(root: Path, *args: str, day: str | None = None) -> bytes:
    env = dict(os.environ)
    if day is not None:
        env["GIT_AUTHOR_DATE"] = env["GIT_COMMITTER_DATE"] = f"{day}T12:00:00+00:00"
    done = subprocess.run(["git", *args], cwd=root, env=env, check=True, capture_output=True)
    return done.stdout


def _commit(root: Path, subject: str, day: str) -> str:
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "--no-verify", "-m", subject, day=day)
    return _git(root, "rev-parse", "HEAD").decode().strip()


@dataclass(frozen=True)
class Planted:
    root: Path
    deck: Path
    first: str
    second: str
    third: str

    def rel(self, *parts: str) -> str:
        return "/".join(("presentations", SLUG, *parts))


@pytest.fixture(autouse=True)
def isolated_git(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """No user or system git config, and no repository a hook's environment points at."""
    for name in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_OBJECT_DIRECTORY", "GIT_PREFIX"):
        monkeypatch.delenv(name, raising=False)
    config = tmp_path / "gitconfig"
    config.write_text("[user]\n\tname = Test\n\temail = test@example.com\n[commit]\n\tgpgsign = false\n")
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", str(config))
    monkeypatch.setenv("GIT_CONFIG_NOSYSTEM", "1")


@pytest.fixture
def planted(tmp_path: Path) -> Planted:
    root = tmp_path / "repo"
    deck = root / "presentations" / SLUG
    project, marp, pptx = deck / "project", deck / "src" / "marp", deck / "src" / "pptx"
    for folder in (project, marp, pptx):
        folder.mkdir(parents=True)
    _git(root, "init", "-q", "-b", "main")
    (deck / "README.md").write_text("# demo\n")
    (project / POSTER).write_text("<p>poster one</p>\n")
    (project / PROTOTYPE).write_text("<p>prototype</p>\n")
    (project / SUMMARY).write_text("<p>summary</p>\n")
    (project / INFOGRAPHIC_DECK).write_text("<p>infographic deck</p>\n")
    (project / RETIRED).write_text("<p>a one-pager the deck retired</p>\n")
    (marp / MARP_OLD).write_text("---\nmarp: true\n---\n# Demo deck\n\nThe slides of the demo deck.\n")
    (pptx / PPTX_OLD).write_bytes(PPTX_BYTES_OLD)
    (pptx / f"{PPTX_OLD}.stamp.json").write_text("{}\n")
    first = _commit(root, "seed the demo deck", "2026-01-01")
    (project / POSTER).write_text("<p>poster two</p>\n")
    (project / RETIRED).unlink()
    second = _commit(root, "poster two; retire the one-pager", "2026-02-01")
    (project / POSTER).write_text("<p>poster three</p>\n")
    _git(root, "mv", str(marp / MARP_OLD), str(marp / MARP_NEW))
    (pptx / PPTX_OLD).unlink()
    (pptx / f"{PPTX_OLD}.stamp.json").unlink()
    (pptx / PPTX_NEW).write_bytes(PPTX_BYTES_NEW)
    third = _commit(root, "poster three; the deck redated", "2026-03-01")
    return Planted(root, deck, first, second, third)


flag_provider = make_flag_provider_fixture()


def _flag(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, state: str) -> None:
    tree = flagd_tree(tmp_path, {history.DECK_HISTORY_FLAG: state}, name=f"flags-{state}.json")
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(tree))


def _output(listing: history.DeckHistory, kind: str) -> list[history.OutputHistory]:
    return [output for output in listing.outputs if output.kind == kind]


# --- the listing ----------------------------------------------------------------------------------


def test_listing_names_every_commit_that_changed_the_poster_newest_first(planted: Planted) -> None:
    listing = history.deck_history(planted.root, SLUG, kind="poster")
    [poster] = listing.outputs
    assert poster.tracked
    assert poster.path == planted.rel("project", POSTER)
    assert [v.commit for v in poster.versions] == [planted.third, planted.second, planted.first]
    assert [v.date for v in poster.versions] == ["2026-03-01", "2026-02-01", "2026-01-01"]
    assert [v.subject for v in poster.versions][0] == "poster three; the deck redated"
    assert planted.third.startswith(poster.versions[0].sha)
    assert {v.path for v in poster.versions} == {planted.rel("project", POSTER)}


def test_listing_follows_a_renamed_dated_marp_source(planted: Planted) -> None:
    [marp] = _output(history.deck_history(planted.root, SLUG, kind="marp"), "marp")
    assert marp.path == planted.rel("src", "marp", MARP_NEW)
    assert [(v.commit, v.path) for v in marp.versions] == [
        (planted.third, planted.rel("src", "marp", MARP_NEW)),
        (planted.first, planted.rel("src", "marp", MARP_OLD)),
    ]


def test_listing_joins_an_earlier_dated_pptx_that_was_replaced_not_renamed(planted: Planted) -> None:
    [pptx] = _output(history.deck_history(planted.root, SLUG, kind="pptx"), "pptx")
    assert [(v.commit, v.path) for v in pptx.versions] == [
        (planted.third, planted.rel("src", "pptx", PPTX_NEW)),
        (planted.first, planted.rel("src", "pptx", PPTX_OLD)),
    ]


def test_listing_names_an_output_the_deck_no_longer_tracks(planted: Planted) -> None:
    decks = _output(history.deck_history(planted.root, SLUG, kind="deck"), "deck")
    assert [(output.path, output.tracked) for output in decks] == [
        (planted.rel("project", PROTOTYPE), True),
        (planted.rel("project", RETIRED), False),
    ]
    assert [v.commit for v in decks[1].versions] == [planted.first]


def test_listing_of_every_kind_leaves_out_stamps_and_the_readme(planted: Planted) -> None:
    listing = history.deck_history(planted.root, SLUG)
    kinds = {output.kind for output in listing.outputs}
    assert kinds == set(history.KINDS)
    paths = {version.path for output in listing.outputs for version in output.versions}
    assert not any(path.endswith((".stamp.json", "README.md")) for path in paths)


def test_listing_does_not_follow_a_rename_guess_into_another_deck(tmp_path: Path) -> None:
    """Git guesses a rename from content: a poster added in the commit that deleted another deck's
    identical poster looks like that poster renamed. The other deck's history is not this deck's."""
    root = tmp_path / "repo"
    other = root / "presentations" / "pyforge-other" / "project"
    other.mkdir(parents=True)
    _git(root, "init", "-q", "-b", "main")
    (other / "Other Infographic standalone.html").write_text("<p>a poster long enough to be renamed</p>\n" * 20)
    foreign = _commit(root, "the other deck's poster", "2026-01-01")
    mine = root / "presentations" / SLUG / "project"
    mine.mkdir(parents=True)
    _git(root, "mv", str(other / "Other Infographic standalone.html"), str(mine / POSTER))
    moved = _commit(root, "the poster moves decks", "2026-02-01")
    [poster] = history.deck_history(root, SLUG, kind="poster").outputs
    assert [v.commit for v in poster.versions] == [moved]
    assert foreign not in {v.commit for v in poster.versions}


def test_history_reads_git_only_through_the_process_seam(planted: Planted, monkeypatch: pytest.MonkeyPatch) -> None:
    seen: list[list[str]] = []
    real = PosixProcess()

    class Recorder:
        def run_bytes(self, argv: list[str], *, cwd: Path, **kwargs: object):
            seen.append(list(argv))
            return real.run_bytes(argv, cwd=cwd)

    monkeypatch.setattr(history, "PROCESS", Recorder())
    history.deck_history(planted.root, SLUG, kind="poster")
    assert seen
    assert all(argv[:3] == ["git", "-c", "core.fsmonitor=false"] for argv in seen)
    assert any("--follow" in argv for argv in seen)


# --- one version written --------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("kind", "parts"),
    [
        ("poster", ("project", POSTER)),
        ("deck", ("project", PROTOTYPE)),
        ("summary", ("project", SUMMARY)),
        ("infographic-deck", ("project", INFOGRAPHIC_DECK)),
        ("marp", ("src", "marp", MARP_OLD)),
        ("pptx", ("src", "pptx", PPTX_OLD)),
    ],
)
def test_at_writes_bytes_equal_to_git_show(planted: Planted, tmp_path: Path, kind: str, parts: tuple[str, ...]) -> None:
    out = tmp_path / "out"
    _, written = history.write_at(planted.root, SLUG, planted.first[:10], out, kind=kind)
    path = planted.rel(*parts)
    assert path in {row.path for row in written}
    expected = _git(planted.root, "show", f"{planted.first}:{path}")
    assert (out / parts[-1]).read_bytes() == expected


def test_at_writes_the_binary_pptx_byte_for_byte(planted: Planted, tmp_path: Path) -> None:
    out = tmp_path / "out"
    history.write_at(planted.root, SLUG, planted.third, out, kind="pptx")
    assert (out / PPTX_NEW).read_bytes() == PPTX_BYTES_NEW
    assert not (out / PPTX_OLD).exists()


def test_at_writes_the_path_the_output_had_at_that_commit(planted: Planted, tmp_path: Path) -> None:
    out = tmp_path / "out"
    full, written = history.write_at(planted.root, SLUG, planted.first, out, kind="marp")
    assert full == planted.first
    assert [row.path for row in written] == [planted.rel("src", "marp", MARP_OLD)]
    assert sorted(path.name for path in out.iterdir()) == [MARP_OLD]


def test_at_refuses_a_kind_with_no_output_at_that_commit(planted: Planted, tmp_path: Path) -> None:
    root = tmp_path / "bare"
    (root / "presentations" / SLUG / "project").mkdir(parents=True)
    _git(root, "init", "-q", "-b", "main")
    (root / "presentations" / SLUG / "project" / POSTER).write_text("<p>poster</p>\n")
    only = _commit(root, "a poster alone", "2026-01-01")
    with pytest.raises(errors.DeckUsageError, match="no pptx output"):
        history.write_at(root, SLUG, only, tmp_path / "out", kind="pptx")
    assert not (tmp_path / "out").exists()


def test_at_refuses_an_out_directory_inside_presentations(planted: Planted) -> None:
    out = planted.deck / "older"
    with pytest.raises(errors.DeckUsageError, match="inside presentations/"):
        history.write_at(planted.root, SLUG, planted.first, out)
    assert not out.exists()


def test_at_refuses_a_commit_git_cannot_resolve(planted: Planted, tmp_path: Path) -> None:
    for commit in ("0" * 40, "no-such-ref", "--output=x"):
        with pytest.raises(errors.DeckUsageError, match="cannot resolve"):
            history.write_at(planted.root, SLUG, commit, tmp_path / "out")
    assert not (tmp_path / "out").exists()


# --- the verb -------------------------------------------------------------------------------------


def test_verb_lists_one_line_per_version(planted: Planted, tmp_path: Path, monkeypatch, capsys) -> None:
    _flag(tmp_path, monkeypatch, "on")
    assert cli.main(["deck", "history", SLUG, "--kind", "poster", "--repo-root", str(planted.root)]) == 0
    lines = capsys.readouterr().out.splitlines()
    assert len(lines) == 3
    assert lines[0].startswith(f"poster  {planted.third[:7]}")
    assert "2026-03-01" in lines[0] and planted.rel("project", POSTER) in lines[0] and lines[0].endswith("redated")


def test_verb_json_is_one_object(planted: Planted, tmp_path: Path, monkeypatch, capsys) -> None:
    _flag(tmp_path, monkeypatch, "on")
    assert cli.main(["deck", "history", SLUG, "--json", "--repo-root", str(planted.root)]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["slug"] == SLUG and payload["kind"] == "all"
    [poster] = [output for output in payload["outputs"] if output["kind"] == "poster"]
    assert [v["commit"] for v in poster["versions"]] == [planted.third, planted.second, planted.first]
    assert set(poster["versions"][0]) == {"sha", "commit", "date", "subject", "path"}


def test_verb_writes_a_version_at_a_commit(planted: Planted, tmp_path: Path, monkeypatch, capsys) -> None:
    _flag(tmp_path, monkeypatch, "on")
    out = tmp_path / "out"
    argv = ["deck", "history", SLUG, "--kind", "poster", "--at", planted.second, "--out", str(out)]
    assert cli.main([*argv, "--repo-root", str(planted.root)]) == 0
    assert (out / POSTER).read_bytes() == b"<p>poster two</p>\n"
    assert f"wrote {out / POSTER}" in capsys.readouterr().out


def test_verb_refuses_with_its_flag_off(planted: Planted, tmp_path: Path, monkeypatch, capsys) -> None:
    _flag(tmp_path, monkeypatch, "off")
    out = tmp_path / "out"
    argv = ["deck", "history", SLUG, "--at", planted.first, "--out", str(out), "--repo-root", str(planted.root)]
    assert cli.main(argv) == 2
    assert f"flag {history.DECK_HISTORY_FLAG} is off" in capsys.readouterr().err
    assert not out.exists()


@flag_states("pyforge.herald.deck_history")
def test_the_verb_and_the_pages_export_follow_the_flag_state(
    flag_provider: dict[str, bool], planted: Planted, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Two states: on, ``herald deck history`` lists the deck and the Guild step exports ``PYFORGE_DECK_HISTORY=1``
    for the Pages build; off, the verb refuses with exit 2 and the export says 0."""
    enabled = flag_provider["pyforge.herald.deck_history"]
    tree = flagd_tree(tmp_path, {history.DECK_HISTORY_FLAG: "on" if enabled else "off"})
    assert history.deck_history_enabled(flags_path=tree) is enabled
    assert pages_env.build_env(flags_path=tree)["PYFORGE_DECK_HISTORY"] == ("1" if enabled else "0")
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(tree))
    argv = ["deck", "history", SLUG, "--kind", "poster", "--repo-root", str(planted.root)]
    assert cli.main(argv) == (0 if enabled else 2)


def test_verb_stays_listed_and_marked_disabled_with_its_flag_off(tmp_path: Path, monkeypatch, capsys) -> None:
    _flag(tmp_path, monkeypatch, "off")
    assert cli.main(["deck", "--help"]) == 0
    help_text = " ".join(capsys.readouterr().out.split())
    assert "history" in help_text
    assert f"[disabled: flag {history.DECK_HISTORY_FLAG} is off]" in help_text


@pytest.mark.parametrize(
    ("argv", "named"),
    [
        (["no-such-deck"], "no deck presentations/no-such-deck"),
        ([".."], "is not a deck slug"),
        ([SLUG, "--at", "no-such-ref", "--out", "OUT"], "cannot resolve"),
        ([SLUG, "--at", "HEAD", "--out", "INSIDE"], "inside presentations/"),
        ([SLUG, "--at", "HEAD"], "--at and --out go together"),
        ([SLUG, "--out", "OUT"], "--at and --out go together"),
    ],
)
def test_verb_refuses_a_usage_error_with_two(
    planted: Planted, tmp_path: Path, monkeypatch, capsys, argv: list[str], named: str
) -> None:
    _flag(tmp_path, monkeypatch, "on")
    places = {"OUT": str(tmp_path / "out"), "INSIDE": str(planted.root / "presentations" / "older")}
    argv = [places.get(arg, arg) for arg in argv]
    assert cli.main(["deck", "history", *argv, "--repo-root", str(planted.root)]) == 2
    assert named in capsys.readouterr().err
    assert not (tmp_path / "out").exists()
    assert not (planted.root / "presentations" / "older").exists()
