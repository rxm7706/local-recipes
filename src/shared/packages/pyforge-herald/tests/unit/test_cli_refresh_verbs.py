"""``herald deck hand-merge`` and ``herald deck record-publish`` (herald Story 67.5;
spec-pyforge-herald CAP-66), behind ``pyforge.herald.deck_refresh``: on, they read and
write ``presentations/<slug>/published.json`` and never call claude.ai; off, they stay
listed in ``--help``, marked disabled, and refuse with exit 2 (feature-flag-governance
Q3). ``deck sync-all`` prints one ``published:`` line per recorded artifact."""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from pyforge.testing_kit.flags import flagd_tree

from pyforge.herald import cli, refresh
from pyforge.herald import sync_all as sync_all_module
from pyforge.herald.published import PublishedArtifact
from pyforge.herald.sync_all import DeckSyncReport, SyncAllReport

SLUG = "pyforge-demo"
SOURCE = f"presentations/{SLUG}/project/Demo Infographic standalone.html"


def _flag(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, state: str) -> None:
    tree = flagd_tree(tmp_path, {refresh.DECK_REFRESH_FLAG: state}, name=f"flags-{state}.json")
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(tree))


@pytest.fixture
def deck(tmp_path: Path) -> Path:
    source = tmp_path / SOURCE
    source.parent.mkdir(parents=True)
    source.write_text("<p>poster</p>\n", encoding="utf-8")
    return tmp_path


def test_record_publish_then_hand_merge_round_trip(deck: Path, tmp_path: Path, monkeypatch, capsys) -> None:
    _flag(tmp_path, monkeypatch, "on")
    code = cli.main(
        [
            "deck",
            "record-publish",
            SLUG,
            "--artifact",
            "poster",
            "--source",
            SOURCE,
            "--url",
            "https://claude.ai/artifact/abc",
            "--version",
            "v3",
            "--repo-root",
            str(deck),
        ]
    )
    assert code == 0
    assert "recorded poster version v3" in capsys.readouterr().out
    record = json.loads((deck / f"presentations/{SLUG}/published.json").read_text(encoding="utf-8"))
    assert record["artifacts"][0]["url"] == "https://claude.ai/artifact/abc"

    fetched = tmp_path / "fetched"
    fetched.mkdir()
    (fetched / "poster.html").write_text("<p>poster, edited</p>\n", encoding="utf-8")
    assert cli.main(["deck", "hand-merge", SLUG, "--fetched", str(fetched), "--repo-root", str(deck)]) == 0
    out = capsys.readouterr().out
    assert f"{SLUG}: poster edited since version v3 (https://claude.ai/artifact/abc)" in out
    assert "+<p>poster, edited</p>" in out


@pytest.mark.parametrize(
    "url",
    ["https://claude.ai/artifact/abc?share=tok3n", "https://claude.ai/artifact/abc#tok3n", "https://evil.example/a"],
)
def test_record_publish_refuses_a_url_that_could_carry_a_token_with_two(
    deck: Path, tmp_path: Path, monkeypatch, capsys, url: str
) -> None:
    """published.json is tracked in a public repository: a query string or a fragment
    (where a share token rides) or another host is a usage error, and nothing is written."""
    _flag(tmp_path, monkeypatch, "on")
    argv = ["deck", "record-publish", SLUG, "--artifact", "poster", "--source", SOURCE, "--url", url]
    assert cli.main([*argv, "--version", "v1", "--repo-root", str(deck)]) == 2
    err = capsys.readouterr().err
    assert "tok3n" not in err
    assert not (deck / f"presentations/{SLUG}/published.json").exists()


@pytest.mark.parametrize(
    "url",
    [
        "https://claude.ai/artifact/abc\ntoken",
        "https://claude.ai/artifact/abc\ttoken",
        " https://claude.ai/artifact/abc",
    ],
)
def test_record_publish_refuses_a_url_with_whitespace_or_a_control_character_with_two(
    deck: Path, tmp_path: Path, monkeypatch, capsys, url: str
) -> None:
    _flag(tmp_path, monkeypatch, "on")
    argv = ["deck", "record-publish", SLUG, "--artifact", "poster", "--source", SOURCE, "--url", url]
    assert cli.main([*argv, "--version", "v1", "--repo-root", str(deck)]) == 2
    assert "whitespace or a control character" in capsys.readouterr().err
    assert not (deck / f"presentations/{SLUG}/published.json").exists()


