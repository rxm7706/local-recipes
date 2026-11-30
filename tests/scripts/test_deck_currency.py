"""Unit tests for scripts/deck_currency.py (herald Story 67.4; spec-pyforge-herald CAP-66, AD-24).

The currency check judges structural drift only: a fixture tree that is current reports
``current``; each planted structural drift (a retired verb, a flag no station has, a missing
path, a retired capability shown live, a Story id, a derived file whose input hash moved, a
recorded roster or verb list that moved) is reported ``drifted`` by name, with its deck,
surface and line; a fixture whose only change is a story count stays ``current``. The JSON
report and the exit codes (0 on either verdict, 2 when it cannot run) are the contract
doctor's ``deck-currency`` source reads (spec-pyforge-doctor CAP-101).

Fixture style mirrors tests/scripts/test_deck_facts.py: a synthetic repository under
tmp_path, the module reached through sys.path since scripts/ has no __init__.py.
"""

from __future__ import annotations

import ast
import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

# pyforge-ci is stdlib-only (steward Story 103.3): this file skips there and runs in
# scripts-lib-test, in pyforge-guild (tests/scripts/scripts-lib-test.txt).
yaml = pytest.importorskip("yaml")

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = REPO_ROOT / "scripts" / "deck_currency.py"
_SCRIPTS_DIR = REPO_ROOT / "scripts"
if str(_SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS_DIR))

import deck_currency  # noqa: E402  (sys.path must be set up first)

POSTER_REL = "presentations/pyforge-alpha/project/Alpha Infographic standalone.html"
CLEAN_POSTER = """<html><head><title>Alpha 2026-01-01</title>
<style>.x { content: "Story 9.9"; }</style></head>
<body>
<h1>Alpha</h1>
<p>Run <span class="code">alpha run --json</span> or <span class="code">pyforge alpha show item</span>.</p>
<p>Refresh with <span class="code">pixi run -e pyforge-guild deck-facts pyforge-alpha</span>,
derived by <span class="code">scripts/deck_facts.py</span>
into <span class="code">presentations/&lt;slug&gt;/facts.yaml</span>.</p>
<p>CAP-1 ships the run; CAP-2 retired with the old seed. Spans CAP-1..CAP-3.</p>
<p>Verbs: <span data-fact="alpha_verbs">run, show</span> · stations <span data-fact="guild_stations">2</span></p>
<p>As of <span data-fact="tree_commit_date">2026-01-01</span>: 3 of 4 stories done.</p>
<p>Built from <span class="code">src/slides/index.js</span> in this deck.</p>
</body></html>
"""

CONTRACT = """# Alpha's public contract

## CLI verbs

| Verb path | Flags |
|---|---|
| `alpha` | `--version` |
| `alpha run` | `--json`, `--format` |
| `alpha show` | `--json` |
| `alpha show item` | `--depth` |

## Retired verbs

| Verb path | Flags |
|---|---|
| `alpha seed` | `--prove` |
"""

SPEC = """---
status: ready
---
# pyforge-alpha

## Capabilities

- **CAP-1 — runs** (shipped 2026-01-02)
- **CAP-2 — seeds** (retired 2026-01-03: the bridge closed)
- **CAP-3 — shows** (ready 2026-01-04)
"""

ALPHA_LEDGER = "development_status:\n  1-1-a: done\n  1-2-b: done\n  1-3-c: backlog\n  epic-1: backlog\n"
BETA_LEDGER = "development_status:\n  1-1-x: done\n  epic-1: done\n  epic-1-retrospective: done\n"

PIXI = """[workspace]
name = "fixture"

[tasks]
deck-facts = "python scripts/deck_facts.py"

[feature.guild-tasks.tasks.deck-currency]
cmd = "python scripts/deck_currency.py --root ."

[environments]
pyforge-guild = ["guild-tasks"]
"""


def _row(fid: str, value: str, shown: list[str] | None = None) -> str:
    lits = [value] + [s for s in (shown or []) if s != value]
    return (f"  - id: {fid}\n    value: {json.dumps(value)}\n    source: \"x\"\n    method: \"y\"\n"
            f"    shown_as: [{', '.join(json.dumps(s) for s in lits)}]\n")


def _facts(slug: str, rows: str) -> str:
    return (f"deck: {slug}\npersona: \"x\"\nderived_at: \"2026-01-01T00:00:00+00:00\"\ntree: \"abc\"\nfacts:\n"
            + rows)


ALPHA_FACTS = _facts("pyforge-alpha", (
    _row("alpha_epics_done_total", "0/1") + _row("alpha_stories_done_total", "2/3")
    + _row("alpha_verbs", "run, show", ["2"]) + _row("caps_ready", "1") + _row("caps_retired", "1")
    + _row("caps_shipped", "1") + _row("guild_stations", "alpha, beta", ["2"])
    + _row("tree_commit_date", "2026-01-01")))
