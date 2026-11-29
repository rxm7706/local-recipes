"""Story 69.2 (spec-pyforge-herald CAP-67): the Pages build reads each gallery poster's history from git.

``docs-site/src/lib/poster-history.ts`` lists every commit that changed a poster (``git log --follow``, renames
included, newest first) with the poster's path at that commit, and writes each version's twin from
``git show <commit>:<path>`` with the one change a twin gets, its font links vendored (AD-21). These tests plant a
repository and hold the module to git itself, through node alone (no ``node_modules``):

* the versions are exactly ``git log --follow --format=%H%x09%cs%x09%s``'s commits, in its order, each with its path at
  that commit (the older name before the rename), its page and twin names and its download name;
* each version's twin is ``git show`` changed only in its font links (the retired assembler's vendoring-only oracle);
* a shallow clone is refused, naming CAP-67 and the full-history checkout; a blobless (partial) clone, the checkout
  CI makes, is not shallow, and each version's blob comes from its promisor remote;
* the follow stops where git's rename guess leaves the deck: a poster moved in from another deck lists only its
  versions inside its own deck (the CLI's ``same_output``);
* a path git would C-quote (a ``"``, here with spaces) is read NUL-separated, so its versions and twins are git's own;
* a Google Fonts link inside a bundled page's JSON-escaped template is dropped like the plain form (an older warden
  poster carries one), and a poster without one is unchanged by the escaped rule;
* ``pages-check`` holds the History pages to their flag: off, any of them is a finding; on, an infographic's page
  without its History page is.

The built site's History pages over the tracked tree (the genesis poster) are judged in ``test_one_generator.py``.
"""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

import pytest
from pages_astro import DOCS_SITE, POSTER, font_vendoring_only, needs_node, pages_check, ts, write

# This module reads docs-site/ outside its package (the module under test), so it runs in the station's live-tree half
# (steward Story 124.2, spec-pyforge-steward:CAP-175).
pytestmark = [pytest.mark.live_tree, needs_node]

POSTER_HISTORY_TS = DOCS_SITE / "src" / "lib" / "poster-history.ts"
HERALD_PAGES_TS = DOCS_SITE / "src" / "lib" / "herald-pages.ts"
OLD = "presentations/fx/project/Old Infographic standalone.html"
NEW = "presentations/fx/project/Fx Infographic standalone.html"


def _git_env(date: str | None = None) -> dict[str, str]:
    """This process's environment without a hook's ``GIT_*`` variables, with a commit's dates when given."""
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    if date:
        env |= {"GIT_AUTHOR_DATE": f"{date}T12:00:00Z", "GIT_COMMITTER_DATE": f"{date}T12:00:00Z"}
    return env


def _git(repo: Path, *args: str, date: str | None = None) -> str:
    done = subprocess.run(
        ["git", "-c", "core.fsmonitor=false", "-c", "user.name=fx", "-c", "user.email=fx@example.invalid", *args],
        cwd=repo,
        env=_git_env(date),
        capture_output=True,
        text=True,
        check=True,
    )
    return done.stdout


def _poster(title: str, body: str) -> str:
    return POSTER.format(title=title, body=body * 40)


@pytest.fixture
def planted(tmp_path: Path) -> Path:
    """A poster added, changed, renamed with a change, left alone by one commit, and changed again."""
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "-q", "-b", "main")
    write(repo / OLD, _poster("Fx", "first version. "))
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "fx: the first poster", date="2026-01-01")
    write(repo / OLD, _poster("Fx", "second version. "))
    _git(repo, "commit", "-q", "-am", "fx: the second poster", date="2026-01-02")
    _git(repo, "mv", OLD, NEW)
    write(repo / NEW, _poster("Fx", "second version. ") + "<!-- renamed -->\n")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "fx: the poster renamed", date="2026-01-03")
    write(repo / "README.md", "an unrelated change\n")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "an unrelated commit", date="2026-01-04")
    write(repo / NEW, _poster("Fx", "fourth version. "))
    _git(repo, "commit", "-q", "-am", "fx: the fourth poster", date="2026-01-05")
    return repo


