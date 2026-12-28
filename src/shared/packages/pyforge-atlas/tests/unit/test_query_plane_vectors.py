"""Steward 34.3: vectors persist on the plane writer (FR-48, canopy AD-22)."""

from __future__ import annotations

import ast
import inspect
from pathlib import Path

import duckdb
import pytest

from pyforge.atlas import query_plane_vectors
from pyforge.atlas.duckdb_writer import ATLAS_DUCKDB_NAME
from pyforge.atlas.query_plane_vectors import extract_real_arrays_onto_plane, nearest_neighbor, open_plane_rag_store
from pyforge.atlas.rag import HashingEmbedder
from pyforge.atlas.rag.store import load_vss_offline

ATLAS_ROOT = Path(__file__).resolve().parents[2]
VECTORS_MODULE = ATLAS_ROOT / "src" / "pyforge" / "atlas" / "query_plane_vectors.py"
STORE_MODULE = ATLAS_ROOT / "src" / "pyforge" / "atlas" / "rag" / "store.py"


def _has_vss() -> bool:
    try:
        con = duckdb.connect(
            config={
                "autoinstall_known_extensions": False,
                "autoload_known_extensions": False,
            }
        )
        try:
            load_vss_offline(con)
            return True
        finally:
            con.close()
    except Exception:
        return False


requires_vss = pytest.mark.skipif(
    not _has_vss(),
    reason="vss DuckDB extension is not provisioned in local cache",
)


@requires_vss
def test_extract_plants_float_n_and_vss_returns_row(tmp_path: Path) -> None:
    plane = tmp_path / ATLAS_DUCKDB_NAME
    planted = [1.0, 0.0, 0.0, 0.0]
    other = [0.0, 1.0, 0.0, 0.0]
    writer = extract_real_arrays_onto_plane(
        plane,
        [("planted", planted), ("other", other)],
        dim=4,
    )
    try:
        hits = nearest_neighbor(writer, planted, dim=4, k=1)
        assert hits[0][0] == "planted"
        assert hits[0][1] == pytest.approx(0.0)
        extras = list(tmp_path.glob("*.duckdb"))
        assert extras == [plane]
    finally:
        writer.close()


@requires_vss
def test_open_plane_rag_store_uses_writer_not_memory(tmp_path: Path) -> None:
    plane = tmp_path / ATLAS_DUCKDB_NAME
    store = open_plane_rag_store(plane, embedder=HashingEmbedder(dim=32))
    try:
        store.index([("a", "alpha token cluster"), ("b", "unrelated rust crate")])
        hits = store.similarity_search("alpha token", k=1)
        assert hits[0]["id"] == "a"
        assert Path(store.con.execute("PRAGMA database_list").fetchone()[2]).name == ATLAS_DUCKDB_NAME
    finally:
        store.close()


def test_open_plane_rag_store_rejects_second_duckdb(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="atlas.duckdb"):
        open_plane_rag_store(tmp_path / "other.duckdb")


def test_consumer_path_does_not_install() -> None:
    text = VECTORS_MODULE.read_text(encoding="utf-8")
    tree = ast.parse(text, filename=str(VECTORS_MODULE))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            assert "INSTALL" not in node.value
    source = inspect.getsource(extract_real_arrays_onto_plane)
    assert "LOAD" in source or "load_vss_offline" in source
    store_src = STORE_MODULE.read_text(encoding="utf-8")
    assert "def load_vss_offline" in store_src
    assert 'con.execute("INSTALL vss")' in store_src  # attended only
    assert store_src.index("def load_vss_offline") < store_src.index("def provision_vss")


class _FakeWriter:
    """Records the SQL a writer is sent, so the vectors writer is measured without ``vss``."""

    def __init__(self, rows: list[tuple[object, ...]] | None = None) -> None:
        self.sql: list[tuple[str, object]] = []
        self.closed = False
        self._rows = rows or []

    def execute(self, sql: str, params: object = None) -> _FakeWriter:
        self.sql.append((sql, params))
        return self

    def fetchall(self) -> list[tuple[object, ...]]:
        return self._rows

    def close(self) -> None:
        self.closed = True


