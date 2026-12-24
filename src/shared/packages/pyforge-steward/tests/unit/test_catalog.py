"""Stories 60.1–60.4 — estate BMAD catalog config, publish + review, ship
backends and thin browse indexes (STEWRD-CAP-117..120 and STEWRD-CAP-123;
the oracle map holds CAP-117..121 as one row).

Git is the edit store; backends and sources are declared in ``catalog.yaml``
and bound to plugins; a new backend or source is a plugin, not a rewrite.
"""

from __future__ import annotations

import argparse
import json
import textwrap
from pathlib import Path

import pytest
import yaml

from pyforge.steward.bootstrap import repo_root
from pyforge.steward.catalog import (
    BROWSE_INDEX_RELATIVE,
    CATALOG_RELATIVE,
    CLAUDE_MANIFEST_RELATIVE,
    CODEX_MANIFEST_RELATIVE,
    FRAME_INDEX_RELATIVE,
    KIND_FRAME,
    KIND_MODULE,
    MARKETPLACE_ROOT_RELATIVE,
    PUBLISH_TRUST_TIERS,
    STATES,
    TIER_BMAD_CERTIFIED,
    TIER_UNVERIFIED,
    TRUST_TIERS,
    BackendDecl,
    BackendRegistry,
    CatalogConfigError,
    CatalogDuty,
    CatalogEngine,
    CatalogSourcePlugin,
    CondaChannelBackend,
    EstateListingsSource,
    GitBundleBackend,
    Listing,
    Mirror,
    ObjectStorageBackend,
    ShipBackendPlugin,
    SourceContext,
    SourceRegistry,
    _github_owner_repo,
    default_catalog_dir,
    load_config,
    mirror_git_url,
)
from pyforge.steward.cli import EXIT_FAILED, EXIT_OK, EXIT_USAGE, build_parser, main, resolve_duty
from pyforge.steward.frames import EXPECTED_COUNT, preflight_frames
from pyforge.steward.suite import ACTIVE_SUITE_PACKAGES, INSTALL_CLASS_MODULE, SUITE_PACKAGES

# Story 117.4 (STEWRD-CAP-175): this module reads the live tree outside its package, so it runs in the
# station's live-tree half (pyforge-<station>-live-test) and fires on what it reads, not on every edit of the package.
pytestmark = pytest.mark.live_tree

# ---------------------------------------------------------------------------
# helpers
# ---------------------------------------------------------------------------

_HEADER = """\
catalog:
  name: test-catalog
  display_name: Test catalog
  owner: tester
  description: a test catalog
  edit_store:
    kind: git
    repo: tester/repo
    path: catalog
    mirrors: []
"""

# The members the suite still wields (operator ruling 2026-12-18 (dn)): bmad-builder, bmad-creative-intelligence-suite and
# bmad-utility-skills left the active set, so the catalog does not list them (DW-steward-164-6).
_WIELDED_MODULES = [p.name for p in ACTIVE_SUITE_PACKAGES if p.install_class == INSTALL_CLASS_MODULE]
_WIELDED_MODULE_COUNT = len(_WIELDED_MODULES)


def _write_catalog(tmp_path: Path, body: str, *, header: str = _HEADER) -> Path:
    """Write ``catalog/catalog.yaml`` under ``tmp_path`` and return the catalog dir."""
    catalog_dir = tmp_path / "catalog"
    catalog_dir.mkdir(parents=True, exist_ok=True)
    (catalog_dir / "catalog.yaml").write_text(header + textwrap.dedent(body), encoding="utf-8")
    return catalog_dir


def _write_estate_catalog(tmp_path: Path, body: str, *, header: str = _HEADER) -> Path:
    """Estate layout: ``src/shared/packages/pyforge-steward/catalog`` (Story 60.4 indexes)."""
    catalog_dir = tmp_path / CATALOG_RELATIVE
    catalog_dir.mkdir(parents=True, exist_ok=True)
    (catalog_dir / "catalog.yaml").write_text(header + textwrap.dedent(body), encoding="utf-8")
    return catalog_dir


def _engine(tmp_path: Path, body: str, *, root: Path | None = None) -> CatalogEngine:
    catalog_dir = _write_catalog(tmp_path, body)
    config = load_config(catalog_dir / "catalog.yaml")
    return CatalogEngine(root if root is not None else tmp_path, config, catalog_dir=catalog_dir)


def _browse_index_engine(tmp_path: Path, body: str) -> CatalogEngine:
    """Catalog at ``CATALOG_RELATIVE`` so Story 60.4 browse indexes render."""
    catalog_dir = _write_estate_catalog(tmp_path, body)
    config = load_config(catalog_dir / "catalog.yaml")
    return CatalogEngine(tmp_path, config, catalog_dir=catalog_dir)


class _CustomSource(CatalogSourcePlugin):
    """A source registered from outside the engine — the I/O-matrix row."""

    def __init__(self, rows: list[Listing] | None = None, plugin_name: str = "x") -> None:
        self._rows = rows if rows is not None else []
        self._name = plugin_name

    @property
    def name(self) -> str:
        return self._name

    def listings(self, ctx: SourceContext) -> list[Listing]:
        assert isinstance(ctx, SourceContext)
        return list(self._rows)


class _RaisingSource(CatalogSourcePlugin):
    def __init__(self, exc: Exception, plugin_name: str = "boom") -> None:
        self._exc = exc
        self._name = plugin_name

    @property
    def name(self) -> str:
        return self._name

    def listings(self, ctx: SourceContext) -> list[Listing]:
        raise self._exc


class _CustomBackend(ShipBackendPlugin):
    @property
    def name(self) -> str:
        return "y"

    def snapshot_target(self, decl: BackendDecl) -> str:
        return f"custom://{decl.name}"

    def ship(self, ctx, decl: BackendDecl):
        from pyforge.steward.catalog import ShipBackendResult

        return ShipBackendResult(target=f"custom://{decl.name}", artifacts=(str(ctx.snapshot_dir),))


def _row(name: str, source: str, **overrides) -> Listing:
    base = dict(
        name=name,
        kind=KIND_MODULE,
        source=source,
        trust_tier=TIER_UNVERIFIED,
        description=f"{name} desc",
        repository=f"https://github.com/acme/{name}",
    )
    base.update(overrides)
    return Listing(**base)


def _ns(**kwargs) -> argparse.Namespace:
    base = {"catalog_verb": "check", "json": False, "catalog": None, "check": False}
    base.update(kwargs)
    return argparse.Namespace(**base)


def _claude(engine: CatalogEngine) -> dict:
    return json.loads(engine.manifests()[CLAUDE_MANIFEST_RELATIVE.as_posix()])


# ---------------------------------------------------------------------------
# config load — the named failures
# ---------------------------------------------------------------------------


def test_load_config_missing_file_is_a_named_failure(tmp_path: Path) -> None:
    with pytest.raises(CatalogConfigError, match="catalog config not found"):
        load_config(tmp_path / "nope.yaml")


def test_load_config_malformed_yaml_is_a_named_failure(tmp_path: Path) -> None:
    path = tmp_path / "catalog.yaml"
    path.write_text("catalog: [unclosed\n", encoding="utf-8")
    with pytest.raises(CatalogConfigError, match="malformed YAML"):
        load_config(path)


def test_load_config_non_mapping_is_a_named_failure(tmp_path: Path) -> None:
    path = tmp_path / "catalog.yaml"
    path.write_text("- just\n- a list\n", encoding="utf-8")
    with pytest.raises(CatalogConfigError, match="top-level document must be a mapping"):
        load_config(path)


def test_load_config_unknown_state_is_a_named_failure(tmp_path: Path) -> None:
    catalog_dir = _write_catalog(
        tmp_path,
        """
        sources:
          s:
            plugin: p
            state: maybe
        """,
    )
    with pytest.raises(CatalogConfigError, match="'sources.s.state' = 'maybe' is not one of"):
        load_config(catalog_dir / "catalog.yaml")


def test_load_config_missing_plugin_on_an_on_row_is_a_named_failure(tmp_path: Path) -> None:
    catalog_dir = _write_catalog(
        tmp_path,
        """
        backends:
          b:
            state: "on"
        """,
    )
    with pytest.raises(CatalogConfigError, match="'backends.b' is 'on' but names no 'plugin'"):
        load_config(catalog_dir / "catalog.yaml")


def test_load_config_null_plugin_is_an_empty_slot_only_while_off(tmp_path: Path) -> None:
    catalog_dir = _write_catalog(
        tmp_path,
        """
        sources:
          slot: {plugin: null, state: "off"}
          later: {state: available}
        """,
    )
    config = load_config(catalog_dir / "catalog.yaml")
    assert [(s.name, s.plugin, s.state) for s in config.sources] == [
        ("slot", None, "off"),
        ("later", None, "available"),
    ]
    engine = CatalogEngine(tmp_path, config, catalog_dir=catalog_dir)
    assert engine.render(write=True).ok
    report = engine.check()
    assert report.ok
    assert report.slots == ("slot", "later")
    assert [(s["plugin"], s["bound"]) for s in report.sources] == [(None, False), (None, False)]
    catalog_dir = _write_catalog(tmp_path, 'sources:\n  slot: {plugin: "", state: "off"}\n')
    with pytest.raises(CatalogConfigError, match="'sources.slot.plugin' must be null"):
        load_config(catalog_dir / "catalog.yaml")


def test_load_config_rejects_a_boolean_or_empty_declaration_key(tmp_path: Path) -> None:
    catalog_dir = _write_catalog(tmp_path, 'backends:\n  on: {plugin: p, state: "off"}\n')
    with pytest.raises(CatalogConfigError, match="'backends' key True must be a non-empty string"):
        load_config(catalog_dir / "catalog.yaml")
    catalog_dir = _write_catalog(tmp_path, 'sources:\n  "": {plugin: p, state: "off"}\n')
    with pytest.raises(CatalogConfigError, match="'sources' key '' must be a non-empty string"):
        load_config(catalog_dir / "catalog.yaml")


def test_load_config_rejects_a_misspelled_top_level_section(tmp_path: Path) -> None:
    catalog_dir = _write_catalog(tmp_path, 'backend:\n  b: {plugin: p, state: "on"}\nsourcez: {}\n')
    with pytest.raises(CatalogConfigError, match=r"unknown top-level key\(s\) \['backend', 'sourcez'\]"):
        load_config(catalog_dir / "catalog.yaml")