BETA_FACTS = _facts("pyforge-beta", _row("beta_verbs", "scan") + _row("guild_stations", "alpha, beta", ["2"]))
GENESIS_FACTS = _facts("pyforge-genesis", _row("guild_stations", "alpha, beta", ["2"]))


def _write(root: Path, rel: str, text: str) -> Path:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


@pytest.fixture
def tree(tmp_path) -> Path:
    """A current tree: two stations (alpha with a contract and a Spec, beta without), the
    alpha, beta and genesis decks, an example deck, and herald's docs pages."""
    root = tmp_path / "repo"
    _write(root, "docs/governance/guild-roster.json", '{"stations": ["alpha", "beta"]}')
    _write(root, "src/shared/packages/pyforge-alpha/pyproject.toml",
           '[project]\nname = "pyforge-alpha"\n\n[project.scripts]\nalpha = "pyforge.alpha.cli:main"\n')
    _write(root, "src/shared/packages/pyforge-beta/pyproject.toml",
           '[project]\nname = "pyforge-beta"\n\n[project.scripts]\nbeta = "pyforge.beta.cli:main"\n')
    proj = "_bmad-output/projects"
    _write(root, f"{proj}/pyforge-alpha/planning-artifacts/specs/spec-pyforge-alpha/contract.md", CONTRACT)
    _write(root, f"{proj}/pyforge-alpha/planning-artifacts/specs/spec-pyforge-alpha/SPEC.md", SPEC)
    _write(root, f"{proj}/pyforge-alpha/planning-artifacts/sprint-status-ledger.yaml", ALPHA_LEDGER)
    _write(root, f"{proj}/pyforge-beta/planning-artifacts/sprint-status-ledger.yaml", BETA_LEDGER)
    _write(root, "pixi.toml", PIXI)
    _write(root, "scripts/deck_facts.py", "# fixture\n")
    _write(root, "presentations/pyforge-alpha/facts.yaml", ALPHA_FACTS)
    _write(root, POSTER_REL, CLEAN_POSTER)
    _write(root, "presentations/pyforge-alpha/src/slides/index.js", "// slides\n")
    _write(root, "presentations/pyforge-alpha/src/marp/pyforge-alpha-deck-2026-01-01.md",
           "---\nmarp: true\nupdated: 2026-01-01\n---\n# Alpha\n\nRun `alpha show --json`.\n\n"
           "<!-- Story 1.1 in a comment is not visible -->\n```\nbeta scan\n```\n")
    _write(root, "presentations/pyforge-beta/facts.yaml", BETA_FACTS)
    _write(root, "presentations/pyforge-beta/project/Beta Infographic standalone.html",
           '<p>Use <span class="code">beta scan</span>.</p>\n')
    _write(root, "presentations/pyforge-genesis/facts.yaml", GENESIS_FACTS)
    _write(root, "presentations/pyforge-genesis/project/Genesis Infographic standalone.html",
           "<p>Two stations.</p>\n")
    _write(root, "presentations/example-deck/project/Example.dc.html",
           '<p>Story 3.1 shipped on 2025-05-05; run <span class="code">alpha run</span>.</p>\n')
    _write(root, "presentations/_design-systems/modernist/readme.md", "`alpha nope` is not a deck\n")
    for page in deck_currency.HERALD_PAGES:
        _write(root, page, "---\nverified: 2026-01-01\n---\n# A page\n\nRun `alpha run`.\n")
    return root


def _judge(root: Path, *decks: str) -> dict:
    return deck_currency.judge(root, list(decks) or None)


def _rules(report: dict) -> dict[str, list[dict]]:
    out: dict[str, list[dict]] = {}
    for f in report["findings"]:
        out.setdefault(f["rule"], []).append(f)
    return out


def _poster(tree: Path, extra: str) -> None:
    _write(tree, POSTER_REL, CLEAN_POSTER.replace("</body>", extra + "\n</body>"))


def _line_of(tree: Path, rel: str, needle: str) -> int:
    lines = (tree / rel).read_text(encoding="utf-8").splitlines()
    return next(i for i, ln in enumerate(lines, 1) if needle in ln)


# ------------------------------------------------------------- clone purity

def test_the_script_imports_only_the_standard_library_and_pyyaml():
    tree_ = ast.parse(SCRIPT.read_text(encoding="utf-8"))
    names = {a.name.split(".")[0] for n in ast.walk(tree_) if isinstance(n, ast.Import) for a in n.names}
    names |= {(n.module or "").split(".")[0] for n in ast.walk(tree_) if isinstance(n, ast.ImportFrom) and n.level == 0}
    outside = sorted(n for n in names if n not in sys.stdlib_module_names and n not in {"yaml", "__future__"})
    assert outside == [], f"deck_currency.py imports modules outside the standard library and PyYAML: {outside}"


def test_the_script_is_not_a_detector():
    """Never a pull-request gate: no DETECTOR marker (the scripts/detectors.py registry)."""
    tree_ = ast.parse(SCRIPT.read_text(encoding="utf-8"))
    markers = [n for n in tree_.body if isinstance(n, ast.Assign)
               and any(isinstance(t, ast.Name) and t.id == "DETECTOR" for t in n.targets)]
    assert markers == []


