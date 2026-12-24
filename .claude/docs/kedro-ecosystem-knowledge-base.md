# Kedro ecosystem knowledge base (datasets, plugins, orchestrators, agent tooling)

Captured 2026-12-24 from the installed packages and upstream's primary sources (section 0.2 lists each), on the
operator's request for a knowledge base that lets an AI coding agent do Kedro pipeline work with little human help.

Scope: `kedro-datasets`, `kedro-airflow`, `kedro-docker`, `kedro-telemetry`, `kedro-dagster`, `kedro-mcp`,
`kedro-skills`, the starters, and how Kedro meets orchestrators, DuckDB, Ibis, MLflow and OpenLineage. Three sibling
files beside this one cover the rest:

- The Kedro framework itself (config, catalog, runners, sessions, hooks): `kedro-knowledge-base.md`.
- Kedro-Viz: `kedro-viz-knowledge-base.md`.
- Vizro: `vizro-knowledge-base.md`.

This is a dated snapshot. It is not revised in place: a later release gets a dated addendum (section 11).
Agents: read section 1 first. For an error message, go to section 8. For a task, go to section 9.

## 0. Versions, coverage and marks

### 0.1 Versions

"Installed" means the `pyforge-atlas` and `pyforge-foundry-full` environments, on Python 3.14.10. No other environment
present in the checkout carries any Kedro package.

| Package | Installed | Newest upstream (release date) | conda-forge | Notes |
|---|---|---|---|---|
| `kedro` | 1.6.0 | 1.9.0 (2026-12-07) | 1.9.0 | The lock holds both 1.6.0 and 1.9.0, in different environments |
| `kedro-datasets` | 9.6.0 | 10.0.0 (2026-11-03) | 9.6.0 | One major behind upstream; section 2.10 lists the differences |
| `kedro-dagster` | 0.8.1 | 0.8.1 (2026-10-02) | 0.8.1 | Two bugs fixed on `main`, unreleased (section 3.8) |
| `kedro-skills` | 0.3.0 | 0.3.0 (2026-11-12) | 0.3.0 | Seven skills, not one |
| `kedro-telemetry` | 0.8.0 | 0.9.0 (2026-09-03) | 0.9.0 | |
| `kedro-mcp` | not installed | 0.1.2 (2025-11-06) | 0.1.2 | In the lock for the `local-recipes` environment, which is not present here |
| `kedro-airflow` | not installed | 0.11.0 (2026-07-15) | 0.11.0 | Not in the lock |
| `kedro-docker` | not installed | 0.7.0 (2026-11-06) | 0.7.0 | Not in the lock |
| `kedro-mlflow` | not installed | 3.0.0 (2026-12-18) | 1.0.2 | Not in the lock; conda-forge is two majors behind |
| `mlflow` | not installed | not checked | not checked | Not in the lock |
| `dagster`, `dagster-dg-cli`, `dagster-webserver` | 1.13.28 | not checked | not checked | |
| `ibis-framework` | 12.0.0 | 12.0.0 (2026-02-07) | 12.0.0 | Does not support DuckDB 2 (section 6.1) |
| `duckdb` | 2.0.1 | 2.0.1 (2026-11-20) | not checked | `platform-dev` and `python-agent-platform` carry 1.5.6 instead |
| `openlineage-python` | 1.55.0 | 1.56.0 (2026-12-10) | not checked | |

Sources: `<env>/site-packages/*.dist-info/METADATA`, `pixi.lock`, `gh release list`, PyPI's JSON API and
conda-forge's channel API, all read 2026-12-24.

### 0.2 What was read

| Source | What | Extent |
|---|---|---|
| `kedro_dagster/` 0.8.1 | `translator`, `kedro`, `catalog`, `nodes`, `pipelines`, `dagster`, `factory`, `utils`, `datasets/`, `cli/`, `config/models`, `templates/` | Whole; `logging.py` names only |
| `kedro_skills/` 0.3.0 | Every module, `registry.yaml`, all seven `SKILL.md` | Whole |
| `kedro_telemetry/` 0.8.0 | `plugin.py`, `masking.py` | Whole |
| `kedro_datasets/` 9.6.0 | `partitions/`, `ibis/`, `pandas/sql_dataset`, `pandas/parquet_dataset`, `pandas/deltatable_dataset`, `api/`, `spark/spark_dataset_v2`, `huggingface/_base`, `_utils/connection_mixin`, `_utils/security` | Whole or nearly whole |
| `kedro_datasets/` 9.6.0 | Every other module | Constructor signatures, defaults and raise sites by a script; `load`/`save` bodies read for about ten more |
| `kedro_datasets_experimental/` 9.6.0 | `vectorstore_base/` whole; every class signature and raise site by a script; class docstrings of ten | Part |
| `<env>/site-packages/kedro/` 1.6.0 | `io/core.py` type resolution and versioning, `framework/cli/starters.py`, `ipython/__init__.py`, `runner/task.py` | Part |
| `<env>/site-packages/ibis/backends/duckdb/` 12.0.0 | Read, write, create, attach and Arrow paths | Part |
| `kedro-org/kedro-plugins` | `RELEASE.md` of the four plugins on `main`; `kedro-airflow` 0.11.0 and `kedro-docker` 0.7.0 plugin code, templates and READMEs; `kedro-datasets` 10.0.0 `CONTRIBUTING.md`, schema generator and JSON schema (part); `main`'s agent docs | As stated |
| `kedro-org/kedro-mcp` `main` (5ae5b45, version 0.1.2) | README, server, three prompt files, `pyproject.toml` | Whole (it is 11 files) |
| `kedro-org/kedro-skills` | v0.3.0 tree; `RELEASE.md` on `main` | Part |
| `stateful-y/kedro-dagster` | v0.8.1 docs: architecture, concepts, data flow, hooks, how-to pages, CLI, configuration, security, migration; changelog; difference `v0.8.1...main` | Nearly whole |
| `kedro-org/kedro` 1.9.0 docs | Deployment index, distributed, node grouping, Dagster, Kubeflow, SageMaker, Azure, Vertex AI pages whole; Airflow, Argo, Prefect, Step Functions, Batch, EMR, Databricks, Dask in part; MCP and skills pages; partitioned datasets (2 pages); custom dataset; starters; tools | As stated |
| `kedro-org/kedro-starters` 1.9.0 | File tree, READMEs, two `pyproject.toml` | Part |
| `Galileo-Galilei/kedro-mlflow` 3.0.0 | README, release body, `mlflow.yml` template, dataset exports | Part |
| `ibis-project/ibis` | Issues and pull requests on DuckDB 2 and DuckLake | Part |
| docs.kedro.org, duckdb.org, ducklake.select, kedro.org | `llms.txt` files, "for LLMs" pages, concurrency page, DuckLake introduction, "What's new" | Part |
| This repository | `src/shared/packages/pyforge-atlas/` catalog, `dagster.yml`, `orchestration/definitions.py`, `duckdb_writer.py`, `admission.py` (part), skill files, `pixi.toml` tasks | Part |

Not read: `kedro_datasets_experimental/tests`, `kedro_datasets_benchmarks` beyond its header, Dagster's own source, the
documentation of `kedro-kubeflow`, `kedro-sagemaker`, `kedro-azureml`, `kedro-vertexai` and `kedro-databricks`, and the
source of `mlflow` and `openlineage`.

Nothing was installed. No pipeline, server, test or detector ran. What ran: `--help` screens, `python -c` one-liners
that read versions and signatures, that resolved dataset type strings, and that built dataset and config objects
without loading or saving.

### 0.3 Marks

- No mark: read in the installed source, or in the source cited beside it.
- **[obs]**: observed on 2026-12-24 by one of the read-only commands above.
- **[inferred]**: follows from reading the code, but nobody ran it for this file.
- **[docs differ]**: upstream's documentation says something else; the code is what is stated here.
- **[main]**: on upstream's `main` branch, in no release yet.
- "not stated": upstream is silent. "unverified": not checked here.

Citations: `<package>/<module path>:<symbol>` is installed source under `<env>/site-packages/`. An upstream path is
given with its tag. `src/shared/…` is this repository.

## 1. Operating card for agents

### 1.1 Which tool for which job

| Job | Reach for | Not for that |
|---|---|---|
| Read or write a file, table or API in a pipeline | A `kedro-datasets` type in `conf/<env>/catalog.yml` | I/O inside a node |
| Many files of one kind in a folder | `partitions.PartitionedDataset` | A loop over paths in a node |
| Only the files that arrived since the last run | `partitions.IncrementalDataset` plus `confirms=` on a node, run by a Kedro runner | The same under `kedro-dagster` (section 3.6: `confirms` is ignored) |
| Query with DuckDB, keep data in the engine | `ibis.TableDataset`, `ibis.FileDataset` | `pandas.SQLTableDataset` for large tables |
| Know what a project contains, without running it | `kedro.inspection.get_project_snapshot()` (framework file) | `kedro-mcp`: it cannot see a project |
| Kedro conventions in the agent's context | `kedro-skills` | |
| Convert a notebook, or migrate 0.19 to 1.x, step by step | `kedro-mcp` guidance text | Anything that should happen without approval stops |
| Schedule, retry and observe on Dagster | `kedro-dagster` | |
| An Airflow DAG file | `kedro-airflow` | Airflow 2 (needs Airflow 3) |
| A container image | `kedro-docker` | A host without a Docker daemon: every subcommand needs one |
| Experiment tracking, model registry | `kedro-mlflow` | `tracking.*` datasets: removed |
| Dataset lineage events | Your own hook on `openlineage-python` | `kedro-openlineage`: archived, never on PyPI |

### 1.2 Add a dataset of type X

1. Find which versions are in play. Use the project's interpreter, not whatever `python` is on the path:
   `python -c "import kedro, kedro_datasets as d, sys; print(kedro.__version__, d.__version__, sys.executable)"`.
2. Pick the type from section 2.4. If it is experimental, the type string must start with
   `kedro_datasets_experimental.`.
3. Prove that the type resolves, with the **full** path. The short form hides a missing library (section 2.1):

   ```bash
   python -c "from kedro.io.core import parse_dataset_definition as p; \
   print(p({'type': 'kedro_datasets.pandas.DeltaTableDataset'})[0])"
   ```

4. Resolving does not prove that the engine library is present. `pandas.ExcelDataset`, `pandas.HDFDataset` and
   `pandas.XMLDataset` resolve without `openpyxl`, `tables` or `lxml` [obs]. Check the extra in section 2.4 and add the
   library to the project's dependencies.
5. Write the entry. Library options go under `load_args` and `save_args`; filesystem options under `fs_args`; secrets
   only as `credentials: <key>`.
6. Prove that the catalog builds and that the names resolve: `kedro catalog describe-datasets` and
   `kedro catalog resolve-patterns` (framework file).
7. Load it once in a scratch script or `kedro ipython` before any node depends on it.

### 1.3 Read and write with DuckDB or Ibis

1. **Check the version pair first.** Ibis 12.0.0 with DuckDB 2.x is broken in the paths that `append`, `upsert`,
   `ignore` and `exists()` use (section 6.1). The installed pair is exactly that. Use `mode: overwrite`, or pin
   `duckdb <2`, until an Ibis release supports DuckDB 2.
2. Give every Ibis entry of one pipeline the **same** `connection:` mapping. Datasets share a connection only when the
   mappings are equal, and an expression can only be saved through the backend that produced it.
3. Set `materialized: table`. The default is `view`, which stores the query and not the rows.

```yaml
_duck: &duck {backend: duckdb, database: data/03_primary/warehouse.duckdb}

orders_raw:
  type: ibis.FileDataset
  filepath: data/01_raw/orders.parquet
  file_format: parquet
  table_name: orders_raw
  connection: *duck

orders_daily:
  type: ibis.TableDataset
  table_name: orders_daily
  connection: *duck
  save_args: {materialized: table, mode: overwrite}
```

4. One process may hold the database file for writing (section 6.4). Do not use `ParallelRunner`, and do not point two
   scheduled jobs at one file.

### 1.4 Deploy this pipeline to an orchestrator

1. Name every node. Unnamed nodes become hashes on every platform.
2. Decide the grouping: one task per node, or one per pipeline-level namespace (section 3.1).
3. Give every dataset that crosses a task boundary a catalog entry on storage that all tasks can reach.
4. On Kedro 1.8 or newer, run `validate_deployment_grouping` against the environment you deploy with. On the installed
   1.6.0 it does not exist; compare each group's inputs with the catalog by hand.
5. Dagster: section 3.2. Airflow: section 3.9. Container: section 3.10. Others: section 3.11.

### 1.5 Ask the Kedro MCP server

It is a text server. It returns three Markdown guides and three prompts that tell you to fetch them. It does not inspect
a project, run a pipeline or validate a catalog. An agent that already has this file and `kedro-skills` gains little
from it. Details: section 4.1.

### 1.6 Install and use the Kedro agent skills

```bash
kedro skills list
kedro skills install kedro-catalog-config --ide claude    # always pass --ide: without it the command prompts
kedro skills install --all --ide claude,cursor            # --all never prompts
git status --short                                        # read what was written; a refusal still exits 0
```

Section 4.2 has every skill, every file written and the traps.

### 1.7 Do

- Read exit codes with suspicion: `kedro skills install`, `kedro skills update`, `kedro dagster init` and every
  `kedro dagster <dg command>` can fail or refuse and still exit 0 (sections 3.3 and 4.2). Check the files or the output.
- Set `KEDRO_DISABLE_TELEMETRY=1` in automation. Without it, a command inside a project may **write to
  `pyproject.toml`** (section 3.12).
- Set `load_args: {timeout: [5, 60]}` on every `api.APIDataset` that uses `GET`. No default applies to `GET`.
- Pin `kedro-datasets` by major version. Every recent major changed behaviour that a catalog depends on.

### 1.8 Do not

- Do not write `CSVDataSet`, `kedro.extras.datasets.*`, `tracking.MetricsDataset`, `matplotlib.MatplotlibWriter`,
  `langfuse.LangfusePromptDataset` or `ibis.SQLDataset`. None exists in the installed version.
- Do not install `kedro-datasets-experimental`. No such package exists on PyPI, although one upstream skill names it.
- Do not put `metadata:` on `pandas.DeltaTableDataset` or on the four LangChain model datasets: the constructors do not
  take it.
- Do not put `version:` in YAML. Write `versioned: true`.
- Do not name a dataset with a hyphen, a double underscore or an `@` transcoding suffix in a project that goes to
  Dagster (section 3.7).