def test_load_config_requires_git_as_the_edit_store(tmp_path: Path) -> None:
    header = _HEADER.replace("kind: git", "kind: svn")
    catalog_dir = _write_catalog(tmp_path, "", header=header)
    with pytest.raises(CatalogConfigError, match="'catalog.edit_store.kind' = 'svn'; git is the edit store"):
        load_config(catalog_dir / "catalog.yaml")


def test_load_config_rejects_dedicated_repo(tmp_path: Path) -> None:
    header = _HEADER.replace("mirrors: []", "dedicated_repo: tester/catalog")
    catalog_dir = _write_catalog(tmp_path, "", header=header)
    with pytest.raises(CatalogConfigError, match="dedicated_repo' was replaced by 'mirrors'"):
        load_config(catalog_dir / "catalog.yaml")


def _mirrors(*entries: str) -> str:
    """The ``mirrors:`` block at ``edit_store``'s indent (a mis-indented block is a YAML error, not a grammar test)."""
    return "mirrors:\n" + "".join(f"    - {entry}\n" for entry in entries)


@pytest.mark.parametrize(
    ("value", "needle"),
    [
        ("mirrors: https://github.com/x/y\n", "must be a list"),
        (_mirrors("{host: https://git.example, repo: acme/local-recipes}"), "host' must be a hostname"),
        (_mirrors("{host: git.example/org, repo: acme/local-recipes}"), "host' must be a hostname"),
        (_mirrors("{host: git.example, repo: not-a-repo}"), "repo' must be an owner/repo"),
        (_mirrors("{host: git.example, repo: acme/local-recipes, path: extra}"), "unknown key"),
        (_mirrors("git.example"), "must be a mapping"),
        # review 2026-10-28, row 15: userinfo, a query, a fragment, a bad label, a bad port, a duplicate
        (_mirrors("{host: 'ci:TOKEN@ghe.example', repo: acme/local-recipes}"), "host' must be a hostname"),
        (_mirrors("{host: 'ghe.example?x=1', repo: acme/local-recipes}"), "host' must be a hostname"),
        (_mirrors("{host: 'ghe.example#frag', repo: acme/local-recipes}"), "host' must be a hostname"),
        (_mirrors("{host: -ghe.example, repo: acme/local-recipes}"), "host' must be a hostname"),
        (_mirrors("{host: 'ghe.example:port', repo: acme/local-recipes}"), "host' must be a hostname"),
        (
            _mirrors("{host: ghe.example, repo: acme/local-recipes}", "{host: GHE.example, repo: acme/local-recipes}"),
            "repeats mirror",
        ),
        # loop 2, row 28: the port is bounded, and the duplicate key folds the repo's case too
        (_mirrors("{host: 'ghe.example:0', repo: acme/local-recipes}"), "port 0 is not in 1-65535"),
        (_mirrors("{host: 'ghe.example:99999', repo: acme/local-recipes}"), "port 99999 is not in 1-65535"),
        (
            _mirrors("{host: ghe.example, repo: acme/local-recipes}", "{host: ghe.example, repo: Acme/Local-Recipes}"),
            "repeats mirror",
        ),
    ],
)
def test_load_config_mirrors_must_be_host_and_owner_repo(tmp_path: Path, value: str, needle: str) -> None:
    header = _HEADER.replace("mirrors: []\n", value)
    catalog_dir = _write_catalog(tmp_path, "", header=header)
    with pytest.raises(CatalogConfigError, match=needle):
        load_config(catalog_dir / "catalog.yaml")


@pytest.mark.parametrize(
    ("body", "needle"),
    [
        ("catalog: 3\n", "'catalog' section missing"),
        ("catalog:\n  name: x\n  owner: ''\n", "'catalog.owner' is required"),
        ("catalog:\n  name: x\n  owner: o\n", "'catalog.edit_store' section missing"),
        (
            "catalog:\n  name: x\n  owner: o\n  edit_store: {kind: git, repo: r, path: p, dedicated_repo: 7}\n",
            "dedicated_repo' was replaced by 'mirrors'",
        ),
        (_HEADER + "sources: [a]\n", "'sources' section must be a mapping"),
        (_HEADER + "sources:\n  s: plugin\n", "'sources.s' must be a mapping"),
    ],
)
def test_load_config_other_named_failures(tmp_path: Path, body: str, needle: str) -> None:
    path = tmp_path / "catalog.yaml"
    path.write_text(body, encoding="utf-8")
    with pytest.raises(CatalogConfigError, match=needle):
        load_config(path)


def test_load_config_normalizes_bare_yaml_booleans_to_state_words(tmp_path: Path) -> None:
    """Bare ``on``/``off`` are YAML 1.1 booleans — accepted as the words they were."""
    catalog_dir = _write_catalog(
        tmp_path,
        """
        backends:
          a: {plugin: pa, state: on, channel: c}
          b: {plugin: pb, state: off}
          c: {plugin: pc, state: available}
        """,
    )
    config = load_config(catalog_dir / "catalog.yaml")
    assert [b.state for b in config.backends] == list(STATES)
    assert config.backends[0].options == {"channel": "c"}
    assert config.edit_store.mirrors == ()
    assert config.display_name == "Test catalog"


def test_load_config_empty_display_name_falls_back_to_name(tmp_path: Path) -> None:
    for header in (
        _HEADER.replace("display_name: Test catalog", 'display_name: ""'),
        _HEADER.replace("display_name: Test catalog", "display_name: 7"),
        _HEADER.replace("  display_name: Test catalog\n", ""),
    ):
        catalog_dir = _write_catalog(tmp_path, "", header=header)
        config = load_config(catalog_dir / "catalog.yaml")
        assert config.display_name == "test-catalog"
        engine = CatalogEngine(tmp_path, config, catalog_dir=catalog_dir)
        codex = json.loads(engine.manifests()[CODEX_MANIFEST_RELATIVE.as_posix()])
        assert codex["interface"] == {"displayName": "test-catalog"}


# ---------------------------------------------------------------------------
# registries — a plugin slot, not a rewrite
# ---------------------------------------------------------------------------


def test_duplicate_registration_raises() -> None:
    sources = SourceRegistry()
    sources.register(_CustomSource())
    with pytest.raises(ValueError, match="source 'x' is already registered"):
        sources.register(_CustomSource())
    backends = BackendRegistry()
    backends.register(_CustomBackend())
    with pytest.raises(ValueError, match="backend 'y' is already registered"):
        backends.register(_CustomBackend())
    assert sources.names() == ["x"] and backends.names() == ["y"]
    assert "x" in sources and "nope" not in sources
    with pytest.raises(KeyError):
        sources.get("nope")


def test_engine_self_registers_the_defaults(tmp_path: Path) -> None:
    engine = _engine(tmp_path, "")
    assert engine.sources.names() == ["estate-frames", "estate-listings", "wielded-suite"]
    assert engine.backends.names() == ["conda-channel", "git-bundle", "object-storage"]


def test_io_matrix_new_source_is_a_plugin_slot_not_a_rewrite(tmp_path: Path) -> None:
    """Declare a new source + backend `on`; without the plugins → `slot-unbound`
    only; register them on the engine (no engine edit) → ok."""
    engine = _engine(
        tmp_path,
        """
        backends:
          mine: {plugin: y, state: "on"}
        sources:
          extra: {plugin: x, state: "on"}
        """,
    )
    assert engine.render(write=True).ok  # manifests in sync so binding is the only question
    report = engine.check()
    assert [f.code for f in report.findings] == ["slot-unbound", "slot-unbound"]
    assert {f.subject for f in report.findings} == {"backends.mine", "sources.extra"}
    assert report.ok is False

    engine.sources.register(_CustomSource([_row("thing", "extra")]))
    engine.backends.register(_CustomBackend())
    assert engine.render(write=True).ok
    report = engine.check()
    assert report.ok, report.findings
    assert report.listing_count == 1
    assert [b["snapshot_target"] for b in report.backends] == ["custom://mine"]
    assert [s["listings"] for s in report.sources] == [1]
    assert report.slots == ()


def test_declared_off_without_a_plugin_is_a_slot_and_ok(tmp_path: Path) -> None:
    engine = _engine(
        tmp_path,
        """
        backends:
          later: {plugin: nope, state: available}
        sources:
          skills: {plugin: skillsctl, state: "off"}
        """,
    )
    assert engine.render(write=True).ok
    report = engine.check()
    assert report.ok
    assert report.slots == ("later", "skills")
    assert [b["bound"] for b in report.backends] == [False]
    assert [s["bound"] for s in report.sources] == [False]


def test_a_backend_that_raises_never_aborts_check(tmp_path: Path) -> None:
    class Broken(ShipBackendPlugin):
        @property
        def name(self) -> str:
            return "broken"

        def snapshot_target(self, decl: BackendDecl) -> str:
            raise RuntimeError("boom")

        def ship(self, ctx, decl: BackendDecl):

            raise RuntimeError("boom-ship")

    engine = _engine(tmp_path, 'backends:\n  b: {plugin: broken, state: "on"}\n')
    engine.backends.register(Broken())
    assert engine.render(write=True).ok
    report = engine.check()
    assert [f.code for f in report.findings] == ["config-backend"]
    assert "boom" in report.findings[0].message
    assert report.backends[0]["snapshot_target"] is None


def test_a_source_that_raises_anything_is_a_config_source_finding_and_others_still_run(
    tmp_path: Path,
) -> None:
    engine = _engine(
        tmp_path,
        """
        sources:
          bad: {plugin: boom, state: "on"}
          good: {plugin: x, state: "on"}
        """,
    )
    engine.sources.register(_RaisingSource(UnicodeDecodeError("utf-8", b"\xff", 0, 1, "bad byte")))
    engine.sources.register(_CustomSource([_row("fine", "good")]))
    report = engine.check()
    assert [(f.code, f.subject) for f in report.findings] == [("config-source", "sources.bad")]
    assert report.findings[0].message.startswith("UnicodeDecodeError: ")
    assert [s["listings"] for s in report.sources] == [0, 1]
    assert [r.name for r in engine.listings()] == ["fine"]


