"""Schema v30: the category column of `cwe_categories` is `conda_forge_atlas_category`.

A table created under an older schema holds the column under another name; `init_schema` renames it in place, so a
database keeps its catalog rows without a refetch.
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pytest

_SCRIPTS_DIR = Path(__file__).resolve().parent.parent.parent / "scripts"


@pytest.fixture(scope="module")
def atlas_mod():
    if str(_SCRIPTS_DIR) not in sys.path:
        sys.path.insert(0, str(_SCRIPTS_DIR))
    spec = importlib.util.spec_from_file_location("conda_forge_atlas", _SCRIPTS_DIR / "conda_forge_atlas.py")
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    sys.modules["conda_forge_atlas"] = mod
    spec.loader.exec_module(mod)
    return mod


def _cwe_columns(conn) -> list[str]:
    return [row["name"] for row in conn.execute("PRAGMA table_info(cwe_categories)")]


def test_an_older_table_keeps_its_rows_and_takes_the_column_name(tmp_path, atlas_mod):
    conn = atlas_mod.open_db(tmp_path / "atlas.db")
    try:
        atlas_mod.init_schema(conn)
        conn.execute("ALTER TABLE cwe_categories RENAME COLUMN conda_forge_atlas_category TO older_category")
        conn.execute(
            "INSERT INTO cwe_categories (cwe_id, cwe_name, older_category, cwe_abstraction, source_fetched_at) "
            "VALUES ('CWE-79', 'XSS', 'Injection', 'Base', 1)"
        )
        conn.execute("INSERT OR REPLACE INTO meta(key, value) VALUES ('schema_version', '29')")
        conn.commit()

        atlas_mod.init_schema(conn)

        assert "conda_forge_atlas_category" in _cwe_columns(conn)
        assert "older_category" not in _cwe_columns(conn)
        row = conn.execute(
            "SELECT conda_forge_atlas_category FROM cwe_categories WHERE cwe_id = 'CWE-79'"
        ).fetchone()
        assert row[0] == "Injection"
        assert atlas_mod._load_cwe_categories(conn) == {"CWE-79": "Injection"}
        version = conn.execute("SELECT value FROM meta WHERE key = 'schema_version'").fetchone()[0]
        assert int(version) == atlas_mod.SCHEMA_VERSION >= 30
    finally:
        conn.close()


def test_a_second_run_changes_nothing(tmp_path, atlas_mod):
    conn = atlas_mod.open_db(tmp_path / "atlas.db")
    try:
        atlas_mod.init_schema(conn)
        before = _cwe_columns(conn)
        atlas_mod.init_schema(conn)
        assert _cwe_columns(conn) == before
    finally:
        conn.close()
