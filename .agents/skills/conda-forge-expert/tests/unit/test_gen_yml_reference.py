"""`gen_yml_reference.py` reads the shape the recipe-format schema has today."""
from __future__ import annotations

import json
import re
from pathlib import Path

import pytest

# The schema conda-smithy's `bot` key points at, vendored for the lint tests (its license sits beside it).
_BOT_SCHEMA = Path(__file__).resolve().parents[1] / "fixtures" / "conda_smithy" / "cf_tick_schema.json"
_BOT_URL = "https://example.invalid/cf_tick_schema.json"

# The recipe schema keeps its top-level keys in two branches: a single-output and a
# multi-output recipe. A plain `properties` table is conda-forge.yml's shape.
_RECIPE_SCHEMA = {
    "oneOf": [{"$ref": "#/$defs/ComplexRecipe"}, {"$ref": "#/$defs/SimpleRecipe"}],
    "$defs": {
        "SimpleRecipe": {"properties": {"package": {"type": "object"}, "build": {"type": "object"}}},
        "ComplexRecipe": {"properties": {"outputs": {"type": "array"}, "build": {"type": "object"}}},
    },
}


@pytest.fixture
def generator(load_module):
    return load_module("gen_yml_reference.py")


def test_the_keys_of_every_branch_are_top_level_keys(generator):
    keys = [name for name, _ in generator.collect_top_level_keys(_RECIPE_SCHEMA)]

    assert keys == ["build", "outputs", "package"]
    doc = generator.render_doc("recipe", _RECIPE_SCHEMA)
    assert "## Top-level keys (3)" in doc
    assert "### `outputs`" in doc


def test_a_schema_with_plain_properties_reads_as_before(generator):
    schema = {"properties": {"provider": {"type": "object"}, "bot": {"type": "object"}}}

    assert [name for name, _ in generator.collect_top_level_keys(schema)] == ["bot", "provider"]


def test_the_recipe_reference_names_the_two_defaults_the_schema_has_wrong(generator):
    """The schema says `error` for both; rattler-build's default for both is `ignore`."""
    doc = generator.render_doc("recipe", _RECIPE_SCHEMA)
    note = next(line for line in doc.splitlines() if "in the schema" in line and "wrong" in line)

    assert "`overlinking_behavior`" in note
    assert "`overdepending_behavior`" in note
    assert "`ignore`" in note


def _anchor(heading: str) -> str:
    """The anchor GitHub gives a heading: lower case, spaces to hyphens, every other sign but `_` and `-` gone."""
    kept = "".join(c for c in heading.lower() if c.isalnum() or c in "_- ")
    return kept.replace(" ", "-")


def test_every_link_of_the_page_leads_somewhere(generator):
    """Upstream's descriptions link to its own site as `/docs/...`, which is no page here."""
    schema = {
        "properties": {
            "$schema": {"type": "string"},
            "build_platform": {
                "type": "object",
                "description": "See [the matrix](/docs/maintainer/knowledge_base/#build-matrices).",
                "properties": {
                    "linux_64": {"type": "string", "description": "See [output](/docs/maintainer/infrastructure#o)."}
                },
            },
            "os version": {"type": "string"},
        },
    }

    doc = generator.render_doc("conda-forge", schema)

    anchors = {_anchor(heading) for heading in re.findall(r"(?m)^#+ (.+)$", doc)}
    links = re.findall(r"\]\(#([^)]+)\)", doc)
    assert len(links) == 3
    assert [link for link in links if link not in anchors] == []
    assert "](/" not in doc
    assert "[the matrix](https://conda-forge.org/docs/maintainer/knowledge_base/#build-matrices)" in doc
    assert "[output](https://conda-forge.org/docs/maintainer/infrastructure#o)" in doc


def _messages() -> dict:
    return {
        "categories": {},
        "messages": [
            {"name": "NoarchPythonTestLatest", "identifier": "R1-004", "kind": "lint", "skippable": True,
             "deprecated_in": "", "documentation": "Cover both ends | of the range.\n\nMore text.", "message": "m"},
            {"name": "RustLicenses", "identifier": "R-031", "kind": "lint", "skippable": False,
             "deprecated_in": "", "documentation": "<https://conda-forge.org/docs/>", "message": "Bundle the licenses."},
            {"name": "PinnedNumpy", "identifier": "R-017", "kind": "hint", "skippable": False,
             "deprecated_in": "2026.1", "documentation": "See <https://conda-forge.org/docs/>", "message": "Use pinning."},
        ],
    }


def _conda_forge_schema() -> dict:
    return {
        "properties": {
            "bot": {"$ref": _BOT_URL, "default": {}},
            "linter": {"$ref": "#/$defs/LinterConfig"},
        },
        "$defs": {"LinterConfig": {"type": "object", "properties": {"skip": {"type": "array"}}}},
    }


def _section(doc: str, heading: str) -> str:
    """The text under a heading, up to the next heading of its level or above."""
    level = heading.split(" ")[0]
    rest = doc.split(f"\n{heading}\n", 1)[1]
    return re.split(rf"(?m)^#{{1,{len(level)}}} ", rest, maxsplit=1)[0]


