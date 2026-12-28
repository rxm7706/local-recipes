"""Unit cases for the static-host emitter and its ``publish`` entry point (Story 61.1, FR-14).

Offline, against ``tmp_path``: the layout, the manifest, its verification and the
entry point's two exits. The HTTP-Range round trip stays in ``tests/integration/publish``.
"""

from __future__ import annotations

import json
from pathlib import Path

import pandas as pd
import pytest

from pyforge.atlas import publish
from pyforge.atlas.publish import __main__ as publish_main
from pyforge.atlas.publish import emitter


def _frame(rows: int) -> pd.DataFrame:
    return pd.DataFrame({"name": [f"pkg{i}" for i in range(rows)], "score": [float(i) for i in range(rows)]})


def test_the_package_exports_the_emitter_contract() -> None:
    assert publish.emit_static_site is emitter.emit_static_site
    assert publish.MANIFEST_NAME == "manifest.json"
    assert set(publish.__all__) >= {"emit_static_site", "load_manifest", "verify_manifest", "chunk_url"}


def test_emit_splits_rows_into_chunks_and_writes_a_matching_manifest(tmp_path: Path) -> None:
    manifest = emitter.emit_static_site({"b": _frame(5), "a": _frame(0)}, tmp_path, rows_per_chunk=2, row_group_size=1)

    assert list(manifest["datasets"]) == ["a", "b"]
    assert [c["rows"] for c in manifest["datasets"]["b"]["chunks"]] == [2, 2, 1]
    assert manifest["datasets"]["b"]["chunks"][0]["path"] == "b/b-0000.parquet"
    assert manifest["datasets"]["a"]["row_count"] == 0
    assert len(manifest["datasets"]["a"]["chunks"]) == 1
    assert manifest["datasets"]["b"]["schema"] == [["name", "string"], ["score", "double"]]
    assert emitter.load_manifest(tmp_path) == manifest
    assert emitter.verify_manifest(tmp_path) == manifest


def test_a_second_emit_is_byte_stable_and_replaces_the_dataset_directory(tmp_path: Path) -> None:
    emitter.emit_static_site({"a": _frame(3)}, tmp_path, rows_per_chunk=1)
    first = (tmp_path / emitter.MANIFEST_NAME).read_bytes()
    emitter.emit_static_site({"a": _frame(3)}, tmp_path, rows_per_chunk=3)
    emitter.emit_static_site({"a": _frame(3)}, tmp_path, rows_per_chunk=1)

    assert (tmp_path / emitter.MANIFEST_NAME).read_bytes() == first
    assert sorted(p.name for p in (tmp_path / "a").iterdir()) == ["a-0000.parquet", "a-0001.parquet", "a-0002.parquet"]


@pytest.mark.parametrize("name", ["", "..", "a/b", "a\\b", "x..y", "n" * 256])
def test_an_unsafe_dataset_name_is_refused_before_anything_is_written(tmp_path: Path, name: str) -> None:
    target = tmp_path / "site"
    with pytest.raises(ValueError):
        emitter.emit_static_site({"ok": _frame(1), name: _frame(1)}, target)
    assert not target.exists()


def test_a_non_string_dataset_name_is_refused() -> None:
    with pytest.raises(ValueError, match="non-empty string"):
        emitter._require_safe_name(7)  # type: ignore[arg-type]


@pytest.mark.parametrize(
    ("datasets", "target", "rows", "error"),
    [
        (None, "x", 1, TypeError),
        ({"a": pd.DataFrame()}, None, 1, TypeError),
        ({"a": pd.DataFrame()}, "x", 0, ValueError),
        ({"a": [1, 2]}, "x", 1, TypeError),
    ],
)
def test_bad_arguments_are_refused(tmp_path: Path, datasets, target, rows, error) -> None:
    with pytest.raises(error):
        emitter.emit_static_site(datasets, None if target is None else tmp_path / target, rows_per_chunk=rows)


def test_verify_names_a_missing_chunk(tmp_path: Path) -> None:
    emitter.emit_static_site({"a": _frame(2)}, tmp_path)
    (tmp_path / "a" / "a-0000.parquet").unlink()

    with pytest.raises(emitter.ManifestChecksumError, match="missing chunk a/a-0000.parquet"):
        emitter.verify_manifest(tmp_path)


def test_verify_names_a_chunk_that_no_longer_matches(tmp_path: Path) -> None:
    emitter.emit_static_site({"a": _frame(2)}, tmp_path)
    with (tmp_path / "a" / "a-0000.parquet").open("ab") as fh:
        fh.write(b"tail")

    with pytest.raises(emitter.ManifestChecksumError, match="does not match manifest"):
        emitter.verify_manifest(tmp_path)


@pytest.mark.parametrize(
    ("base", "path", "url"),
    [
        ("", "/a/a-0000.parquet", "a/a-0000.parquet"),
        ("https://mirror.example/site/", "a/a-0000.parquet", "https://mirror.example/site/a/a-0000.parquet"),
        ("https://mirror.example/site", "/a/a-0000.parquet", "https://mirror.example/site/a/a-0000.parquet"),
    ],
)
def test_chunk_url_composes_a_runtime_base_with_a_relative_path(base: str, path: str, url: str) -> None:
    assert emitter.chunk_url(base, path) == url


@pytest.mark.parametrize(("base", "path"), [("x", None), (None, "a")])
def test_chunk_url_refuses_none(base, path) -> None:
    with pytest.raises(TypeError):
        emitter.chunk_url(base, path)


def test_the_entry_point_emits_the_seed_and_names_each_chunk(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    seed = tmp_path / "seed.csv"
    _frame(3).to_csv(seed, index=False)
    target = tmp_path / "site"

    assert publish_main.main(["--seed", str(seed), "--target", str(target), "--rows-per-chunk", "2"]) == 0

    out = capsys.readouterr().out
    assert "core_feedstock_health: 3 rows, 2 chunk(s)" in out
    assert "core_feedstock_health/core_feedstock_health-0001.parquet" in out
    assert json.loads((target / "manifest.json").read_text())["datasets"]["core_feedstock_health"]["row_count"] == 3


def test_the_entry_point_defaults_to_the_packaged_seed(tmp_path: Path) -> None:
    seeded = len(pd.read_csv(publish_main._DEFAULT_SEED))

    assert publish_main.main(["--target", str(tmp_path)]) == 0
    assert emitter.verify_manifest(tmp_path)["datasets"]["core_feedstock_health"]["row_count"] == seeded > 0


def test_the_entry_point_exits_1_without_a_seed(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    assert publish_main.main(["--seed", str(tmp_path / "absent.csv"), "--target", str(tmp_path / "site")]) == 1
    assert "seed CSV not found" in capsys.readouterr().err
    assert not (tmp_path / "site").exists()
