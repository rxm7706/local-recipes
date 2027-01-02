"""Story 43.6 (HERALD-CAP-61): agents and the changes feed read the site.

Two halves, as Story 43.2's parity test splits them:

* **The model** runs wherever ``node`` does: ``docs-site/src/lib/agent-surface.ts`` (node builtins only, imported
  with node's type stripping, no ``node_modules``) over the fixtures -- the input shapes and their refusals, the
  feed, the facts union, the latest progress record per station, the Lane 1 rule.
* **The built site** needs docs-site's ``node_modules`` (``pixi run -e site docs-site-install``), which
  ``pyforge-herald-test-built`` installs first; without them ``pages_astro.needs_astro`` skips naming the install, or
  fails under ``HERALD_DOCS_SITE_REQUIRED`` (Story 45.1). It builds Astro into a scratch directory with the inputs
  present, partly present and absent, and with ``pyforge.herald.status_pages`` on and off (AC1-AC7). Since Story 43.7
  every surface is emitted on every build; ``pages-check``'s judging of them is ``test_pages_artifact.py``'s.

Story 51.2 (CUTOVR-CAP-14): the dossier's machine keys -- ``asserts``, ``check``, ``source`` and
``section`` -- are data, never text, so ``/llms-full.txt`` publishes none of them (the ``machine_keys`` tests).
"""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path

import pytest
import yaml
from herald_build_cache import run_cached_build
from pages_astro import (
    REUSE_RENDERED_ENV,
    build_astro_bin,
    build_site_dir,
    derived_facts_file,
    needs_astro,
    require_astro,
    seed_deck_facts,
)
from pyforge.core import planning_store

# Story 52.1 (STEWRD-CAP-175): this module reads the live tree outside its package, so it runs in the
# station's live-tree half (pyforge-<station>-live-test) and fires on what it reads, not on every edit of the package.
pytestmark = pytest.mark.live_tree

FIXTURES = Path(__file__).resolve().parents[1] / "fixtures"
CHANGES = FIXTURES / "changes-five-merges.json"
MARSHAL = FIXTURES / "marshal-status-two-homes.json"
PROGRESS = FIXTURES / "herald-progress-records.json"
#: herald Story 74.5: the Tier-3 folder's name, as the store's resolver gives it (it stays where it was, ruling (ae)).
TIER3 = planning_store.execution_dir(Path(), "herald").name
SITE_URL = "https://rxm7706.github.io/local-recipes"
_NODE = shutil.which("node")
needs_node = pytest.mark.skipif(_NODE is None, reason="node is not on PATH")


def _repo_root() -> Path:
    """The checkout this module reads, found inside a function, never at import (the live-tree split rule)."""
    here = Path(__file__).resolve()
    for candidate in here.parents:
        if (candidate / "pixi.toml").is_file() and (
            candidate / "src" / "shared" / "packages" / "pyforge-herald"
        ).is_dir():
            return candidate
    raise AssertionError("could not locate the repository root")


def _docs_site() -> Path:
    return _repo_root() / "docs-site"


def _surface_ts() -> Path:
    return _docs_site() / "src" / "lib" / "agent-surface.ts"


def _gallery() -> int:
    """The ten gallery infographics and their families (site.yml's include list), each listed in /llms.txt (43.7)."""
    site = yaml.safe_load((_docs_site() / "src/content/site.yml").read_text(encoding="utf-8"))
    return len(site["infographics"]["include"])


#: The five fixture merges, newest first (AC3, AC4).
_MERGES_NEWEST_FIRST = [
    ("2026-10-15T08:10:00+00:00", "pyforge-marshal", "Merge pyforge-marshal/102-1 into main"),
    ("2026-10-14T12:00:00+00:00", "pyforge-herald", "Merge pyforge-herald/42-1 into main <status & ci>"),
    ("2026-10-13T16:20:00+00:00", "pyforge-doctor", "Merge pyforge-doctor/48-1 into main"),
    ("2026-10-01T10:30:00+00:00", "pyforge-steward", "Merge pyforge-steward/102-2 into main"),
    ("2026-09-20T11:00:00+00:00", "pyforge-atlas", "Merge pyforge-atlas/30-1 into main"),
]
_AGENT_FILES = ("llms.txt", "llms-full.txt", "facts.json", "changes/index.html", "changes/rss.xml")
_RUNS = "status/runs/index.html"