def test_a_raising_source_refuses_render_and_render_check(tmp_path: Path) -> None:
    engine = _engine(
        tmp_path,
        """
        sources:
          bad: {plugin: boom, state: "on"}
          good: {plugin: x, state: "on"}
        """,
    )
    engine.sources.register(_RaisingSource(RuntimeError("plugin author bug")))
    engine.sources.register(_CustomSource([_row("fine", "good")]))
    rendered = engine.render(write=True)
    assert rendered.ok is False
    assert [(f.code, f.subject) for f in rendered.findings] == [("config-source", "sources.bad")]
    assert "RuntimeError: plugin author bug" in rendered.findings[0].message
    assert rendered.manifests == {} and rendered.written == ()
    assert not (engine.catalog_dir / CLAUDE_MANIFEST_RELATIVE).exists()
    assert not (engine.catalog_dir / CODEX_MANIFEST_RELATIVE).exists()
    assert [f.code for f in engine.drift()] == ["config-source"]  # never "in sync"


# ---------------------------------------------------------------------------
# every listing names a source
# ---------------------------------------------------------------------------


def _write_review(reviews_dir: Path, name: str, *, tier: str = "community-reviewed") -> Path:
    reviews_dir.mkdir(parents=True, exist_ok=True)
    path = reviews_dir / f"{name}.yaml"
    path.write_text(
        f'module: {name}\ntrust_tier: {tier}\nreviewed: "2026-10-08"\nreviewer: steward-test\n',
        encoding="utf-8",
    )
    return path


def _seed_estate_reviews(registry: Path, estate_yaml: str) -> None:
    import yaml

    doc = yaml.safe_load(textwrap.dedent(estate_yaml))
    modules = doc.get("modules") if isinstance(doc, dict) else None
    if not isinstance(modules, list):
        return
    wielded = set(_WIELDED_MODULES)
    reviews = registry / "reviews"
    seen: set[str] = set()
    for row in modules:
        if not isinstance(row, dict):
            continue
        if row.get("source", "estate-listings") != "estate-listings":
            continue
        name = row.get("name")
        if not isinstance(name, str) or not name.strip():
            continue
        name = name.strip()
        if name in wielded or name in seen:
            continue
        tier = row.get("trust_tier", TIER_UNVERIFIED)
        if tier not in TRUST_TIERS or tier not in PUBLISH_TRUST_TIERS:
            continue
        _write_review(reviews, name, tier=str(tier))
        seen.add(name)


def _estate_engine(tmp_path: Path, estate_yaml: str, extra_sources: str = "") -> CatalogEngine:
    engine = _engine(
        tmp_path,
        """
        sources:
          estate-listings: {plugin: estate-listings, state: "on", path: registry/estate.yaml}
        """
        + extra_sources,
    )
    registry = engine.catalog_dir / "registry"
    registry.mkdir()
    (registry / "estate.yaml").write_text(textwrap.dedent(estate_yaml), encoding="utf-8")
    _seed_estate_reviews(registry, estate_yaml)
    return engine


def test_estate_row_naming_another_source_is_a_mismatch_and_is_withheld(tmp_path: Path) -> None:
    engine = _estate_engine(
        tmp_path,
        """
        source: estate-listings
        modules:
          - name: good
            repository: https://github.com/acme/good
            trust_tier: community-reviewed
          - name: stray
            source: other
            repository: https://github.com/acme/stray
        """,
    )
    rendered = engine.render(write=True)
    assert rendered.ok is False and rendered.written == ()
    report = engine.check()
    assert [(f.code, f.subject) for f in report.findings] == [("listing-source-mismatch", "stray")]
    rows = engine.listings()
    assert [(r.name, r.source, r.trust_tier) for r in rows] == [
        ("good", "estate-listings", "community-reviewed"),
    ]
    assert [p["name"] for p in _claude(engine)["plugins"]] == ["good"]


def test_estate_row_with_empty_source_is_listing_no_source_and_is_withheld(tmp_path: Path) -> None:
    engine = _estate_engine(
        tmp_path,
        """
        modules:
          - name: blank
            source: ""
            repository: https://github.com/acme/blank
        """,
    )
    assert [f.code for f in engine.check().findings] == ["listing-no-source"]
    assert engine.listings() == []
    assert _claude(engine)["plugins"] == []


def test_estate_file_level_source_must_be_estate_listings(tmp_path: Path) -> None:
    engine = _estate_engine(tmp_path, "source: other\nmodules: []\n")
    report = engine.check()
    assert [f.code for f in report.findings] == ["config-source"]
    assert "must say 'estate-listings'" in report.findings[0].message


def test_estate_file_level_source_absent_means_estate_listings(tmp_path: Path) -> None:
    engine = _estate_engine(tmp_path, "modules:\n  - {name: a, repository: https://github.com/acme/a}\n")
    (row,) = engine.listings()
    assert row.source == "estate-listings"
    assert engine.render(write=True).ok


@pytest.mark.parametrize(
    ("estate_yaml", "needle"),
    [
        ("modules: 3\n", "'modules' must be a list"),
        ("modules:\n  - 3\n", "modules[0] must be a mapping"),
        ("modules:\n  - {repository: r}\n", "modules[0].name is required"),
        ("- a\n", "top-level document must be a mapping"),
        (
            "modules:\n  - {name: a, repository: https://github.com/acme/a, trust_tier: bmad-certifed}\n",
            "modules[0].trust_tier = 'bmad-certifed' is not one of",
        ),
    ],
)
def test_malformed_estate_registry_is_a_config_finding_and_refuses_render(
    tmp_path: Path, estate_yaml: str, needle: str
) -> None:
    engine = _estate_engine(tmp_path, estate_yaml)
    rendered = engine.render(write=True)
    assert rendered.ok is False and rendered.written == ()
    assert not (engine.catalog_dir / CLAUDE_MANIFEST_RELATIVE).exists()
    findings = engine.check().findings
    assert [f.code for f in findings] == ["config-source"]
    assert needle in findings[0].message
    assert [f.code for f in engine.drift()] == ["config-source"]


def test_estate_trust_tiers_are_exactly_the_upstream_enum(tmp_path: Path) -> None:
    assert TRUST_TIERS == ("unverified", "community-reviewed", "bmad-certified")
    rows = "\n".join(
        f"  - {{name: m{i}, repository: https://github.com/acme/m{i}, trust_tier: {tier}}}"
        for i, tier in enumerate(TRUST_TIERS)
    )
    engine = _estate_engine(tmp_path, f"modules:\n{rows}\n")
    assert [r.trust_tier for r in engine.listings()] == list(TRUST_TIERS)
    assert [p["tags"][1] for p in _claude(engine)["plugins"]] == [f"trust:{t}" for t in TRUST_TIERS]


def test_missing_estate_registry_is_a_config_finding(tmp_path: Path) -> None:
    engine = _engine(
        tmp_path,
        'sources:\n  estate-listings: {plugin: estate-listings, state: "on"}\n',
    )
    ctx = SourceContext(tmp_path, engine.catalog_dir, engine.config, engine.config.sources[0])
    with pytest.raises(CatalogConfigError, match="estate listings not found"):
        EstateListingsSource().listings(ctx)


def test_estate_path_null_means_the_default_registry(tmp_path: Path) -> None:
    engine = _engine(
        tmp_path,
        'sources:\n  estate-listings: {plugin: estate-listings, state: "on", path: null}\n',
    )
    registry = engine.catalog_dir / "registry"
    registry.mkdir()
    (registry / "estate.yaml").write_text(
        "modules:\n  - {name: a, repository: https://github.com/acme/a}\n", encoding="utf-8"
    )
    assert [r.name for r in engine.listings()] == ["a"]


def test_estate_version_follows_the_recipe_version_rule(tmp_path: Path) -> None:
    engine = _estate_engine(
        tmp_path,
        """
        modules:
          - {name: s, repository: https://github.com/acme/s, version: "1.10"}
          - {name: i, repository: https://github.com/acme/i, version: 3}
          - {name: f, repository: https://github.com/acme/f, version: 1.10}
          - {name: b, repository: https://github.com/acme/b, version: true}
          - {name: l, repository: https://github.com/acme/l, version: [1]}
          - {name: n, repository: https://github.com/acme/n}
        """,
    )
    assert [r.version for r in engine.listings()] == ["1.10", "3", None, None, None, None]
    assert [p.get("version") for p in _claude(engine)["plugins"]] == ["1.10", "3", None, None, None, None]


def test_estate_row_carries_every_listing_field(tmp_path: Path) -> None:
    engine = _estate_engine(
        tmp_path,
        """
        modules:
          - name: full
            description: a full row
            repository: https://github.com/acme/full.git
            homepage: https://acme.example/full
            version: 1.2.3
            code: fl
            install_hint: pixi add full
            codex_source: ./plugins/full
            trust_tier: bmad-certified
            display_name: Full       # upstream field, preserved but not read
        """,
    )
    (row,) = engine.listings()
    assert row.to_dict() == {
        "name": "full",
        "kind": KIND_MODULE,
        "source": "estate-listings",
        "trust_tier": TIER_BMAD_CERTIFIED,
        "description": "a full row",
        "repository": "https://github.com/acme/full.git",
        "version": "1.2.3",
        "code": "fl",
        "install_hint": "pixi add full",
        "link": "https://acme.example/full",
        "codex_source": "./plugins/full",
    }
    manifests = engine.manifests()
    claude = json.loads(manifests[CLAUDE_MANIFEST_RELATIVE.as_posix()])
    assert claude["plugins"][0]["source"] == {"source": "github", "repo": "acme/full"}
    codex = json.loads(manifests[CODEX_MANIFEST_RELATIVE.as_posix()])
    assert codex["plugins"] == [
        {
            "name": "full",
            "source": {"source": "local", "path": "./plugins/full"},
            "policy": {"installation": "AVAILABLE"},
            "category": KIND_MODULE,
        }
    ]