# ---------------------------------------------------------------- verdicts

def test_a_current_tree_is_current(tree):
    report = _judge(tree)
    assert report["findings"] == [], report["findings"]
    assert report["verdict"] == "current"
    assert report["volatile"] == []
    assert set(report["decks"]) == {"example-deck", "pyforge-alpha", "pyforge-beta", "pyforge-genesis",
                                    deck_currency.HERALD_DOCS}  # _design-systems is not a deck


def test_a_story_count_change_alone_stays_current_and_is_reported_volatile(tree):
    ledger = tree / "_bmad-output/projects/pyforge-alpha/planning-artifacts/sprint-status-ledger.yaml"
    ledger.write_text(ALPHA_LEDGER.replace("1-3-c: backlog", "1-3-c: done"))
    report = _judge(tree)
    assert report["verdict"] == "current", report["findings"]
    assert {"deck": "pyforge-alpha", "fact": "alpha_stories_done_total", "recorded": "2/3",
            "current": "3/3"} in report["volatile"]
    assert report["decks"]["pyforge-alpha"] == {"findings": 0, "volatile": 1}


def test_a_capability_count_change_alone_stays_current(tree):
    spec = tree / "_bmad-output/projects/pyforge-alpha/planning-artifacts/specs/spec-pyforge-alpha/SPEC.md"
    spec.write_text(SPEC.replace("(ready 2026-01-04)", "(shipped 2026-01-05)"))
    report = _judge(tree)
    assert report["verdict"] == "current"
    assert {v["fact"] for v in report["volatile"]} == {"caps_ready", "caps_shipped"}


def test_a_retired_verb_is_drifted_with_its_deck_surface_and_line(tree):
    _poster(tree, '<p>Seed with <span class="code">alpha seed pyforge-alpha --prove</span>.</p>')
    report = _judge(tree)
    assert report["verdict"] == "drifted"
    verbs = _rules(report)["cited-verb"]
    assert verbs == [{"deck": "pyforge-alpha", "surface": POSTER_REL,
                      "line": _line_of(tree, POSTER_REL, "alpha seed"), "rule": "cited-verb",
                      "detail": "`alpha seed`: alpha has no verb seed (the recorded verb list or contract.md)"}]
    # --prove lives only under the contract's Retired verbs section
    assert [f["detail"] for f in _rules(report)["cited-flag"]] == [
        "`alpha … --prove`: alpha's contract.md names no --prove for alpha"]


def test_a_retired_sub_verb_is_drifted(tree):
    _poster(tree, '<p><span class="code">pyforge alpha show everything</span></p>')
    verbs = _rules(_judge(tree))["cited-verb"]
    assert [f["detail"] for f in verbs] == ["`pyforge alpha show everything`: contract.md lists no show everything"]


def test_a_verb_the_recorded_list_lacks_is_drifted_without_a_contract(tree):
    _poster(tree, '<p><span class="code">beta audit</span></p>')
    verbs = _rules(_judge(tree))["cited-verb"]
    assert [f["detail"] for f in verbs] == ["`beta audit`: beta has no verb audit (the recorded verb list)"]


def test_a_flag_no_station_has_is_drifted(tree):
    _poster(tree, '<p><span class="code">alpha run --turbo</span></p>')
    flags = _rules(_judge(tree))["cited-flag"]
    assert [f["detail"] for f in flags] == ["`alpha run … --turbo`: alpha's contract.md names no --turbo for alpha run"]
    assert flags[0]["line"] == _line_of(tree, POSTER_REL, "--turbo")


BETA_CONTRACT = "# Beta\n\n## CLI verbs\n\n| Verb path | Flags |\n|---|---|\n| `beta scan` | `--deep` |\n"


def test_a_flag_only_another_station_names_is_drifted(tree):
    """A cited flag is judged against the cited station's own contract, never the union of
    every station's: --deep is beta's, so alpha cannot take it."""
    _write(tree, "_bmad-output/projects/pyforge-beta/planning-artifacts/specs/spec-pyforge-beta/contract.md",
           BETA_CONTRACT)
    _poster(tree, '<p><span class="code">alpha run --deep</span> and <span class="code">beta scan --deep</span></p>')
    flags = _rules(_judge(tree))["cited-flag"]
    assert [f["detail"] for f in flags] == ["`alpha run … --deep`: alpha's contract.md names no --deep for alpha run"]


def test_a_flag_is_judged_against_the_cited_verb_s_own_row(tree):
    """A flag on one verb's row is that verb's (and its sub-verbs'): `alpha show` takes --json
    but not run's --format; `alpha show item` takes its own --depth and show's --json."""
    _poster(tree, '<p><span class="code">alpha show --format</span>, <span class="code">alpha show item --json</span>, '
                  '<span class="code">alpha show item --depth 2</span>, <span class="code">alpha run --depth</span></p>')
    flags = _rules(_judge(tree))["cited-flag"]
    assert sorted(f["detail"] for f in flags) == [
        "`alpha run … --depth`: alpha's contract.md names no --depth for alpha run",
        "`alpha show … --format`: alpha's contract.md names no --format for alpha show",
    ]


