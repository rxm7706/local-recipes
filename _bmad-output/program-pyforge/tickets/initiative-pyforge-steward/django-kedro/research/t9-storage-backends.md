# T9 storage backends — digest

Researched 2026-12-23. Short links: `KD` = https://github.com/kedro-org/kedro/blob/main , `KP` = https://github.com/kedro-org/kedro-plugins/blob/main/kedro-datasets , `PG` = https://www.postgresql.org/docs/current

## Q1 Kedro dataset contract (current: Kedro 1.9.0, 2026-12-07, Python >=3.11)

- Latest 0.19 release is 0.19.15 (2025-09-02, Python >=3.9) — https://pypi.org/pypi/kedro/json , accessed 2026-12-23 [confidence: high]
- Since 0.19.7 datasets implement public `load`/`save`, and `_load`/`_save` still work because `__init_subclass__` aliases them and wraps errors and logging; `save(None)` raises `DatasetError` — KD/kedro/io/core.py and KD/RELEASE.md , accessed 2026-12-23 [confidence: high]
- `_describe` returns a dict for printing and must be implemented; `_exists` backs `exists()` (default: warns, returns False); `_release` (default no-op) is called through `catalog.release` when the runner no longer needs cached data — KD/kedro/io/core.py and KD/kedro/runner/runner.py , accessed 2026-12-23 [confidence: high]
- `--only-missing-outputs` (1.0+) decides what to run with `catalog.exists` — KD/kedro/runner/runner.py , accessed 2026-12-23 [confidence: high]
- `Version(load, save)` is a namedtuple; `load=None` means latest, `save=None` means generate `YYYY-MM-DDThh.mm.ss.sssZ` (UTC, milliseconds; `VERSION_FORMAT="%Y-%m-%dT%H.%M.%S.%fZ"`) — KD/kedro/io/core.py , accessed 2026-12-23 [confidence: high]
- `AbstractVersionedDataset` is path-shaped (`filepath/<version>/filename`, `exists_function`, `glob_function`), caches resolved versions, and refuses to save over an existing version path — KD/kedro/io/core.py , accessed 2026-12-23 [confidence: high]
- `list_versions(full_path=True)` (newest first) was added in 1.3.0, so 0.19 has none — KD/RELEASE.md , accessed 2026-12-23 [confidence: high]
- Any `AbstractDataset` subclass (not only the versioned base) receives `version=Version(load_version, save_version)` in its constructor when the entry has `versioned: true` or the class has `versioned = True`; same code in 0.19.15 — KD/kedro/io/core.py (`parse_dataset_definition`), https://github.com/kedro-org/kedro/blob/0.19.15/kedro/io/core.py , accessed 2026-12-23 [confidence: high]
- `catalog.load(name, version=...)` is applied only to `AbstractVersionedDataset` instances and silently ignored otherwise — KD/kedro/io/data_catalog.py , accessed 2026-12-23 [confidence: high]
- In `KedroSession` the run identifier and the save version are the same timestamp string — KD/kedro/framework/session/session.py , accessed 2026-12-23 [confidence: high]
- The experimental `KedroServiceSession` (1.4+) has a UUID `session_id` and a separate `run_id` (caller-supplied or timestamp) used as save version — KD/kedro/framework/session/service_session.py , accessed 2026-12-23 [confidence: high]
- 1.x hooks: `before_pipeline_run(run_params, pipeline, catalog)` with `run_params["run_id"]`; `before_dataset_saved(dataset_name, data, node)` and `after_dataset_saved(dataset_name, data, node)` carry no run identifier; `after_catalog_created(..., save_version, load_versions)` — KD/kedro/framework/hooks/specs.py , accessed 2026-12-23 [confidence: high]
- In 0.19 the key is `session_id` (renamed to `run_id` in 1.0.0) — https://github.com/kedro-org/kedro/blob/0.19.15/kedro/framework/hooks/specs.py and KD/RELEASE.md , accessed 2026-12-23 [confidence: high]
- `ParallelRunner` workers build a new hook manager from `settings.HOOKS` and entry points, and datasets must be picklable — KD/kedro/runner/task.py , KD/docs/extend/how_to_create_a_custom_dataset.md , accessed 2026-12-23 [confidence: high]
- A generator node calls `catalog.save` (and dataset hooks) once per yielded chunk — KD/kedro/runner/task.py , accessed 2026-12-23 [confidence: high]
- Plugins auto-register hooks via `[project.entry-points."kedro.hooks"] name = "pkg.plugin:hooks"`; auto-discovered hooks run first; `DISABLE_HOOKS_FOR_PLUGINS` turns them off — KD/docs/extend/plugins.md , https://docs.kedro.org/en/stable/extend/hooks/introduction/ , accessed 2026-12-23 [confidence: high]
- Dataset-factory placeholders are applied with `str.format_map` to every string containing `}` at any depth of the entry's dicts and lists, so custom arguments get them (literal braces are affected too) — KD/kedro/io/catalog_config_resolver.py , accessed 2026-12-23 [confidence: high]
- A string value under any `credentials` key (recursing through dicts) is replaced by that entry from the credentials config — KD/kedro/io/catalog_config_resolver.py , accessed 2026-12-23 [confidence: high]
- Validation (1.6+) asks nothing of the dataset class: `DataCatalog` pops the `validator` key, validates before `save` and after `load`, the validator returns data or raises, the Pandera adapter covers pandas and Polars, and `severity: warn` passes data unchanged — KD/docs/catalog-data/dataset_validation.md , KD/kedro/io/data_catalog.py , accessed 2026-12-23 [confidence: high]

