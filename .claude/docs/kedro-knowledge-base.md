# Kedro framework knowledge base (the `kedro` package, 1.9.0)

Captured 2026-12-24 from upstream's primary sources and an installed copy of the package (section 0.1 lists each), on the operator's request for a knowledge
base that lets an AI coding agent do Kedro pipeline work with little human help.

This page describes **one version: `kedro` 1.9.0** (released 2026-12-07), the newest on conda-forge on that date, on Python 3.14. The package tree installed
from conda-forge was compared with upstream's tag `1.9.0` and is identical, apart from one empty `kedro/io/README.md` that the package leaves out. What
differs in older releases is in section 2 only.

This is a dated snapshot; section 16 says how to refresh it. Agents: read section 1 first. For an error message go to section 13, for a task to section 14.

Scope: the framework itself. Sibling files beside this one cover Kedro's ecosystem and agent tooling (`kedro-datasets`, `kedro-mcp`, plugins), Kedro-Viz, and
Vizro.

## 0. Sources, coverage and marks

This repository's atlas environment still resolved `kedro` 1.6.0 on 2026-12-24 and is to be moved; this page describes 1.9.0.

### 0.1 What was read

| Source | What | Extent |
|---|---|---|
| `<env>/site-packages/kedro/` `framework/*` | Settings, pipeline registry, logging, startup, sessions, context, hooks, every CLI command | Whole |
| Same, `config/*`, `io/*`, `pipeline/*`, `runner/*` | Config loaders, catalog, datasets, nodes, pipelines, runners | Whole |
| Same, `validation/*`, `inspection/*`, `server/*`, `logging.py`, `utils.py` | Validation, inspection API, HTTP server | Whole |
| Same, `ipython/__init__.py` | Notebook extension | First 420 lines; function names of the rest |
| Same, `templates/` | Project and pipeline templates, post-generation hook | Whole, except the Sphinx `docs/` files |
| Package metadata: `METADATA`, and the conda-forge package record | Requirements and extras | Whole for that part |
| `RELEASE.md` at tag 1.9.0, and its "Upcoming Release" section on `main` | 1.0.0 onward | Whole; 0.19.x in part |
| `docs/` at tag 1.9.0 | configuration (10 pages), catalog (7), nodes, namespaces, pipelines, registry, running, slicing, modular pipelines, hooks (2 of 3), sessions, serving, inspection, custom datasets, plugins, project creation (5), settings, testing (2), packaging, deployment (4), logging, telemetry, security model, migration, experimental policy, `llms.txt`, "Kedro for LLMs" | Whole or nearly whole; very long lines were cut |
| `docs/` at tag 1.9.0 | hooks examples, YAML examples, notebooks, Airflow page, starter creation | Part |
| `tests/` at tag 1.9.0; `kedro-org/kedro-starters` at tag 1.9.0 | Tests of parallel hooks, the parallel runner and generator nodes; the starters' file tree and `spaceflights-pandas` | Part |
| `<env>/site-packages/kedro_telemetry/plugin.py` (0.9.0) | What it sends, how it is switched off | Whole |
| docs.kedro.org | `llms.txt`, `llms-full.txt` (first part), `kedro_for_llms.md` | Fetched 2026-12-24 |
| `src/shared/packages/pyforge-atlas/` | `pyproject.toml`, `conf/`, `settings.py`, `pipeline_registry.py`, `hooks.py`, `__main__.py`, `admission.py` (part), one custom dataset (part), five test files (part) | As stated |

Not read: `docs/deploy/supported-platforms/` other than the first part of the Airflow page, `docs/ide/`, `docs/integrations-and-plugins/` other than the first
part of the notebook page, the tutorials other than settings and testing, the generated API reference pages, `features/`, `kedro_benchmarks/`, and the
starters other than `spaceflights-pandas`.

**What was run.** No pipeline, session run, server, installation or test suite. With telemetry off, against 1.9.0: `--help` and `kedro info`; a listing of
every command, option and signature; and short scripts on dummy files that loaded configuration, built catalogs, nodes and pipelines, loaded a registry, took
a snapshot, called single nodes, saved and loaded one file dataset, and called `kedro registry` and `kedro catalog` commands and `kedro run` lines that fail
on their options. One `tar` probe (section 11.1).

### 0.2 Marks

- No mark: read in the 1.9.0 source, or in the source cited beside it.
- **[obs]**: seen by running the code on 2026-12-24, as described in 0.1.
- **[docs differ]**: upstream's documentation says something else; the code is what is stated here.
- **[inferred]**: follows from reading the code, but nobody ran it for this file.
- **[experimental]**: upstream's own label (section 12).
- "not stated": upstream is silent. "unverified": not checked here.

Citations: `kedro/<module path>:<symbol>` is `<env>/site-packages/kedro/…`; `docs/...` is upstream's at tag 1.9.0; `src/shared/...` is in this repository.

### 0.3 Upstream's machine-readable documentation

All four exist and answered on 2026-12-24.

| What | URL | Use |
|---|---|---|
| Index | `https://docs.kedro.org/en/stable/llms.txt` | One line per page, with links |
| All narrative pages in one file | `https://docs.kedro.org/en/stable/llms-full.txt` | About 1.16 million characters; leaves out the API reference |
| Cheat sheet for agents | `https://docs.kedro.org/en/stable/getting-started/kedro_for_llms/` | Layout, minimal pipeline, top errors |
| Any page as Markdown | Page URL without its last `/`, plus `.md` | Or send `Accept: text/markdown, text/html;q=0.9` |

`stable` moves with each release. For a fixed version, put the version in its place, as in `https://docs.kedro.org/en/1.9.0/` (that form was not fetched).

### 0.4 Where upstream's documentation is wrong

Checked at tag 1.9.0 against the 1.9.0 code. `llms-full.txt` contains the same statements.

| Page | It says | The code |
|---|---|---|
| `extend/hooks/introduction.md`, `build/run_a_pipeline.md` | Node and dataset hooks do not run with `ParallelRunner` | Workers build their own hook manager and call them; upstream's own tests assert it under `fork` (section 8.4) |
| `configure/configuration_basics.md` | `logging` is a default configuration pattern | Not in `config_patterns`; logging is read separately |
| Same page | Top-level keys that start with `_` never appear in the result | True for every type except `parameters`, which returns them **[obs]** |
| `configure/how_to_use_parameters_and_credentials.md` | Validation covers `params:` or `parameters` inputs, always for all registered pipelines | Only `params:` inputs, and only the pipelines named in the run |
| Same page | `--params="training.learning_rate:0.1"` | Needs `=` **[obs]** |
| `build/slice_a_pipeline.md` | `run_only_missing()`; runs return data | Removed; runs return dataset objects |
| `build/run_a_pipeline.md`, `extend/hooks/introduction.md` | `io.list()`, `catalog.list()` | Removed in 1.0 |
| `catalog-data/how_to_use_dataset_factories.md` | Without `-p`, the catalog commands use `__default__` | They use every registered pipeline |
| `configure/how_to_configure_project.md` | `CONFIG_LOADER_ARGS = {"default_run_env": "prod"}` | Also drops `base_env` (section 4.8) |
| `extend/how_to_create_a_custom_dataset.md` | `load_path` opened with `mode="r"` for an image | Binary data needs `"rb"`; the page's `save` uses `"wb"` |
| `deploy/package_a_project.md`, `deploy/single_machine.md` | The configuration archive leaves out everything in `local` | Only `*.yml` files there (section 11.1) |
| Release notes of 1.8.0 | `kedro inspect` | No such command; use the Python API or `GET /snapshot` |
| `kedro run --help` | Keys "by colon or equals sign" | Only `=` parses (`kedro/framework/cli/utils.py:_split_params`) |

## 1. Operating card for agents

### 1.1 Shortest correct path for the common jobs

**A. Understand a project you have not seen**

1. Switch telemetry off for the shell: `export KEDRO_DISABLE_TELEMETRY=1` (section 11.6 says why this comes first).
2. Read `[tool.kedro]` in `pyproject.toml`: `package_name`, `source_dir`, `kedro_init_version`.
3. Read `src/<package>/settings.py` (hooks, loader arguments) and `src/<package>/pipeline_registry.py`.
4. From the project root: `kedro registry list`, then `kedro registry describe <pipeline>`.
5. `kedro catalog describe-datasets --pipeline <pipeline>` and `kedro catalog list-patterns`.
6. Or get all of it as data with `kedro.inspection.get_project_snapshot` (section 12.1).

**B. Create a project with no prompts**

```bash
export KEDRO_DISABLE_TELEMETRY=1
kedro new --name="My Project" --tools=lint,test,log,data --example=n --telemetry=no
cd my-project
```

All three of `--name`, `--tools` and `--example` are needed, or the command prompts. With a starter, `--name` alone is enough and `--tools`/`--example` are
refused (section 9.2).

**C. Add a pipeline**

1. `kedro pipeline create <name>` (from the project root).
2. Write pure functions in `src/<package>/pipelines/<name>/nodes.py`.
3. Wire them in `pipeline.py` with `Node(...)` and `Pipeline([...])`. Give every node a `name`.
4. Add an entry in `conf/base/catalog.yml` for every dataset that must survive the run.
5. Put parameters in `conf/base/parameters_<name>.yml`; read them as `params:<key>`.
6. `kedro registry describe <name>`, then `kedro run --pipelines <name>`.

**D. Run a slice.** `kedro run --pipelines data_science --from-nodes split_data_node --to-nodes evaluate_model_node`. Every free input of the slice must be
persisted or be a parameter. If not, the run stops before any node with `Pipeline input(s) {...} not found in the ...`.

**E. Resume after a failure.** Read the warning Kedro logs. It ends with a ready argument such as `--from-nodes "a,b"`. Add it to the same command.

**F. Check the catalog without running anything.** `kedro catalog resolve-patterns` builds every dataset object in the catalog, so it exits 1 on a bad `type`
or a wrong constructor argument in any entry, used or not **[obs]**. `describe-datasets` does not; a run checks only its own datasets.

**G. Run from Python**

```python
from kedro.framework.session import KedroSession
from kedro.framework.startup import bootstrap_project

project = "/path/to/project"
bootstrap_project(project)
with KedroSession.create(project_path=project, runtime_params={"n": 5}) as session:
    outputs = session.run(pipeline_names=["data_science"])
model = outputs["regressor"].load()   # values are dataset objects, not data
```

### 1.2 Do

- Name every node. The default name carries a hash of the function, inputs and outputs, so it changes when you rewire.
- Return data from nodes; let the catalog do input and output.
- Use `pipelines` (plural): `--pipelines`, `pipeline_names=`.
- Write `load` and `save` in custom datasets, plus `_describe`; add `_exists` for anything persistent.
- Keep `conf/local/` present, even if it is empty. The loader fails when the run environment's folder is missing.
- Give `CONFIG_LOADER_ARGS` both `base_env` and `default_run_env` whenever you set it (section 4.8).
- Read a returned dataset with `.load()`. Since 1.0 a run returns dataset objects.
- Judge a run by its exit code, not by its log text.

### 1.3 Do not

- Do not write names from before 1.0: `CSVDataSet`, `kedro.modular_pipeline`, `extra_params`, `catalog.list()`, `catalog.add()`, `--namespace`,
  `ConfigLoader`, `kedro micropkg`, `kedro catalog create` and the others in section 2.
- Do not write `--params key:value`. Only `key=value` is accepted; the option's own help text says otherwise.
- Do not return `None` from a node that declares an output. Saving `None` is refused.
- Do not read the catalog inside a node, and do not open files in one.
- Do not rely on state kept in a hook object when `ParallelRunner` is used (section 8.4).
- Do not put a secret in `conf/base/`, and do not name a local secrets file `*.yaml` or `*.json`: `kedro package` excludes only `local/*.yml` (11.1).
- Do not declare an intermediate as `type: MemoryDataset` if the pipeline may run with `ParallelRunner`; the next node cannot read it (section 5.11).
- Do not put a bare or home-made class in `conf/logging.yml` without `KEDRO_LOGGING_MODULE_ALLOWLIST` (section 11.5).
- Do not import the project's `pipelines` object at module level inside `pipeline_registry.py`: it can deadlock
  (`kedro/framework/project/__init__.py:_ProjectPipelines`).

### 1.4 Which Kedro does this project run?

Ask the interpreter: `python -c "import kedro, sys; print(kedro.__version__, sys.executable)"`.

- This is the version that runs. `kedro_init_version` in `pyproject.toml` only says which version the project was made for; Kedro refuses the project when the
  **major** numbers differ and ignores minor and patch differences (`kedro/framework/startup.py:_get_project_metadata`).
- Anything but 1.9.x: read section 2 first, and trust that version's source over this page. This page's facts are for 1.9.0.
- Upstream's extras (`kedro[pydantic]`, `kedro[server]`, `kedro[pandera-pandas]`) are a PyPI notion. The conda-forge package has none, so add the libraries
  yourself: `pydantic >=2.13`; `fastapi >=0.100` and `uvicorn >=0.20` with pydantic for the server; `pandera >=0.24`.

### 1.5 Stop and ask a person when

- a catalog entry needs a credential that is not in the project's configuration;
- a run would overwrite a persisted output that is not versioned and that you did not produce;
- the only fix is to weaken a validator, an assertion or a schema;
- a pipeline writes to a shared store (database, bucket, warehouse) and the environment is not clearly a test one;
- the project's major version differs from the Kedro in the environment;
- upstream's documentation and the code disagree on something the change depends on.

## 2. Coming from older releases

For code, notes and habits from 0.19 to 1.8. The left column fails, or misleads, on 1.9.0. Source: `RELEASE.md` and `docs/about/migration.md` at tag 1.9.0.