def test_a_flag_the_contract_names_outside_any_verb_row_is_the_whole_station_s(tree):
    contract = tree / "_bmad-output/projects/pyforge-alpha/planning-artifacts/specs/spec-pyforge-alpha/contract.md"
    contract.write_text(CONTRACT + "\n## Global options\n\n`--verbose` is taken by every verb.\n", encoding="utf-8")
    _poster(tree, '<p><span class="code">alpha run --verbose</span></p>')
    assert "cited-flag" not in _rules(_judge(tree))


@pytest.mark.parametrize("cited, flag", [
    ("herald deck sync-all --force", "--force"),
    ("herald deck currency --dry-run", "--dry-run"),
    ("herald deck record-publish pyforge-herald --yes", "--yes"),
])
def test_herald_s_own_contract_judges_a_flag_cited_for_herald(tree, cited, flag):
    """Over herald's real contract.md: a flag its row for the cited verb does not name is a
    finding, even where another herald verb takes it (--dry-run is sync-all's, not currency's)."""
    herald = "_bmad-output/projects/pyforge-herald/planning-artifacts/specs/spec-pyforge-herald/contract.md"
    _write(tree, herald, (REPO_ROOT / herald).read_text(encoding="utf-8"))
    _write(tree, "src/shared/packages/pyforge-herald/pyproject.toml",
           '[project]\nname = "pyforge-herald"\n\n[project.scripts]\nherald = "pyforge.herald.cli:main"\n')
    _write(tree, "docs/governance/guild-roster.json", '{"stations": ["alpha", "beta", "herald"]}')
    _poster(tree, f'<p><span class="code">{cited}</span>, <span class="code">herald deck sync-all --dry-run</span>, '
                  '<span class="code">herald deck currency --json --deck pyforge-herald</span></p>')
    flags = [f["detail"] for f in _rules(_judge(tree)).get("cited-flag", [])]
    assert len(flags) == 1 and flags[0].endswith(f"herald's contract.md names no {flag} for {cited.split(' ', 3)[0]} "
                                                f"{cited.split(' ')[1]} {cited.split(' ')[2]}"), flags


def test_a_missing_path_is_drifted(tree):
    _poster(tree, '<p>See <span class="code">scripts/deck_facts_old.py</span>.</p>')
    report = _judge(tree)
    assert [f["detail"] for f in _rules(report)["missing-path"]] == [
        "`scripts/deck_facts_old.py`: the tree holds no such path"]


def test_a_retired_capability_shown_live_is_drifted(tree):
    _poster(tree, "<p>CAP-2 seeds every deck.</p><p>spec-pyforge-alpha:CAP-2 too.</p>")
    caps = _rules(_judge(tree))["retired-cap"]
    assert len(caps) == 2
    assert caps[0]["detail"].startswith("CAP-2 is shown live; ")
    assert caps[1]["detail"].startswith("spec-pyforge-alpha:CAP-2 is shown live; ")
    assert "SPEC.md:9 marks it retired" in caps[0]["detail"]


@pytest.mark.parametrize("text, what", [
    ("Shipped in Story 12.3.", "a Story id: Story 12.3"),
    ("Epic 7 closed the gap.", "an Epic id: Epic 7"),
    ("Merged as PR #2369.", "a pull-request id: PR #2369"),
    ("Landed on 2026-02-03 after review.", "a date in running text: 2026-02-03"),
])
def test_a_history_marker_is_drifted(tree, text, what):
    _poster(tree, f"<p>{text}</p>")
    markers = _rules(_judge(tree))["history-marker"]
    assert [f["detail"] for f in markers] == [what]
    assert markers[0]["line"] == _line_of(tree, POSTER_REL, text)


def test_a_marked_date_and_a_date_in_a_path_or_title_are_not_history(tree):
    # The clean poster carries a marked date, a dated title and a dated Marp filename.
    assert "history-marker" not in _rules(_judge(tree))


def test_a_derived_file_whose_input_hash_moved_is_drifted(tree):
    poster = tree / POSTER_REL
    fonts_rel = "presentations/pyforge-alpha/src/pptx/fonts/fonts.json"
    _write(tree, fonts_rel, "{}\n")
    digest = hashlib.sha256(poster.read_bytes()).hexdigest()
    fonts_digest = hashlib.sha256((tree / fonts_rel).read_bytes()).hexdigest()
    stamp_rel = "presentations/pyforge-alpha/src/pptx/alpha-deck.pptx.stamp.json"
    _write(tree, stamp_rel, json.dumps({"inputs": {POSTER_REL: digest, fonts_rel: fonts_digest}}))
    assert _judge(tree)["verdict"] == "current"
    poster.write_text(CLEAN_POSTER.replace("Alpha</h1>", "Alpha, renamed</h1>"), encoding="utf-8")
    hashes = _rules(_judge(tree))["input-hash"]
    assert len(hashes) == 1 and hashes[0]["surface"] == stamp_rel
    assert hashes[0]["detail"].startswith(f"input {POSTER_REL} hashes ")


