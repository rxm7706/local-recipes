"""``presentations/<slug>/published.json`` and the hand merge (spec-pyforge-herald
CAP-66; herald Story 67.5).

``test_every_tracked_published_record_names_a_url_and_a_version`` is CAP-66's success
clause over the real tree: it fails by name when a deck's ``published.json`` lacks a url
or a version id. The rest pin ``published.py`` over fixtures: a row without a url or a
version is refused by name, ``record_publish`` writes the row the operator's publish
made, and ``changes_since`` lists what changed on each artifact since its recorded
version from files an operator session fetched -- herald never calls claude.ai.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

import pytest

from pyforge.herald import published
from pyforge.herald.errors import DeckUsageError, HeraldError

SLUG = "pyforge-demo"
SOURCE = f"presentations/{SLUG}/project/Demo Infographic standalone.html"


def _repo_root() -> Path:
    return Path(__file__).resolve().parents[6]


def _deck(tmp_path: Path, text: str = "<p>poster</p>\n") -> Path:
    source = tmp_path / SOURCE
    source.parent.mkdir(parents=True)
    source.write_text(text, encoding="utf-8")
    return source


def _row(**overrides: str) -> dict[str, str]:
    row = {"name": "poster", "source": SOURCE, "url": "https://claude.ai/artifact/abc", "version": "v3"}
    row.update(overrides)
    return {k: v for k, v in row.items() if v is not None}


@pytest.mark.live_tree
def test_every_tracked_published_record_names_a_url_and_a_version() -> None:
    for path in sorted((_repo_root() / "presentations").glob("*/published.json")):
        artifacts = published.parse_record(path.read_text(encoding="utf-8"), where=str(path))
        for artifact in artifacts:
            assert artifact.url.strip(), f"{path}: {artifact.name} lacks a url"
            assert artifact.version.strip(), f"{path}: {artifact.name} lacks a version id"
            assert (_repo_root() / artifact.source).is_file(), f"{path}: {artifact.name} names no tracked source"


@pytest.mark.parametrize("field", ["url", "version", "name", "source"])
def test_a_row_without_a_required_field_is_refused_by_name(field: str) -> None:
    row = _row()
    del row[field]
    with pytest.raises(HeraldError, match=f"lacks a {field}"):
        published.parse_record(json.dumps({"artifacts": [row]}), where="published.json")


@pytest.mark.parametrize("field", ["url", "version"])
def test_a_blank_url_or_version_is_refused_by_name(field: str) -> None:
    with pytest.raises(HeraldError, match=f"lacks a {field}"):
        published.parse_record(json.dumps({"artifacts": [_row(**{field: "  "})]}), where="published.json")


@pytest.mark.parametrize(
    ("text", "message"),
    [
        ("not json", "not valid JSON"),
        ("[]", "no 'artifacts' list"),
        ('{"artifacts": [1]}', "is not an object"),
        (json.dumps({"artifacts": [_row(), _row()]}), "twice"),
        (json.dumps({"artifacts": [{**_row(), "sha256": 7}]}), "sha256 is not a string"),
    ],
)
def test_a_malformed_record_is_refused(text: str, message: str) -> None:
    with pytest.raises(HeraldError, match=message):
        published.parse_record(text, where="published.json")


def test_no_record_reads_as_none(tmp_path: Path) -> None:
    _deck(tmp_path)
    assert published.read_record(tmp_path, SLUG) is None
    assert published.changes_since(tmp_path, SLUG, None) == []


def test_record_publish_writes_the_url_version_and_published_hash(tmp_path: Path) -> None:
    source = _deck(tmp_path)
    row = published.record_publish(
        tmp_path, SLUG, name="poster", source=Path(SOURCE), url="https://claude.ai/artifact/abc", version="v3"
    )
    assert row.sha256 == hashlib.sha256(source.read_bytes()).hexdigest()
    on_disk = json.loads(published.record_path(tmp_path, SLUG).read_text(encoding="utf-8"))
    assert on_disk == {"artifacts": [{**_row(), "sha256": row.sha256}]}
    assert published.read_record(tmp_path, SLUG) == (row,)


def test_record_publish_replaces_its_own_row_and_keeps_the_others(tmp_path: Path) -> None:
    _deck(tmp_path)
    exec_summary = tmp_path / f"presentations/{SLUG}/project/Demo - Executive Summary.dc.html"
    exec_summary.write_text("<p>exec</p>", encoding="utf-8")
    published.record_publish(tmp_path, SLUG, name="poster", source=tmp_path / SOURCE, url="https://a", version="v1")
    published.record_publish(tmp_path, SLUG, name="exec", source=exec_summary, url="https://b", version="v1")
    published.record_publish(tmp_path, SLUG, name="poster", source=tmp_path / SOURCE, url="https://a", version="v2")
    record = published.read_record(tmp_path, SLUG)
    assert [(a.name, a.version) for a in record] == [("exec", "v1"), ("poster", "v2")]


@pytest.mark.parametrize(
    ("kwargs", "message"),
    [
        ({"url": " "}, "non-empty url"),
        ({"version": ""}, "non-empty version"),
        ({"source": Path("README.md")}, "is not a source of"),
        ({"source": Path(f"presentations/{SLUG}/project/missing.html")}, "no source"),
    ],
)
def test_record_publish_refuses_a_bad_row_as_a_usage_error(tmp_path: Path, kwargs: dict, message: str) -> None:
    _deck(tmp_path)
    (tmp_path / "README.md").write_text("x", encoding="utf-8")
    args = {"name": "poster", "source": Path(SOURCE), "url": "https://a", "version": "v1", **kwargs}
    with pytest.raises(DeckUsageError, match=message):
        published.record_publish(tmp_path, SLUG, **args)


def test_an_unknown_deck_is_a_usage_error(tmp_path: Path) -> None:
    with pytest.raises(DeckUsageError, match="no deck"):
        published.changes_since(tmp_path, "pyforge-nope", None)
    with pytest.raises(DeckUsageError, match="no deck"):
        published.record_publish(tmp_path, "pyforge-nope", name="p", source=Path("x"), url="u", version="v")


def test_the_hand_merge_lists_each_artifact_unchanged_edited_or_not_fetched(tmp_path: Path) -> None:
    _deck(tmp_path)
    exec_summary = tmp_path / f"presentations/{SLUG}/project/Demo - Executive Summary.dc.html"
    exec_summary.write_text("<p>exec</p>\n", encoding="utf-8")
    deck_md = tmp_path / f"presentations/{SLUG}/src/marp/pyforge-demo-deck-2026-01-01.md"
    deck_md.parent.mkdir(parents=True)
    deck_md.write_text("# deck\n", encoding="utf-8")
    for name, source in (("poster", tmp_path / SOURCE), ("exec", exec_summary), ("deck", deck_md)):
        published.record_publish(
            tmp_path, SLUG, name=name, source=source, url=f"https://claude.ai/{name}", version="v1"
        )
    fetched = tmp_path / "fetched"
    fetched.mkdir()
    (fetched / "poster.html").write_text("<p>poster</p>\n", encoding="utf-8")
    (fetched / "poster.version").write_text("v1\n", encoding="utf-8")
    (fetched / "exec.html").write_text("<p>exec, edited on the artifact</p>\n", encoding="utf-8")
    (fetched / "exec.version").write_text("v2\n", encoding="utf-8")

    changes = {c.name: c for c in published.changes_since(tmp_path, SLUG, fetched)}

    assert changes["poster"].state == "unchanged"
    assert changes["poster"].fetched_version == "v1"
    assert changes["exec"].state == "edited"
    assert changes["exec"].fetched_version == "v2"
    assert "-<p>exec</p>" in changes["exec"].diff and "+<p>exec, edited on the artifact</p>" in changes["exec"].diff
    assert changes["deck"].state == "not-fetched"
    assert changes["deck"].to_dict()["url"] == "https://claude.ai/deck"


def test_a_long_diff_is_cut_with_a_count(tmp_path: Path) -> None:
    _deck(tmp_path, "".join(f"line {i}\n" for i in range(600)))
    published.record_publish(tmp_path, SLUG, name="poster", source=tmp_path / SOURCE, url="https://a", version="v1")
    fetched = tmp_path / "fetched"
    fetched.mkdir()
    (fetched / "poster.html").write_text("".join(f"edited {i}\n" for i in range(600)), encoding="utf-8")
    (change,) = published.changes_since(tmp_path, SLUG, fetched)
    assert change.state == "edited"
    assert change.diff.splitlines()[-1].endswith("more diff line(s)")


def test_a_row_without_a_recorded_hash_compares_against_the_repository_source(tmp_path: Path) -> None:
    _deck(tmp_path)
    published.record_path(tmp_path, SLUG).write_text(json.dumps({"artifacts": [_row()]}), encoding="utf-8")
    fetched = tmp_path / "fetched"
    fetched.mkdir()
    (fetched / "poster.html").write_text("<p>poster</p>\n", encoding="utf-8")
    assert [c.state for c in published.changes_since(tmp_path, SLUG, fetched)] == ["unchanged"]


def test_an_unreadable_record_is_a_herald_error(tmp_path: Path) -> None:
    _deck(tmp_path)
    published.record_path(tmp_path, SLUG).mkdir()
    with pytest.raises(HeraldError, match="could not be read"):
        published.read_record(tmp_path, SLUG)
