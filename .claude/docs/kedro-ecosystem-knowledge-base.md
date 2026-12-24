# Kedro ecosystem knowledge base (datasets, plugins, orchestrators, agent tooling)

Captured 2026-12-24 from the packages themselves and upstream's primary sources (section 0.3 lists each), on the
operator's request for a knowledge base that lets an AI coding agent do Kedro pipeline work with little human help.

**This page describes one set of versions: the newest that conda-forge offered on 2026-12-24** (section 0.1).

Scope: `kedro-datasets`, `kedro-airflow`, `kedro-docker`, `kedro-telemetry`, `kedro-dagster`, `kedro-mcp`,
`kedro-skills`, the starters, and how Kedro meets orchestrators, DuckDB, Ibis, MLflow and OpenLineage. Three sibling
files beside this one cover the rest:

- The Kedro framework itself (config, catalog, runners, sessions, hooks): `kedro-knowledge-base.md`.
- Kedro-Viz: `kedro-viz-knowledge-base.md`.
- Vizro: `vizro-knowledge-base.md`.

This is a dated snapshot of one version of each package. When a newer one reaches conda-forge the page is rewritten
for it (section 12); it never carries two descriptions. Agents: read
section 1 first. For an error message, go to section 8. For a task, go to section 9.

## 0. Versions, coverage and marks

### 0.1 Versions

The **reference environment** is one conda-forge solve of the newest versions on Python 3.14.11. Everything marked [obs]
was observed in it.

| Package | Version | In the reference environment | Notes |
|---|---|---|---|
| `kedro` | 1.9.0 | yes | Needs Python 3.11 or newer |
| `kedro-datasets` | 9.6.0 | yes | |
| `kedro-dagster` | 0.8.1 | yes | Python below 3.15; known defects in section 3.8 |
| `kedro-skills` | 0.3.0 | yes | Seven skills; Python below 3.15 |
| `kedro-telemetry` | 0.9.0 | yes | |
| `kedro-mcp` | 0.1.2 | yes | **Does not start there** (section 4.1) |
| `dagster`, `dagster-dg-cli`, `dagster-webserver` | 1.13.35 | yes | |
| `ibis-framework` | 12.0.0 | yes | Does not support DuckDB 2 (section 6.1) |
| `duckdb` (`python-duckdb`) | 2.0.1 | yes | |
| `pandas` | 2.3.3 | yes | The solve was asked for `pandas <3`. conda-forge has 3.1.2, and `kedro-datasets` supports pandas 3 |
| `kedro-airflow` | 0.11.0 | no | Read at its upstream tag |
| `kedro-docker` | 0.7.0 | no | Read at its upstream tag |
| `kedro-mlflow` | 1.0.2 | no | Read at its upstream tag. Unusable with this Kedro (section 5.2) |
| `openlineage-python` | 1.56.0 | no | |

This repository's atlas environments (`pyforge-atlas`, `pyforge-container`, `pyforge-foundry-full` and `pyforge-foundry-full-stack`) hold in
the lock the versions this page describes: `kedro` 1.9.0, `kedro-datasets` 9.6.0, `kedro-dagster` 0.8.1,
`kedro-telemetry` 0.9.0 and `kedro-viz` 12.6.0. Two differ: `dagster` is 1.13.28 (section 11.3 says why) and `pandas`
is 3.0.6, where this page was verified on 2.3.3.

### 0.2 Combinations that do not work

Read from package metadata. No solve was run for this table, and only the import failure of `kedro-mcp` was observed.

| Combination | What happens | Way out |
|---|---|---|
| `ibis-framework` 12.0.0 with `duckdb` 2.x | Solves. Appends, upserts and `exists()` fail at run time | Pin `python-duckdb <2` (section 6.1) |
| `kedro-docker` 0.7.0 with `kedro` 1.9.0 | conda-forge's build asks for `click <8.2.0`; Kedro asks for `click >=8.2`. No solution | Upstream's own metadata has no `click` limit: install it with pip, or write the Dockerfile yourself |
| `kedro-mcp` 0.1.2 with `fastmcp` 3.2 or newer | Solves. The server fails on import [obs with 4.2.11] | `fastmcp` 3.1 at most, in an environment of its own (section 4.1) |
| `kedro-mcp` with a working `fastmcp`, and `vizro-mcp` 0.1.5 | `fastmcp` 3.1.0 needs `mcp <2`; `vizro-mcp` needs `mcp >=2`. No solution | Two environments |
| `kedro-mlflow` 1.0.2 with `kedro` 1.2 or newer | Solves. Every `kedro run` fails with `KeyError: 'pipeline_name'` | No fixed version on conda-forge (section 5.2) |
| `kedro-mlflow` 1.0.2 with the `mlflow` extra of `kedro-dagster` | One needs `mlflow <3`, the other `mlflow >=3.16`. No solution | None on conda-forge |

### 0.3 What was read

| Source | What | Extent |
|---|---|---|
| `kedro_dagster/` | `translator`, `kedro`, `catalog`, `nodes`, `pipelines`, `dagster`, `factory`, `utils`, `datasets/`, `cli/`, `config/models`, `templates/` | Whole; `logging.py` names only |
| `kedro_skills/`, `kedro_mcp/`, `kedro_telemetry/` | Every module, all seven `SKILL.md`, the three guidance files | Whole |
| `kedro_datasets/` | `partitions/`, `ibis/`, `pandas/sql_dataset`, `pandas/parquet_dataset`, `pandas/deltatable_dataset`, `api/`, `spark/spark_dataset_v2`, `huggingface/_base`, `_utils/connection_mixin`, `_utils/security` | Whole or nearly whole |
| `kedro_datasets/` | Every other module | Constructor signatures, defaults and raise sites by a script; `load`/`save` bodies read for about ten more |
| `kedro_datasets_experimental/` | `vectorstore_base/` whole; every class signature and raise site by a script; class docstrings of ten | Part |
| `kedro/` | `io/core.py` type resolution and versioning, `framework/session/session.py` (creation and `run`), `framework/cli/starters.py`, `inspection/grouping.py`, `ipython/__init__.py`, `runner/task.py` | Part |
| `kedro-org/kedro-plugins` | `RELEASE.md` of the four plugins; `kedro-airflow` 0.11.0 and `kedro-docker` 0.7.0 plugin code, templates and READMEs; `kedro-datasets` contribution guide and catalog JSON schema. README and release notes of `kedro-org/kedro-mcp` and `kedro-org/kedro-skills` | As stated |
| `stateful-y/kedro-dagster` | v0.8.1 docs: architecture, concepts, data flow, hooks, how-to pages, CLI, configuration, security, migration; changelog; difference `v0.8.1...main` | Nearly whole |
| `kedro-org/kedro` 1.9.0 docs | Deployment index, distributed, node grouping, Dagster, Kubeflow, SageMaker, Azure, Vertex AI pages whole; Airflow, Argo, Prefect, Step Functions, Batch, EMR, Databricks, Dask in part; MCP and skills pages; partitioned datasets (2 pages); custom dataset; starters; tools. File tree and READMEs of `kedro-org/kedro-starters` 1.9.0 | As stated |
| `Galileo-Galilei/kedro-mlflow` 1.0.2 | Hook, CLI, `mlflow.yml` template, dataset exports, `pyproject.toml`; later release notes | Part |
| `ibis/backends/duckdb/`, `ibis-project/ibis` | Read, write, create, attach and Arrow paths; issues and pull requests on DuckDB 2 and DuckLake | Part |
| docs.kedro.org, duckdb.org, ducklake.select, kedro.org | `llms.txt` files, "for LLMs" pages, concurrency page, DuckLake introduction, "What's new" | Part |
| This repository | `src/shared/packages/pyforge-atlas/` catalog, `dagster.yml`, `orchestration/definitions.py`, `duckdb_writer.py`, `admission.py` (part), skill files, `pixi.toml` tasks | Part |

Not read: `kedro_datasets_experimental/tests`, `kedro_datasets_benchmarks` beyond its header, Dagster's own source, the
documentation of `kedro-kubeflow`, `kedro-sagemaker`, `kedro-azureml`, `kedro-vertexai` and `kedro-databricks`, and the
source of `mlflow` and `openlineage`.

No pipeline, Dagster run, server, test or detector ran for this page. What ran: `--help` screens, `python -c` one-liners
that read versions and signatures, that resolved dataset type strings, and that built dataset and config objects without
loading or saving; and the console script of `kedro-mcp`, which stopped on import.

### 0.4 Marks

- No mark: read in the source of the version in section 0.1, or in the source cited beside it.
- **[obs]**: observed on 2026-12-24 by one of the read-only commands above.
- **[inferred]**: follows from reading the code, but nobody ran it for this file.
- **[docs differ]**: upstream's documentation says something else; the code is what is stated here.
- **[main]**: on upstream's `main` branch, in no release yet.
- "not stated": upstream is silent. "unverified": not checked here.