# ------------------------------------------------------------------ the model, through node


def _ts(expression: str, **inputs: object) -> object:
    """Evaluate ``expression`` with the module imported as ``m`` and ``inputs`` bound as ``inp``; a thrown
    error comes back as ``{"error": name, "message": ...}``."""
    script = (
        f"import * as m from {json.dumps(_surface_ts().as_uri())};\n"
        f"const inp = {json.dumps(inputs)};\n"
        "try {\n"
        f"  const value = await (async () => {{ {expression} }})();\n"
        "  process.stdout.write(JSON.stringify({ value }));\n"
        "} catch (exc) {\n"
        "  process.stdout.write(JSON.stringify({ error: exc.name, message: exc.message }));\n"
        "}\n"
    )
    env = {k: v for k, v in os.environ.items() if k not in ("PYTEST_ADDOPTS", "PAGES_BUILD_INPUTS_DIR")}
    done = subprocess.run(
        [_NODE or "node", "--experimental-strip-types", "--no-warnings", "--input-type=module", "-e", script],
        cwd=_docs_site(),
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert done.returncode == 0, done.stderr
    return json.loads(done.stdout)


def _refusal(result: object) -> str:
    assert isinstance(result, dict) and result.get("error") == "BuildInputShapeError", result
    return str(result["message"])


@needs_node
def test_changes_are_read_newest_first() -> None:
    result = _ts("return m.parseChanges(inp.text, 'changes.json')", text=CHANGES.read_text(encoding="utf-8"))
    changes = result["value"]
    assert [(m["date"], m["station"], m["subject"]) for m in changes["merges"]] == _MERGES_NEWEST_FIRST
    assert changes["generatedAt"] == "2026-10-15T09:00:00+00:00"
    assert changes["windowDays"] == 30  # noqa: PLR2004
    bare = _ts("return m.parseChanges('[]', 'changes.json')")["value"]
    assert bare == {"generatedAt": None, "windowDays": None, "merges": []}


@pytest.mark.parametrize(
    ("text", "message"),
    [
        ("{merges: [", "changes.json: not valid JSON"),
        ('{"merges": {}}', "neither a list of merges nor an object with a merges list"),
        ('[{"date": "2026-10-15", "station": "s"}]', "merge 0 has no string subject"),
        (
            '[{"date": "yesterday", "station": "s", "subject": "x"}]',
            'merge 0 date "yesterday" is not YYYY-MM-DD or an ISO date-time with an offset',
        ),
        # An offset-less date-time read in the build host's zone, and a non-ISO date (43.6's review, N1).
        ('[{"date": "2026-10-15T08:00:00", "station": "s", "subject": "x"}]', "merge 0 date"),
        ('[{"date": "Oct 1, 2026", "station": "s", "subject": "x"}]', "merge 0 date"),
        ('[{"date": "2026-10-15", "station": "s", "subject": " "}]', "merge 0 has an empty subject"),
        # Characters XML 1.0 forbids would publish a malformed feed (43.6's review, F2).
        ('[{"date": "2026-10-15", "station": "s", "subject": "red \\u001b[31m"}]', "merge 0 subject holds a control"),
        ('[{"date": "2026-10-15", "station": "s\\u000c", "subject": "x"}]', "merge 0 station holds a control"),
        ('[{"date": "2026-10-15", "station": "s", "subject": "x\\uffff"}]', "merge 0 subject holds a control"),
        ('[{"date": "2026-10-15", "station": "s", "subject": "x", "sha": "a b\\""}]', 'merge 0 sha "a b\\"" is not'),
        (
            '[{"date": "2026-10-15", "station": "s", "subject": "x", "sha": "abcdef1"},'
            ' {"date": "2026-10-14", "station": "s", "subject": "y", "sha": "abcdef1"}]',
            "merge 1 repeats merge 0's sha abcdef1",
        ),
    ],
)
@needs_node
def test_a_malformed_changes_input_names_the_file(text: str, message: str) -> None:
    assert message in _refusal(_ts("return m.parseChanges(inp.text, 'changes.json')", text=text))


def _rss(text: str) -> ET.Element:
    root = ET.fromstring(text)
    assert root.tag == "rss" and root.get("version") == "2.0"
    channels = root.findall("channel")
    assert len(channels) == 1
    return channels[0]


@needs_node
def test_a_date_only_merge_and_whitespace_controls_still_make_a_well_formed_feed() -> None:
    text = json.dumps([{"date": "2026-10-15", "station": "s", "subject": "tab\there & <b>"}])
    feed = _ts("return m.changesFeed(m.parseChanges(inp.text, 'c.json'), 'https://x/changes/')", text=text)["value"]
    item = _rss(feed).find("item")
    assert item is not None and item.findtext("title") == "tab\there & <b>"
    assert item.findtext("pubDate") == "Thu, 15 Oct 2026 00:00:00 GMT"  # a date is UTC midnight on every host


@needs_node
def test_the_feed_is_rss_2_with_the_same_items_in_the_same_order() -> None:
    """AC4 on the model: one channel, the five merges newest first, each with title, link and pubDate."""
    feed = _ts(
        "return m.changesFeed(m.parseChanges(inp.text, 'changes.json'), inp.page)",
        text=CHANGES.read_text(encoding="utf-8"),
        page=f"{SITE_URL}/changes/",
    )["value"]
    channel = _rss(feed)
    items = channel.findall("item")
    assert [item.findtext("title") for item in items] == [subject for _, _, subject in _MERGES_NEWEST_FIRST]
    for item in items:
        assert item.findtext("link", "").startswith(f"{SITE_URL}/changes/#merge-")
        assert re.fullmatch(r"\w{3}, \d{2} \w{3} \d{4} \d{2}:\d{2}:\d{2} GMT", item.findtext("pubDate", ""))
    empty = _rss(_ts("return m.changesFeed(null, inp.page)", page=f"{SITE_URL}/changes/")["value"])
    assert empty.findall("item") == [] and empty.findtext("link") == f"{SITE_URL}/changes/"


@needs_node
def test_the_runs_inputs_keep_only_what_the_page_shows() -> None:
    marshal = _ts("return m.parseMarshalStatus(inp.text, 'm.json')", text=MARSHAL.read_text(encoding="utf-8"))
    homes = marshal["value"]["homes"]
    assert [home["slug"] for home in homes] == ["pyforge-marshal", "pyforge-doctor"]
    assert set(homes[0]) == {
        "slug",
        "branch",
        "state",
        "currentStory",
        "elapsedSeconds",
        "budgetConsumed",
        "budgetConsumedUsd",
    }
    # Escalation artifacts and failed patches name Tier-3 paths: never read, never published.
    assert TIER3 not in json.dumps(marshal) and "changes.patch" not in json.dumps(marshal)
    assert marshal["value"]["generatedAt"] == "2026-10-15T09:05:00+00:00"
    assert "no homes list" in _refusal(_ts("return m.parseMarshalStatus('{\"data\": {}}', 'm.json')"))
    assert "home 0 has no state" in _refusal(
        _ts('return m.parseMarshalStatus(\'{"homes": [{"slug": "a"}]}\', \'m.json\')')
    )


@needs_node
def test_progress_keeps_the_latest_record_per_station_in_every_input_shape() -> None:
    document = json.loads(PROGRESS.read_text(encoding="utf-8"))
    ndjson = "\n".join(json.dumps(record) for record in document["records"]) + "\n"
    for text in (PROGRESS.read_text(encoding="utf-8"), json.dumps(document["records"]), ndjson):
        latest = _ts("return m.parseHeraldProgress(inp.text, 'p.json')", text=text)["value"]["latest"]
        assert [(r["station"], r["date"]) for r in latest] == [
            ("pyforge-herald", "2026-10-14"),
            ("pyforge-steward", "2026-10-15"),
        ]
        assert latest[1]["shippedCapabilities"] == ["CAP-168", "CAP-169"]
    # 43.6's review (F1): one record is one line of `herald progress --json`, itself one JSON object.
    one = _ts("return m.parseHeraldProgress(inp.text, 'p.json')", text=json.dumps(document["records"][2]) + "\n")
    assert [(r["station"], r["date"]) for r in one["value"]["latest"]] == [("pyforge-herald", "2026-10-14")]
    assert one["value"]["generatedAt"] is None
    assert "p.json: line 2 is not valid JSON" in _refusal(
        _ts("return m.parseHeraldProgress(inp.text, 'p.json')", text='{"station": "a", "date": "d"}\n{oops\n')
    )


@needs_node
def test_facts_are_one_object_per_deck_and_a_file_without_deck_is_refused() -> None:
    entries = [
        {"file": "presentations/b/facts.yaml", "data": {"deck": "b", "persona": "B", "facts": [{"id": "x"}]}},
        {"file": "presentations/a/facts.yaml", "data": {"deck": "a", "facts": []}},
    ]
    document = _ts("return m.factsDocument(inp.entries)", entries=entries)["value"]
    assert list(document) == ["a", "b"]
    assert document["b"]["facts"] == [{"id": "x"}] and document["b"]["source"] == "presentations/b/facts.yaml"
    no_deck = [{"file": "presentations/c/facts.yaml", "data": {"facts": []}}]
    assert _refusal(_ts("return m.factsDocument(inp.entries)", entries=no_deck)) == (
        "presentations/c/facts.yaml: no deck slug"
    )
    twice = [*entries, {"file": "presentations/z/facts.yaml", "data": {"deck": "a", "facts": []}}]
    assert "is also presentations/a/facts.yaml" in _refusal(_ts("return m.factsDocument(inp.entries)", entries=twice))


@needs_node
def test_shelf_routes_and_the_lane1_rule() -> None:
    routes = _ts(
        "return inp.paths.map((p) => [m.shelfRoute(p), m.shelfId(p)])",
        paths=["how-to/README.md", "how-to/x.md", "reference/a/b.mdx"],
    )["value"]
    assert routes == [["how-to/", "how-to/index"], ["how-to/x/", "how-to/x"], ["reference/a/b/", "reference/a/b"]]
    links = _ts(
        "return inp.hrefs.map((href) => m.lane1Link({ label: 'Live view on Lane 1', href }))",
        hrefs=["/console/", "//lane1.example/console/", "console/", "https://lane1.example/console/"],
    )["value"]
    assert links == [None, None, None, {"href": "https://lane1.example/console/", "label": "Live view on Lane 1"}]


@needs_node
def test_flatten_text_drops_the_dossier_machine_keys() -> None:
    """Story 51.2: a dossier's ``asserts``, ``check``, ``source`` and ``section`` values are never text."""
    row = {
        "cells": ["Steward"],
        "section": "steward",
        "source": "k-cutover-flag",
        "asserts": ["story:steward/44-4=blocked"],
    }
    callout = {"type": "callout", "body": ["Epic 44 is in progress."], "asserts": [["epic:steward/44=in-progress"]]}
    doc = {
        "stats": [{"value": "8", "label": "Stations", "check": "stations"}],
        "sections": [{"blocks": [{"type": "table", "check": "src_lines", "rows": [row]}, callout]}],
    }
    text = _ts("return m.flattenText(inp.doc)", doc=doc)["value"]
    assert text == ["8", "Stations", "Steward", "Epic 44 is in progress."]


# ------------------------------------------------------------------ the built site


def _write_inputs(directory: Path, names: tuple[str, ...]) -> Path:
    directory.mkdir(parents=True, exist_ok=True)
    sources = {
        "changes.json": CHANGES,
        "marshal-status.json": MARSHAL,
        "herald-progress.json": PROGRESS,
        "fleet-status.json": FIXTURES / "fleet-status-2026-10-14.json",
    }
    for name in names:
        if name == "malformed":  # every input the status pages' flag owns, unreadable; the changes input is read
            for input_name in ("marshal-status.json", "herald-progress.json", "fleet-status.json"):
                (directory / input_name).write_text("{not json", encoding="utf-8")
            shutil.copyfile(CHANGES, directory / "changes.json")
        elif name == "empty-merges":
            (directory / "changes.json").write_text('{"generated_at": "t", "window_days": 30, "merges": []}', "utf-8")
        else:
            shutil.copyfile(sources[name], directory / name)
    return directory


def _astro(out: Path, *, status: bool, inputs: Path) -> None:
    require_astro()
    env = {k: v for k, v in os.environ.items() if k not in ("PYTEST_ADDOPTS", "HERALD_PAGES_REPO_ROOT")}
    env.update(
        {
            "SITE_URL": SITE_URL,
            "PAGES_BUILD_INPUTS_DIR": str(inputs),
            "PYFORGE_STATUS_PAGES": "1" if status else "0",
            "PYFORGE_CI_SURFACES_TILE": "0",
            REUSE_RENDERED_ENV: "1",  # Story 61.1: as pages_astro.astro_build does
        }
    )

    def build() -> subprocess.CompletedProcess[str]:
        seed_deck_facts(env)  # Story 77.3: the run's deck facts, as pages_astro.astro_build places them
        return subprocess.run(
            [_NODE or "node", str(build_astro_bin()), "build", "--outDir", str(out)],
            cwd=build_site_dir(),  # Story 59.1: this process's own copy, never the real docs-site/
            env=env,
            capture_output=True,
            text=True,
            check=False,
        )

    # Story 72.1: a build another test in the run made under the same key is copied, as pages_astro.astro_build's are.
    argv = [_NODE or "node", str(build_astro_bin()), "build", "--outDir", str(out)]
    done = run_cached_build(build, env=env, argv=argv, out=out)
    assert done.returncode == 0, done.stdout[-3000:] + done.stderr[-3000:]


#: Each named build: the status pages' flag, and the inputs written for it.
_CASES: dict[str, tuple[bool, tuple[str, ...]]] = {
    "full": (True, ("changes.json", "marshal-status.json", "herald-progress.json", "fleet-status.json")),
    "one-missing": (True, ("changes.json", "marshal-status.json", "fleet-status.json")),
    "none": (True, ("fleet-status.json",)),
    # The status pages' flag off: the runs page's malformed inputs are never read, so none fails the build.
    "status-off": (False, ("malformed",)),
    "no-merges": (True, ("empty-merges", "fleet-status.json")),
}


def _build(tmp_path_factory: pytest.TempPathFactory, name: str) -> Path:
    """The site built for the named case."""
    status, names = _CASES[name]
    root = tmp_path_factory.mktemp(f"agent-{name}")
    _astro(root / "site", status=status, inputs=_write_inputs(root / "inputs", names))
    return root / "site"


# Story 60.1: one module fixture per build. tests/conftest.py puts the tests that share a module fixture in one xdist
# group (Story 59.1); with the five builds behind one fixture, all five ran in turn on one worker (52.9 s).
@pytest.fixture(scope="module")
def full_build(tmp_path_factory: pytest.TempPathFactory) -> Path:
    return _build(tmp_path_factory, "full")


@pytest.fixture(scope="module")
def one_missing_build(tmp_path_factory: pytest.TempPathFactory) -> Path:
    return _build(tmp_path_factory, "one-missing")


@pytest.fixture(scope="module")
def no_inputs_build(tmp_path_factory: pytest.TempPathFactory) -> Path:
    return _build(tmp_path_factory, "none")


@pytest.fixture(scope="module")
def status_off_build(tmp_path_factory: pytest.TempPathFactory) -> Path:
    return _build(tmp_path_factory, "status-off")


@pytest.fixture(scope="module")
def no_merges_build(tmp_path_factory: pytest.TempPathFactory) -> Path:
    return _build(tmp_path_factory, "no-merges")


class _Text(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.chunks: list[str] = []

    def handle_data(self, data: str) -> None:
        self.chunks.append(data)


def _text(html: str) -> str:
    parser = _Text()
    parser.feed(html)
    return " ".join(" ".join(parser.chunks).split())


@needs_astro
def test_ac7_every_surface_on_every_build_and_the_runs_page_with_the_status_flag(full_build: Path) -> None:
    """Story 43.7 retired the flag that gated the surfaces: every build emits them; the runs page stays the status
    pages' flag's. Story 60.1: this test reads the build with the flag on, the next the build with it off."""
    for rel in _AGENT_FILES:
        assert (full_build / rel).is_file(), ("full", rel)
    assert (full_build / _RUNS).is_file()


@needs_astro
def test_ac7_with_the_status_flag_off_every_surface_and_no_runs_input(status_off_build: Path) -> None:
    """Story 43.7: with the status pages' flag off the build still emits every surface, and no runs input is read
    into the artifact."""
    for rel in _AGENT_FILES:
        assert (status_off_build / rel).is_file(), ("status-off", rel)
    assert not (status_off_build / _RUNS).is_file()
    assert not (status_off_build / "status").exists()


@needs_astro
def test_ac1_llms_lists_every_map_page_and_every_herald_page(full_build: Path) -> None:
    site = full_build
    llms = (site / "llms.txt").read_text(encoding="utf-8")
    document = yaml.safe_load((_repo_root() / "docs" / "map.yaml").read_text(encoding="utf-8"))
    herald = next(section for section in document["sections"] if section["key"] == "herald")["entries"]
    entries = re.findall(r"^- \[([^\]]+)\]\(([^)]+)\)", llms, re.M)
    sections = re.split(r"^## ", llms, flags=re.M)
    pages = [s for s in sections if s.startswith(("Docs\n", "Herald\n"))]
    page_entries = [line for s in pages for line in s.splitlines() if line.startswith("- [")]
    assert len(page_entries) == len(document["pages"]) + len(herald) + 2 * _gallery()  # Story 43.7: each gallery
    # infographic and each deck family is listed with its text
    docs_section = next(section for section in sections if section.startswith("Docs\n"))
    docs_urls = re.findall(r"^- \[[^\]]+\]\(([^)]+)\)", docs_section, re.M)
    assert len(docs_urls) == len(document["pages"])
    for url in docs_urls:  # every Docs entry is a page this build wrote, not a route recomputed here
        assert url.startswith(f"{SITE_URL}/"), url
        assert (site / url[len(SITE_URL) + 1 :] / "index.html").is_file(), url
    urls = {url for _, url in entries}
    for entry in herald:
        assert f"{SITE_URL}/{entry['href']}" in urls, entry["key"]
    assert llms.startswith("# PyForge\n\n> ")
    full = (site / "llms-full.txt").read_text(encoding="utf-8")
    assert full.count("\nURL: ") == len(page_entries)
    assert f"URL: {SITE_URL}/herald/dossier/" in full
    # The dossier's prose and a shelf page's text are there, not only their titles.
    assert "The PyForge Dossier" in full
    getting_started = (_repo_root() / "docs" / "tutorials" / "getting-started.md").read_text(encoding="utf-8")
    if getting_started.startswith("---"):  # the shelf loader keeps the body, not the frontmatter
        getting_started = getting_started.split("\n---", 1)[1]
    probe = next(line for line in getting_started.splitlines() if len(line) > 40 and not line.startswith("#"))
    assert probe.strip() in full


@needs_astro
def test_ac2_facts_json_is_one_object_per_facts_yaml(full_build: Path) -> None:
    site = full_build
    document = json.loads((site / "facts.json").read_text(encoding="utf-8"))
    files = sorted((_repo_root() / "presentations").glob("*/facts.yaml"))
    decks = {yaml.safe_load(f.read_text(encoding="utf-8"))["deck"]: f for f in files}
    assert sorted(document) == sorted(decks)
    # Story 77.3: the run derives each ledger once, so what the site publishes is judged by the commit it names too: the
    # one checked out, where a hand-kept facts.yaml names the commit it was last written at.
    head = subprocess.run(
        ["git", "rev-parse", "HEAD"], cwd=_repo_root(), capture_output=True, text=True, check=True
    ).stdout.strip()
    for deck, path in decks.items():
        derived = derived_facts_file(_repo_root(), path.parent.name, gate_on=True)
        assert isinstance(derived, str), derived
        assert document[deck]["tree"].removesuffix("-dirty") == head, deck
        assert document[deck]["facts"] == yaml.safe_load(Path(derived).read_text(encoding="utf-8"))["facts"], deck


@needs_astro
def test_ac3_the_changes_page_lists_five_merges_newest_first(full_build: Path) -> None:
    page = (full_build / "changes" / "index.html").read_text(encoding="utf-8")
    items = re.findall(r'<li id="merge-[^"]+"[^>]*>\s*<time datetime="([^"]+)">([^<]+)</time>(.*?)</li>', page, re.S)
    assert [(d, _text(rest)) for d, _, rest in items] == [
        (d, f"{s} {subject}") for d, s, subject in _MERGES_NEWEST_FIRST
    ]
    # Story 53.2 (CAP-63): the machine form is in datetime; what the page prints is a date a person reads
    assert [shown for _, shown, _ in items][0] == "15 Oct 2026, 08:10 UTC"
    assert not [shown for _, shown, _ in items if re.match(r"\d{4}-\d\d-\d\d", shown)]
    assert "data-pf-menu-link" in page  # the shared menu, as every shelf page carries it
    assert 'href="rss.xml"' in page


@needs_astro
def test_ac4_the_feed_carries_the_same_items(full_build: Path) -> None:
    channel = _rss((full_build / "changes" / "rss.xml").read_text(encoding="utf-8"))
    items = channel.findall("item")
    assert [item.findtext("title") for item in items] == [subject for _, _, subject in _MERGES_NEWEST_FIRST]
    assert all(
        item.findtext("link", "").startswith(f"{SITE_URL}/changes/#") and item.findtext("pubDate") for item in items
    )


@needs_astro
def test_ac5_the_runs_page_shows_the_homes_and_the_latest_progress(full_build: Path) -> None:
    page = (full_build / "status" / "runs" / "index.html").read_text(encoding="utf-8")
    assert re.findall(r'<tr data-home="([^"]+)"', page) == ["pyforge-marshal", "pyforge-doctor"]
    assert re.findall(r'<tr data-station="([^"]+)"', page) == ["pyforge-herald", "pyforge-steward"]
    times = re.findall(r'Snapshot taken <time datetime="([^"]+)"', page)
    assert times == ["2026-10-15T09:05:00+00:00", "2026-10-15T09:06:00+00:00"]
    assert TIER3 not in page and "changes.patch" not in page
    # site.yml's lane1.href is root-absolute (/console/), so the page carries no Lane 1 link (Story 42.1's rule).
    assert "/console/" not in page
    assert "data-pf-menu-link" in page


@needs_astro
def test_ac6_a_missing_input_is_one_line_and_the_build_passes(one_missing_build: Path) -> None:
    one = one_missing_build
    runs = (one / "status" / "runs" / "index.html").read_text(encoding="utf-8")
    assert re.findall(r'data-input-absent="([^"]+)"', runs) == ["herald-progress.json"]
    assert re.findall(r'<tr data-home="', runs)  # the input that is there still renders
    assert 'data-input-absent="' not in (one / "changes" / "index.html").read_text(encoding="utf-8")


@needs_astro
def test_ac6_with_no_inputs_each_page_names_what_is_absent(no_inputs_build: Path) -> None:
    """Story 60.1: the second half of AC6, over the build with no inputs."""
    none = no_inputs_build
    absent = {
        rel: re.findall(r'data-input-absent="([^"]+)"', (none / rel).read_text(encoding="utf-8"))
        for rel in ("changes/index.html", _RUNS)
    }
    assert absent == {"changes/index.html": ["changes.json"], _RUNS: ["marshal-status.json", "herald-progress.json"]}
    assert _rss((none / "changes" / "rss.xml").read_text(encoding="utf-8")).findall("item") == []


#: An ``asserts:`` entry of the dossier's closed grammar (Story 51.2), wherever it would land in published text.
_ASSERT_TEXT = re.compile(r"\b(?:story|epic):[a-z]+/\d|\bflag:pyforge\.|\bledger:(?:mode|claim)")


def _dossier_values(value: object, key: str) -> set[str]:
    """Every string the dossier holds under ``key``, at any depth."""
    if isinstance(value, dict):
        found = {str(v) for k, v in value.items() if k == key and isinstance(v, str)}
        return found.union(*(_dossier_values(v, key) for v in value.values()))
    if isinstance(value, list):
        return set().union(*(_dossier_values(v, key) for v in value))
    return set()


@needs_astro
def test_the_built_llms_full_publishes_no_dossier_machine_keys(full_build: Path) -> None:
    """Story 51.2 (AC8): ``/llms-full.txt`` carries the dossier's prose, and no ``asserts:`` entry, no line that is only
    a ``check:`` key or a § 10 ``source:`` id. (A scale row's ``section:`` is a station id, and the atlas chips publish
    one of them, ``core``, as text, so the model test above holds that key.)"""
    full = (full_build / "llms-full.txt").read_text(encoding="utf-8")
    assert "story:steward/" not in full
    assert "flag:pyforge.cutover_root=" not in full
    dossier = next(part for part in full.split("\n---\n\n") if f"URL: {SITE_URL}/herald/dossier/" in part)
    assert "Nothing flips it automatically." in dossier  # the prose itself is still published
    assert not _ASSERT_TEXT.search(dossier)
    content = _repo_root() / "docs-site" / "src" / "content" / "dossier" / "dossier.yml"
    document = yaml.safe_load(content.read_text(encoding="utf-8"))
    keys = {name: _dossier_values(document, name) for name in ("check", "source")}
    assert all(keys.values()), keys
    lines = {line.strip() for line in dossier.splitlines()}
    assert {name: sorted(values & lines) for name, values in keys.items()} == {"check": [], "source": []}


@needs_astro
def test_an_empty_merge_list_says_so_and_the_feed_is_an_empty_channel(no_merges_build: Path) -> None:
    site = no_merges_build
    page = (site / "changes" / "index.html").read_text(encoding="utf-8")
    assert 'class="changes-empty"' in page and "No merges to main in the last 30 days." in _text(page)
    assert 'data-input-absent="' not in page
    assert _rss((site / "changes" / "rss.xml").read_text(encoding="utf-8")).findall("item") == []


# ------------------------------------------------------------------ the docs-site's one flag reader


def _flags_ts() -> Path:
    return _docs_site() / "src" / "lib" / "flags.ts"


@needs_node
def test_one_flag_reader_accepts_the_python_sides_values() -> None:
    """``src/lib/flags.ts`` reads a flag on for 1, true or yes, the values the Guild step's export writes."""
    script = (
        f"import {{ envFlagOn }} from {json.dumps(_flags_ts().as_uri())};\n"
        "const values = ['1', 'true', 'TRUE', ' yes ', 'Yes', '0', 'false', 'no', '', 'on', undefined];\n"
        "process.stdout.write(JSON.stringify(values.map((v) => envFlagOn('F', v === undefined ? {} : { F: v }))));\n"
    )
    done = subprocess.run(
        [_NODE or "node", "--experimental-strip-types", "--no-warnings", "--input-type=module", "-e", script],
        cwd=_docs_site(),
        capture_output=True,
        text=True,
        check=False,
    )
    assert done.returncode == 0, done.stderr
    assert json.loads(done.stdout) == [True, True, True, True, True, False, False, False, False, False, False]


def test_only_the_flag_reader_reads_the_flag_environment() -> None:
    """One reader (the lane merge, 43.6 review M5): no other docs-site file reads either flag's variable -- by member
    or index access on ``process.env`` or ``import.meta.env``, or by destructuring either (43.3's second review)."""
    env, names = r"(?:process\.env|import\.meta\.env)", r"(?:PYFORGE_STATUS_PAGES|PYFORGE_CI_SURFACES_TILE)"
    pattern = re.compile(
        rf"""{env}\s*(?:\?\.|\.|\[\s*['"`])\s*{names}|\{{[^{{}}]*\b{names}\b[^{{}}]*\}}\s*=\s*{env}\b"""
    )
    planted = (
        "const { PYFORGE_CI_SURFACES_TILE: on } = process.env;",
        "const on = import.meta.env.PYFORGE_STATUS_PAGES;",
        "const on = process.env['PYFORGE_CI_SURFACES_TILE'];",
    )
    assert all(pattern.search(line) for line in planted)
    assert not pattern.search("throw new Error('missing while PYFORGE_STATUS_PAGES=1');")
    docs_site = _docs_site()
    sources = [docs_site / "astro.config.mjs", *(docs_site / "src").rglob("*"), *(docs_site / "scripts").rglob("*")]
    readers = sorted(
        path.relative_to(docs_site).as_posix()
        for path in sources
        if path.is_file()
        and path.suffix in {".ts", ".mjs", ".js", ".astro"}
        and pattern.search(path.read_text(encoding="utf-8"))
    )
    assert readers == [], readers
    flags = _flags_ts().read_text(encoding="utf-8")
    assert "envFlagOn('PYFORGE_STATUS_PAGES')" in flags and "envFlagOn('PYFORGE_CI_SURFACES_TILE')" in flags