## Q2 What exists (kedro-datasets 10.0.0, 2026-11-03)

| Dataset | Load / save | Schema-change option | JSON/JSONB handling |
|---|---|---|---|
| `pandas.SQLTableDataset` | `read_sql_table` / `to_sql`; only default `index: False` | `save_args.if_exists`: pandas `fail` (default), `replace`, `append`, `delete_rows` (3.0+) | none |
| `pandas.SQLQueryDataset` | query only; `save` raises | none | none |
| `ibis.TableDataset` | `connection.table` / `create_view` or `create_table`, `insert`, `upsert`; default `materialized: view` | `mode`: `overwrite` (default), `append`, `error`, `errorifexists`, `ignore`, `upsert` | none |
| `polars.PolarsDatabaseDataset` (experimental) | `read_database` / `write_database` | `if_table_exists`: default `replace`; `append`, `fail` | none |
| `spark.SparkJDBCDataset` | Spark JDBC (PostgreSQL URL examples) | Spark `save_args` | none seen |

- Table sources: KP/kedro_datasets/pandas/sql_dataset.py , KP/kedro_datasets/ibis/table_dataset.py , KP/kedro_datasets_experimental/polars/polars_database_dataset.py , KP/kedro_datasets/spark/spark_jdbc_dataset.py , https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.to_sql.html , accessed 2026-12-23 [confidence: high; Spark row medium]
- None of the four non-Spark SQL datasets is versioned or records per-save metadata — same sources, accessed 2026-12-23 [confidence: high]
- kedro-datasets 8.0.0 and later require `kedro>=1.0.0rc1,<2`; 7.0.0 (2025-04-25, `kedro>=0.19.7`) is the last line that accepts 0.19 (6.0.0 also does) — https://pypi.org/pypi/kedro-datasets/7.0.0/json , https://pypi.org/pypi/kedro-datasets/8.0.0/json , accessed 2026-12-23 [confidence: high]
- `kedro-pg-jsonb`, `kedro-postgres`, `kedro-pg`, `kedro-sql`, `kedro-postgresql` and `kedro-jsonb` all return 404 on PyPI — https://pypi.org/pypi/kedro-pg-jsonb/json (and siblings), accessed 2026-12-23 [confidence: high]
- GitHub repository-name search finds none of those names; the only `kedro`+`sql` name is `biellls/kedro_sql_poc` (0 stars, last push 2022) — https://github.com/search?q=kedro+sql+in%3Aname&type=repositories , accessed 2026-12-23 [confidence: medium]
- Of 85 PyPI project names containing "kedro", none is named as a PostgreSQL/JSONB history store; `kedro-datasentinel` 0.0.1b2 advertises audit logs in databases, and `kedro-dolt` 0.1.0 (2021) targets the versioned SQL database Dolt — https://pypi.org/simple/ , https://pypi.org/project/kedro-datasentinel/ , https://pypi.org/project/kedro-dolt/ , accessed 2026-12-23 [confidence: medium: names and summaries only]