def test_two_listings_with_the_same_kind_and_name_are_a_duplicate(tmp_path: Path) -> None:
    engine = _estate_engine(
        tmp_path,
        """
        modules:
          - {name: bmad-method-test-architecture-enterprise, repository: https://github.com/acme/tea}
          - {name: twice, repository: https://github.com/acme/twice}
          - {name: twice, repository: https://github.com/acme/twice}
        """,
        extra_sources='  wielded-suite: {plugin: wielded-suite, state: "on"}\n',
    )
    findings = engine.check().findings
    assert {(f.code, f.subject) for f in findings} == {
        ("listing-certified-wielded", "bmad-method-test-architecture-enterprise"),
        ("listing-duplicate", "twice"),
        ("listing-duplicate", "bmad-method-test-architecture-enterprise"),
    }
    assert "'estate-listings' and by 'estate-listings'" in findings[0].message
    assert "'estate-listings' and by 'wielded-suite'" in findings[1].message
    assert engine.render(write=True).ok is False
    # a frame and a module may share a name: the key is (kind, name)
    engine = _engine(tmp_path, 'sources:\n  extra: {plugin: x, state: "on"}\n')
    engine.sources.register(_CustomSource([_row("same", "extra"), _row("same", "extra", kind=KIND_FRAME)]))
    assert engine.render(write=True).ok
    assert engine.check().ok
    assert [(r.kind, r.name) for r in engine.listings()] == [(KIND_MODULE, "same"), (KIND_FRAME, "same")]


@pytest.mark.parametrize(
    ("repository", "expected"),
    [
        ("https://github.com/acme/x", "acme/x"),
        ("https://github.com/acme/x.git/", "acme/x"),
        ("github.com/acme/x", "acme/x"),
        ("acme/x", "acme/x"),
        ("acme/x.y-z_1", "acme/x.y-z_1"),
        ("git@github.com:acme/x", None),
        ("git@github.com:acme/x.git", None),
        ("acme/x#readme", None),
        ("acme/x?tab=readme", None),
        ("acme/my repo", None),
        ("https://github.com/acme", None),
        ("https://github.com/acme/x/tree/main", None),
        ("https://gitlab.com/acme/x", None),
        ("", None),
        (None, None),
    ],
)
def test_github_owner_repo_accepts_exactly_two_safe_segments(repository: str | None, expected: str | None) -> None:
    assert _github_owner_repo(repository) == expected


# ---------------------------------------------------------------------------
# the wielded-suite and estate-frames sources reuse, never re-parse
# ---------------------------------------------------------------------------


def test_wielded_rows_derive_from_suite_packages_module_class_only(tmp_path: Path) -> None:
    engine = _engine(tmp_path, 'sources:\n  wielded-suite: {plugin: wielded-suite, state: "on"}\n')
    rows = engine.listings()
    expected = [p.name for p in ACTIVE_SUITE_PACKAGES if p.install_class == INSTALL_CLASS_MODULE]
    assert [r.name for r in rows] == expected
    assert expected == ["bmad-method-test-architecture-enterprise"]
    assert {r.trust_tier for r in rows} == {TIER_BMAD_CERTIFIED}
    assert {r.kind for r in rows} == {KIND_MODULE}
    assert {r.source for r in rows} == {"wielded-suite"}
    # tmp repo root has no recipes/ — description/version fail open, never raise
    assert {r.description for r in rows} == {""}
    assert {r.version for r in rows} == {None}
    by_name = {r.name: r for r in rows}
    # no module set, so no row to install TEA by, and no command to print (Story 173.2)
    assert by_name["bmad-method-test-architecture-enterprise"].install_hint is None


def test_the_catalog_lists_only_the_members_the_suite_still_wields(tmp_path: Path) -> None:
    """DW-steward-164-6, operator ruling 2026-12-18 (dn): a member that left the suite's active set is not listed."""
    engine = _engine(tmp_path, 'sources:\n  wielded-suite: {plugin: wielded-suite, state: "on"}\n')
    names = [r.name for r in engine.listings()]

    for departed in ("bmad-builder", "bmad-creative-intelligence-suite", "bmad-utility-skills"):
        assert next(p for p in SUITE_PACKAGES if p.name == departed).deprecated
        assert departed not in names
    assert names == _WIELDED_MODULES


def test_wielded_rows_on_a_v7_tree_print_a_row_of_the_module_set_or_no_command(tmp_path: Path) -> None:
    """The review of Story 165.3 (D10): on a tree with a module set, `steward provision --module` installs a row, so a
    wielded module's hint names its row (a 6.x name by the row it became), and a module with no row prints none."""
    root = tmp_path / "repo"
    (root / "docs/governance").mkdir(parents=True)
    (root / "docs/governance/bmad-module-set.toml").write_text(
        'schema = 1\nharnesses = ["claude-code"]\n\n[[source]]\nname = "tea"\nskills = ["bmad-tea"]\n\n'
        '[[source]]\nname = "utility"\nskills = ["bmad-os-demo"]\n',
        encoding="utf-8",
    )
    engine = _engine(tmp_path, 'sources:\n  wielded-suite: {plugin: wielded-suite, state: "on"}\n', root=root)

    hints = {r.name: r.install_hint for r in engine.listings()}

    assert hints == {"bmad-method-test-architecture-enterprise": "steward provision --module tea"}


@pytest.mark.parametrize(
    ("module_set", "hint"), [(True, None), (False, "pixi add bmad-method-test-architecture-enterprise")]
)
def test_a_wielded_module_with_no_code_prints_pixi_add_only_on_a_tree_with_no_module_set(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, module_set: bool, hint: str | None
) -> None:
    """The review of Story 165.3 (D10): a wielded module that names no module code has no row to install, so on a tree
    with a module set its hint is none; a tree with no module set keeps `pixi add`."""
    import dataclasses

    from pyforge.steward import catalog

    tea = next(pkg for pkg in ACTIVE_SUITE_PACKAGES if pkg.install_class == INSTALL_CLASS_MODULE)
    no_code = dataclasses.replace(tea, module_code=None, wire_bmad_config_keys=())
    monkeypatch.setattr(catalog, "ACTIVE_SUITE_PACKAGES", (no_code,))
    root = tmp_path / "repo"
    (root / "docs/governance").mkdir(parents=True)
    if module_set:
        (root / "docs/governance/bmad-module-set.toml").write_text(
            'schema = 1\nharnesses = ["claude-code"]\n', encoding="utf-8"
        )
    engine = _engine(tmp_path, 'sources:\n  wielded-suite: {plugin: wielded-suite, state: "on"}\n', root=root)

    assert [(r.name, r.code, r.install_hint) for r in engine.listings()] == [(tea.name, None, hint)]


def _write_frame(path: Path, identifier: str, *, inherits: str | None, missing: str | None = None) -> None:
    fields = {
        "type": "frame",
        "identifier": identifier,
        "name": identifier.split("/")[-1].title(),
        "description": f"{identifier} frame",
        "visibility": "private",
        "version": "0.1.0",
    }
    if missing:
        fields.pop(missing)
    lines = ["---"] + [f"{k}: {v}" for k, v in fields.items()] + ["maintainer:", "  - steward"]
    if inherits:
        lines += ["inherits:", f"  - {inherits}"]
    lines += ["---", "", f"# {identifier}", ""]
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines), encoding="utf-8")


def test_frame_rows_come_from_preflight_and_skip_frames_that_fail_it(tmp_path: Path) -> None:
    frames = tmp_path / "docs" / "foundry" / "frames"
    _write_frame(frames / "pyforge.frame.md", "pyforge/company", inherits=None)
    _write_frame(frames / "stations" / "atlas.frame.md", "pyforge/atlas", inherits="pyforge/company")
    _write_frame(
        frames / "stations" / "doctor.frame.md",
        "pyforge/doctor",
        inherits="pyforge/company",
        missing="description",
    )
    engine = _engine(
        tmp_path,
        'sources:\n  estate-frames: {plugin: estate-frames, state: "on", path: docs/foundry/frames}\n',
    )
    rows = engine.listings()
    assert [r.name for r in rows] == ["pyforge/company", "pyforge/atlas"]
    assert {r.kind for r in rows} == {KIND_FRAME}
    assert {r.trust_tier for r in rows} == {TIER_UNVERIFIED}
    assert rows[1].link == "docs/foundry/frames/stations/atlas.frame.md"
    assert rows[1].install_hint == "load docs/foundry/frames/stations/atlas.frame.md"
    assert rows[1].repository == "https://github.com/tester/repo"
    assert rows[1].version == "0.1.0"
    # frames never render into the Claude manifest (module rows only)
    assert _claude(engine)["plugins"] == []
    # `path: null` is absent → the default frames root (the same tmp tree here)
    engine = _engine(tmp_path, 'sources:\n  estate-frames: {plugin: estate-frames, state: "on", path: null}\n')
    assert [r.name for r in engine.listings()] == ["pyforge/company", "pyforge/atlas"]


# ---------------------------------------------------------------------------
# render — both manifests, their required keys, and drift
# ---------------------------------------------------------------------------


def test_render_writes_both_manifests_with_required_keys(tmp_path: Path) -> None:
    engine = _engine(tmp_path, 'sources:\n  extra: {plugin: x, state: "on"}\n')
    engine.sources.register(
        _CustomSource(
            [
                _row("mod", "extra", version="1.0"),
                _row("frame-ish", "extra", kind=KIND_FRAME),
                _row("gitlab", "extra", repository="https://gitlab.com/a/b"),
                _row("ssh", "extra", repository="git@github.com:acme/ssh.git"),
            ]
        )
    )
    rendered = engine.render(write=True)
    assert rendered.ok
    assert set(rendered.manifests) == {CLAUDE_MANIFEST_RELATIVE.as_posix(), CODEX_MANIFEST_RELATIVE.as_posix()}
    assert rendered.written == (
        str(engine.catalog_dir / CLAUDE_MANIFEST_RELATIVE),
        str(engine.catalog_dir / CODEX_MANIFEST_RELATIVE),
    )
    claude = json.loads((engine.catalog_dir / CLAUDE_MANIFEST_RELATIVE).read_text(encoding="utf-8"))
    assert claude["name"] == "test-catalog"
    assert claude["owner"] == {"name": "tester"}
    assert [p["name"] for p in claude["plugins"]] == ["mod", "gitlab", "ssh"]  # module rows only
    mod, gitlab, ssh = claude["plugins"]
    assert mod["source"] == {"source": "github", "repo": "acme/mod"}
    assert mod["version"] == "1.0"
    assert mod["tags"] == ["source:extra", f"trust:{TIER_UNVERIFIED}"]
    # a non-GitHub git URL is Claude Code's documented url form, never dropped
    assert gitlab["source"] == {"source": "url", "url": "https://gitlab.com/a/b"}
    # the SSH form is not owner/repo, so it is a url source, never `git@…` as `repo`
    assert ssh["source"] == {"source": "url", "url": "git@github.com:acme/ssh.git"}
    codex = json.loads((engine.catalog_dir / CODEX_MANIFEST_RELATIVE).read_text(encoding="utf-8"))
    assert codex == {
        "name": "test-catalog",
        "interface": {"displayName": "Test catalog"},
        "plugins": [],
    }
    assert engine.drift() == []