Citations: `<package>/<module path>:<symbol>` is source under `<env>/site-packages/`. An upstream path is given with its
tag. `src/shared/…` is this repository.

## 1. Operating card for agents

### 1.1 Which tool for which job

| Job | Reach for | Not for that |
|---|---|---|
| Read or write a file, table or API in a pipeline | A `kedro-datasets` type in `conf/<env>/catalog.yml` | I/O inside a node |
| Many files of one kind in a folder | `partitions.PartitionedDataset` | A loop over paths in a node |
| Only the files that arrived since the last run | `partitions.IncrementalDataset` plus `confirms=` on a node, run by a Kedro runner | The same under `kedro-dagster` (section 3.6: `confirms` is ignored) [inferred] |
| Query with DuckDB, keep data in the engine | `ibis.TableDataset`, `ibis.FileDataset` | `pandas.SQLTableDataset` for large tables |
| Know what a project contains, without running it | `kedro.inspection.get_project_snapshot()` (framework file) | `kedro-mcp`: it cannot see a project |
| Kedro conventions in the agent's context | `kedro-skills` | |
| Convert a notebook, or migrate 0.19 to 1.x, step by step | The guidance files inside `kedro-mcp`, read from disk (section 4.1) | Anything that should happen without approval stops |
| Schedule, retry and observe on Dagster | `kedro-dagster` | |
| An Airflow DAG file | `kedro-airflow` | Airflow 2 (needs Airflow 3) |
| A container image | Your own Dockerfile, or `kedro-docker` installed with pip (section 0.2) | `kedro-docker` on a host without a Docker daemon: every subcommand needs one |
| Experiment tracking, model registry | `mlflow` called from your own hook | `kedro-mlflow` 1.0.2: breaks `kedro run` (section 5.2). `tracking.*` datasets do not exist |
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
   `ignore` and `exists()` use (section 6.1), and that pair is what a fresh solve gives you. Pin `python-duckdb <2`, or
   use `mode: overwrite` only, until an Ibis release supports DuckDB 2.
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
4. Run `validate_deployment_grouping` with the catalog of the environment you deploy with (section 3.1).
5. Dagster: section 3.2. Airflow: section 3.9. Container: section 3.10. Others: section 3.11.

### 1.5 Ask the Kedro MCP server

You cannot, in a fresh environment: `kedro-mcp` 0.1.2 fails on import with the `fastmcp` that conda-forge solves for it
[obs]. You lose little: it only returns three Markdown guides, which you can read from the package folder. It cannot
inspect a project, run a pipeline or validate a catalog (section 4.1).

### 1.6 Install and use the Kedro agent skills

```bash
kedro skills list
kedro skills install kedro-catalog-config --ide claude    # always pass --ide: without it the command prompts
kedro skills install --all --ide claude,cursor            # --all never prompts
git status --short                                        # read what was written; a refusal still exits 0
```

### 1.7 Do

- Read exit codes with suspicion: `kedro skills install`, `kedro skills update`, `kedro dagster init` and every
  `kedro dagster <dg command>` can fail or refuse and still exit 0 (sections 3.3 and 4.2). Check the files or the
  output.
- Set `KEDRO_DISABLE_TELEMETRY=1` in automation. Without it, a command inside a project may **write to
  `pyproject.toml`** (section 3.12).
- Set `load_args: {timeout: [5, 60]}` on every `api.APIDataset` that uses `GET`. No default applies to `GET`.
- Pin `kedro-datasets` by major version. Every recent major changed behaviour that a catalog depends on.

### 1.8 Do not

- Do not write `CSVDataSet`, `kedro.extras.datasets.*`, `tracking.MetricsDataset`, `matplotlib.MatplotlibWriter`,
  `langfuse.LangfusePromptDataset` or `ibis.SQLDataset`. None of them exists.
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
- a major upgrade of `kedro-datasets` changes what a node receives (section 10);
- the DuckDB pin has to move for the whole environment.

## 2. kedro-datasets in depth

### 2.1 How a catalog `type:` string resolves

Source: `kedro/io/core.py:parse_dataset_definition`.

1. `_DEFAULT_PACKAGES = ["kedro.io.", "kedro_datasets.", ""]`. Each prefix is put before the string in that order, and
   the first class that loads wins. So `MemoryDataset`, `pandas.CSVDataset`, `kedro_datasets.pandas.CSVDataset` and
   `my_package.datasets.MyDataset` all work.
2. `kedro_datasets_experimental.` is **not** in the list. An experimental type needs its full path.
3. A string that starts or ends with a dot is refused. A class that does not extend `AbstractDataset` is refused.
4. `versioned: true` becomes a constructor argument `version=Version(load, save)`. A dataset whose constructor has no
   `version` parameter then fails. A literal `version:` key is removed with a warning.
5. Every other key goes to the constructor unchanged.

**The error you see is the error of the last prefix tried**, which is the bare string. That makes a missing library look
like a typo. Observed in the reference environment, which has no `deltalake`, `pyspark` or `pandas-gbq`:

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
`Class '<type>' not found, is this a typo?` as the usual text. That text is only a fallback when no other message
exists, and none of the cases above produced it [docs differ].

### 2.2 The extras model

- One extra per dataset: `<group>-<class in lowercase>`, for example `kedro-datasets[pandas-parquetdataset]`. The bare
  group name installs the whole group (`kedro_datasets-9.6.0.dist-info/METADATA`).
- Experimental datasets live in the **same distribution**. Their extras mostly follow the same pattern, with exceptions:
  `chromadb-dataset`, `weaviate-dataset`, `faiss-dataset`, `prophet-dataset`, `pytorch-dataset`,
  `darts-torch-model-dataset`, `feast`, `mlrun`. `experimental` installs the lot.
- **conda has no extras.** The conda-forge package `kedro-datasets` depends only on `kedro`, `lazy_loader`,
  `backports.strenum` and Python, and declares no constraints. You add each engine library yourself, and **nothing
  enforces upstream's version caps**. Example: upstream's extra caps `plotly <6.0`; a fresh solve brings `plotly` 7.3.0.
  Whether the plotly datasets work with it is unverified.
- Spark is special. `spark-<dataset>` extras do not install PySpark. `spark-local` does. `spark` is `spark-local` plus
  `spark-s3`; `spark-cloud` adds the three cloud filesystems. The import error text also names a `spark-connect` extra
  (`kedro_datasets/_utils/spark_utils.py:get_spark`), which the package metadata does not define.
- `pandas-sqlquerydataset` pulls `pyodbc`; `pandas-sqltabledataset` does not. Neither installs a PostgreSQL driver.
- Python 3.14: `tensorflow` is excluded by marker, and `geopandas` loses `fiona`. The 9.4.0 release notes name
  `tensorflow.TensorFlowModelDataset` and `geopandas.GenericDataset` as the two types not compatible with 3.14.

What resolves in the reference environment [obs]: `api`, `email`, `ibis` (both), `json`, `networkx` (all three),
`pandas` except Delta and BigQuery, `partitions` (both), `pickle`, `plotly` (all three), `text`, `yaml`. Everything else
in section 2.4 needs a library that is not there. So does every experimental type except `langfuse.TraceDataset` and
`safetensors.SafetensorsDataset`, which import theirs only when used.

### 2.3 Arguments that most file datasets share

"Common set" in the tables below means: `filepath`, `load_args`, `save_args`, `version`, `credentials`, `fs_args`,
`metadata`, all keyword-only.

| Argument | Behaviour |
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

### 2.4 Every dataset

"V" says whether `versioned: true` works. "Pv" says whether the class has `preview()`, which Kedro-Viz and
`kedro-dagster` call. Signatures come from a script that read each constructor.

#### pandas

