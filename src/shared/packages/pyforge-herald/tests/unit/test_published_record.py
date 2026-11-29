"""``presentations/<slug>/published.json`` and the hand merge (spec-pyforge-herald
CAP-66; herald Story 67.5).

``test_every_tracked_published_record_names_a_url_and_a_version`` is CAP-66's success
clause over the real tree: it fails by name when a deck's ``published.json`` lacks a url
or a version id, or records a url ``published.check_url`` refuses; planted records prove
that check fails by name. The rest pin ``published.py`` over fixtures: a row without a url or a
version is refused by name, ``record_publish`` writes the row the operator's publish
made, and ``changes_since`` lists what changed on each artifact since its recorded
version from files an operator session fetched -- herald never calls claude.ai.
"""

from __future__ import annotations

import hashlib
import json
import re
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


def record_problems(root: Path) -> tuple[int, list[str]]:
    """``(records read, problems)`` over every ``presentations/*/published.json`` under
    ``root``: a record that does not parse (a row without a url or a version id among the
    causes), a url ``published.check_url`` refuses, or a source the tree does not hold."""
    problems: list[str] = []
    paths = sorted((root / "presentations").glob("*/published.json"))
    for path in paths:
        try:
            artifacts = published.parse_record(path.read_text(encoding="utf-8"), where=str(path))
        except HeraldError as exc:
            problems.append(str(exc))
            continue
        for artifact in artifacts:
            try:
                published.check_url(artifact.url)
            except DeckUsageError as exc:
                problems.append(f"{path}: {artifact.name}: {exc}")
            if not (root / artifact.source).is_file():
                problems.append(f"{path}: {artifact.name} names no tracked source")
    return len(paths), problems


@pytest.mark.live_tree
def test_every_tracked_published_record_names_a_url_and_a_version() -> None:
    _read, problems = record_problems(_repo_root())
    assert problems == []


@pytest.mark.parametrize(
    ("row", "named"),
    [
        ({"url": None}, "lacks a url"),
        ({"version": " "}, "lacks a version"),
        ({"url": "https://claude.ai/artifact/abc?token=s3cret"}, "query string or a fragment"),
        ({"url": "https://claude.ai/artifact/abc\ntoken"}, "whitespace or a control character"),
        ({"source": f"presentations/{SLUG}/project/gone.html"}, "names no tracked source"),
        ({"name": "poster/../../x"}, "is not lowercase letters, digits and -"),
    ],
)
def test_the_tracked_record_check_fails_by_name_on_a_planted_record(tmp_path: Path, row: dict, named: str) -> None:
    """The live check above reads whatever records the tree holds (none, until the operator's
    first record-publish); these planted records prove the same check fails by name."""
    _deck(tmp_path)
    published.record_path(tmp_path, SLUG).write_text(json.dumps({"artifacts": [_row(**row)]}), encoding="utf-8")
    read, problems = record_problems(tmp_path)
    assert read == 1
    assert len(problems) == 1 and named in problems[0], problems


def test_the_tracked_record_check_passes_a_good_planted_record(tmp_path: Path) -> None:
    _deck(tmp_path)
    published.record_path(tmp_path, SLUG).write_text(json.dumps({"artifacts": [_row()]}), encoding="utf-8")
    assert record_problems(tmp_path) == (1, [])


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
    published.record_publish(
        tmp_path, SLUG, name="poster", source=tmp_path / SOURCE, url="https://claude.ai/artifact/a", version="v1"
    )
    published.record_publish(
        tmp_path, SLUG, name="exec", source=exec_summary, url="https://claude.ai/artifact/b", version="v1"
    )
    published.record_publish(
        tmp_path, SLUG, name="poster", source=tmp_path / SOURCE, url="https://claude.ai/artifact/a", version="v2"
    )
    record = published.read_record(tmp_path, SLUG)
    assert [(a.name, a.version) for a in record] == [("exec", "v1"), ("poster", "v2")]