def test_a_module_listing_without_a_repository_is_a_finding_not_a_silent_omission(tmp_path: Path) -> None:
    engine = _engine(tmp_path, 'sources:\n  extra: {plugin: x, state: "on"}\n')
    engine.sources.register(
        _CustomSource([_row("no-repo", "extra", repository=None), _row("blank", "extra", repository="  ")])
    )
    report = engine.check()
    assert [(f.code, f.subject) for f in report.findings] == [
        ("listing-no-repository", "no-repo"),
        ("listing-no-repository", "blank"),
    ]
    rendered = engine.render(write=True)
    assert rendered.ok is False and rendered.written == ()
    assert not (engine.catalog_dir / CLAUDE_MANIFEST_RELATIVE).exists()


def test_non_estate_catalog_render_skips_repo_browse_indexes(tmp_path: Path) -> None:
    engine = _engine(tmp_path, 'sources:\n  extra: {plugin: x, state: "on"}\n')
    engine.sources.register(_CustomSource([_row("one", "extra")]))
    rendered = engine.render(write=True)
    assert rendered.ok
    assert FRAME_INDEX_RELATIVE.as_posix() not in rendered.manifests
    assert not (tmp_path / FRAME_INDEX_RELATIVE).exists()


def test_render_writes_frame_index_and_browse_yaml(tmp_path: Path) -> None:
    engine = _browse_index_engine(tmp_path, 'sources:\n  extra: {plugin: x, state: "on"}\n')
    engine.sources.register(
        _CustomSource(
            [
                _row("mod-a", "extra", kind=KIND_MODULE),
                _row("pyforge/x", "extra", kind=KIND_FRAME, link="docs/foundry/frames/x.frame.md"),
            ]
        )
    )
    assert engine.render(write=True).ok
    frame_index = yaml.safe_load((tmp_path / FRAME_INDEX_RELATIVE).read_text(encoding="utf-8"))
    browse = yaml.safe_load((tmp_path / BROWSE_INDEX_RELATIVE).read_text(encoding="utf-8"))
    assert frame_index["generated_by"] == "steward catalog render"
    assert len(frame_index["frames"]) == 1
    assert frame_index["frames"][0]["name"] == "pyforge/x"
    assert frame_index["frames"][0]["trust_tier"] == TIER_UNVERIFIED
    assert browse["listings"][0]["kind"] == KIND_FRAME
    assert any(row["name"] == "mod-a" and row["kind"] == KIND_MODULE for row in browse["listings"])


def test_io_matrix_new_frame_listing_appears_on_browse_after_render(tmp_path: Path) -> None:
    """Story 60.4 — a new Frame listing → row on the browse list after render."""
    engine = _browse_index_engine(tmp_path, 'sources:\n  extra: {plugin: x, state: "on"}\n')
    source = _CustomSource([_row("pyforge/first", "extra", kind=KIND_FRAME)], plugin_name="x")
    engine.sources.register(source)
    assert engine.render(write=True).ok
    browse_before = yaml.safe_load((tmp_path / BROWSE_INDEX_RELATIVE).read_text(encoding="utf-8"))
    assert len(browse_before["listings"]) == 1
    source._rows.append(_row("pyforge/second", "extra", kind=KIND_FRAME))
    assert engine.render(write=True).ok
    browse_after = yaml.safe_load((tmp_path / BROWSE_INDEX_RELATIVE).read_text(encoding="utf-8"))
    names = {row["name"] for row in browse_after["listings"]}
    assert names == {"pyforge/first", "pyforge/second"}


def test_a_listing_change_without_rerender_is_manifest_drift(tmp_path: Path) -> None:
    engine = _engine(tmp_path, 'sources:\n  extra: {plugin: x, state: "on"}\n')
    source = _CustomSource([_row("one", "extra")])
    engine.sources.register(source)
    assert engine.render(write=True).ok
    assert engine.check().ok
    source._rows.append(_row("two", "extra"))
    report = engine.check()
    drift = [f for f in report.findings if f.code == "manifest-drift"]
    assert drift and drift[0].subject == CLAUDE_MANIFEST_RELATIVE.as_posix()
    assert "stale" in report.findings[0].message
    assert [f.code for f in engine.drift()] == ["manifest-drift"]


# ---------------------------------------------------------------------------
# the duty + CLI front door
# ---------------------------------------------------------------------------


def test_catalog_is_the_twentieth_duty_and_resolves() -> None:
    assert isinstance(resolve_duty("catalog"), CatalogDuty)
    ns = build_parser().parse_args(["catalog", "render", "--check", "--json"])
    assert (ns.catalog_verb, ns.check, ns.json) == ("render", True, True)
    ns = build_parser().parse_args(["catalog", "--catalog", "/tmp/x"])
    assert (ns.catalog_verb, ns.catalog, ns.json) == (None, "/tmp/x", False)


@pytest.mark.parametrize(
    ("argv", "verb", "catalog", "as_json"),
    [
        (["catalog", "--json"], None, None, True),
        (["catalog", "--catalog", "D"], None, "D", False),
        (["catalog", "--catalog", "D", "--json"], None, "D", True),
        (["catalog", "check", "--catalog", "D"], "check", "D", False),
        (["catalog", "check", "--json"], "check", None, True),
        (["catalog", "--json", "check"], "check", None, True),
        (["catalog", "--catalog", "D", "check"], "check", "D", False),
        (["catalog", "--catalog", "D", "list", "--json"], "list", "D", True),
        (["catalog", "--json", "render", "--check", "--catalog", "D"], "render", "D", True),
        (["catalog", "pointers", "--catalog", "D", "--json"], "pointers", "D", True),
    ],
)
def test_catalog_and_json_flags_parse_before_or_after_the_verb(argv, verb, catalog, as_json) -> None:
    ns = build_parser().parse_args(argv)
    assert (ns.catalog_verb, ns.catalog, ns.json) == (verb, catalog, as_json)


def test_cli_json_with_the_verb_omitted_runs_check(tmp_path: Path, capsys) -> None:
    catalog_dir = _write_catalog(tmp_path, "")
    assert (
        CatalogEngine(tmp_path, load_config(catalog_dir / "catalog.yaml"), catalog_dir=catalog_dir)
        .render(write=True)
        .ok
    )
    rc = main(["catalog", "--catalog", str(catalog_dir), "--json"])
    assert rc == EXIT_OK
    payload = json.loads(capsys.readouterr().out)
    assert payload["ok"] is True and payload["slots"] == []
    rc = main(["catalog", "check", "--catalog", str(catalog_dir)])
    assert rc == EXIT_OK
    assert "catalog check: ok" in capsys.readouterr().out
    assert rc != EXIT_USAGE


def test_cli_slot_unbound_is_the_only_finding_and_exits_1(tmp_path: Path, capsys) -> None:
    """AC: a new source `on` with `plugin: x` and no plugin `x` registered."""
    catalog_dir = _write_catalog(tmp_path, 'sources:\n  extra: {plugin: x, state: "on"}\n')
    config = load_config(catalog_dir / "catalog.yaml")
    assert CatalogEngine(tmp_path, config, catalog_dir=catalog_dir).render(write=True).ok
    rc = main(["catalog", "--catalog", str(catalog_dir), "check", "--json"])
    assert rc == EXIT_FAILED
    payload = json.loads(capsys.readouterr().err)
    assert payload["ok"] is False
    assert [f["code"] for f in payload["findings"]] == ["slot-unbound"]
    assert payload["findings"][0]["subject"] == "sources.extra"
    assert payload["sources"] == [{"name": "extra", "plugin": "x", "state": "on", "bound": False, "listings": 0}]
    rc = main(["catalog", "--catalog", str(catalog_dir), "check"])
    assert rc == EXIT_FAILED
    err = capsys.readouterr().err
    assert "[slot-unbound] sources.extra" in err
    assert "manifest-drift" not in err


def test_cli_render_check_reports_drift_and_render_repairs_it(tmp_path: Path, capsys) -> None:
    catalog_dir = _write_catalog(tmp_path, "")
    rc = main(["catalog", "--catalog", str(catalog_dir), "render", "--check"])
    assert rc == EXIT_FAILED
    assert "manifest-drift" in capsys.readouterr().err
    rc = main(["catalog", "--catalog", str(catalog_dir), "render", "--json"])
    assert rc == EXIT_OK
    payload = json.loads(capsys.readouterr().out)
    assert payload["ok"] is True and payload["findings"] == []
    assert all(Path(p).is_file() for p in payload["written"]) and len(payload["written"]) == 2
    rc = main(["catalog", "--catalog", str(catalog_dir), "render", "--check", "--json"])
    assert rc == EXIT_OK
    assert json.loads(capsys.readouterr().out) == {"ok": True, "findings": []}
    rc = main(["catalog", "--catalog", str(catalog_dir), "render", "--check"])
    assert rc == EXIT_OK
    assert "manifests in sync" in capsys.readouterr().out
    # off/available-only declarations: the listing is empty, and says so
    rc = main(["catalog", "--catalog", str(catalog_dir), "list"])
    assert rc == EXIT_OK
    assert "no listings" in capsys.readouterr().out


def test_cli_render_refuses_on_a_broken_source_and_writes_nothing(tmp_path: Path, capsys) -> None:
    catalog_dir = _write_catalog(
        tmp_path,
        'sources:\n  estate-listings: {plugin: estate-listings, state: "on"}\n',
    )
    (catalog_dir / "registry").mkdir()
    (catalog_dir / "registry" / "estate.yaml").write_text("modules: 3\n", encoding="utf-8")
    rc = main(["catalog", "--catalog", str(catalog_dir), "render", "--json"])
    assert rc == EXIT_FAILED
    payload = json.loads(capsys.readouterr().err)
    assert payload["ok"] is False and payload["written"] == []
    assert [f["code"] for f in payload["findings"]] == ["config-source"]
    assert not (catalog_dir / CLAUDE_MANIFEST_RELATIVE).exists()
    rc = main(["catalog", "--catalog", str(catalog_dir), "render"])
    assert rc == EXIT_FAILED
    assert "refused, nothing written" in capsys.readouterr().err
    rc = main(["catalog", "--catalog", str(catalog_dir), "render", "--check"])
    assert rc == EXIT_FAILED
    assert "[config-source]" in capsys.readouterr().err


