"""Herald's outputs state the present (HERALD-CAP-65, HERALD-CAP-8, HERALD-CAP-14; herald
Story 67.7).

Every station deck's text surfaces (its project pages, Marp sources and narration
extracts, the React deck's slide fragments) and every herald docs page CAP-65 names are
held to the present-tense rule. The tests fail by name on:

* ``history-marker`` -- a Story, Epic or pull-request id, or a ``YYYY-MM-DD`` date in
  running text that is not a marked fact;
* ``history-section`` -- a seed, programs-shipped or receipts section (CAP-8: Act VI
  holds now / next / later and the creed).

The roadmap is the one exemption (``EXEMPT``): its progression is the history it
exists to show (CAP-65). Story 77.2 drops ``retired-cap`` from this test; the currency
check still holds that rule. The marker rule is the currency check's own
(``scripts/deck_currency.py``, CAP-66); the section rule is this test's.

A deck not yet refreshed is a strict ``xfail`` naming the Story that refreshes it
(``NOT_YET_REFRESHED``): when that Story makes the deck state the present, the mark
must leave in the same change (a strict ``xfail`` that passes is a failure), and none
remains when Epic 67 is done.
"""

from __future__ import annotations

import importlib.util
import re
import shutil
import sys
from collections.abc import Iterable
from pathlib import Path
from types import ModuleType

import pytest

# Story 52.1 (STEWRD-CAP-175): this module reads the live tree outside its package, so it runs in the
# station's live-tree half (pyforge-<station>-live-test) and fires on what it reads, not on every edit of the package.
pytestmark = pytest.mark.live_tree

STATION_DECKS = (
    "pyforge-atlas",
    "pyforge-doctor",
    "pyforge-genesis",
    "pyforge-governed-analytics",
    "pyforge-herald",
    "pyforge-marshal",
    "pyforge-mason",
    "pyforge-scribe",
    "pyforge-steward",
    "pyforge-unifying-strategy",
    "pyforge-warden",
)
HERALD_DOCS = "herald-docs"

NOT_YET_REFRESHED: dict[str, str] = {}
"""Each surface group not yet refreshed, with the Story whose refresh removes its mark."""

EXEMPT = ("docs/reference/roadmap.md",)
"""The roadmap's progression is the one stated exception (CAP-65)."""

RULES = frozenset({"history-marker"})

_HEADING = re.compile(
    r"<h[1-6]\b[^>]*>(?P<html>.*?)</h[1-6]>|^[ \t]{0,3}#{1,6}[ \t]+(?P<md>[^\n]+)$|\bdata-label=\"(?P<label>[^\"]+)\"",
    re.IGNORECASE | re.MULTILINE | re.DOTALL,
)
_HISTORY_SECTION = re.compile(r"\bseed\b|\bprograms?\s+shipped\b|\breceipts?\b", re.IGNORECASE)
_TAG = re.compile(r"<[^>]+>")


def _repo_root() -> Path:
    return Path(__file__).resolve().parents[6]


def _currency() -> ModuleType:
    """``scripts/deck_currency.py``, loaded by path (``scripts/`` is no package)."""
    name = "_herald_deck_history_currency"
    if name in sys.modules:
        return sys.modules[name]
    spec = importlib.util.spec_from_file_location(name, _repo_root() / "scripts" / "deck_currency.py")
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def history_sections(rel: str, text: str) -> list[str]:
    """``rel:line: <heading>`` for each heading (an HTML ``<h1>``-``<h6>``, a Markdown
    heading or a slide's ``data-label``) that names a seed, programs shipped or receipts."""
    found: list[str] = []
    for match in _HEADING.finditer(text):
        heading = next(g for g in (match.group("html"), match.group("md"), match.group("label")) if g is not None)
        heading = " ".join(_TAG.sub(" ", heading).split())
        if _HISTORY_SECTION.search(heading):
            line = text.count("\n", 0, match.start()) + 1
            found.append(f"{rel}:{line}: history-section: {heading}")
    return found


def violations(root: Path, group: str) -> list[str]:
    """Every present-tense violation on one surface group (a station deck, or
    ``herald-docs``): the currency check's ``history-marker`` findings, then this
    test's ``history-section`` findings, the roadmap exempt. Story 77.2: the live
    roadmap page is ``scripts/docs_roadmap.py --render``, not a stale tracked file."""
    currency = _currency()
    report = currency.judge(root, [group])
    out = [
        f"{f['surface']}:{f['line']}: {f['rule']}: {f['detail']}"
        for f in report["findings"]
        if f["deck"] == group and f["rule"] in RULES and f["surface"] not in EXEMPT
    ]
    tree = currency.Tree(root)
    surfaces: Iterable[str] = (
        [rel for rel in currency.HERALD_PAGES if rel in tree.files]
        if group == HERALD_DOCS
        else currency.deck_surfaces(tree, group)
    )
    for rel in surfaces:
        if rel in EXEMPT:
            continue
        text = tree.text(rel)
        if text is not None:
            out.extend(history_sections(rel, text))
    return out


def _cases() -> list[object]:
    cases = []
    for group in (*STATION_DECKS, HERALD_DOCS):
        marks = []
        if group in NOT_YET_REFRESHED:
            marks.append(pytest.mark.xfail(strict=True, reason=f"not yet refreshed: {NOT_YET_REFRESHED[group]}"))
        cases.append(pytest.param(group, marks=marks, id=group))
    return cases


@pytest.mark.parametrize("group", _cases())
def test_the_surface_group_states_the_present(group: str) -> None:
    found = violations(_repo_root(), group)
    assert not found, f"{group} tells history ({len(found)} finding(s)):\n" + "\n".join(found[:40])