@pytest.mark.parametrize(
    ("kwargs", "message"),
    [
        ({"url": " "}, "non-empty url"),
        ({"url": "https://claude.ai/artifact/abc?share=tok3n"}, "query string or a fragment"),
        ({"url": "https://claude.ai/artifact/abc?"}, "query string or a fragment"),
        ({"url": "https://claude.ai/artifact/abc#tok3n"}, "query string or a fragment"),
        ({"url": "http://claude.ai/artifact/abc"}, "https://claude.ai/<path>"),
        ({"url": "https://claude.ai.evil.example/artifact/abc"}, "https://claude.ai/<path>"),
        ({"url": "https://user:tok3n@claude.ai/artifact/abc"}, "no credentials"),
        ({"url": "https://claude.ai:8443/artifact/abc"}, "no port"),
        ({"url": "https://claude.ai"}, "the path made of"),
        ({"url": "https://claude.ai/"}, "the path made of"),
        ({"url": "https://claude.ai/artifact/a%3Ftoken"}, "the path made of"),
        ({"url": "https://claude.ai/artifact/a b"}, "whitespace or a control character"),
        ({"url": "javascript:alert(1)"}, "https://claude.ai/<path>"),
        ({"version": ""}, "is not a version id"),
        ({"version": "v1\x1b[31mRED"}, "is not a version id"),
        ({"version": "v1\ntoken=s3cret"}, "is not a version id"),
        ({"version": " v1"}, "is not a version id"),
        ({"version": "v" * 129}, "is not a version id"),
        ({"source": Path("README.md")}, "is not a source of"),
        ({"source": Path(f"presentations/{SLUG}/project/missing.html")}, "no source"),
    ],
)
def test_record_publish_refuses_a_bad_row_as_a_usage_error(tmp_path: Path, kwargs: dict, message: str) -> None:
    _deck(tmp_path)
    (tmp_path / "README.md").write_text("x", encoding="utf-8")
    args = {"name": "poster", "source": Path(SOURCE), "url": "https://claude.ai/artifact/a", "version": "v1", **kwargs}
    with pytest.raises(DeckUsageError, match=re.escape(message)):
        published.record_publish(tmp_path, SLUG, **args)
    assert not published.record_path(tmp_path, SLUG).exists()


@pytest.mark.parametrize(
    "url",
    [
        "https://claude.ai/artifact/abc\ntoken",
        "https://claude.ai/artifact/abc\ttoken",
        "https://claude.ai/artifact/abc\rtoken",
        "https://claude.ai/artifact/abc\n",
        " https://claude.ai/artifact/abc",
        "https://claude.ai/artifact/abc ",
        "\x01https://claude.ai/artifact/abc",
        "https://claude.ai/artifact/abc\x00",
        "https://claude.ai/artifact/abc\x7f",
        "https://claude.ai/artifact/abc\u2028",
        "https://claude.ai/artifact/abc\u200b",
    ],
)
def test_a_url_with_whitespace_or_a_control_character_is_refused(tmp_path: Path, url: str) -> None:
    """``urlsplit`` drops a tab, a newline or a carriage return anywhere (and leading
    control characters) before it parses, so the parts ``check_url`` judged were not the
    text it wrote: the raw text is checked first, surrounding characters included."""
    _deck(tmp_path)
    with pytest.raises(DeckUsageError, match="whitespace or a control character"):
        published.record_publish(tmp_path, SLUG, name="poster", source=Path(SOURCE), url=url, version="v1")
    assert not published.record_path(tmp_path, SLUG).exists()


def test_the_url_written_is_exactly_the_text_check_url_validated(tmp_path: Path) -> None:
    _deck(tmp_path)
    url = "https://claude.ai/code/artifact/0f-9a/"
    assert published.check_url(url) == url
    row = published.record_publish(tmp_path, SLUG, name="poster", source=Path(SOURCE), url=url, version="v1")
    assert row.url == url
    on_disk = json.loads(published.record_path(tmp_path, SLUG).read_text(encoding="utf-8"))
    assert on_disk["artifacts"][0]["url"] == url


@pytest.mark.parametrize(
    "slug", ["..", ".", "", "a/b", "../pyforge-demo", "pyforge-demo/..", "_design-systems", " pyforge-demo", "x\n"]
)
def test_a_slug_that_is_not_one_deck_directory_is_refused(tmp_path: Path, slug: str) -> None:
    """A slug of ``..`` once wrote ``<root>/published.json``: a slug is one directory name
    under ``presentations/``, checked before any path is built from it."""
    _deck(tmp_path)
    (tmp_path / "presentations" / "_design-systems").mkdir()
    (tmp_path / "presentations" / "README.md").write_text("x", encoding="utf-8")
    with pytest.raises(DeckUsageError, match="is not a deck slug"):
        published.record_publish(
            tmp_path,
            slug,
            name="poster",
            source=Path("presentations/README.md"),
            url="https://claude.ai/artifact/abc",
            version="v1",
        )
    with pytest.raises(DeckUsageError, match="is not a deck slug"):
        published.changes_since(tmp_path, slug, None)
    with pytest.raises(DeckUsageError, match="is not a deck slug"):
        published.read_record(tmp_path, slug)
    assert not list(tmp_path.rglob(published.PUBLISHED_FILE))