- Do not trust an unpickled file. `pickle.PickleDataset` and any `file_format: pickle` run code on load.

### 1.9 Stop and ask a person when

- a step needs a real credential, a paid API call, a cloud deployment or a published image;
- a checkpoint must be moved or forced (`force_checkpoint`), because that decides what is processed twice or never;
- a change would switch `overwrite: true` on for a `PartitionedDataset`: the save deletes the folder first;
- a major upgrade of `kedro-datasets` changes what a node receives (section 2.10);
- the DuckDB pin has to move for the whole environment.

## 2. kedro-datasets in depth

### 2.1 How a catalog `type:` string resolves

`kedro/io/core.py:parse_dataset_definition` (the same code in 1.6.0 and 1.9.0):

1. `_DEFAULT_PACKAGES = ["kedro.io.", "kedro_datasets.", ""]`. Each prefix is put before the string in that order, and
   the first class that loads wins. So `MemoryDataset`, `pandas.CSVDataset`, `kedro_datasets.pandas.CSVDataset` and
   `my_package.datasets.MyDataset` all work.
2. `kedro_datasets_experimental.` is **not** in the list. An experimental type needs its full path.
3. A string that starts or ends with a dot is refused. A class that does not extend `AbstractDataset` is refused.
4. `versioned: true` becomes a constructor argument `version=Version(load, save)`. A dataset whose constructor has no
   `version` parameter then fails. A literal `version:` key is removed with a warning.
5. Every other key goes to the constructor unchanged.

**The error you see is the error of the last prefix tried**, which is the bare string. That makes a missing library look
like a typo. Observed in the installed environment, which has no `deltalake`, `pyspark` or `pandas-gbq`:

| `type:` | Message | True cause |
|---|---|---|
| `pandas.DeltaTableDataset` | `Dataset 'DeltaTableDataset' not found in 'pandas'. Make sure the dataset name is correct.` | `deltalake` is missing. The message is about the real `pandas` library |
| `kedro_datasets.pandas.DeltaTableDataset` | `No module named 'deltalake'. Please install the missing dependencies for kedro_datasets.pandas.DeltaTableDataset` | The same, now visible |
| `spark.SparkDatasetV2` | `No module named 'spark'. …` | `pyspark` is missing |
| `kedro_datasets.spark.SparkDatasetV2` | `Dataset 'SparkDatasetV2' not found in 'kedro_datasets.spark'. …` | Still `pyspark`. This class is missing from the package's `__all__`, so even the full path misleads |
| `netcdf.NetCDFDataset` | `No module named 'netcdf'. …` | Experimental type without its prefix |
| `pandas.CSVDataSet` | `Dataset 'CSVDataSet' not found in 'pandas'. …`, after a `UserWarning` about the lowercase `s` | Old spelling |
| `CSVDataset` | `Empty module name. Invalid dataset path: 'CSVDataset'. …` | No group |

All of them end with a hint to install `kedro-datasets[<dataset-group>]`. Upstream's cheat sheets give
`Class '<type>' not found, is this a typo?` as the usual text. That text is only a fallback when no other message exists,
and none of the cases above produced it [docs differ].

**A type that resolves can still lack its engine library.** The class module imports only what it needs at import time.
`pandas.ExcelDataset` resolved here without `openpyxl`, `pandas.HDFDataset` without `tables`, `pandas.XMLDataset`
without `lxml` [obs]. Those fail on the first load or save.

### 2.2 The extras model

- One extra per dataset: `<group>-<class in lowercase>`, for example `kedro-datasets[pandas-parquetdataset]`. The bare
  group name installs the whole group (`kedro_datasets-9.6.0.dist-info/METADATA`).
- Experimental datasets live in the **same distribution**. Their extras mostly follow the same pattern, with exceptions:
  `chromadb-dataset`, `weaviate-dataset`, `faiss-dataset`, `prophet-dataset`, `pytorch-dataset`,
  `darts-torch-model-dataset`, `feast`, `mlrun`. `experimental` installs the lot.
- **conda has no extras.** The conda-forge package `kedro-datasets` depends only on `kedro`, `lazy_loader` and Python,
  and declares no constraints. You add each engine library yourself, and **nothing enforces upstream's version caps**.
  Example: upstream's extra caps `plotly <6.0`; the installed environment holds `plotly` 7.1.0. Whether the plotly
  datasets work with it is unverified.
- Spark is special. `spark-<dataset>` extras do not install PySpark. `spark-local` does. `spark` is `spark-local` plus
  `spark-s3`; `spark-cloud` adds the three cloud filesystems. The import error text also names a `spark-connect` extra
  (`kedro_datasets/_utils/spark_utils.py:get_spark`), which the package metadata does not define.
- `pandas-sqlquerydataset` pulls `pyodbc`; `pandas-sqltabledataset` does not. Neither installs a PostgreSQL driver.
- Python 3.14: `tensorflow` is excluded by marker, and `geopandas` loses `fiona`. The 9.4.0 release notes name
  `tensorflow.TensorFlowModelDataset` and `geopandas.GenericDataset` as the two types not compatible with 3.14.

What resolves in the installed environment [obs]: `api`, `email`, `ibis` (both), `json`, `networkx` (all three),
`pandas` except Delta and BigQuery, `partitions` (both), `pickle`, `plotly` (all three), `text`, `yaml`. Everything else
in section 2.4 needs a library that is not there. So does every experimental type except `langfuse.TraceDataset` and
`safetensors.SafetensorsDataset`, which import theirs only when used.

### 2.3 Arguments that most file datasets share

"Common set" in the tables below means: `filepath`, `load_args`, `save_args`, `version`, `credentials`, `fs_args`,
`metadata`, all keyword-only.

| Argument | Behaviour in the installed code |
|---|---|
| `filepath` | A protocol prefix picks the `fsspec` filesystem. No prefix means local, and parent folders are created (`auto_mkdir`) |
| `load_args`, `save_args` | Passed to the library's read and write calls, on top of the class's `DEFAULT_LOAD_ARGS` and `DEFAULT_SAVE_ARGS` |
| `credentials` | In YAML, a key of `credentials.yml`. File datasets merge the mapping into the filesystem constructor |
| `fs_args` | Filesystem constructor arguments. Two nested keys go to `open()` instead: `open_args_load` and `open_args_save` |
| `version` | Never write it in YAML. `versioned: true` sets it. Not possible on `http(s)` paths |
| `metadata` | Ignored by Kedro. Kedro-Viz and `kedro-dagster` read it (section 5.4) |

`storage_options` inside `load_args` or `save_args` is dropped with a warning; use `fs_args` or `credentials`
(`kedro_datasets/pandas/csv_dataset.py:CSVDataset`).

Versioned layout: `<filepath>/<version>/<filename>`. Load picks the newest version. A save to a version that exists
fails. Turning versioning on for a path where a plain file already lies fails too (section 8.2).

`_SINGLE_PROCESS = True` marks types that `ParallelRunner` refuses: `spark.SparkDataset`, `spark.SparkDatasetV2`,
`spark.DeltaTableDataset`, `databricks.ManagedTableDataset`, `databricks.ExternalTableDataset` (by inheritance) and
`snowflake.SnowparkTableDataset`.

### 2.4 Every dataset in the installed version (9.6.0)

"V" says whether `versioned: true` works. "Pv" says whether the class has `preview()`, which Kedro-Viz and
`kedro-dagster` call. Signatures come from a script that read each constructor.

#### pandas

| Type | Constructor beyond the common set | V | Pv | Extra | Limits and traps |
|---|---|---|---|---|---|
| `pandas.CSVDataset` | | yes | rows | `pandas-csvdataset` | Saves with `index: false` by default |
| `pandas.ParquetDataset` | | yes | rows | `pandas-parquetdataset` | Loads a folder, but refuses to save to one. Refuses `save_args.partition_cols` |
| `pandas.ExcelDataset` | `engine="openpyxl"` | yes | rows | `pandas-exceldataset` | Several sheets as a dict. `save_args.writer` goes to `ExcelWriter`. Append mode excludes versioning. `preview()` fails on several sheets **[main]** fixes it |
| `pandas.JSONDataset` | | yes | rows | `pandas-jsondataset` | |
| `pandas.FeatherDataset` | | yes | no | `pandas-featherdataset` | |
| `pandas.HDFDataset` | `key` (required) | yes | no | `pandas-hdfdataset` | Needs `tables` |
| `pandas.XMLDataset` | | yes | no | `pandas-xmldataset` | Needs `lxml` |
| `pandas.GenericDataset` | `file_format` (required) | yes | no | `pandas-genericdataset` | Calls `pandas.read_<format>` and `to_<format>`. Opens for writing in **text** mode: binary formats need `fs_args: {open_args_save: {mode: wb}}` |
| `pandas.DeltaTableDataset` | `filepath` or `catalog_type` + `catalog_name` + `database` + `table`; `load_args`, `save_args`, `credentials`, `fs_args`. **No `metadata`, no `version`** | no | no | `pandas-deltatabledataset` | Opens the table in the constructor. `save_args.mode` is `overwrite` (default) or `append`. Time travel is `load_args: {version: 7}`. `load()` of a table that does not exist returns `None` |
| `pandas.SQLTableDataset` | `table_name`, `credentials`, `load_args`, `save_args`, `metadata` | no | rows | `pandas-sqltabledataset` | Section 2.7 |
| `pandas.SQLQueryDataset` | `sql` or `filepath`, `credentials`, `load_args`, `fs_args`, `execution_options`, `metadata`, `encoding` | no | no | `pandas-sqlquerydataset` | Load only |
| `pandas.GBQTableDataset` | `dataset`, `table_name`, `project`, `credentials`, `load_args`, `save_args`, `metadata` | no | no | `pandas-gbqtabledataset` | `location` must match in both argument sets |
| `pandas.GBQQueryDataset` | `sql` or `filepath`, `project`, `credentials`, `load_args`, `fs_args`, `metadata` | no | no | `pandas-gbqquerydataset` | Load only |

#### polars, Ibis, Dask

| Type | Constructor beyond the common set | V | Pv | Extra | Limits and traps |
|---|---|---|---|---|---|
| `polars.CSVDataset` | | yes | rows | `polars-csvdataset` | Passes `rechunk: true` by default; 10.0.0 lists a Polars 2 fix for that argument |
| `polars.EagerPolarsDataset` | `file_format` (required) | yes | rows | `polars-eagerpolarsdataset` | Buffers the whole file in memory on save. `file_format: delta` does not work until **[main]**. Excel through `fastexcel` fixed in 10.0.0 |
| `polars.LazyPolarsDataset` | `file_format` (required; `csv` or `parquet` only) | yes | no | `polars-lazypolarsdataset` | Load returns a `LazyFrame`; save collects it. Remote paths go through PyArrow |
| `ibis.TableDataset` | `table_name`, `database`, `connection`, `credentials`, `load_args`, `save_args`, `metadata` | no | no | `ibis-<backend>` | Section 6 |
| `ibis.FileDataset` | `filepath`, `file_format="parquet"`, `table_name`, `connection`, `credentials`, `load_args`, `save_args`, `fs_args`, `version`, `metadata` | yes | no | `ibis-<backend>` | Section 6. `credentials` go to the **connection**, not to the filesystem |
| `dask.CSVDataset`, `dask.ParquetDataset` | common set without `version` | no | no | `dask-csvdataset`, `dask-parquetdataset` | Upstream leaves the Dask code out of its coverage gate because Dask does not support pandas 3 yet (`pyproject.toml` at 10.0.0) |

#### Spark, Databricks, Snowflake

| Type | Constructor | V | Extra | Limits and traps |
|---|---|---|---|---|
| `spark.SparkDataset` | common set without `fs_args`, plus `file_format="parquet"` | yes | `spark-sparkdataset` | For `delta`, only the simple write modes. The module imports `hdfs` and `s3fs` at load, so it fails without them even for local files; `SparkDatasetV2` does not |
| `spark.SparkDatasetV2` | the same | yes | `spark-sparkdataset` | Accepts pandas on save and converts it. Uses Databricks Connect only when `DATABRICKS_HOST` **and** `DATABRICKS_TOKEN` are set, always serverless; on failure it falls back to a local session with a debug line only |
| `spark.DeltaTableDataset` | `filepath`, `metadata` | no | `spark-deltatabledataset` | Load only: returns a `DeltaTable` for a merge inside the node |
| `spark.SparkHiveDataset` | `database`, `table`, `write_mode="errorifexists"`, `table_pk`, `save_args`, `metadata` | no | `spark-sparkhivedataset` | `upsert` needs `table_pk` and a checkpoint directory |
| `spark.SparkJDBCDataset` | `table`, `url`, `credentials`, `load_args`, `save_args`, `metadata` | no | `spark-sparkjdbcdataset` | `url` may sit in the credentials since 9.6.0. `query` argument only on **[main]** |
| `spark.SparkStreamingDataset` | `filepath`, `file_format`, `load_args`, `save_args`, `metadata` | no | `spark-sparkstreamingdataset` | |
| `spark.GBQQueryDataset` | `materialization_dataset`, `sql` or `filepath`, `materialization_project`, `load_args`, `fs_args`, `bq_credentials`, `fs_credentials`, `metadata` | no | none in 9.6.0; `spark-gbqquerydataset` in 10.0.0 | Load only |
| `databricks.ManagedTableDataset` | `table`, `catalog`, `database="default"`, `write_mode`, `dataframe_type="spark"`, `primary_key`, `version`, `schema`, `partition_columns`, `owner_group`, `metadata` | Delta versions | `databricks-managedtabledataset` | `write_mode` is `overwrite`, `append`, `upsert`, or unset for read-only |
| `snowflake.SnowparkTableDataset` | `table_name`, `schema`, `database`, `load_args` (unused), `save_args`, `credentials`, `session`, `metadata` | no | `snowflake-snowparktabledataset` | Reuses any active Snowpark session first |

#### Objects, text, configuration, web, mail