FONTS_REL = "presentations/pyforge-alpha/src/pptx/fonts/fonts.json"


def _stamp(tree: Path, stamp_rel: str, *, with_fonts: bool) -> None:
    """A stamp whose inputs all hash current: the poster, and the font manifest when asked."""
    inputs = {POSTER_REL: hashlib.sha256((tree / POSTER_REL).read_bytes()).hexdigest()}
    if with_fonts:
        _write(tree, FONTS_REL, "{}\n")
        inputs[FONTS_REL] = hashlib.sha256((tree / FONTS_REL).read_bytes()).hexdigest()
    _write(tree, stamp_rel, json.dumps({"inputs": inputs}))


STAMP_KINDS = [
    "presentations/pyforge-alpha/src/pptx/alpha-deck.pptx.stamp.json",
    "presentations/pyforge-alpha/src/marp/alpha-infographic.html.stamp.json",
]


@pytest.mark.parametrize("stamp_rel", STAMP_KINDS)
def test_a_pptx_or_html_stamp_without_the_font_manifest_is_drifted(tree, stamp_rel):
    _stamp(tree, stamp_rel, with_fonts=False)
    hashes = _rules(_judge(tree))["input-hash"]
    assert len(hashes) == 1 and hashes[0]["surface"] == stamp_rel
    assert "font manifest (fonts/fonts.json)" in hashes[0]["detail"]
    assert _judge(tree)["verdict"] == "drifted"


@pytest.mark.parametrize("stamp_rel", STAMP_KINDS)
def test_a_pptx_or_html_stamp_with_the_font_manifest_is_current(tree, stamp_rel):
    _stamp(tree, stamp_rel, with_fonts=True)
    report = _judge(tree)
    assert "input-hash" not in _rules(report), report["findings"]
    assert report["verdict"] == "current"


def test_a_stamp_without_input_hashes_is_unjudged_not_drifted(tree):
    rel = "presentations/pyforge-alpha/src/pptx/alpha-deck.pptx.stamp.json"
    _write(tree, rel, json.dumps({"tree": "abc", "etag": None}))
    report = _judge(tree)
    assert report["verdict"] == "current"
    assert {"deck": "pyforge-alpha", "surface": rel, "reason": "stamp records no input hashes"} in report["unjudged"]


def test_a_roster_that_moved_since_the_refresh_is_drifted(tree):
    _write(tree, "docs/governance/guild-roster.json", '{"stations": ["alpha", "beta", "gamma"]}')
    drift = _rules(_judge(tree))["roster-drift"]
    assert {f["deck"] for f in drift} == {"pyforge-alpha", "pyforge-beta", "pyforge-genesis"}
    assert "the roster is 'alpha, beta, gamma'" in drift[0]["detail"]


def test_a_verb_list_that_moved_since_the_refresh_is_drifted(tree):
    contract = tree / "_bmad-output/projects/pyforge-alpha/planning-artifacts/specs/spec-pyforge-alpha/contract.md"
    contract.write_text(CONTRACT.replace("| `alpha show` | `--json` |", "| `alpha list` | `--json` |")
                        .replace("`alpha show item`", "`alpha list item`"))
    drift = _rules(_judge(tree))["verbs-drift"]
    assert [f["detail"] for f in drift] == [
        "alpha_verbs was recorded at the last refresh; contract.md adds list; contract.md no longer lists show"]
    assert drift[0]["surface"] == "presentations/pyforge-alpha/facts.yaml"
    assert drift[0]["line"] == _line_of(tree, "presentations/pyforge-alpha/facts.yaml", "id: alpha_verbs")


def test_facts_without_structural_rows_or_with_dream_log_rows_are_drifted(tree):
    _write(tree, "presentations/pyforge-beta/facts.yaml",
           _facts("pyforge-beta", _row("dream_log_2026-01-01", "2026-01-01")))
    details = [f["detail"] for f in _rules(_judge(tree))["facts-row"]]
    assert "no guild_stations row: re-derive the facts at the refresh (CAP-15)" in details
    assert "no beta_verbs row: record beta's verbs from its own --help at the refresh (CAP-15)" in details
    assert any(d.startswith("1 dream_log_<date> row(s)") for d in details)
    (tree / "presentations/pyforge-beta/facts.yaml").unlink()
    assert "no facts.yaml" in _rules(_judge(tree))["facts-row"][0]["detail"]


def test_a_structural_mark_that_differs_from_its_row_is_drifted(tree):
    _poster(tree, '<p><span data-fact="alpha_verbs">run, show, seed</span></p>')
    marks = _rules(_judge(tree))["mark-drift"]
    assert [f["detail"] for f in marks] == ['marks alpha_verbs "run, show, seed"; recorded "run, show"']