| Old | On 1.9.0 | Changed in |
|---|---|---|
| Python 3.10 or older | 3.11 to 3.15 | 1.9 |
| `requirements.txt` in a new project; `pip install ".[dev]"` | Dependencies only in `pyproject.toml`; development tools in the `dev` dependency group. Existing projects are not migrated | 1.9 |
| `class: my_project.logging.X` in `conf/logging.yml` | Refused until `KEDRO_LOGGING_MODULE_ALLOWLIST=my_project.logging` is set | 1.7 |
| `class: StreamHandler`, `cfg://...`, `ext://logging.sys.stdout` | Fully qualified public names only; no `cfg://`; `ext://sys.stdout` works | 1.8 |
| `()` factories in logging configuration | Refused | 1.3 |
| `run_params["runner"]` compared with a `repr` or `'None'` | The runner's class name, for example `SequentialRunner` | 1.8 |
| Generator node behind a `functools.wraps` decorator saved as one object | Streamed chunk by chunk, so the dataset must append | 1.8 |
| Node output that is iterable, but not from a generator function, saved in chunks | Saved whole | 1.4 |
| Explicit `type: MemoryDataset` between nodes with `ParallelRunner` | Fails with a clear error. Older releases handed the next node a meaningless object without an error | 1.8 |
| `catalog.to_config()` without factory patterns | Patterns are included | 1.9 |
| `RUNNER_MODULES_WHITELIST` in `settings.py` | `RUNNER_MODULE_ALLOWLIST`; the old name is ignored | 1.6 |
| `kedro run --async` | Deprecated: `--runner-params=is_async=True`. To be removed in 2.0 | 1.6 |
| Hand-registered pipelines loaded together with all others | `--pipelines X` imports only `X`; see the trap in section 3.4 | 1.5 |
| `kedro run --pipeline X`, `session.run(pipeline_name="X")` | Deprecated: `--pipelines X`, `pipeline_names=["X"]` | 1.2 |
| A project made for another minor version was refused | Only a different **major** number is an error | 1.1.1 |
| `KedroDataCatalog` | Is now `DataCatalog`; the old class is gone | 1.0 |
| `catalog.list()`; `catalog.add(...)`, `add_all`, `add_feed_dict`; `catalog._get_dataset(n)`, `catalog.datasets.n` | `catalog.keys()` or `filter(...)`; `catalog["name"] = dataset_or_data`; `catalog.get(n)` or `catalog[n]` | 1.0 |
| `runner.run()` returned data for some outputs | Returns every pipeline output as `{name: dataset object}`; call `.load()` | 1.0 |
| `runner.run_only_missing()`; `ThreadRunner(extra_dataset_patterns=...)` | `only_missing_outputs=True`; a catch-all pattern in the catalog | 1.0 |
| `session_id` in runner methods and node hooks; `extra_params` | `run_id`; `runtime_params` | 1.0 |
| `kedro.modular_pipeline`, `pipeline(pipe=...)`, `ModularPipelineError` | `kedro.pipeline.Pipeline`, first argument `nodes`, `PipelineError` | 1.0 |
| `grouped_nodes_by_namespace`; `--namespace x` | `group_nodes_by("namespace")`; `--namespaces x,y`, exact matches | 1.0 |
| Default node name `func([a]) -> [b]` | `func__<8 hex digits>` | 1.0 |
| `kedro catalog list`, `rank`, `resolve`, `create` | `describe-datasets`, `list-patterns`, `resolve-patterns`; `create` is gone | 1.0 |
| `kedro micropkg`, `LambdaDataset` | Removed | 1.0 |
| `CSVDataSet`, `kedro.extras.datasets`; `ConfigLoader`, `TemplatedConfigLoader` | `CSVDataset` in the package `kedro-datasets`; `OmegaConfigLoader` | 0.19 |
| `--params a:1`; `project_version` in `pyproject.toml` | `--params a=1`; `kedro_init_version` | 0.19 |
| `layer:` on a catalog entry | `metadata: {kedro-viz: {layer: ...}}` | 0.19 |
| `_load` and `_save` in custom datasets | `load` and `save`; the old names still work | 0.19.7 |

`node()` and `pipeline()` are not deprecated; upstream prefers the classes `Node` and `Pipeline`. New since 1.2 and easy to miss: typed parameters (4.10),
dataset validation (5.10), the inspection API, the server and `KedroServiceSession` (12), `validate_deployment_grouping` (11.4). No 2.0 exists.

How to move a project up: read `RELEASE.md` from its release onward; run the project's tests once with `-W error::kedro.KedroDeprecationWarning`; check
`conf/logging.yml` and every hook that reads `run_params`; take a snapshot (12.1) before and after and compare.
That flag does not catch `session.run(pipeline_name=...)`: 1.9.0 announces it through the session's logger
(`self._logger.warning` in `kedro/framework/session/session.py`), not through `KedroDeprecationWarning`. Search the
code for `pipeline_name=` instead.

## 3. Project anatomy

### 3.1 Files and what reads them

| Path | Read by | When |
|---|---|---|
| `pyproject.toml` `[tool.kedro]` | `kedro/framework/startup.py:bootstrap_project` | Every project command, and any script that calls it |
| `src/<package>/settings.py` | `settings`, a dynaconf object | On first access to a setting; `validate_settings()` imports it when a session is created |
| `src/<package>/pipeline_registry.py` | `pipelines`, a lazy mapping | On first access to the mapping, by calling `register_pipelines()` |
| `src/<package>/pipelines/<name>/__init__.py` | `find_pipelines()` | When the registry function runs; must expose `create_pipeline` |
| `src/<package>/pipeline.py` | `find_pipelines()` | Optional single-pipeline layout; its result becomes `__default__` |
| `src/<package>/cli.py` | `KedroCLI.project_groups` | Optional; must define a Click group named `cli` |
| `src/<package>/hooks.py` | Nothing by itself | Any module name works; `settings.py` imports it |
| `src/<package>/__main__.py` | `python -m <package>`, the console script | Runs the packaged project (section 11) |
| `conf/base/`, `conf/<env>/` | The configuration loader | On each access to a configuration type |
| `conf/logging.yml` | `kedro/framework/project/__init__.py:_ProjectLogging` | When `kedro.framework.project` is first imported, and only relative to the **current directory** |
| `.telemetry` | `kedro-telemetry` | Every command and every catalog creation |
| `templates/pipeline/` | `kedro pipeline create` | Optional Cookiecutter template that replaces the built-in one |

Mandatory for `kedro run`: `pyproject.toml` with `[tool.kedro]`, and `pipeline_registry.py`. If `settings.py` is missing Kedro logs "No 'settings.py' found,
defaults will be used." and goes on (`validate_settings`). Upstream's minimal-project page still tells you to create an empty one
(`docs/create/minimal_kedro_project.md`). `data/`, `notebooks/`, `docs/` and `tests/` are convention only.

A directory is a Kedro project when its `pyproject.toml` contains the text `[tool.kedro]`. The CLI walks up from the current directory to find it
(`kedro/utils.py:find_kedro_project`), so project commands work from a subfolder. Two things do not follow that walk: `conf/logging.yml` and the `dist/`
folder of `kedro package`. Run from the root.

### 3.2 `[tool.kedro]`

Source: `kedro/framework/startup.py:_get_project_metadata`.

| Key | Required | Default | Note |
|---|---|---|---|
| `package_name` | Yes | | Import name; may be dotted (this repository uses `pyforge.atlas`) |
| `project_name` | Yes | | Human-readable |
| `kedro_init_version` | Yes | | Only the major number is compared |
| `source_dir` | No | `src` | Must exist and lie inside the project; added to `sys.path` and `PYTHONPATH` |
| `tools`, `example_pipeline` | No | None | Written by `kedro new`; used by telemetry |

Any other key raises `RuntimeError: Found unexpected keys in 'pyproject.toml'`. Put your own settings elsewhere, for example `[tool.<project>]`. Telemetry
writes its own table, `[tool.kedro_telemetry]`.

With a dotted `package_name`, running and configuring work, but `kedro pipeline create` and `delete` build the path as `source_dir / package_name`. For
`pyforge.atlas` that is `src/pyforge.atlas/`, not `src/pyforge/atlas/` (`kedro/framework/cli/pipeline.py:create_pipeline`) **[inferred]**. Create it by hand
there.

### 3.3 `settings.py`: every setting

From `kedro/framework/project/__init__.py:_ProjectSettings`. The list is closed; Kedro ignores other names.

| Setting | Default | Accepts | Checked |
|---|---|---|---|
| `CONF_SOURCE` | `"conf"` | Path, relative to the project | No |
| `HOOKS` | `()` | Iterable of hook **instances** | A class raises `TypeError` |
| `DISABLE_HOOKS_FOR_PLUGINS` | `()` | Distribution names, for example `"kedro-viz"` | No |
| `CONTEXT_CLASS` | `KedroContext` | Subclass of it | Yes |
| `SESSION_CLASS` | `KedroSession` | Class that has `AbstractSession` among its ancestors | Yes |
| `SESSION_STORE_CLASS` | `BaseSessionStore` | Subclass of it | Yes |
| `SESSION_STORE_ARGS` | `{}` | Constructor arguments; `path` defaults to `<project>/sessions` | At instantiation |
| `CONFIG_LOADER_CLASS` | `OmegaConfigLoader` | Class that has `AbstractConfigLoader` among its ancestors | Yes |
| `CONFIG_LOADER_ARGS` | `{"base_env": "base", "default_run_env": "local"}` | Keyword arguments of the loader | At instantiation |
| `DATA_CATALOG_CLASS` | `DataCatalog` | Class whose no-argument instance meets `CatalogProtocol` | Yes |
| `DATASET_VALIDATION` | `True` | Boolean | No |
| `RUNNER_MODULE_ALLOWLIST` | `()` | Module prefixes the HTTP server may import a runner from | No |

- Assigning a setting **replaces** the default, including a whole dictionary (section 4.8).
- `DATA_CATALOG_CLASS` is used by `session.run()` with the sequential and thread runners. `ParallelRunner` always gets `SharedMemoryDataCatalog`, and
  `context.catalog` always builds a plain `DataCatalog` (`kedro/framework/context/context.py:KedroContext.catalog`).
- The default session store keeps nothing: `BaseSessionStore.save` only logs. For run history, write a store subclass or a hook.
- An import error inside `settings.py` appears at `KedroSession.create`, through `validate_settings`.

### 3.4 `pipeline_registry.py`

The module must define `register_pipelines() -> dict[str, Pipeline]`. The generated body is:

```python
def register_pipelines() -> dict[str, Pipeline]:
    pipelines = find_pipelines(raise_errors=True)   # from kedro.framework.project
    pipelines["__default__"] = sum(pipelines.values())
    return pipelines
```

`find_pipelines(raise_errors=False, pipelines_to_find=None)` imports each directory under `<package>.pipelines` (skipping `__pycache__` and names that start
with `.`), calls `create_pipeline()`, and returns `{directory name: Pipeline}`. With `raise_errors=False` a broken module gives a `UserWarning` and is left
out, so a run can succeed without it. Prefer `True`.

**Trap: selective loading and hand-registered names.** `kedro run --pipelines X`, `kedro registry describe X` and the catalog commands with `--pipeline X`
tell `find_pipelines` to load only `X`. Two consequences **[obs]**:

1. `X` was added by hand and is not a directory. With `raise_errors=True`, `find_pipelines` raises
   `ImportError: An error occurred while importing the '<package>.pipelines.X' module.` before your line that adds `X` runs. A misspelt pipeline name gives
   the same error.
2. Your registry builds one pipeline from another, for example `pipelines["b"] = Pipeline(pipelines["a"], tags="t")`, and someone runs `--pipelines c`. Then
   `pipelines["a"]` raises `KeyError` inside the registry. `session.run` catches any `KeyError` there and reports `Failed to find the pipeline named 'c'`,
   even though `c` exists.

Ways out of both: give each named pipeline its own directory; or use `raise_errors=False`, which turns case 1 into a warning and still returns `X`, and guard
derived pipelines with `if "a" in pipelines`.

The project in this repository (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipeline_registry.py`) shows two good habits. It seeds the sum,
`sum((...), Pipeline([]))`, so an empty project gives a `Pipeline` and not the integer 0. And it keeps pipelines that read other pipelines' output **out** of
`__default__`: Kedro sees no edge between a node that reads a file and the node that writes it under another dataset name, so it may run the reader first.

### 3.5 What `bootstrap_project` and `configure_project` do

- `bootstrap_project(path)`: reads the metadata, adds `source_dir` to `sys.path` and `PYTHONPATH`, then calls `configure_project(package_name)`. For source
  code.
- `configure_project(package_name, preserve_logging=False)`: points `settings` and `pipelines` at the package's modules and sets the package's logger to INFO.
  Use it with a packaged project, and at the start of a process you spawn yourself. `preserve_logging=True` leaves handlers added at run time alone. Calling
  either function twice is safe; pipelines already loaded are cleared.

## 4. Configuration

### 4.1 `OmegaConfigLoader`

`kedro/config/omegaconf_config.py:OmegaConfigLoader(conf_source, env=None, runtime_params=None, *, config_patterns=None, base_env=None, default_run_env=None, custom_resolvers=None, merge_strategy=None, ignore_hidden=True, restrict_runtime_params_type_selection=False)`.
The last argument refuses a catalog `type` chosen through `runtime_params`; set it when those come from an untrusted caller. For a long-lived process there is
`LazyOmegaConfigLoader` (section 12.4).

Use it like a dictionary: `loader["parameters"]`, `loader["catalog"]`. Each access **reads the files again**; nothing is cached unless you assign a key,
`loader["credentials"] = {...}`, which then bypasses the files. `loader.get(key)` returns a default for an unknown key, not for missing files.

### 4.2 Which files are loaded

| Key | Default patterns |
|---|---|
| `catalog` | `catalog*`, `catalog*/**`, `**/catalog*` |
| `parameters` | `parameters*`, `parameters*/**`, `**/parameters*` |
| `credentials` | `credentials*`, `credentials*/**`, `**/credentials*` |
| `globals` | `globals.yml` |

- They are glob patterns. The code's docstring calls them regular expressions; they are passed to `fsspec`'s `glob`.
- Only `.yml`, `.yaml` and `.json` files count.
- `globals.yml` is an exact name: `globals.yaml` and `globals_x.yml` are not read.
- Files and folders whose name starts with `.` are skipped unless `ignore_hidden=False`.
- `config_patterns` in `CONFIG_LOADER_ARGS` **adds or replaces** keys; the other defaults stay. Add a key for any other configuration, for example
  `"spark": ["spark*", "spark*/**"]`, and read it with `loader["spark"]`.
- `conf_source` may be a folder, a `.tar.gz` or `.zip` archive, or a remote URL (`s3://`, `gs://`, `abfs://`, `http(s)://` and the others in
  `kedro/utils.py:CLOUD_PROTOCOLS`). An archive on remote storage is not supported (`docs/configure/how_to_configure_project.md`).

### 4.3 Environments and precedence