| Type | Constructor | V | Pv | Extra | Limits and traps |
|---|---|---|---|---|---|
| `pickle.PickleDataset` | common set plus `backend="pickle"` | yes | no | `pickle-pickledataset` | The backend is an import path with `load` and `dump`. Runs code on load |
| `redis.PickleDataset` | `key`, `backend`, `load_args`, `save_args`, `credentials`, `redis_args`, `metadata` | no | no | `redis-pickledataset` | Server from `REDIS_URL`, else local. Backend needs `loads` and `dumps` |
| `json.JSONDataset` | common set **without `load_args`** | yes | JSON | `json-jsondataset` | Saves with `indent: 2` |
| `yaml.YAMLDataset` | common set **without `load_args`** | yes | JSON | `yaml-yamldataset` | The extra pulls pandas |
| `text.TextDataset` | common set **without `load_args` and `save_args`** | yes | no | `text-textdataset` | |
| `email.EmailMessageDataset` | common set | yes | no | none | |
| `api.APIDataset` | `url`, `method="GET"`, `load_args`, `save_args`, `credentials`, `metadata`, `response_dataset` | no | no | `api-apidataset` | See below |

`api.APIDataset` in detail (`kedro_datasets/api/api_dataset.py:APIDataset`):

- `load_args` are the keyword arguments of `requests.request` and apply to `GET` only. `save_args` apply to `PUT` and
  `POST` only. The defaults (`timeout: 60`, `chunk_size: 100`, `send_individually: false`) apply to saves only.
  **A `GET` has no timeout unless you set `load_args.timeout`.** An unattended run can hang on it.
- `load()` returns a `requests.Response`, not data. `exists()` performs the request.
- `credentials` is a two-item list (login, password). A bearer token goes in `load_args.headers`, which means in the
  catalog; use a resolver or a custom dataset to keep it out.
- A list is sent in chunks. `response_dataset` stores the last response; read it with `get_last_response()`.

#### Plots, images, documents, science, models

| Type | Constructor | V | Pv | Extra | Limits and traps |
|---|---|---|---|---|---|
| `matplotlib.MatplotlibDataset` | `filepath`, `fs_args`, `credentials`, `save_args`, `version`, `overwrite=False`, `metadata` | yes | image | `matplotlib-matplotlibdataset` | Save only. Accepts a figure, a list or a dict. Closes **all** open figures after a save |
| `plotly.JSONDataset` | common set | yes | figure | `plotly-jsondataset` | |
| `plotly.PlotlyDataset` | common set plus `plotly_args` (required) | yes | figure | `plotly-plotlydataset` | Builds the figure from a DataFrame |
| `plotly.HTMLDataset` | common set without `load_args` | yes | no | `plotly-htmldataset` | Save only |
| `holoviews.HoloviewsWriter` | common set without `load_args` | yes | no | `holoviews-holoviewswriter` | Save only |
| `pillow.ImageDataset` | common set without `load_args` | yes | no | `pillow-imagedataset` | |
| `openxml.DocxDataset`, `openxml.PptxDataset` | `filepath`, `version`, `credentials`, `fs_args`, `metadata` | yes | no | `openxml-docxdataset`, `openxml-pptxdataset` | |
| `networkx.JSONDataset`, `.GMLDataset`, `.GraphMLDataset` | common set | yes | no | `networkx-<class>` | |
| `geopandas.GenericDataset` | common set plus `file_format="file"` | yes | no | `geopandas-genericdataset` | Not declared for Python 3.14 |
| `matlab.MatlabDataset` | common set without `load_args` | yes | no | `matlab-matlabdataset` | Loading a `.mat` file can run code |
| `biosequence.BioSequenceDataset` | common set without `version` | no | no | `biosequence-biosequencedataset` | |
| `svmlight.SVMLightDataset` | common set | yes | no | `svmlight-svmlightdataset` | |
| `tensorflow.TensorFlowModelDataset` | common set | yes | no | `tensorflow-tensorflowmodeldataset` | `safe_mode: true` by default since 9.6.0. Not on Python 3.14 |

#### Hugging Face and LangChain

| Type | Constructor | V | Extra | Limits and traps |
|---|---|---|---|---|
| `huggingface.HFDataset` | `dataset_name`, `dataset_kwargs`, `metadata` | no | `huggingface-hfdataset` | Load only, from the Hub |
| `huggingface.HFTransformerPipelineDataset` | `task`, `model_name`, `pipeline_kwargs`, `metadata` | no | `huggingface-hftransformerpipelinedataset` | Load only |
| `huggingface.ArrowDataset`, `.ParquetDataset`, `.CSVDataset`, `.JSONDataset` | `path` (not `filepath`), `version`, `data_files`, `load_args`, `save_args`, `credentials`, `fs_args`, `metadata` | yes | `huggingface-<class>` | Refuse iterable datasets on save. `data_files` keys must equal the split names |
| `langchain.ChatOpenAIDataset`, `.ChatAnthropicDataset`, `.ChatCohereDataset`, `.OpenAIEmbeddingsDataset` | `credentials`, `kwargs`. **No `metadata`** | no | `langchain-<class>` | Load only. Credentials are passed to the model constructor; without them the provider's environment variables apply |

### 2.5 `partitions.PartitionedDataset`

Source: `kedro_datasets/partitions/partitioned_dataset.py:PartitionedDataset`.

| Argument | Default | Meaning |
|---|---|---|
| `path` | required | Folder, local or remote |
| `dataset` | required | A type string, or a mapping with `type:` and its arguments. Built once per file |
| `filepath_arg` | `filepath` | Which argument of the inner dataset receives the file path |
| `filename_suffix` | `""` | Filters on load, and is appended on save |
| `credentials` | none | Go to the filesystem **and** to the inner dataset, unless the inner one sets its own |
| `load_args` | none | Keyword arguments of the filesystem's `find()`, not of the inner dataset |
| `fs_args` | none | Filesystem constructor arguments, passed on to the inner dataset in the same way |
| `overwrite` | `false` | `true` **deletes the whole folder** before a save |
| `save_lazily` | `true` | A callable value is called at write time |
| `metadata` | none | |

What a node receives and returns:

```python
def summarise(parts: dict[str, Callable[[], pd.DataFrame]]) -> dict[str, pd.DataFrame]:
    out = {}
    for partition_id, load in sorted(parts.items()):
        out[f"{partition_id}/summary"] = load().describe()   # call the loader; it is not data
    return out
```

- A partition ID is the path below `path`, without the suffix. An ID may contain folders.
- Loading an empty or missing folder raises `DatasetError: No partitions found in '<path>'`.
- `load()` clears its cache and scans the folder again **on every call** (since 8.0.0). Upstream's concept page still
  says that several nodes always receive the same dictionary [docs differ]. Two nodes of one run can see different files
  if something writes to the folder between them.
- A save writes partition by partition in sorted order. A failure in the middle leaves the earlier ones written.
- A value that is itself a callable object, such as some models, is **called** on save. Set `save_lazily: false`.
- With lazy saving, the partition is computed after the node returned. An error there is a dataset save error, and
  `after_node_run` hooks have already run. Lambdas made in a loop need their loop variable bound as a default argument.
- An ID that would leave the folder (`../x`) raises `DatasetError: Path '<id>' resolves to '<path>' which is outside the
  dataset directory '<base>'.` From 10.0.0 a **leading separator** (`/2020/01`) is refused too; 9.6.0 strips it.
- Versioning. The outer dataset takes no `version`, so `versioned: true` on the entry itself fails. On the **inner**
  dataset, upstream's docs and the docstring promise a `DatasetError`, but the installed code accepts it and lists
  versioned partitions [obs, docs differ]. Treat that combination as undocumented.
- Credentials inside the inner mapping are accepted, with a log warning, and win over the top-level ones [obs]. One
  upstream page says they raise an error; the how-to page beside it describes what the code does.

### 2.6 `partitions.IncrementalDataset`

Source: `kedro_datasets/partitions/incremental_dataset.py:IncrementalDataset`. It extends `PartitionedDataset` with a
checkpoint, and drops `overwrite` and `save_lazily` from the constructor.

How it works:

1. The checkpoint is a small text file, `<path>/CHECKPOINT` by default, written with `kedro_datasets.text.TextDataset`.
   It holds the last confirmed partition ID.
2. `load()` returns only partitions whose ID passes `comparison_func(partition_id, checkpoint)`. The default is
   `operator.gt`, a **string** comparison. IDs must sort in arrival order: use zero-padded or ISO dates. `part-10` sorts
   before `part-9`.
3. No checkpoint, or one that cannot be read, means every partition is new. An unreadable checkpoint is silent: a
   permission error looks like a first run.
4. `confirm()` writes the ID of the last listed partition. Kedro's runner calls it for every name in a node's
   `confirms=` after that node succeeded (`kedro/runner/task.py`). Nothing else calls it.
5. The partition listing is cached until `release()`, so a confirm in the middle of a run does not change what later
   nodes of the same run receive.

Differences from `PartitionedDataset` in 9.6.0 and 10.0.0:

- `load()` returns **the data itself**, loaded eagerly: every new partition is in memory at once.
- An empty result is `{}`, not an error. A node must accept an empty dictionary.

**[main]** changes `load()` to return loaders, as `PartitionedDataset` does. That is a breaking change for every
consumer node. It is in no release yet; 10.0.0 still returns data. A node that must work before and after:

```python
def _data(x):
    return x() if callable(x) else x

rows = [_data(v) for _, v in sorted(new_parts.items())]
```

`checkpoint:` forms:

| YAML | Effect |
|---|---|
| absent | Default file inside `path` |
| `checkpoint: "2026-01-01/data.csv"` | Short for `force_checkpoint`: ignores the file, starts after that ID |
| `checkpoint: ""` | Loads everything, every run |
| `checkpoint: {filepath: <path>/CHECKPOINT_x}` | One checkpoint per consumer |
| `checkpoint: {comparison_func: my_pkg.mod.func}` | A function of two strings that returns a bool |
| `checkpoint: {versioned: true}` | Refused |

- **The checkpoint must lie inside `path`** (since 9.4.0). Upstream's how-to page still shows
  `filepath: gcs://other-bucket/CHECKPOINT` for a read-only source; the installed code raises
  `Checkpoint filepath '…' resolves to '…' which is outside the dataset directory '…'` [obs, docs differ]. For a
  read-only source, copy the partitions first or write a custom dataset.
- Set `filename_suffix` when two entries share a folder. Each entry skips only its own checkpoint file, so without a
  suffix the other's checkpoint is read as data.
- Two nodes that confirm one dataset raise `ConfirmNotUniqueError`. Give each consumer its own entry, with a dataset
  factory such as `"partitions_for_{consumer}"`.
- A pipeline without `confirms=` reprocesses everything on every run, silently.

### 2.7 SQL datasets and connections

Source: `kedro_datasets/pandas/sql_dataset.py`.

- `credentials` needs a `con` key with a SQLAlchemy URL. Every **other** key of the mapping goes to `create_engine`
  (`pool_size`, `connect_args`, and so on). There is no `con` in `load_args` any more, whatever the docstring says: a
  missing `credentials.con` always raises.
- Engines are cached per class in a dictionary keyed by **the URL alone**. Two entries with the same URL but different
  engine arguments share the engine of the one that connected first, silently. A `search_path` set through
  `connect_args` therefore leaks from one entry to the other. Upstream issue 1609 is open; 10.0.0 has the same code.
  Workaround: make the URLs differ.
- `SQLTableDataset` saves with `index: false`. pandas' own `if_exists` default is `fail`, so the second run of a plain
  entry fails. Choose `replace` or `append` on purpose.
- `SQLTableDataset.preview()` ignores `load_args.schema` in 9.6.0; fixed in 10.0.0.
- `SQLQueryDataset` is load only. Exactly one of `sql` and `filepath`. `execution_options: {stream_results: true}` with
  `load_args: {chunksize: 1000}` returns an iterator of frames, not a frame.
- For MSSQL, `load_args.params` must be a list; ISO dates in it are rewritten to the format the driver wants.
- `ibis.TableDataset` accepts any Ibis backend and keeps the work in the database. It is the better choice for joins and
  aggregations. There is no `ibis.SQLDataset`; upstream issue 1192 asks for one.

### 2.8 The experimental package

`kedro_datasets_experimental` ships in the same wheel. Upstream's contribution guide says such datasets are **not**
maintained by the technical steering committee, need docstrings but not full documentation, and need not run in CI. They
may change or go in any release without a deprecation cycle (`CONTRIBUTING.md` at 10.0.0; "for LLMs" page on `main`).

| Type (prefix `kedro_datasets_experimental.`) | Constructor | Behaviour |
|---|---|---|
| `langchain.PromptDataset` | `filepath`, `template="PromptTemplate"`, `dataset`, `credentials`, `fs_args`, `metadata`, `**kwargs` | Text, JSON or YAML file to a prompt template. Load only |
| `langfuse.PromptDataset` | `filepath`, `prompt_name`, `credentials`, `prompt_type="text"`, `sync_policy="local"`, `mode="sdk"`, `load_args`, `save_args` | Keeps a local file and Langfuse in step. `sync_policy`: `local`, `remote`, `strict` |
| `langfuse.TraceDataset` | `credentials`, `mode="sdk"`, `**trace_kwargs` | A tracing client. Modes `sdk`, `openai`, `langchain`, `autogen`. Load only |
| `langfuse.EvaluationDataset` | `dataset_name`, `credentials`, `filepath`, `sync_policy="local"`, `metadata`, `version` | Upserts evaluation items. An item without `id` is created again on **every load** |
| `opik.PromptDataset`, `opik.TraceDataset`, `opik.EvaluationDataset` | Same shape as the Langfuse ones | |
| `chromadb.ChromaDBDataset` | `collection_name`, `client_type="ephemeral"`, `client_settings`, `create_collection_if_missing=True`, `metadata` | Vector store handle. The default client is in memory and loses its data |
| `weaviate.WeaviateVectorStoreDataset` | `collection_name`, `connection_type="local"`, `url`, `connection_params`, `credentials`, `create_collection_if_missing=True`, `delete_batch_size`, `metadata` | Vector store handle; must be closed |
| `faiss.FAISSVectorStoreDataset` | `dimension`, `index_path`, `index_factory="Flat"`, `metric="l2"`, `metadata` | Vector store handle; saves only when you call `handle.save()` |
| `polars.PolarsDatabaseDataset` | `sql` or `filepath` or `table_name`, `credentials`, `load_args`, `save_args`, `fs_args`, `metadata` | SQL through Polars |
| `databricks.ExternalTableDataset` | As the managed one, plus `location` and `format` | |
| `feast.FeastDataset` | `repo`, `credentials`, `load_args`, `save_args`, `metadata` | Application default credentials only |
| `optuna.StudyDataset` | `backend`, `database`, `study_name`, `load_args`, `version`, `credentials`, `metadata` | |
| `mlrun.MLRunModel`, `.MLRunDataframeDataset`, `.MLRunResult`, `.MLRunAbstractDataset` | `key` and format options | |
| `pytorch.PyTorchDataset` | common set | `weights_only: true` by default |
| `safetensors.SafetensorsDataset` | `filepath`, `backend="numpy"`, `version`, … | |
| `netcdf.NetCDFDataset`, `rioxarray.GeoTIFFDataset`, `video.VideoDataset`, `pypdf.PDFDataset`, `prophet.ProphetModelDataset`, `darts.DartsTorchModelDataset` | File formats | `NetCDFDataset` gains versioning in 10.0.0 |