def test_a_cited_task_or_environment_pixi_does_not_declare_is_drifted(tree):
    _poster(tree, '<p><span class="code">pixi run -e local-shed deck-sync-proof</span></p>')
    details = sorted(f["detail"] for f in _rules(_judge(tree))["cited-task"])
    assert details == ["`pixi run -e local-shed`: pixi.toml declares no environment local-shed",
                       "`pixi run deck-sync-proof`: pixi.toml declares no task deck-sync-proof"]


def test_an_example_deck_is_held_to_current_names_only(tree):
    _write(tree, "presentations/example-deck/project/Example.dc.html",
           '<p>Story 3.1 on 2025-05-05; <span class="code">alpha seed</span> and '
           '<span class="code">scripts/gone.py</span>.</p>\n')
    report = _judge(tree)
    found = {f["rule"] for f in report["findings"] if f["deck"] == "example-deck"}
    assert found == {"cited-verb"}  # its narrative and paths are its own


def test_herald_docs_pages_are_judged_and_a_missing_page_is_named(tree):
    page = tree / deck_currency.HERALD_PAGES[0]
    page.write_text("---\nverified: 2026-01-01\n---\n# Page\n\nSince Story 4.2, run `alpha seed`.\n")
    rules = _rules(_judge(tree))
    assert {(f["deck"], f["surface"]) for f in rules["history-marker"] + rules["cited-verb"]} == {
        (deck_currency.HERALD_DOCS, deck_currency.HERALD_PAGES[0])}
    page.unlink()
    missing = _rules(_judge(tree))["missing-path"]
    assert missing[0]["surface"] == deck_currency.HERALD_PAGES[0]


def test_an_author_exemption_covers_its_line_or_region(tree):
    _write(tree, deck_currency.HERALD_PAGES[1],
           "# Troubleshoot\n\n<!-- deck-currency:ignore-start -->\n```\n$ alpha bogus\n```\n"
           "<!-- deck-currency:ignore-end -->\n\n<!-- deck-currency:ignore -->\n`alpha nope`\n\n`alpha gone`\n")
    verbs = _rules(_judge(tree))["cited-verb"]
    assert [f["detail"] for f in verbs] == [
        "`alpha gone`: alpha has no verb gone (the recorded verb list or contract.md)"]


def test_an_exemption_never_covers_a_history_marker_or_a_retired_capability(tree):
    _poster(tree, '<!-- deck-currency:ignore-start -->\n<p>Story 4.2 shipped it.</p>\n<p>CAP-2 seeds every deck.</p>\n'
                  '<p><span class="code">alpha bogus</span></p>\n<!-- deck-currency:ignore-end -->\n'
                  '<!-- deck-currency:ignore -->\n<p>Epic 9 and <span class="code">alpha nope</span></p>')
    rules = _rules(_judge(tree))
    assert sorted(f["detail"] for f in rules["history-marker"]) == ["a Story id: Story 4.2", "an Epic id: Epic 9"]
    assert [f["detail"].split(" is shown live")[0] for f in rules["retired-cap"]] == ["CAP-2"]
    assert "cited-verb" not in rules  # what an exemption may cover, it still covers


def test_an_ignore_start_without_an_end_is_a_finding_and_exempts_nothing(tree):
    _write(tree, deck_currency.HERALD_PAGES[1],
           "# Troubleshoot\n\n<!-- deck-currency:ignore-start -->\n`alpha bogus`\n\n`alpha gone`\n")
    rules = _rules(_judge(tree))
    assert rules["unclosed-ignore"] == [deck_currency.finding(
        deck_currency.HERALD_DOCS, deck_currency.HERALD_PAGES[1], 3, "unclosed-ignore",
        "deck-currency:ignore-start has no deck-currency:ignore-end after it: the region exempts nothing")]
    assert sorted(f["detail"].split(":")[0] for f in rules["cited-verb"]) == ["`alpha bogus`", "`alpha gone`"]


def test_an_ignore_end_alone_exempts_nothing(tree):
    _write(tree, deck_currency.HERALD_PAGES[1], "# Troubleshoot\n\n<!-- deck-currency:ignore-end -->\n`alpha bogus`\n")
    assert [f["detail"].split(":")[0] for f in _rules(_judge(tree))["cited-verb"]] == ["`alpha bogus`"]


# ------------------------------------------------- commands outside code markup

@pytest.mark.parametrize("markup", [
    "<table><tr><td>alpha seed</td><td>gone</td></tr></table>",
    '<svg viewBox="0 0 10 10"><text x="1" y="1">alpha seed</text></svg>',
    "<div>alpha seed pyforge-alpha</div>",
    "<p>$ pyforge alpha seed</p>",
])
def test_a_command_in_a_prose_segment_is_judged(tree, markup):
    _poster(tree, markup)
    verbs = _rules(_judge(tree))["cited-verb"]
    assert [f["detail"].split(":")[0] for f in verbs] in (["`alpha seed`"], ["`pyforge alpha seed`"])
    assert verbs[0]["line"] == _line_of(tree, POSTER_REL, "alpha seed")