@pytest.mark.parametrize(
    "name", ["poster/../../x", "../x", "x/y", "..", ".", "", " poster", "Poster", "-poster", "poster.html", "p\n"]
)
def test_an_artifact_name_that_is_not_safe_is_refused(tmp_path: Path, name: str) -> None:
    """The name later names the fetched copy the hand merge reads (``<dir>/<name><suffix>``),
    so it is lowercase letters, digits and ``-`` only."""
    _deck(tmp_path)
    with pytest.raises(DeckUsageError, match="is not an artifact name"):
        published.record_publish(
            tmp_path, SLUG, name=name, source=Path(SOURCE), url="https://claude.ai/artifact/abc", version="v1"
        )
    assert not published.record_path(tmp_path, SLUG).exists()


@pytest.mark.parametrize("name", ["poster/../../x", "../x", "Poster"])
def test_a_record_naming_an_unsafe_artifact_is_refused_before_a_fetched_file_is_read(tmp_path: Path, name: str) -> None:
    _deck(tmp_path)
    published.record_path(tmp_path, SLUG).write_text(json.dumps({"artifacts": [_row(name=name)]}), encoding="utf-8")
    fetched = tmp_path / "fetched"
    fetched.mkdir()
    with pytest.raises(HeraldError, match="is not lowercase letters, digits and -"):
        published.changes_since(tmp_path, SLUG, fetched)


def test_a_record_naming_a_source_outside_the_deck_is_refused(tmp_path: Path) -> None:
    """The hand merge diffs the recorded source: a hand-edited record cannot point it at a
    file outside ``presentations/<slug>/``."""
    _deck(tmp_path)
    (tmp_path / "secret.txt").write_text("s3cret\n", encoding="utf-8")
    row = _row(source=f"presentations/{SLUG}/../../secret.txt")
    published.record_path(tmp_path, SLUG).write_text(json.dumps({"artifacts": [row]}), encoding="utf-8")
    fetched = tmp_path / "fetched"
    fetched.mkdir()
    (fetched / "poster.txt").write_text("other\n", encoding="utf-8")
    with pytest.raises(HeraldError, match="names a source outside") as caught:
        published.changes_since(tmp_path, SLUG, fetched)
    assert "s3cret" not in str(caught.value)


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
    published.record_publish(
        tmp_path, SLUG, name="poster", source=tmp_path / SOURCE, url="https://claude.ai/artifact/a", version="v1"
    )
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


def test_a_symlinked_deck_directory_is_refused_and_nothing_outside_is_written(tmp_path: Path) -> None:
    """A deck directory that is a symbolic link (git tracks them) is never followed: record-publish
    refuses it (exit 2) and writes nothing where it points, and the hand merge refuses it too."""
    outside = tmp_path / "outside"
    (outside / "project").mkdir(parents=True)
    (outside / "project" / "Demo Infographic standalone.html").write_text("<p>x</p>\n", encoding="utf-8")
    (outside / "secret.txt").write_text("s3cret\n", encoding="utf-8")
    (tmp_path / "presentations").mkdir()
    (tmp_path / "presentations" / "pyforge-evil").symlink_to(outside, target_is_directory=True)
    with pytest.raises(DeckUsageError, match="symbolic link"):
        published.record_publish(
            tmp_path,
            "pyforge-evil",
            name="poster",
            source=Path("presentations/pyforge-evil/project/Demo Infographic standalone.html"),
            url="https://claude.ai/artifact/a",
            version="v1",
        )
    assert not (outside / published.PUBLISHED_FILE).exists()
    (outside / published.PUBLISHED_FILE).write_text(
        '{"artifacts": [{"name": "secret", "source": "presentations/pyforge-evil/secret.txt", '
        '"url": "https://claude.ai/artifact/a", "version": "v1"}]}\n',
        encoding="utf-8",
    )
    with pytest.raises(DeckUsageError, match="symbolic link"):
        published.changes_since(tmp_path, "pyforge-evil", tmp_path)