Vector stores share one contract (`kedro_datasets_experimental/vectorstore_base/vector_store_handle.py`): `load()`
returns a handle with `add`, `search`, `delete`, `describe`, `raw_client`, `close`. The dataset's `save()` always
raises, and `exists()` is always false. Use the handle as a context manager inside one node, and do not pass it to
another.

**Copying an example from a 9.6.0 docstring can fail.** The YAML examples of the FAISS, Weaviate and Polars database
classes use the short type (`faiss.FAISSVectorStoreDataset`), which does not resolve. 10.0.0 corrected them.

### 2.9 Writing or contributing a dataset

For your own project, extend `kedro.io.AbstractDataset` or `AbstractVersionedDataset`, implement public `load`, `save`
and `_describe`, plus `_exists` if anything should ask. The framework file has the class contract. Rules that follow
from the code above:

- Accept `metadata` and store it as `self.metadata`, or Kedro-Viz layers and Dagster descriptions cannot be set.
- Make `_describe()` free of secrets: `kedro-dagster` turns every key of it into IO manager configuration that its UI
  shows (section 3.4).
- Never return `None` from a node for a dataset: `Saving 'None' to a 'Dataset' is not allowed`.

To contribute upstream (`kedro-datasets/CONTRIBUTING.md` at 10.0.0): put the class in `kedro_datasets_experimental`
first; sign off every commit; title the pull request in Conventional Commits form with scope `(datasets)`; add a page,
an index row and a navigation entry; run `python -m kedro_datasets._generate_catalog_schema`. A **core** dataset also
needs full documentation, working doctests, 100% test coverage, CI, all supported Python versions and three operating
systems, and a committee that will maintain it. Promotion and demotion each need half of the committee.

### 2.10 What changes when `kedro-datasets` moves

| Release | Breaks or changes |
|---|---|
| 7.0.0 (2025-04-25) | `tracking.MetricsDataset` and `tracking.JSONDataset` removed. `MatplotlibWriter` renamed |
| 8.0.0 (2025-07-14) | Needs Kedro 1.x. `PartitionedDataset.load()` always rescans |
| 9.0.0 (2025-11-17) | `MatplotlibWriter` removed. LangChain model datasets became core, so the short type works. `ibis.TableDataset` gains `mode`; `overwrite` deprecated |
| 9.3.0 (2026-04-02) | pandas 3 supported. `ibis.TableDataset` gains `upsert` |
| 9.4.0 (2026-05-26) | Python 3.14. Langfuse, Opik and LangChain prompt classes and extras lose their prefix (`LangfusePromptDataset` is now `langfuse.PromptDataset`). `IncrementalDataset` checkpoint must stay inside the folder |
| 9.5.0 (2026-06-30) | `ibis.FileDataset` works with remote paths and gets `fs_args`. PyTorch loads weights only |
| **9.6.0** (2026-08-03, installed) | `pyspark` at least 3.3. TensorFlow `safe_mode`. Chroma dataset rewritten as a handle, extra renamed to `chromadb-dataset`. New Weaviate, FAISS and Feast types |
| 10.0.0 (2026-11-03) | **Breaking:** partition IDs with a leading separator are refused. New: Hive table location, NetCDF versioning, `spark-gbqquerydataset` extra, generated catalog JSON schema. Fixes: schema-aware SQL preview, Polars 2 CSV, Excel through `fastexcel`, absolute plot names refused |
| **[main]** | **Breaking:** `IncrementalDataset.load()` returns loaders. Python 3.10 dropped, 3.15 added (without DuckDB for Ibis). `query` for `SparkJDBCDataset`. Eager Polars Delta fixed. `llms.txt` and the "for LLMs" page |

Before you raise the pin: search the project for partition IDs that start with `/`, for consumers of
`IncrementalDataset`, and for `file_format: delta` on Polars. 10.0.0 was not on conda-forge on the capture date.

## 3. Orchestrators

### 3.1 What any "one node per task" translation needs from a project

Upstream's distributed deployment guide and `docs/deploy/nodes_grouping.md` (tag 1.9.0) give these rules. The plugins'
code confirms them.