def test_a_flag_in_a_prose_segment_is_judged(tree):
    _poster(tree, "<div>alpha run --turbo</div>")
    assert [f["detail"] for f in _rules(_judge(tree))["cited-flag"]] == [
        "`alpha run … --turbo`: alpha's contract.md names no --turbo for alpha run"]


@pytest.mark.parametrize("markup", [
    "<p>alpha is the station that runs.</p>",          # a prose word follows the program
    "<p>Run alpha seed later.</p>",                    # the segment does not begin with the program
    "<td>alpha</td>",                                  # a program alone
    "<p>the alpha seed</p>",
    "<table><tr><td>alpha renders</td><td>the page</td></tr></table>",   # the station as a sentence's subject
    "<div>alpha stories done, from its ledger</div>",
])
def test_running_text_that_names_a_station_is_not_a_command(tree, markup):
    _poster(tree, markup)
    assert "cited-verb" not in _rules(_judge(tree))


def test_a_markdown_prose_line_or_cell_is_a_segment(tree):
    _write(tree, deck_currency.HERALD_PAGES[2],
           "# Page\n\n| Command | What |\n|---|---|\n| alpha seed | gone |\n\n- alpha nope\n\nalpha runs fine.\n")
    details = sorted(f["detail"].split(":")[0] for f in _rules(_judge(tree))["cited-verb"])
    assert details == ["`alpha nope`", "`alpha seed`"]


def test_each_command_of_a_joined_run_in_prose_is_judged_on_its_own(tree):
    _poster(tree, "<div>alpha run --json · alpha show --depth → alpha seed</div>")
    rules = _rules(_judge(tree))
    assert [f["detail"] for f in rules["cited-flag"]] == [
        "`alpha show … --depth`: alpha's contract.md names no --depth for alpha show"]
    assert [f["detail"].split(":")[0] for f in rules["cited-verb"]] == ["`alpha seed`"]


def test_a_br_inside_code_ends_a_command(tree):
    """`<br>` lines in one code block are separate commands: a flag of the second is never
    judged against the first (`alpha run … --depth` would be a false finding)."""
    _poster(tree, '<p><span class="code">alpha run --json<br>alpha show item --depth 2</span></p>')
    assert "cited-flag" not in _rules(_judge(tree))


def test_a_quoted_message_s_colon_ends_the_command(tree):
    _poster(tree, '<pre>alpha: Error: alpha show item: supply one of --depth</pre>')
    assert "cited-flag" not in _rules(_judge(tree))


def test_deck_filter_judges_only_the_named_decks(tree):
    _poster(tree, "<p>Story 1.2</p>")
    _write(tree, "presentations/pyforge-beta/project/Beta Infographic standalone.html", "<p>Epic 9</p>\n")
    report = _judge(tree, "pyforge-beta")
    assert set(report["decks"]) == {"pyforge-beta"}
    assert {f["deck"] for f in report["findings"]} == {"pyforge-beta"}


# -------------------------------------------------------------- the contract

def test_json_report_carries_the_keys_doctor_reads_and_exits_zero_when_drifted(tree, capsys):
    _poster(tree, "<p>Story 1.2</p>")
    assert deck_currency.main(["--root", str(tree), "--json"]) == 0
    report = json.loads(capsys.readouterr().out)
    assert report["verdict"] == "drifted"
    assert report["schema_version"] == 1
    for f in report["findings"]:
        assert set(f) == {"deck", "surface", "line", "rule", "detail"}
        assert isinstance(f["line"], int) and f["line"] >= 1
    assert {"volatile", "unjudged", "decks", "root", "listing"} <= set(report)


def test_json_short_flag_and_text_mode(tree, capsys):
    assert deck_currency.main(["--root", str(tree), "-j"]) == 0
    assert json.loads(capsys.readouterr().out)["verdict"] == "current"
    assert deck_currency.main(["--root", str(tree)]) == 0
    out = capsys.readouterr().out.splitlines()
    assert out[-1].startswith("verdict   current: 0 finding(s) in 0 of 5 deck(s)")


@pytest.mark.parametrize("make_root", [
    lambda tmp: tmp / "nonexistent",
    lambda tmp: _write(tmp, "a-file", "x"),
    lambda tmp: (tmp / "empty").mkdir() or tmp / "empty",
])
def test_a_root_that_is_not_a_readable_tree_exits_two(tmp_path, capsys, make_root):
    assert deck_currency.main(["--root", str(make_root(tmp_path)), "--json"]) == 2
    captured = capsys.readouterr()
    assert captured.out == "" and "cannot run" in captured.err


def test_a_tree_without_its_roster_exits_two(tree, capsys):
    (tree / "docs/governance/guild-roster.json").unlink()
    assert deck_currency.main(["--root", str(tree), "--json"]) == 2
    assert "guild-roster.json" in capsys.readouterr().err


