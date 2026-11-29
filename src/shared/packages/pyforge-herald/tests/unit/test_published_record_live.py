"""The tree's own ``presentations/<slug>/published.json`` records (spec-pyforge-herald CAP-66;
herald Stories 67.5 and 68.1).

``test_every_tracked_published_record_names_a_url_and_a_version`` is CAP-66's success
clause over the real tree: it fails by name when a deck's ``published.json`` lacks a url
or a version id, records a url ``published.check_url`` refuses, or names a source the tree
does not hold; planted records prove that check fails by name.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from pyforge.herald import published
from pyforge.herald.errors import DeckUsageError, HeraldError

# Story 52.1 (spec-pyforge-steward:CAP-175): this module reads the live tree outside its package, so it runs in the
# station's live-tree half (pyforge-<station>-live-test) and fires on what it reads, not on every edit of the package.
pytestmark = pytest.mark.live_tree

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
    """The live check above reads whatever records the tree holds (the ten posters since herald
    Story 68.1); these planted records prove the same check fails by name."""
    _deck(tmp_path)
    published.record_path(tmp_path, SLUG).write_text(json.dumps({"artifacts": [_row(**row)]}), encoding="utf-8")
    read, problems = record_problems(tmp_path)
    assert read == 1
    assert len(problems) == 1 and named in problems[0], problems


def test_the_tracked_record_check_passes_a_good_planted_record(tmp_path: Path) -> None:
    _deck(tmp_path)
    published.record_path(tmp_path, SLUG).write_text(json.dumps({"artifacts": [_row()]}), encoding="utf-8")
    assert record_problems(tmp_path) == (1, [])