@pytest.fixture
def fake_writer(monkeypatch: pytest.MonkeyPatch) -> _FakeWriter:
    writer = _FakeWriter()
    loaded: list[object] = []
    opened: list[Path] = []

    def _connect(path: Path) -> _FakeWriter:
        opened.append(path)
        return writer

    monkeypatch.setattr(query_plane_vectors, "connect_writer", _connect)
    monkeypatch.setattr(query_plane_vectors, "load_vss_offline", loaded.append)
    writer.loaded = loaded  # type: ignore[attr-defined]
    writer.opened = opened  # type: ignore[attr-defined]
    return writer


def test_extract_loads_vss_then_casts_each_row_and_indexes_it(tmp_path: Path, fake_writer: _FakeWriter) -> None:
    returned = extract_real_arrays_onto_plane(
        tmp_path / ATLAS_DUCKDB_NAME, [("a", [1, 2]), ("b", (3.5, 4))], dim=2, table="vecs"
    )

    assert returned is fake_writer
    assert fake_writer.loaded == [fake_writer]  # type: ignore[attr-defined]
    statements = [sql for sql, _ in fake_writer.sql]
    assert statements[1] == "CREATE TABLE IF NOT EXISTS vecs (id VARCHAR, emb FLOAT[2])"
    assert [params for sql, params in fake_writer.sql if sql.startswith("INSERT")] == [
        ["a", [1.0, 2.0]],
        ["b", [3.5, 4.0]],
    ]
    assert all(type(x) is float for sql, params in fake_writer.sql if sql.startswith("INSERT") for x in params[1])
    assert statements[-1] == "CREATE INDEX vecs_hnsw ON vecs USING HNSW (emb) WITH (metric = 'l2sq')"
    assert not fake_writer.closed


def test_extract_closes_the_writer_on_a_vector_of_the_wrong_width(tmp_path: Path, fake_writer: _FakeWriter) -> None:
    with pytest.raises(ValueError, match="has dim 1, expected 2"):
        extract_real_arrays_onto_plane(tmp_path / ATLAS_DUCKDB_NAME, [("a", [1.0])], dim=2)
    assert fake_writer.closed


@pytest.mark.parametrize("table", ["1abc", "a;drop", "", None])
def test_extract_refuses_a_table_that_is_not_an_identifier(tmp_path: Path, fake_writer: _FakeWriter, table) -> None:
    with pytest.raises(ValueError, match="invalid table identifier"):
        extract_real_arrays_onto_plane(tmp_path / ATLAS_DUCKDB_NAME, [], dim=2, table=table)
    assert fake_writer.sql == []


def test_extract_refuses_a_second_duckdb_file_before_opening_a_writer(tmp_path: Path, fake_writer: _FakeWriter) -> None:
    with pytest.raises(ValueError, match="plane writer must be"):
        extract_real_arrays_onto_plane(tmp_path / "other.duckdb", [], dim=2)
    assert fake_writer.opened == []  # type: ignore[attr-defined]


def test_nearest_neighbor_asks_duckdb_for_the_ranking() -> None:
    con = _FakeWriter(rows=[("a", 0), ("b", 2.5)])

    assert nearest_neighbor(con, [1, 2], dim=2, table="vecs", k=2) == [("a", 0.0), ("b", 2.5)]
    sql, params = con.sql[0]
    assert "FROM vecs ORDER BY distance ASC, id ASC LIMIT ?" in sql
    assert params == [[1.0, 2.0], 2]
    assert all(type(x) is float for x in params[0])


def test_open_plane_rag_store_hands_the_plane_writer_to_the_store(
    tmp_path: Path, fake_writer: _FakeWriter, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(query_plane_vectors, "DuckdbVssRagStore", lambda **kwargs: kwargs)

    assert open_plane_rag_store(tmp_path / ATLAS_DUCKDB_NAME, dim=8) == {"connection": fake_writer, "dim": 8}


def test_open_plane_rag_store_refuses_a_second_duckdb_before_opening_a_writer(
    tmp_path: Path, fake_writer: _FakeWriter
) -> None:
    with pytest.raises(ValueError, match="plane writer must be"):
        open_plane_rag_store(tmp_path / "other.duckdb")
    assert fake_writer.opened == []  # type: ignore[attr-defined]
