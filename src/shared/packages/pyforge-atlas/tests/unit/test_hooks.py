"""Story A3 — ``ProjectHooks.after_catalog_created`` unit tests (collected by
``kedro-test``).

Review-pass P5 (HEADLINE): the hook is the ENTIRE production TTL-wiring path, yet
the dataset unit tests set ``.ttl_seconds`` directly and never exercise it — a real
hook bug would ship as "the pipeline silently never re-fetches." These tests drive
``after_catalog_created`` against a REAL kedro 1.5.0 ``DataCatalog`` (keys()/
__getitem__ verified live) and assert the injection, the loud-fail on a missing ttl
(P6), that the hook builds the incremental entries and no other (P7), and the interface
guard (P8).

Fixture-based, offline, non-credentialed (NFR-1/AD-11): tmp_path Parquet filepaths,
no HTTP/DB, no ``load()``/``save()`` (construction only).

Story 2.4: every call here passes ``parameters`` in the shape Kedro passes it
(``_as_kedro_passes``), and three tests make the call through Kedro's own hook manager.
Until that Story these tests passed ``parameters={"ttls": ...}``, a shape Kedro never
passes, and called the method directly, so they passed while no TTL reached a dataset
on a real session (``DW-atlas-6-3-2``). The Story's review found the test of a broken
entry had never reached the branch it named; the hook no longer has that branch, and a
test holds what it does instead.
"""

from __future__ import annotations

from typing import Any

import pytest
from kedro.framework.hooks.manager import _create_hook_manager, _register_hooks
from kedro.io import DataCatalog, DatasetError

from pyforge.atlas.datasets import IncrementalParquetDataset
from pyforge.atlas.hooks import ProjectHooks

_INCR = "pyforge.atlas.datasets.IncrementalParquetDataset"


def _conf(tmp_path, names):
    """Raw catalog config: an IncrementalParquetDataset per name plus one
    non-matching (plain pandas.ParquetDataset) entry."""
    cfg = {name: {"type": _INCR, "filepath": str(tmp_path / name / f"{name}.parquet")} for name in names}
    cfg["plain_output"] = {
        "type": "pandas.ParquetDataset",
        "filepath": str(tmp_path / "plain_output" / "plain_output.parquet"),
    }
    return cfg


def _as_kedro_passes(params: dict[str, Any]) -> dict[str, Any]:
    """``parameters`` as ``KedroContext._get_parameters`` builds it for ``after_catalog_created``: the whole
    dictionary under ``parameters``, and each name under ``params:<name>``, a nested one dotted. There is no bare
    ``ttls`` key in it. ``test_kedro_keys_the_ttls_params_ttls`` in
    ``tests/unit/orchestration/test_ttl_reaches_each_plane.py`` holds that shape on a real session of atlas's
    project."""
    passed: dict[str, Any] = {"parameters": params}

    def add(name: str, value: Any) -> None:
        passed[f"params:{name}"] = value
        if isinstance(value, dict):
            for field, field_value in value.items():
                add(f"{name}.{field}", field_value)

    for name, value in params.items():
        add(name, value)
    return passed


def _call_as_kedro_calls(catalog: DataCatalog, conf: dict[str, Any], params: dict[str, Any]) -> None:
    """Fire ``after_catalog_created`` through Kedro's own hook manager, with every argument of the hookspec, as
    ``KedroContext._get_catalog`` does. pluggy then decides which arguments ``ProjectHooks`` is handed."""
    manager = _create_hook_manager()
    _register_hooks(manager, (ProjectHooks(),))
    manager.hook.after_catalog_created(
        catalog=catalog,
        conf_catalog=conf,
        conf_creds={},
        parameters=_as_kedro_passes(params),
        save_version=None,
        load_versions=None,
    )


# -- Story 2.4: the call as Kedro makes it ---------------------------------