Two folders are read: `base_env`, then the run environment. The run environment is, first match wins:

1. `--env` on the command line, or `env=` in `KedroSession.create`;
2. the environment variable `KEDRO_ENV`;
3. `default_run_env` in `CONFIG_LOADER_ARGS` (`local`).

Only those two are read. There is no chain of three: `--env prod` reads `base` and `prod`, and **not** `local`.

Both folders must exist, or the loader raises `MissingConfigException: Given configuration path either does not exist or is not a valid directory`. If the two
names are equal, the folder is read once.

### 4.4 Merge rules

Inside one environment:

- Files are merged together. A top-level key that appears in two files raises `ValueError: Duplicate keys found in ...`.
- For `parameters`, the comparison is on full paths: two files may both have `model:` if no leaf such as `model.lr` repeats.
- Top-level keys that start with `_` are exempt from the check. They are dropped from the result for every type **except `parameters`**, where they stay
  **[docs differ]**.
- A key repeated inside a single file fails in the YAML reader with `found duplicate key`.

Between base and run environment, per type, `merge_strategy={"parameters": "soft"}`:

- `destructive` (default): the run environment's **top-level key replaces the whole base key**. Sibling values under it are lost.
- `soft`: a deep merge; the run environment wins on conflicts.

Interpolation is resolved **inside each environment before the two are merged**. So `${_bucket}` in `conf/prod/catalog.yml` cannot see `_bucket` in
`conf/base/catalog.yml`. Use `globals` for a value that must cross environments. `LazyOmegaConfigLoader(interpolation_scope="merged")` merges first (section
12.4).

### 4.5 Runtime parameters

`kedro run --params a=1,b.c=2` or `KedroSession.create(runtime_params={...})`.

- They are merged into `parameters`, including keys no file defines.
- They are visible to the resolver `${runtime_params:key}` in every type except `globals`.

**Trap: siblings.** `--params model.lr=0.1` with a base file holding `model: {lr: 1, epochs: 5}`. The code merges the runtime values into each environment's
own files, then applies the merge strategy (`kedro/config/omegaconf_config.py:load_and_merge_dir_config`, `_destructive_merge`):

- the run environment has at least one `parameters*` file (even an empty one): `epochs` is **lost** under the default strategy **[obs]**;
- it has none: that environment contributes nothing, so `epochs` **survives** **[obs]**.

The same command therefore gives different parameters on two machines. Set `"merge_strategy": {"parameters": "soft"}` if you take nested runtime parameters.

Parsing (`kedro/framework/cli/utils.py:_split_params`): the string is split on every comma, then on the first `=`. Values are read as YAML scalars, so `x=02`
becomes the integer 2 and `x=true` a boolean. A list or a value with a comma cannot be passed; use a `--config` file or the Python API.

### 4.6 Interpolation and resolvers

| Form | Meaning | Works in |
|---|---|---|
| `${key.sub}` | Another key of the same type and environment | All |
| `${_template.type}` | A hidden template key (needed in the catalog, where a bare key would be a dataset entry) | All |
| `${globals:key.sub}`, `${globals:key, default}` | Value from `globals.yml` | All but `globals` itself |
| `${runtime_params:key}`, `${runtime_params:key, default}` | Runtime value | All but `globals` |
| `${oc.env:NAME}` | Environment variable | **`credentials` only** |
| `${name:arg1,arg2}` | A custom resolver | All |

- Kedro removes OmegaConf's `oc.env` when a loader is created and puts it back only while it reads credentials. To use environment variables elsewhere,
  register a resolver yourself. This repository does it so that hosts can be overridden (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/settings.py`):

```python
def _env_or(var: str, default: str = "") -> str:
    return os.environ.get(var) or default

CONFIG_LOADER_ARGS = {"base_env": "base", "default_run_env": "local", "custom_resolvers": {"env_or": _env_or}}
# globals.yml:  api: ${env_or:API_BASE_URL,https://example.org}
```

- Resolvers live in a registry shared by the whole process. A name that is already registered is **kept**, so a second loader's different function is silently
  ignored **[obs]**. This matters in tests and after `%reload_kedro`. To replace it, or to cache results, give a tuple:
  `{"name": (function, {"replace": True, "use_cache": True})}`.
- `globals` keys that start with `_` cannot be read by the resolver.
- A nested default works: `${runtime_params:random, ${globals:seed}}`.

### 4.7 Credentials

- `conf/<env>/credentials*.yml` holds blocks; a catalog entry names one with `credentials: <block>`.
- A **string** under any `credentials` key, at any depth of nested dictionaries, is replaced by the block of that name
  (`kedro/io/catalog_config_resolver.py:_resolve_credentials`). Lists are not searched.
- Resolution happens when the catalog is created, for **all** entries. One entry that names a missing block stops every run, even of pipelines that do not use
  it: `KeyError: "Unable to find credentials 'x': ..."`. Give optional sources an empty block (`x: {}`) in environments that lack the secret, or read the
  secret from the environment inside the dataset. The project here does the second for one source, for this reason
  (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/credentials.py`).
- No credentials file at all is fine: Kedro logs at DEBUG level and uses an empty dictionary.
- To load secrets from a manager, set `context.config_loader["credentials"]` in an `after_context_created` hook (`docs/extend/hooks/common_use_cases.md`).

### 4.8 Traps in `CONFIG_LOADER_ARGS`

The setting replaces the default dictionary. If you write only `{"merge_strategy": {...}}`, then `base_env` and `default_run_env` become empty strings, and
both "environments" are the configuration root itself. The `**/` patterns then find files in `conf/base/` and `conf/local/` as if they were one environment,
which ends in a duplicate-key error as soon as both define one key **[obs]**; upstream's 0.19 migration notes tell you to declare both keys. Always start from
`{"base_env": "base", "default_run_env": "local"}` and add to it.

### 4.9 Reading configuration outside a session

```python
loader = OmegaConfigLoader(conf_source="conf", base_env="base", default_run_env="local")   # add your resolvers and merge_strategy
catalog_config = loader["catalog"]
```

Catch `kedro.config.MissingConfigException` around `loader["credentials"]` if the project may have none. A loader made by hand knows nothing about
`settings.py` or `--params`. In code that has a session, use `session.load_context().config_loader` or `context.params`. Relative `filepath` values stay
relative here; only the context makes them absolute (section 5.2).

### 4.10 Typed parameters

If a node function's argument is annotated with a Pydantic v2 model or a dataclass, and its input is `params:<key>`, Kedro builds that object from the
configuration before any node runs (`kedro/validation/parameter_validator.py`).

- Pydantic must be 2.x (`kedro[pydantic]`, or the package itself). Pydantic checks values. A dataclass checks only that the field names fit: it is built with
  `Model(**value)`, so a wrong type passes.
- `Model | None` works. A union of two models is skipped with a warning. Other hints are ignored.
- `parameters` as an input is not validated **[docs differ]**.
- Scope: `session.run(pipeline_names=["x"])` inspects `x` only. A run of `__default__`, and `context.params` read in a hook or notebook, inspects every
  registered pipeline.
- If two pipelines type one key differently, the last one inspected wins, with a warning.
- Failures are collected into one `ParameterValidationError: Parameter validation failed:` with a line per key.

### 4.11 Configuration failures

| Message | Cause | Fix |
|---|---|---|
| `MissingConfigException: Given configuration path either does not exist or is not a valid directory: ...` | The base or run environment folder is absent | Create it; keep a `.gitkeep` in `conf/local` |
| `MissingConfigException: No files of YAML or JSON format found in ... matching the glob pattern(s): [...]` | No matching file in either folder | Add the file, or correct `config_patterns` |
| `ValueError: Duplicate keys found in A and B: k` | Two files of one environment define `k` | Merge them, or prefix a template key with `_` |
| `ParserError: Invalid YAML or JSON file ..., unable to read line N, position M.` | Syntax | Fix the file; N counts from 0 |
| `InterpolationResolutionError: Globals key 'x' not found and no default value provided.` | No such key in `globals.yml` of either environment | Add it, or give a default |
| `InterpolationResolutionError: Runtime parameter 'x' not found and no default value provided.` | `--params x=...` missing; also met by catalog commands, which take no `--params` | Give a default in the interpolation |
| ``UnsupportedInterpolationType: The `runtime_params:` resolver is not supported for globals.`` | `runtime_params` in `globals.yml` | Use it in the catalog or parameters, with a global as default |
| `UnsupportedInterpolationType` naming `oc.env` | Environment lookup outside credentials | A custom resolver (section 4.6) |
| `InterpolationKeyError: Interpolation key '_x' not found` | `${_x}` is defined in the other environment | Repeat it there, or use `globals` (section 4.4) |
| `KeyError: "No config patterns were found for 'x' in your config loader"` | `loader["x"]` without a pattern | Add `config_patterns["x"]` |
| `ValueError: Merging strategy x not supported. The accepted merging strategies are ['soft', 'destructive'].` | Misspelt strategy | `soft` or `destructive` |
| `UserWarning: Parameters not found in your Kedro project config.` | No parameters file | Harmless if you use none |

## 5. The Data Catalog

### 5.1 Entry grammar

```yaml
companies:                          # dataset name, used in node inputs and outputs
  type: pandas.CSVDataset           # required
  filepath: data/01_raw/companies.csv
  load_args: {sep: ","}             # passed to the dataset's constructor
  save_args: {index: false}
  credentials: dev_s3               # name of a block in credentials.yml
  versioned: true                   # adds a version folder on each save
  validator: my_pkg.schemas.Companies   # handled by the catalog
  metadata:                         # ignored by Kedro, read by plugins
    kedro-viz: {layer: raw}
```

| Key | Who consumes it |
|---|---|
| `type` | Kedro. Removed before the constructor is called |
| `versioned` | Kedro. `true` becomes `version=Version(load, save)` for the constructor |
| `version` | Reserved. Dropped with a warning if you write it |
| `validator` | The catalog. Never reaches the dataset |
| `credentials` | Kedro replaces the name by the block; the constructor receives the dictionary |
| Everything else | The dataset's constructor, as keyword arguments. `metadata` included |

An unknown key therefore gives `DatasetError: ... must only contain arguments valid for the constructor of ...`. This also happens when you write `metadata:`
on a custom dataset whose constructor has no `metadata` argument.

`type` lookup tries, in order, `kedro.io.<type>`, `kedro_datasets.<type>`, then `<type>` as a full path (`kedro/io/core.py:_DEFAULT_PACKAGES`,
`parse_dataset_definition`). So `MemoryDataset`, `pandas.CSVDataset` and `my_package.datasets.MyDataset` all work. A name that ends in `Set` gives a warning
about the lower-case spelling. A Python class object is accepted in place of the string when you build the configuration in code.

An entry that is not a dictionary, or has no `type`, fails when the catalog is built. The message says to prefix a template key with `_`.

### 5.2 Paths

When a session or context builds the catalog, relative values under the keys `filename`, `filepath` and `path`, at any depth of nested dictionaries, become
absolute under the project folder (`kedro/framework/context/context.py:_convert_paths_to_absolute_posix`). Remote URLs are left alone. So runs do not depend
on the current directory. Two consequences:

- `DataCatalog.from_config(...)` called by you does not do this. Relative paths then depend on the current directory.
- A key called `path` or `filename` inside `load_args` is rewritten too.

### 5.3 Dataset factories

A name with `{` is a pattern: `"{name}_data": {type: pandas.CSVDataset, filepath: data/{name}.csv}`. Quote it in YAML.

Resolution of a name (`kedro/io/catalog_config_resolver.py:CatalogConfigResolver.resolve_pattern`):

1. an explicit entry;
2. the dataset patterns, in ranked order;
3. the user's catch-all pattern (nothing outside the braces, such as `"{default}"`), with a warning in the log;
4. the runtime pattern: `MemoryDataset`, or `SharedMemoryDataset` for `ParallelRunner`. Only during a run, or with
   `catalog.get(name, fallback_to_runtime_pattern=True)`.

Ranking: more characters outside the braces first; then more placeholders; then alphabetical. `kedro catalog list-patterns` prints the ranked list, with the
runtime pattern last.

- Matching uses the `parse` library, so a placeholder can match text that contains dots or slashes.
- Every placeholder in the body must be in the name, or the catalog raises
  `DatasetError: Incorrect dataset configuration provided. Keys used in the configuration {...} should present in the dataset pattern name ...`.
- Placeholders are filled in every string at any depth, in dictionaries and lists, with `str.format_map`.
- Only one catch-all is allowed: `Multiple catch-all patterns found in the catalog: ...`.
- A catch-all turns **every** undeclared intermediate into a file. That is useful before a deployment with one task per node, and a surprise otherwise. A
  misspelt dataset name then also resolves, so typos stop being errors.

### 5.4 Versioning

- `versioned: true` stores each save at `<filepath>/<version>/<file name>`. For `data/model.pkl` that is `data/model.pkl/2026-12-24T09.15.00.000Z/model.pkl`.
  The former file path becomes a folder.
- In a `KedroSession` run, every versioned dataset is saved with the **same** version, the session id. The format is `YYYY-MM-DDThh.mm.ss.sssZ` in UTC
  (`kedro/io/core.py:generate_timestamp`). That string is also the `run_id`.
- Loading takes the newest version by name order unless one is pinned (this also works for names that only a pattern or catch-all matches):
  `kedro run --load-versions model:2026-12-24T09.15.00.000Z`, or `load_versions={...}` in `session.run`.