## Q3 PostgreSQL facts

| Major | Current minor (released) | First release | End of life |
|---|---|---|---|
| 16 | 16.16 (2026-11-12) | 2023-09-14 | 2028-11-09 |
| 17 | 17.12 (2026-11-12) | 2024-09-26 | 2029-11-08 |
| 18 | 18.7 (2026-11-12) | 2025-09-25 | 2030-11-14 |
| 19 | 19.0 (2026-11-19) | 2026-11-19 | 2031-11-19 |

- Table: https://www.postgresql.org/support/versioning/ , https://www.postgresql.org/docs/release/18.7/ , accessed 2026-12-23 [confidence: high; 16.16/17.12 dates medium, from the joint announcement]
- 16 added SQL/JSON constructors and `IS JSON`; 17 added `JSON_TABLE`, `JSON_EXISTS/QUERY/VALUE`, `MERGE ... RETURNING` with `merge_action()`, `COPY ... ON_ERROR ignore`, and a safe `search_path` during `REFRESH MATERIALIZED VIEW` — https://www.postgresql.org/docs/release/17.0/ , accessed 2026-12-23 [confidence: high; the PG16 clause from memory]
- 18 added asynchronous I/O (sequential scans, bitmap heap scans, vacuum), `uuidv7()`, virtual generated columns (now default), `RETURNING old/new`, `COPY REJECT_LIMIT`, parallel GIN builds — https://www.postgresql.org/docs/release/18.0/ , accessed 2026-12-23 [confidence: high]
- 19 changed default TOAST compression from `pglz` to `lz4`, added `COPY TO` JSON format, `COPY FROM ... ON_ERROR SET_NULL` and `REPACK (CONCURRENTLY)` — https://www.postgresql.org/docs/19/release-19.html , accessed 2026-12-23 [confidence: high]
- `ON_ERROR` works only with text/CSV input, not binary; binary format is type-exact and less portable — PG/sql-copy.html , accessed 2026-12-23 [confidence: high]
- `COPY FROM` is not supported on tables with row-level security; use `INSERT` — PG/sql-copy.html , accessed 2026-12-23 [confidence: high]
- TOAST triggers when a row exceeds about 2 kB and compresses or moves values out of line; one value is limited to 1 GB — PG/storage-toast.html , accessed 2026-12-23 [confidence: high]
- `jsonb` rejects NaN, infinity and `\u0000`, stores numbers as `numeric` (keeps trailing zeros), and does not preserve key order or duplicate keys — PG/datatype-json.html , accessed 2026-12-23 [confidence: high]
- `jsonb_path_ops` indexes `@>`, `@?`, `@@` only (not `?` key existence) and is usually much smaller than `jsonb_ops` — PG/datatype-json.html , accessed 2026-12-23 [confidence: high]
- GIN inserts are slow (many index entries per row); the docs advise drop-and-recreate for bulk loads, and `fastupdate` defers cost to a pending list that slows searches — PG/gin.html , accessed 2026-12-23 [confidence: high]
- One test (PG 18.6, 2,000,000 rows, 2026-11-10): JSONB table 422 MB vs typed 158 MB; `jsonb_path_ops` index 159 MB vs 13 MB b-tree; grouped `sum` 8–10x slower; 100,000-row update 9.8 s with GIN indexes vs 1.0 s typed — https://dev.to/importstatic/jsonb-vs-columns-in-postgresql-measured-on-2-million-rows-39ee , accessed 2026-12-23 [confidence: medium: single author]
- A 2,000-row test of ~10 kB values found lz4 compressing about 8x faster than pglz and smaller; not identified as JSONB — https://www.crunchydata.com/blog/postgres-19-compression-from-pglz-to-lz4 , accessed 2026-12-23 [confidence: medium]
- Rows with short keys and scalar values usually stay under 2 kB, so per-row JSONB is neither compressed nor moved out of line — inference from PG/storage-toast.html , accessed 2026-12-23 [confidence: medium]
- No published same-dataset comparison of JSONB with Parquet was found — search, accessed 2026-12-23 [confidence: medium]
- `REFRESH ... CONCURRENTLY` needs a populated view and a unique index on plain columns with no `WHERE`; only one refresh runs at a time; it takes `EXCLUSIVE` (readers continue), plain refresh takes `ACCESS EXCLUSIVE` — PG/sql-refreshmaterializedview.html , PG/explicit-locking.html , accessed 2026-12-23 [confidence: high]
- `DROP TABLE` takes `ACCESS EXCLUSIVE`; `ALTER TABLE` forms take it unless noted otherwise, which by inference covers `RENAME` and materialized-view drop — PG/explicit-locking.html , PG/sql-altertable.html , accessed 2026-12-23 [confidence: medium]
- `DROP` of an object with dependents fails unless `CASCADE`, which drops dependents recursively — PG/ddl-depend.html , accessed 2026-12-23 [confidence: high]
- Grants belong to the object, so a dropped and re-created view or materialized view starts with default privileges only — PG/ddl-priv.html (ownership only) plus memory, accessed 2026-12-23 [confidence: medium]
- Views reference tables by OID and are unaffected by `RENAME`, so a rename swap leaves them on the old object — https://www.postgresql.org/message-id/9628.1172543101%40sss.pgh.pa.us (2007), accessed 2026-12-23 [confidence: medium]
- `CREATE OR REPLACE VIEW` requires the same existing column names, order and types, and only allows appending columns; grants are kept — PG/sql-createview.html , accessed 2026-12-23 [confidence: high]
- A view checks privileges and RLS as its owner unless `security_invoker = true` — PG/sql-createview.html , accessed 2026-12-23 [confidence: high]
- `ALTER MATERIALIZED VIEW` offers no row-level-security action, and refresh runs as the view owner, so stored rows are not filtered per reader — PG/sql-altermaterializedview.html , https://github.com/postgres/postgres/blob/REL_18_STABLE/src/backend/commands/matview.c (lines 184–193), accessed 2026-12-23 [confidence: medium-high]
- RLS policies are evaluated per row before user conditions (except leakproof functions); superusers, `BYPASSRLS` and normally owners bypass them (`FORCE ROW LEVEL SECURITY` covers owners) — PG/ddl-rowsecurity.html , accessed 2026-12-23 [confidence: high]
- The docs give no RLS timings but call current-row-only policies the best-performing case; Supabase advises indexing policy columns and wrapping function calls in `select` — PG/ddl-rowsecurity.html , https://supabase.com/docs/guides/database/postgres/row-level-security-performance , accessed 2026-12-23 [confidence: medium]
- Dropping or detaching a partition is far faster than bulk `DELETE` and avoids vacuum work; a primary or unique key on a partitioned table must include the partition key; `DETACH ... CONCURRENTLY` is not allowed with a default partition — PG/ddl-partitioning.html , PG/sql-altertable.html , accessed 2026-12-23 [confidence: high]
- Foreign keys do not auto-index referencing columns, which cascading deletes need — PG/ddl-constraints.html , accessed 2026-12-23 [confidence: high]
- Virtual generated columns cannot use user-defined functions or types; no generated column can be in a partition key — PG/ddl-generated-columns.html , accessed 2026-12-23 [confidence: high]