| Type | Constructor beyond the common set | V | Pv | Extra | Limits and traps |
|---|---|---|---|---|---|
| `pandas.CSVDataset` | | yes | rows | `pandas-csvdataset` | Saves with `index: false` by default |
| `pandas.ParquetDataset` | | yes | rows | `pandas-parquetdataset` | Loads a folder, but refuses to save to one. Refuses `save_args.partition_cols` |
| `pandas.ExcelDataset` | `engine="openpyxl"` | yes | rows | `pandas-exceldataset` | Several sheets as a dict. `save_args.writer` goes to `ExcelWriter`. Append mode excludes versioning. `preview()` fails when the file loads as several sheets |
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
| `polars.CSVDataset` | | yes | rows | `polars-csvdataset` | Passes `rechunk: true` by default, which upstream's release notes list as a problem with Polars 2 |
| `polars.EagerPolarsDataset` | `file_format` (required) | yes | rows | `polars-eagerpolarsdataset` | Buffers the whole file in memory on save. `file_format: delta` does not work, and Excel through `fastexcel` has a known fault (upstream's later release notes) |
| `polars.LazyPolarsDataset` | `file_format` (required; `csv` or `parquet` only) | yes | no | `polars-lazypolarsdataset` | Load returns a `LazyFrame`; save collects it. Remote paths go through PyArrow |
| `ibis.TableDataset` | `table_name`, `database`, `connection`, `credentials`, `load_args`, `save_args`, `metadata` | no | no | `ibis-<backend>` | Section 6 |
| `ibis.FileDataset` | `filepath`, `file_format="parquet"`, `table_name`, `connection`, `credentials`, `load_args`, `save_args`, `fs_args`, `version`, `metadata` | yes | no | `ibis-<backend>` | Section 6. `credentials` go to the **connection**, not to the filesystem |
| `dask.CSVDataset`, `dask.ParquetDataset` | common set without `version` | no | no | `dask-csvdataset`, `dask-parquetdataset` | Upstream leaves the Dask code out of its coverage gate because Dask does not support pandas 3 yet (`pyproject.toml` at 9.6.0) |

#### Spark, Databricks, Snowflake

| Type | Constructor | V | Extra | Limits and traps |
|---|---|---|---|---|
| `spark.SparkDataset` | common set without `fs_args`, plus `file_format="parquet"` | yes | `spark-sparkdataset` | For `delta`, only the simple write modes. The module imports `hdfs` and `s3fs` at load, so it fails without them even for local files; `SparkDatasetV2` does not |
| `spark.SparkDatasetV2` | the same | yes | `spark-sparkdataset` | Accepts pandas on save and converts it. Uses Databricks Connect only when `DATABRICKS_HOST` **and** `DATABRICKS_TOKEN` are set, always serverless; on failure it falls back to a local session with a debug line only |
| `spark.DeltaTableDataset` | `filepath`, `metadata` | no | `spark-deltatabledataset` | Load only: returns a `DeltaTable` for a merge inside the node |
| `spark.SparkHiveDataset` | `database`, `table`, `write_mode="errorifexists"`, `table_pk`, `save_args`, `metadata` | no | `spark-sparkhivedataset` | `upsert` needs `table_pk` and a checkpoint directory |
| `spark.SparkJDBCDataset` | `table`, `url`, `credentials`, `load_args`, `save_args`, `metadata` | no | `spark-sparkjdbcdataset` | `url` may sit in the credentials. No argument for a query |
| `spark.SparkStreamingDataset` | `filepath`, `file_format`, `load_args`, `save_args`, `metadata` | no | `spark-sparkstreamingdataset` | |
| `spark.GBQQueryDataset` | `materialization_dataset`, `sql` or `filepath`, `materialization_project`, `load_args`, `fs_args`, `bq_credentials`, `fs_credentials`, `metadata` | no | none: install the connector yourself | Load only |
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
  `POST` only. The defaults (`timeout: 60`, `chunk_size: 100`, `send_individually: false`) apply to saves only. **A
  `GET` has no timeout unless you set `load_args.timeout`.** An unattended run can hang on it.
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
| `tensorflow.TensorFlowModelDataset` | common set | yes | no | `tensorflow-tensorflowmodeldataset` | `safe_mode: true` by default. Not on Python 3.14 |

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
- `load()` clears its cache and scans the folder again **on every call**. Upstream's concept page still says that
  several nodes always receive the same dictionary [docs differ]. Two nodes of one run can see different files if
  something writes to the folder between them.
- A save writes partition by partition in sorted order. A failure in the middle leaves the earlier ones written.
- A value that is itself a callable object, such as some models, is **called** on save. Set `save_lazily: false`.
- With lazy saving, the partition is computed after the node returned. An error there is a dataset save error, and
  `after_node_run` hooks have already run. Lambdas made in a loop need their loop variable bound as a default argument.
- An ID that would leave the folder (`../x`) raises
  `DatasetError: Path '<id>' resolves to '<path>' which is outside the dataset directory '<base>'.` A leading separator
  (`/2020/01`) is stripped.
- Versioning. The outer dataset takes no `version`, so `versioned: true` on the entry itself fails. On the **inner**
  dataset, upstream's docs and the docstring promise a `DatasetError`, but the code accepts it and lists versioned
  partitions [obs, docs differ]. Treat that combination as undocumented.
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

Differences from `PartitionedDataset`:

- `load()` returns **the data itself**, loaded eagerly: every new partition is in memory at once.
- An empty result is `{}`, not an error. A node must accept an empty dictionary.

`checkpoint:` forms:

| YAML | Effect |
|---|---|
| absent | Default file inside `path` |
| `checkpoint: "2026-01-01/data.csv"` | Short for `force_checkpoint`: ignores the file, starts after that ID |
| `checkpoint: ""` | Loads everything, every run |
| `checkpoint: {filepath: <path>/CHECKPOINT_x}` | One checkpoint per consumer |
| `checkpoint: {comparison_func: my_pkg.mod.func}` | A function of two strings that returns a bool |
| `checkpoint: {versioned: true}` | Refused |

- **The checkpoint must lie inside `path`.** Upstream's how-to page still shows a checkpoint in another bucket for a
  read-only source; the constructor raises
  `Checkpoint filepath '…' resolves to '…' which is outside the dataset directory '…'` [obs, docs differ]. For a
  read-only source, copy the partitions first or write a custom dataset.
- That check does not catch everything. With a **local** `path`, a checkpoint such as `gcs://bucket/CHECKPOINT` is taken
  for a relative path and accepted [obs].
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
  `connect_args` therefore leaks from one entry to the other. Upstream issue 1609 is open. Workaround: make the URLs
  differ.
- `SQLTableDataset` saves with `index: false`. pandas' own `if_exists` default is `fail`, so the second run of a plain
  entry fails. Choose `replace` or `append` on purpose.
- `SQLTableDataset.preview()` ignores `load_args.schema`.
- `SQLQueryDataset` is load only. Exactly one of `sql` and `filepath`. `execution_options: {stream_results: true}` with
  `load_args: {chunksize: 1000}` returns an iterator of frames, not a frame.
- For MSSQL, `load_args.params` must be a list; ISO dates in it are rewritten to the format the driver wants.
- `ibis.TableDataset` accepts any Ibis backend and keeps the work in the database. It is the better choice for joins and
  aggregations. There is no `ibis.SQLDataset`; upstream issue 1192 asks for one.

### 2.8 The experimental package

`kedro_datasets_experimental` ships in the same wheel. Upstream's contribution guide says such datasets are **not**
maintained by the technical steering committee, need docstrings but not full documentation, and need not run in CI. They
may change or go in any release without a deprecation cycle (`CONTRIBUTING.md` at 9.6.0; "for LLMs" page on `main`).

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
| `netcdf.NetCDFDataset`, `rioxarray.GeoTIFFDataset`, `video.VideoDataset`, `pypdf.PDFDataset`, `prophet.ProphetModelDataset`, `darts.DartsTorchModelDataset` | File formats | `NetCDFDataset` takes no `versioned` |

Vector stores share one contract (`kedro_datasets_experimental/vectorstore_base/vector_store_handle.py`): `load()`
returns a handle with `add`, `search`, `delete`, `describe`, `raw_client`, `close`. The dataset's `save()` always
raises, and `exists()` is always false. Use the handle as a context manager inside one node, and do not pass it to
another.

**Copying an example from a docstring can fail.** The YAML examples of the FAISS, Weaviate and Polars database classes
use the short type (`faiss.FAISSVectorStoreDataset`), which does not resolve.

### 2.9 Writing or contributing a dataset

For your own project, extend `kedro.io.AbstractDataset` or `AbstractVersionedDataset`, implement public `load`, `save`
and `_describe`, plus `_exists` if anything should ask. The framework file has the class contract. Rules that follow
from the code above:

- Accept `metadata` and store it as `self.metadata`, or Kedro-Viz layers and Dagster descriptions cannot be set.
- Make `_describe()` free of secrets: `kedro-dagster` turns every key of it into IO manager configuration that its UI
  shows (section 3.4).

To contribute upstream (`kedro-datasets/CONTRIBUTING.md` on `main`): put the class in `kedro_datasets_experimental`
first; sign off every commit; title the pull request in Conventional Commits form with scope `(datasets)`; add a page,
an index row and a navigation entry; run `python -m kedro_datasets._generate_catalog_schema`. A **core** dataset also
needs full documentation, working doctests, 100% test coverage, CI, all supported Python versions and three operating
systems, and a committee that will maintain it. Promotion and demotion each need half of the committee.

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

Check before you deploy (`kedro/inspection/grouping.py:validate_deployment_grouping`):

```python
from kedro.inspection import validate_deployment_grouping

result = validate_deployment_grouping(pipelines["__default__"], catalog, group_by=None)  # None: one task per node
result.raise_if_failed()        # raises DeploymentGroupingError; result.to_dict() is ready for JSON
```

The default is `group_by="namespace"`. It reads configuration only: no data is loaded and no dataset class is imported.
`get_project_snapshot(group_by=…)` lists the same groups per pipeline, each with its inputs, outputs and dependencies.

| Code | Severity | Meaning |
|---|---|---|
| `ephemeral_boundary` | error | A dataset passed between groups lives only in memory |
| `group_cycle` | error | Groups depend on each other in a loop |
| `invalid_grouping` | error | A grouping you passed leaves out, repeats or misnames a node |
| `local_boundary` | warning | The dataset is on local disk. Databricks paths such as `/dbfs/` and `/Volumes/` do not count as local |
| `single_node_groups` | info | Nothing to change |

It checks only datasets that cross groups: pipeline inputs and final outputs on local paths go unreported.

### 3.2 kedro-dagster: the shortest correct setup

`kedro-dagster` is maintained by stateful-y, not by the Kedro organisation. Kedro's own documentation points to it.

1. `pip install kedro-dagster` or the conda package. It pulls `dagster`, `dagster-webserver` and `dagster-dg-cli`.
2. `kedro dagster init --env base`. It writes three files: `conf/<env>/dagster.yml`, `src/<package>/definitions.py` and
   `dg.toml`.
3. **Edit `definitions.py`.** The template hard-codes `KedroProjectTranslator(env="local")`.
   `kedro dagster dev -e production` only sets `KEDRO_ENV` for the child process, and an explicit `env` wins over
   `KEDRO_ENV` (`kedro/framework/session/session.py:KedroSession.create`). So `--env` has **no effect** on a scaffolded
   project [inferred, docs differ]. Upstream's example project and this repository both write:

   ```python
   translator = KedroProjectTranslator(env=os.getenv("KEDRO_ENV", "local"))
   ```

4. **Edit `dagster.yml`.** The scaffold ships a daily schedule at midnight and a rotating log file. Remove what you do
   not want.
5. `kedro dagster check defs` loads and validates the definitions without running anything. Read its text: the exit code
   is lost (section 3.3). Or run `dg check defs` directly, whose documented exit code is 1 on errors.
6. `kedro dagster list defs --json` shows assets, jobs, schedules and sensors.
7. `kedro dagster launch --job <env>__<job>` runs one job. `kedro dagster dev` starts the UI and does not return.

### 3.3 Commands

| Command | Does | Options |
|---|---|---|
| `kedro dagster init` | Writes the three files | `--env/-e` (default `base`, though its help says `local`), `--force/-f`, `--silent/-s` |
| `kedro dagster list-patterns` | Lists `jobs:` keys that contain `{placeholder}` | `--env/-e` (default `local`) |
| `kedro dagster resolve-patterns` | Shows the concrete jobs that the factories produce, without building Dagster objects | `--env/-e` |
| `kedro dagster <dg command>` | Runs `dg <command>` in the project folder with `KEDRO_ENV` set | `--env/-e` plus the `dg` options |

The wrapped commands are `api`, `check`, `dev`, `labs`, `launch`, `list`, `plus`, `scaffold` and `utils` [obs]. It is
`list defs`, two words. Upstream's CLI reference and two guides write `list-defs`, which does not exist [docs differ].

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
| Namespace | Asset group, nested with `/` | Without a namespace, the name of the pipeline. A pipeline that is registered by hand but not found by `find_pipelines()` gives group `__none__` |
| `metadata.description`, `metadata.group_name` | Asset description and group | Other `metadata` keys become asset metadata |
| `preview()` | Asset metadata `kedro_dataset_preview` | **Runs after every save and reads the data back.** Switch it off per dataset with `metadata: {kedro-viz: {preview: false}}` |
| `dataset._describe()` | IO manager configuration | Shown in the UI: keep secrets out of it |

### 3.5 `dagster.yml`: every key

Read from `kedro_dagster/config/models.py`. The file is found by the patterns `dagster*`, `dagster*/**`, `**/dagster*`.
Unknown keys are refused at the top level, in jobs, in pipelines, in loggers and in executors. They are **ignored in
silence** in schedules (`timezone:` instead of `execution_timezone:` has no effect [obs]) and in the nested `cluster:`
and `*_k8s_config:` blocks. A missing file logs "Default configuration will be used", and then the translation fails,
because the default has no jobs.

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
- A job without an executor uses the default of `definitions.py`, which the scaffold sets to two processes. One upstream
  page says in-process [docs differ].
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
| `on_pipeline_error` | Broken (section 3.8) | Does not fire |

The dataset hooks are found by op name, and an asset's op is called `<node>_asset`, so no asset execution matches
(`kedro_dagster/catalog.py:ConfigurableDatasetIOManager`, `nodes.py:create_asset`) [inferred]. Upstream's guides
contradict each other on this point [docs differ].

Not carried at all:

- **`confirms=`**. Only Kedro's runner confirms. An `IncrementalDataset` under `kedro-dagster` never moves its
  checkpoint, so every run reprocesses every partition [inferred]. Confirm inside a hook or a node, or run that pipeline
  with `kedro run`.
- **Catalog validators** (`validator:` in an entry). They are applied by `DataCatalog`, which the IO managers bypass. A
  dataset with a validator is not validated on this plane [inferred]. Validate inside the node.
- **`after_pipeline_run(run_result=…)`**. The plugin passes `run_results`, a name the hook specification does not have.
  A hook that declares `run_result` makes pluggy raise `HookCallError: hook call must provide argument 'run_result'`.
  Declare only `run_params`, `pipeline` and `catalog` in such hooks. The same call is still on `main`.
- **Kedro's run id per run.** The session is created when the definitions load, and its id is given to every hook as
  `run_id`. It is not the Dagster run id, which only appears in log lines. All jobs started from one loaded process
  share one Kedro id; a step that runs in its own process imports the module again and gets another one [inferred]. Use
  `context.run_id` or a Dagster tag as the key of any record you keep.
- **Versioned datasets** take their save version from the same session. A second save in one process hits
  `Save path '…' must not exist if versioning is enabled` [inferred]. Prefer unversioned entries plus Dagster's
  materialisation history.
- **The keys of `run_params`.** Kedro passes `pipeline_names`, `namespaces` and `only_missing_outputs`. The plugin
  passes `pipeline_name` and `node_namespaces`, and no third key
  (`kedro_dagster/kedro.py:KedroRunTranslator.to_dagster`, against
  `kedro/framework/session/session.py:KedroSession.run`). A hook that reads `run_params["pipeline_names"]` gets a
  `KeyError` on this plane. Read both with `.get()`.
- `load_versions`, `runtime_params` and `runner` are always `None` in `run_params`; Kedro itself puts the runner's class
  name there. Parameters changed in the launchpad reach the node, not the hooks' `run_params`.
- Generator nodes: Kedro's runner saves chunk by chunk; here the generator object itself would go to the dataset
  [inferred].
- Retries, timeouts and concurrency limits: Dagster settings that you add yourself. This repository rebuilds the graph
  for that, in `src/shared/packages/pyforge-atlas/src/pyforge/atlas/orchestration/definitions.py`.

**State held in a hook object** survives only inside one process. This repository's admission locks are taken in
`before_pipeline_run`; under a multiprocess executor that op's process ends before the first node starts, and the lock
with it. Its `conf/base/dagster.yml` therefore pins `in_process` and says why.

MLflow: with `kedro-mlflow` and `dagster-mlflow` installed, the plugin adds an `mlflow` resource and writes the
experiment id, run id and URL into logs, run tags and asset metadata. Its `mlflow` extra asks for `mlflow >=3.16`, which
no `kedro-mlflow` on conda-forge accepts (section 0.2).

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

- The argument is **`partition_mapping`**. The docstring and guide write `partition_mappings`, which fails with
  `got an unexpected keyword argument 'partition_mappings'. Did you mean 'partition_mapping'?` [obs]. **[main]**
  corrects the docstring.
- Only `StaticPartitionsDefinition`, `StaticPartitionMapping` and `IdentityPartitionMapping`. For a time window or a
  dynamic partition the dataset cannot be built:
  `Partition definition type 'DailyPartitionsDefinition' is not supported.` [obs]. One upstream page lists time-based
  and dynamic partitioning as available [docs differ].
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

### 3.8 Known defects of kedro-dagster 0.8.1

| Defect | Evidence | State |
|---|---|---|
| `on_pipeline_error` never reaches your hooks: the sensor looks for a resource that Dagster does not provide, and then calls a string as if it were a class | `kedro_dagster/kedro.py:on_pipeline_error_sensor`; the comments of the fix on `main` | Fixed on **[main]**, unreleased |
| `partition_mappings` in docstring and guide | Section 3.7 | Docstring fixed on **[main]** |
| `after_pipeline_run` argument name, `run_params` keys | Section 3.6 | Open, not reported upstream as far as the issue list shows |
| Exit codes of wrapped commands are lost | Section 3.3 | Open |
| Scaffold ignores `--env` [inferred] | Section 3.2 | Open |

Kedro logs inside a node reach Dagster's UI only through `kedro_dagster.logging.getLogger`, called **inside** the node
function. For Kedro's `logging.yml`, use the formatter classes with the `class:` key, and set
`KEDRO_LOGGING_MODULE_ALLOWLIST=kedro_dagster` (upstream's logging guide).

### 3.9 kedro-airflow

Read at tag `kedro-airflow-0.11.0`. It writes one Python file with an Airflow DAG per Kedro pipeline. It does not talk
to Airflow.

`kedro airflow create` options: `--pipelines/-p` (comma-separated), `--all`, `--env/-e` (default `local`),
`--target-dir/-t` (default `airflow_dags/`), `--jinja-file/-j`, `--group-by/-g` (`memory` or `namespace`), `--tags`,
`--params`, `--conf-source`. `--all` and `--pipelines` exclude each other.

- **It generates Airflow 3 code only** (`from airflow.sdk import dag, task`; the README asks for 3.2.0 or newer). The
  package does not declare Airflow as a dependency, so nothing checks it.
- Each task starts its own `KedroSession` in `Path.cwd()`. The project wheel, `conf/` and shared storage must be there.
- **All DAGs of one project get the same `dag_id`**: the template uses the package name and not the pipeline name
  (`plugin.py:create` passes `dag_name=package_name`). The file names differ, the ids do not, so several pipelines or
  environments collide in one Airflow [inferred]. Use a custom template with `{{ pipeline_name }}` in the id.
- `--group-by memory` joins nodes that share a `MemoryDataset`. Upstream issue 1610: two such groups can depend on each
  other, which is not a valid DAG. Check the generated file.
- DAG settings come from `airflow.yml` (`default:` plus one block per pipeline): `start_date`, `schedule` or
  `schedule_interval`, `max_active_runs`, `catchup`, `owner`, `retries`, `retry_delay` in minutes. Without it the
  schedule is `@once` and the start date is 2023-01-01.
- Upstream's Airflow page still shows an older `KedroOperator` class [docs differ].

### 3.10 kedro-docker

Read at tag `kedro-docker-0.7.0`. conda-forge's build cannot be installed beside Kedro 1.9.0 (section 0.2).

| Command | Does |
|---|---|
| `kedro docker init [--with-spark]` | Writes `Dockerfile`, `.dockerignore`, `.dive-ci`. Never overwrites |
| `kedro docker build` | Writes missing files, then `docker build`. Options `--uid`, `--gid`, `--image`, `--docker-args`, `--with-spark`, `--base-image`, `--pipelines` |
| `kedro docker run [kedro run options]` | Runs with `--rm` and mounts `conf/local`, `data`, `logs`, `notebooks`, `references`, `results` |
| `kedro docker cmd <cmd>`, `ipython`, `jupyter notebook`, `jupyter lab`, `dive` | As named. `ipython` and `jupyter` add `-it` and need a terminal |

- **Every** subcommand, `init` included, first runs `docker version` and stops with
  `Cannot connect to the Docker daemon. Is the Docker daemon running?` when it fails.
- The Dockerfile is multi-stage and installs dependencies with `uv` from `uv.lock`, else `requirements.txt`, else
  `pyproject.toml`. A Dockerfile that an older release wrote stays in place until you delete it, and `--pipelines`
  refuses to work with it.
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
- **Dask** is not a deployment but a custom `DaskRunner` that the page prints. **Amazon SageMaker, Azure ML, Vertex AI**
  are pointers to GetInData plugins, last pushed in February 2025, November 2025 and December 2026.

### 3.12 kedro-telemetry

A dependency of `kedro`, on by default (`kedro_telemetry/plugin.py`).

- It sends events to `heapanalytics.com`: `CLI command`, with the command line and masked values, and
  `Kedro Project Statistics`, with counts of datasets, nodes, pipelines, dataset types and validated datasets. Custom
  dataset and validator types are reported as `custom`.
- Plugins can send events of their own through `kedro_telemetry/api.py:send_telemetry_event`, under the same consent.
  `kedro skills install`, `update` and `uninstall` do.
- **It writes to the project.** The first time it runs in a project it appends `[tool.kedro_telemetry]` with a random
  `project_id` to `pyproject.toml`, and it keeps a user id in a config file in the user's home. An agent sees an
  unexplained change in its diff.
- This does not need the `kedro` command. The statistics event hangs on `after_catalog_created`, so any `KedroSession`
  that builds a catalog triggers it. That includes the import of `kedro-dagster`'s definitions [inferred].
- Off switches, checked in this order: the variables `DO_NOT_TRACK` and `KEDRO_DISABLE_TELEMETRY` (any non-empty value,
  so `KEDRO_DISABLE_TELEMETRY=0` switches it off too), then `consent: false` in a `.telemetry` file at the project root.
  With a switch set, nothing is sent and nothing is written.
- `kedro new --telemetry=no` sets the new project's file. It does not cover the `kedro new` command itself.
- A request waits at most 10 seconds, and a failure is only logged at debug level.

## 4. Agent tooling

### 4.1 kedro-mcp

**conda-forge's `kedro-mcp` 0.1.2 does not start.** `kedro_mcp/server.py` imports `fastmcp.prompts.prompt`, a module
that `fastmcp` 3.2 and newer no longer have. The package asks only for `fastmcp >=0.3`, so a fresh solve brings 4.2.11,
and both `import kedro_mcp.server` and the `kedro-mcp` command stop with
`ModuleNotFoundError: No module named 'fastmcp.prompts.prompt'` [obs]. `uvx kedro-mcp@latest`, the command upstream
documents, resolves the same way and should fail too [inferred]. No upstream issue was found, and the repository's last
commit is from 2025-11-06.

Ways to use its content, best first:

1. **Read the files.** `<env>/site-packages/kedro_mcp/prompts/` holds `kedro_general_instructions.md` (94 lines),
   `notebook_to_kedro.md` (430) and `migration.md` (273). They are everything the server can return.
2. Run it in an environment of its own with `fastmcp` 3.1.0, the last release seen to hold the module [inferred]. That
   version needs `mcp <2`, so it cannot share an environment with `vizro-mcp`.
3. This repository's recipe carries a patch that moves the server to the official `mcp` SDK (`recipes/kedro-mcp/`).

**What the server is.** 93 lines that return those three files over stdio. It takes no arguments, reads no project, runs
no command and has no resources. The upstream page says "let the agent do something → `kedro-mcp`" and calls it "active
tools"; the code only hands out text, and the agent does the work [docs differ].

| Kind | Name | Arguments | Returns |
|---|---|---|---|
| Tool | `kedro_general_instructions` | none | The general file |
| Tool | `notebook_to_kedro` | none | The notebook file |
| Tool | `project_migration` | none | The migration file |
| Prompt | `convert_notebook` | none | "Call MCP tool `notebook_to_kedro` …", check for a virtual environment, install Kedro if missing |
| Prompt | `migration` | none | "Call MCP tools `kedro_general_instructions` and `project_migration` …", plan first, wait for `APPROVED` |
| Prompt | `general_usage` | none | "Call MCP tools `kedro_general_instructions` …" |

The migration **prompt** is called `migration`; the **tool** is called `project_migration`. README and docs tell users
to type `/mcp.Kedro.project_migration`, which is not a prompt name [docs differ].

What the three texts contain:

- **General instructions**: naming, pure nodes, factories, parameters grouped by domain, a checklist. They are dated
  2025-10-01 and pin `kedro-datasets[pandas]>=3,<4`. That pin excludes every release made for Kedro 1.x. Ignore it.
- **Notebook conversion**: a six-step "statement of work" flow. It writes a plan file, asks for `yes`, scaffolds with
  `kedro new --name … --tools data,lint,test --example n --telemetry no`, uses `kedro pipeline create`, and stops again
  before the test run. It demands exactly one output per node, which Kedro does not.
- **Migration**: Kedro's own guide for 0.18 to 0.19 and 0.19 to 1.x, with a stop for approval. Nothing after 1.0.

An unattended agent has to be told up front which answers it may give itself. If you do run the server: its entry point
prints `[kedro-mcp] starting on stdio…` to standard output, the stream that carries the protocol (`main_stdio`). A
strict client may reject the line [inferred].

### 4.2 kedro-skills

A plain file installer: it copies `SKILL.md` files into a project and writes pointers for each coding agent. No server,
no model.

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
- `update` can install files for agents you did not choose, when a skill was installed for none of the three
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

Quality notes, from reading them against the code:

- They are more current and more exact than `kedro-mcp`'s texts. Several state the version they were verified against.
- `kedro-catalog-config` says experimental types come from a package `kedro-datasets-experimental`. PyPI has no such
  package, and `kedro-llm-context-nodes` says so itself. Use `kedro-datasets[<extra>]`.
- The same skill's advice to verify a type on the versioned docs page works. The pages for this version are at
  `https://docs.kedro.org/projects/kedro-datasets/en/kedro-datasets-9.6.0/api/kedro_datasets/<group>.<Class>/`.
- `kedro-testing-pipelines` is the best short answer to "why does this old test fail".
- Upstream's docs page for skills still lists one skill under its old name, `catalog-config` [docs differ].

### 4.3 Machine-readable documentation

All fetched 2026-12-24.

| What | URL | State |
|---|---|---|
| Kedro index | `https://docs.kedro.org/en/stable/llms.txt` | Works. `/en/1.9.0/llms.txt` is the same text with fixed links |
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
- `latest` describes `main`, and `stable` describes a release that conda-forge lacks. For 9.6.0, use the versioned HTML
  page of the class (section 4.2).

### 4.4 The catalog JSON schema

- File: `kedro-datasets/static/jsonschema/kedro-catalog-1.0.0.json` in `kedro-org/kedro-plugins`, at tag
  `kedro-datasets-9.6.0`. It is **not** in the package. Files with lower numbers are for older Kedro releases.
- It has 58 types, 57 of them with arguments and descriptions: useful to complete and check common entries, or as a
  compact reference for an agent. It is written by hand at this version, so compare a doubtful argument with the class.
- **It is not a complete validator.** Its `type` list holds short names only. It rejects `kedro_datasets.pandas.…`,
  every experimental type, every custom class, `MemoryDataset`, the four LangChain types, `openxml.PptxDataset` and
  `spark.SparkDatasetV2`. Entry names must match `^[a-z0-9-_]+$` to be checked at all, so factory patterns and names
  with capitals are skipped. It sets no `additionalProperties`, so a misspelt argument passes.
- For a real check, build the catalog: `kedro catalog describe-datasets`, or `DataCatalog.from_config` in a test.

### 4.5 IPython and notebook magics

Source: `kedro/ipython/__init__.py`. Useful only to an agent that holds an IPython session open.

| Magic | Does |
|---|---|
| `%load_ext kedro.ipython` | Registers the two below, and loads the project if the folder is one |
| `%reload_kedro [path] [--env E] [--params k=v] [--conf-source P]` | Bootstraps again and sets `context`, `catalog`, `session`, `pipelines` |
| `%load_node <name>` | Creates a cell with code that loads the node's inputs, its imports and its body. For debugging one node |

`kedro ipython` and `kedro jupyter lab` load the extension for you; both are interactive and do not return. For a
one-shot read, a `python -c` script with `bootstrap_project` is simpler.

### 4.6 A loop that runs unattended

No upstream tool runs this loop. It is put together from the parts above; each step has a check that a script can read.

1. **Orient.** `get_project_snapshot()` for pipelines, nodes, groups and datasets; versions of `kedro` and
   `kedro-datasets`.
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

### 5.1 Experiment tracking

Kedro has none of its own. The `tracking.*` datasets do not exist (`No module named 'tracking'` [obs]), and Kedro-Viz
has no experiment view. Upstream points to MLflow through the community plugin `kedro-mlflow`, which does not work with
the versions of this page (section 5.2). What is left [inferred]:

- Call `mlflow` (3.19.0 on conda-forge) from a hook of your own: start the run in `before_pipeline_run`, log parameters
  in `before_node_run`, end it in `after_pipeline_run` and `on_pipeline_error`.
- Without a server: write metrics to a versioned `json.JSONDataset`, one file per run.

### 5.2 kedro-mlflow

By Galileo-Galilei, not by the Kedro organisation. conda-forge's newest is **1.0.2** (September 2025).

**Do not install 1.0.2 next to Kedro 1.9.0.** Its hook registers itself through an entry point and reads
`run_params["pipeline_name"]` (`kedro_mlflow/framework/hooks/mlflow_hook.py:MlflowHook.before_pipeline_run`). Kedro
passes `pipeline_names`. Every `kedro run` in that environment then fails with `KeyError: 'pipeline_name'`, whether or
not the project uses MLflow. Upstream issue 686 reports exactly this; the fix came in 2.0.2, which conda-forge does not
have. The package also needs `mlflow >=2.7,<3`.

This was read from the code and from upstream's report, not run. Once a fixed version is available, the plugin offers
`kedro mlflow init`, `ui` and `modelify`, an `mlflow.yml`, and `Mlflow…Dataset` classes for artifacts, metrics and
models.

### 5.3 OpenLineage

There is **no released or supported Kedro integration** on the capture date.

| Candidate | State |
|---|---|
| `astrojuanlu/kedro-openlineage` | Archived proof of concept, never on PyPI. Emits START and COMPLETE only, configured by `conf/base/openlineage.yml` |
| Official plugin | A design document exists only on the branch `chore/spike_lineage` of `kedro-org/kedro` (`docs/proposals/data-lineage-spike.md`). It plans a `kedro-openlineage` plugin beside Kedro-Viz. Not on `main`, no release |
| Your own hook on `openlineage-python` | What works today, and what this repository does |

If you write the hook, settle these questions first. The first three come from the upstream proposal:

- **Run id.** OpenLineage requires a UUID; Kedro's run id is a timestamp. Generate a UUID per run and carry Kedro's id
  as a facet.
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
  metadata: {description: One row per customer and day, group_name: primary, owner: data, kedro-viz: {layer: primary}}
```

Data-product facts (owner, contract, freshness) have no standard keys in Kedro. Put them here under your own keys and
check them with a test, as the last table row does. Validation rules do not belong here: Kedro has a `validator:` key
for them (framework file).

Types that refuse `metadata:`: `pandas.DeltaTableDataset`, the four LangChain model datasets, and the Langfuse and Opik
prompt and trace datasets.

## 6. DuckDB, Ibis and storage

### 6.1 The version pair decides what works

**Ibis 12.0.0 does not support DuckDB 2.x, and nothing in its metadata says so.** It is the newest Ibis release, and its
range is `duckdb >=0.10.3,!=1.3.0`. Solvers therefore pair it with DuckDB 2.0.1, as the reference environment shows.
This section was read from the code of both packages. No query ran.

DuckDB 2.0.0 (2026-10-21) removed `fetch_arrow_table` and `fetch_record_batch` from the **connection** object. The
relation object still has them [obs]. Ibis calls the removed ones in five places (`ibis/backends/duckdb/__init__.py`):
`list_tables`, `list_catalogs`, `list_databases`, the schema of a raw SQL query, and `to_pyarrow_batches`.

| What you do | DuckDB 1.x | DuckDB 2.x with Ibis 12.0.0 |
|---|---|---|
| `ibis.TableDataset` load | works | not on the broken path [inferred] |
| Save with `mode: overwrite`, `error`, `errorifexists` | works | not on the broken path [inferred] |
| Save with `mode: append`, `upsert`, `ignore` | works | **fails**: each calls `_exists()`, which calls `list_tables()` |
| `catalog.exists("<table>")` | works | **fails**, same reason |
| `ibis.FileDataset`, Parquet and CSV, load and save | works | not on the broken path [inferred] |
| `file_format: delta`, save | needs `deltalake` | **fails** in `to_pyarrow_batches` |
| `con.sql("…")` in a node | works | **fails** when Ibis infers the schema |

Evidence upstream: `kedro-org/kedro-plugins` pull request 1550 capped its own test dependency at `duckdb <2.0` after
eight tests failed on 2.0.0 and passed on 1.5.6. The Ibis issue is 12196; two fixes (12197, 12206) were open on the
capture date.

What to do, in this order:

1. Pin `python-duckdb <2` (on PyPI: `duckdb <2`) next to `ibis-framework` in the environment that runs the pipeline. A
   database file written by 2.x may not open in 1.x; that direction is unverified here, so check before you downgrade.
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
- `save_args.materialized` is `view` by default, or `table`. A view that reads an in-memory temporary table breaks when
  the process ends [inferred].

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
  (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/duckdb_writer.py`). A second writer gets `SecondWriterRefused`
  at once and does not wait.
- One lock per output dataset, taken in `before_pipeline_run`
  (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/admission.py`).

### 6.5 Parquet, Delta, DuckLake

| Format | Route | Limits |
|---|---|---|
| Parquet file | `pandas.ParquetDataset`, `polars.*`, `ibis.FileDataset`, `dask.ParquetDataset`, `spark.SparkDataset` | A save rewrites the whole file |
| Partitioned Parquet | `partitions.PartitionedDataset` with an inner Parquet type; Polars lazy with `save_args: {use_pyarrow: true, …}`; Spark | `pandas.ParquetDataset` refuses `partition_cols` |
| Delta | `pandas.DeltaTableDataset`, `spark.SparkDataset` with `file_format: delta`, `spark.DeltaTableDataset` (merge) | pandas: overwrite and append only. Polars eager Delta does not work. Ibis loads the DuckDB `delta` extension, which needs a download on first use |
| Iceberg | None | Upstream issue 1030 asks for one |
| DuckLake | **No dataset, and no Ibis support found** | A search of both issue trackers returned nothing on DuckLake |

DuckLake, from its own introduction page: attach with `ATTACH 'ducklake:<catalog file>' AS lake (DATA_PATH '…')`.
DuckLake 1.1 needs DuckDB 2.0 or later, which Ibis 12.0.0 does not support. So a pipeline that wants DuckLake today
needs a custom dataset on the plain `duckdb` library. DuckDB's concurrency page recommends DuckLake with a PostgreSQL
catalog for several writing processes, and otherwise its own Quack server protocol.

## 7. Starters and templates

### 7.1 Official starters

Aliases in `kedro/framework/cli/starters.py`; repository `kedro-org/kedro-starters`.

| Alias | What it is | Use it when |
|---|---|---|
| `spaceflights-pandas` | Tutorial project: processing, modelling, reporting | You need a working example to copy patterns from |
| `spaceflights-pyspark` | The same with Spark | Spark, local |
| `databricks-iris` | Small Databricks example | Rarely: it uses DBFS paths that the Databricks skill calls outdated |
| `astro-airflow-iris` | Iris on the Astronomer Airflow layout | Airflow through Astronomer |
| `support-agent-langgraph` | Experimental LLM agent project | To read an LLM pipeline. Pins `kedro-datasets~=9.0.0` and LangGraph 1.0; needs a database script first |

Gone or frozen: `standalone-datacatalog`, `pandas-iris`, `pyspark-iris` and `pyspark` (removed in July 2025; last usable
at Kedro 0.18.14), `spaceflights-pandas-viz` and `spaceflights-pyspark-viz` (a README only; last usable at 0.19.14).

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

`viz` is not a tool and is refused. Combined with `--example=y`, the choice picks a Spaceflights starter and trims it,
so both `pyspark` and an example **download from GitHub**. Without them, the template comes from the `kedro` package.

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

- A starter is fetched at the tag of the Kedro version you run. `--checkout` picks another.
- The template declares dependencies in `pyproject.toml` only; there is no `requirements.txt`. Install with `uv sync` or
  `pip install -e .`. Test and lint tools sit in the dependency group `dev` (`pip install . --group dev`).
- This repository's products do not start from `kedro new`: a Kedro station is a package under `src/shared/packages/`,
  with its environment in `pixi.toml`.

## 8. Failure catalogue

Texts are copied from the raise site, or observed. `…` stands for a value, and backticks inside a text are shown as
single quotes. Framework errors are in the framework file.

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
| `Path '…' resolves to '…' which is outside the dataset directory '…'` | Partition ID with `..` | Relative IDs |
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
| `Partition definition type '…' is not supported. …` | A partition type other than static | Section 3.7 |
| `Node '…' has mixed partitioned and non-partitioned non-nothing outputs: …` | As it says | Split the node |
| `Expected data for downstream partition to be a dict with key '…' but got: …` | A node returned other keys than the current partition | Return one key |
| `Job factory '…' references token(s) … absent from its node_namespaces template '…'.` | Placeholder not in the first namespace | Section 3.5 |
| `hook call must provide argument 'run_result'` | An `after_pipeline_run` hook that declares `run_result` | Section 3.6 |
| `KeyError: 'pipeline_names'` in a hook | The plugin's `run_params` have other keys than Kedro's | Section 3.6 |

### 8.5 Tooling

| Message | Cause | Fix |
|---|---|---|
| `ModuleNotFoundError: No module named 'fastmcp.prompts.prompt'` | `kedro-mcp` with a newer `fastmcp` | Section 4.1 |
| `KeyError: 'pipeline_name'` on every `kedro run` | `kedro-mlflow` 1.0.2 is installed | Remove it (section 5.2) |
| `Skill 'catalog-config' has been renamed to 'kedro-catalog-config'` | Old skill id | The new id |
| `… refused — the following files have been modified` | Edited skill files; exit code is still 0 | Merge by hand, or `--force` |
| `Cannot use the --starter flag with the --example and/or --tools flag.` | As it says | Section 7.3 |
| `Failed to generate project when running cookiecutter.` | Often a target folder that exists; read the traceback with `--verbose` | Another name, or remove the folder |
| `Cannot connect to the Docker daemon. Is the Docker daemon running?` | Any `kedro docker` command | Start Docker |
| `The '--all' and '--pipelines' option are mutually exclusive.` | `kedro airflow create` | One of them |
| A command hangs | A prompt (`kedro new`, `kedro skills install`), an `APIDataset` without timeout, or a server command | Sections 7.3, 4.2, 2.4 |

## 9. Autonomous-SDLC playbook

What an agent can do alone with this ecosystem, in which order, and which check proves each step. Sections 9.1 to 9.5
rest on the facts above. Section 9.6 is a proposal.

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

Then check four properties before you commit to it: it supports what the pipeline needs, such as save, versions and
preview (section 2.4); its engine library is present and within upstream's cap (section 2.2); it runs under this
project's runner or executor (sections 2.3 and 6.4); it loses nothing on the orchestrator (section 3.6).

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
4. Look for the features that get lost on Dagster: `confirms=`, `validator:`, `after_pipeline_run(run_result)`, hooks
   that read `run_params`, versioned entries, generator nodes, state in hook objects. Replace each, or keep that
   pipeline on `kedro run`.
5. Translate and validate without launching: `dg check defs` with `KEDRO_ENV` set, then `dg list defs --json`, and
   compare the job and asset names with the snapshot.
6. Launch one job on sample data, and compare its outputs with those of step 1.
7. Add the schedule last. Set time limits and retries in the orchestrator, not in nodes.

### 9.4 Wire the agent tooling

1. Install the skills that match the work: catalog, parameters, testing, explain. Pass `--ide`. Review the `AGENTS.md`
   diff, commit it, and record the package version.
2. Add project overrides **outside** the managed file, in a file of your own that the agent also reads. An override
   inside it blocks every later `kedro skills update`, as this repository shows (section 11.3).
3. Leave `kedro-mcp` out. For its notebook flow, give the agent the file from the package, with a person present.
4. For anything about the project, call the inspection snapshot. For anything about a class, read the installed source,
   then the versioned docs page. The `latest` and `stable` pages of `kedro-datasets` describe other versions.

### 9.5 Checks before and after, as a script can run them

| When | Check | Reads as failed when |
|---|---|---|
| Before editing | `get_project_snapshot()` loads; `pyproject.toml` is unchanged after it | It raises: the project was broken before you came |
| After a catalog edit | Every type resolves by full path; `DataCatalog.from_config` in a test | Any exception |
| After a pipeline edit | Snapshot again; compare nodes and datasets | An unexpected difference; a new dataset with no entry |
| After a node edit | Unit tests, then an in-memory pipeline test | Any test fails |
| Before a deploy | `validate_deployment_grouping`; definitions validate | An error-level issue; a non-zero exit of `dg`, not of the wrapper |
| After a run | Row counts, schema, file times, checkpoint moved | Empty output, unchanged file, checkpoint not moved |
| After any tool install | `git status` | Files you did not expect, `pyproject.toml` changed by telemetry |

### 9.6 A labelled proposal: layers, loops and hand-offs

**Not from upstream.** This structure came with the request for this file and was corrected with what was verified
above. Adopt, change or drop it as a design decision.

Three layers of context, each with one owner. **Rules**, how we write Kedro here: `kedro-skills` plus the project's own
overrides. **Facts about the project**: the inspection snapshot; the original idea put `kedro-mcp` here, which cannot
read a project. **Facts about the libraries**: the source, this file, the versioned docs.

Two loops:

- **Inner loop**, minutes, one change: section 9.2 or steps 3 to 5 of section 4.6. No network, no credentials, sample
  data. The agent may repeat it without asking.
- **Outer loop**, per feature: orient, plan, run the inner loops, translate for the orchestrator, review, hand over. It
  ends at a person. No Kedro tool governs or validates this loop; the checks of section 9.5 have to.

Hand-offs, if several agents share the work. Each file is small, and the receiver can check it. Planner to builder:
named inputs, outputs, dataset types and tests; every input exists in the snapshot. Builder to tester: the change plus
the snapshot before and after; the difference matches the plan. Tester to deployer: results and sample outputs,
reproducible from the commit. Deployer to reviewer: jobs, assets, grouping result and known losses (section 3.6); the
names match the snapshot.

In this repository, the station workflow in `AGENTS.md` decides who does what.

## 10. Coming from older releases

Only for a project or a memory that is older than section 0.1. Everything else on this page is about the current set.

| Moving | What breaks or changes |
|---|---|
| `kedro` below 1.2 | `session.run(pipeline_name=…)` is deprecated for `pipeline_names`; hooks read `run_params["pipeline_names"]` |
| `kedro` 1.6 to 1.9 | Python 3.11 is the minimum. `validate_deployment_grouping` and snapshot `groups` exist (1.8). Custom classes in `logging.yml` need `KEDRO_LOGGING_MODULE_ALLOWLIST` (1.7). `run_params["runner"]` is the class name (1.8). New projects have no `requirements.txt` (1.9) |
| `kedro-telemetry` 0.8 to 0.9 | Plugins can send events, so `kedro skills` now does. Validator counts are sent |
| `kedro-datasets` to 7.0 | `tracking.*` removed. `MatplotlibWriter` renamed to `MatplotlibDataset` |
| … to 8.0 | Needs Kedro 1.x. `PartitionedDataset.load()` always rescans |
| … to 9.0 | `MatplotlibWriter` removed. LangChain model datasets are core, so the short type works. `ibis.TableDataset` takes `mode`; `overwrite` is deprecated |
| … to 9.4 | Langfuse, Opik and LangChain prompt classes lose their prefix (`LangfusePromptDataset` is `langfuse.PromptDataset`). The `IncrementalDataset` checkpoint must stay inside the folder |
| … to 9.6 | `pyspark` 3.3 is the minimum. TensorFlow loads with `safe_mode`, PyTorch with `weights_only`. The Chroma dataset returns a handle, and its extra is `chromadb-dataset` |
| `kedro-skills` to 0.3 | Ids start with `kedro-`: `catalog-config` is `kedro-catalog-config`. `kedro skills update` moves unmodified copies |
| `kedro-airflow` to 0.11 | Airflow 3 code only; stay below 0.11 for Airflow 2. `--pipeline` is `--pipelines` |
| `kedro-docker` to 0.7 | New multi-stage Dockerfile with `uv`; delete the old file to get it |
| `duckdb` 1.x to 2.x | `fetch_arrow_table` and `fetch_record_batch` left the connection object (section 6.1). Opening a 2.x file with 1.x is unverified |

Old names that no longer exist: `CSVDataSet` and every other `…DataSet` spelling, `kedro.extras.datasets.*`,
`geopandas.GeoJSONDataset` (now `geopandas.GenericDataset`), and file handling in `ibis.TableDataset` (now
`ibis.FileDataset`). Extras use a hyphen, not a dot: `pandas-parquetdataset`.

**Newer upstream, not on conda-forge:** `kedro-datasets` 10.0.0 (2026-11-03) refuses partition IDs with a leading
separator; the release after it will make `IncrementalDataset.load()` return loaders instead of data.

## 11. Leads checked, and gaps

### 11.1 Leads checked

Claims that came with the request, each compared with a source.

| Claim | Verdict | What settles it |
|---|---|---|
| `kedro-mcp` starts with `uvx kedro-mcp@latest` | **Outdated** | Upstream documents it, but the server fails on import with the current `fastmcp` [obs for conda-forge's build] |
| `kedro-mcp` gives structured prompts, among them `project_migration` | Partly | The prompts are `convert_notebook`, `migration`, `general_usage`. `project_migration` is a tool (`kedro_mcp/server.py`) |
| `kedro-mcp` offers validated scaffolding, schema introspection and governed execution | **Wrong** | It returns three static Markdown files |
| `kedro-skills` writes a canonical copy plus wrappers per agent | Confirmed | `kedro_skills/` |
| Its main skill is `catalog-config` | Outdated | The id is `kedro-catalog-config`, and seven skills ship |
| `kedro-datasets` has `llms.txt`, a page for LLMs and a JSON schema | Partly | The first two only at `latest`, 404 at `stable`. The schema is in the repository, not in the package, and is no complete validator |
| `langfuse.PromptDataset`, `opik.TraceDataset`, `langchain.PromptDataset`, `chromadb.ChromaDBDataset`, `weaviate.WeaviateVectorStoreDataset`, `faiss.FAISSVectorStoreDataset` exist | Confirmed, with a condition | They are **experimental**: they need the `kedro_datasets_experimental.` prefix |
| `IncrementalDataset` returns lazy loaders | **Wrong** | It returns the data (`kedro_datasets/partitions/incremental_dataset.py`). Section 10 has the outlook |
| Starters: `support-agent-langgraph`, `astro-airflow-iris`, `databricks-iris`, `standalone-datacatalog`, `spaceflights-pandas-viz`, `spaceflights-pyspark-viz` | First three confirmed, last three **wrong** | `kedro/framework/cli/starters.py`; the last three are removed or archived (section 7.1) |
| Deployment guides for Airflow, SageMaker, Dask, Databricks, Kubeflow | Partly | All five pages exist. SageMaker and Kubeflow only point to third-party plugins |
| An upstream article on reflection in Kedro agent systems | Unverified | No article of that title on kedro.org. The site lists a July 2026 video, "Reflection Hub", and a demo on a reusable reflection system |
| `mckinsey/agents-at-scale-ark` is an agent runtime to build on, and `agents-at-scale-marketplace` belongs to it | Partly | Both exist: a Kubernetes runtime that declares agents as custom resources, with MCP and A2A, and Helm charts for it. No Kedro integration was found in what was read |

### 11.2 Gaps

Unverified, because nothing was run:

- Every **[inferred]** statement. The most important ones to test before you rely on them: the lost `--env` of the
  Dagster scaffold, `confirms=` and `validator:` under Dagster, versioned saves in one Dagster process, transcoded
  names, the shared Airflow `dag_id`, and which Ibis paths survive DuckDB 2.
- The combinations of section 0.2: read from metadata, never solved. The older `fastmcp` for `kedro-mcp` is untested.
- `kedro-datasets`' plotly types with plotly 7, and any other library that is newer than upstream's cap.
- Opening a DuckDB 2 database file with DuckDB 1.x, and two connections with different settings in one process.
- This stack with pandas 3: the reference environment was solved with `pandas <3`.

Not stated by upstream: when the kedro-dagster fixes, a `kedro-mcp` that works with current `fastmcp`, an official
OpenLineage plugin and an Ibis release for DuckDB 2 will come.

Read only by signature: Spark, Databricks, Snowflake, Redis, geospatial and model datasets, and most experimental types.
Open those classes before you use them.

### 11.3 Seen in this repository on 2026-12-24

Facts for whoever maintains these files. Nothing was changed.

- The pixi task `kedro-skills-install` passes the skill id `catalog-config`. `kedro-skills` 0.3.0 refuses that id and
  names `kedro-catalog-config`.
- `docs/reference/library-llms-full.md` and the description of the `kedro-skills-audit` task say that `kedro-skills`
  ships one skill. It ships seven.
- `src/shared/packages/pyforge-atlas/` holds the `catalog-config` skill as version 0.1.1 wrote it, with an added section
  "Atlas overrides" (its layers are `metadata.layer`, not `metadata.kedro-viz.layer`). The tool sees both copies as
  modified [obs, with `kedro_skills.orchestrator:check_drift_for_skill`]. `kedro skills update` will refuse and exit 0;
  `--force` would replace the text and lose the section. Carry it over by hand.
- `dagster` 1.13.35 does not enter this repository's own solve: conda-forge's `dagster-dg-cli` 1.13.35 requires
  `typer <0.26` [obs, `pixi search`], and the estate floors `typer` above that. The session moving the atlas
  environments reported on 2026-12-24 that 1.13.28 is the last release without the cap, so those environments keep
  it. This page still describes 1.13.35, the newest on conda-forge.
- This page was verified in an environment solved with `pandas <3` (2.3.3). The repository's root `pixi.toml` floors
  `pandas` at 3.x, so every statement here about a pandas-backed dataset is unverified on pandas 3.
- `pixi.toml` asks for `kedro-mcp` with `fastmcp >=4.2.10` in the `local-recipes` environment. The lock holds the same
  conda-forge build that fails on import (section 4.1).

## 12. How to refresh this snapshot

This page describes one version of each package and no other. When a newer version reaches conda-forge, rewrite the
parts it changes for that version, and move what broke for older code into the section on coming from older releases.
Do not add an addendum beside the body.

Source ranking, best first: the source in the environment you use; a read-only command there; upstream's code at the
same tag; upstream's docs at that version; this file; a model's memory.

| Trigger | Re-check |
|---|---|
| `kedro-datasets` 10 or later reaches conda-forge | Sections 2.2 to 2.9; partition IDs; the JSON schema; whether `stable` serves `llms.txt` |
| A release where `IncrementalDataset` is lazy | Section 2.6 and every consumer node |
| `ibis-framework` 13, or any DuckDB move | Section 6.1, all rows, with a real append and upsert |
| `kedro-dagster` after 0.8.1 | Sections 3.2, 3.3, 3.6, 3.8 |
| `kedro` after 1.9.0 | `run_params` keys, `validate_deployment_grouping`, the project template |
| `kedro-skills` after 0.3.0 | Skill list and `update` behaviour |
| `kedro-mcp` shows any release or a new build | Section 4.1, starting with the import |
| `kedro-mlflow` 2.0.2 or later, or a new `kedro-docker` build, reaches conda-forge | Sections 0.2, 3.10 and 5.2 |

Commands that rebuild the version table. All are read-only; `$E` is the Python of the environment:

```bash
$E -c "from importlib.metadata import version as v; \
print({p: v(p) for p in ('kedro','kedro-datasets','kedro-dagster','kedro-skills','kedro-telemetry','ibis-framework','duckdb')})"
$E -c "import duckdb; print(hasattr(duckdb.DuckDBPyConnection, 'fetch_arrow_table'))"   # False: section 6.1 applies
$E -c "import kedro_mcp.server"                                                         # an error: section 4.1 applies
gh release list --repo kedro-org/kedro-plugins --limit 10          # and stateful-y/kedro-dagster, kedro-org/kedro-skills
```