1. **Every dataset that crosses a task boundary is persisted**, on storage that every task can reach. A dataset without
   a catalog entry is a `MemoryDataset`, and it does not survive the task. Local disk counts only if the tasks share it.
   (`kedro-dagster` softens this: unregistered data goes through Dagster's own IO manager, section 3.4.)
2. **Every node has a `name=`** made of letters, digits and underscores.
3. **Grouping is a decision.** One task per node costs one start-up per node. A group per pipeline-level namespace is
   what upstream recommends for Step Functions and Batch. Use a namespace on the `Pipeline`, with explicit `inputs` and
   `outputs` and `prefix_datasets_with_namespace=False`. A namespace on a single node is for display and does not
   guarantee a runnable group.
4. **A group must not be interrupted.** A node outside a namespace that sits between two nodes inside it makes the
   groups depend on each other in a loop.
5. **The project code, the configuration and the credentials reach every task**, in the same version. The wheel from
   `kedro package` holds no configuration.
6. **`conf/local` does not travel.** Deploy with an explicit `--env`.

Check before you deploy (Kedro 1.8 or newer; absent from the installed 1.6.0):

```python
from kedro.inspection import validate_deployment_grouping   # ImportError below 1.8.0
result = validate_deployment_grouping(pipelines["__default__"], catalog, group_by=None)  # None: one task per node
result.raise_if_failed()                                     # raises DeploymentGroupingError on errors
```

| Code | Severity | Meaning |
|---|---|---|
| `ephemeral_boundary` | error | A dataset passed between groups lives only in memory |
| `group_cycle` | error | Groups depend on each other in a loop |
| `invalid_grouping` | error | A grouping you passed leaves out, repeats or misnames a node |
| `local_boundary` | warning | The dataset is on local disk |
| `single_node_groups` | info | Nothing to change |

It checks only datasets that cross groups: pipeline inputs and final outputs on local paths go unreported.

### 3.2 kedro-dagster: the shortest correct setup

`kedro-dagster` is maintained by stateful-y, not by the Kedro organisation. Kedro's own documentation points to it.

1. `pip install kedro-dagster` or the conda package. It pulls `dagster`, `dagster-webserver` and `dagster-dg-cli`.
2. `kedro dagster init --env base`. It writes three files: `conf/<env>/dagster.yml`, `src/<package>/definitions.py` and
   `dg.toml`.
3. **Edit `definitions.py`.** The template hard-codes `KedroProjectTranslator(env="local")`. `kedro dagster dev -e
   production` only sets `KEDRO_ENV` for the child process, and an explicit `env` wins over `KEDRO_ENV`
   (`kedro/framework/session/session.py:KedroSession.create`). So `--env` has **no effect** on a scaffolded project
   [inferred, docs differ]. Upstream's example project and this repository both write:

   ```python
   translator = KedroProjectTranslator(env=os.getenv("KEDRO_ENV", "local"))
   ```

4. **Edit `dagster.yml`.** The scaffold ships a daily schedule at midnight and a rotating log file. Remove what you do
   not want.
5. `kedro dagster check defs` loads and validates the definitions without running anything. Read its text: the exit
   code is lost (section 3.3). Or run `dg check defs` directly, whose documented exit code is 1 on errors.
6. `kedro dagster list defs --json` shows assets, jobs, schedules and sensors.
7. `kedro dagster launch --job <env>__<job>` runs one job. `kedro dagster dev` starts the UI and does not return.

### 3.3 Commands

| Command | Does | Options |
|---|---|---|
| `kedro dagster init` | Writes the three files | `--env/-e` (default `base`, though its help says `local`), `--force/-f`, `--silent/-s` |
| `kedro dagster list-patterns` | Lists `jobs:` keys that contain `{placeholder}` | `--env/-e` (default `local`) |
| `kedro dagster resolve-patterns` | Shows the concrete jobs that the factories produce, without building Dagster objects | `--env/-e` |
| `kedro dagster <dg command>` | Runs `dg <command>` in the project folder with `KEDRO_ENV` set. Present with Dagster 1.10.6 or newer | `--env/-e` plus the `dg` options |

With the installed Dagster 1.13.28 the wrapped commands are `api`, `check`, `dev`, `labs`, `launch`, `list`, `plus`,
`scaffold` and `utils` [obs]. It is `list defs`, two words. Upstream's CLI reference and two guides write `list-defs`,
which does not exist [docs differ].

**Exit codes.** The wrapper calls `subprocess.call(["dg", …])` and discards the result
(`kedro_dagster/cli/commands.py:_register_dg_commands`). `kedro dagster check defs` therefore exits 0 even when `dg`
fails [inferred]. In CI, call `dg` itself with `KEDRO_ENV` set. `init` also exits 0 when it refuses because a file
exists, and when the environment folder is missing; it only prints in red.

### 3.4 How a project is translated

`definitions.py` runs at import. `KedroProjectTranslator` bootstraps the project, creates **one** `KedroSession`, loads
the context and catalog, and builds everything from them (`kedro_dagster/translator.py`).

| Kedro | Dagster | Detail |
|---|---|---|
| Job entry in `dagster.yml` | Job `<env>__<job>` | Only pipelines named by a job are translated, unless you call `to_dagster(translate_all=True)`. **Without any `jobs:` the translation crashes** (section 8.4) |
| Node in a job | Op with the node's name | Dots become `__`. Any other illegal character turns the whole name into `unnamed_node_<md5>` |
| Node with outputs | Also a multi-asset `<node>_asset` | A second, separate way to execute the node (section 3.6) |
| Dataset with a catalog entry | Asset with key `[<env>, …name split on dots]` and its own IO manager `<env>__<name>_io_manager` | Saves and loads go **straight to the dataset object** |
| Dataset without an entry, or a `MemoryDataset` | Dagster's default `io_manager` | The scaffold sets `fs_io_manager`, which **pickles** the value under Dagster's storage. So memory datasets can cross processes on one machine [inferred] |
| Pipeline input | External asset, group `external` | |
| Parameters (`params:x`, `parameters`) | Op config, editable in the launchpad | Values are read when the definitions load |
| Node tags | Op tags `kedro_tag_1`, … (`node_tag_1` on assets) | |
| Namespace | Asset group, nested with `/` on Dagster 1.13.9 or newer | Otherwise the name of the pipeline. A pipeline that is registered by hand but not found by `find_pipelines()` gives group `__none__` |
| `metadata.description`, `metadata.group_name` | Asset description and group | Other `metadata` keys become asset metadata |
| `preview()` | Asset metadata `kedro_dataset_preview` | **Runs after every save and reads the data back.** Switch it off per dataset with `metadata: {kedro-viz: {preview: false}}` |
| `dataset._describe()` | IO manager configuration | Shown in the UI: keep secrets out of it |

### 3.5 `dagster.yml`: every key

Read from `kedro_dagster/config/models.py`. The file is found by the patterns `dagster*`, `dagster*/**`,
`**/dagster*`. Unknown keys are refused at the top level, in jobs, in pipelines, in loggers and in executors. They are
**ignored in silence** in schedules (`timezone:` instead of `execution_timezone:` has no effect [obs]) and in the nested
`cluster:` and `*_k8s_config:` blocks. A missing file logs "Default configuration will be used", and then the
translation fails, because the default has no jobs.

```yaml
executors:
  local_multi:
    multiprocess: {max_concurrent: 4}
schedules:
  nightly:
    cron_schedule: "0 2 * * *"
    execution_timezone: UTC
jobs:
  daily_core:
    pipeline: {pipeline_name: core, tags: [daily]}
    executor: local_multi
    schedule: nightly
  "{product}__training":                 # a job factory: one job per namespace of the pipeline
    pipeline: {pipeline_name: data_science, node_namespaces: ["{product}"]}
```

- `jobs.<name>.pipeline`: `pipeline_name` (default `__default__`), `from_nodes`, `to_nodes`, `node_names`,
  `from_inputs`, `to_outputs`, `node_namespaces`, `tags`.
- `jobs.<name>.executor`: the name of an entry under `executors:`. An inline value must be the bare options
  (`executor: {max_concurrent: 3}`). The keyed form (`executor: {multiprocess: {…}}`) is refused there with nine
  validation errors [obs]. Use a name.
- `jobs.<name>.schedule`, `jobs.<name>.loggers`: names or inline options.
- `executors.<name>`: exactly one of `in_process`, `multiprocess`, `dask_executor`, `docker_executor`,
  `k8s_job_executor`, `celery_executor`, `celery_docker_executor`, `celery_k8s_job_executor`. The last six need their
  own `dagster-*` package. One upstream page uses `k8s_job`, `dask` and `celery`; those are refused [docs differ].
- `multiprocess.max_concurrent` defaults to **1** in this model, although its description says the CPU count.
- `schedules.<name>`: `cron_schedule` (required), `execution_timezone`, `description`, `metadata`.
- `loggers.<name>`: `log_level`, `handlers`, `formatters`, `filters`. Each handler needs `class`.
- A job without an executor uses the default of `definitions.py`, which the scaffold sets to two processes. One
  upstream page says in-process [docs differ].
- `${oc.env:X}` does not resolve in this file; Kedro allows it only in `credentials.yml`. Pass variables to containers
  as bare names under `env_vars`, and set them **also** where the definitions load, because the catalog is built there.
- Job factories: the first `node_namespaces` entry is the template. Every placeholder in the key must occur in it. A
  literal job with the same rendered name wins.
- `container_kwargs.environment`, `.image` and `.network` are refused by `dagster-docker`, according to upstream's
  troubleshooting page, although the configuration page shows `environment` in an example.

### 3.6 Hooks, and what the translation does not carry

An op calls `node.run(inputs)` itself. **Neither a Kedro runner nor `DataCatalog.load`/`save` is involved.** Everything
that lives in those two layers is missing.

| Kedro behaviour | In a job (ops) | When an asset is materialised from the UI, or in a backfill |
|---|---|---|
| `before_node_run`, `after_node_run`, `on_node_error` | Fire | **Do not fire** |
| `before/after_dataset_loaded/saved` | Fire, except on ops cloned per partition | **Do not fire** |
| `after_context_created`, `after_catalog_created`, `before_pipeline_run` | Fire from a first op | Do not fire |
| `after_pipeline_run` | Fires from a last op, with the argument `run_results=None` | Does not fire |
| `on_pipeline_error` | Broken in 0.8.1 (section 3.8) | Does not fire |

The dataset hooks are found by op name, and an asset's op is called `<node>_asset`, so no asset execution matches
(`kedro_dagster/catalog.py:ConfigurableDatasetIOManager`, `nodes.py:create_asset`) [inferred]. Upstream's partition guide
says that UI materialisations trigger no hooks; its migration guide says node and dataset hooks still fire. The code
supports the first.

Not carried at all:

- **`confirms=`**. Only Kedro's runner confirms. An `IncrementalDataset` under `kedro-dagster` never moves its
  checkpoint, so every run reprocesses every partition [inferred]. Confirm inside a hook or a node, or run that pipeline
  with `kedro run`.
- **Catalog validators** (`validator:` in an entry, Kedro 1.6 and newer). They are applied by `DataCatalog`, which the IO
  managers bypass. A dataset with a validator is not validated on this plane [inferred]. Validate inside the node.
- **`after_pipeline_run(run_result=…)`**. The plugin passes `run_results`, a name the hook specification does not have.
  A hook that declares `run_result` makes pluggy raise `HookCallError: hook call must provide argument 'run_result'`.
  Declare only `run_params`, `pipeline` and `catalog` in such hooks. The same call is still on `main`.
- **Kedro's run id per run.** The session is created when the definitions load, and its id is given to every hook as
  `run_id`. It is not the Dagster run id, which only appears in log lines. All jobs started from one loaded process share
  one Kedro id; a step that runs in its own process imports the module again and gets another one [inferred]. Use
  `context.run_id` or a Dagster tag as the key of any record you keep.
- **Versioned datasets** take their save version from the same session. A second save in one process hits
  `Save path '…' must not exist if versioning is enabled` [inferred]. Prefer unversioned entries plus Dagster's
  materialisation history.
- `load_versions`, `runtime_params` and `runner` are always `None` in `run_params`. Parameters changed in the launchpad
  reach the node, not the hooks' `run_params`.
- Generator nodes: Kedro's runner saves chunk by chunk; here the generator object itself would go to the dataset
  [inferred].
- Retries, timeouts and concurrency limits are Dagster settings that the plugin does not derive from anything in Kedro.
  This repository adds them by rebuilding the graph in
  `src/shared/packages/pyforge-atlas/src/pyforge/atlas/orchestration/definitions.py`.

**State held in a hook object** survives only inside one process. This repository's admission locks are taken in
`before_pipeline_run`; under a multiprocess executor that op's process ends before the first node starts, and the lock
with it. Its `conf/base/dagster.yml` therefore pins `in_process` and says why.

MLflow: with `kedro-mlflow` and `dagster-mlflow` installed, the plugin adds an `mlflow` resource and writes the
experiment id, run id and URL into logs, run tags and asset metadata. The `mlflow` extra asks for `mlflow >=3.16`.

### 3.7 Partitions and names

`kedro_dagster.DagsterPartitionedDataset` extends `PartitionedDataset`:

```yaml
sales_raw:
  type: kedro_dagster.DagsterPartitionedDataset
  path: data/01_raw/sales/
  dataset: {type: pandas.CSVDataset}
  partition:
    type: dagster.StaticPartitionsDefinition
    partition_keys: ["2026-01.csv", "2026-02.csv"]
  partition_mapping:                       # singular
    sales_clean: {type: dagster.IdentityPartitionMapping}
```

- The argument is **`partition_mapping`**. The 0.8.1 docstring and guide write `partition_mappings`, which fails with
  `got an unexpected keyword argument 'partition_mappings'. Did you mean 'partition_mapping'?` [obs]. **[main]** corrects
  the docstring.
- Only `StaticPartitionsDefinition`, `StaticPartitionMapping` and `IdentityPartitionMapping`. Time windows and dynamic
  partitions raise `NotImplementedError` when the catalog is built. One upstream page lists time-based and dynamic
  partitioning as available [docs differ].
- In a job, each node that touches partitions on both sides is cloned once per key when the definitions load.
- A node returns and receives dictionaries with **one** key, the partition. Returning more raises a `ValueError`.
- A node may not mix partitioned and ordinary outputs, unless the ordinary one is a "nothing" dataset.
- Outside Dagster it behaves like a `PartitionedDataset` limited to the declared keys.

`kedro_dagster.DagsterNothingDataset` stands for "this must run first" without data. It loads the string `__nothing__`.

**Names.** `kedro_dagster/utils.py:format_dataset_name` turns `.` into `__`, and so does any other illegal character.
The way back turns every `__` into `.`. Three kinds of dataset name therefore do not survive the round trip [obs]:

| Kedro name | Dagster name | Comes back as | Effect |
|---|---|---|---|
| `my-table` | `my__table` | `my.table` | The node receives an input it does not know and fails [inferred] |
| `my__table` | `my__table` | `my.table` | The same |
| `table@pandas` | `table__pandas` | `table.pandas` | Transcoded datasets fail [inferred] |

`input` and `output` are refused outright. Use single underscores only.

### 3.8 Known defects of 0.8.1

| Defect | Evidence | State |
|---|---|---|
| `on_pipeline_error` never reaches your hooks: the sensor looks for a resource that Dagster does not provide, and then calls a string as if it were a class | `kedro_dagster/kedro.py:on_pipeline_error_sensor`; the comments of the fix on `main` | Fixed on **[main]**, unreleased |
| `partition_mappings` in docstring and guide | Section 3.7 | Docstring fixed on **[main]** |
| `after_pipeline_run` argument name | Section 3.6 | Open, not reported upstream as far as the issue list shows |
| Exit codes of wrapped commands are lost | Section 3.3 | Open |
| Scaffold ignores `--env` | Section 3.2 | Open |
| Dynamic partitions, node grouping, Kedro service sessions | Issues 387, 46, 19, 20, 65, 66 | Open feature requests |

Kedro logs inside a node reach Dagster's UI only through `kedro_dagster.logging.getLogger`, called **inside** the node
function. For Kedro's `logging.yml`, use the formatter classes with the `class:` key, and set
`KEDRO_LOGGING_MODULE_ALLOWLIST=kedro_dagster` (upstream's logging guide).

### 3.9 kedro-airflow

Not installed here. Read at tag `kedro-airflow-0.11.0`.

What it does: writes one Python file with an Airflow DAG per Kedro pipeline. It does not talk to Airflow.

`kedro airflow create` options: `--pipelines/-p` (comma-separated; `--pipeline` until 0.10), `--all`, `--env/-e`
(default `local`), `--target-dir/-t` (default `airflow_dags/`), `--jinja-file/-j`, `--group-by/-g` (`memory` or
`namespace`), `--tags`, `--params`, `--conf-source`. `--all` and `--pipelines` exclude each other.

- **0.11.0 generates Airflow 3 code only** (`from airflow.sdk import dag, task`; the README asks for 3.2.0 or newer).
  Stay on `<0.11.0` for Airflow 2. The package does not declare Airflow as a dependency, so nothing checks it.
- The generated tasks call `session.run(pipeline_names=[…])`, which needs Kedro 1.2 or newer, although the package
  metadata accepts 1.0.
- Each task starts its own `KedroSession` in `Path.cwd()`. The project wheel, `conf/` and shared storage must be there.
- **All DAGs of one project get the same `dag_id`**: the template uses the package name and not the pipeline name
  (`plugin.py:create` passes `dag_name=package_name`). The file names differ, the ids do not, so several pipelines or
  environments collide in one Airflow [inferred]. Use a custom template with `{{ pipeline_name }}` in the id.
- `--group-by memory` joins nodes that share a `MemoryDataset`. Upstream issue 1610: two such groups can depend on each
  other, which is not a valid DAG. Check the generated file.
- DAG settings come from `airflow.yml` (`default:` plus one block per pipeline): `start_date`, `schedule` or
  `schedule_interval`, `max_active_runs`, `catchup`, `owner`, `retries`, `retry_delay` in minutes. Without it the
  schedule is `@once` and the start date is 2023-01-01.
- Upstream's Airflow page still shows the pre-0.11 `KedroOperator` class for MWAA [docs differ]. The generated file now
  has a `conf_source` variable to edit instead.

### 3.10 kedro-docker

Not installed here. Read at tag `kedro-docker-0.7.0`.

| Command | Does |
|---|---|
| `kedro docker init [--with-spark]` | Writes `Dockerfile`, `.dockerignore`, `.dive-ci`. Never overwrites |
| `kedro docker build` | Writes missing files, then `docker build`. Options `--uid`, `--gid`, `--image`, `--docker-args`, `--with-spark`, `--base-image`, `--pipelines` |
| `kedro docker run [kedro run options]` | Runs with `--rm` and mounts `conf/local`, `data`, `logs`, `notebooks`, `references`, `results` |
| `kedro docker cmd <cmd>`, `ipython`, `jupyter notebook`, `jupyter lab`, `dive` | As named. `ipython` and `jupyter` add `-it` and need a terminal |

- **Every** subcommand, `init` included, first runs `docker version` and stops with
  `Cannot connect to the Docker daemon. Is the Docker daemon running?` when it fails.
- 0.7.0 rewrote the Dockerfile: multi-stage, dependencies by `uv` from `uv.lock`, else `requirements.txt`, else
  `pyproject.toml`. An older Dockerfile stays in place until you delete it, and `--pipelines` refuses to work with it.
- The base image takes its Python version from `.python-version`, else from the running interpreter.
- `conf/local` and anything called `*credentials*` stay out of the image. `data/` does too. Mount or inject them.
- It does not know pixi or conda. A project that installs from conda needs its own Dockerfile.

### 3.11 Other targets: what upstream documents

All at `docs/deploy/supported-platforms/` of tag 1.9.0.

- **Argo Workflows.** One container per node, built from `Pipeline.node_dependencies` with a script and a template that
  the page prints. All datasets on external storage. The page is titled "outdated documentation that needs review" and
  says it was not tested against recent releases. A community plugin, `argo-kedro` (repository
  `everycure-org/kedro-argo`), was last pushed in July 2026.
- **Prefect.** A script that registers one flow, which runs the nodes as tasks, layer by layer, on a self-hosted server.
  Tested, the page says, with Kedro 0.18.10 and Prefect 2.10.17. The script calls `catalog.list()`, which Kedro 1.0
  removed, so it does not run as printed [inferred].
- **Kubeflow Pipelines.** A pointer to the plugin `kedro-kubeflow` from GetInData, with no steps of its own. The plugin
  released 0.12.0 in November 2026.
- **AWS Step Functions.** A full guide for Kedro 1.x: one Lambda function per pipeline-level namespace from one
  container image, datasets on S3, a CDK script that reads the pipeline graph. For pandas-sized work within Lambda
  limits.
- **AWS Batch.** The same grouping, one Batch job per namespace, submitted by a custom `AWSBatchRunner` that the page
  prints. For work too long or too large for Lambda.
- **Amazon EMR Serverless.** One Spark job from a custom image. The image must bring its own Python, because the base
  images ship an older one than Kedro needs.
- **Databricks.** Three ways: Git folders with a notebook, Databricks Connect, and jobs through the community plugin
  `kedro-databricks` (0.18.3, September 2026). The skill `kedro-deploy-databricks` is more detailed and more current
  than the page: it names the `databricks-iris` starter, `dbx` and DBFS paths as outdated patterns.
- **Dask.** Not a deployment but a custom `DaskRunner` that the page prints. No tested version is stated.
- **Amazon SageMaker, Azure ML, Vertex AI.** Pointers to GetInData plugins. `kedro-sagemaker` was last pushed in
  February 2025; `kedro-azureml` in November 2025; `kedro-vertexai` in December 2026.

### 3.12 kedro-telemetry

A required dependency of `kedro`, on by default (`kedro_telemetry/plugin.py`, 0.8.0).

- It sends two events to `heapanalytics.com`: `CLI command`, with the command line and masked values, and
  `Kedro Project Statistics`, with counts of datasets, nodes, pipelines and dataset types. Custom dataset types are
  reported as `custom`.
- **It writes to the project.** On the first command in a project it appends `[tool.kedro_telemetry]` with a random
  `project_id` to `pyproject.toml`, and a user id to a config file in the user's home. An agent sees an unexplained
  change in its diff.
- Off switches, checked in this order: the variables `DO_NOT_TRACK` and `KEDRO_DISABLE_TELEMETRY` (any non-empty
  value), then `consent: false` in a `.telemetry` file at the project root. With a switch set, nothing is written.
- `kedro new --telemetry=no` sets the new project's file. It does not cover the `kedro new` command itself.
- 0.9.0 adds validator counts and a public `kedro_telemetry.api.send_telemetry_event`, which `kedro-skills` uses. With
  the installed 0.8.0 the skill events are not sent, because that module does not exist.

## 4. Agent tooling

### 4.1 kedro-mcp

Read whole at `kedro-org/kedro-mcp` `main` (version 0.1.2, last commit 2025-11-06, no tags, no releases on GitHub).

**What it is.** A stdio MCP server of under 100 lines that returns Markdown files from its own package. It takes no
arguments, reads no project, runs no command and has no resources. The upstream page says "let the agent do something →
`kedro-mcp`" and calls it "active tools"; the code only hands out text, and the agent does the work [docs differ].

| Kind | Name | Arguments | Returns |
|---|---|---|---|
| Tool | `kedro_general_instructions` | none | `prompts/kedro_general_instructions.md` (94 lines) |
| Tool | `notebook_to_kedro` | none | `prompts/notebook_to_kedro.md` (430 lines) |
| Tool | `project_migration` | none | `prompts/migration.md` (273 lines) |
| Prompt | `convert_notebook` | none | "Call MCP tool `notebook_to_kedro` …", check for a virtual environment, install Kedro if missing |
| Prompt | `migration` | none | "Call MCP tools `kedro_general_instructions` and `project_migration` …", plan first, wait for `APPROVED` |
| Prompt | `general_usage` | none | "Call MCP tools `kedro_general_instructions` …" |

The migration **prompt** is called `migration`; the **tool** is called `project_migration`. README and docs tell users to
type `/mcp.Kedro.project_migration`, which is not a prompt name [docs differ].

What the three texts contain:

- **General instructions**: naming, pure nodes, factories, parameters grouped by domain, a checklist. They pin
  `kedro-datasets[pandas]>=3,<4` and are dated 2025-10-01. That pin is six majors behind the installed 9.6.0 and excludes
  Kedro 1.x support, which starts at 8.0.0. Ignore it.
- **Notebook conversion**: a six-step "statement of work" flow. It writes a plan file
  `<project>-YYYY-MM-DD_HHMM_conversion-plan.md`, asks for `yes`, scaffolds with
  `kedro new --name … --tools data,lint,test --example n --telemetry no`, uses `kedro pipeline create`, and stops again
  before the test run. It demands exactly one output per node, which Kedro does not.
- **Migration**: Kedro's own guide for 0.18 to 0.19 and 0.19 to 1.x. Nothing after 1.0.

**Unattended use.** Two of the three flows contain hard stops for a person. An unattended agent has to be told up front
which answers it may give itself.

**Starting it.** `uvx kedro-mcp@latest` (upstream's configuration, with `FASTMCP_LOG_LEVEL=ERROR`), or the console script
`kedro-mcp`. Pin a version: `@latest` is resolved at every start.

- The entry point prints `[kedro-mcp] starting on stdio…` to standard output before the protocol starts
  (`src/kedro_mcp/server.py:main_stdio`). The stdio transport uses that same stream. A strict client may reject the line
  [inferred].
- Upstream depends on `fastmcp>=0.3` without an upper bound. Whether 0.1.2 runs on FastMCP 4 is unverified. This
  repository's recipe carries a patch that moves the server to the official `mcp` SDK (`recipes/kedro-mcp/`).

**In this repository** it is a dependency of the `local-recipes` environment only, and no MCP manifest registers it. An
agent can read the three texts in the package without starting anything.

### 4.2 kedro-skills

Read whole (0.3.0). A plain file installer: it copies `SKILL.md` files into a project and writes pointers for each
coding agent. No server, no model.

#### The CLI

| Command | Does |
|---|---|
| `kedro skills list` | Registry and install state |
| `kedro skills install <id> [--ide cursor,copilot,claude] [--force]` | Installs one skill. **Without `--ide` it prompts** |
| `kedro skills install --all [--ide …] [--force]` | Installs all, no prompt, all agents unless `--ide` limits it |
| `kedro skills update [--force]` | Re-renders what is installed, with the package's current text |
| `kedro skills uninstall <id> [--force or --keep-modified]` | Removes. Without either flag it prompts when a file was edited |

It is a global command: it works outside a Kedro project too, and then uses the current folder.

- **A refusal is not an error.** If a managed file was edited, `install` and `update` print
  `… refused — the following files have been modified` and **exit 0** (`kedro_skills/cli.py:_print_result`). Check the
  text or `git status`.
- An unknown id fails with `Unknown skill '<id>'. Available skills: …` and a non-zero exit. An old id fails with
  `Skill 'catalog-config' has been renamed to 'kedro-catalog-config'`.
- `update` in 0.3.0 can install files for agents you did not choose, when a skill was installed for none of the three
  (`update_skills` turns an empty list into "all"). Fixed on **[main]**.

#### What it writes

| File | For | Notes |
|---|---|---|
| `.agents/skills/<id>/SKILL.md` | The canonical copy | Always |
| `.agents/skills/.installed.json` | State: versions and checksums | Always |
| A block in `AGENTS.md` between `<!-- kedro-skills:<id>:start -->` and `:end` | Codex CLI and any agent that reads it | Always, whatever `--ide` says. Creates the file if missing |
| `skills/<id>/SKILL.md` in the `.claude` folder | Claude Code | A full copy, found by its description |
| `.cursor/rules/<id>.mdc` | Cursor | A pointer with `globs:` |
| `.github/instructions/<id>.instructions.md` | GitHub Copilot | A pointer with `applyTo:` |

`codex` is not a value for `--ide`; Codex is served by the `AGENTS.md` block. Commit all of these files. The `AGENTS.md`
blocks are strongly worded ("do NOT answer from internal knowledge", "You MUST read …"): installing a skill changes what
every agent in that folder is told, so review the diff as you would any instruction change.

#### The seven skills

| Id | Applies to | Content | Size |
|---|---|---|---|
| `kedro-catalog-config` | `conf/**/*.yml` | Type names, a procedure to verify a type against the versioned docs page, extras, factories, layers, credentials | 9 KB |
| `kedro-parameters-and-config` | `conf/**/parameters*.yml`, `credentials*.yml` | Merge rules, `--params`, resolvers, typed parameters. Warns that a nested `--params` override drops its siblings when the run environment has a parameters file | 9 KB |
| `kedro-testing-pipelines` | `tests/**/*.py` | Unit, in-memory pipeline and session tests; a table of pre-1.0 patterns and their replacements | 10 KB |
| `kedro-llm-context-nodes` | `src/**/pipelines/**/*.py` | The whole `llm_context_node` API and its traps | 19 KB |
| `kedro-explain-project` | `pipeline_registry.py`, `settings.py` | A read-only procedure built on the inspection snapshot; asks before loading project code | 23 KB |
| `kedro-deploy-databricks` | `databricks.yml` and related files | Bundles, `kedro-databricks` 0.18.x, volumes, secrets, checks before a deploy | 27 KB |
| `kedro-build-demo` | Requests for a demo | Builds a small project with a `DEMO.html` | 21 KB |

Quality notes, from reading them against the installed code:

- They are more current and more exact than `kedro-mcp`'s texts. Several state the version they were verified against.
- `kedro-catalog-config` says experimental types come from a package `kedro-datasets-experimental`. PyPI has no such
  package, and `kedro-llm-context-nodes` says so itself. Use `kedro-datasets[<extra>]`.
- The same skill's advice to verify a type on the versioned docs page works: pages exist for 9.6.0 and 10.0.0 at
  `https://docs.kedro.org/projects/kedro-datasets/en/kedro-datasets-<version>/api/kedro_datasets/<group>.<Class>/`.
- `kedro-testing-pipelines` is the best short answer to "why does this old test fail".
- `main` holds an evaluation harness for the skills (`evals/`, promptfoo). It is not packaged.
- Upstream's docs page for skills at 1.9.0 still lists one skill under its old name, `catalog-config` [docs differ].

#### In this repository

`src/shared/packages/pyforge-atlas/` holds the `catalog-config` skill from 0.1.1, with an added section "Atlas
overrides" (its layers are `metadata.layer`, not `metadata.kedro-viz.layer`). The tool sees both copies as **modified**
[obs, with `kedro_skills.orchestrator:check_drift_for_skill`]. So `kedro skills update` will refuse, name the two files
and exit 0, and `--force` would replace the text with the 0.3.0 version under the new name and lose the overrides. Carry
the section over by hand.

The pixi task `kedro-skills-install` still passes the old id `catalog-config`, which 0.3.0 refuses. The description of
the `kedro-skills-audit` task and `docs/reference/library-llms-full.md` still say the package ships one skill.

### 4.3 Machine-readable documentation

All fetched 2026-12-24.

| What | URL | State |
|---|---|---|
| Kedro index | `https://docs.kedro.org/en/stable/llms.txt` | Works; the same at `/en/1.9.0/`. `/en/1.6.0/llms.txt` answers too, but is an older hand-written index that calls itself version 1.0.0, and the 1.6.0 pages have no `.md` copies |
| Kedro, all pages | `https://docs.kedro.org/en/stable/llms-full.txt` | Works, 1.16 MB. Leaves out the API reference |
| Kedro for LLMs | `https://docs.kedro.org/en/stable/getting-started/kedro_for_llms.md` | Works, 14 KB |
| kedro-datasets index | `https://docs.kedro.org/projects/kedro-datasets/en/latest/llms.txt` | Works at `latest`. **404 at `stable`** until the next release |
| kedro-datasets, all pages | `…/kedro-datasets/en/latest/llms-full.txt` | Works at `latest`, 447 KB |
| Kedro-Datasets for LLMs | `…/kedro-datasets/en/latest/kedro_datasets_for_llms.md` | Works at `latest` |
| kedro-dagster | none | No `llms.txt` |

- Any page of these sites as Markdown: take its URL, drop the trailing `/`, add `.md`. Or send
  `Accept: text/markdown, text/html;q=0.9`; keep the HTML fallback, because pages over 2 MB answer 406 without it.
- The kedro-datasets index at `latest` links to `stable` URLs, and those Markdown copies do not exist yet. Replace
  `stable` with `latest` in each link.
- `latest` describes `main`, not your installed version. For 9.6.0, use the versioned HTML page of the class.

### 4.4 The catalog JSON schema

- Files: `kedro-datasets/static/jsonschema/kedro-catalog-<version>.json` in `kedro-org/kedro-plugins`. They are **not** in
  the wheel. `kedro-catalog-1.0.0.json` is generated since 10.0.0 by `python -m kedro_datasets._generate_catalog_schema`,
  which reads source and needs no optional library.
- It has 59 types with their arguments and descriptions: useful to complete and check common entries, or as a compact
  reference for an agent.
- **It is not a complete validator.** Its `type` list holds short names only. It rejects `kedro_datasets.pandas.…`,
  every experimental type, every custom class, `MemoryDataset`, the four LangChain types (excluded on purpose) and
  `spark.SparkDatasetV2`. Entry names must match `^[a-z0-9-_]+$` to be checked at all, so factory patterns and names with
  capitals are skipped. It sets no `additionalProperties`, so a misspelt argument passes.
- For a real check, build the catalog: `kedro catalog describe-datasets`, or `DataCatalog.from_config` in a test.

### 4.5 IPython and notebook magics

Source: `kedro/ipython/__init__.py`. Useful only to an agent that holds an IPython session open.

| Magic | Does |
|---|---|
| `%load_ext kedro.ipython` | Registers the two below, and loads the project if the folder is one |
| `%reload_kedro [path] [--env E] [--params k=v] [--conf-source P]` | Bootstraps again and sets `context`, `catalog`, `session`, `pipelines` |
| `%load_node <name>` | Creates a cell with code that loads the node's inputs, its imports and its body. For debugging one node |

`kedro ipython` and `kedro jupyter lab` load the extension for you; both are interactive and do not return. For a one-shot
read, a `python -c` script with `bootstrap_project` is simpler.

### 4.6 A loop that runs unattended

No upstream tool runs this loop. It is put together from the parts above; each step has a check that a script can read.

1. **Orient.** `get_project_snapshot()` for pipelines, nodes and datasets; versions of `kedro` and `kedro-datasets`.
2. **Load guidance.** The matching `SKILL.md`, then the versioned docs page of any dataset class you will use.
3. **Change** nodes, pipeline and catalog.
4. **Check statically.** The type resolves by full path; the catalog builds; `kedro registry list` names the pipeline;
   the snapshot shows no unexpected `MemoryDataset` output.
5. **Test in memory.** Node functions as plain calls, then `SequentialRunner` with a `DataCatalog` of small frames.
6. **Run a slice** on copied or sample data, with `--env test` and a catalog that writes elsewhere.
7. **Check the output**: row counts, schema, non-empty files. An exit code of 0 says only that nothing raised.
8. **Translate** for the orchestrator and validate the definitions, without launching.
9. **Stop** at the points of section 1.9.

## 5. Lineage, tracking and data products

### 5.1 Experiment tracking after its removal

- `tracking.MetricsDataset` and `tracking.JSONDataset` left `kedro-datasets` in 7.0.0. The type string now fails with
  `No module named 'tracking'` [obs].
- The experiment tracking view left Kedro-Viz in 11.0.0 (Kedro-Viz file).
- Upstream points to MLflow, through the community plugin `kedro-mlflow`.

### 5.2 kedro-mlflow

By Galileo-Galilei, not by the Kedro organisation. Not installed here. Read at 3.0.0: README, release body, template,
exports.

- 3.0.0 needs `mlflow >=3,<4`, Kedro 1.x and Python 3.11 or newer. conda-forge has **1.0.2 only**, two majors behind.
- Its hook registers itself through an entry point. `kedro mlflow init` writes `conf/<env>/mlflow.yml`; `kedro mlflow ui`
  opens the UI and does not return; `kedro mlflow modelify` turns a pipeline into an MLflow model.
- The default store changed to `sqlite:///mlflow.db`. Older projects have an `mlruns/` folder that the new default does
  not read.

| Dataset | For |
|---|---|
| `MlflowArtifactDataset` | Wraps another dataset and logs its file as an artifact |
| `MlflowMetricDataset`, `MlflowMetricHistoryDataset`, `MlflowMetricsHistoryDataset` | One value, one series, several series |
| `MlflowModelTrackingDataset`, `MlflowModelLocalFileSystemDataset`, `MlflowModelRegistryDataset` | Models: in a run, on disk, from the registry |

### 5.3 OpenLineage

There is **no released or supported Kedro integration** on the capture date.

| Candidate | State |
|---|---|
| `astrojuanlu/kedro-openlineage` | Archived proof of concept, never on PyPI. Emits START and COMPLETE only, configured by `conf/base/openlineage.yml` |
| Official plugin | A design document exists only on the branch `chore/spike_lineage` of `kedro-org/kedro` (`docs/proposals/data-lineage-spike.md`). It plans a `kedro-openlineage` plugin beside Kedro-Viz. Not on `main`, no release |
| `dagster-openlineage` | On PyPI (0.2.1). Covers Dagster events, not Kedro's. Not read |
| Your own hook on `openlineage-python` | What works today, and what this repository does |

If you write the hook, settle these questions first. The first three come from the upstream proposal:

- **Run id.** OpenLineage requires a UUID; Kedro's run id is a timestamp. Generate a UUID per run and carry Kedro's id as
  a facet.
- **Dataset names.** Name by storage location (namespace plus path or table), not by catalog key, or lineage does not
  join up between projects.
- **What has no location**: `MemoryDataset`, transcoded names, factories, versions. Decide each case.
- **Failure must not break the run.** Make the client injectable, and a no-op by default.
- Emit from `before_node_run`, `after_node_run` and `on_node_error`. Under `kedro-dagster` these fire for ops only
  (section 3.6).

Worked example here: `src/shared/packages/pyforge-atlas/src/pyforge/atlas/observability.py:AtlasObservabilityHooks`. It
emits OpenLineage events and OpenTelemetry spans, and its `__getstate__` drops what cannot be pickled.

### 5.4 `metadata:` and who reads it

Kedro ignores the block. Each reader takes its own keys:

| Key | Read by | Effect |
|---|---|---|
| `kedro-viz.layer` | Kedro-Viz | The layer band |
| `kedro-viz.preview`, `kedro-viz.preview_args` | Kedro-Viz, `kedro-dagster` | Switches the preview off, or passes arguments such as `nrows` |
| `description` | `kedro-dagster` | Asset description |
| `group_name` | `kedro-dagster` | Asset group |
| any other key | `kedro-dagster` | Asset metadata |
| `layer` (not nested) | This repository's own catalog tests | `src/shared/packages/pyforge-atlas/tests/unit/catalog/test_conventions.py` |

```yaml
orders_daily:
  type: pandas.ParquetDataset
  filepath: data/03_primary/orders_daily.parquet
  metadata:
    description: One row per customer and day.
    group_name: primary
    owner: data-platform              # free key: shows up as asset metadata
    kedro-viz: {layer: primary, preview_args: {nrows: 20}}
```

Data-product facts (owner, contract, freshness) have no standard keys in Kedro. Put them here under your own keys and
check them with a test, as the last table row does. Validation rules do not belong here: Kedro 1.6 has a `validator:` key
for them (framework file).

Types that refuse `metadata:`: `pandas.DeltaTableDataset`, the four LangChain model datasets, and the Langfuse and Opik
prompt and trace datasets.

## 6. DuckDB, Ibis and storage

### 6.1 The version pair decides what works

**Ibis 12.0.0 does not support DuckDB 2.x, and nothing in its metadata says so.** It is the newest Ibis release, and its
range is `duckdb >=0.10.3,!=1.3.0`. Solvers therefore pair it with DuckDB 2.0.1, as the installed environment shows.

DuckDB 2.0.0 (2026-10-21) removed `fetch_arrow_table` and `fetch_record_batch` from the **connection** object. The
relation object still has them [obs]. Ibis calls the removed ones in five places
(`ibis/backends/duckdb/__init__.py`): `list_tables`, `list_catalogs`, `list_databases`, the schema of a raw SQL query,
and `to_pyarrow_batches`.

| What you do | DuckDB 1.x | DuckDB 2.x with Ibis 12.0.0 |
|---|---|---|
| `ibis.TableDataset` load | works | not on the broken path [inferred] |
| Save with `mode: overwrite`, `error`, `errorifexists` | works | not on the broken path [inferred] |
| Save with `mode: append`, `upsert`, `ignore` | works | **fails**: each calls `_exists()`, which calls `list_tables()` |
| `catalog.exists("<table>")` | works | **fails**, same reason |
| `ibis.FileDataset`, Parquet and CSV, load and save | works | not on the broken path [inferred] |
| `file_format: delta`, save | needs `deltalake` | **fails** in `to_pyarrow_batches` |
| `con.sql("…")` in a node | works | **fails** when Ibis infers the schema |

Evidence upstream: `kedro-org/kedro-plugins` pull request 1550 capped its own test dependency at `duckdb <2.0` after eight
tests failed on 2.0.0 and passed on 1.5.6. The Ibis issue is 12196; two fixes (12197, 12206) were open on the capture
date.

What to do, in this order:

1. Pin `duckdb <2` next to `ibis-framework` in the environment that runs the pipeline. A database file written by 2.x may
   not open in 1.x; that direction is unverified here, so check before you downgrade.
2. If the pin cannot move, use only the rows marked "not on the broken path", and test each.

The symptom is an `AttributeError` that names `fetch_arrow_table` on `DuckDBPyConnection`, wrapped by Kedro in
`Failed while saving data to dataset …`.

### 6.2 `ibis.TableDataset`

Source: `kedro_datasets/ibis/table_dataset.py`.

- `connection` is a mapping: `backend` plus the keyword arguments of that backend's `connect()`. For DuckDB: `database`,
  `read_only`, `extensions`, and any DuckDB setting. Without `connection` it is an **in-memory** DuckDB, and data
  vanishes with the process.
- `credentials` keys override `connection` keys of the same name. Put a URL or password there.
- A relative path in `connection.database` is relative to the working directory of the process, not to the project:
  Kedro makes only the keys `filename`, `filepath` and `path` absolute
  (`kedro/framework/context/context.py:_convert_paths_to_absolute_posix`).
- `load()` returns a lazy `ibis.Table`. Nothing is read until something executes it.
- `save_args.materialized` is `view` by default, or `table`. A view that reads an in-memory temporary table
  breaks when the process ends [inferred].

| `save_args.mode` | Table exists | Table does not exist |
|---|---|---|
| `overwrite` (default) | Replaced | Created |
| `append` | Inserted | Created |
| `upsert` (needs `on:`) | Merged | Created, `on` ignored |
| `error`, `errorifexists` | The backend raises | Created |
| `ignore` | Nothing happens, no message | Created |

- `overwrite: true` or `false` in `save_args` is the deprecated form. Both forms together raise
  `Cannot specify both 'mode' and deprecated 'overwrite'.`
- Every other key of `save_args` goes to `create_table` **and** to `insert` or `upsert`. An argument that only
  `create_table` knows makes the first run pass and the second fail (upstream issue 1551, open).

### 6.3 `ibis.FileDataset`

Source: `kedro_datasets/ibis/file_dataset.py`.

- Loads with the backend's `read_<file_format>`, saves with `to_<file_format>`. Any format the backend has a method for.
- Loading registers the file as a view under `table_name`. Set the name, so that SQL in a node can refer to it.
- The **database engine** opens the file, not `fsspec`. `fs_args` only serve version discovery and `exists()`. For S3,
  configure DuckDB (its `httpfs` extension and secrets), and `fs_args` too if the entry is versioned.
- Versioning works as for any file dataset.

### 6.4 Locking and concurrent runs

DuckDB's rule (duckdb.org, concurrency page for 2.0): **one process may hold a database file read-write, or many
processes may hold it read-only.** Within one process, many threads can write; appends do not conflict, and two threads
that change the same row do.

| Situation | Works? | Do this |
|---|---|---|
| `SequentialRunner`, `ThreadRunner`, one process | Yes | Same `connection:` mapping for all entries |
| `ParallelRunner` on one DuckDB file | No | Kedro does not stop you: the Ibis datasets pickle [obs] and carry no `_SINGLE_PROCESS` mark. The second process then fails to open the file [inferred] |
| Dagster `multiprocess` executor on one DuckDB file | No | Use `in_process`, or one file per asset |
| Two scheduled jobs on one file | No | One lock around the run, or separate files |
| A dashboard reads while a job writes | No | Publish a copy, or serve Parquet |
| Different `connection:` mappings to one file in one process | Risky | DuckDB refuses to open one file twice with different settings in one process [unverified here] |

Patterns this repository uses:

- One declared writer module with a file lock beside the database, and readers with `read_only=True`
  (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/duckdb_writer.py`). A second writer gets
  `SecondWriterRefused` at once and does not wait.
- One lock per output dataset, taken in `before_pipeline_run`
  (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/admission.py`).

### 6.5 Parquet, Delta, DuckLake

| Format | Route in 9.6.0 | Limits |
|---|---|---|
| Parquet file | `pandas.ParquetDataset`, `polars.*`, `ibis.FileDataset`, `dask.ParquetDataset`, `spark.SparkDataset` | A save rewrites the whole file |
| Partitioned Parquet | `partitions.PartitionedDataset` with an inner Parquet type; Polars lazy with `save_args: {use_pyarrow: true, …}`; Spark | `pandas.ParquetDataset` refuses `partition_cols` |
| Delta | `pandas.DeltaTableDataset`, `spark.SparkDataset` with `file_format: delta`, `spark.DeltaTableDataset` (merge) | pandas: overwrite and append only. Polars eager Delta is broken before **[main]**. Ibis loads the DuckDB `delta` extension, which needs a download on first use |
| Iceberg | None | Upstream issue 1030 asks for one |
| DuckLake | **No dataset, and no Ibis support found** | A search of both issue trackers returned nothing on DuckLake |

DuckLake, from its own introduction page: attach with `ATTACH 'ducklake:<catalog file>' AS lake (DATA_PATH '…')`. DuckLake
1.1 needs DuckDB 2.0 or later, which Ibis 12.0.0 does not support. So a pipeline that wants DuckLake today needs a custom
dataset on the plain `duckdb` library. DuckDB's concurrency page recommends DuckLake with a PostgreSQL catalog for several
writing processes, and otherwise its own Quack server protocol.

## 7. Starters and templates

### 7.1 Official starters

Aliases in `kedro/framework/cli/starters.py`, the same in 1.6.0 and 1.9.0; repository `kedro-org/kedro-starters`.

| Alias | What it is | Use it when |
|---|---|---|
| `spaceflights-pandas` | Tutorial project: processing, modelling, reporting | You need a working example to copy patterns from |
| `spaceflights-pyspark` | The same with Spark | Spark, local |
| `databricks-iris` | Small Databricks example | Rarely: it uses DBFS paths that the Databricks skill calls outdated |
| `astro-airflow-iris` | Iris on the Astronomer Airflow layout | Airflow through Astronomer |
| `support-agent-langgraph` | Experimental LLM agent project | To read an LLM pipeline. Pins `kedro-datasets~=9.0.0` and LangGraph 1.0; needs a database script first |

Gone or frozen: `standalone-datacatalog`, `pandas-iris`, `pyspark-iris` and `pyspark` (removed in July 2025; last usable at
Kedro 0.18.14), `spaceflights-pandas-viz` and `spaceflights-pyspark-viz` (a README only; last usable at 0.19.14).

### 7.2 Tools

`--tools` takes a comma-separated list of names, or `all`, or `none`.

| Tool | Adds |
|---|---|
| `lint` | Ruff settings |
| `test` | pytest and coverage settings, `tests/` |
| `log` | `conf/logging.yml` |
| `docs` | A Sphinx `docs/` folder |
| `data` | The numbered `data/` folders |
| `pyspark` | Spark configuration and session hook |

`viz` is not a tool any more and is refused. Combined with `--example=y`, the choice picks a Spaceflights starter and trims
it, so both `pyspark` and an example **download from GitHub**. Without them, the template comes from the installed package.

### 7.3 Create a project without prompts

```bash
export KEDRO_DISABLE_TELEMETRY=1
kedro new --name="Sales Forecast" --tools=lint,test,data --example=n --telemetry=no
```

- Give `--name`, `--tools` and `--example`: a missing one opens a prompt, and the command waits for input. `--telemetry`
  does not prompt; it writes the consent file.
- `--starter` does not combine with `--tools` or `--example`. With a starter, use a config file:

```yaml
# project.yml  ->  kedro new --starter=spaceflights-pandas --config=project.yml --telemetry=no
project_name: Sales Forecast
repo_name: sales-forecast
python_package: sales_forecast
output_dir: .            # must exist
```

- A starter is fetched at the tag of the installed Kedro version. `--checkout` picks another.
- From Kedro 1.9.0 the template declares dependencies in `pyproject.toml` only, with no `requirements.txt`. A script that
  installs from `requirements.txt` breaks on a new project.
- This repository's products do not start from `kedro new`: a Kedro station is a package under
  `src/shared/packages/`, with its environment in `pixi.toml`.

## 8. Failure catalogue

Texts are copied from the raise site, or observed. `…` stands for a value, and backticks inside a text are shown as
single quotes. Framework errors are in the framework
file.

### 8.1 Dataset types and constructors

| Message | Cause | Fix |
|---|---|---|
| `Dataset '…' not found in 'pandas'. Make sure the dataset name is correct.` | A missing library, or a typo (section 2.1) | Repeat with the full `kedro_datasets.` path and read that message |
| `No module named '<group>'. Please install the missing dependencies for …` | Library missing, or an experimental type without its prefix | Full path; then the extra |
| `Empty module name. Invalid dataset path: '…'` | Class name without its group | `pandas.CSVDataset` |
| `'type' class path does not support relative paths or paths ending with a dot.` | Leading or trailing dot | Absolute import path |
| `… got an unexpected keyword argument '…'. Dataset '…' must only contain arguments valid for the constructor of '…'.` | Misspelt or misplaced argument | Library options belong under `load_args` or `save_args` |
| `… got an unexpected keyword argument 'version'` | `versioned: true` on a type without versions | Remove it; see column V in section 2.4 |
| `… got an unexpected keyword argument 'metadata'` | A type of section 5.4, last paragraph | Remove the block |
| `PySpark not installed. Install based on your environment: …` | Spark types without PySpark | `spark-local`, or the platform's own Spark |

### 8.2 Loading and saving

| Message | Cause | Fix |
|---|---|---|
| `Saving 'None' to a 'Dataset' is not allowed` | A node returned nothing for an output | Return a value, or declare `outputs=None` |
| `Did not find any versions for …` | Versioned entry with no saved version, or an unversioned file at that path | Save once, or move the file |
| `Save path '…' for … must not exist if versioning is enabled.` | Two saves with one version | One save per run; see section 3.6 for Dagster |
| `Cannot save versioned dataset '…' to '…' because a file with the same name already exists in the directory …` | Versioning switched on over a plain file | Move the file |
| `Versioning is not supported for HTTP protocols. Please remove the 'versioned' flag …` | `http(s)` path | Remove `versioned` |
| `Saving ParquetDataset to a directory is not supported.` | `filepath` is a folder | A file path, or `PartitionedDataset` |
| `ParquetDataset does not support save argument 'partition_cols'. Please use 'kedro.io.PartitionedDataset' instead.` | As it says; the hint names the old location | `partitions.PartitionedDataset` |
| `'ExcelDataset' doesn't support versioning in append mode.` | `writer.mode: a` with `versioned` | Drop one |
| `Unable to retrieve 'pandas.read_…' method …` | Wrong `file_format` | The suffix of the pandas function |
| `Write mode … is not supported, Please use any of the following accepted modes …` | `DeltaTableDataset` with a mode other than overwrite or append | Merge in Spark or in a node |
| `'con' argument cannot be empty. Please provide a SQLAlchemy connection string.` | No `credentials.con` | `credentials: <key>` with `con:` |
| `Only GET method is supported for load().` | `APIDataset` with `POST` as an input | Use it as an output, then `get_last_response()` |
| `The … backend for Ibis does not support upserts.` | Backend without the method | `overwrite`, or SQL in the backend |
| `AttributeError … 'fetch_arrow_table'` | Ibis 12 with DuckDB 2 | Section 6.1 |

### 8.3 Partitions

| Message | Cause | Fix |
|---|---|---|
| `No partitions found in '…'` | Empty folder, or a wrong `filename_suffix` | Check the suffix, dot included |
| `Path '…' resolves to '…' which is outside the dataset directory '…'` | Partition ID with `..`; from 10.0.0 also a leading separator | Relative IDs |
| `Checkpoint filepath '…' resolves to '…' which is outside the dataset directory '…'` | Checkpoint in another place | Inside `path` (section 2.6) |
| `… does not support versioning of the checkpoint. …` | `versioned` in the checkpoint block | Remove it |
| `… datasets are confirmed by more than one node. Node confirms must be unique.` | Two nodes confirm one dataset | One entry per consumer |
| `Dataset '…' does not have 'confirm' method` | `confirms=` names an ordinary dataset | Name the `IncrementalDataset` |
| No message: every partition is processed again | No `confirms=`, a checkpoint that cannot be read, or a run under Dagster | Sections 2.6 and 3.6 |

### 8.4 Dagster

| Message | Cause | Fix |
|---|---|---|
| `AttributeError: 'NoneType' object has no attribute 'values'` | No `jobs:` in `dagster.yml`, or no file (`kedro_dagster/translator.py`) [obs] | Add one job |
| `Executor '…' not found. Available executors: …` | A job names an executor that is not declared | Declare it under `executors:` |
| `… does not declare a known executor type. Expected one of: …` | `k8s_job`, `dask`, `celery` | Names in section 3.5 |
| `Dataset name 'input' is reserved in Dagster. …` | Dataset called `input` or `output` | Rename |
| `Dataset name '…' is not valid under Dagster's naming convention. …` (a warning) | Hyphen, `@` or another illegal character | Rename: the round trip fails (section 3.7) |
| `Node '…' has mixed partitioned and non-partitioned non-nothing outputs: …` | As it says | Split the node |
| `Expected data for downstream partition to be a dict with key '…' but got: …` | A node returned other keys than the current partition | Return one key |
| `Job factory '…' references token(s) … absent from its node_namespaces template '…'.` | Placeholder not in the first namespace | Section 3.5 |
| `Job(s) not found in config: …. Available jobs: …` | Misspelt job | `kedro dagster resolve-patterns` |
| `hook call must provide argument 'run_result'` | An `after_pipeline_run` hook that declares `run_result` | Section 3.6 |

### 8.5 Tooling

| Message | Cause | Fix |
|---|---|---|
| `Skill 'catalog-config' has been renamed to 'kedro-catalog-config'` | Old skill id | The new id |
| `… refused — the following files have been modified` | Edited skill files; exit code is still 0 | Merge by hand, or `--force` |
| `Cannot use the --starter flag with the --example and/or --tools flag.` | As it says | Section 7.3 |
| `Failed to generate project when running cookiecutter.` | Often a target folder that exists; read the traceback with `--verbose` | Another name, or remove the folder |
| `Cannot connect to the Docker daemon. Is the Docker daemon running?` | Any `kedro docker` command | Start Docker |
| `The '--all' and '--pipelines' option are mutually exclusive.` | `kedro airflow create` | One of them |
| A command hangs | A prompt (`kedro new`, `kedro skills install`), an `APIDataset` without timeout, or a server command | Sections 7.3, 4.2, 2.4 |

## 9. Autonomous-SDLC playbook

What an agent can do alone with this ecosystem, in which order, and which check proves each step. Sections 9.1 to 9.5 rest
on the facts above. Section 9.6 is a proposal.

### 9.1 Choose the dataset type

Ask in this order and stop at the first match:

1. Is there an entry in this project's catalog for the same kind of data? Copy its type and conventions.
2. Is it a core type of section 2.4? Use it.
3. Is it many files? Wrap the core type in `PartitionedDataset`, or in `IncrementalDataset` if only new files count.
4. Is there an experimental type? Use it only behind a pinned `kedro-datasets` version, and record why.
5. Is `pandas.GenericDataset`, `polars.EagerPolarsDataset` or `ibis.FileDataset` with a `file_format` enough?
6. Otherwise write a custom dataset in the project (section 2.9).

For tables: Parquet by default; Ibis over DuckDB when joins exceed memory; Delta when rows change and history matters; a
database server when several processes write.

Then check four properties before you commit to it:

| Question | Where |
|---|---|
| Does it support what the pipeline needs: save, versions, preview? | Section 2.4 |
| Is the engine library in the environment, and within upstream's version cap? | Section 2.2 |
| Will it run under this project's runner or executor? | `_SINGLE_PROCESS` in 2.3, DuckDB in 6.4 |
| Does it lose something on the orchestrator? | Section 3.6 |

### 9.2 Add or change a dataset safely

1. Before: record the versions, and save the current list of entries (`kedro catalog describe-datasets`).
2. Write a failing test first: build the catalog from configuration and load the new entry from a small fixture file.
3. Add the entry and, in the same change, the library.
4. Type check by full path, then the test, then one real load of a sample.
5. For an output: run the producing node twice. The second run shows `if_exists`, `append` and versioning mistakes.
6. After: compare the list of entries. Only the intended ones may differ.
7. Changing the type or path of an entry that others read is a contract change. Find its readers in the snapshot first.

### 9.3 Move a pipeline onto an orchestrator

1. Run it with `kedro run` on the target environment's configuration first. Do not debug two things at once.
2. List every dataset without a catalog entry and decide: persist it, or keep its nodes in one group.
3. Rename nodes and datasets that do not survive (section 3.7).
4. Look for the features that get lost on Dagster: `confirms=`, `validator:`, `after_pipeline_run(run_result)`,
   versioned entries, generator nodes, state in hook objects. Replace each, or keep that pipeline on `kedro run`.
5. Translate and validate without launching: `dg check defs` with `KEDRO_ENV` set, then `dg list defs --json`, and compare
   the job and asset names with the snapshot.
6. Launch one job on sample data, and compare its outputs with those of step 1.
7. Add the schedule last. Set time limits and retries in the orchestrator, not in nodes.

### 9.4 Wire the agent tooling

1. Install the skills that match the work: catalog, parameters, testing, explain. Pass `--ide`. Review the `AGENTS.md`
   diff, commit it, and record the package version.
2. Add project overrides **outside** the managed file, in a file of your own that the agent also reads. An override inside
   it blocks every later `kedro skills update`, as this repository shows (section 4.2).
3. Leave `kedro-mcp` out of an unattended loop, or use it only for a notebook conversion with a person present.
4. For anything about the project, call the inspection snapshot. For anything about a class, read the installed source,
   then the versioned docs page. `llms.txt` at `latest` may describe an unreleased version.

### 9.5 Checks before and after, as a script can run them

| When | Check | Reads as failed when |
|---|---|---|
| Before editing | `get_project_snapshot()` loads | It raises: the project was broken before you came |
| After a catalog edit | Every type resolves by full path; `DataCatalog.from_config` in a test | Any exception |
| After a pipeline edit | Snapshot again; compare nodes and datasets | An unexpected difference; a new dataset with no entry |
| After a node edit | Unit tests, then an in-memory pipeline test | Any test fails |
| Before a deploy | `validate_deployment_grouping` (1.8+); definitions validate | An error-level issue; a non-zero exit of `dg`, not of the wrapper |
| After a run | Row counts, schema, file times, checkpoint moved | Empty output, unchanged file, checkpoint not moved |
| After any tool install | `git status` | Files you did not expect, `pyproject.toml` changed by telemetry |

### 9.6 A labelled proposal: layers, loops and hand-offs

**Not from upstream.** This structure came with the request for this file and was corrected with what was verified above.
Adopt, change or drop it as a design decision.

Three layers of context, each with one owner:

| Layer | Carries | Proposed source | Correction |
|---|---|---|---|
| Rules | How we write Kedro here | `kedro-skills` plus the project's own overrides | |
| Facts about the project | Pipelines, nodes, datasets, parameters | The inspection snapshot | The original idea put `kedro-mcp` here. It cannot read a project |
| Facts about the libraries | Classes, arguments, errors | Installed source, this file, the versioned docs | |

Two loops:

- **Inner loop**, minutes, one change: section 9.2 or steps 3 to 5 of section 4.6. No network, no credentials, sample
  data. The agent may repeat it without asking.
- **Outer loop**, per feature: orient, plan, run the inner loops, translate for the orchestrator, review, hand over. It
  ends at a person. No Kedro tool governs or validates this loop; the checks of section 9.5 have to.

Hand-offs, if several agents share the work. Each file is small, and the receiver can check it:

| From | To | Artifact | Check on receipt |
|---|---|---|---|
| Planner | Builder | Named inputs, outputs, dataset types and tests | Every input exists in the snapshot |
| Builder | Tester | The change plus the snapshot before and after | The difference matches the plan |
| Tester | Deployer | Test results and sample outputs | Reproducible from the commit |
| Deployer | Reviewer | List of jobs and assets, grouping result, known losses (section 3.6) | Names match the snapshot |

In this repository, the station workflow in `AGENTS.md` decides who does what. Review stays separate from implementation.

## 10. Leads checked, and gaps

### 10.1 Leads checked

Claims that came with the request, each compared with a source.

| Claim | Verdict | What settles it |
|---|---|---|
| `kedro-mcp` starts with `uvx kedro-mcp@latest` | Confirmed | Upstream README |
| `kedro-mcp` gives structured prompts, among them `project_migration` | Partly | The prompts are `convert_notebook`, `migration`, `general_usage`. `project_migration` is a tool (`src/kedro_mcp/server.py`) |
| `kedro-mcp` offers validated scaffolding, schema introspection and governed execution | **Wrong** | It returns three static Markdown files |
| `kedro-skills` writes a canonical copy plus wrappers per agent | Confirmed | `kedro_skills/` 0.3.0 |
| Its main skill is `catalog-config` | Outdated | Renamed `kedro-catalog-config` in 0.3.0; seven skills ship |
| `kedro-datasets` has `llms.txt`, a page for LLMs and a JSON schema | Partly | The first two only at `latest`, 404 at `stable`. The schema exists in the repository, not in the wheel, and is no complete validator |
| `langfuse.PromptDataset`, `opik.TraceDataset`, `langchain.PromptDataset`, `chromadb.ChromaDBDataset`, `weaviate.WeaviateVectorStoreDataset`, `faiss.FAISSVectorStoreDataset` exist | Confirmed, with a condition | In 9.6.0, but **experimental**: they need the `kedro_datasets_experimental.` prefix |
| `IncrementalDataset` returns lazy loaders | **Wrong for every release** | Only on `main`; 9.6.0 and 10.0.0 return data |
| Starters `support-agent-langgraph`, `astro-airflow-iris`, `databricks-iris` | Confirmed | `kedro/framework/cli/starters.py` |
| Starters `standalone-datacatalog`, `spaceflights-pandas-viz`, `spaceflights-pyspark-viz` | **Wrong** | Removed or archived (section 7.1) |
| Deployment guides for Airflow, SageMaker, Dask, Databricks, Kubeflow | Partly | All five pages exist. SageMaker and Kubeflow only point to third-party plugins |
| An upstream article on reflection in Kedro agent systems | Unverified | No article of that title on kedro.org. The site lists a July 2026 video, "Reflection Hub", and a demo on a reusable reflection system |
| `mckinsey/agents-at-scale-ark` is an agent runtime to build on | Partly | The repository exists: a Kubernetes runtime that declares agents as custom resources, with MCP and A2A. No Kedro integration was found in what was read |
| `mckinsey/agents-at-scale-marketplace` | Confirmed | Exists; Helm charts for that runtime |

### 10.2 Gaps

Unverified, because nothing was run:

- Every **[inferred]** statement. The most important ones to test before you rely on them: the lost `--env` of the
  Dagster scaffold, `confirms=` and `validator:` under Dagster, versioned saves in one Dagster process, transcoded names,
  the shared Airflow `dag_id`, and which Ibis paths survive DuckDB 2.
- `kedro-datasets`' plotly types with plotly 7, and any other engine library that is newer than upstream's cap.
- `kedro-mcp` with FastMCP 4, and whether its start-up line disturbs a client.
- Opening a DuckDB 2 database file with DuckDB 1.x, and two connections with different settings in one process.

Not stated by upstream:

- When `IncrementalDataset`'s lazy loading, the kedro-dagster fixes and an official OpenLineage plugin will be released.
- Which Ibis release will support DuckDB 2.

Read only by signature: Spark, Databricks, Snowflake, Redis, geospatial and model datasets, and most experimental types.
Open those classes before you use them.

## 11. How to refresh this snapshot

Do not rewrite the body. Add a dated addendum at the end, name the facts it replaces, and mark them.

Source ranking, best first: the installed source; a read-only command in the right environment; upstream's code at the
installed tag; upstream's docs at that version; this file; a model's memory.

| Trigger | Re-check |
|---|---|
| `kedro-datasets` moves to 10.x or later | Sections 2.4 to 2.10; the JSON schema; whether `stable` now serves `llms.txt` |
| The first release after 10.0.0 | `IncrementalDataset.load()`; Python 3.10; every consumer node |
| `ibis-framework` 13, or any DuckDB move | Section 6.1, all rows, with a real append and upsert |
| `kedro-dagster` after 0.8.1 | Sections 3.2, 3.3, 3.6, 3.8 |
| `kedro` moves above 1.6.0 | `validate_deployment_grouping`, telemetry, the template without `requirements.txt` |
| `kedro-skills` after 0.3.0 | Skill list, `update` behaviour, this repository's overrides |
| `kedro-mcp` shows any release | All of section 4.1 |

Commands that rebuild the version table. All are read-only:

```bash
E=.pixi/envs/pyforge-atlas/bin/python
$E -c "from importlib.metadata import version as v; \
print({p: v(p) for p in ('kedro','kedro-datasets','kedro-dagster','kedro-skills','ibis-framework','duckdb')})"
$E -c "import duckdb; print(hasattr(duckdb.DuckDBPyConnection, 'fetch_arrow_table'))"   # False: section 6.1 applies
KEDRO_DISABLE_TELEMETRY=1 .pixi/envs/pyforge-atlas/bin/kedro skills list
gh release list --repo kedro-org/kedro-plugins --limit 10          # and stateful-y/kedro-dagster, kedro-org/kedro-skills
```