@pytest.mark.parametrize("decks", [["pyforge-nope"], ["pyforge-alpha", "pyforge-nope"], ["_design-systems"]])
def test_an_unknown_deck_exits_two_naming_the_slug(tree, capsys, decks):
    argv = ["--root", str(tree), "--json"]
    for deck in decks:
        argv += ["--deck", deck]
    assert deck_currency.main(argv) == 2
    captured = capsys.readouterr()
    assert captured.out == ""
    assert "cannot run" in captured.err and decks[-1] in captured.err


def test_usage_errors_exit_two():
    with pytest.raises(SystemExit) as exc:
        deck_currency.main(["--json"])  # --root is required
    assert exc.value.code == 2


def test_the_cli_runs_as_a_script_and_exits_two_on_a_missing_root(tmp_path):
    proc = subprocess.run([sys.executable, str(SCRIPT), "--root", str(tmp_path / "nope"), "--json"],
                          capture_output=True, text=True, check=False)
    assert proc.returncode == 2
    assert "Traceback" not in proc.stderr


# ----------------------------------------------------- tracked files, clones

git = pytest.mark.skipif(shutil.which("git") is None, reason="git is not installed")


def _git(root: Path, *args: str) -> None:
    subprocess.run(["git", "-C", str(root), *args], check=True, capture_output=True)


def _commit(root: Path) -> None:
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "-c", "user.name=t", "-c", "user.email=t@example.invalid", "commit", "-q", "-m", "fixture")


@git
def test_only_tracked_files_are_read_and_an_ignored_path_is_not_judged(tree):
    _write(tree, ".gitignore", ".steward/\n")
    _poster(tree, '<p>Budget in <span class="code">.steward/budget.yaml</span>.</p>')
    _commit(tree)
    # an untracked surface with a stale citation is not part of the tree being judged
    _write(tree, "presentations/pyforge-alpha/project/Scratch.dc.html", "<p>Story 1.1</p>\n")
    report = _judge(tree)
    assert report["listing"] == "git"
    assert report["verdict"] == "current", report["findings"]


@git
def test_the_check_runs_from_a_blobless_clone(tree, tmp_path):
    _write(tree, "old-history.txt", "a blob only an earlier commit holds\n")
    _commit(tree)
    (tree / "old-history.txt").unlink()
    _poster(tree, "<p>Epic 4 is history.</p>")
    _git(tree, "add", "-A")
    _git(tree, "-c", "user.name=t", "-c", "user.email=t@example.invalid", "commit", "-q", "-m", "second")
    clone = tmp_path / "clone"
    subprocess.run(["git", "clone", "-q", "--filter=blob:none",
                    "--upload-pack=git -c uploadpack.allowFilter=true upload-pack",
                    f"file://{tree}", str(clone)], check=True, capture_output=True)
    missing = subprocess.run(["git", "-C", str(clone), "rev-list", "--objects", "--all", "--missing=print"],
                             check=True, capture_output=True, text=True).stdout
    assert any(ln.startswith("?") for ln in missing.splitlines()), "the clone is not blobless"
    proc = subprocess.run([sys.executable, "-I", str(SCRIPT), "--root", str(clone), "--json"],
                          capture_output=True, text=True, check=False)
    assert proc.returncode == 0, proc.stderr
    report = json.loads(proc.stdout)
    assert report["listing"] == "git" and report["verdict"] == "drifted"
    assert [f["detail"] for f in report["findings"]] == ["an Epic id: Epic 4"]


@git
def test_the_judged_tree_supplies_data_never_code(tree, tmp_path):
    """A hook the judged repository configures (core.fsmonitor) never runs, through
    `git ls-files` or `git check-ignore`."""
    _poster(tree, '<p>See <span class="code">scripts/gone.py</span>.</p>')
    _commit(tree)
    marker = tmp_path / "hook-ran"
    hook = tmp_path / "fsmonitor-hook.sh"
    hook.write_text(f"#!/bin/sh\necho ran >> '{marker}'\nexit 1\n", encoding="utf-8")
    hook.chmod(0o755)
    _git(tree, "config", "core.fsmonitor", str(hook))
    _git(tree, "config", "core.untrackedCache", "true")
    subprocess.run(["git", "-C", str(tree), "ls-files"], check=True, capture_output=True)
    assert marker.exists(), "the planted hook does not run under a bare git call: the test proves nothing"
    marker.unlink()
    report = _judge(tree)
    assert report["listing"] == "git"
    assert [f["detail"] for f in _rules(report)["missing-path"]] == ["`scripts/gone.py`: the tree holds no such path"]
    assert not marker.exists(), "a git call of the check ran the judged repository's fsmonitor hook"


def test_a_pixi_environment_name_is_not_read_as_a_station_program() -> None:
    # `pixi run -e pyforge-atlas atlas-build`: pyforge-atlas is the value of -e, not the atlas program.
    segment = "pixi run -e pyforge-atlas atlas-build"
    assert deck_currency._ENV_FLAG_BEFORE.search(segment[: segment.index("pyforge-atlas")])
    assert deck_currency._ENV_FLAG_BEFORE.search("pixi run --environment=")
    assert not deck_currency._ENV_FLAG_BEFORE.search("run the station cli: ")