def test_cli_config_load_failure_is_a_duty_failure_not_a_crash(tmp_path: Path, capsys) -> None:
    rc = main(["catalog", "--catalog", str(tmp_path), "check"])
    assert rc == EXIT_FAILED
    assert "catalog config not found" in capsys.readouterr().err
    rc = main(["catalog", "--catalog", str(tmp_path), "list", "--json"])
    assert rc == EXIT_FAILED
    payload = json.loads(capsys.readouterr().err)
    assert [f["code"] for f in payload["findings"]] == ["config-load"]


def test_duty_never_raises_past_its_boundary(monkeypatch: pytest.MonkeyPatch) -> None:
    def boom() -> Path:
        raise RuntimeError("no checkout")

    monkeypatch.setattr("pyforge.steward.catalog.repo_root", boom)
    result = CatalogDuty().run(_ns())
    assert result.ok is False
    assert result.summary == "catalog check failed: RuntimeError: no checkout"
    result = CatalogDuty().run(_ns(catalog_verb="list", json=True))
    assert result.ok is False
    assert json.loads(result.summary) == {
        "ok": False,
        "findings": [{"code": "internal", "subject": "list", "message": "RuntimeError: no checkout"}],
    }


def test_duty_unknown_verb_names_the_verbs(tmp_path: Path) -> None:
    catalog_dir = _write_catalog(tmp_path, "")
    result = CatalogDuty().run(_ns(catalog_verb="bogus", catalog=str(catalog_dir)))
    assert result.ok is False
    assert "available verbs are check, list, render, pointers" in result.summary


def test_pointers_name_every_consumer_form_and_edit_nothing(tmp_path: Path, capsys) -> None:
    settings = repo_root() / ".claude" / "settings.json"
    before = settings.read_bytes() if settings.is_file() else None
    catalog_dir = _write_catalog(tmp_path, "")
    rc = main(["catalog", "--catalog", str(catalog_dir), "pointers"])
    assert rc == EXIT_OK
    out = capsys.readouterr().out
    # Story 165.3: the hint is the Skills CLI the locked bmad-method carries, never the 6.x installer's flag
    assert (
        f".pixi/envs/pyforge-guild/lib/node_modules/bmad-method/node_modules/skills/bin/cli.mjs add {catalog_dir.resolve()}"
        in out
    )
    assert "--custom-source" not in out
    assert '"extraKnownMarketplaces"' in out and '"source": "directory"' in out
    assert f"/plugin marketplace add {catalog_dir.resolve()}" in out
    # Codex (review 2026-10-28, row 13): the local-directory form, which holds .agents/plugins/marketplace.json;
    # the owner/repo form would need that file at the repository root, and the note says so.
    printed = [line.strip() for line in out.splitlines() if line.strip().startswith("codex plugin marketplace add")]
    marketplace_dir = (repo_root() / MARKETPLACE_ROOT_RELATIVE).resolve()  # the duty runs at the repository root
    assert printed == [f"codex plugin marketplace add {marketplace_dir}"]
    assert "needs .agents/plugins/marketplace.json at the repository root" in out
    assert '"source": "github"' in out
    assert "docs/foundry/marketplace/.claude-plugin/marketplace.json" in out
    assert "sparsePaths" in out
    assert "edit_store.mirrors is empty" in out
    # Story 109.6: the note carries Round 0's Claude Code result instead of waiting on it
    assert (
        "a plugin install from docs/foundry/marketplace/.claude-plugin/marketplace.json exposes a listing's skill "
        "as <scope>-<slug>:<scope>-<slug>" in out
    )
    assert "/plugin install <scope>-<slug>@pyforge-bmad-marketplace" in out
    # loop 1, rows 1 and 2: the tested skill and source are named, and the untested ones are said to be untested
    assert "run on @warden/scan" in out and "the github and git sources were not exercised" in out
    assert "not the estate catalog the one-session line adds" in out
    assert "Use the plugin or the folder copy in one project, not both" in out
    assert "until Round 0 confirms" not in out
    assert ".claude/settings.json is not edited" in out
    # the v1 rows are github pointers with no skill folder inside the directory, so the note sends the reader to ship
    assert "v1 rows are github pointers with none inside this directory" in out and "steward catalog ship" in out
    after = settings.read_bytes() if settings.is_file() else None
    assert before == after

    rc = main(["catalog", "--catalog", str(catalog_dir), "pointers", "--json"])
    assert rc == EXIT_OK
    payload = json.loads(capsys.readouterr().out)
    assert payload["extra_known_marketplaces"] == {
        "extraKnownMarketplaces": {
            "test-catalog": {"source": {"source": "directory", "path": str(catalog_dir.resolve())}}
        }
    }
    assert payload["mirrors"] == []
    assert payload["github_marketplace"]["extraKnownMarketplaces"]["pyforge-bmad-marketplace"]["source"] == {
        "source": "github",
        "repo": "tester/repo",
        "path": "docs/foundry/marketplace/.claude-plugin/marketplace.json",
        "sparsePaths": [
            "docs/foundry/marketplace/.agents",
            "docs/foundry/marketplace/.claude-plugin",
            "docs/foundry/marketplace/site",
            "docs/foundry/marketplace/skills",
        ],
    }
    assert payload["mirror_git_marketplaces"] == []
    assert "git-subdir" not in json.dumps(payload["github_marketplace"])


def test_pointers_quote_a_catalog_path_with_a_space(tmp_path: Path) -> None:
    spaced = tmp_path / "my catalog"
    spaced.mkdir()
    (spaced / "catalog.yaml").write_text(_HEADER, encoding="utf-8")
    engine = CatalogEngine(tmp_path, load_config(spaced / "catalog.yaml"), catalog_dir=spaced)
    pointers = engine.pointers()
    quoted = f"'{spaced.resolve()}'"
    assert pointers["skills_cli_add"].startswith("pixi run -e pyforge-guild node ")
    assert f" add {quoted}" in pointers["skills_cli_add"]
    assert pointers["claude_plugin_add"] == f"/plugin marketplace add {quoted}"
    assert pointers["catalog_dir"] == str(spaced.resolve())  # the raw path stays raw


@pytest.mark.parametrize(
    ("host", "url"),
    [
        ("ghe.example:8443", "https://ghe.example:8443/acme/local-recipes.git"),
        ("GHE.example", "https://GHE.example/acme/local-recipes.git"),
        ("localhost", "https://localhost/acme/local-recipes.git"),
    ],
)
def test_load_config_accepts_a_port_and_a_mixed_case_host(tmp_path: Path, host: str, url: str) -> None:
    """Loop 2, row 28: the positive cases the grammar must keep accepting."""
    header = _HEADER.replace("mirrors: []\n", _mirrors(f"{{host: '{host}', repo: acme/local-recipes}}"))
    catalog_dir = _write_catalog(tmp_path, "", header=header)
    config = load_config(catalog_dir / "catalog.yaml")
    assert config.edit_store.mirrors == (Mirror(host=host, repo="acme/local-recipes"),)
    assert mirror_git_url(config.edit_store.mirrors[0]) == url


def test_load_config_names_a_repeated_mirror(tmp_path: Path) -> None:
    header = _HEADER.replace(
        "mirrors: []\n",
        _mirrors("{host: ghe.example, repo: acme/local-recipes}", "{host: GHE.EXAMPLE, repo: Acme/local-recipes}"),
    )
    catalog_dir = _write_catalog(tmp_path, "", header=header)
    with pytest.raises(CatalogConfigError, match="repeats mirror"):
        load_config(catalog_dir / "catalog.yaml")


def test_pointers_print_a_full_git_url_for_each_mirror(tmp_path: Path) -> None:
    header = _HEADER.replace(
        "mirrors: []",
        "mirrors:\n    - {host: git.example, repo: acme/local-recipes}\n",
    )
    catalog_dir = _write_catalog(tmp_path, "", header=header)
    engine = CatalogEngine(tmp_path, load_config(catalog_dir / "catalog.yaml"), catalog_dir=catalog_dir)
    pointers = engine.pointers()
    assert pointers["mirrors"] == [{"host": "git.example", "repo": "acme/local-recipes"}]
    assert (
        pointers["codex_plugin_add"]
        == f"codex plugin marketplace add {(tmp_path / MARKETPLACE_ROOT_RELATIVE).resolve()}"
    )
    mirror = pointers["mirror_git_marketplaces"][0]["extraKnownMarketplaces"]["pyforge-bmad-marketplace"]
    assert mirror["source"] == {
        "source": "git",
        "url": "https://git.example/acme/local-recipes.git",
        "path": "docs/foundry/marketplace/.claude-plugin/marketplace.json",
        "sparsePaths": [
            "docs/foundry/marketplace/.agents",
            "docs/foundry/marketplace/.claude-plugin",
            "docs/foundry/marketplace/site",
            "docs/foundry/marketplace/skills",
        ],
    }
    assert "git-subdir" not in json.dumps(mirror)
    assert "full https URL" in pointers["github_note"]
    # Story 109.6: the Round 0 sentence holds with a mirror named too
    assert pointers["github_note"].endswith("with both, the skill is likely listed twice (not tested).")
    assert "Round 0 (Claude Code 2.1.311, 2026-10-29, run on @warden/scan" in pointers["github_note"]
    assert "with the claude plugin CLI at local scope, not in an interactive session" in pointers["github_note"]