def _log_follow(repo: Path, path: str) -> list[tuple[str, str, str]]:
    """The brief's oracle: ``git log --follow --format=%H%x09%cs%x09%s -- <poster>``, newest first."""
    out = _git(repo, "log", "--follow", "--format=%H%x09%cs%x09%s", "--", path)
    return [tuple(line.split("\t", 2)) for line in out.splitlines() if line]  # type: ignore[misc]


def _versions(repo: Path, source: str, slug: str) -> list[dict]:
    result = ts(
        POSTER_HISTORY_TS,
        "return m.posterVersions(inp.repo, inp.source, inp.slug);",
        repo=str(repo),
        source=source,
        slug=slug,
    )
    assert isinstance(result, list), result
    return result


def test_the_versions_are_git_log_follow_with_each_commits_path(planted: Path) -> None:
    expected = _log_follow(planted, NEW)
    assert [subject for _, _, subject in expected] == [
        "fx: the fourth poster",
        "fx: the poster renamed",
        "fx: the second poster",
        "fx: the first poster",
    ]
    versions = _versions(planted, NEW, "fx")
    assert [(v["sha"], v["date"], v["subject"]) for v in versions] == expected
    assert [v["path"] for v in versions] == [NEW, NEW, OLD, OLD]
    for version in versions:
        stem = f"{version['date']}-{version['sha'][:10]}"
        assert version["sha10"] == version["sha"][:10]
        assert version["file"] == f"{stem}.html"
        assert version["twin"] == f"twins/infographics/history/fx/{stem}.html"
        name = Path(version["path"]).stem
        assert version["downloadName"] == f"{name} {version['date']} {version['sha10']}.html"


def test_each_version_twin_is_git_show_with_only_its_font_links_vendored(planted: Path) -> None:
    for version in _versions(planted, NEW, "fx"):
        committed = subprocess.run(
            ["git", "-c", "core.fsmonitor=false", "show", f"{version['sha']}:{version['path']}"],
            cwd=planted,
            env=_git_env(),
            capture_output=True,
            check=True,
        ).stdout
        twin = ts(POSTER_HISTORY_TS, "return m.versionTwin(inp.repo, inp.version);", repo=str(planted), version=version)
        assert isinstance(twin, str), twin
        published = twin.encode("utf-8")
        assert font_vendoring_only(published, committed) == [], version["file"]
        assert b"fonts.googleapis.com" in committed and b"fonts.googleapis.com" not in published
        assert b'<link rel="stylesheet" href="../../../../fonts.css">' in published


def test_a_shallow_clone_is_refused_naming_the_full_history(planted: Path, tmp_path: Path) -> None:
    shallow = tmp_path / "shallow"
    subprocess.run(
        ["git", "clone", "-q", "--depth", "1", planted.as_uri(), str(shallow)],
        env=_git_env(),
        capture_output=True,
        check=True,
    )
    infographics = [{"source": NEW, "title": "Fx", "outName": "fx.html"}]
    result = ts(
        POSTER_HISTORY_TS,
        "return m.posterHistories(inp.infographics, inp.repo);",
        infographics=infographics,
        repo=str(shallow),
    )
    assert isinstance(result, dict) and result.get("error") == "Error", result
    assert "shallow clone" in result["message"] and "CAP-67" in result["message"]
    assert "fetch-depth: 0" in result["message"]
    whole = ts(
        POSTER_HISTORY_TS,
        "return m.posterHistories(inp.infographics, inp.repo);",
        infographics=infographics,
        repo=str(planted),
    )
    assert isinstance(whole, list) and len(whole) == 1, whole
    assert whole[0]["slug"] == "fx" and len(whole[0]["versions"]) == 4
    assert whole[0]["commitsUrl"].endswith("/commits/main/presentations/fx/project/Fx%20Infographic%20standalone.html")