def test_kedro_s_own_call_gives_each_incremental_dataset_its_ttl(tmp_path):
    """pluggy passes an implementation only the arguments it declares without a default, and Kedro keys the TTLs
    ``params:ttls``. With defaults on the hook's arguments, or with the key ``ttls``, no TTL arrives."""
    conf = _conf(tmp_path, ["ds_a", "ds_b"])
    catalog = DataCatalog.from_config(conf)

    _call_as_kedro_calls(catalog, conf, {"ttls": {"ds_a": 604800, "ds_b": 2592000}})

    assert {name: catalog[name].ttl_seconds for name in ("ds_a", "ds_b")} == {"ds_a": 604800, "ds_b": 2592000}


def test_kedro_s_own_call_reaches_the_guard_for_an_entry_with_no_ttl(tmp_path):
    """The guard reads ``conf_catalog``, which pluggy must pass too: an incremental entry with no TTL fails the
    call Kedro makes, not only a direct one."""
    conf = _conf(tmp_path, ["ds_a", "ds_b"])
    catalog = DataCatalog.from_config(conf)

    with pytest.raises(ValueError, match=r"never re-fetch: \['ds_b'\]"):
        _call_as_kedro_calls(catalog, conf, {"ttls": {"ds_a": 7}})


# -- P5: the hook actually injects per-dataset ttls ------------------------


def test_after_catalog_created_injects_matching_and_leaves_others_none(tmp_path):
    conf = _conf(tmp_path, ["ds_a", "ds_b"])
    catalog = DataCatalog.from_config(conf)
    ttls = {"ds_a": 604800, "ds_b": 2592000}

    ProjectHooks().after_catalog_created(
        catalog=catalog, conf_catalog=conf, parameters=_as_kedro_passes({"ttls": ttls})
    )

    # matching IncrementalParquetDataset instances received their ttl...
    assert catalog["ds_a"].ttl_seconds == 604800
    assert catalog["ds_b"].ttl_seconds == 2592000
    # ...and the non-matching (plain) dataset was untouched (not an
    # IncrementalParquetDataset, so it has no ttl_seconds attribute at all).
    assert not isinstance(catalog["plain_output"], IncrementalParquetDataset)


def test_after_catalog_created_coerces_string_ttl(tmp_path):
    """A ttls value arriving as a string is coerced by the dataset setter (P3)
    exercised through the real hook path."""
    conf = _conf(tmp_path, ["ds_a"])
    catalog = DataCatalog.from_config(conf)
    ProjectHooks().after_catalog_created(
        catalog=catalog, conf_catalog=conf, parameters=_as_kedro_passes({"ttls": {"ds_a": "3600"}})
    )
    assert catalog["ds_a"].ttl_seconds == 3600


def test_no_ttls_namespace_injects_nothing_when_no_flipped_entries(tmp_path):
    """A catalog with no IncrementalParquetDataset entries + no ttls is a no-op."""
    conf = {
        "plain_output": {
            "type": "pandas.ParquetDataset",
            "filepath": str(tmp_path / "p.parquet"),
        }
    }
    catalog = DataCatalog.from_config(conf)
    # parameters with no 'ttls' key at all -> no injection, no raise
    ProjectHooks().after_catalog_created(catalog=catalog, conf_catalog=conf, parameters=_as_kedro_passes({}))


# -- P6: a flipped-but-un-TTL'd entry FAILS LOUDLY -------------------------


def test_flipped_entry_without_ttl_raises(tmp_path):
    """An IncrementalParquetDataset with no params:ttls.<name> would keep
    ttl_seconds=None and SILENTLY never re-fetch. The hook must raise so a
    divergence between the flip list and the ttls namespace fails the run."""
    conf = _conf(tmp_path, ["ds_a", "ds_b"])
    catalog = DataCatalog.from_config(conf)
    # ttls covers ds_a only -> ds_b is a flipped-but-un-TTL'd entry
    with pytest.raises(ValueError, match=r"never re-fetch: \['ds_b'\]"):
        ProjectHooks().after_catalog_created(
            catalog=catalog, conf_catalog=conf, parameters=_as_kedro_passes({"ttls": {"ds_a": 7}})
        )