## Q4 Drivers and DataFrame libraries

| Library | Current | Released |
|---|---|---|
| psycopg | 3.3.11 | 2026-12-23 |
| SQLAlchemy | 2.1.10 | 2026-12-04 |
| adbc-driver-postgresql | 1.13.0 | 2026-10-26 |
| pandas | 3.1.2 (3.0.0 on 2026-01-21) | 2026-11-30 |
| polars / pyarrow | 2.2.0 / 27.0.0 | 2026-11-24 / 2026-12-21 |

- Versions: https://pypi.org/pypi/<package>/json , accessed 2026-12-23 [confidence: high]
- SQLAlchemy 2.1 makes `postgresql://` default to psycopg 3 instead of psycopg2 — https://docs.sqlalchemy.org/en/21/changelog/migration_21.html , accessed 2026-12-23 [confidence: high]
- psycopg `cursor.copy()` with `write_row()` adapts values as queries do; an exception aborts the whole copy; async connections support the same pattern — https://www.psycopg.org/psycopg3/docs/basic/copy.html , accessed 2026-12-23 [confidence: high]
- Binary COPY needs exact types (`set_types`) and applies no casts — same URL, accessed 2026-12-23 [confidence: high]
- Dicts must be wrapped in `Json`/`Jsonb` (stdlib `json.dumps` by default); the binary jsonb dumper prefixes version byte `0x01`; in text COPY a ready JSON string is parsed by the server — https://www.psycopg.org/psycopg3/docs/basic/adapt.html , https://github.com/psycopg/psycopg/blob/master/psycopg/psycopg/types/json.py , accessed 2026-12-23 [confidence: high; last clause medium]
- `json.dumps` emits `NaN`/`Infinity` by default, which `jsonb` rejects — https://docs.python.org/3/library/json.html , PG/datatype-json.html , accessed 2026-12-23 [confidence: high]
- ADBC `adbc_ingest` takes Arrow tables/readers with modes `create` (default), `append`, `replace` (drops), `create_append` — https://arrow.apache.org/adbc/current/python/api/adbc_driver_manager.html , accessed 2026-12-23 [confidence: high]
- ADBC could not write `arrow.json` into an existing `jsonb` column until library release 24 (fix merged 2026-07-14; Python 1.12.0, 2026-07-28); plain strings still take the text writer — https://github.com/apache/arrow-adbc/pull/4505 , accessed 2026-12-23 [confidence: high; version mapping medium]
- ADBC and pandas claim better performance than SQLAlchemy without published figures — https://arrow.apache.org/adbc/current/python/recipe/postgresql.html , https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.to_sql.html , accessed 2026-12-23 [confidence: medium]
- pandas 3.0 made `str` the default string dtype, enforced copy-on-write, infers `us` datetimes, and added `if_exists="delete_rows"` — https://pandas.pydata.org/docs/whatsnew/v3.0.0.html , accessed 2026-12-23 [confidence: high]
- Polars `write_database` uses `engine="sqlalchemy"` (default; goes through pandas `to_sql`) or `"adbc"`, with `if_table_exists` `replace`/`append`/`fail` — https://docs.polars.io/api/python/stable/reference/api/polars.DataFrame.write_database.html , accessed 2026-12-23 [confidence: high]
- Arrow writes to PostgreSQL through ADBC — https://arrow.apache.org/adbc/current/driver/postgresql.html , accessed 2026-12-23 [confidence: high]
- `to_json` defaults: `double_precision=10` (max 15), `date_format` epoch (deprecated), `date_unit="ms"` — https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.to_json.html , accessed 2026-12-23 [confidence: high]