- `Version(load, save)` is a named tuple; `None` means newest and now.
- A version string must be one path component: no `/`, no `\`, not `.` or `..`. Otherwise `DatasetError: Version string '...' is not allowed.`
- `dataset.list_versions(full_path=False)` lists versions, newest first.
- `catalog.load(name, version="...")` returns a copy pinned to that version. On a dataset that is not versioned the argument is ignored without a message.
- All datasets of one catalog must share one save version, or `VersionAlreadyExistsError` is raised.
- Not supported over HTTP(S) paths.

| Message | Cause | Fix |
|---|---|---|
| `VersionNotFoundError: Did not find any versions for ...` | Nothing saved yet, or a plain file sits at the path | Run the producer; or move the file into a version folder |
| `Save path '...' for ... must not exist if versioning is enabled.` | A second save with the same version | Use a new session; do not save twice in one run |
| `Cannot save versioned dataset '...' ... because a file with the same name already exists in the directory.` | Versioning switched on over an existing plain file | Move the file to `<path>/<version>/<name>` |
| `UserWarning: Save version '...' did not match load version '...'` | A pinned load version on a dataset the run also writes | Do not pin intermediates |

### 5.5 Transcoding

Two entries can describe one stored dataset in two formats, `df@spark` and `df@pandas`, with one `filepath`. The part before `@` is its identity.

A name may hold one `@` (`Expected maximum 1 transcoding separator`). A node may not read and write the same base name, and two nodes may not write two
formats of it. Within one pipeline, do not use the bare name beside a transcoded one:
`The following datasets are used with transcoding, but were referenced without the separator`. Selection options accept the bare name or the full one.

### 5.6 In-memory datasets

| Class | Use | Copying |
|---|---|---|
| `MemoryDataset` | Default for any undeclared dataset; also holds parameters | `copy_mode`: `deepcopy`, `copy`, `assign` |
| `SharedMemoryDataset` | Default with `ParallelRunner`; data lives in a manager process | Always pickled |
| `CachedDataset` | Wraps another dataset and keeps its data in memory after the first load or save | `copy_mode` of its internal memory dataset |

`copy_mode` is inferred when not given (`kedro/io/memory_dataset.py:_infer_copy_mode`): pandas DataFrame and NumPy array → `copy`; any other class named
`DataFrame` (Spark, Polars) and Ibis tables → `assign`; everything else → `deepcopy`. The copy happens on save **and** on load. For a large model or a client
object that cannot be deep-copied, declare the entry as `{type: MemoryDataset, copy_mode: assign}`. With `assign`, nodes share the object and see each other's
changes.

`CachedDataset` takes `dataset: {type: ..., filepath: ...}`. Put `versioned: true` on the outer entry, not the inner one. `ParallelRunner` refuses it.

An in-memory dataset is **released** when its last reader has run (`kedro/runner/runner.py:_release_datasets`). After a run, only free inputs and final
outputs still hold data. To look at an intermediate, persist it or make it a final output with `--to-outputs`.

### 5.7 The `DataCatalog` API (`kedro/io/data_catalog.py`)

| Call | Behaviour |
|---|---|
| `DataCatalog(datasets=None, config_resolver=None, load_versions=None, save_version=None, validation_enabled=True)` | Build from dataset objects |
| `DataCatalog.from_config(catalog, credentials=None, load_versions=None, save_version=None, validation_enabled=True)` | Build from dictionaries; datasets stay unbuilt until used |
| `catalog["x"]` | Dataset object; `DatasetNotFoundError` if unknown |
| `catalog["x"] = value` | Registers a dataset object, or wraps any other value in a `MemoryDataset`; replacing logs a warning |
| `catalog.get("x", fallback_to_runtime_pattern=False, version=None)` | Dataset or `None` |
| `"x" in catalog` | True for entries and for names a pattern or catch-all matches |
| `catalog.load("x", version=None)`, `catalog.save("x", data)` | With validation; failures are prefixed with the dataset name |
| `catalog.exists("x")` | False when the dataset is unknown |
| `catalog.release("x")`, `catalog.confirm("x")` | `confirm` needs a dataset with that method |
| `catalog.keys()`, `.values()`, `.items()`, `len()`, iteration | `values` and `items` build every dataset. Parameters are included |
| `catalog.filter(name_regex=None, type_regex=None, by_type=None)` | Names; `re.search` semantics; does not list names that only a pattern matches |
| `catalog.get_type("x")` | Full class path, without building the dataset |
| `catalog.config_resolver` | `list_patterns()`, `resolve_pattern(name)`, `match_dataset_pattern(name)` and others |
| `catalog.to_config()` | `(catalog, credentials, load_versions, save_version)`; keeps factory patterns, leaves out in-memory datasets and the runtime default pattern |
| `catalog.validators`, `catalog.validator_specs` | Declared validators |

Not supported: `del catalog["x"]`, `pop`, `update`.

`describe_datasets`, `list_patterns` and `resolve_patterns` come from `CatalogCommandsMixin`. They exist on the catalog a session builds, not on a plain
`DataCatalog()`. That is why run errors name the class `DataCatalogWithCatalogCommandsMixin`.

`context.catalog` is a property that **rebuilds the catalog on each access**, and fires `after_catalog_created` each time. Keep it in a variable. This
repository's read path does so on purpose (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/provenance.py`).

### 5.8 Lazy creation

`from_config` checks only that each entry is a dictionary with a `type`, that credentials exist and that patterns are consistent. A wrong class name or
argument appears when the dataset is first used. During a run that is the warm-up: the runner builds every dataset of the pipeline before the first node
(`kedro/runner/runner.py:AbstractRunner.run`). A run never checks entries that no pipeline uses; `kedro catalog resolve-patterns` does (also section 10.4).

### 5.9 Writing a custom dataset

Implement these on a subclass of `kedro.io.AbstractDataset[InputType, OutputType]`:

| Method | Required | Contract |
|---|---|---|
| `load(self)` | Yes | Return the data. Any exception is wrapped in `DatasetError` |
| `save(self, data)` | Yes | Return nothing. `None` is refused before your code runs |
| `_describe(self) -> dict[str, Any]` | Yes | String keys; used in every log line and error, so keep it cheap and free of secrets |
| `_exists(self) -> bool` | For persistent data | Default logs a warning and returns `False`, so `--only-missing-outputs` would always run the producer |
| `_release(self)` | If you cache | Drop cached data |

`load` and `save` are the public names. `_load` and `_save` still work: when a class defines them, they are copied over `load` and `save`
(`kedro/io/core.py:AbstractDataset.__init_subclass__`). Define one spelling, not both. If you subclass a dataset whose parent defines `_load`, override
`_load`: a new `load` in your class is replaced by the parent's `_load` **[obs]**.

```python
from pathlib import PurePosixPath
from typing import Any

import fsspec
from kedro.io import AbstractVersionedDataset, Version
from kedro.io.core import get_filepath_str, get_protocol_and_path

class TextLinesDataset(AbstractVersionedDataset[list[str], list[str]]):
    def __init__(self, *, filepath: str, version: Version | None = None,
                 credentials: dict[str, Any] | None = None, metadata: dict[str, Any] | None = None):
        protocol, path = get_protocol_and_path(filepath, version)
        self._protocol = protocol
        self._fs = fsspec.filesystem(protocol, **(credentials or {}))
        self.metadata = metadata
        super().__init__(PurePosixPath(path), version, exists_function=self._fs.exists,
                         glob_function=self._fs.glob)

    def load(self) -> list[str]:
        with self._fs.open(get_filepath_str(self._get_load_path(), self._protocol), "r") as f:
            return f.read().splitlines()
```

```python
    def save(self, data: list[str]) -> None:
        path = get_filepath_str(self._get_save_path(), self._protocol)
        self._fs.makedirs(str(PurePosixPath(path).parent), exist_ok=True)
        with self._fs.open(path, "w") as f:
            f.write("\n".join(data))

    def _describe(self) -> dict[str, Any]:
        return {"filepath": self._filepath, "protocol": self._protocol, "version": self._version}

    def _exists(self) -> bool:
        return self._fs.exists(get_filepath_str(self._get_load_path(), self._protocol))
```

Shape from `docs/extend/how_to_create_a_custom_dataset.md`. Run once on a local file, plain and versioned **[obs]**. Rules that are easy to miss:

- For a versioned dataset, subclass `AbstractVersionedDataset`, accept `version`, call `super().__init__`, and take paths only from `_get_load_path()` and
  `_get_save_path()`. `get_protocol_and_path(filepath, version)` refuses a version on HTTP(S).
- `version` is passed only if the entry says `versioned: true`, or the class has an attribute `versioned = True`.
- Accept `metadata` and store it as `self.metadata`; hooks and plugins read it.
- Name the location argument `filepath`, `path` or `filename`, or relative paths will not be made absolute.
- The constructor's arguments are recorded for `to_config`: keep them plain. Open no connection there, because catalog commands build every dataset.
- Class attribute `_SINGLE_PROCESS = True` makes `ParallelRunner` refuse the dataset. Use it when the object cannot be pickled or must not be shared.
- `_EPHEMERAL = True` marks data that does not outlive the run. The resume hint and `--only-missing-outputs` use it.
- The wrapper replaces your exception's type by `DatasetError`. Callers find yours in `__cause__`. Tests must expect `DatasetError`. `save` lets
  `FileNotFoundError` and `NotADirectoryError` through unwrapped.
- With `ParallelRunner` the object must be picklable: no lambdas, open handles or locks as attributes.

In this repository, `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/incremental_parquet.py` composes an inner `pandas.ParquetDataset` and
refuses `version` with a `ValueError`, because an inner dataset would give two version schemes. A sound pattern for a wrapper.

### 5.10 Dataset validation

```yaml
validator:                                  # inside a catalog entry; a bare class path is the short form
  class: my_pkg.schemas.CompaniesSchema
  "on": [load, save]                        # default: both
  severity: error                           # or warn: log and pass the data on unchanged
  enabled: true
  skip_load_after_save: false
  options: {lazy: true}
```

- Accepted: a Pandera `DataFrameModel` or `DataFrameSchema` (`kedro[pandera-pandas]`, `kedro[pandera-polars]`); a class with `validate(data)`, built with
  `options`; an instance with that method; a plain function.
- A validator **class** must return the data, changed or not. If `validate` returns `None`, a save fails with `Saving 'None' to a 'Dataset' is not allowed`,
  and a validator for `load` only hands `None` to the node **[obs]**. A plain function may return `None`, which means "unchanged".
- With `severity: warn` the failing data goes on **as it was**, without the validator's conversions. So a node may see text in one run and numbers in the
  next.
- One validator per dataset. An unquoted `on:` is read by YAML as `True`; Kedro repairs that.
- Failure raises `DataValidationError`, a `DatasetError`, with all failed checks in one bounded message. A bad declaration raises
  `ValidationConfigurationError`: an unknown key or value when the catalog is built, a class that cannot be imported only at the first load or save **[obs]**.
- Off switches: `enabled: false`; `DATASET_VALIDATION = False`; `KEDRO_DATASET_VALIDATION=0`, which wins over the rest.
- On demand: `from kedro.validation import validate_dataset, validate_catalog`. They return results instead of raising, and ignore the off switches.
- Replacing an entry with `catalog["x"] = data` drops its validator **[obs]**. Data injected through `runtime_datasets` (section 12.2) keeps it.

### 5.11 Threads and processes

- The catalog has no locks. The runner builds every dataset before nodes start, so there is no race on first use. If you share one between threads, do the
  same.
- With `ThreadRunner` and with `is_async`, one dataset object may be used from several threads. Upstream requires datasets to be thread-safe for asynchronous
  mode (`docs/build/run_a_pipeline.md`).
- With `ParallelRunner` each task pickles the catalog. Changes a worker makes to a dataset object are lost, except in a `SharedMemoryDataset`.
- So an explicit `type: MemoryDataset` for an intermediate cannot be read by the next node under `ParallelRunner`:
  `Data for MemoryDataset has not been saved yet.` Upstream's test pins this (`tests/runner/test_parallel_runner.py:test_memory_dataset_output`). Drop the
  entry, or persist it.

## 6. Nodes and pipelines

### 6.1 `Node`

`Node(func, inputs, outputs, *, name=None, tags=None, confirms=None, namespace=None, preview_fn=None)`; `node(...)` is a function with the same arguments.
Source: `kedro/pipeline/node.py`.

| `inputs` | The function is called as |
|---|---|
| `None` | `f()` |
| `"a"` | `f(a)` |
| `["a", "b"]` | `f(a, b)`, in this order; `*args` works |
| `{"x": "a", "y": "b"}` | `f(x=a, y=b)`; keys are **argument names**, values dataset names |

| `outputs` | The function must return |
|---|---|
| `None` | Nothing; a returned value is ignored with a `UserWarning` |
| `"a"` | The data |
| `["a", "b"]` | A list or tuple of the same length |
| `{"k1": "a", "k2": "b"}` | A dictionary with exactly these keys; keys are **returned keys**, values dataset names |

- Tuples are not accepted for `inputs` or `outputs`; use lists.
- The signature is checked when the node is created, with `inspect.signature(...).bind`, so a mismatch fails when the pipeline is imported. C functions are
  not checked.
- `name` and `tags`: letters, digits, `_`, `-`, `.` only.
- Without `name`, the name is `<function>__<8 hex digits>`, from a SHA-256 of module, function, inputs and outputs. It is stable between runs, and changes
  when any of them changes. With a namespace the full name is `<namespace>.<name>`.
- A dataset name with a `.` that does not belong to the node's namespace gives one warning per process. The dot is reserved for namespaces.
- `functools.partial` works, with a warning about readable names; its default name is `partial(<function>)__<hash>`. Use `functools.update_wrapper`. An object
  with `__call__` takes the name of its class.
- `confirms`: names of datasets whose `confirm()` is called after the node succeeds (used by incremental datasets).
- `preview_fn` is experimental: a function without arguments that returns one of four preview objects (`kedro/pipeline/preview_contract.py`).

`node.run({"a": 1})` runs one node with given data and returns `{"output name": value}`. It also checks how your return value maps to the outputs.

### 6.2 Generator nodes

If the function is a generator function, also behind a `functools.wraps` decorator or `functools.partial` **[obs]**, each yielded chunk is saved with its own
`catalog.save` call, and the `before_dataset_saved`/`after_dataset_saved` hooks fire per chunk (`kedro/runner/task.py:_streams_generators`). A decorator that
consumes the generator, for example with `list()`, gives one save.

- With several outputs, each yield gives one tuple or dictionary. A returned iterable that is not from a generator function is saved whole.
- The dataset must be able to append. Ordinary datasets overwrite, so only the last chunk would remain. Upstream's example writes a `ChunkWiseCSVDataset`
  whose first save overwrites and later ones append (`docs/build/nodes.md`).
- Not allowed with asynchronous load and save: `Async data loading and saving does not work with nodes wrapping generator functions.`

### 6.3 `Pipeline`

`Pipeline(nodes, *, inputs=None, outputs=None, parameters=None, tags=None, namespace=None, prefix_datasets_with_namespace=True)`; `pipeline(...)` is a
function with the same arguments. `nodes` may mix nodes and pipelines; pipelines are flattened. Order does not matter.