def test_backends_read_declared_options_and_treat_null_as_absent() -> None:
    def decl(name: str, **options) -> BackendDecl:
        return BackendDecl(name=name, plugin=name, state="on", options=options)

    conda = CondaChannelBackend()
    assert conda.snapshot_target(decl("conda-channel")) == "conda://SelfExplainML/pyforge-estate-catalog"
    assert conda.snapshot_target(decl("conda-channel", channel="c", package="p")) == "conda://c/p"
    assert (
        conda.snapshot_target(decl("conda-channel", channel=None, package=None))
        == "conda://SelfExplainML/pyforge-estate-catalog"
    )
    s3 = ObjectStorageBackend()
    assert s3.snapshot_target(decl("object-storage", bucket=None, key=None)) == "s3://<bucket>/catalog/snapshot.tar.gz"
    assert s3.snapshot_target(decl("object-storage", bucket="b", key="k")) == "s3://b/k"
    bundle = GitBundleBackend()
    assert bundle.snapshot_target(decl("git-bundle", file=None)) == "catalog.bundle"
    assert bundle.snapshot_target(decl("git-bundle", file="x.bundle")) == "x.bundle"


# ---------------------------------------------------------------------------
# the committed tree — the AC as a live test
# ---------------------------------------------------------------------------


def test_real_tree_check_is_ok_and_manifests_are_in_sync(capsys) -> None:
    root = repo_root()
    assert default_catalog_dir(root) == root / CATALOG_RELATIVE
    rc = main(["catalog", "check", "--json"])
    assert rc == EXIT_OK, capsys.readouterr().err
    report = json.loads(capsys.readouterr().out)
    assert report["ok"] is True
    assert report["slots"] == ["object-storage", "git-bundle", "public-bmad-catalog", "claude-skill-registry"]
    assert {(b["name"], b["state"]) for b in report["backends"]} == {
        ("conda-channel", "on"),
        ("object-storage", "off"),
        ("git-bundle", "available"),
    }
    assert {(s["name"], s["state"]) for s in report["sources"]} == {
        ("estate-listings", "on"),
        ("wielded-suite", "on"),
        ("public-bmad-catalog", "off"),
        ("estate-frames", "on"),
        ("claude-skill-registry", "off"),
    }
    by_name = {s["name"]: s for s in report["sources"]}
    assert (by_name["claude-skill-registry"]["plugin"], by_name["claude-skill-registry"]["bound"]) == (None, False)
    assert by_name["public-bmad-catalog"]["plugin"] == "public-bmad-catalog"
    assert report["catalog"]["edit_store"] == {
        "kind": "git",
        "repo": "rxm7706/local-recipes",
        "path": CATALOG_RELATIVE.as_posix(),
        "mirrors": [],
    }
    assert main(["catalog", "render", "--check"]) == EXIT_OK
    assert main(["catalog"]) == EXIT_OK  # bare invocation defaults to check


def test_real_tree_list_names_a_declared_source_on_every_listing(capsys) -> None:
    root = repo_root()
    assert main(["catalog", "list", "--json"]) == EXIT_OK
    payload = json.loads(capsys.readouterr().out)
    declared = {"estate-listings", "wielded-suite", "estate-frames"}
    rows = payload["listings"]
    assert payload["count"] == len(rows) == _WIELDED_MODULE_COUNT + EXPECTED_COUNT
    assert all(r["source"] and r["source"] in declared for r in rows)
    wielded = [r for r in rows if r["source"] == "wielded-suite"]
    assert [r["name"] for r in wielded] == _WIELDED_MODULES
    assert {r["trust_tier"] for r in wielded} == {TIER_BMAD_CERTIFIED}
    assert all(r["version"] and r["description"] for r in wielded)  # recipes present
    frames = [r for r in rows if r["source"] == "estate-frames"]
    expected = sorted(str(doc.fields["identifier"]).strip() for doc in preflight_frames(root).frames)
    assert sorted(r["name"] for r in frames) == expected
    assert len(frames) == EXPECTED_COUNT  # a tenth frame fails in frames.py first
    assert {r["kind"] for r in frames} == {KIND_FRAME}


def test_real_tree_claude_manifest_has_the_discovery_shape() -> None:
    manifest = json.loads((default_catalog_dir() / CLAUDE_MANIFEST_RELATIVE).read_text(encoding="utf-8"))
    assert manifest["name"] == "pyforge-estate-catalog"
    assert manifest["owner"]["name"] == "rxm7706"
    assert isinstance(manifest["plugins"], list) and len(manifest["plugins"]) == _WIELDED_MODULE_COUNT
    for plugin in manifest["plugins"]:
        assert plugin["name"]
        assert plugin["source"]["source"] == "github"
        assert _github_owner_repo(plugin["source"]["repo"]) == plugin["source"]["repo"]
        assert any(tag.startswith("source:") for tag in plugin["tags"])
        assert any(tag.startswith("trust:") for tag in plugin["tags"])
    codex = json.loads((default_catalog_dir() / CODEX_MANIFEST_RELATIVE).read_text(encoding="utf-8"))
    assert codex["plugins"] == []  # no wielded module ships a .codex-plugin dir


def test_real_tree_pointers_use_the_repo_relative_directory_form(capsys) -> None:
    assert main(["catalog", "pointers", "--json"]) == EXIT_OK
    payload = json.loads(capsys.readouterr().out)
    assert payload["extra_known_marketplaces"] == {
        "extraKnownMarketplaces": {
            "pyforge-estate-catalog": {
                "source": {"source": "directory", "path": "src/shared/packages/pyforge-steward/catalog"}
            }
        }
    }
    source = payload["github_marketplace"]["extraKnownMarketplaces"]["pyforge-bmad-marketplace"]["source"]
    assert source["source"] == "github"
    assert source["repo"] == "rxm7706/local-recipes"
    assert source["path"] == "docs/foundry/marketplace/.claude-plugin/marketplace.json"
    assert source["sparsePaths"] == [
        "docs/foundry/marketplace/.agents",
        "docs/foundry/marketplace/.claude-plugin",
        "docs/foundry/marketplace/site",
        "docs/foundry/marketplace/skills",
    ]
    assert payload["mirrors"] == []
    assert payload["mirror_git_marketplaces"] == []
    # The printed Codex form names the marketplace directory, whose manifest lists the skill listings (loop 2,
    # row 21: the catalog directory's manifest is the v1 estate catalog with no plugins); an owner/repo form would
    # have to resolve to a root manifest, which this repository does not carry.
    marketplace_dir = (repo_root() / MARKETPLACE_ROOT_RELATIVE).resolve()
    assert payload["codex_plugin_add"] == f"codex plugin marketplace add {marketplace_dir}"
    assert payload["codex_marketplace_dir"] == str(marketplace_dir)
    manifest = json.loads((marketplace_dir / ".agents" / "plugins" / "marketplace.json").read_text(encoding="utf-8"))
    assert manifest["name"] == "pyforge-bmad-marketplace"
    assert [plugin["name"] for plugin in manifest["plugins"]] == ["mason-environment", "mason-package", "warden-scan"]
    assert not (repo_root() / ".agents" / "plugins" / "marketplace.json").exists()
    assert "rxm7706/local-recipes (the owner/repo form)" in payload["codex_note"]
    # loop 3, row 52: the note names the Round 0 outcome that decides whether the manifest is more than a pointer
    assert "Round 0 of docs/foundry/marketplace/MANUAL-CHECKLIST.md" in payload["codex_note"]
    assert "the folder copy is the install" in payload["codex_note"]
    assert payload["catalog_dir"] == str((repo_root() / CATALOG_RELATIVE).resolve())


def test_the_sparse_checkout_carries_every_directory_a_generated_manifest_lives_under() -> None:
    """Loop 3, row 51: a teammate on the sparse checkout the pointers print has both manifests, so the Codex
    pointer resolves there too."""
    from pyforge.steward.catalog import (
        CODEX_MANIFEST_RELATIVE,
        MARKETPLACE_JSON_RELATIVE,
        MARKETPLACE_ROOT_RELATIVE,
        MARKETPLACE_SPARSE_PATHS,
    )

    manifests = [MARKETPLACE_JSON_RELATIVE, f"{MARKETPLACE_ROOT_RELATIVE}/{CODEX_MANIFEST_RELATIVE.as_posix()}"]
    for manifest in manifests:
        assert any(manifest.startswith(f"{sparse}/") for sparse in MARKETPLACE_SPARSE_PATHS), manifest
    assert f"{MARKETPLACE_ROOT_RELATIVE}/.agents" in MARKETPLACE_SPARSE_PATHS
    assert list(MARKETPLACE_SPARSE_PATHS) == sorted(MARKETPLACE_SPARSE_PATHS)
    for sparse in MARKETPLACE_SPARSE_PATHS:
        assert (repo_root() / sparse).is_dir(), sparse


def test_real_tree_browse_indexes_are_in_sync() -> None:
    root = repo_root()
    assert main(["catalog", "render", "--check"]) == EXIT_OK
    frame_index = yaml.safe_load((root / FRAME_INDEX_RELATIVE).read_text(encoding="utf-8"))
    browse = yaml.safe_load((root / BROWSE_INDEX_RELATIVE).read_text(encoding="utf-8"))
    assert len(frame_index["frames"]) == EXPECTED_COUNT
    assert len(browse["listings"]) == _WIELDED_MODULE_COUNT + EXPECTED_COUNT
    assert all(row.get("trust_tier") and (row.get("link") or row.get("install_hint")) for row in browse["listings"])


def test_real_tree_estate_registry_is_empty_and_names_its_source() -> None:
    registry = yaml.safe_load((default_catalog_dir() / "registry" / "estate.yaml").read_text(encoding="utf-8"))
    assert registry == {"source": "estate-listings", "modules": []}


def test_ship_refuses_when_manifest_drift(tmp_path: Path) -> None:
    body = """
backends:
  conda-channel:
    plugin: conda-channel
    state: "on"
sources:
  estate-listings:
    plugin: estate-listings
    state: "on"
"""
    catalog_dir = _write_catalog(tmp_path, body)
    (catalog_dir / "registry").mkdir(exist_ok=True)
    (catalog_dir / "registry" / "estate.yaml").write_text("source: estate-listings\nmodules: []\n", encoding="utf-8")
    engine = CatalogEngine(tmp_path, load_config(catalog_dir / "catalog.yaml"), catalog_dir=catalog_dir)
    result = engine.ship(snapshot_dir=tmp_path / "out")
    assert not result.ok
    assert any(f.code == "manifest-drift" for f in result.findings)