def test_a_blobless_clone_is_not_shallow_and_lists_and_writes_every_version(planted: Path, tmp_path: Path) -> None:
    """CI checks out every commit and tree and no blob (``fetch-depth: 0``, ``filter: blob:none``): the build reads it as
    whole history, and ``git show`` fetches each older version's blob from the promisor remote."""
    _git(planted, "config", "uploadpack.allowFilter", "true")
    blobless = tmp_path / "blobless"
    subprocess.run(
        ["git", "clone", "-q", "--filter=blob:none", "--no-local", planted.as_uri(), str(blobless)],
        env=_git_env(),
        capture_output=True,
        check=True,
    )
    assert _git(blobless, "rev-parse", "--is-shallow-repository").strip() == "false"
    missing = _git(blobless, "rev-list", "--objects", "--all", "--missing=print")
    assert [line for line in missing.splitlines() if line.startswith("?")], "the clone fetched every blob"
    infographics = [{"source": NEW, "title": "Fx", "outName": "fx.html"}]
    result = ts(
        POSTER_HISTORY_TS,
        "return m.posterHistories(inp.infographics, inp.repo);",
        infographics=infographics,
        repo=str(blobless),
    )
    assert isinstance(result, list) and len(result) == 1, result
    assert result[0]["versions"] == _versions(planted, NEW, "fx")
    for version in result[0]["versions"]:
        twin = ts(
            POSTER_HISTORY_TS, "return m.versionTwin(inp.repo, inp.version);", repo=str(blobless), version=version
        )
        assert isinstance(twin, str) and b"fonts.googleapis.com" not in twin.encode("utf-8"), version["file"]


DECK_A = "presentations/da/project/Da Infographic standalone.html"
DECK_B = "presentations/db/project/Db Infographic standalone.html"


def test_a_poster_moved_in_from_another_deck_lists_only_its_versions_in_its_own_deck(tmp_path: Path) -> None:
    """``git mv`` from deck A's folder to deck B's: git's ``--follow`` carries B's log into A's versions, the build
    stops where the path leaves B's folder, so B's History page lists the move and what came after, none of A's."""
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "-q", "-b", "main")
    write(repo / DECK_A, _poster("Da", "deck a first. "))
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "da: the first poster", date="2026-02-01")
    write(repo / DECK_A, _poster("Da", "deck a second. "))
    _git(repo, "commit", "-q", "-am", "da: the second poster", date="2026-02-02")
    (repo / DECK_B).parent.mkdir(parents=True)
    _git(repo, "mv", DECK_A, DECK_B)
    _git(repo, "commit", "-q", "-m", "db: the poster moved in", date="2026-02-03")
    write(repo / DECK_B, _poster("Db", "deck b own. "))
    _git(repo, "commit", "-q", "-am", "db: its own poster", date="2026-02-04")
    followed = _log_follow(repo, DECK_B)
    assert [subject for _, _, subject in followed] == [
        "db: its own poster",
        "db: the poster moved in",
        "da: the second poster",
        "da: the first poster",
    ]
    versions = _versions(repo, DECK_B, "db")
    assert [(v["sha"], v["date"], v["subject"]) for v in versions] == followed[:2]
    assert [v["path"] for v in versions] == [DECK_B, DECK_B]


#: A poster name git C-quotes in a log without ``-z`` (``"Fq \"quoted\" Infographic standalone.html"``).
QUOTED = 'presentations/fq/project/Fq "quoted" Infographic standalone.html'
UNQUOTED = "presentations/fq/project/Fq Infographic standalone.html"