| Attribute or method | Gives |
|---|---|
| `.nodes` | Nodes in execution order |
| `.grouped_nodes` | Layers that could run together |
| `.node_dependencies` | `{node: set of parent nodes}` |
| `.inputs()`, `.outputs()` | Free inputs and final outputs, parameters included in inputs |
| `.all_inputs()`, `.all_outputs()`, `.datasets()` | Every name used |
| `.describe(names_only=True)` | Text with inputs, order and outputs |
| `.to_json()` | JSON with names, inputs, outputs, tags |
| `.group_nodes_by("namespace")`, `.group_nodes_by(None)` | `GroupedNodes(name, type, nodes, dependencies)` for deployment |

Algebra: `a + b` and `a | b` join, `a - b` removes, `a & b` intersects. `sum([a, b])` works. Nodes are equal when name, inputs and outputs are equal, so
joining pipelines that share a node is safe. Two different nodes with one name are an error.

| Filter method | `filter(...)` argument | `kedro run` option | Keeps |
|---|---|---|---|
| `only_nodes_with_tags(*tags)` | `tags` | `--tags` | Nodes with **any** of the tags |
| `only_nodes(*names)` | `node_names` | `--nodes` | These nodes |
| `from_nodes(*names)` | `from_nodes` | `--from-nodes` | These and everything after them |
| `to_nodes(*names)` | `to_nodes` | `--to-nodes` | These and everything before them |
| `from_inputs(*names)` | `from_inputs` | `--from-inputs` | Everything that depends on these datasets |
| `to_outputs(*names)` | `to_outputs` | `--to-outputs` | Everything needed to make these datasets |
| `only_nodes_with_namespaces(list)` | `node_namespaces` | `--namespaces` | Nodes in these namespaces and nested ones |
| `only_nodes_with_inputs`, `only_nodes_with_outputs` | none | none | Direct neighbours only |

`filter` applies each condition to the **original** pipeline and returns the intersection. That differs from chaining the methods. An empty result raises
`ValueError: Pipeline contains no nodes after applying all provided filters.`

### 6.4 Namespaces and reuse

```python
base = Pipeline([Node(train, ["features", "params:options"], "model", name="train")])
active = Pipeline(base, namespace="active", inputs="features")
candidate = Pipeline(base, namespace="candidate", inputs="features",
                     parameters={"params:options": "params:candidate_options"})
```

What a namespace renames (`kedro/pipeline/pipeline.py:Pipeline._rename`):

| Item | Result with `namespace="active"` |
|---|---|
| Node `train` | `active.train` |
| Dataset `model` | `active.model` |
| `params:options` | `params:active.options`, which reads `active: {options: ...}` in the parameters |
| `parameters` | Unchanged |
| Names listed in `inputs`, `outputs`, `parameters` | Unchanged (string or set), or mapped (dictionary) |

- `inputs` may name only free inputs. `outputs` may name final or intermediate outputs, not free inputs. Parameters go in `parameters`, not in `inputs`.
- `prefix_datasets_with_namespace=False` prefixes node names only. Use it when the namespace is there to group nodes for deployment.
- `namespace=` on a single `Node` changes only its name and grouping. Upstream advises against it for deployment grouping (`docs/build/namespaces.md`).
- A namespace that leaves and re-enters along a path gives `UserWarning: Namespace 'x' is interrupted by nodes [...] and thus invalid.` Such a group cannot
  run as one task.

### 6.5 Parameters as inputs

`params:key` gives one value, `params:a.b` a nested one, `parameters` the whole dictionary. Every level of a nested dictionary is registered, so `params:a`
and `params:a.b` both work (`KedroContext._get_parameters`). Prefer the narrowest key: it documents the dependency and lets typed validation work.

### 6.6 What makes a pipeline or node invalid

| Exception and message | Cause |
|---|---|
| `ValueError: Invalid Node definition: first argument must be a function, not '...'` | You passed the result of a call |
| `ValueError: Invalid Node definition: it must have some 'inputs' or 'outputs'.` | Both are `None` |
| `ValueError: Invalid Node definition: 'inputs' type must be one of [String, List, Dict, None], not 'tuple'.` | Tuple or set |
| `TypeError: Inputs of 'f' function expected ['x', 'y'], but got [...]` | Signature mismatch, or a dictionary with keys and values swapped |
| `ValueError: '...' is not a valid node name.` | Space, comma or other character |
| `ValueError: Failed to create node ... due to duplicate output(s) {...}` | One node lists an output twice |
| `ValueError: ... A node cannot have the same inputs and outputs even if they are transcoded` | In-place update; write to a new name |
| `ValueError: Pipeline nodes must have unique names.` | Same name twice; often one pipeline included twice without a namespace |
| `OutputNotUniqueError: Output(s) [...] are returned by more than one nodes.`, `ConfirmNotUniqueError` | Two producers; two nodes confirm one dataset |
| `CircularDependencyError: Circular dependencies exist among the following N item(s)` | A loop |
| `PipelineError: Failed to map datasets and/or parameters onto the nodes provided: x does not exist in the pipeline.` | A name in `inputs`, `outputs` or `parameters` that no node uses |
| `PipelineError: Inputs must not be outputs from another node in the same pipeline`, or `All outputs must be generated by some node within the pipeline` | An intermediate listed in `inputs`, or a free input listed in `outputs` |
| `PipelineError: Parameters should be specified in the 'parameters' argument` | `params:` listed in `inputs` |

An empty `Pipeline([])` is legal. Running it is not.

## 7. Running

### 7.1 What happens in one `kedro run`

Order of events, from `kedro/framework/session/session.py:KedroSession.run`, `kedro/framework/context/context.py` and `kedro/runner/runner.py`:

1. The CLI finds the project, calls `bootstrap_project`, builds the runner object, creates a session.
2. `KedroSession.create`: imports `settings.py`, creates the store (session id, environment, CLI arguments, user name, git commit) and registers hooks.
3. `run()` tells the registry which pipelines were asked for, then `load_context()` → hook `after_context_created`.
4. Pipelines are loaded, joined and filtered. An unknown name or an empty result stops here.
5. The catalog is built: catalog and credentials, validation of typed parameters, parameters added → hook `after_catalog_created`.
6. Hook `before_pipeline_run`.
7. The runner drops nodes whose outputs exist (only with `only_missing_outputs`), builds every dataset, checks that free inputs are known, then runs the
   nodes.
8. Hook `after_pipeline_run`, or `on_pipeline_error` and the exception is raised again.
9. The session closes and saves its store.

Failures in steps 2 to 6 fire **no** error hook. Neither does an exception raised inside `after_pipeline_run`.

### 7.2 Sessions

| | `KedroSession` | `KedroServiceSession` **[experimental]** |
|---|---|---|
| Runs | One successful run per session; a second raises `KedroSessionError` | Many |
| `create(...)` | `project_path, save_on_close=True, env, runtime_params, conf_source` | `session_id, project_path, env, conf_source, serving_mode=False` |
| Runtime parameters | In `create` | In `run` and `load_context` |
| Run id | The session id, a timestamp; you cannot choose it | `run_id=` argument, else a timestamp |
| Session id | Timestamp | UUID unless given |
| Store | `BaseSessionStore` or yours | None |
| Data injection | None | `run(runtime_datasets={...})` (section 12.2) |

`_run_called` is set only after a run succeeds, so a failed `KedroSession` can be run again; the second attempt has the same save version, and versioned
outputs that were already written refuse a second save **[inferred]**. Create a new session instead.

`session.run(...)` arguments: `pipeline_name` (deprecated),
`pipeline_names, tags, runner, node_names, from_nodes, to_nodes, from_inputs, to_outputs, load_versions, namespaces, only_missing_outputs`. Pass a runner
**instance**; a class raises `KedroSessionError: KedroSession expect an instance of Runner instead of a class.`

`session.load_context()` gives a new `KedroContext` each time, with `project_path`, `config_loader`, `env`, `params` and `catalog`. To read data without
running, keep `catalog = session.load_context().catalog` in a variable and call `catalog.load("model_input_table")`.

### 7.3 Runners

| | `SequentialRunner` | `ThreadRunner` | `ParallelRunner` |
|---|---|---|---|
| Constructor | `is_async=False` | `max_workers=None, is_async=False` | `max_workers=None, is_async=False` |
| Executes in | The calling thread, topological order | Thread pool | Process pool |
| Catalog | `DATA_CATALOG_CLASS` | `DATA_CATALOG_CLASS` | `SharedMemoryDataCatalog`, always |
| Needs | Nothing | Thread-safe datasets and node functions | Picklable nodes and datasets; no `_SINGLE_PROCESS` datasets |
| `is_async` | Loads and saves of one node in threads | Ignored with a warning | As sequential |
| Good for | Default; debugging | Input and output waits, Spark, remote storage | CPU-bound Python |

Scheduling in the two pools: every node whose parents are done is submitted at once; when any finishes, the next ready ones are submitted. Workers used:
`min(nodes - layers + 1, max_workers)`; `max_workers` defaults to the CPU count, and is at most 61 on Windows when not given.

After a failure in a pool, no new layer starts, but nodes already submitted run to their end before the exception reaches you, because the pool is closed with
waiting **[inferred]**. Their outputs are saved, and the resume hint does not count them.

`ParallelRunner` details:

- The process start method is Python's default, or the one named in `KEDRO_MP_CONTEXT` (`fork`, `spawn`, `forkserver`; any other value is ignored). Python
  3.14 on Linux defaults to `forkserver`; up to 3.13 it was `fork` (`docs/build/run_a_pipeline.md`). Under `forkserver` and `spawn` each worker imports the
  project again.
- Pickling is checked first: `AttributeError: The following nodes cannot be serialised: ...` or
  `The following datasets cannot be used with multiprocessing: ...`. Causes: lambdas, nested functions, decorators without `functools.wraps`, cloud file
  system clients.
- Used directly from Python, it needs `SharedMemoryDataCatalog`, not `DataCatalog`; a plain catalog fails with a missing attribute, `validate_catalog`.
- Write the script's entry point under `if __name__ == "__main__":`, as Python's `spawn` and `forkserver` require.

A custom runner subclasses `AbstractRunner` and implements `_get_executor(max_workers)` and `_run(pipeline, catalog, hook_manager=None, run_id=None)`. Select
it with `--runner my_pkg.runners.MyRunner`. Upstream's documentation has a `DryRunner` that prints the plan and checks inputs without running nodes
(`docs/build/run_a_pipeline.md`). It is a good first tool for an agent, because Kedro has no built-in dry run.

### 7.4 The result of a run

`session.run()` and `runner.run()` return `{name: dataset object}` for every final output of the filtered pipeline. Call `.load()`. Data is not loaded for
you. With nothing to run under `only_missing_outputs`, the result is `{}`. Log lines worth matching: `Running node: ...`, `Completed node: ...`,
`Completed 3 out of 9 tasks`, `Pipeline execution completed successfully in 1.2 sec.`

### 7.5 Failure and resume

On a node failure the runner logs one of two warnings (`AbstractRunner._suggest_resume_scenario`):

- `No nodes ran. Repeat the previous command to attempt a new run.`
- `There are N nodes that have not run. You can resume the pipeline run from the nearest nodes with persisted inputs by adding the following argument to your previous command: --from-nodes "a,b"`

The hint walks back from the unfinished nodes over in-memory datasets to nodes whose inputs are persisted. It looks at the dataset class (`_EPHEMERAL`), not
at whether the file exists. Repeat **all** other options of the first command, `--params` and `--env` included. The new run has a new run id, so versioned
datasets of the two attempts have different versions.

### 7.6 `only_missing_outputs`

Nodes are examined from the end of the graph. A node runs if it has no outputs, if one of its persistent outputs does not exist, or if a node that will run
needs one of its in-memory or missing outputs. Limits:

- Existence is the only test. Changed code, changed parameters or changed inputs do not cause a run.
- A versioned output counts as existing when any version exists.
- A dataset without `_exists` always looks missing.

### 7.7 Every `kedro run` option

| Option | Value | Config-file key |
|---|---|---|
| `--pipelines` | Comma list of registered names | `pipelines` |
| `--pipeline`, `-p` | One name; deprecated; not together with `--pipelines` | `pipeline` |
| `--nodes`, `-n` | Comma list | `node_names` |
| `--from-nodes`, `--to-nodes` | Comma list | `from_nodes`, `to_nodes` |
| `--from-inputs`, `--to-outputs` | Comma list of datasets | `from_inputs`, `to_outputs` |
| `--tags`, `-t` | Comma list, any-of. The help says "can be used multiple times"; it is declared as a single value, so use commas | `tags` |
| `--namespaces`, `-ns` | Comma list | `namespaces` |
| `--runner`, `-r` | Name in `kedro.runner`, or a dotted path | `runner` |
| `--runner-params` | `max_workers=4,is_async=True` | `runner_params` |
| `--async` | Flag; deprecated | `is_async` |
| `--env`, `-e` | Configuration environment | `env` |
| `--params` | `k=v,k2.sub=v` | `params` (may be a mapping) |
| `--load-versions`, `-lv` | `dataset:version,...` | `load_versions` |
| `--conf-source` | Folder, archive or URL; a local path must exist | `conf_source` |
| `--only-missing-outputs` | Flag | `only_missing_outputs` |
| `--config`, `-c` | YAML file with a top-level `run:` section | none |

- All selection options combine by intersection (section 6.3).
- A config file uses underscores. An unknown key gives ``Key `x` in provided configuration is not valid.`` Command-line options win over the file **[obs]**.
- In the file, lists of names are comma **strings**. A YAML list is not refused but mangled: `pipelines: [a, b]` becomes the one odd list `["['a'", "'b']"]`
  **[obs]**.
- The section name is the name of the running program, so `run` works for `kedro run` only (section 11.2 for packaged projects). A missing section is a plain
  `KeyError`.
- `--async` with `--runner-params=is_async=False` is an error.

```yaml
run:                                        # run_config.yml, used with: kedro run --config run_config.yml
  pipelines: data_processing,data_science
  runner_params: {max_workers: 4}
  params: {model_options: {features: [a, b], test_size: 0.2}}   # the way to pass a list
```

### 7.8 Exit codes

| Code | When |
|---|---|
| 0 | Success. Also when `--only-missing-outputs` finds nothing to do |
| 1 | Any exception in a node, dataset, hook or configuration (a traceback is printed); any `KedroCliError`; `kedro new` rejecting a value |
| 2 | Click usage error: unknown option or command, a badly formed `--params`, a `--conf-source` that does not exist **[obs]** |
| Child's code | `kedro package`, `kedro ipython`, `kedro jupyter`: the code of the program they start |