Measured round trip, `to_json(orient="records", lines=True)` then `read_json` (local run, pandas 3.0.6, two small scripts that are not kept here), 2026-12-23 [confidence: high for 3.0.6]:

| Input | Comes back |
|---|---|
| `int32` | `int64` |
| `Int64`/`boolean` with missing | `float64` |
| whole-number floats | `int64` |
| float 0.1234567890123456; 1e-12 | 0.123456789; 0.0 (at precision 15 the first is still inexact) |
| `inf` | NaN |
| digit strings `"001"` | `int64` 1 |
| `category` (ordered) | `str`, order lost |
| naive datetime, default / `iso` | float epoch-ms (unless column name looks date-like) / string; microseconds lost |
| tz-aware datetime | float or UTC `Z` string; zone lost |
| `date`, `timedelta` | float epoch-ms, or ISO strings with `iso` |
| `Decimal` | `float64` |
| `Period` | `to_json` fails |
| `UUID` objects | dict of bytes garbage |
| dicts/lists | preserved as objects |
| named index | dropped |
| empty frame | shape (0, 0): columns lost |

- Building from `json.loads` records instead (the driver path) differs: digit strings stay `str`, nullable bool becomes `object`, all-null becomes `object` — the second script, 2026-12-23 [confidence: medium: simulated, no database]

## Q5 Alternatives that keep PostgreSQL