@pytest.mark.parametrize(
    ("slug", "artifact", "source", "named"),
    [
        ("..", "poster", "presentations/README.md", "is not a deck slug"),
        ("pyforge-demo/..", "poster", "presentations/README.md", "is not a deck slug"),
        (SLUG, "poster/../../x", SOURCE, "is not an artifact name"),
    ],
)
def test_record_publish_refuses_a_path_escaping_slug_or_artifact_with_two(
    deck: Path, tmp_path: Path, monkeypatch, capsys, slug: str, artifact: str, source: str, named: str
) -> None:
    """A slug of ``..`` once wrote ``<root>/published.json``, and an artifact name with a
    ``/`` was later joined to the fetched directory: both are usage errors, nothing written."""
    _flag(tmp_path, monkeypatch, "on")
    (deck / "presentations" / "README.md").write_text("x", encoding="utf-8")
    argv = ["deck", "record-publish", slug, "--artifact", artifact, "--source", source]
    argv += ["--url", "https://claude.ai/artifact/abc", "--version", "v1", "--repo-root", str(deck)]
    assert cli.main(argv) == 2
    assert named in capsys.readouterr().err
    assert not list(deck.rglob("published.json"))


def test_hand_merge_refuses_a_path_escaping_slug_with_two(deck: Path, tmp_path: Path, monkeypatch, capsys) -> None:
    _flag(tmp_path, monkeypatch, "on")
    (deck / "published.json").write_text(json.dumps({"artifacts": []}), encoding="utf-8")
    assert cli.main(["deck", "hand-merge", "..", "--repo-root", str(deck)]) == 2
    assert "is not a deck slug" in capsys.readouterr().err


@pytest.mark.parametrize("spelling", [["--json"], ["-j"], ["--format", "json"]])
def test_hand_merge_json(deck: Path, tmp_path: Path, monkeypatch, capsys, spelling: list[str]) -> None:
    _flag(tmp_path, monkeypatch, "on")
    cli.main(
        [
            "deck",
            "record-publish",
            SLUG,
            "--artifact",
            "poster",
            "--source",
            SOURCE,
            "--url",
            "https://claude.ai/artifact/a",
            "--version",
            "v1",
            "--repo-root",
            str(deck),
        ]
    )
    capsys.readouterr()
    assert cli.main(["deck", "hand-merge", SLUG, "--repo-root", str(deck), *spelling]) == 0
    report = json.loads(capsys.readouterr().out)
    assert report["artifacts"][0]["state"] == "not-fetched"


def test_hand_merge_with_nothing_recorded(deck: Path, tmp_path: Path, monkeypatch, capsys) -> None:
    _flag(tmp_path, monkeypatch, "on")
    assert cli.main(["deck", "hand-merge", SLUG, "--repo-root", str(deck)]) == 0
    assert "no published artifact recorded" in capsys.readouterr().out


def test_an_unknown_deck_is_exit_two(deck: Path, tmp_path: Path, monkeypatch) -> None:
    _flag(tmp_path, monkeypatch, "on")
    assert cli.main(["deck", "hand-merge", "pyforge-nope", "--repo-root", str(deck)]) == 2


def test_a_corrupt_record_is_exit_one_naming_the_field(deck: Path, tmp_path: Path, monkeypatch, capsys) -> None:
    _flag(tmp_path, monkeypatch, "on")
    (deck / f"presentations/{SLUG}/published.json").write_text(
        json.dumps({"artifacts": [{"name": "poster", "source": SOURCE, "url": "https://claude.ai/artifact/a"}]}),
        encoding="utf-8",
    )
    assert cli.main(["deck", "hand-merge", SLUG, "--repo-root", str(deck)]) == 1
    assert "lacks a version" in capsys.readouterr().err


@pytest.mark.parametrize("verb", ["hand-merge", "record-publish"])
def test_flag_off_lists_the_verb_disabled_and_refuses_with_two(
    deck: Path, tmp_path: Path, monkeypatch, capsys, verb: str
) -> None:
    _flag(tmp_path, monkeypatch, "off")
    assert cli.main(["deck", "--help"]) == 0
    help_text = capsys.readouterr().out
    assert verb in help_text and "disabled: flag pyforge.herald.deck_refresh is off" in help_text
    argv = ["deck", verb, SLUG, "--repo-root", str(deck)]
    if verb == "record-publish":
        argv += ["--artifact", "poster", "--source", SOURCE, "--url", "https://claude.ai/artifact/a", "--version", "v1"]
    assert cli.main(argv) == 2
    assert "pyforge.herald.deck_refresh" in capsys.readouterr().err
    assert not (deck / f"presentations/{SLUG}/published.json").exists()


def test_sync_all_prints_one_published_line_per_recorded_artifact(monkeypatch, capsys, tmp_path: Path) -> None:
    artifact = PublishedArtifact("poster", SOURCE, "https://claude.ai/artifact/abc", "v3")
    report = SyncAllReport(decks=(DeckSyncReport(slug=SLUG, exported=True, published=(artifact,)),))
    monkeypatch.setattr(sync_all_module, "sync_all", lambda **_kwargs: report)
    assert cli.main(["deck", "sync-all", "--repo-root", str(tmp_path)]) == 0
    out = capsys.readouterr().out.splitlines()
    assert out == [f"{SLUG}: exported", "  published: poster version v3 https://claude.ai/artifact/abc"]