From `kedro/framework/cli/cli.py:KedroCLI.main`, `kedro/framework/cli/utils.py` and Click's exception classes. The text of a `KedroCliError` goes to standard
output, usage errors and tracebacks to standard error **[obs]**. Warnings never change the code. A pipeline left out by `find_pipelines(raise_errors=False)`
is a warning.

### 7.9 Environment variables

| Variable | Effect |
|---|---|
| `KEDRO_ENV` | Run environment when `--env` is absent |
| `KEDRO_LOGGING_CONFIG` | Path of the logging configuration |
| `KEDRO_LOGGING_MODULE_ALLOWLIST` | Comma list of extra modules that `conf/logging.yml` may name |
| `KEDRO_DATASET_VALIDATION` | `0/false/off` or `1/true/on`; read at every load and save |
| `KEDRO_MP_CONTEXT` | Start method for `ParallelRunner` |
| `KEDRO_DISABLE_TELEMETRY`, `DO_NOT_TRACK` | Any non-empty value switches telemetry off |
| `KEDRO_PROJECT_PATH`, `KEDRO_SERVER_ENV`, `KEDRO_SERVER_CONF_SOURCE` | Used by the HTTP server |
| `COLUMNS`, `LINES` | Width of Rich log lines; set both (`docs/develop/logging.md`) |

## 8. Hooks

### 8.1 Specifications (`kedro/framework/hooks/specs.py`), in firing order for one sequential run

| # | Hook | Arguments | Times |
|---|---|---|---|
| 1 | `after_context_created` | `context` | Once per `load_context()` |
| 2 | `after_catalog_created` | `catalog, conf_catalog, conf_creds, parameters, save_version, load_versions` | Once per catalog built |
| 3 | `before_pipeline_run` | `run_params, pipeline, catalog` | Once |
| 4 | `before_dataset_loaded` | `dataset_name, node` | Per node input, parameters included |
| 5 | `after_dataset_loaded` | `dataset_name, data, node` | Same |
| 6 | `before_node_run` | `node, catalog, inputs, is_async, run_id` | Per node |
| 7 | `after_node_run` | `node, catalog, inputs, outputs, is_async, run_id` | Per successful node, **before** its outputs are saved |
| 7' | `on_node_error` | `error, node, catalog, inputs, is_async, run_id` | Instead of 7 |
| 8 | `before_dataset_saved` | `dataset_name, data, node` | Per output or chunk |
| 9 | `after_dataset_saved` | `dataset_name, data, node` | Same |
| 10 | `after_pipeline_run` | `run_params, run_result, pipeline, catalog` | Once |
| 10' | `on_pipeline_error` | `error, run_params, pipeline, catalog` | Instead of 10 |

CLI hooks (`kedro/framework/cli/hooks/specs.py`): `before_command_run(project_metadata, command_args)` and
`after_command_run(project_metadata, command_args, exit_code)`. For plugins only: entry point group `kedro.cli_hooks`, marker `cli_hook_impl`.

### 8.2 What each hook does not receive

- **Dataset hooks get no run id and no catalog.** Keep the run id in the hook object from `before_pipeline_run`, or use node hooks.
- `after_context_created` has no run id. It has `context.env`, `context.project_path`, `context.config_loader`.
- `after_catalog_created` has no argument called run id, but `save_version` is the same string when the catalog was built by `session.run()`. It is `None`
  when it was built by `context.catalog`.
- `run_params["run_id"]` exists in all three pipeline hooks. The dictionary also has `project_path`, `env`, `kedro_version`, `tags`, `from_nodes`, `to_nodes`,
  `node_names`, `from_inputs`, `to_outputs`, `load_versions`, `runtime_params`, `pipeline_names`, `namespaces`, `runner` (the class name) and
  `only_missing_outputs`. `KedroServiceSession` adds `session_id` and `runtime_datasets` (names only).
- `pipeline_names` is `[]` or `None` for a default run of a `KedroSession`, not `["__default__"]`.
- `conf_creds` holds secrets in clear text. Never log it.
- `inputs` in node hooks holds data, not dataset objects. `run_result` holds dataset objects, not data.
- `on_node_error` fires only for an exception from the node function or from mapping its result. A dataset that fails to load or save fires only
  `on_pipeline_error`.
- `KeyboardInterrupt` and `SystemExit` fire no error hook: the session catches `Exception`.

### 8.3 Writing and registering

```python
import logging
from kedro.framework.hooks import hook_impl

class RunLogHooks:                      # src/<package>/hooks.py; in settings.py: HOOKS = (RunLogHooks(),)
    @hook_impl
    def before_pipeline_run(self, run_params):
        self._run_id = run_params["run_id"]

    @hook_impl
    def after_node_run(self, node, outputs):
        logging.getLogger(__name__).info("%s %s -> %s", self._run_id, node.name, sorted(outputs))
```

- Declare only the arguments you need, by their exact names.
- Never give an argument a default value: pluggy then passes nothing, and you get the default (`docs/extend/hooks/introduction.md`).
- Register instances. A class raises `TypeError: KedroSession expects hooks to be registered as instances.`
- `before_node_run` may return a dictionary `{dataset name: new value}` that replaces inputs of the node. Any other type raises `TypeError`. A name that is
  not an input of the node makes the node fail. Other hooks' return values are ignored.
