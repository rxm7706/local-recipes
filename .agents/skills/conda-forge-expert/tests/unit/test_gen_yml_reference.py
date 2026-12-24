"""`gen_yml_reference.py` reads the shape the recipe-format schema has today."""
from __future__ import annotations

import re

import pytest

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