| Project | Owner | Licence | Current | Maturity / limits |
|---|---|---|---|---|
| pg_duckdb | DuckDB org (with Hydra, MotherDuck) | MIT | 1.2.3, 2026-12-14 | 1.x; PG 14–19 |
| pg_parquet | Crunchy Data | PostgreSQL | 0.6.2, 2026-11-30 | pre-1.0; PG 14–19 |
| pg_mooncake | Mooncake Labs (joined Databricks 2025-10) | MIT (moonlink: BSL 1.1) | 0.3, 2026-11-29 | first release of new design; PG 14–18; needs logical replication and preload |
| pg_lake | Snowflake-Labs | Apache-2.0 | 3.7.5, 2026-12-14 | PG 16–19; Iceberg on object storage |
| DuckLake | DuckDB org | MIT | 1.1, 2026-10-21 (1.0: 2026-04-13) | catalog: PostgreSQL 12+, SQLite, DuckDB; MySQL not recommended |
| Lakekeeper | lakekeeper | Apache-2.0 | 0.15.3, 2026-12-11 | pre-1.0; PostgreSQL >=15 backend |
| Apache Polaris | ASF | Apache-2.0 | 1.9.1, 2026-11-29 | relational-JDBC metastore on PostgreSQL |
| Nessie | projectnessie | Apache-2.0 | 0.110.2, 2026-12-18 | pre-1.0; `JDBC`/`JDBC2` version store works with PostgreSQL |
| dlt | dlt-hub | Apache-2.0 | 1.34.0, 2026-12-22 | library |

- Table sources: https://github.com/duckdb/pg_duckdb , https://github.com/CrunchyData/pg_parquet , https://github.com/Mooncake-Labs/pg_mooncake , https://github.com/Mooncake-Labs/moonlink , https://www.databricks.com/blog/mooncake-labs-joins-databricks-accelerate-vision-lakebase , https://github.com/Snowflake-Labs/pg_lake , https://ducklake.select/ , https://www.ducklake.select/docs/stable/duckdb/usage/choosing_a_catalog_database , https://github.com/lakekeeper/lakekeeper , https://polaris.apache.org/releases/1.7.0/metastores/relational-jdbc/ , https://projectnessie.org/nessie-latest/configuration/ , https://pypi.org/pypi/dlt/json , accessed 2026-12-23 [confidence: high for versions/licences; medium for maturity wording]
- Neon stopped offering pg_mooncake and pg_duckdb to new projects — https://neon.com/blog/pg-mooncake-is-gone-long-live-mooncake , accessed 2026-12-23 [confidence: medium]
- No DuckLake issue or PR exists in `ibis-project/ibis` or `kedro-org/kedro-plugins`, and no Kedro integration was found; dlt has a DuckLake destination — GitHub issue search, https://dlthub.com/docs/dlt-ecosystem/destinations/ducklake , accessed 2026-12-23 [confidence: medium]
- dlt adds columns for new fields and variant columns (`name__v_text`) for type changes; contracts set `evolve` (default), `freeze`, `discard_row`, `discard_value` on tables, columns, data types — https://dlthub.com/docs/general-usage/schema-evolution , https://dlthub.com/docs/general-usage/schema-contracts , accessed 2026-12-23 [confidence: high]
- dlt tracks `_dlt_loads(load_id, schema_name, schema_version_hash, status, inserted_at)`, `_dlt_version` (schema history), `_dlt_pipeline_state`, and per-row `_dlt_load_id`, `_dlt_id` — https://dlthub.com/docs/general-usage/destination-tables , accessed 2026-12-23 [confidence: high]

## Q6 How tools record a stored output

| Tool | Record | Fields |
|---|---|---|
| Dagster | `AssetMaterialization` in `event_logs` | event log: run_id, step_key, asset_key, partition, timestamp; event: metadata, tags; tags `dagster/data_version`, `dagster/code_version`, input data versions; standard metadata row_count, column_schema, column_lineage, table_name, storage_kind, uri |
| Prefect | result metadata; `artifact` | storage_key, storage_block_id, serializer, expiration, prefect_version; artifact key, type, data, description, metadata, flow_run_id, task_run_id |
| MLflow 3 | `datasets`, `inputs`, `runs` | name, digest, source_type, source, schema, profile; input source/destination ids, step, tags; run source_version (code revision), status, times, artifact_uri |
| ZenML | `artifact_version` | version, version_number, type, uri, materializer, data_type, content_hash, item_count, save_type, artifact_store_id, tags, producer step link |
| dbt | `run_results.json` v6; `manifest.json` v12 | invocation_id, generated_at, unique_id, status, timing, execution_time, adapter_response, relation_name, compiled_code; nodes checksum, columns, schema, database, tags |

