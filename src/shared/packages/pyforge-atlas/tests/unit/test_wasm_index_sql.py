"""The ``ci_red`` projection in ``wasm/index.html`` agrees with ``semantic/metrics.py`` on a NULL status.

``wasm-smoke`` (``tests/integration/wasm/test_wasm_smoke.py``) drives a headless Chromium and needs
the built artifact. This test needs neither: it reads the SQL text out of the page's script and runs it
in DuckDB over a Parquet file with a NULL ``ci_status`` row (DW-10-4-3). ``ci_red`` is false for an
unknown status (``metrics.py`` fills a NULL with False), never SQL NULL.
"""

from __future__ import annotations

import re
from pathlib import Path

import duckdb

INDEX_HTML = Path(__file__).resolve().parents[2] / "wasm" / "index.html"


def _page_query() -> str:
    """The page's ``conn.query(...)`` SQL: the JS string literals it concatenates, joined."""
    script = INDEX_HTML.read_text(encoding="utf-8")
    start = script.rfind("conn.query(", 0, script.index("read_parquet('fh.parquet')"))
    end = script.index(")).toArray", start)
    literals = re.findall(r'"((?:[^"\\]|\\.)*)"', script[start:end])
    return "".join(literals)


def test_the_page_projects_a_null_ci_status_as_not_red(tmp_path):
    parquet = tmp_path / "fh.parquet"
    con = duckdb.connect(":memory:")
    con.execute(
        "COPY (SELECT * FROM (VALUES ('a', 'failure'), ('b', 'success'), ('c', NULL), ('d', 'error')) "
        f"AS t(feedstock_name, ci_status)) TO '{parquet}' (FORMAT parquet)"
    )
    sql = _page_query().replace("'fh.parquet'", f"'{parquet}'")
    assert "ci_red" in sql
    rows = con.execute(sql).fetchall()
    assert {name: red for name, _status, red in rows} == {"a": True, "b": False, "c": False, "d": True}