def test_ship_vendors_installed_module_and_writes_local_manifest(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    prefix = tmp_path / "env"
    share = prefix / "share" / "probe-mod"
    skills = share / "skills"
    skills.mkdir(parents=True)
    (skills / "module.yaml").write_text("name: probe-mod\n", encoding="utf-8")
    (skills / "probe-skill").mkdir()
    (skills / "probe-skill" / "SKILL.md").write_text("# probe\n", encoding="utf-8")
    monkeypatch.setenv("CONDA_PREFIX", str(prefix))

    catalog_dir = _write_catalog(
        tmp_path,
        """
backends:
  conda-channel:
    plugin: conda-channel
    state: "on"
sources:
  wielded-suite:
    plugin: wielded-suite
    state: "on"
""",
    )
    (catalog_dir / "registry").mkdir(exist_ok=True)
    (catalog_dir / "registry" / "estate.yaml").write_text("source: estate-listings\nmodules: []\n", encoding="utf-8")
    (catalog_dir / CLAUDE_MANIFEST_RELATIVE.parent).mkdir(parents=True, exist_ok=True)
    (catalog_dir / CLAUDE_MANIFEST_RELATIVE).write_text(
        '{"name":"test-catalog","owner":{"name":"t"},"plugins":[]}\n', encoding="utf-8"
    )
    (catalog_dir / CODEX_MANIFEST_RELATIVE.parent).mkdir(parents=True, exist_ok=True)
    (catalog_dir / CODEX_MANIFEST_RELATIVE).write_text(
        '{"name":"test-catalog","interface":{"displayName":"T"},"plugins":[]}\n', encoding="utf-8"
    )

    probe = _row("probe-mod", "wielded-suite")
    monkeypatch.setattr(
        "pyforge.steward.catalog.WieldedSuiteSource.listings",
        lambda self, ctx: [probe],
    )
    monkeypatch.setattr(
        "pyforge.steward.catalog.EstateFramesSource.listings",
        lambda self, ctx: [],
    )
    engine = CatalogEngine(tmp_path, load_config(catalog_dir / "catalog.yaml"), catalog_dir=catalog_dir)
    assert engine.render(write=True).ok

    out = tmp_path / "snapshot"
    result = engine.ship(snapshot_dir=out)
    assert result.ok, result.findings
    assert result.target == "conda://SelfExplainML/pyforge-estate-catalog"
    manifest = json.loads((out / CLAUDE_MANIFEST_RELATIVE).read_text(encoding="utf-8"))
    assert manifest["plugins"][0]["source"] == {"source": "local", "path": "plugins/probe-mod"}
    assert (out / "plugins" / "probe-mod" / "skills" / "module.yaml").is_file()


def test_air_gap_matrix_ship_without_github_urls(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """I/O matrix: air-gap install uses local plugin trees, not github.com."""
    prefix = tmp_path / "env"
    share = prefix / "share" / "probe-mod"
    skills = share / "skills"
    skills.mkdir(parents=True)
    (skills / "module.yaml").write_text("name: probe-mod\n", encoding="utf-8")
    monkeypatch.setenv("CONDA_PREFIX", str(prefix))

    catalog_dir = _write_catalog(
        tmp_path,
        """
backends:
  conda-channel:
    plugin: conda-channel
    state: "on"
sources:
  estate-listings:
    plugin: estate-listings
    state: "on"
  wielded-suite:
    plugin: wielded-suite
    state: "on"
""",
    )
    (catalog_dir / "registry").mkdir(exist_ok=True)
    (catalog_dir / "registry" / "estate.yaml").write_text("source: estate-listings\nmodules: []\n", encoding="utf-8")
    (catalog_dir / CLAUDE_MANIFEST_RELATIVE.parent).mkdir(parents=True, exist_ok=True)
    (catalog_dir / CLAUDE_MANIFEST_RELATIVE).write_text(
        '{"name":"test-catalog","owner":{"name":"t"},"plugins":[]}\n', encoding="utf-8"
    )
    (catalog_dir / CODEX_MANIFEST_RELATIVE.parent).mkdir(parents=True, exist_ok=True)
    (catalog_dir / CODEX_MANIFEST_RELATIVE).write_text(
        '{"name":"test-catalog","interface":{"displayName":"T"},"plugins":[]}\n', encoding="utf-8"
    )

    probe = _row("probe-mod", "wielded-suite")
    monkeypatch.setattr(
        "pyforge.steward.catalog.WieldedSuiteSource.listings",
        lambda self, ctx: [probe],
    )
    monkeypatch.setattr(
        "pyforge.steward.catalog.EstateFramesSource.listings",
        lambda self, ctx: [],
    )
    engine = CatalogEngine(tmp_path, load_config(catalog_dir / "catalog.yaml"), catalog_dir=catalog_dir)
    assert engine.render(write=True).ok
    result = engine.ship(snapshot_dir=tmp_path / "snap")
    assert result.ok, result.findings
    manifest = json.loads((tmp_path / "snap" / CLAUDE_MANIFEST_RELATIVE).read_text(encoding="utf-8"))
    for plugin in manifest["plugins"]:
        assert plugin["source"]["source"] == "local"
        assert "github.com" not in json.dumps(plugin["source"])


# ---------------------------------------------------------------------------
# Story 60.2 — publish uses tools we wield; steward records the review
# ---------------------------------------------------------------------------


def _write_listing_draft(tmp_path: Path, name: str) -> Path:
    path = tmp_path / f"{name}-listing.yaml"
    path.write_text(
        textwrap.dedent(
            f"""\
            name: {name}
            description: a test module
            repository: https://github.com/acme/{name}
            """
        ),
        encoding="utf-8",
    )
    return path


def test_io_matrix_publish_without_steward_review_refuses(tmp_path: Path) -> None:
    engine = _estate_engine(tmp_path, "modules: []\n")
    listing = _write_listing_draft(tmp_path, "probe-mod")
    missing_review = tmp_path / "catalog" / "registry" / "reviews" / "probe-mod.yaml"
    result = engine.publish(listing, missing_review)
    assert not result.ok
    assert result.findings[0].code == "publish-refused"
    assert "not found" in result.findings[0].message


def test_publish_with_review_appends_estate_row(tmp_path: Path) -> None:
    engine = _estate_engine(tmp_path, "modules: []\n")
    catalog_dir = tmp_path / "catalog"
    review = _write_review(catalog_dir / "registry" / "reviews", "probe-mod")
    listing = _write_listing_draft(tmp_path, "probe-mod")
    result = engine.publish(listing, review)
    assert result.ok and result.wrote_estate
    import yaml

    registry = yaml.safe_load((catalog_dir / "registry" / "estate.yaml").read_text(encoding="utf-8"))
    assert len(registry["modules"]) == 1
    row = registry["modules"][0]
    assert row["name"] == "probe-mod"
    assert row["trust_tier"] == "community-reviewed"
    assert row["source"] == "estate-listings"
    assert engine.render(write=True).ok
    assert engine.check().ok


def test_check_lists_hand_edited_module_without_review(tmp_path: Path) -> None:
    engine = _engine(
        tmp_path,
        """
        sources:
          estate-listings: {plugin: estate-listings, state: "on", path: registry/estate.yaml}
        """,
    )
    registry = engine.catalog_dir / "registry"
    registry.mkdir(parents=True)
    (registry / "estate.yaml").write_text(
        textwrap.dedent(
            """\
            modules:
              - name: sneaky-mod
                repository: https://github.com/acme/sneaky-mod
                trust_tier: unverified
            """
        ),
        encoding="utf-8",
    )
    report = engine.check()
    assert not report.ok
    codes = {f.code for f in report.findings}
    assert "listing-no-review" in codes


def test_publish_refuses_wielded_suite_module(tmp_path: Path) -> None:
    wielded_name = _WIELDED_MODULES[0]
    engine = _estate_engine(tmp_path, "modules: []\n")
    catalog_dir = tmp_path / "catalog"
    review = _write_review(catalog_dir / "registry" / "reviews", wielded_name)
    listing = _write_listing_draft(tmp_path, wielded_name)
    result = engine.publish(listing, review)
    assert not result.ok
    assert result.findings[0].code == "publish-certified-wielded"


def test_a_member_that_left_the_active_set_is_an_ordinary_estate_listing(tmp_path: Path) -> None:
    """DW-steward-164-6: only the members the suite still wields are Certified through the wielded-suite source, so a
    departed member's name is neither refused as a duplicate of one nor refused at publish."""
    departed = "bmad-builder"
    assert departed not in _WIELDED_MODULES
    engine = _estate_engine(
        tmp_path,
        f"modules:\n  - {{name: {departed}, repository: https://github.com/acme/{departed}}}\n",
        extra_sources='  wielded-suite: {plugin: wielded-suite, state: "on"}\n',
    )
    assert engine.render(write=True).ok
    assert [f.code for f in engine.check().findings] == []
    review = _write_review(tmp_path / "catalog" / "registry" / "reviews", departed)
    result = engine.publish(_write_listing_draft(tmp_path, departed), review)
    assert [f.code for f in result.findings] == []


def test_publish_installs_review_record_when_path_is_not_canonical(tmp_path: Path) -> None:
    engine = _estate_engine(tmp_path, "modules: []\n")
    catalog_dir = tmp_path / "catalog"
    review = _write_review(tmp_path / "elsewhere" / "reviews", "off-path-mod")
    listing = _write_listing_draft(tmp_path, "off-path-mod")
    assert engine.publish(listing, review).ok
    canonical = catalog_dir / "registry" / "reviews" / "off-path-mod.yaml"
    assert canonical.is_file()
    assert engine.render(write=True).ok
    assert engine.check().ok


def test_cli_catalog_publish_dry_run(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    catalog_dir = _write_catalog(
        tmp_path,
        textwrap.dedent(
            """\
            sources:
              estate-listings: {plugin: estate-listings, state: "on", path: registry/estate.yaml}
            """
        ),
    )
    (catalog_dir / "registry").mkdir(parents=True, exist_ok=True)
    (catalog_dir / "registry" / "estate.yaml").write_text("source: estate-listings\nmodules: []\n", encoding="utf-8")
    review = _write_review(catalog_dir / "registry" / "reviews", "cli-mod")
    listing = _write_listing_draft(tmp_path, "cli-mod")
    monkeypatch.chdir(tmp_path)
    code = main(
        [
            "catalog",
            "publish",
            "--catalog",
            str(catalog_dir),
            "--listing",
            str(listing),
            "--review",
            str(review),
            "--dry-run",
        ]
    )
    assert code == EXIT_OK