- Sources: https://github.com/dagster-io/dagster/blob/master/python_modules/dagster/dagster/_core/storage/event_log/schema.py (also `definitions/events.py`, `metadata/metadata_set.py`, `data_version.py`), https://github.com/PrefectHQ/prefect/blob/main/src/prefect/_internal/result_records.py (also `server/database/orm_models.py`), https://github.com/mlflow/mlflow/blob/master/mlflow/store/tracking/dbmodels/models.py , https://github.com/zenml-io/zenml/blob/main/src/zenml/zen_stores/schemas/artifact_schemas.py , https://schemas.getdbt.com/dbt/run-results/v6.json , https://schemas.getdbt.com/dbt/manifest/v12.json , accessed 2026-12-23 [confidence: high]
- Current versions: Dagster 1.13.35, Prefect 3.9.9, MLflow 3.19.0, ZenML 0.100.0, dbt-core 1.12.8 — https://pypi.org , accessed 2026-12-23 [confidence: high]

## Q7 Standards for dataset versions

- OpenLineage facets: schema (`fields`: name, type, description, ordinal_position, nested fields); version (`datasetVersion`); data-quality metrics (rowCount, bytes, fileCount, lastUpdated, per-column nullCount, distinctCount, sum, count, min, max, quantiles); storage (storageLayer, fileFormat); lifecycle (`ALTER`, `CREATE`, `DROP`, `OVERWRITE`, `RENAME`, `TRUNCATE`, previousIdentifier); output statistics (rowCount, size, fileCount) — https://github.com/OpenLineage/OpenLineage/tree/main/spec/facets , accessed 2026-12-23 [confidence: high]
- A vendor package `oleander-kedro` 0.0.2 advertises OpenLineage for Kedro; no official integration was found — https://pypi.org/project/oleander-kedro/ , accessed 2026-12-23 [confidence: medium]
- Kedro version example: `2024-01-15T10.30.00.000Z` — KD/kedro/io/core.py , accessed 2026-12-23 [confidence: high]
- Iceberg: `VERSION AS OF <snapshot-id|branch|tag>` and `TIMESTAMP AS OF` — https://iceberg.apache.org/docs/latest/spark-queries/ , accessed 2026-12-23 [confidence: high]
- lakeFS: commit ID is a digest of the commit; a ref is a branch, tag, commit ID or expression like `main~2`; `lakefs://<REPO>/<REF>/<KEY>` — https://docs.lakefs.io/concepts/internals/ , accessed 2026-12-23 [confidence: high]
- lakeFS server is 1.89.1 (2026-12-23) under BSL 1.1 — https://github.com/treeverse/lakeFS , accessed 2026-12-23 [confidence: high]
- Nessie: `USE REFERENCE ref AT <timestamp|commit hash> IN nessie` over branches and tags — https://github.com/projectnessie/nessie/blob/main/site/docs/guides/sql.md , accessed 2026-12-23 [confidence: high]
- DuckLake: `AT (VERSION => 3)` or `AT (TIMESTAMP => ...)` — https://ducklake.select/docs/stable/duckdb/usage/time_travel , accessed 2026-12-23 [confidence: high]

## Contradictions between sources

- lz4 size: Crunchy found lz4 smaller on its test values; a user report found lz4 JSONB 20–25% larger than pglz on PG 15 — https://www.mail-archive.com/pgsql-general@lists.postgresql.org/msg38816.html (2023-12-29).
- JSONB size penalty varies by test (about 1.25x to 6.5x in search results); only the 2.7x dev.to test was opened.
- pg_mooncake: Neon deprecation versus an actively released repository.
- Kedro's `generate_timestamp` comment says microseconds are dropped; it keeps milliseconds.

## Open questions

- Which Kedro and PostgreSQL versions the product must support (lead or operator).
- How a JSONB store should treat multiple saves per run (generator nodes) is a design call.
- How hook state set in `before_pipeline_run` behaves in `ParallelRunner` under `fork` was not tested; that hook fires only in the parent.

## Could not verify

- From memory: PG16 SQL/JSON items; grants vanishing on drop.
- Inference: materialized-view `DROP`/`RENAME` lock level; no matview RLS (absence from syntax).
- No JSONB-versus-Parquet measurement; no official RLS or ADBC-ingest timings.
- pandas round trip run on 3.0.6, not 3.1.2; no PostgreSQL server was used.
- Nessie `branch@hash` syntax.