@pytest.mark.skipif(sys.platform == "win32", reason='a " is no legal Windows file name')
def test_a_path_git_would_quote_is_read_whole(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "-q", "-b", "main")
    write(repo / UNQUOTED, _poster("Fq", "first. "))
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "fq: the first poster", date="2026-03-01")
    _git(repo, "mv", UNQUOTED, QUOTED)
    _git(repo, "commit", "-q", "-m", "fq: renamed with a quote", date="2026-03-02")
    write(repo / QUOTED, _poster("Fq", "third. "))
    _git(repo, "commit", "-q", "-am", "fq: the third poster", date="2026-03-03")
    assert '\\"quoted\\"' in _git(repo, "log", "--name-status", "--format=", "-1")  # git quotes it without -z
    versions = _versions(repo, QUOTED, "fq")
    assert [(v["sha"], v["date"], v["subject"]) for v in versions] == _log_follow(repo, QUOTED)
    assert [v["path"] for v in versions] == [QUOTED, QUOTED, UNQUOTED]
    assert versions[0]["downloadName"] == f'Fq "quoted" Infographic standalone 2026-03-03 {versions[0]["sha10"]}.html'
    for version in versions:
        committed = subprocess.run(
            ["git", "-c", "core.fsmonitor=false", "show", f"{version['sha']}:{version['path']}"],
            cwd=repo,
            env=_git_env(),
            capture_output=True,
            check=True,
        ).stdout
        twin = ts(POSTER_HISTORY_TS, "return m.versionTwin(inp.repo, inp.version);", repo=str(repo), version=version)
        assert isinstance(twin, str), twin
        assert font_vendoring_only(twin.encode("utf-8"), committed) == [], version["file"]


#: An older poster's bundler export carries its template as a JSON string, the font links escaped inside it.
_BUNDLED = (
    '<!DOCTYPE html>\n<html>\n<head>\n<meta charset="utf-8"><title>Bundled</title>\n</head><body>\n'
    '<script type="__bundler/template">"<head>\\n<link rel=\\"preconnect\\" href=\\"https://fonts.googleapis.com\\">\\n'
    '<link rel=\\"preconnect\\" href=\\"https://fonts.gstatic.com\\" crossorigin=\\"\\">\\n<style>p{}</style>"</script>\n'
    "</body></html>\n"
)


def test_a_bundled_templates_escaped_font_links_are_dropped_and_nothing_else() -> None:
    out = ts(HERALD_PAGES_TS, "return m.vendorFontLinks(inp.html, 'fonts.css');", html=_BUNDLED)
    assert isinstance(out, str), out
    assert "fonts.googleapis" not in out and "fonts.gstatic" not in out
    assert out == _BUNDLED.replace(
        '<link rel=\\"preconnect\\" href=\\"https://fonts.googleapis.com\\">\\n'
        '<link rel=\\"preconnect\\" href=\\"https://fonts.gstatic.com\\" crossorigin=\\"\\">\\n',
        "",
    ).replace("<head>\n", '<head>\n<link rel="stylesheet" href="fonts.css">\n\n', 1)
    plain = _poster("Plain", "unchanged by the escaped rule. ")
    vendored = ts(HERALD_PAGES_TS, "return m.vendorFontLinks(inp.html, '../fonts.css');", html=plain)
    assert isinstance(vendored, str)
    assert font_vendoring_only(vendored.encode(), plain.encode()) == []


def _history_findings(root: Path, env: dict[str, str]) -> list[str]:
    return [line for line in pages_check(root, env=env, origins=False) if "deck_history" in line]


def test_pages_check_holds_the_history_pages_to_their_flag(tmp_path: Path) -> None:
    site = tmp_path / "site"
    write(site / "herald/infographics/index.html", "<!doctype html><title>Gallery</title>\n")
    write(site / "herald/infographics/fx.html", "<!doctype html><title>Fx</title>\n")
    assert _history_findings(site, {"PYFORGE_DECK_HISTORY": "0"}) == []
    assert _history_findings(site, {"PYFORGE_DECK_HISTORY": "1"}) == [
        "pyforge.herald.deck_history is on but herald/infographics/history/fx/index.html is missing"
    ]
    write(site / "herald/twins/infographics/history/fx/2026-01-01-0123456789.html", "<p>a version</p>\n")
    assert _history_findings(site, {"PYFORGE_DECK_HISTORY": "0"}) == [
        "herald/infographics/history/ or herald/twins/infographics/history/ exists in the artifact but "
        "pyforge.herald.deck_history is off"
    ]
    write(site / "herald/infographics/history/fx/index.html", "<!doctype html><title>Fx history</title>\n")
    assert _history_findings(site, {"PYFORGE_DECK_HISTORY": "1"}) == []