def test_all_flipped_entries_covered_does_not_raise(tmp_path):
    conf = _conf(tmp_path, ["ds_a", "ds_b"])
    catalog = DataCatalog.from_config(conf)
    ProjectHooks().after_catalog_created(
        catalog=catalog, conf_catalog=conf, parameters=_as_kedro_passes({"ttls": {"ds_a": 7, "ds_b": 9}})
    )


# -- P7: the hook builds the incremental entries and no other --------------


def test_a_ttl_that_names_no_catalog_entry_is_ignored(tmp_path):
    """A ``ttls`` key with no catalog entry is never looked up: the hook walks the catalog's own entries. The
    healthy entry still gets its TTL."""
    conf = _conf(tmp_path, ["ds_a"])
    catalog = DataCatalog.from_config(conf)
    ProjectHooks().after_catalog_created(
        catalog=catalog,
        conf_catalog=conf,
        parameters=_as_kedro_passes({"ttls": {"ds_a": 11, "ghost": 22}}),
    )
    assert catalog["ds_a"].ttl_seconds == 11


def test_only_incremental_entries_are_built(tmp_path, monkeypatch):
    """``params:ttls`` names datasets of other classes too (20 of the 36 keys of atlas's own parameters), and the
    hook has nothing to give them. It skips BEFORE ``catalog[name]``, so they stay lazy. Proven by making
    ``__getitem__`` record which names it was asked to build: ``plain_output`` has a TTL here and is never asked
    for."""
    conf = _conf(tmp_path, ["ds_a", "ds_b"])
    catalog = DataCatalog.from_config(conf)

    accessed: list[str] = []
    orig_getitem = type(catalog).__getitem__

    def _spy(self, name):
        accessed.append(name)
        return orig_getitem(self, name)

    monkeypatch.setattr(type(catalog), "__getitem__", _spy)
    ProjectHooks().after_catalog_created(
        catalog=catalog,
        conf_catalog=conf,
        parameters=_as_kedro_passes({"ttls": {"ds_a": 5, "ds_b": 6, "plain_output": 7}}),
    )
    assert "plain_output" not in accessed
    assert set(accessed) == {"ds_a", "ds_b"}


def test_an_incremental_entry_that_cannot_be_built_fails_the_build_with_its_own_error(tmp_path):
    """Kedro takes an entry out of the catalog before it builds it. A hook that swallowed the build error would
    leave a catalog that no longer names the entry, and a later ``catalog["broken"]`` would raise
    ``DatasetNotFoundError`` in place of the real error. So the error leaves the hook as it is."""
    conf = _conf(tmp_path, ["ds_a"])
    conf["broken"] = {"type": _INCR, "filepath": str(tmp_path / "broken" / "broken.parquet"), "no_such_argument": 1}
    catalog = DataCatalog.from_config(conf)

    with pytest.raises(DatasetError, match="no_such_argument"):
        _call_as_kedro_calls(catalog, conf, {"ttls": {"ds_a": 11, "broken": 22}})


# -- P8: guard the catalog interface --------------------------------------


def test_catalog_without_keys_interface_raises():
    """A catalog lacking keys()/__getitem__ (e.g. a classic pre-1.x catalog with
    only .list()) would silently inject nothing — the hook must fail clearly."""

    class _LegacyCatalogStub:
        def list(self):  # noqa: A003 - mimics the old API deliberately
            return ["ds_a"]

    with pytest.raises(TypeError, match="keys.*__getitem__"):
        ProjectHooks().after_catalog_created(
            catalog=_LegacyCatalogStub(), conf_catalog={}, parameters=_as_kedro_passes({"ttls": {}})
        )
