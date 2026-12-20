"""Story 28.8 (SPEC-marshal-token-economy CAP-5) -- the pure half of the
``derived-context`` layer.

Marshal Story 139.13 (MARSHL-CAP-178 as amended 2026-12-06): v7's build compiles no epic-context
distill and keeps no continuity extract, so the layer declares nothing. The declaration over a listing of the v6
``planning-artifacts/`` folder, its source vocabulary and the freshness mapping went with it, and so did their
tests (twenty-one ids). What stays is pinned here: the layer's name and reads, the mode ``refresh`` reports, the
manifest shape the bundle hashes, the scribe grammar's argv and report parser, and the two Tier-3 paths doctor's
Tier-3 table cites.
"""

from __future__ import annotations

from pathlib import Path

from pyforge.marshal.core import derived_context as derived
from pyforge.marshal.core.policy import CONTEXT_LAYER_NAMES

_IMPL = "_bmad-output/projects/pyforge-marshal/implementation-artifacts"


def test_layer_name_is_a_member_of_the_closed_context_vocabulary():
    """Story 28.1 owns the closed 5-layer matrix; a renamed layer must not
    silently orphan this story's consumer."""
    assert derived.DERIVED_CONTEXT_LAYER in CONTEXT_LAYER_NAMES


def test_the_mode_refresh_reports_is_none_declared():
    assert getattr(derived, "MODE_NONE_DECLARED", None) == "none-declared"


def test_the_module_declares_nothing_from_the_v6_planning_folder():
    """No reader of ``planning-artifacts/`` is left to declare a distill's sources from."""
    gone = (
        "planning_artifacts_relpath",
        "planning_specs_relpath",
        "declare_derived_context",
        "select_sources",
        "EPIC_CONTEXT_SOURCE_PATTERNS",
        "continuity_source_pattern",
        "resolve_freshness",
    )
    assert [name for name in gone if hasattr(derived, name)] == []
    assert [name for name in gone if name in derived.__all__] == []


class TestTier3Paths:
    """The two Tier-3 paths doctor's Tier-3 table names as marshal's writers, unchanged by Story 139.13."""

    def test_the_epic_context_and_continuity_paths_sit_side_by_side_in_tier_3(self):
        epic_context = derived.epic_context_output_relpath("pyforge-marshal", "28")
        continuity = derived.continuity_output_relpath("pyforge-marshal", "28")
        assert epic_context == f"{_IMPL}/epic-28-context.md"
        assert continuity == f"{_IMPL}/epic-28-continuity.md"
        assert Path(continuity).parent == Path(epic_context).parent


class TestManifest:
    def test_payload_is_json_safe_sorted_and_key_complete(self):
        declarations = (
            derived.DerivedArtifactDeclaration(name="b", sources=("y.md", "x.md"), output=None),
            derived.DerivedArtifactDeclaration(name="a", sources=("z.md",), output="out.md"),
        )
        payload = derived.manifest_payload(declarations)
        assert list(payload) == ["artifacts"]
        names = [entry["name"] for entry in payload["artifacts"]]
        assert names == ["a", "b"]
        for entry in payload["artifacts"]:
            assert set(entry) == {"name", "sources", "output"}
            assert isinstance(entry["sources"], list)

    def test_an_empty_declaration_is_an_empty_list(self):
        assert derived.manifest_payload(()) == {"artifacts": []}


class TestGrammar:
    def test_argv_is_the_declared_scribe_refresh_grammar(self):
        assert derived.render_scribe_refresh_argv("/x/scribe", "/tmp/m.json") == (
            "/x/scribe",
            "index",
            "refresh",
            "--declare",
            "/tmp/m.json",
        )

    def test_parses_scribes_own_report_line(self):
        parsed = derived.parse_refresh_report("refreshed: a, b; skipped (unchanged): c -> /x/cocoindex-index.json\n")
        assert parsed == (("a", "b"), ("c",))

    def test_parses_the_empty_sides(self):
        assert derived.parse_refresh_report("refreshed: (none); skipped (unchanged): (none) -> /x.json") == ((), ())

    def test_strips_the_optional_per_artifact_count_suffix(self):
        parsed = derived.parse_refresh_report("refreshed: graphify-ingest (1 node(s)); skipped (unchanged): move-list")
        assert parsed == (("graphify-ingest",), ("move-list",))

    def test_a_warning_preamble_never_shadows_the_report(self):
        parsed = derived.parse_refresh_report(
            "warning: refreshed: bogus; skipped (unchanged): bogus\n"
            "refreshed: real; skipped (unchanged): (none) -> /x.json\n"
        )
        assert parsed == (("real",), ())

    def test_no_report_line_is_none_not_an_empty_answer(self):
        assert derived.parse_refresh_report("Usage: scribe index refresh") is None


class TestLayerReads:
    def test_absent_layer_reads_off(self):
        assert derived.layer_enabled(None) is False
        assert derived.layer_enabled({}) is False
        assert derived.layer_aggressiveness(None) is None

    def test_declared_layer_reads_through(self):
        layer = {"enabled": True, "aggressiveness": "high"}
        assert derived.layer_enabled(layer) is True
        assert derived.layer_aggressiveness(layer) == "high"

    def test_a_non_string_aggressiveness_is_not_invented(self):
        assert derived.layer_aggressiveness({"enabled": True, "aggressiveness": 3}) is None