@pytest.fixture
def sources(tmp_path):
    """A local file for each source of the conda-forge.yml page, as an air-gapped run passes them."""
    files = {
        "conda-forge": _conda_forge_schema(),
        "bot": json.loads(_BOT_SCHEMA.read_text()),
        "linter-messages": _messages(),
    }
    for name, body in files.items():
        (tmp_path / f"{name}.json").write_text(json.dumps(body))
    return tmp_path


def _run(generator, monkeypatch, folder: Path, names: list[str]) -> Path:
    """Run the script for the conda-forge.yml page with the network refused; the page's path."""
    def refuse(*_args, **_kwargs):
        raise OSError("no network in this test")

    monkeypatch.setattr(generator.urllib.request, "urlopen", refuse)
    argv = ["gen_yml_reference.py", "--target", "conda-forge", "--out-dir", str(folder)]
    for name in names:
        argv += ["--schema-file", f"{name}={folder / (name + '.json')}"]
    monkeypatch.setattr("sys.argv", argv)
    generator.main()
    return folder / generator.SCHEMAS["conda-forge"]["out_name"]


def test_the_page_lists_every_key_of_the_bot_block(generator, monkeypatch, sources):
    doc = _run(generator, monkeypatch, sources, ["conda-forge", "bot", "linter-messages"]).read_text()
    bot = json.loads(_BOT_SCHEMA.read_text())

    section = _section(doc, "### `bot`")
    assert [key for key in bot["properties"] if f"| `{key}` |" not in section] == []
    assert "| `check_solvable` | `boolean` \\| `null` | `true` |" in section
    assert '| `inspection` | `BotConfigInspectionChoice` \\| `null` | `"hint"` |' in section
    # The keys below `version_updates`, and each value a choice allows, are in the definitions.
    updates = _section(doc, "### `BotConfigVersionUpdates`")
    assert [key for key in bot["$defs"]["BotConfigVersionUpdates"]["properties"] if f"| `{key}` |" not in updates] == []
    choices = _section(doc, "### `BotConfigInspectionChoice`")
    assert [v for v in bot["$defs"]["BotConfigInspectionChoice"]["enum"] if f'`"{v}"`' not in choices] == []
    assert f"<{_BOT_URL}>" in doc


def test_the_page_says_which_lint_messages_linter_skip_takes(generator, monkeypatch, sources):
    doc = _run(generator, monkeypatch, sources, ["conda-forge", "bot", "linter-messages"]).read_text()

    assert "[Lint messages](#lint-messages)" in _section(doc, "### `linter`")
    rows = [line for line in _section(doc, "## Lint messages").splitlines() if line.startswith("| `")]
    assert rows == [
        "| `PinnedNumpy` | R-017 | hint (retired in 2026.1) | no | Use pinning. |",
        "| `RustLicenses` | R-031 | lint | no | Bundle the licenses. |",
        "| `NoarchPythonTestLatest` | R1-004 | lint | yes | Cover both ends \\| of the range. |",
    ]


@pytest.mark.parametrize("missing", ["conda-forge", "bot", "linter-messages"])
def test_a_source_that_cannot_be_read_writes_no_page(generator, monkeypatch, sources, capsys, missing):
    names = [name for name in ("conda-forge", "bot", "linter-messages") if name != missing]

    with pytest.raises(SystemExit) as stop:
        _run(generator, monkeypatch, sources, names)

    assert stop.value.code == 2
    assert f"[{missing}] failed to load" in capsys.readouterr().err
    assert not (sources / generator.SCHEMAS["conda-forge"]["out_name"]).exists()


def test_two_definitions_of_one_name_are_refused(generator):
    with pytest.raises(ValueError, match="`bot` defines LinterConfig"):
        generator.inline_external_refs(_conda_forge_schema(), {"bot": {"$defs": {"LinterConfig": {}}}})


def test_the_committed_page_names_every_key_of_the_bot_block(generator):
    doc = (generator.REFERENCE_DIR / generator.SCHEMAS["conda-forge"]["out_name"]).read_text()
    section = _section(doc, "### `bot`")

    assert [key for key in json.loads(_BOT_SCHEMA.read_text())["properties"] if f"| `{key}` |" not in section] == []


def test_the_committed_page_has_a_row_for_every_name_linter_skip_takes(generator):
    """The page carries conda-smithy's own list of those names, in the definition `Lints`."""
    doc = (generator.REFERENCE_DIR / generator.SCHEMAS["conda-forge"]["out_name"]).read_text()
    allowed = next(line for line in _section(doc, "### `Lints`").splitlines() if "Allowed values" in line)
    table = _section(doc, "## Lint messages")
    rows = [[cell.strip() for cell in line.split(" | ")] for line in table.splitlines() if line.startswith("| `")]

    assert {row[0].strip("| `") for row in rows if row[3] == "yes"} == set(re.findall(r'`"(\w+)"`', allowed))
    assert f"The {len(rows)} messages" in table
    assert {row[2] for row in rows} == {"lint", "hint"}
    assert [row[0] for row in rows if row[4].startswith(("http", "<http", "See <http"))] == []