def test_every_station_deck_is_held() -> None:
    """The eleven decks of the family are exactly the ``presentations/pyforge-*`` decks."""
    on_disk = sorted(p.name for p in (_repo_root() / "presentations").glob("pyforge-*") if p.is_dir())
    assert on_disk == sorted(STATION_DECKS)


def test_every_xfail_names_its_story() -> None:
    assert set(NOT_YET_REFRESHED) <= {*STATION_DECKS, HERALD_DOCS}
    assert all(re.match(r"Story 67\.\d+ ", why) for why in NOT_YET_REFRESHED.values())


# --- planted surfaces: the rules fail by name ---------------------------------------


def _planted_tree(tmp_path: Path, poster_body: str, *, roadmap: str | None = None) -> Path:
    """The smallest tree the currency check runs on: a roster, one station deck with a
    poster, the station's Spec's one shipped and one retired capability in the capability
    id map (as steward Story 164.4's fold keeps them), and the shared leaf the check loads
    its two store modules from (herald Story 74.4)."""
    root = tmp_path
    (root / "docs/governance").mkdir(parents=True)
    (root / "docs/governance/guild-roster.json").write_text('{"stations": [{"name": "demo"}]}', encoding="utf-8")
    currency = _currency()
    (root / currency.ID_MAP).parent.mkdir(parents=True)
    (root / currency.ID_MAP).write_text(
        'prefixes:\n  - prefix: "DEMO"\n    spec: "pyforge-demo"\n    space: "CAP"\n    initiative: "none"\n'
        '    companions: "."\ncapabilities:\n'
        '  - id: "DEMO-CAP-1"\n    spec: "pyforge-demo"\n    n: "1"\n    marker: "(shipped 2026-01-01)"\n'
        '  - id: "DEMO-CAP-2"\n    spec: "pyforge-demo"\n    n: "2"\n    marker: "(retired 2026-02-02)"\n',
        encoding="utf-8",
    )
    shutil.copytree(_repo_root() / currency.CORE_SRC, root / currency.CORE_SRC)
    project = root / "presentations/pyforge-demo/project"
    project.mkdir(parents=True)
    (project / "Demo Infographic standalone.html").write_text(
        f"<html><body>{poster_body}</body></html>\n", encoding="utf-8"
    )
    if roadmap is not None:
        (root / "docs/reference").mkdir(parents=True, exist_ok=True)
        (root / "docs/reference/roadmap.md").write_text(roadmap, encoding="utf-8")
    return root


@pytest.mark.parametrize(
    ("body", "named"),
    [
        ("<p>Shipped in Story 12.3.</p>", "a Story id"),
        ("<p>Epic 44 closed the gap.</p>", "an Epic id"),
        ("<p>Landed in PR #2319.</p>", "a pull-request id"),
        ("<p>On 2026-09-15 the deck moved.</p>", "a date in running text"),
        ("<h2>The seed</h2><p>x</p>", "history-section"),
        ("<h2>Programs shipped</h2><p>x</p>", "history-section"),
        ('<section data-label="Receipts"><p>x</p></section>', "history-section"),
    ],
)
def test_a_planted_history_marker_is_named(tmp_path: Path, body: str, named: str) -> None:
    root = _planted_tree(tmp_path, body)
    found = violations(root, "pyforge-demo")
    assert any(named in line for line in found), found


def test_a_planted_present_tense_deck_is_clean(tmp_path: Path) -> None:
    root = _planted_tree(
        tmp_path,
        '<h2>Now, next, later</h2><p>As of <span data-fact="tree_commit_date">2026-09-15</span>, '
        "CAP-1 runs; CAP-2 retired.</p>",
    )
    assert violations(root, "pyforge-demo") == []


def test_a_retired_capability_shown_live_is_not_this_test() -> None:
    """Story 77.2: the deck test drops retired-cap; a live retired capability is the currency check's."""
    assert "retired-cap" not in RULES


@pytest.mark.parametrize("rel", EXEMPT)
def test_the_roadmap_is_exempt(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, rel: str) -> None:
    """Plant the roadmap among herald's judged docs pages, telling every kind of history:
    without ``EXEMPT`` it is named, with it nothing is -- so the exemption is what clears it."""
    root = _planted_tree(
        tmp_path, "<p>present</p>", roadmap="# Roadmap\n\n## Programs shipped\n\nStory 1.2 on 2026-01-01.\n"
    )
    assert (root / rel).is_file()
    currency = _currency()
    monkeypatch.setattr(currency, "HERALD_PAGES", (*currency.HERALD_PAGES, rel))
    monkeypatch.setattr(sys.modules[__name__], "EXEMPT", ())
    judged = violations(root, HERALD_DOCS)
    assert {line.split(": ")[1] for line in judged if line.startswith(f"{rel}:")} == {
        "history-marker",
        "history-section",
    }, judged
    monkeypatch.setattr(sys.modules[__name__], "EXEMPT", (rel,))
    assert [line for line in violations(root, HERALD_DOCS) if line.startswith(f"{rel}:")] == []


def test_a_markdown_heading_does_not_swallow_the_text_after_it() -> None:
    # The HTML branch needs DOTALL (a heading may span lines); the Markdown branch must stop at its own line,
    # or a later body word such as "seed" would read as a history section.
    text = "# The present\n\nThe seed is planted in the body, not in a heading.\n\n## Now, next, later\n"
    assert history_sections("presentations/pyforge-demo/src/marp/demo.md", text) == []
    assert history_sections("presentations/pyforge-demo/src/marp/demo.md", "## Programs shipped\n")