- To stop bad data **before anything is saved**, raise in `after_node_run`: it sees all outputs of the node before the first save. `before_dataset_saved` runs
  per output, so an earlier output may already be stored. This repository relies on that
  (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/validation.py`). For schema checks, consider a `validator` first (section 5.10).

Order: the last registered runs first. Kedro registers `HOOKS` in order and **then** the plugins, so an installed plugin runs before your hooks, and the last
item of `HOOKS` before the first. Do not depend on it. Use `@hook_impl(tryfirst=True)` or `trylast=True`. The admission hook in this repository needs to run
before every other hook, and says why in `src/shared/packages/pyforge-atlas/src/pyforge/atlas/admission.py`. Plugins register hooks through the entry point
group `kedro.hooks`. `kedro info` lists installed plugins and their groups. Switch one off with `DISABLE_HOOKS_FOR_PLUGINS = ("kedro-viz",)`: the distribution
name, not the module. One hook object lives as long as its session. In a `KedroServiceSession` it is shared by all runs, so per-run state leaks between them;
reset it in `before_pipeline_run`.

### 8.4 Hooks with `ParallelRunner`

Upstream's documentation and the runner's docstring say node and dataset hooks do not run. The code does run them, in the worker process: each task builds a
new hook manager from `settings.HOOKS` and the plugins (`kedro/runner/task.py:Task._run_node_synchronization`), and upstream's tests assert the calls when the
start method is `fork` (`tests/framework/session/test_session_extension_hooks.py`; skipped for other start methods).

What to rely on: **nothing kept in memory**. A worker's hook objects are not the ones that saw `before_pipeline_run`, so `self._run_id` in the example above
would not exist there. Use the `run_id` argument of node hooks and write to files or a service. If hooks matter, use another runner.

A second trap **[inferred]**: the worker decides whether to configure the project again by looking at Python's global start method, not at `KEDRO_MP_CONTEXT`.
If the variable says `spawn` where the default is `fork`, the worker may not load `settings.py`, and project hooks are then missing without a message.

## 9. CLI

### 9.1 How the CLI is put together

- Global commands work anywhere: `info`, `new`, `starter`, plus plugins' global commands. `python -m kedro ...` is the same program.
- Project commands need a project in the current directory or above it. Outside one, the CLI prints `Kedro project not found in this directory.`
- Precedence for project commands: the project's own `cli.py`, then plugins, then Kedro. A plugin can replace `run`.
- Entry point groups: `kedro.global_commands`, `kedro.project_commands`, `kedro.init`, `kedro.hooks`, `kedro.cli_hooks`, `kedro.line_magic`, `kedro.starters`
  (`kedro/framework/cli/utils.py:ENTRY_POINT_GROUPS`). A plugin whose commands fail to load is skipped with the warning
  `Failed to load ... commands from ...`.
- `--verbose`/`-v` on `new`, `pipeline create`, `pipeline delete`, `registry describe`, `ipython` and `jupyter` prints full tracebacks for CLI errors.
  `kedro run` has no such option, although its errors end with "Run with --verbose to see the full exception".

**Output is not clean.** Importing Kedro's project module configures logging and logs `Using '<path>' as logging configuration.` to **standard output**,
wrapped by Rich **[obs]**. So `kedro registry list | yq` breaks. For machine reading, use the Python API or `kedro.inspection`, or point
`KEDRO_LOGGING_CONFIG` at a file whose handler writes to standard error.

### 9.2 `kedro new`

| Option | Meaning |
|---|---|
| `--name`, `-n` | Project name: letters, digits, space, `_`, `-`, at least two characters |
| `--tools`, `-t` | Names only: `lint,test,log,docs,data,pyspark`, or `all`, or `none` |
| `--example`, `-e` | `y`/`n` |
| `--starter`, `-s` | Alias, local path or repository URL |
| `--checkout` | Tag, branch or commit of the starter repository; default is the Kedro version |
| `--directory` | Folder inside the repository; not with an alias |
| `--config`, `-c` | YAML file; no prompts |
| `--telemetry`, `-tc` | `yes`/`no`; writes `.telemetry` in the project |

```bash
kedro new --name="My Project" --tools=none --example=n --telemetry=no       # offline: built-in template
kedro new --starter=spaceflights-pandas --name="Space" --telemetry=no       # clones kedro-starters
kedro new --config=new_project.yml                                          # can set the output folder
```

The file's keys: `project_name`, `repo_name` and `python_package` (required); `output_dir` (an existing folder; only the file can set it); `tools`, as a comma
string of names; and `example_pipeline: "no"`, quoted, because the code expects a string.

- Missing flags cause prompts. An agent without a terminal must pass them all.
- `--example=y` and `--tools=pyspark` download a starter from GitHub; so does `--starter` with an alias. `--tools` without `pyspark` and with `--example=n`
  uses the packaged template and needs no network.
- `--starter` with `--tools` or `--example` is an error.
- A name whose package would shadow a keyword or standard-library module (`email`, `json`, `import`) is refused.
- `uvx kedro new ...` runs the newest release from PyPI in a throw-away environment, not the version your project pins. Pin it: `uvx kedro@1.9.0 new ...` (the
  `@version` form is uv's own, unverified here).
- A new project has `pyproject.toml` and no `requirements.txt`: run-time dependencies in `[project]`, development tools in the `dev` dependency group.
- `kedro starter list` prints the aliases as YAML. Official ones: `astro-airflow-iris`, `spaceflights-pandas`, `spaceflights-pyspark`, `databricks-iris`,
  `support-agent-langgraph`.

### 9.3 Project commands

| Command | Options | Prints or does | Exits non-zero when |
|---|---|---|---|
| `kedro run` | Section 7.7 | Runs; log output | Section 7.8 |
| `kedro registry list` | | YAML list of names, sorted | The registry raises |
| `kedro registry describe [name]` | `-v` | YAML `Nodes:` list of `name (function)`, in run order; default `__default__` | Unknown name, also a hand-registered one (section 3.4) **[obs]** |
| `kedro catalog describe-datasets` | `-e`, `-p a,b` | YAML per pipeline: `datasets`, `factories`, `defaults`, by type | Configuration or import error |
| `kedro catalog list-patterns` | `-e` | YAML list, ranked | Configuration error |
| `kedro catalog resolve-patterns` | `-e`, `-p a,b` | YAML of every explicit entry plus resolved pattern and default datasets | Any entry cannot be built, used or not **[obs]** |
| `kedro pipeline create <name>` | `--skip-config`, `-t/--template`, `-e` | Creates `pipelines/<name>/`, `tests/pipelines/<name>/`, `conf/<env>/parameters_<name>.yml` (`base` by default); never overwrites | Bad name, unknown environment, folder exists |
| `kedro pipeline delete <name>` | `-e`, `-y` | Deletes the same three; asks unless `-y` | Not found, or answered no |
| `kedro package` | | Wheel and configuration archive in `dist/` | The build or `tar` fails |
| `kedro ipython` | `-e`, extra arguments | IPython with `catalog`, `context`, `pipelines`, `session` | IPython missing |
| `kedro jupyter notebook` / `lab` / `setup` | `-e`, extra arguments | Starts Jupyter; writes a kernel spec named `kedro_<package>` into the **user's** Jupyter folder | Package missing |
| `kedro server start` | `-H`, `-p`, `--reload`, `-e`, `--conf-source` | HTTP server (section 12.2) | FastAPI or uvicorn missing |
| `kedro info` | | Version, plugins and their entry point groups | |

- `kedro pipeline create` does not touch `pipeline_registry.py`; `find_pipelines` picks the new folder up. A registry that lists pipelines by hand needs a
  line.
- `kedro pipeline delete` does not remove the tests' parent folders or registry lines, and only looks at `parameters_<name>.yml`, `catalog_<name>.yml` and the
  older `parameters/<name>.yml`, `catalog/<name>.yml`.
- `resolve-patterns` writes an explicit `MemoryDataset` entry with a `!!python/object/apply` tag **[obs]**, which `yaml.safe_load` refuses.
- Pipeline names: a letter or `_` first, at least two characters, letters, digits and `_`, no Python keyword.
- `describe-datasets` lists data under `defaults` when neither an entry nor a specific pattern matches. In a pipeline that should persist everything, a
  non-empty `defaults` is the list of what is missing.
- No built-in command validates configuration, prints parameters, or shows a plan. Use the Python API.

### 9.4 Notebook and IPython

`%load_ext kedro.ipython` registers `%reload_kedro [path] [--env] [--params] [--conf-source]` and `%load_node <name>`, and defines `context`, `catalog`,
`pipelines`, `session`. `%reload_kedro` drops the project's modules and reads everything again. The `session` it leaves can run once.

## 10. Testing a Kedro project

### 10.1 Four levels

1. **Node functions**: call them as plain functions. Most tests belong here.
2. **Wiring of one node**: `node.run({"a": ..., "params:x": ...})` checks inputs and output mapping.
3. **A pipeline or slice**: a runner and an in-memory catalog, no project, no configuration.
4. **The project**: configuration resolves, every catalog entry can be built, every `create_pipeline()` works, and one small run succeeds in a copied project.

```python
import pandas as pd
from kedro.io import DataCatalog
from kedro.runner import SequentialRunner
from my_project.pipelines.data_science import create_pipeline

def test_training_slice():
    pipeline = create_pipeline().from_nodes("split_data_node").to_nodes("train_model_node")
    catalog = DataCatalog()
    catalog["model_input_table"] = pd.DataFrame({"x": [1, 2, 3], "price": [10, 20, 30]})
    catalog["params:model_options"] = {"features": ["x"], "test_size": 0.34, "random_state": 0}
    outputs = SequentialRunner().run(pipeline, catalog)
    assert outputs["regressor"].load() is not None
```

Shape from `docs/tutorials/test_a_project.md` and the `spaceflights-pandas` starter.

- Assert on returned data, not on the log text `Pipeline execution completed successfully`, which upstream's example uses.
- An intermediate is released during the run. To assert on it, cut the slice with `.to_outputs("name")`, or give it a file dataset under `tmp_path`.
- `runner.run` without a hook manager fires no hooks. That isolates the pipeline; test hooks separately, by calling their methods or with a session.
- `catalog["params:x"] = None` is allowed; `catalog.save("x", None)` is not.

### 10.2 Custom datasets

Use `tmp_path`, and test that: save then load gives equal data, and `exists()` is right before and after; `save(None)` and a bad file raise `DatasetError`; a
versioned save makes `<path>/<version>/<name>` and `list_versions` sees it; `str(dataset)` shows no secret;
`multiprocessing.reduction.ForkingPickler.dumps(dataset)` works, if `ParallelRunner` matters; and the dataset can be built from configuration,
`DataCatalog.from_config({"d": {...}})["d"]`, as a project does.

### 10.3 Session tests

Copy the project to `tmp_path` in a fixture, then `bootstrap_project(copy)` and `KedroSession.create(project_path=copy, env="test")`, and assert on
`session.run(pipeline_names=[...])` and on the files written.

`settings`, `pipelines` and OmegaConf's resolvers are global to the process. A test that configures another project affects later tests in the same worker:
run it in a subprocess, or configure again in a fixture. Kedro's Rich handler, once on the root logger, also shows up in later tests' output.

### 10.4 Configuration tests worth having

The project in this repository has a good model, `src/shared/packages/pyforge-atlas/tests/unit/catalog/`:

- `test_catalog_resolution.py` builds **every** entry with `catalog[name]`, using stub credentials and with the network blocked. Creating the catalog alone
  proves nothing, because entries are lazy.
- One test per entry, so a failure names it; a pinned entry count, so a lost entry is noticed.
- Naming, credential and "no input or output inside nodes" rules, checked over the raw YAML and the source tree.
- Worth adding: every free input of every registered pipeline is an entry, a parameter, or matched by a pattern.

### 10.5 Keeping tests hermetic

- Set `KEDRO_DISABLE_TELEMETRY=1` **before** a session is created. Telemetry is also a run-time hook: a session that builds a catalog in a test sends a
  request, and may write to `pyproject.toml`. The atlas `tests/conftest.py` sets the variable in `pytest_configure`, and blocks sockets.
- Paths in `conf/` become absolute under the project, so a session test against the real project writes into its `data/`. Use a `conf/test/` environment, or
  copy the project (`pyproject.toml`, `.telemetry`, `conf/base`, a stub `conf/local`, `src`), as `tests/integration/test_plain_run_fresh_root.py` does.
- Run the suite from one fixed directory: `conf/logging.yml` is looked up relative to it.

## 11. Packaging and deployment

### 11.1 `kedro package`

It runs `python -m build --wheel --outdir dist`, then `tar --exclude=local/*.yml -czf dist/conf-<package>.tar.gz ...`
(`kedro/framework/cli/project.py:package`).

- The wheel has the Python code only: no `conf/`, no `data/`, no `pyproject.toml`.
- **The archive can contain secrets.** The exclusion matches only `*.yml` below `local/`. Probed with GNU tar 1.35 on dummy files **[obs]**:
  `conf/local/credentials.yml` was left out, but `conf/local/credentials.yaml`, `conf/local/secrets.json` and `conf/base/credentials.yml` were packed.
  Upstream's text says the archive excludes any files inside `local` **[docs differ]**. List it before you ship it: `tar tzf dist/conf-*.tar.gz`.
- Run it from the project root: the `tar` command writes to `dist/` under the current directory.
- The `build` tool makes an isolated environment by default, so it may need a package index.

### 11.2 Running a packaged project

Install the wheel into the target environment by that environment's own rules, then:

```bash
python -m my_project --conf-source conf-my_project.tar.gz --env prod --pipelines data_science
```

- `__main__.py` calls `configure_project(<package>)` and hands over to a `run` command: the project's `cli.py`, a plugin's, or Kedro's. The arguments are
  those of `kedro run`, without the word `run`.
- Without `--conf-source`, configuration is read from `<project>/conf`. The project is the nearest parent folder with a Kedro `pyproject.toml`, else the
  current directory. Relative dataset paths hang from the same folder.
- An archive must still contain the run environment's folder (`local` if you name none).
- In Python, `from my_project.__main__ import main; main(["--pipelines", "x"])` returns the run's result when the interpreter is interactive; otherwise Click
  exits the process.
- **`--config` needs another section name here.** The file's top-level key must equal the program name Click detects: `"python -m my_project":` when run as
  above, not `run:` **[obs]**, seen with a small package. Prefer explicit options.

### 11.3 Containers and environments

Build one image with the code and pass configuration at run time: `--env`, `--conf-source`, `KEDRO_ENV`, and credentials through `${oc.env:NAME}` in
`credentials.yml`. Mount data; do not bake it in. On a read-only file system, remove file handlers from the logging configuration. `kedro-docker` is
upstream's helper (see the ecosystem file).

### 11.4 Under an orchestrator

One task per node means one process per node: `kedro run --nodes=<name>` (`docs/deploy/distributed.md`). It needs:

1. Every dataset that crosses a task boundary has a catalog entry on storage both tasks reach. Memory is not shared.
2. Edges from `pipeline.node_dependencies`, and each node's inputs and outputs.
3. Explicit node names that are legal in the target system. Dots from namespaces often are not.
4. The same `--env`, `--params` and code version in each task.
5. A plan for versioned datasets: each task has its own run id, so its own version, and a reader takes the newest version, which can come from another run.
   Pin with `--load-versions`, or put the logical date in the path with `runtime_params`.
6. Hooks that tolerate it: `before_pipeline_run` fires once per task, not once per logical run.

Coarser tasks are usually better. Group by top-level namespace with `pipeline.group_nodes_by("namespace")` and run each group with `--namespaces <name>`.
Check a grouping before you deploy it, without loading data:

```python
from kedro.inspection import validate_deployment_grouping

result = validate_deployment_grouping(pipeline, catalog)   # or group_by=None: one task per node; or groups=[...]
for issue in result.issues:
    print(issue.severity, issue.code, issue.message)
result.raise_if_failed()                                   # DeploymentGroupingError if any error
```

Errors: `ephemeral_boundary` (a dataset that crosses groups lives only in memory), `group_cycle` (groups depend on each other in a loop, usually an
interrupted namespace) and `invalid_grouping` (only for `groups=`: a node left out or repeated, an empty group). Warning: `local_boundary` (a dataset that
crosses groups is on local disk). Information: `single_node_groups`.

Take the catalog from a session with the environment you deploy with, `KedroSession.create(env="prod")` and `load_context().catalog`: `local` often hides the
problem. The result is truthy when there is no error; `to_dict()` is safe for JSON (`docs/deploy/nodes_grouping.md`).

An orchestrator plugin may not run nodes through `KedroSession`. The one used here calls the nodes itself and fires hooks from its own tasks.
`src/shared/packages/pyforge-atlas/src/pyforge/atlas/admission.py` records what that changes: `run_result` is missing from one hook, and error hooks fire
elsewhere.

### 11.5 Logging

- Which file: `KEDRO_LOGGING_CONFIG`; else `conf/logging.yml` or `.yaml` under the current directory; else the built-in one (Rich handler, `kedro` at INFO).
  The comment in the generated file, which says the variable is needed, is wrong.
- It is read when `kedro.framework.project` is first imported. Setting the variable later has no effect.
- The project's package logger is set to INFO unless the file names it.
- Every class must be a fully qualified public name in a trusted module: `logging`, `logging.handlers`, `kedro.logging`, or a module named in
  `KEDRO_LOGGING_MODULE_ALLOWLIST=my_project.logging,other.module` (submodules included). Set the variable before Kedro is imported, in every process that
  runs the project, workers and orchestrator tasks too.
- Refused, each with a message that names the fix **[obs]**: a bare `StreamHandler`, a `()` factory, `cfg://`, an `ext://` name outside the trusted modules
  (`ext://sys.stdout` and `ext://sys.stderr` are allowed), and a class that is not a handler, formatter or filter. A `QueueHandler` may use only `queue.Queue`
  or `queue.SimpleQueue` as `queue`.
- For machine-read logs, use a `logging.StreamHandler` with your own formatter. Rich wraps long lines.
- At DEBUG level pluggy traces every hook call.

### 11.6 Telemetry

`kedro-telemetry` is a hard dependency and is **on** by default. Without a stated consent it (`<env>/site-packages/kedro_telemetry/plugin.py`):

- sends an event for each CLI command, with argument values masked, and one when a session builds a catalog, from Python too, with counts of nodes, pipelines,
  dataset types and validators, and a 10-second limit per request;
- creates a random identifier in the user's configuration folder;
- appends `[tool.kedro_telemetry]` with a `project_id` to `pyproject.toml`. That is the cause of an unexpected change there.

Off, any of: `KEDRO_DISABLE_TELEMETRY` or `DO_NOT_TRACK` set to a non-empty value; a `.telemetry` file in the project root with `consent: false` (this
repository's atlas project tracks one). `kedro new --telemetry=no` covers the new project only, not the `kedro new` command itself.

## 12. Inspection, serving, service sessions, language-model nodes, lazy configuration

| Surface | Upstream's label at 1.9.0 |
|---|---|
| `kedro.inspection` (snapshot, grouping check) | None: ordinary public API |
| `kedro server start`, `kedro.server.create_http_server` | **[experimental]** |
| `kedro.framework.session.KedroServiceSession` | **[experimental]** |
| `llm_context_node`, `LLMContextNode`, `LLMContext`, `tool` in `kedro.pipeline` | Stable since 1.7 |
| `preview_fn` on a node | **[experimental]** |
| `kedro.config.LazyOmegaConfigLoader` | **[experimental]** |

Experimental means: may change, be replaced or be removed in a minor release, announced in its notes. The first use emits one `KedroExperimentalWarning`
(`docs/about/experimental.md`). Put such calls behind one module of your own.

### 12.1 Inspection API

```python
import dataclasses, json, kedro.inspection
snapshot = kedro.inspection.get_project_snapshot("/path/to/project", env="local", runtime_params={"n": 1})
print(json.dumps(dataclasses.asdict(snapshot), indent=2))
```

Signature: `get_project_snapshot(project_path=None, env=None, conf_source=None, metadata=None, runtime_params=None, group_by="namespace")`.

| Part | Holds |
|---|---|
| `metadata` | `project_name`, `package_name`, `kedro_version` (the project's `kedro_init_version`, not the running one) |
| `pipelines[]` | `name`, `nodes`, `inputs` (free), `outputs` (final), `group_by`, `groups` |
| `pipelines[].nodes[]` | `name`, `func_name`, `namespace`, `tags`, `inputs`, `outputs`, `source` (project-relative file, first and last line) |
| `pipelines[].groups[]` | `name`, `type` (`namespace` or `nodes`), `nodes`, `dependencies`, `inputs`, `outputs` |
| `datasets{}` | `name`, `type`, `filepath` with credentials redacted; entries, and names a pattern resolves |
| `parameters[]` | Top-level key names; never values |

- It runs no node and loads no data, but it imports the project, so an import error stops it.
- A dataset that a node uses but that has neither an entry nor a pattern is **not listed**. Names in node inputs and outputs, minus `datasets`, minus
  parameters, therefore live only in memory; so do entries whose `type` is a memory dataset.
- `source` is `None` for lambdas, `functools.partial`, built-ins and functions outside the project.
- Groups are listed by their first node, which is not a running order; use `dependencies`.
- For several environments in one process, call `bootstrap_project` once and pass `metadata=`.

### 12.2 HTTP server and `KedroServiceSession`

`kedro server start` (`--host`, `--port`, `--reload`, `--env`, `--conf-source`) needs FastAPI and uvicorn and listens on `127.0.0.1:8000`.

| Route | Behaviour |
|---|---|
| `GET /health` | `status`, `kedro_version` of the running package |
| `GET /snapshot?params=a=1,b.c=2&group_by=none` | The snapshot of 12.1; `params` in `--params` form, no commas in values, never secrets; other `group_by` values give HTTP 422 |
| `POST /run` | Runs synchronously; returns `run_id`, `status`, `duration_ms`, and on failure `error.type` and `error.message` |

- **A failed run or snapshot still answers HTTP 200.** Read `status`.
- `POST /run` fields: `pipeline_names`, `node_names`, `from_nodes`, `to_nodes`, `from_inputs`, `to_outputs`, `tags`, `namespaces`, `load_versions`, `runner`,
  `is_async`, `only_missing_outputs`, `params`, `runtime_datasets`. Unknown fields are refused. `env` and `conf_source` are fixed at start. The run id cannot
  be chosen, and results are not returned.
- No authentication, authorisation, queue, background jobs, run history or isolation between requests (`docs/extend/serving.md`): do not expose it.
- Configuration is read once, at the first `/run`; edits need a restart. `runtime_params` cannot be used in credentials there.
- A runner must be in `kedro.runner`, the project package or `RUNNER_MODULE_ALLOWLIST`. A catalog `type` chosen by request parameters is refused.

In Python, the same session without a server, after `bootstrap_project(project)`:

```python
with KedroServiceSession.create(project_path=project) as session:       # from kedro.framework.session
    first = session.run(pipeline_names=["scoring"], runtime_params={"cut": 0.5})
    second = session.run(pipeline_names=["scoring"], runtime_datasets={"customers": frame}, run_id="batch-7")
```

- `runtime_datasets` maps free inputs of the filtered pipeline to raw data or dataset objects, for this run only. A validator on the replaced entry still
  applies. Parameters are refused: use `runtime_params`. A custom `DATA_CATALOG_CLASS` must provide `_inject()`.
- `serving_mode=True` loads all pipelines and configuration at creation, for concurrent `run()` calls. It needs `OmegaConfigLoader` or a subclass.
- Hook objects are shared by all runs of the session (section 8.3).
- `run_id` is also the save version of versioned datasets, so it must be a single path component and sort sensibly.

**Run-status events do not exist** in 1.9.0: no stream, callback URL or polling route. The signals are hooks, log lines, the exit code and the reply of
`POST /run`. For events, write a hook that sends them (section 8).

### 12.3 `llm_context_node`

`llm_context_node(*, outputs, llm, prompts, tools=None, name=None, tags=None, confirms=None, namespace=None, preview_fn=None) -> Node`; `tool(func, *inputs)`
declares a tool builder and the datasets it needs.

The node loads a language-model dataset, prompt datasets and the tools' inputs, and returns an `LLMContext` with `context_id`, `llm`, `prompts` and `tools`.
It assembles only; it never calls the model. A tool builder receives `params:x` as the argument `x`. The context holds live objects, so if they cannot be
deep-copied, declare it as a `MemoryDataset` with `copy_mode: assign` **[inferred]**.

### 12.4 `LazyOmegaConfigLoader` and `CatalogProtocol`

`LazyOmegaConfigLoader` takes the arguments of `OmegaConfigLoader` plus `interpolation_scope`. Set it as `CONFIG_LOADER_CLASS`, or use it alone. It parses
each file once and resolves on each access:

- `preload()` reads everything again and swaps the cache only on success. Without it, edits on disk are not seen after the first access **[obs]**.
- `with_runtime_params({...})` returns a cheap copy for one run. Credentials do not change with it: they are resolved once.
- `get_unresolved_config(key)` returns a read-only view with the interpolations still in it. Useful to see where a value comes from.
- `interpolation_scope="merged"` merges environments first, so `${_x}` from `base` resolves in `prod`, and runtime parameters keep their siblings **[obs]**.
  The default, `"environment"`, matches `OmegaConfigLoader`.

It is meant for long-lived processes; for one `kedro run` it adds work (`docs/configure/caching_configuration.md`).

`kedro.io.CatalogProtocol` is the interface a custom `DATA_CATALOG_CLASS` must satisfy (section 3.3).

## 13. Failure catalogue

Configuration errors are in section 4.11, versioning in 5.4, node and pipeline definition in 6.6. The rest:

| Message (shortened) | Cause | Fix |
|---|---|---|
| `Pipeline input(s) {'x'} not found in the DataCatalogWithCatalogCommandsMixin` | Free input with no entry, pattern or data: a typo, or a slice that starts after an in-memory dataset | Correct the name; start earlier; persist `x` |
| `Pipeline contains no nodes after applying all provided filters.` | Filters do not intersect, or the project has no nodes | Drop filters one by one; `kedro registry describe` |
| `Pipeline does not contain nodes named [...]. Did you mean: ['ns.x']?` | Missing namespace prefix | Use the full name |
| `Pipeline does not contain datasets named [...]` | Unknown name in `--from-inputs` or `--to-outputs` | Compare with `registry describe` and `describe-datasets` |
| `Failed to find the pipeline named 'x'.` | Not registered, or a `KeyError` inside your registry | Section 3.4 |
| `ImportError: An error occurred while importing the '...pipelines.x' module.` | Module broken, name misspelt, or `x` registered by hand | Import it directly to see the cause; section 3.4 |
| `The '...' module does not expose a 'create_pipeline' function` | Empty `__init__.py` in the pipeline folder | `from .pipeline import create_pipeline` |
| `Class 'x' not found, is this a typo?`, or `Dataset 'X' not found in '...'` | Wrong `type` | Check the class name in your `kedro-datasets` |
| `No module named '...'. Please install the missing dependencies for ...` | The library behind the dataset is missing | Add that library to the project's dependencies |
| `Dataset 'x' must only contain arguments valid for the constructor of '...'` | Unknown key in the entry | Compare with the constructor |
| `Dataset 'x' cannot be instantiated. Please implement the missing abstract methods` | `load`, `save` or `_describe` missing | Implement them |
| `Catalog entry 'x' is not a valid dataset configuration`, `'type' is missing` | Template key without `_`, or indentation | Prefix with `_`; fix the YAML |
| `Unable to find credentials 'x'` | Missing block, in any entry | Section 4.7 |
| `x: Failed while loading data from dataset ...` | The dataset's own error | Read the last line and `__cause__`, not the wrapper |
| `x: Saving 'None' to a 'Dataset' is not allowed` | The node returned nothing for a declared output | Add `return`, or `outputs=None` |
| `Data for MemoryDataset has not been saved yet.` | Read before write; released; or an explicit `MemoryDataset` under `ParallelRunner` | Sections 5.6 and 5.11 |
| `The node function returned N output(s), whereas the node definition contains M output(s).` | List outputs differ in length | Align them |
| `The node's output keys {...} do not match with the returned output's keys {...}` | Dictionary outputs differ | Align them |
| `Node ... expected N input(s) [...], but got the following M input(s) instead` | A `before_node_run` hook returned a key that is not an input | Fix the hook |
| `ParameterValidationError: Parameter validation failed:` | A typed parameter does not fit its model | Fix the value or the model |
| `Validation failed for dataset 'x' on load` | Data breaks its validator | Look at `err.failures`; do not relax the schema to pass |
| `The following nodes cannot be serialised`, `The following datasets cannot be used with multiprocessing` | `ParallelRunner` limits | Module-level functions, or `ThreadRunner` |
| `A run has already been completed as part of the active KedroSession.` | Second run in one session | One session per run |
| `Package name not found. Make sure you have configured the project using 'bootstrap_project'.` | Session created without bootstrap | Call `bootstrap_project` first |
| `Your Kedro project version X does not match Kedro package version Y` | Different major versions | Migrate, or use the right version |
| `Invalid value '...' received for setting 'X'.` | Wrong class in `settings.py` | Section 3.3 |
| ``Item `x` must contain a key and a value separated by `=`.`` | `:` or a comma in a `--params` value | Section 4.5 |
| `Logging reference '...' is not permitted.` | Module of a logging class is not trusted | `KEDRO_LOGGING_MODULE_ALLOWLIST` (section 11.5) |
| `Logging references must be fully qualified Python object names`, `The '()' key is not allowed` | `class: StreamHandler`; factory syntax | `class: logging.StreamHandler` |
| `Invalid validator declaration for dataset 'x'`, `Could not import validator '...'` | Wrong `validator` block | Section 5.10 |
| `Only free inputs of the pipeline being run can be injected as runtime datasets` | `runtime_datasets` names an intermediate or an output | Slice so that it becomes a free input |
| ``Serving mode requires `CONFIG_LOADER_CLASS` to be `OmegaConfigLoader` (or a subclass).`` | Custom loader with the HTTP server | Subclass `OmegaConfigLoader` |
| `Node grouping failed validation:` | `raise_if_failed()` found an error | Section 11.4 |

How to read a Kedro traceback: find the **first** exception in the chain, not the last. `DatasetError` wraps the real one, and the runner's warning about
resuming comes after the node's own error line.

## 14. Autonomous-SDLC playbook

Once per shell: `export KEDRO_DISABLE_TELEMETRY=1`, change to the project root, confirm the version (section 1.4), and check that the working tree is clean,
so that every later difference is yours.

| Stage | Before | Do | After: evidence that it worked | Stop and ask when |
|---|---|---|---|---|
| Understand a project | Version, `settings.py`, `cli.py`, plugins (`kedro info`) | Snapshot (12.1), registry, `list-patterns` | You can name each pipeline's free inputs, final outputs and what is only in memory | The registry fails to import, or `cli.py` replaces `run` |
| Add a dataset | Does a pattern already match the name? Is the class in your `kedro-datasets`? | Entry in `conf/base/catalog.yml`; secrets by block name only | `resolve-patterns` exits 0; the name moved from `defaults` to `datasets`; a load works in a test environment | A secret or a new shared location is needed |
| Add a node | Pure function, typed, unit test first | `Node(...)` with a name; narrow `params:` | `registry describe` shows it in the right place; its test and the slice test pass | It must replace a dataset it reads |
| Add a pipeline | Name free? Does the registry find folders or list by hand? | `pipeline create`, wire, parameters, tests | `registry list` shows it; no surprise in `defaults`; it runs alone and in `__default__` | It would write a dataset another pipeline owns |
| Change configuration | Which environments define the key? Which merge strategy? | Smallest edit, right environment | Loader output for each environment, before and after: only the intended keys differ | The change touches production, or a value you cannot explain |
| Run a slice | Free inputs persisted? What will it overwrite? | `--from-nodes`, `--to-nodes`, a test environment | Exit 0; expected outputs exist and pass their validators | It overwrites something unversioned that you did not make |
| Debug a failure | Keep the full log and exit code | First exception; reproduce with the smallest slice or `node.run`; write the failing test | The new test is red without the fix and green with it; the original command passes | Data, not code, is wrong; or two attempts failed for one reason |
| Add tests | Which behaviour is unprotected? | Section 10 | Each test fails when its subject is broken on purpose | Only production data could prove it |
| Prepare a release | Clean tree, version raised, lock current | Full tests, default pipeline in a test environment, `validate_deployment_grouping` if it will run as several tasks, `kedro package` | The wheel runs in a fresh environment with the archive; `tar tzf` shows no secret | Publishing, tagging or deploying was not already approved |

Rules for every stage:

- A pipeline change is a change to a graph. Compare `registry describe`, free inputs and final outputs with the state before.
- Renaming a dataset touches nodes, the catalog in every environment, patterns, `--load-versions` in scripts, plugin metadata and stored files.
- Run the slice twice. If the second result differs, find out why before going on.
- When a run is slow, measure with dataset and node hooks before changing the runner.
- Never fix a failing run by adding `--only-missing-outputs`; it hides stale data.

**Proposal, not upstream guidance.** Two ideas from an outside overview fit this file; nothing upstream prescribes them. (1) Three layers of knowledge: a
short card that is always loaded (section 1, plus installed skills); live tools that answer from the running version (the inspection API, the CLI, an MCP
server); and long reference looked up on demand (this file, `llms-full.txt`). (2) Two loops: an inner loop that uses only the local CLI, tests and files, and
an outer loop, through tools or a server, for shared or irreversible steps. The table's last column marks where the outer one starts.

## 15. Leads checked, and gaps

### 15.1 Leads checked

Statements from an unverified overview, limited to the framework, against 1.9.0.

| Lead | Verdict | What settles it |
|---|---|---|
| A "Kedro for LLMs" page, `llms.txt`, `llms-full.txt` | Confirmed; new in 1.9.0 | Section 0.3; `docs/llms.txt` |
| Per-page Markdown, by `.md` or by `Accept` header | Confirmed for `.md` (fetched); the header form is documented, not tried | `docs/getting-started/kedro_for_llms.md` |
| `kedro.inspection`; `CatalogProtocol` in `kedro.io` | Both confirmed | `kedro/inspection/__init__.py`; `kedro/io/__init__.py` |
| `KedroServiceSession` lives in `kedro.server` | **Wrong** | It is `kedro.framework.session.KedroServiceSession`; `kedro.server` exports `create_http_server` |
| It takes `runtime_datasets` per run | Confirmed | `kedro/framework/session/service_session.py:KedroServiceSession.run` |
| It supports `GET /snapshot` with runtime parameters | Partly: the route belongs to the HTTP server | `kedro/server/http_server.py:create_http_server` |
| These make Kedro a settled backend for agents | **Wrong** on stability | Both carry `@experimental`; `docs/extend/serving.md` lists what is missing |
| `llm_context_node` is stable | Confirmed | `kedro/pipeline/llm_context.py`; release notes of 1.7.0 |
| `LazyOmegaConfigLoader` in `kedro.config` | Confirmed; experimental | `kedro/config/__init__.py` |
| `standalone-datacatalog` is an official starter | **Wrong** today: archived, and absent from the starters repository at 1.9.0 and on `main` | `docs/create/starters.md`; repository listing |
| `support-agent-langgraph` is an official starter | Confirmed | `kedro/framework/cli/starters.py` |
| `spaceflights-pandas-viz` and `spaceflights-pyspark-viz` are official starters | Partly: folders in the repository, but not aliases of `kedro new` | Same file; repository listing |
| `uvx kedro new --starter=...` is the unattended form | Partly: it still asks for the project name unless `--name` or `--config` is given | The starter's `prompts.yml`; section 9.2 |
| Hook examples for memory, Great Expectations, StatsD and MLflow | Confirmed | `docs/extend/hooks/examples.md` |

### 15.2 Gaps

- Nothing marked **[inferred]** was run. Worth a test first: hooks in workers under `forkserver`, and with `KEDRO_MP_CONTEXT` different from the default
  (8.4); nodes that finish after a failure in a pool (7.3).
- The hook in 8.3, the test in 10.1 and the session example in 12.2 were not executed. No server was started.
- `kedro new`, `kedro pipeline create` and `kedro package` were read, not run.
- Windows and macOS behaviour: read from code only. Platform deployment, IDE and most integration pages: not read.
- Whether `python -m build` can run offline in your environment, and uv's version form in 9.2: unverified.
- Not stated upstream: a date for 2.0 or for the removal of `--pipeline`; any promise about private names such as `catalog._datasets`, which the runner itself
  uses; how long a minor release is supported.

## 16. How to refresh this snapshot

1. Check conda-forge for the newest `kedro`, and `gh release list --repo kedro-org/kedro --limit 10`. Read each release body after 1.9.0, and the "Upcoming
   Release" part of `RELEASE.md` on `main`.
2. Fetch both tags with `gh api "repos/kedro-org/kedro/tarball/<tag>"` and compare their `kedro/` trees. What matters most here:
   `framework/project/__init__.py`, `framework/cli/project.py`, `framework/session/`, `config/`, `io/core.py`, `io/data_catalog.py`, `pipeline/`, `runner/`,
   `server/`.
3. Confirm that the packaged tree equals its tag. Re-run the checks marked **[obs]**, with telemetry off.
4. This page describes one version. When a newer one reaches conda-forge, rewrite the parts it changes for that
   version and move what broke into section 2. Do not add an addendum beside the body.
