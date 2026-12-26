# Kedro-Viz knowledge base (the `kedro-viz` package and the `@quantumblack/kedro-viz` component, 12.6.0)

Captured 2026-12-24 from the package's source and upstream's primary sources (section 0.1 lists each), on the operator's
request for a knowledge base that lets an AI coding agent use, embed, extend and operate Kedro-Viz with little human
help. It describes one version: `kedro-viz` 12.6.0 (released 2026-11-06) and the npm component `@quantumblack/kedro-viz`
12.6.0 (2026-11-09). Section 2.3 lists what upstream's `main` branch holds beyond that release.

This is a dated snapshot of one version. When a newer release reaches conda-forge the page is rewritten for it: section
15 says how. Agents: read
section 1 first. For an error, go to section 12. For a check in a pipeline of work, go to section 13.

Out of scope, each with its own file beside this one: the Kedro framework (`kedro-knowledge-base.md`); Kedro's ecosystem
and agent tooling (`kedro-ecosystem-knowledge-base.md`); Vizro (`vizro-knowledge-base.md`).

## 0. Sources, coverage and marks

Verified with `kedro-viz` 12.6.0 beside `kedro` 1.9.0, `kedro-datasets` 9.6.0 and `kedro-telemetry` 0.9.0 on Python
3.14, the newest that conda-forge solves together; this repository's atlas environments hold these four versions in the
lock.

### 0.1 What was read

`<env>` is the environment's library folder. Upstream paths are relative to the `kedro-org/kedro-viz` repository.

| Source | What | Extent |
|---|---|---|
| `<env>/site-packages/kedro_viz/` (12.6.0), every `.py` file | CLI, server, API, data access, models, services, hooks, deployers, notebook support | Whole |
| Same, `html/` and the `dist-info` folder | The four HTML files, `METADATA`, `entry_points.txt` | Whole; the JavaScript bundle was searched, not read |
| Upstream at tag `v12.6.0` | `package.json`, `README.npm.md`, `README.md`, every page under `docs/`, `ARCHITECTURE.md`, `package/pyproject.toml`, the three Vite configs | Whole (`README.md` from its compatibility table on) |
| Same, `RELEASE.md`, `LAYOUT_ENGINE.md`, `CONTRIBUTING.md` | Releases 12.6.0 back to 4.0.0; constraints and solvers; data sources | Part |
| Same, React source | `components/app`, `container`, `wrapper`, `flowchart-wrapper`, `workflow-wrapper`, `global-toolbar`, `preview-renderer`, `metadata`; `store/*`, `actions/{pipelines,nodes,run-status}`, `utils/index.js`, `utils/flags.js`, `utils/worker.js`, `config.js`. In part: `components/draw`, `shareable-url-modal`, `settings-modal`, `selectors/*`, `reducers/*` | Whole, except as noted |
| Upstream `main` at 9557663 (2026-12-16) | `RELEASE.md` "Upcoming Release", `docs/kedro_viz_for_llms.md`, `docs/llms.txt`, the five changed Python modules | Whole difference for those files |
| Upstream issues and pull requests | Those cited by number in the text | Description and first comments |
| docs.kedro.org/projects/kedro-viz; npm registry record; Marketplace page of `publish-kedro-viz` | Status codes of the Markdown and `llms` addresses; versions, dates, peer dependencies; inputs and permissions (through a summarising fetch tool) | Fetched 2026-12-24 |
| `<env>/site-packages/kedro/` (1.9.0), `kedro_datasets/`, `kedro_telemetry/`, `kedro_skills/` | Only the functions Kedro-Viz calls or that call it, `framework/session/*` among them | Part |
| This repository | `.github/workflows/kedro-viz-publish.yml`, `pixi.toml` tasks, `src/shared/packages/pyforge-atlas/tools/`, `docs/dashboard/README.md`, `docs-site/` wrapper page | Part |

Not read: the drawing and layout code in detail (`src/utils/graph/`), the style sheets, upstream's test suites beyond a
few files, the `kedro-viz-standalone` example repository, the VS Code extension's source, and the source of the
`publish-kedro-viz` action. The npm website refused the fetch, so the registry record was used instead.

### 0.2 Marks

- No mark: a reading of source or documentation, cited beside the statement.
- **[run]**: observed on 2026-12-24 with the versions above, on a small toy project in a scratch folder or in memory:
  package functions, `kedro viz build`, commands that end before a server starts, and the web applications called in
  process without a socket. No server was started, and no node was executed: where a run was needed, a stand-in took the
  place of the runner's `run` method.
- **[inferred]**: a conclusion from the source that nobody observed here.
- **[main]**: true on upstream's `main` branch only; not in 12.6.0.

### 0.3 Where the sources disagree

| Statement in upstream's documentation | What the 12.6.0 source does |
|---|---|
| Keys in `.viz/styles.json` include the namespace, such as `data_processing.clean_data` (`docs/customise_node_styling.md`) | For a node, the key is the name **without** the namespace. For a dataset it is the full name, namespace included. **[run]** Upstream's own `demo-project/.viz/styles.json` follows the source, not the page. Section 10.2 |
| Runs with `--pipeline` or a namespace are not tracked (`docs/workflow-view.md`) | They **are** recorded as if they were full runs, because the hook tests two keys that Kedro does not send. **[run]** Section 6.3 |
| When `runData` is given, the component opens the Workflow view by itself (`README.npm.md`) | The view is chosen by the page address: it opens only when the path ends in `/workflow`. Section 7.5 |
| Unresolved datasets become `UnavailableDataset` in `--lite` (`docs/kedro-viz_visualisation.md`) | They appear as `MemoryDataset`, and so do healthy pandas datasets. **[run]** Section 3.5 |
| "No feature flags are currently in use" (`README.md`); two flags, `sizewarning` and `expandAllPipelines` (`README.npm.md`) | One flag exists, `sizewarning` (`src/config.js`). `expandAllPipelines` is a URL parameter and an option |
| An image preview of a node may be a web address (`docs/preview_nodes.md`) | Only text that starts with `data:` is used as it is; anything else is treated as base64 PNG data (`src/components/preview-renderer/preview-renderer.jsx`) |
| The callback type is `NODE_CLICK` (`README.npm.md`) | The type is `TOGGLE_NODE_CLICKED` (`src/store/middleware.js`) |

## 1. Operating card for agents

Kedro-Viz draws the registered pipelines of a Kedro project as a graph. It ships as a Python package, a Kedro plugin
that adds `kedro viz`, and as a React component on npm. The Python side loads the project, turns it into JSON and serves
that JSON with a web page. The same JSON can be written to disk, hosted as a static site, or handed to the component. It
has no login, no database and no way to start a run.

### 1.1 Shortest correct steps

**View a project** (a person at a desk): `kedro viz run` in the project root, the folder whose `pyproject.toml` has
`[tool.kedro]`. It serves `http://127.0.0.1:4141/` and opens a browser.

**Export the graph as JSON, no server** (what an agent should do most of the time). Section 9.3 has the script; it takes
about 15 lines of Python and exits non-zero when the project does not load.

**Build a static site**:
```bash
rm -rf build                     # the build never removes old files
PYTHONHASHSEED=0 kedro viz build
test -f build/index.html && test -f build/api/main && test -f build/api/deploy-viz-metadata
```

The last line matters: `kedro viz build` exits 0 when it fails (section 3.6).

**Publish it**: upload `build/` to any static host and serve it over HTTP. Opening `index.html` from disk does not work
(unverified: read from the code, not tried in a browser).

**Embed the graph in another web page**: either an iframe on the static build (section 7.7), or the React component with
the contents of `build/api/main` as its `data` (section 7.2).

**Show run status**: run the whole default pipeline with the sequential runner (`kedro run`; a hook writes
`.viz/kedro_pipeline_events.json` at the end), then start `kedro viz run` and open `http://127.0.0.1:4141/workflow`.

### 1.2 Do and do not

| Do | Do not |
|---|---|
| Run every command from the project root | Run `kedro viz build` from a subfolder: it takes the current folder as the project (section 3.6) |
| Check for the output files after a build | Trust the exit code of `kedro viz build` or `kedro viz deploy` |
| Pass `--no-browser` and a time limit in any unattended run | Start `kedro viz run` in the foreground of an agent's shell: it does not return |
| Set `DO_NOT_TRACK=1`, or put `consent: false` in the project's `.telemetry` file, before publishing | Publish a site built with tracking on: it loads a third-party analytics script for every visitor (section 11.3) |
| Treat a static build as a copy of your source code, parameters and file paths | Put a build of a private project on a public host without a person's agreement (section 8.4) |
| Assert on `dataset_type` for datasets that must be in the catalog | Read "the build succeeded" as "every dataset loads": a broken dataset is drawn as `MemoryDataset` (section 4.3) |
| Pin versions of the Python and npm packages together | Rely on `NotebookVisualizer`'s default script address: it points at upstream's `main` branch (section 9.2) |
| Bind to `127.0.0.1` unless a proxy with a login sits in front | Expose the server: anyone who reaches it can read code and trigger an upload (section 11.1) |
| Treat `pipeline.status` as unknown when `run_id` is `default-run-id` | Read `"status": "success"` alone as "the run passed": it is also the answer when there was no run (section 6.4) |

### 1.3 What it reads, runs and writes

| Question | Answer | Source |
|---|---|---|
| Does it import project code? | Yes: `settings.py`, `pipeline_registry.py` and every module they import. Import-time side effects happen | `kedro_viz/integrations/kedro/data_loader.py:_load_data_helper` |
| Does it run nodes? | No code path calls a node's function | whole package read |
| Does it open a Kedro session and run hooks? | A session yes, with saving off. Hooks not by default: the hook manager is replaced by one that ignores every call. `--include-hooks` keeps the real one | same file, `_VizNullPluginManager` |
| Does it create dataset objects? | Yes, all of them: every pipeline dataset and every other catalog entry | section 4.2 |
| Does it load data? | Parameters always. Dataset previews when a node is opened in a live server, and at export time when previews are on. Nothing else | `models/flowchart/nodes.py:ParametersNode`, `node_metadata.py:DataNodeMetadata` |
| Does it run `preview_fn` functions? | Yes: on a click in a live server and **always** during an export | `node_metadata.py:TaskNodeMetadata.set_preview` |
| What does it write? | `build/` or the save folder on request. The run hooks write `.viz/`. Telemetry support writes one identity file in the user's configuration folder | sections 6, 8, 11.3 |
| What does it call on the network? | PyPI for the newest version, on `kedro viz run` and on each `/api/version`; the browser fetches a web font | sections 3.3, 7.8 |

## 2. Version map

### 2.1 Releases

All dates are GitHub release dates. The content is from `RELEASE.md` at `v12.6.0`.

| Version | Date | What matters to an agent |
|---|---|---|
| 12.6.0 | 2026-11-06 | Accepts the runner's class name, so sequential runs stay tracked with newer Kedro (#2786). Help panel text |
| 12.5.0 | 2026-09-29 | No `/api/version` or `/api/run-status` call when the component is given its data; `api/version` is now written into static builds (#2753). Autoreload ignores `notebooks/` (#2712). pandas `>=2.0,<4.0`. Help menu |
| 12.4.0 | 2026-05-27 | Python 3.14. The API exposes a node's full Kedro name: field `full_name` (#2621). Right-click callback for host apps (#2609) |
| 12.3.0 | 2026-01-29 | Node previews: Mermaid, text, image (#2554) |
| 12.2.0 | 2025-11-17 | Custom node colours through `.viz/styles.json`. HTML previews. Python 3.9 dropped |
| 12.0.0 | 2025-07-23 | Workflow view. Kedro 0.x dropped |
| 11.1.0 | 2025-07-08 | Last line that supports Kedro 0.19; also supports Kedro 1.0 |
| 11.0.0 | 2025-03-14 | **Experiment tracking removed** (#2237). `NotebookVisualizer`. Horizontal layout. ESM bundle |
| 10.1.0 | 2024-11-21 | Python 3.12 and 3.13. Port check before start. `behaviour.reFocus`. Telemetry moves to opt-out |
| 10.0.0 | 2024-09-19 | `--lite`. Visual slicing. `onActionCallback` |
| 9.2.0 | 2024-07-29 | Previews left out of `build` and `deploy` unless asked. Files move to `.viz/`. The `options` prop reaches the internal state |
| 8.0.0 | 2024-03-04 | Azure and GCP deploy. Previews on by default. pydantic 2 |
| 7.0.0 | 2023-12-19 | `kedro viz build` follows in 7.1.0 (2024-01-22). `kedro viz run` becomes a subcommand. `kedro viz deploy` for AWS. React 18. (Dataset statistics came in 6.4.0) |
| 3.12.0 | 2021-06-07 | Plotly charts. The FastAPI back end |

npm carries 12.4.0 and 12.6.0 but has no 12.5.0 (registry record, 2026-12-24). Do not pin the component to 12.5.0.

### 2.2 Compatibility

| Kedro-Viz | Kedro | Python | Source |
|---|---|---|---|
| 12.6.0 | `>=1.0.0`; below it the import raises `RuntimeError` | `>=3.10`; warns on 3.15 and later | `METADATA`; `kedro_viz/__init__.py` |
| 12.0.0 to 12.5.0 | 1.x only | 3.10 and later from 12.2.0; 3.9 until then | `RELEASE.md` |
| 11.1.0 | 0.19 and 1.0 | not stated for this release | `RELEASE.md`; the `RuntimeError` text names it as the last choice for older Kedro |
| next release **[main]** | not stated as changed | `>=3.11` | `RELEASE.md` on `main` |

Main requirements of 12.6.0 (`METADATA`): fastapi `>=0.100.0,<0.200.0`, uvicorn `>=0.30.0,<1.0`, pydantic 2, networkx,
orjson, pandas `>=2.0,<4.0`, plotly, ipython `>=8.10,<9.0` (so IPython 9 cannot share the environment), fsspec,
`secure>=2.0.1`, watchfiles, werkzeug, pathspec, and `kedro-telemetry>=0.6.0`, which switches usage reporting on unless
you refuse it (section 11.3). Extras: `aws` (s3fs), `azure` (adlfs), `gcp` (gcsfs). The compatibility table in
upstream's `README.md` is out of date: it says that Python 3.9 works with the latest release. Use `METADATA`.

### 2.3 What `main` changes after 12.6.0, unreleased on 2026-12-24 **[main]**

| Change | Effect |
|---|---|
| `kedro viz run` notices a dead server process (#2813) | It stops at once with exit code 1 and `Failed to start Kedro-Viz: the server process exited with exit code <n>`. In 12.6.0 it waits up to 10 minutes. Not with `--autoreload` |
| Dataset statistics for polars frames (#2811) | A lazy frame records columns, not rows |
| Dataset statistics for dictionaries of pandas frames (#2771) | A new statistic, `partitions`; the folder's size is summed on local storage |
| Python 3.10 dropped (#2829) | Minimum 3.11 |
| Documentation for agents (#2838, #2839) | `llms.txt`, `llms-full.txt`, a "Kedro-Viz for LLMs" page, a Markdown copy of every page (section 16, row 1) |

### 2.4 Open on 2026-12-24, as status only: do not write code against it

| Item | What it would change |
|---|---|
| Pull request 2782, with issues 2265, 2723, 2724, 2757, 2775 and 2776 | The graph would come from Kedro's read-only inspection snapshot instead of live objects, and the live project would load on the first node click. 12.6.0 does not use that API. The author states that node ids stay the same |
| Issues 2531 and 2532 | Workflow view for partial runs and for the parallel and thread runners |
| Issue 2841, pull request 2844 | Keep an embedded component from changing the host page's address |
| Issues 2303, 1857 and 2828 | Building without the project's credentials; a `kedro viz export` command without a server; Python 3.15 |

### 2.5 What is gone, and what to use instead

| Gone | Since | Instead |
|---|---|---|
| Experiment tracking, `kedro_viz.integrations.kedro.sqlite_store.SQLiteStore`, `tracking.*` datasets, the runs page | 11.0.0 | `kedro-mlflow` (`docs/migrate_experiment_tracking.md`). Delete the `SESSION_STORE_CLASS` and `SESSION_STORE_ARGS` lines from `settings.py`, or the project does not load |
| Any GraphQL endpoint | The 12.6.0 package declares no GraphQL dependency and has no such route | The REST routes in section 5 |
| `--ignore-plugins` | 9.0.0 | Hooks are off by default; `--include-hooks` turns them on |
| `layer:` at the top level of a catalog entry | Kedro 0.19 | `metadata: kedro-viz: layer:` |
| `kedro viz deploy --region` | after 7.0.0 (`docs/publish_and_share_kedro_viz_on_aws.md`) | `--platform`, `--endpoint`, `--bucket-name` |

## 3. Command line in full

### 3.1 Commands

The plugin adds one group, `kedro viz`, with three commands (`kedro_viz/launchers/cli/main.py`): `run` loads the project
and starts a web server, and does not return to the shell; `build` writes a static site to `build/`; `deploy` writes the
same files to a cloud bucket. Without a command name, `run` is used, so `kedro viz --lite` equals `kedro viz run
--lite`. There is no command that exports an image, exports JSON alone, or lists nodes.

### 3.2 `kedro viz run`: options

Source: `kedro_viz/launchers/cli/run.py:run` and the command's own `--help` output.

| Option | Default | Effect |
|---|---|---|
| `--host TEXT` | `127.0.0.1` | Address to listen on. Use `0.0.0.0` in a container |
| `--port INTEGER` | `4141` | Port. If it is taken, the next four are tried; then the command exits 1 |
| `--browser` / `--no-browser` | `--browser` | Opens a browser window, only when the host is `127.0.0.1`, `localhost` or `0.0.0.0` |
| `--load-file TEXT` | none | Serves a folder written earlier instead of a project. Give a path **relative** to the current folder |
| `--save-file FILE` | none | Writes the JSON to this folder, then serves as usual. The folder must not exist yet |
| `-p`, `--pipeline TEXT` | none | Loads only this registered pipeline. Without it, all are loaded and `__default__` is shown first |
| `-e`, `--env TEXT` | none, or the `KEDRO_ENV` variable | Kedro configuration environment |
| `-a`, `--autoreload` | off | Restarts the server when a `.py`, `.yml`, `.yaml` or `.json` file changes, and reloads the page |
| `--include-hooks` | off | Runs the project's and the plugins' hooks while loading |
| `--params TEXT` | empty | Extra parameters, same syntax as `kedro run --params` |
| `--lite` | off | Experimental. Replaces missing imports with stand-ins |

### 3.3 `kedro viz run`: what happens, in order

1. Without `--load-file`, it looks for a `pyproject.toml` that contains `[tool.kedro]`, here and then in each parent
   folder. If there is none it prints an error and returns, **with exit code 0**.
2. It asks PyPI for the newest version, with a 30-second limit. In a network that drops packets, this delays the start.
   No option turns it off (`kedro_viz/integrations/pypi/__init__.py`).
3. It picks a port. The message "Port 4141 is already in use" means the printed address is not the one you asked for.
   Read the address from the output.
4. It starts the server in a second process, then polls `http://<host>:<port>/api/main` once a second, for up to 600
   seconds, until it answers 200.
5. It prints the address and opens a browser if allowed. The first process then stays until the second one ends.

Consequences:
- If the project fails to load, the second process dies with a traceback but the command keeps polling for 10 minutes
  (`launchers/utils.py:_wait_for`). Fixed on `main`, not in 12.6.0.
- The polling uses the `requests` library, which honours proxy variables. Behind a corporate proxy set
  `NO_PROXY=127.0.0.1,localhost`. **[inferred]**
- `--load-file` with an absolute path passes the first check but is then joined to the current folder
  (`server.py:run_server`), so the server finds no file **[run]** and the command polls until its limit. **[inferred]**
- `--load-file` together with `--autoreload` exits 1, because there is no project folder to watch. **[run]**
- `--save-file` rejects an existing folder: the option is declared as a file, so the second run with the same name ends
  with `File '<name>' is a directory`. **[run]** Remove the folder first.

### 3.4 Running the server unattended

Prefer the export script (section 9.3). When a server is needed:
```bash
export DO_NOT_TRACK=1 NO_PROXY=127.0.0.1,localhost
setsid kedro viz run --no-browser --port 4141 > viz.log 2>&1 &
pid=$!
for i in $(seq 1 90); do
  curl -fsS http://127.0.0.1:4141/api/main -o main.json && break
  grep -q "Traceback" viz.log && break
  sleep 1
done
# use main.json, then stop the whole group:
kill -- -"$pid"
```

The server is a child process that is not stopped with its parent, hence `setsid` and the group kill. The loop stops on
a traceback because the command does not. This pattern was not run here. **[inferred]**

### 3.5 What `--lite` does and skips

It parses the project's Python files without running them (not those that start with a dot or that `.gitignore` names),
tests whether each imported module can be found, and replaces every missing one with a `MagicMock` during the load
(`kedro_viz/integrations/kedro/lite_parser.py`, `data_loader.py`). The project then loads **as usual**: `settings.py`
and the pipeline registry are still imported and still run. The page shows a banner, and `/api/metadata` answers
`"has_missing_dependencies": true`.

**In 12.6.0, `--lite` loses every dataset that needs numpy, pandas ones included.** During the load Kedro imports
pandas. Kedro-Viz then drops the modules that were imported in the load, and numpy refuses a second import: `cannot load
module more than once per process`. On a healthy toy project all pandas datasets were drawn as `MemoryDataset`, with no
layers. With one more pandas entry that no pipeline used, the load failed with `DatasetError`. **[run]** (the command's
own server function in a spawned process, with the web server call replaced). From Python, `import pandas` before the
load avoids both **[run]**; the command line has no option for it.

Use `--lite` for the shape of a graph only. It is not a sandbox, and does not help with a missing credential, a syntax
error or a broken entry that no pipeline uses (section 4.3).

### 3.6 `kedro viz build`

Options: `--include-hooks` and `--include-previews`, both off by default. That is all: there is no `--env`,
`--pipeline`, `--params`, `--lite` or output folder option (`launchers/cli/build.py`).

| Behaviour | Source |
|---|---|
| Takes the current folder as the project root. In a subfolder it fails with `Given configuration path either does not exist` **[run]** | `launchers/cli/utils.py:_load_and_deploy_viz` uses `Path.cwd()` |
| Writes to `build/` in the current folder, and creates it if needed | `integrations/deployment/local_deployer.py` |
| Never deletes earlier content, so a removed dataset's file stays | same; this repository's `viz-build` task in `pixi.toml` removes the folder first for this reason |
| Uses the environment in `KEDRO_ENV` when set, else Kedro's default | `kedro/framework/session/session.py:KedroSession.create` **[run]** |
| Exports every registered pipeline. Gives up after 300 seconds | `api/rest/responses/save_responses.py`; `constants.py:VIZ_DEPLOY_TIME_LIMIT` |
| **Catches every error, prints it, and exits 0** **[run]** | `launchers/cli/utils.py:create_shareableviz_process` |

The last row has caught this repository: a missing credentials key left a "green" build with no output
(`src/shared/packages/pyforge-atlas/tools/viz_build_check.py` records it). Upstream's own demo workflow searches the
output for `Success!` instead of using the exit code (`.github/workflows/deploy-demo-with-kedro-builder.yml` at
`v12.6.0`). Testing for files is stronger: `api/deploy-viz-metadata` is written last, so if it exists after a clean
start, the build ran to its end.

### 3.7 `kedro viz deploy`

Three required options: `--platform` (`aws`, `azure` or `gcp`, any letter case), `--endpoint` (the site's public
address; it is only printed back, nothing is sent to it) and `--bucket-name` (a bucket, or the storage account on
Azure). Two flags, as in section 3.6: `--include-hooks` and `--include-previews`. Same helper as `build`, so the same
silent exit code. Section 8.5 has targets and credentials.

### 3.8 Exit codes

| Situation | Exit code |
|---|---|
| `run` outside a project; `deploy` with an unknown platform | 0 **[run]** |
| `run`: the `--load-file` path does not exist | 1 **[run]** |
| `run`: no port of the five is free; or the project fails to load (after up to 600 seconds) | 1 **[inferred]** |
| `run --save-file` with an existing folder; `deploy` without a required option | 2, a usage error **[run]** |
| `build`: wrong folder, import error in the project, broken catalog entry | 0, and no `build/` folder **[run]** |
| `build` or `deploy`: time-out; `deploy`: any other failure | 0 **[inferred]** |

## 4. What it loads and how

### 4.1 The load, step by step

| Step | Kedro call | Source |
|---|---|---|
| 1. Configure the project | `configure_project(package_name)`, or `bootstrap_project(path)` when no package name is known | `integrations/kedro/data_loader.py:load_data` |
| 2. Open a session | `KedroSession.create(project_path, save_on_close=False, env, runtime_params)` | `_load_data_helper` |
| 3. Silence hooks | Replaces the session's hook manager with one that ignores all calls, unless `--include-hooks` | same |
| 4. Read the catalog | `session.load_context()`, then `context.catalog` | same |
| 5. Read the pipelines | `dict(pipelines)`, which runs `register_pipelines()` | same |
| 6. Read extras | `.viz/stats.json` and `.viz/styles.json` | `_create_node_extras_mapping` |
| 7. Create datasets | `catalog.get(name)` for every dataset any pipeline uses | `data_access/managers.py:resolve_dataset_factory_patterns` |
| 8. Build the graph | Walks `pipeline.nodes`, `inputs()`, `outputs()`, `only_nodes_with_namespaces()` | `add_pipeline`; `repositories/modular_pipelines.py` |

Hooks are still **registered** in step 2, so hook classes named in `settings.py` are imported and created. Only their
methods are not called. A hook that adds datasets or changes the catalog is therefore invisible by default. Pass
`--include-hooks` for such a project, and know that every plugin's hooks then run too, including usage reporting.

### 4.2 Datasets are created, not loaded

Creating a dataset object runs its constructor, and some constructors open connections or check credentials. Kedro-Viz
first creates the datasets that a pipeline uses, and swallows any error (`except Exception: continue`). Then, to collect
layers, it creates **all** entries in the catalog (`repositories/catalog.py:layers_mapping`). Errors there are not
swallowed.

### 4.3 What a broken entry does

Observed by loading small catalogs in memory. **[run]**

| Situation | Result |
|---|---|
| A pipeline uses an entry whose library is missing | The graph loads. The dataset is drawn as `io.memory_dataset.MemoryDataset` and loses its layer. No error |
| A pipeline uses an entry with a wrong argument | The same |
| The catalog holds a broken entry that **no** pipeline uses | The whole load fails with `DatasetError` |
| An entry names a `credentials:` key that is not in `credentials.yml` | The whole load fails with `KeyError: "Unable to find credentials ..."` |
| Two transcoded versions of one dataset have different layers | The whole load fails with `ValueError: Transcoded datasets should have the same layer` |
| `metadata: kedro-viz:` holds a string instead of a mapping | The whole load fails with `TypeError: string indices must be integers` |

The first two rows are the dangerous ones: **a green build does not prove that the catalog works**. Compare the
`dataset_type` in the export with the type in `catalog.yml` (section 13.3). `--lite` does not change the first and third
rows: Kedro creates datasets late, after Kedro-Viz has already removed its stand-in class. **[run]**

Credentials: `{}` for each key is enough for this repository's catalog (`.github/workflows/kedro-viz-publish.yml`).
Issue 2303 reports constructors that reject a dummy value, so test each type.

### 4.4 Node ids

`kedro_viz/utils.py`:

| Element | Id |
|---|---|
| Task | First 8 hex digits of the SHA-1 of `str(node)`, which is `name: function([inputs]) -> [outputs]` |
| Dataset, parameter | First 8 hex digits of the SHA-1 of the name, with any `@version` part removed |
| Modular pipeline | The namespace itself, such as `data_science` |

- A dataset's id is stable while its name is. A task's id changes when its name, function name, inputs or outputs
  change. Compare graphs by name, not by id, when you want a readable difference.
- An id can be computed without Kedro-Viz: `hashlib.sha1(b"companies").hexdigest()[:8]` gives `aed46479`.
- A node made from an object with `__call__` takes the object's class name, and one made from a `functools.partial` the
  name of the wrapped function. Their generated names (`Fit__cb9abe92`, `partial(scale)__7574be0a`) and their ids stay
  the same between processes. **[run]**

### 4.5 Layers, tags, namespaces, parameters

**Layers.** Set per dataset in the catalog, as `metadata: {kedro-viz: {layer: raw}}`.

- The order of layers is worked out from the graph: a layer comes before those that depend on it
  (`services/layers.py:sort_layers`). You cannot set it.
- If two layers depend on each other, layers are switched off with the warning `Layers visualisation is disabled as
  circular dependency detected among layers`, and the export has `"layers": []`.
- The `layers` list of one pipeline can name layers that only other pipelines use, because the function looks at all
  nodes. **[run]** Take the layers from the nodes when you need the exact set. By the source's own note, the search is
  recursive and does not work on more than about 1,000 nodes.

- **Tags.** A task has its Kedro tags. A dataset gets the tags of every task that reads or writes it.
- **Namespaces.** Each part of a namespace becomes a modular pipeline node: `a.b` gives `a` and `a.b`
  (`repositories/modular_pipelines.py:_explode_namespace`). The nodes appear in the API as type `modularPipeline`, and
  extra edges connect them to their inputs and outputs. If such an edge would create a cycle, it is dropped. In the page
  they are collapsed at first; the "expand all" button, the `expandAllPipelines` option or the URL parameter opens them.
- **Transcoding.** `clean@pandas` and `clean@spark` become one dataset node named `clean`. Its `dataset_type` is empty
  in the graph; the node detail lists `original_type` and `transcoded_types`. **[run]**
- **Parameters.** `parameters` and each `params:x` are nodes of type `parameters`. They are hidden in the page by
  default. Their **values** are loaded and written into the graph JSON, in the `parameters` field of each task that uses
  them. A value that JSON cannot hold is written as text (`nodes.py:ParametersNode.parameter_value`).

### 4.6 Node code and file path

`node_metadata.py:TaskNodeMetadata`: the code is read with Python's `inspect.getsource`. Decorated functions are
unwrapped once. For anything that is not a plain function or a bound method (a partial, a callable object), code and
path are empty. **[run]** The path is relative to the parent of the current folder, or absolute when the file lies
elsewhere. There is no option to leave the code out. To publish without it, clean the build (section 8.4).

### 4.7 Dataset previews

A dataset has a preview when its class has a `preview()` method. The type of preview is the method's **return
annotation**, read by name (`node_metadata.py:DataNodeMetadata.set_preview_type`).

| Annotation | Drawn as | Content |
|---|---|---|
| `TablePreview` | Table | `{"index": [...], "columns": [...], "data": [[...]]}` |
| `PlotlyPreview` | Plotly chart | `{"data": [...], "layout": {...}}` |
| `ImagePreview` | Image | Base64 text, shown as PNG |
| `JSONPreview` | Tree | JSON **as text**: the page parses it |
| `HTMLPreview` | Text | Markdown or HTML, cleaned by DOMPurify first |

Classes with a preview in `kedro-datasets` 9.6.0: `pandas.CSVDataset`, `pandas.ExcelDataset`, `pandas.JSONDataset`,
`pandas.ParquetDataset`, `pandas.SQLTableDataset`, `polars.CSVDataset`, `polars.EagerPolarsDataset`, `json.JSONDataset`,
`yaml.YAMLDataset`, `plotly.PlotlyDataset`, `plotly.JSONDataset`, `matplotlib.MatplotlibDataset`. Table previews show 5
rows by default. Kedro-Viz itself sets no size limit: a large JSON or image goes into the answer whole.

A preview reads real data: for `pandas.SQLTableDataset` it runs a query on the database, and the rows end up in the
JSON. Treat `--include-previews` and `--save-file` as copying data out of the project. A preview that fails logs
`'<name>' could not be previewed` and is left out; it never stops the load.

Switching previews off:

| Scope | How |
|---|---|
| One dataset | `metadata: kedro-viz: preview: false` |
| Fewer rows | `metadata: kedro-viz: preview_args: {nrows: 3}`. The keys are the method's own arguments |
| A static build or deploy | The default. `--include-previews` turns them on |
| A live server | No server option. The page's settings switch only hides them; the API still sends them |
| `--save-file` | Previews are always **on** (`server.py:run_server` passes `True`) |
| Your own export call | The third argument of `save_api_responses_to_fs` (section 9.3) |

### 4.8 Node previews

Experimental, with Kedro 1.2.0 or later and Kedro-Viz 12.3.0 or later (`docs/preview_nodes.md`). A node may carry a
function that takes no arguments and returns one of Kedro's preview classes:
```python
from kedro.pipeline.preview_contract import MermaidPreview

def explain() -> MermaidPreview:
    return MermaidPreview(content="graph TD; raw-->clean;")
node(clean, "raw", "clean", name="clean_node", preview_fn=explain)
```

- Accepted: `TextPreview`, `MermaidPreview`, `ImagePreview`. `CustomPreview` exists in Kedro but Kedro-Viz drops it.
- The function runs on a click, and during **every** export. `--include-previews` does not control it.
- Mermaid runs with its strict security level. An `ImagePreview` that is a web address is not shown as one: anything
  that does not start with `data:` is treated as base64 PNG data
  (`src/components/preview-renderer/preview-renderer.jsx`).

### 4.9 Dataset statistics

A hook that Kedro-Viz registers for every `kedro run` in the environment records `rows`, `columns` and `file_size` for
each pandas DataFrame that is loaded or saved (`integrations/kedro/hooks.py`). It writes `<project>/.viz/stats.json`
when the pipeline ends without error, for example `{"companies": {"rows": 77096, "columns": 5, "file_size": 1810602}}`.
Keys are dataset names without any `@version`. Each run replaces the file, so after a partial run it holds only that
run's datasets. You may write the file yourself, but the page shows only these three numbers (`src/config.js`).

To switch off both this hook and the run-status hook, set `DISABLE_HOOKS_FOR_PLUGINS = ("kedro-viz",)` in `settings.py`.

## 5. The server and its API

### 5.1 Two applications

FastAPI apps, served by uvicorn (`kedro_viz/api/apps.py`): the **project app** (`create_api_app_from_project`) for a
normal run, and the **file app** (`create_api_app_from_file`) for `--load-file`. Both keep FastAPI's own pages on
(`/docs`, `/redoc`, `/openapi.json`), so a running server describes its own API. **[run]**

### 5.2 Routes

`P` is the project app, `F` the file app. Models are in `kedro_viz/api/rest/responses/`.

| Method and path | In | Answer | Model | Errors |
|---|---|---|---|---|
| `GET /` | P, F | The web page | HTML | |
| `GET /workflow` | P | The same page | HTML | 404 in F |
| `GET /assets/...`, `GET /favicon.ico` | P, F; the icon only in P | Scripts, styles, icon | files | |
| `GET /api/main` | P, F | Graph of `__default__`, or of the first registered pipeline when there is no `__default__` | `GraphAPIResponse` | |
| `GET /api/pipelines/{id}` | P, F | Graph of one registered pipeline | `GraphAPIResponse` | P: 404 `{"message": "Invalid pipeline ID"}` |
| `GET /api/nodes/{id}` | P, F | Details of one node. For a modular pipeline P answers `{}`; F, see section 5.6 | `NodeMetadataAPIResponse` | P: 404 `{"message": "Invalid node ID"}` |
| `GET /api/run-status` | P, F | Last recorded run | `RunStatusAPIResponse` | 500 `{"message": "Failed to get run status data"}` |
| `GET /api/version` | P, F | Installed and newest version | `VersionAPIResponse` | |
| `GET /api/metadata` | P | Lite-mode flag, fsspec check | `MetadataAPIResponse` | 500 |
| `POST /api/deploy` | P | Uploads a static site | body `DeployerConfiguration` | 422 for a missing field; 400, 401, 500 |
| `GET /api/reload` | P | 304 when nothing changed, else 200. Needs an `If-None-Match` header | none | 400 without the header |
| `GET /api/deploy-viz-metadata` | F | Build time and version | JSON file | 500 for a folder made by `--save-file`, which lacks the file |

The codes were observed by calling both applications in process **[run]**, except the 400 and 401 of the deploy route
and the 500 of the run-status and metadata routes. There is no GraphQL route, no event stream, no WebSocket, and no
route that starts a run.

### 5.3 The graph: `GraphAPIResponse`

`responses/pipelines.py`. Shape, shortened from a real answer of a toy project **[run]**:
```json
{
  "nodes": [
    {"id": "a3eacaaa", "name": "clean_node", "full_name": "dp.clean_node", "type": "task",
     "tags": ["dp"], "pipelines": ["__default__", "dp"], "modular_pipelines": ["dp"],
     "parameters": {"alpha": 3}, "node_extras": null},
    {"id": "ce15802a", "name": "raw", "type": "data", "tags": ["dp"],
     "pipelines": ["__default__", "dp"], "modular_pipelines": ["dp"], "layer": "raw",
     "dataset_type": "pandas.csv_dataset.CSVDataset", "node_extras": null}
  ],
  "edges": [{"source": "ce15802a", "target": "a3eacaaa"}],
  "layers": ["raw", "primary"],
  "tags": [{"id": "dp", "name": "dp"}],
  "pipelines": [{"id": "__default__", "name": "__default__"}, {"id": "dp", "name": "dp"}],
  "modular_pipelines": {"__root__": {"id": "__root__", "name": "__root__", "inputs": [], "outputs": [],
    "children": [{"id": "dp", "type": "modularPipeline"}]}},
  "selected_pipeline": "__default__"
}
```

| Field | Meaning | Watch for |
|---|---|---|
| `nodes[].type` | `task`, `data`, `parameters` or `modularPipeline` | |
| `nodes[].name` | A task's own name without namespace, or its function name. A dataset's full name | Not unique for tasks: use `full_name` |
| `nodes[].full_name` | A task's full Kedro name | Tasks only. For an unnamed node it is `function__<8 hex digits>` |
| `nodes[].parameters` | Parameter names **and values** | Tasks only |
| `nodes[].dataset_type` | Last two parts of the module, then the class | Empty for parameters and transcoded datasets |
| `nodes[].layer` | Layer name or null | Not on tasks |
| `nodes[].node_extras` | `{"stats": ..., "styles": ...}` or null | |
| `nodes[].pipelines` | Every registered pipeline that has the node | For a modular pipeline node, only the pipeline that was asked for last |
| `edges` | Pairs of ids | Contains extra edges to and from `modularPipeline` nodes. Drop these to get the true graph |
| `modular_pipelines` | Tree, keyed by namespace, with root `__root__` | `inputs` and `outputs` are ids |

**There is no field that marks a free input.** Work it out: a `data` node that is the target of no edge. In the node
detail, a missing `run_command` on a dataset says the same.

**Order is not stable.** Nodes' tags, the edges and several other lists come from Python sets, so two exports of the
same project differ in order unless `PYTHONHASHSEED` is fixed. **[run]** Compare as sets, or set the variable.

### 5.4 Node details

`responses/nodes.py`. One of four shapes, by node type:

| Type | Fields |
|---|---|
| Task | `code`, `filepath`, `parameters`, `inputs`, `outputs`, `run_command`, `preview` |
| Dataset | `type`, `filepath`, `run_command`, `preview`, `preview_type`, `stats` |
| Transcoded dataset | `original_type`, `transcoded_types`, `filepath`, `run_command`, `stats` |
| Parameters | `parameters` |

- The live server leaves out fields that are null; a file written by an export keeps them as `null`.
- `run_command` is a ready command: `kedro run --to-nodes='dp.clean_node'` or `kedro run --to-outputs=clean`. For a
  transcoded dataset it uses the name with its `@version`.
- A dataset's `filepath` is absolute for local files, because Kedro makes catalog paths absolute. It therefore contains
  the folder of the machine that made the export.
- `inputs` and `outputs` are names in the order of the node's definition, with any `@version` kept.

### 5.5 Version, metadata, deploy

| Route | Body |
|---|---|
| `/api/version` | `{"installed": "12.6.0", "is_outdated": false, "latest": "12.6.0"}`. The live route asks PyPI on every call. When PyPI cannot be reached it answers `"is_outdated": true, "latest": "None"` **[run]**, so the page announces an update that does not exist. The static file repeats the installed version |
| `/api/metadata` | `{"has_missing_dependencies": false, "package_compatibilities": [{"package_name": "fsspec", "package_version": "...", "is_compatible": true}]}` |
| `POST /api/deploy` | Takes `{"platform": "aws", "endpoint": "...", "bucket_name": "...", "is_all_previews_enabled": false}`; answers `{"message": "Website deployed on AWS", "url": "<endpoint>"}` |

After a deploy from a running server, that server's own previews follow the flag used in the deploy until it restarts:
the switch is stored on the class (`save_responses.py`, `DataNodeMetadata.set_is_all_previews_enabled`). **[run]**

### 5.6 Files that a static build writes

The JSON files have **no extension**; their names equal the last part of the route: `api/main`, `api/pipelines/<name>`
(one per registered pipeline), `api/nodes/<id>` (one per node, all pipelines together), `api/run-status`, `api/version`,
and `api/deploy-viz-metadata` (build and deploy only, not `--save-file`).

Two traps:
- The file for a **modular pipeline** node does not hold `{}`. It holds a dump of the response object: `{"status_code":
  200, "background": null, "body": "{}", "raw_headers": [...]}`. **[run]** Skip these ids when you read the folder.
- Under `--load-file`, the file app refuses names that `secure_filename` would change. `GET /api/pipelines/__default__`
  therefore answers 400 `Invalid path`, as would a pipeline name with a space or a leading underscore. **[run]** The
  page is not affected for `__default__`, because it reads that graph from `/api/main`.

### 5.7 Caching, compression, front end, autoreload

- No compression and no caching headers are set by Kedro-Viz. **[run]** Put a proxy in front if you need them.
- The page is a React app, built by Vite and shipped in the Python wheel under `kedro_viz/html/`: no Node.js is needed.
  It uses relative addresses (`./assets/...`, `./api/...`), so it works under a sub-path, with the two exceptions in
  section 11.2.
- `ADD_SECURITY_HEADERS=true` is meant to add security headers. **Do not set it with 12.6.0**: every request then
  answers 500, because the code uses an attribute (`framework`) that the `secure` package, at 2.0.2, does not have.
  **[run]** Set headers in the proxy.
- `--autoreload` watches the project folder for `.py`, `.yml`, `.yaml` and `.json` files, except what `.gitignore` names
  and `notebooks/` (`kedro_viz/autoreload_file_filter.py`). A change restarts the whole server process, so the project
  is loaded again in full. The page asks `/api/reload` every 3 seconds and reloads itself when the answer is 200. A run
  that writes `.viz/*.json` triggers a reload unless `.viz` is in `.gitignore`. **[inferred]**

## 6. Run status and events

### 6.1 The chain

`kedro run` calls the hook `PipelineRunStatusHook`, which collects events in memory. At the end, or on an error, it
writes `<project>/.viz/kedro_pipeline_events.json`. `GET /api/run-status` turns that file into one summary, and the
page's Workflow view draws it. Sources: `kedro_viz/integrations/kedro/run_hooks.py`, `hooks_utils.py`,
`api/rest/responses/run_events.py`. The hook is registered by the package's `kedro.hooks` entry point, so it is active
in every environment that has Kedro-Viz.

### 6.2 The events file

A JSON list. Each run replaces it.

| `event` | Other fields |
|---|---|
| `before_pipeline_run` | `timestamp` |
| `after_dataset_loaded`, `after_dataset_saved` | `dataset`, `node_id` (the dataset's id), `status` (always `Available`), `size` in bytes |
| `after_node_run` | `node`, `node_id`, `duration` in seconds, `status` (`success`) |
| `on_node_error` | `node`, `node_id`, `error`, `timestamp`, `traceback` |
| `on_pipeline_error` | `error`, `timestamp`, `traceback`, and when known `dataset`, `operation` (`loading` or `saving`), `node`, `node_id`, `status` (`not_started`) |
| `after_pipeline_run` | `timestamp` |

`size` comes from the dataset's file and is 0 when the dataset has no file.

### 6.3 Which runs are recorded

The hook asks two questions, and records only when both answers are yes.

**Is it a full run?** `hooks_utils.py:is_default_run` looks at `pipeline_name`, `tags`, `from_nodes`, `to_nodes`,
`node_names`, `from_inputs`, `to_outputs` and `namespace`. Kedro sends `pipeline_names` and `namespaces`, in the plural,
so these two are never seen. Observed through Kedro's own session **[run]**:

| Command | Upstream's documentation | What happens |
|---|---|---|
| `kedro run` | Recorded | Recorded |
| `kedro run --tags x`, `--from-nodes`, `--to-nodes`, `--nodes` | Not recorded | Not recorded, with a warning |
| `kedro run --pipeline x`, `--pipelines x,y`, `--namespaces x` | Not recorded | **Recorded as if it were a full run** |
| `kedro run --only-missing-outputs` | not stated | Recorded as if it were a full run |

After `kedro run --pipeline x`, the Workflow view shows `__default__` with every node outside `x` as skipped.

**Is the runner sequential?** Kedro sends the runner's class name. `SequentialRunner` is recorded, and so is
`session.run()` with no runner given, because Kedro fills in the default first. No other runner is recorded, and a
warning says so. **[run]**

### 6.4 The summary: `RunStatusAPIResponse`

```json
{
  "nodes": {"a3eacaaa": {"duration": 0.5, "status": "success", "error": null}},
  "datasets": {"ce15802a": {"name": "raw", "size": 10, "status": "success", "error": null}},
  "pipeline": {"run_id": "badb71a3-44c3-4975-bf5f-1421c6a25b4d",
    "start_time": "2026-12-24T10:00:00+00:00", "end_time": "2026-12-24T10:00:02+00:00",
    "duration": 2.0, "status": "success", "error": null}
}
```

`status` is `success` or `failed`, nothing else; the page draws "skipped" for a node with no entry. A node's `error` is
`{"message": ..., "traceback": ...}`; a dataset's adds `error_node` and `error_operation`. `duration` of the pipeline is
end minus start, or the sum of node durations when a time is missing.

Read it with care:
1. **No run gives `"status": "success"`.** A missing file, an unreadable file or a project not found all give an empty
   answer whose `run_id` is `default-run-id` and whose `status` is `success`. **[run]** Test `run_id` first.
2. **`run_id` is not Kedro's.** It is a new random value on every request. **[run]** Do not store it as a key. Use
   `start_time`.
3. **The file is looked up from the current folder.** The hook writes to the project root, but the API reads
   `.viz/kedro_pipeline_events.json` relative to where the server was started. Started from a subfolder, the answer is
   empty. **[run]** Start it at the root.

### 6.5 Limits, and supplying run data yourself

- One run only, the last one, from a file on the local disk. A run on another machine appears only if you copy its file.
- No progress: the file is written at the end or on the first error, never during the run. Polling shows nothing new.
- **Not safe for a long-lived process.** The hook is one object per process and never clears its list. A second run in
  the same Python process adds its events to the first one's, so the start time is that of the first run. After one
  recorded run, a later partial run is recorded too. Kedro's `KedroServiceSession`, made for many runs in one process,
  has this problem: three runs left one file with the events of all three. **[run]** For a service, start each run in
  its own process, or switch the hook off (section 4.9) and record runs yourself.
- `stats.json` and the events file are written by two separate hooks and can disagree (upstream issue 2455).

**Supplying run data yourself.** To show a run that Kedro-Viz did not record, either write a file in the format of
section 6.2 to `.viz/kedro_pipeline_events.json` (ids as in section 4.4), or give the React component an object in the
format of section 6.4 as `runData` (section 7.5). The second is the better base for a product: you control the source,
the time of update and the access rights.

## 7. Embedding

### 7.1 Choose a way

- **Iframe on a static build**: a read-only graph in any page, without a JavaScript build; about 9.5 MB of files per
  copy.
- **React component with data**: for a React 18 app that owns the data, the login and the run status. You supply the
  node details, and the component changes the page's address (section 7.6).
- **`NotebookVisualizer` HTML** (section 9.2): one HTML text from Python, with its script from a public CDN.
- **Iframe on a live server**: development only, because the server has no login (section 11.1).

### 7.2 The React component

```bash
npm install @quantumblack/kedro-viz react@18 react-dom@18
```

```jsx
import KedroViz from '@quantumblack/kedro-viz';
import '@quantumblack/kedro-viz/lib/styles/styles.min.css';

export const Graph = ({ graph, run }) => (
  <div style={{ height: '80vh' }}>
    <KedroViz
      data={graph}
      runData={run}
      options={{ display: { globalNavigation: false, sidebar: false }, theme: 'light' }}
      onActionCallback={(action) => console.log(action.type, action.payload)}
    />
  </div>
);
```

- The default export is the component. The package also exports `./lib/styles/styles.min.css` and sample graphs under
  `./lib/utils/data/*`. React and react-dom `^18.2.0` are peer dependencies; React 19 is not declared (`package.json`).
- `graph` is the parsed content of `api/main` or `api/pipelines/<name>`. The component fills its parent, so the parent
  needs a height. Server-side rendering is not supported (`README.npm.md`).

With Next.js, load it in the browser only (`README.npm.md`): `const KedroViz = dynamic(() =>
import('@quantumblack/kedro-viz'), { ssr: false });`, with `dynamic` from `next/dynamic`.

With Vite's development server, upstream issue 2841 excludes the package from pre-bundling to avoid an error in the
layout worker: `optimizeDeps: { exclude: ['@quantumblack/kedro-viz'], include: ['react', 'react-dom',
'react-dom/client', 'react/jsx-runtime', 'plotly.js-dist-min'] }`.

### 7.3 Props

`src/components/app/app.jsx` and `src/store/initial-state.js` at `v12.6.0`.

| Prop | Type | Meaning |
|---|---|---|
| `data` | object, or the string `'json'` | The graph. The object needs `nodes` and `edges`; `layers`, `tags`, `pipelines`, `modular_pipelines` and `selected_pipeline` are optional. `'json'` makes it fetch from `./api/` next to the page |
| `runData` | object | Run status, in the shape of section 6.4. All three parts (`nodes`, `datasets`, `pipeline`) must be objects |
| `options` | object | See section 7.4 |
| `onActionCallback` | function | Called with `{type, payload}` |

Nothing else is read: older examples that pass `theme`, `display` or `expandAllPipelines` directly have no effect in
12.6.0: these belong inside `options`.

No `data` throws `No data provided to Kedro-Viz`; missing arrays throw `Invalid Kedro-Viz data input`; a `runData`
without all three parts throws `Invalid Kedro-Viz run data input`. The smallest valid graph is `{nodes: [{id, name,
type}], edges: [{source, target}]}` (upstream's own test, "legacy dataset", in `app.test.jsx`).

### 7.4 Options

Documented in `README.npm.md`:

| Option | Default | Effect |
|---|---|---|
| `display.globalNavigation` | true | Left bar with logo, Flowchart, Workflow, theme, settings, help |
| `display.sidebar`, `display.miniMap` | true | Node list and toolbar; small map. Without the sidebar, `miniMap` is ignored |
| `display.metadataPanel` | true | Side panel on a click |
| `display.expandPipelinesBtn`, `exportBtn`, `labelBtn`, `layerBtn`, `orientationBtn` | true | Toolbar buttons: expand or collapse all, PNG and SVG download, labels, layers, orientation |
| `display.zoomToolbar` | true | Zoom buttons. The prop type list in the source spells it `zoomToolBar`; the name that works is `zoomToolbar` |
| `display.filterBtn` | false | A filter button in place of the sidebar switch, for a host that draws its own pipeline list |
| `expandAllPipelines` | false | Open all modular pipelines at the start |
| `behaviour.reFocus` | true | Move the view to a clicked node |
| `nodeType.disabled` | `{parameters: true, task: false, data: false}` | Hide node types |
| `tag.enabled` | none | `{<tag>: true}` filters by tag |
| `theme` | `dark` | `dark` or `light` |

At the start, `options` is merged over the whole internal state, and release 9.2.0 describes this as intended (#1969).
So other state keys work too, although no page lists them: `orientation: 'horizontal'`, `textLabels: false`,
`isPrettyName: true`, `showDatasetPreviews: false`, `layer: {visible: false}`, `flags: {sizewarning: false}`
(`src/store/initial-state.js:getInitialState`). **[inferred]** They may change without notice.

The merge order is: defaults, then the browser's saved settings, then the address, then `options`. `options` wins at the
start. After that the user's clicks are saved, and changed `options` are merged in again only when their content
changes.

### 7.5 Run status in the component

- Pass `runData` and give the user a way to the Workflow view: keep `display.globalNavigation` on, or put the component
  on a page whose path ends in `/workflow`.
- `README.npm.md` says that the Workflow view opens by itself. The source at the same tag does not do this: the view
  depends on the page path (`src/components/wrapper/wrapper.jsx`), and nothing changes the path when `runData` is given.
  Check it in a browser before you promise it to a user. **[inferred]**
- The view shows only when `nodes` or `datasets` is not empty and `pipeline.run_id` is set and is not `default-run-id`
  (`src/selectors/run-status.js`). Otherwise it says "Kedro run not found".
- The Workflow view always shows the `__default__` pipeline. A new object in `runData` updates the view, so a host can
  feed status during a run, for example from its own API.
- Times without a zone are read as UTC (`src/store/normalize-run-data.js`).

### 7.6 Behaviour to plan for

| Behaviour | Source | What to do |
|---|---|---|
| **It rewrites the page's address when it starts**: adds `?types=...&pid=...&expandAllPipelines=...`, removes the `#fragment`, and adds history entries, even with `globalNavigation: false` | Issue 2841, open; a fix is proposed in pull request 2844 | Put it in an iframe when the host uses fragments or its own router |
| A host page whose path contains `/workflow` changes what is shown, because the path is cut there | `src/utils/index.js:sanitizedPathname` | Avoid that word in the host's path |
| With `data` as an object, a click on a node **fetches nothing**. The side panel shows only what is in `data` | `src/actions/nodes.js:loadNodeData` | See below this table |
| Settings are kept in the browser under the key `KedroViz`, shared by every copy on the same origin | `src/config.js`, `src/store/store.js` | Set what matters through `options` |
| On `localhost`, private addresses and some upstream hosts, the "Publish and share" button appears and `./api/metadata` is requested. On other hosts, `api/deploy-viz-metadata` is requested | `wrapper.jsx`, `flowchart-wrapper.jsx`, `utils/index.js:isRunningLocally` | Expect a harmless 404. `globalNavigation: false` removes the first |
| The name of a node with a namespace is shown without it | `src/store/normalize-data.js:addNode` | Use the full name from your own data in the callback |

**Node details without a server.** These fields, when present on a node in `data`, are shown in the side panel
(`normalize-data.js:addNode`): `code`, `parameters`, `filepath`, `dataset_type`, `original_type`, `transcoded_types`,
and `runCommand` (written in this form, not `run_command`). `inputs`, `outputs`, `preview` and `stats` are **not** taken
from `data`; they arrive only through the API.

For full details, serve the export folder's `api/` next to the page and pass `data="json"`. The component then calls
`./api/main`, `./api/nodes/<id>` and the rest by itself, relative to the page's address.

**Callback actions** (`src/store/middleware.js`): `TOGGLE_NODE_CLICKED` when a node is clicked (not when it is
deselected) and `NODE_CONTEXT_MENU` when it is right-clicked, both with the node as drawn in `payload` (`id`, `name`,
`fullName`, `type`, ...); `SHOW_PIPELINE_FILTER`, without a payload, when the filter button is used.

### 7.7 Iframe on a static build

```html
<iframe src="/graphs/sales/index.html" title="Sales pipeline"
        style="width:100%;height:80vh;border:0"></iframe>
```

- The build uses relative addresses, so it works in a subfolder. This repository mounts one at `/dashboard/kedro-viz/`
  and frames it under the site's own header (`docs-site/src/pages/herald/pipelines/[page].html.ts`).
- If you add a `sandbox` attribute, it needs both `allow-scripts` and `allow-same-origin`: without the second, the page
  has no usable origin, so its own `./api/` requests and its saved settings fail. **[inferred]**
- To open at a given state, add the parameters of section 10.4 to `src`. There is no message channel between the page
  and its frame: for callbacks use the React component. In a subfolder, the Workflow view has no data (section 11.2).

### 7.8 What the page loads, for a content policy

From `index.html`, the front-end source and a search of the bundle:

| Resource | When | Policy part |
|---|---|---|
| `./assets/*.js`, `./assets/*.css` | Always | `script-src 'self'`, `style-src 'self'` |
| Styles set by scripts (the component library, Mermaid, Plotly) | Always | `style-src 'unsafe-inline'` **[inferred]** |
| A web worker made from a Blob, or from a `data:` address if that fails | Always: the layout runs in it | `worker-src blob: data:` |
| `fonts.googleapis.com`, `fonts.gstatic.com` | Static build and server. **Not** the npm component | `style-src`, `font-src` |
| `./api/...` | Static build and server | `connect-src 'self'` |
| Images from previews, as `data:` | When previews are shown | `img-src data:` |
| Analytics (`cdn.heapanalytics.com`); map tiles from third parties | Only when telemetry is allowed (section 11.3); only for Plotly maps | Refuse both |

No upstream page gives a policy, and none was tested here. Start from this table and look at the browser's console. If
the font is blocked, the page falls back to a system font: the style sheet names `Inter, sans-serif`.

## 8. Static build and deploy

### 8.1 Output tree

From a build of a toy project with two pipelines. **[run]**

```text
build/
  index.html  404.html  favicon.ico  .vite/manifest.json
  autoreload.html  telemetry.html          templates, copied but not used by the site
  assets/                                  61 files
  api/main  api/run-status  api/version  api/deploy-viz-metadata
  api/nodes/<id> ...
  api/pipelines/__default__ ...
```

Size: 80 files, 9.5 MB, of which the project's own data was about 12 KB. The largest file is the main script, 6.6 MB
before compression, so serve it compressed. `api/deploy-viz-metadata` holds the build time (UTC, day first) and the
version: `{"timestamp": "24.12.2026 14:50:43", "version": "12.6.0"}`. `404.html` is the same file as `index.html`: on a
host that serves it for unknown paths, as GitHub Pages does, a direct link to `/workflow` works. **[inferred]**

### 8.2 What is in a build

In a build:
- Every registered pipeline, with all nodes and edges, and the **source code** of each node function.
- **Parameter values**, and the **absolute file paths** of datasets.
- From `.viz/`, when present: dataset statistics, and the last run's status **with error text and tracebacks**.
- Node previews (`preview_fn`), always. Dataset previews only with `--include-previews`.

Not in it: data (without previews), credentials (no code path writes them), other modules, run history, and catalog
options other than type, path and layer. A path that itself contains a secret, such as a web address with a password,
would be written. Check for it.

### 8.3 Reproducible builds

Two builds of the same project differ for three reasons, and this repository removes all three before it compares or
publishes a build. Set order: `PYTHONHASHSEED=0` (`pixi.toml`, task `viz-build`). Timestamp: replace the value in
`api/deploy-viz-metadata`. The machine's folder in file paths: replace it with a placeholder in every file, and fail if
it was not found (both in `src/shared/packages/pyforge-atlas/tools/normalize_viz_build.py`).

### 8.4 Before you publish: remove what should not leave

```python
import json, sys
from pathlib import Path

build = Path(sys.argv[1])
for f in (build / "api" / "nodes").iterdir():
    d = json.loads(f.read_text())
    for key in ("code", "filepath", "parameters", "preview"):
        d.pop(key, None)
    f.write_text(json.dumps(d))
for f in [build / "api" / "main", *(build / "api" / "pipelines").iterdir()]:
    g = json.loads(f.read_text())
    for n in g["nodes"]:
        if "parameters" in n:
            n["parameters"] = {}
    f.write_text(json.dumps(g))
(build / "api" / "run-status").write_text('{"nodes": {}, "datasets": {}, "pipeline": {}}')
```

**[run]** on a toy export: no code, path or parameter value was left. The page itself was not opened afterwards, so look
at the result in a browser. Also search the folder for the project's folder name, user names and host names.

### 8.5 Deploy targets

`kedro_viz/integrations/deployment/` and upstream's three `publish_and_share_kedro_viz_on_*.md` pages.

| | AWS | Azure | GCP |
|---|---|---|---|
| Install | `kedro-viz[aws]` | `kedro-viz[azure]` | `kedro-viz[gcp]` |
| Writes to | `s3://<bucket-name>` | the `$web` container of storage account `<bucket-name>` | `gcs://<bucket-name>` |
| Credentials, as variables | `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY` | `AZURE_STORAGE_TENANT_ID`, `AZURE_STORAGE_CLIENT_ID`, `AZURE_STORAGE_CLIENT_SECRET` | `GOOGLE_APPLICATION_CREDENTIALS`, a file path |
| Needs first | Static website hosting on the bucket | Static website, `$web` container | Website hosting and a load balancer |

Files go to the **root** of the bucket, so one bucket holds one site, and old files in it stay. Upstream states that
Kedro-Viz manages neither access nor billing: the bucket's own settings decide who can read. Publishing needs `fsspec`
2023.9.0 or later.

An agent should build locally, check, and hand the upload to a person or to a reviewed pipeline: a deploy makes the
content of section 8.2 available to whoever can read the bucket.

### 8.6 GitHub Pages

Upstream offers an action, `kedro-org/publish-kedro-viz@v3`. Its Marketplace page lists these inputs with their
defaults: `project_path` (`.`), `include_hooks` (`false`), `telemetry_consent` (`false`), `python_manager` (`pip`, or
`uv`), `auto_deploy` (`true`), `deployment_check` (`true`). It needs the permissions `contents: read`, `pages: write`
and `id-token: write`, and the project's dependencies installed in an earlier step. It has no input for previews. Its
source was not read.

This repository does it by hand, which gives more control. `.github/workflows/kedro-viz-publish.yml` writes stub
credentials and runs the task `viz-publish-stage`, which builds with a fixed hash seed, checks for the three files and
normalises the build. The folder is uploaded as a workflow artifact with a `manifest.json` that names the commit and
version. The site's own workflow downloads the newest artifact and mounts it; without one, the site is built without the
graph.

### 8.7 Large projects

- The page asks before it draws when visible nodes plus 1.5 times visible edges exceeds 1,000
  (`src/selectors/layout.js`). `?sizewarning=false` or the settings switch turns the question off.
- The layout runs in a worker, so the page stays usable. Upstream calls its exact solver suited to "a few thousand
  constraints" (`LAYOUT_ENGINE.md`).
- Start-up time is mostly the project's own load: issue 1806 reports about 35 seconds for a reload.

For a large graph: use namespaces so that groups start collapsed, open one pipeline by address (`?pid=<name>`), and do
not set `expandAllPipelines`.

## 9. Notebook and programmatic use

### 9.1 `%run_viz`

A line magic, available after `kedro jupyter notebook` or `%load_ext kedro.ipython`, for example `%run_viz
--pipeline=data_science --autoreload --port=4142`. It starts the same server and shows a link
(`kedro_viz/launchers/jupyter.py`). It accepts the options of `kedro viz run` except `--browser` and `--lite`.

- Values need the `=` sign. With `--port 4142` the number is lost and port 1 is tried. **[run]**
- A value that itself contains `=` is cut there **[run]**, and `--params` is handed on as plain text, not parsed.
  **[inferred]**
- Ten ports are tried, not five. Without autoreload the server ends with the notebook's process.
- On Databricks (variable `DATABRICKS_RUNTIME_VERSION`) it binds to `0.0.0.0` and shows a proxy link.

### 9.2 `NotebookVisualizer`

Draws a `Pipeline` object, or a dictionary of them, without a project and without a server
(`integrations/notebook/visualizer.py`).

```python
from kedro_viz.integrations.notebook import NotebookVisualizer

viz = NotebookVisualizer(my_pipeline, catalog=None,
                         options={"display": {"sidebar": True}, "theme": "light", "height": "500px"})
viz.show()                       # in a notebook
html = viz.generate_html()       # or get the HTML text
```

| Fact | Consequence |
|---|---|
| The script and style come from `cdn.jsdelivr.net/gh/kedro-org/kedro-viz@main/esm/` | It follows upstream's `main` branch, not your version, and needs the internet. Give `js_url` and `css_url` that point to your own copy of `esm/kedro-viz.mjs` and `esm/kedro-viz.css` from the matching tag |
| That script loads Plotly and Mermaid from the same CDN | An offline copy needs those two as well (`vite.esm.config.js`) |
| Almost every `display` option is off by default, and `globalNavigation` is forced off | Turn on what you need. There is no Workflow view |
| With a dictionary, only `__default__` is drawn, or the sum of all pipelines. Without a catalog, every dataset is a `MemoryDataset` with no layer | Pass `catalog` |
| The graph is written into a script tag as plain JSON | Text such as `</script>` in a parameter would break the page. **[inferred]** Do not feed it untrusted names |

### 9.3 Export without a server

The best entry point for an agent. **[run]** on a toy project, with exit code 1 and a traceback when the project had an
import error.

```python
"""Usage: python export_graph.py PROJECT OUT [ENV]"""
import sys
from pathlib import Path

import fsspec
from kedro_viz.api.rest.responses.save_responses import save_api_responses_to_fs
from kedro_viz.server import load_and_populate_data

project, out = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
env = sys.argv[3] if len(sys.argv) > 3 else None
load_and_populate_data(project, env=env)
save_api_responses_to_fs(str(out), fsspec.filesystem("file"), False)
```

- Run it from the project root, so that the run status and relative code paths are right. The third argument of
  `save_api_responses_to_fs` switches dataset previews.
- `load_and_populate_data(path, env=None, include_hooks=False, package_name=None, pipeline_name=None, extra_params=None,
  is_lite=False)` covers every option of the command line, including the ones that `build` lacks. With `is_lite=True`,
  import pandas first (section 3.5).
- For the graph only, in memory: `from kedro_viz.api.rest.responses.pipelines import get_kedro_project_json_data`, then
  `get_kedro_project_json_data("data_science")`. Upstream keeps this function for the VS Code extension.
- For pipelines you already hold: `populate_data(data_access_manager, catalog, pipelines, {})` from `kedro_viz.server`,
  with `data_access_manager` from `kedro_viz.data_access`.
- The data store is **one object per process**. Loading a second project adds to the first. Call
  `data_access_manager.reset_fields()` before, or use a new process, which is safer.
- None of these functions is documented as a public API, and pull request 2782 will change what is behind them. Keep
  them behind one small module of your own, and pin the version.

### 9.4 Serving from your own Python code

`kedro_viz.server.run_server(host, port, project_path=...)` blocks and takes the same arguments as the command line,
plus `package_name` and `is_lite`. It does not check the port or PyPI.

To put it inside another ASGI application, call `load_and_populate_data(project)`, then mount
`kedro_viz.api.apps.create_api_app_from_project(project)` under a prefix. **[run]** Three cautions: `POST /api/deploy`
comes with it, so block that path; the page asks `/api/run-status` at the root of the host, not under the prefix
(section 11.2); and `/api/version` holds the event loop while it waits for PyPI. **[inferred]**

### 9.5 The VS Code extension

"Kedro" on the VS Code Marketplace (`kedro.Kedro`): its command `kedro: Run Kedro Viz` shows the graph inside the
editor. It embeds the React component and takes the JSON from `get_kedro_project_json_data`, so it starts no server.

## 10. Extending and customising

### 10.1 What can be extended

There is no plugin interface of its own. The supported points are: `metadata: kedro-viz:` in the catalog (layer,
preview, preview arguments; sections 4.5 and 4.7); a `preview()` method on your own dataset class (below); `preview_fn`
on a node (4.8); `.viz/styles.json` (10.2); `.viz/stats.json` and `.viz/kedro_pipeline_events.json`, written by the
hooks or by you (4.9, 6.5); the React component's props (7); and `--include-hooks` for hooks that change the catalog
(4.1).

A preview for your own class is one method, `def preview(self, nrows: int = 5) -> TablePreview: return
self.load().head(nrows).to_dict(orient="split")`, with `TablePreview` from `kedro_datasets._typing`. The annotation is
what counts: without it, or with another name, the page shows nothing. For the path to be shown, `_describe()` must
return `filepath` or `path`.

### 10.2 Files in `.viz/`

The folder is at the project root. Put it in `.gitignore`, or track `styles.json` alone. `stats.json` and `styles.json`
are read when the project loads, so restart after a change; a broken one gives a warning and is ignored.
`kedro_pipeline_events.json` is read on each request. Only `styles.json` is always written by hand:
```json
{
  "clean_node": {"fill": "#4ecdc4", "themes": {
    "light": {"fill": "#e8f5e8", "stroke": "#4caf50", "color": "#2e7d32"},
    "dark": {"fill": "#1b5e20", "stroke": "#4caf50", "color": "#c8e6c9"}}},
  "data_science.features": {"stroke": "red", "strokeWidth": "2px"}
}
```

- Properties: `fill`, `stroke`, `color`, `opacity`, `strokeWidth`; also names that contain `background`, `text` or
  `font` (`src/components/draw/draw-nodes.jsx`). Top-level values apply first; the active theme's values replace them.
- **Key for a node**: its own name without namespace, or its function name when it has none. `dp.clean_node` as a key
  has no effect; `clean_node` works, and colours every node of that name in every namespace. **[run]**
- **Key for a dataset**: its full name, namespace included, without `@version`.
- Modular pipeline nodes cannot be styled: the source marks this as still to do (`nodes.py`). There is no other settings
  file.

### 10.3 Flags, settings and layout

One flag, `sizewarning` (on): settings panel, `?sizewarning=false`, or `options.flags`. Three settings, in the panel
only: pretty names (off), feature hints (on), dataset previews (on; it only hides them). All are saved in the browser,
not in the project. There is one layout engine, drawn vertically (default) or horizontally: a button, or the state key
`orientation`. Positions cannot be fixed or exported. An image can only be exported by hand, with the PNG and SVG button
(a PNG is at most 5,000 pixels wide).

### 10.4 Address parameters

`src/config.js:params`. They work on a server and on a static build.

| Parameter | Meaning | Example |
|---|---|---|
| `pid` | Registered pipeline. For an unknown name the default graph is loaded, and the source has an error text that names `pid` | `?pid=data_science` |
| `sid` | Selected node by id. Needs `pid` | `?pid=__default__&sid=aed46479` |
| `sn` | Selected node by the name in the graph. Needs `pid` | `?pid=__default__&sn=companies` |
| `fid` | Focus on a modular pipeline. Needs `pid` | `?pid=__default__&fid=data_science` |
| `types` | Visible types: `nodes`, `datasets`, `parameters` | `?types=nodes,datasets` |
| `tags` | Visible tags | `?tags=dp` |
| `expandAllPipelines` | `true` or `false` | `?expandAllPipelines=true` |
| `data` | `demo`, `spaceflights`, `selectors` or `random`: sample data in the page itself | `?data=demo` |

A dataset's `sid` is stable, so an agent can write a direct link to a dataset in a review comment. Prefer `sn` for
tasks, whose ids change with their inputs. Sharing filters this way is documented in `docs/share_kedro_viz.md`.

## 11. Security and operations

### 11.1 Access

- **The server has no login, no user, no role and no token** (`api/`, `server.py`). Upstream states the rule for hosted
  copies: access is the host's job (`docs/publish_and_share_kedro_viz_on_aws.md`, "Permissions and access control").
- Anyone who reaches the port can read source code, parameters, file paths, previews of data, and the last error with
  its traceback.
- `POST /api/deploy` lets anyone who reaches the port upload the site, previews included if they ask, to a bucket that
  they name, with the server's own cloud credentials. Do not run a reachable server with credentials in its environment.
  **[inferred from the route]**
- Keep the default binding, `127.0.0.1`. For shared use, prefer a static build behind the host's own login. Loading a
  project runs its code: never point Kedro-Viz, `--lite` included, at a project you would not run.

### 11.2 Behind a proxy, under a path prefix, and CORS

| Part | Address used by the page | Under a prefix |
|---|---|---|
| Scripts, styles | `./assets/...` | Works, if the page's address ends in `/` |
| Graph, nodes, version, metadata, deploy | `./api/...` | Works, same condition |
| Build time label | path of the page + `api/deploy-viz-metadata` | Works |
| **Run status** | `/api/run-status`, from the root of the host | **Fails**: the Workflow view says "Kedro run not found" |
| **Autoreload** | `/api/reload`, from the root of the host | **Fails** |

Seen in `src/actions/run-status.js`, in the bundle, and in `html/autoreload.html`. It applies to GitHub project pages
and to every build in a subfolder. Ways round it:
- Serve the site at the root of its own host name, or use the React component and give it `runData`.
- Add a rule in the proxy that sends `/api/run-status` to the right folder. With several graphs on one host, only one
  can win.

Add a redirect from `/viz` to `/viz/`. Kedro-Viz has no option for a base path. It also sets no CORS headers, so a page
on another origin cannot read the API from the browser: serve both from one origin, or add headers in the proxy.

### 11.3 Usage reporting

`kedro-telemetry` is a hard requirement of Kedro-Viz. Three things follow (`kedro_telemetry/plugin.py` 0.9.0,
`kedro_viz/integrations/kedro/telemetry.py`):

| What | When |
|---|---|
| The command line reports each `kedro` command, `kedro viz` included | Unless refused |
| The page, on a server **and in a static build**, gets a script that loads Heap from `cdn.heapanalytics.com` and names the visitor with **the builder's** identity | Unless refused at build time |
| The first `kedro` command may add a `[tool.kedro_telemetry]` section with a project id to `pyproject.toml` | Unless refused |

It is on unless you refuse: "nothing set" counts as yes. **[run]** To refuse, set `DO_NOT_TRACK` or
`KEDRO_DISABLE_TELEMETRY` to any non-empty value, or put a file `.telemetry` with the line `consent: false` in the
project root, as this repository does in `src/shared/packages/pyforge-atlas/`.

Even then, a build or a page view creates a `telemetry.toml` with a random identity in the user's configuration folder,
if there is none. **[run]** It is not sent.

Check a build before you publish it: `grep -c heapanalytics build/index.html` must print 0. The unused template
`build/telemetry.html` always contains the address. The npm component contains no reporting of its own: it calls
`window.heap` only if the host page has defined it (`src/tracking/index.js`).

### 11.4 In a container, and without a network

In a container: `DO_NOT_TRACK=1 kedro viz run --host 0.0.0.0 --port 4141 --no-browser`. For a static build, use any web
server and copy `build/` in: no Python is needed at run time.

Without a network, the server, `%run_viz`, `build` and the page itself work, because all scripts are in the package. The
PyPI check delays the start and each page load, by about 30 seconds at worst per attempt, and the page then announces an
update to version "None". The web font falls back to a system font. `NotebookVisualizer` does not draw unless you give
it local addresses.

Health check: `GET /api/main` answering 200 is the test that the command itself uses, but it returns the whole graph, so
do not call it every second. `GET /favicon.ico` is a cheap test of the project app. Avoid `/api/version`: it calls PyPI.

## 12. Failure catalogue

| Symptom or message | Cause | Fix |
|---|---|---|
| `ERROR: Failed to start Kedro-Viz : Could not find the project configuration file 'pyproject.toml' at ...` | Not inside a Kedro project, or `[tool.kedro]` is missing. Exit code is 0 | Go to the project root |
| A traceback, then `kedro viz run` hangs | The server process died; the command polls for 10 minutes | Stop it. Read the traceback. Use the export script in automation |
| `ERROR: Failed to build/deploy Kedro-Viz : ...` and exit code 0 | Any error in a build | Test for the output files |
| `TIMEOUT ERROR: Failed to build/deploy Kedro-Viz as the process took more than 300 seconds` | Slow load, slow previews or a slow upload | Leave previews out; use the export script, which has no limit |
| `Unable to find credentials '<key>'` | The catalog names a key that `credentials.yml` lacks. Common in CI (issue 2303) | A stub `conf/local/credentials.yml` with `<key>: {}` |
| `An exception occurred when parsing config for dataset '<name>'` | A catalog entry cannot be created, and **no pipeline uses it** | Install its library, or remove the entry |
| A dataset shows as `MemoryDataset` though the catalog has it | The entry is used but cannot be created; the error was swallowed | Create it by hand in Python to see the error: `catalog.get("<name>")` |
| Layers are missing | Top-level `layer:`; or a broken entry; or `Layers visualisation is disabled as circular dependency detected` | Use `metadata: kedro-viz: layer:`; fix the entry; fix the layer order |
| `Transcoded datasets should have the same layer`; `string indices must be integers` | `x@a` and `x@b` have different layers; `kedro-viz:` holds text | Give both the same layer; write `kedro-viz: {layer: raw}` |
| `Kedro-Viz 12.0.0+ is incompatible with Kedro versions below 1.0.0` | Old Kedro | Move Kedro to 1.x, or Kedro-Viz to 11.1.0 |
| `ModuleNotFoundError: ... sqlite_store` | `settings.py` still names the removed session store | Delete those lines (section 2.5) |
| `Port 4141 is already in use`; `Cannot allocate an open TCP port` | An older server still runs; `--port` is above 49151 | Use the printed address, or stop the old one; pick a lower port |
| `The provided filepath '<x>' does not exist.` | Wrong `--load-file` | Give a folder made by `--save-file`, as a relative path |
| `File '<x>' is a directory.` | `--save-file` names an existing folder | Remove it first |
| `Workflow tracking is disabled during partial pipeline runs` | `kedro run` had a filter | Run without filters |
| `Workflow tracking is disabled for non-sequential runners` | Parallel, thread or a runner class of your own | Run with `SequentialRunner` |
| "Kedro run not found" in the Workflow view | No events file; or the server was started in a subfolder; or the site is under a path prefix; or the run data has neither nodes nor datasets | Sections 6.4 and 11.2 |
| Workflow view shows most nodes as skipped; or run times far too long | The last run used `--pipeline` or `--namespaces`; several runs in one Python process | Sections 6.3 and 6.5 |
| `'<x>' could not be previewed` | The preview method raised, or the file is missing | Run the pipeline first; check `preview_args` |
| `Cannot find parameter '<x>' in the catalog.` | A node asks for a parameter that no file defines | Define it. The graph still loads |
| Blank page from `file://`; old nodes in a new build | The page needs HTTP; `build/` was not removed | `python -m http.server` in `build/`; remove it before each build |
| Every request answers 500 after setting `ADD_SECURITY_HEADERS` | Section 5.7 | Unset it |
| `numpy: cannot load module more than once per process`; or pandas datasets drawn as `MemoryDataset` with `--lite` | Section 3.5 | Leave `--lite` out; or, from Python, import pandas first |
| The page says that Kedro-Viz "None" is available | PyPI cannot be reached (section 5.5) | Ignore |
| `ORJSONResponse is deprecated` at every start | A warning from newer FastAPI **[run]** | Ignore |
| Styles do nothing | The key has a namespace; or the server was not restarted | Section 10.2 |
| `Unable to load data from ./api/main` in the browser's console | The component got `data="json"` and there is no API beside the page | Give an object, or serve `api/` |
| The host page loses its `#fragment`, or the back button needs extra clicks | Issue 2841 | Use an iframe |
| Hook warnings about `datasets` in parallel runs, or in every task when each node runs as its own job | The hooks are not made for several processes (issue 1801; `kedro_skills/skills/kedro-deploy-databricks/SKILL.md`) | `DISABLE_HOOKS_FOR_PLUGINS = ("kedro-viz",)` |

## 13. Autonomous-SDLC playbook

### 13.1 What Kedro-Viz can and cannot prove

| Question | Can the export answer it? |
|---|---|
| Does the project load: imports, registry, configuration? | Yes. A failure is an exception |
| Is each catalog entry that no pipeline uses creatable? | Yes. A failure is an exception |
| Is each entry that a pipeline uses creatable? | Only if you check `dataset_type` (section 4.3) |
| Are nodes, edges, free inputs and final outputs what the design says? | Yes |
| Do the data types passed between nodes match? Does the data exist? | No |
| Did the last run pass? | Partly: only for recorded runs (section 6.3), and only if `run_id` is not `default-run-id` |

It is a fast, read-only check between "the code compiles" and "the pipeline runs". It does not replace tests or a run.
Kedro also has its own read-only snapshot, `kedro.inspection.get_project_snapshot`, which Kedro-Viz 12.6.0 does not use.
Prefer it for facts about the project alone; see the Kedro file beside this one. Prefer the Kedro-Viz export when a
person will look at the same graph, when you need the modular pipeline tree, or when you feed the React component.

### 13.2 The loop

1. **Before a change**: export the graph (section 9.3) to a folder outside the working tree. This is the baseline.
2. **Make the change.**
3. **Export again.** Non-zero exit: read the traceback, fix, repeat. Do not start a run.
4. **Assert** the project's rules (section 13.3).
5. **Compare** with the baseline (section 13.4). Every line of the difference must be explained by the task.
6. **Run** the pipeline or its tests, as the project says. When the graph changed, **publish** it for the reviewer
   (section 13.5).

Keep each export in its own process, at the project root, with `DO_NOT_TRACK=1`.

### 13.3 Assertions

**[run]** on a toy project. It fails when a pipeline reads something that no catalog entry provides.

```python
"""Usage: python check_graph.py OUT; exit 1 with one line per finding."""
import json, sys
from pathlib import Path

g = json.loads((Path(sys.argv[1]) / "api" / "main").read_text())
nodes = {n["id"]: n for n in g["nodes"] if n["type"] != "modularPipeline"}
edges = {(e["source"], e["target"]) for e in g["edges"]
         if e["source"] in nodes and e["target"] in nodes}
produced, consumed = {t for _, t in edges}, {s for s, _ in edges}
data = [n for n in nodes.values() if n["type"] == "data"]
free_inputs = {n["name"] for n in data if n["id"] not in produced}
outputs = {n["name"] for n in data if n["id"] not in consumed}
memory = {n["name"] for n in data if n["dataset_type"] == "io.memory_dataset.MemoryDataset"}
bad = [f"free input has no usable catalog entry: {n}" for n in sorted(free_inputs & memory)]
print(json.dumps({"free_inputs": sorted(free_inputs), "outputs": sorted(outputs),
                  "in_memory": sorted(memory), "layers": g["layers"]}, indent=1))
print("\n".join(bad), file=sys.stderr)
sys.exit(1 if bad else 0)
```

More rules worth adding, each from the fields of section 5.3:
- Free inputs are exactly the agreed list: `free_inputs == EXPECTED`. Final outputs are saved: `not (outputs & memory)`.
- Used entries were really created: no name from the catalog file is in `memory`.
- Every catalogued dataset has a layer, and no edge goes back to an earlier layer in `g["layers"]`.
- Each task is named (no `full_name` ends in `__` and 8 hex digits) and sits in a namespace (`modular_pipelines` is not
  empty).
- Every registered pipeline loads: one file in `api/pipelines/` for each expected name.

A type of `io.memory_dataset.MemoryDataset` has three possible reasons: no catalog entry, an entry of that type, or an
entry that could not be created. Look in the catalog to tell them apart. Datasets from factory patterns are not listed
by name in the catalog file.

### 13.4 Comparing two exports

**[run]** on a toy project. Two exports with different hash seeds gave different files but no difference here.

```python
"""Usage: python diff_graph.py OLD NEW; exit 1 when the graphs differ."""
import json, sys
from pathlib import Path

def view(root):
    g = json.loads((Path(root) / "api" / "main").read_text())
    names = {n["id"]: n.get("full_name") or n["name"] for n in g["nodes"]}
    nodes = {(n["type"], names[n["id"]], n.get("dataset_type"), n.get("layer")) for n in g["nodes"]}
    return nodes, {(names[e["source"]], names[e["target"]]) for e in g["edges"]}

found = []
for label, a, b in zip(("node", "edge"), view(sys.argv[1]), view(sys.argv[2])):
    found += [f"- {label} {x}" for x in sorted(a - b, key=str)]
    found += [f"+ {label} {x}" for x in sorted(b - a, key=str)]
print("\n".join(found))
sys.exit(1 if found else 0)
```

Reading the difference:

| You see | It means |
|---|---|
| A dataset changes from a real type to `MemoryDataset` | Its catalog entry is gone, or does not work. Stop and look |
| A new free input | A producer is gone or has a new name, or a name has a typing error. The most common break |
| A new final output | A consumer is gone or has a new name |
| Many tasks removed and added with the same function | A rename or a new namespace. Confirm that it was asked for |
| No difference, but the task was to change the graph | The new pipeline is not registered, or another environment is loaded |

Code and parameter changes do not appear here: compare `code` and `parameters` in `api/nodes/` when you need them. For
pipelines other than `__default__`, compare the files in `api/pipelines/` in the same way.

### 13.5 Giving the graph to a reviewer

- Inside one organisation: build in CI, attach the folder as a workflow artifact, and post the text difference of
  section 13.4 in the review.
- Where a site exists behind a login: mount the build in a subfolder, one per branch, and link with `?pid=` and `sn=`.
- On a public host: only after a person agreed. Clean the build first (section 8.4), with telemetry refused.
- With no host: post the text difference. It answers most review questions without a picture.

Tell the reviewer the commit, the environment (`KEDRO_ENV`), the Kedro-Viz version, and whether previews are inside.
This repository writes them to a `manifest.json` beside the build.

### 13.6 When to stop and ask a person

- The next step is `kedro viz deploy`, or publishing a build outside the organisation: it hands out source code,
  parameters and paths.
- Someone asks for previews in a shared build: it copies real data rows.
- A load needs real credentials, or connects to a live system when a dataset is created: the check is not
  read-only.
- The graph difference holds a change that the task does not explain, or changes the free inputs of a pipeline that
  other teams feed.
- A server must be reachable by others (it has no login), or the project comes from an unknown source (loading it runs
  its code).

An agent need not ask before: exporting to a scratch folder, comparing, building locally without previews, or starting a
server on `127.0.0.1` for its own use, provided it stops the server again.

### 13.7 Proposal: a Kedro-Viz inspection skill

**This is a proposal of this file, not something upstream ships.** Lead 7 of section 16 shows that Kedro-Viz has no
agent skill. Such a skill would hold:

| Part | Content |
|---|---|
| Trigger | Before and after a change to a pipeline, registry or catalog; when asked what a pipeline reads, writes or depends on; when a reviewer needs the graph |
| Refuse when | The project is untrusted; the request is to deploy or publish; the package is below 12.0.0 or Kedro below 1.0.0 |
| Export | First the versions of `kedro`, `kedro-viz` and `kedro-datasets` from package metadata. Then the script of section 9.3, in its own process, at the project root, `DO_NOT_TRACK=1`, `PYTHONHASHSEED=0`, previews off, output outside the working tree |
| Reads | `api/main`, `api/pipelines/<name>`, `api/nodes/<id>` for tasks and datasets only, and `api/run-status` with the `default-run-id` test |
| Asserts | Section 13.3: free inputs, final outputs, memory datasets, layers, names, expected pipelines. The project's own list of expected free inputs and outputs is a small tracked file |
| Compares, reports | Section 13.4 against the baseline, with the reading table. Counts, the difference, each failed rule with the node's `full_name` and `run_command`, and what was not checked |
| Never | Start a server by default; pass `--include-previews`; trust the exit code of `kedro viz build`; print `code` or `parameters` into a public place |
| Ends with | Exit code 0 or 1, and the two scripts as files in the skill, so that CI runs the same check |

The `kedro-skills` package covers the neighbouring ground: `kedro-explain-project` explains a project from Kedro's
snapshot, and only offers the `kedro viz run` command to the user.

## 14. Gaps

Not verified here:
- Nothing was looked at in a browser: no page, component, Workflow view, iframe or content policy.
- No server was started. `kedro viz run` was executed only in cases that end before the server starts, and `kedro viz
  deploy` only with wrong arguments. The routes were called in process (section 5.2).
- No pipeline was executed, so `size`, `duration` and `stats.json` values of a real run are readings of the source.
- Deploy to any cloud; whether the Plotly part of the bundle needs `unsafe-eval` in a content policy; whether React 19
  works.
- How branch-based GitHub Pages treats names that begin with an underscore or a dot, such as `api/pipelines/__default__`
  and `.vite`. Use the workflow-based publishing, or test it.
- The source of the GitHub action and of the VS Code extension; behaviour on Windows and Databricks.

Not stated by any source that was read: a supported way to serve under a base path, to turn off the PyPI check, or to
leave node code out; a stability promise for the JSON shape or the Python functions; a size limit for previews or
graphs; a date for the next release.

## 15. How to refresh this snapshot

1. Compare `kedro_viz.__version__`, and the versions named at the top of section 0, with the newest that conda-forge
   offers.
2. If neither moved, change nothing but a statement about this repository that the repository has outdated: correct
   that in place. If a release appeared, read `RELEASE.md` from 12.6.0 up to it, and rewrite
   the sections it changes for the new version. The page describes one version; do not add an addendum beside the body.
3. Read the difference of these files between the two tags. They hold most of the facts here:
   `package/kedro_viz/launchers/` (section 3); `integrations/kedro/data_loader.py` and `data_access/managers.py` (4);
   `api/apps.py`, `api/rest/router.py` and `api/rest/responses/` (5, 9.3); `integrations/kedro/hooks_utils.py` and
   `run_hooks.py` (6); `src/components/app/app.jsx`, `src/store/initial-state.js`, `src/config.js` and
   `src/actions/run-status.js` (7, 10, 11.2); `package.json` and `package/requirements.txt` (2.2, 7.2).
4. Repeat the **[run]** checks, also when only Kedro moved: the scripts of sections 8.4, 9.3, 13.3 and 13.4 on a small
   project; `is_default_run` with `pipeline_names` and `namespaces`; the broken entries of section 4.3; `--lite` on a
   project with a pandas dataset; the style key of section 10.2.
5. When upstream releases the documentation for agents (section 2.3), the Markdown pages under `stable` replace the
   `latest` ones named in section 16. Check first whether upstream corrected the points of section 0.3.

## 16. Leads checked, each against the package's source and upstream's tag

| # | Claim | Verdict | What settles it |
|---|---|---|---|
| 1a | There is a "Kedro-Viz for LLMs" page, an `llms.txt` and an `llms-full.txt` | **Partly.** They exist for the unreleased version only. Under `latest`: `https://docs.kedro.org/projects/kedro-viz/en/latest/llms.txt`, `.../latest/llms-full.txt`, `.../latest/kedro_viz_for_llms.md`. Under `stable`, which documents the newest release, all three answer 404 on 2026-12-24, although `llms.txt` itself links to `stable` addresses | Status codes fetched on 2026-12-24; pull request 2838, merged after 12.6.0 |
| 1b | Each page has a Markdown copy at its address with `.md` in place of the last slash, or through an `Accept: text/markdown` header | **Partly.** The `.md` address works under `latest` and is 404 under `stable`. The header works for **both**: send `Accept: text/markdown, text/html;q=0.9` | Same |
| 1c | These pages can be used as they are | **Partly.** The page for agents describes `main`: it asks for Python 3.11 and shows the early-exit message that 12.6.0 does not have. It also repeats three points that the 12.6.0 source contradicts (styles keys, `--pipeline` runs, `UnavailableDataset`) | Sections 0.3 and 2.3 |
| 2 | `kedro viz run` has `--host`, `--port`, `--autoreload`, `--pipeline`, `--env`, `--lite`; `build` has `--include-hooks` and `--include-previews`; `deploy` serves AWS, Azure and GCP | **Confirmed.** `run` also has `--browser/--no-browser`, `--load-file`, `--save-file`, `--include-hooks`, `--params`. `build` has no other option. `deploy` needs `--platform`, `--endpoint`, `--bucket-name` | `kedro_viz/launchers/cli/{run,build,deploy}.py` |
| 3 | A GitHub action `publish-kedro-viz`; sharing filters by address; static hosting anywhere | **Confirmed.** The action is `kedro-org/publish-kedro-viz`, `v3`. The address parameters are in section 10.4. One gap: run status does not work in a subfolder (section 11.2) | `docs/share_kedro_viz.md`; Marketplace page; `src/config.js` |
| 4 | Workflow view, custom node styling, Plotly previews | **Confirmed.** Since 12.0.0 (2025-07-23), 12.2.0 (2025-11-17) and 3.12.0 (2021-06-07); all Plotly chart types since 4.6.0 | `RELEASE.md` |
| 5 | A VS Code extension exists | **Confirmed.** Section 9.5 | `docs/kedro-viz_visualisation.md` |
| 6 | `@quantumblack/kedro-viz` has no server-side rendering for Next.js | **Confirmed.** It can be used with Next.js when loaded in the browser only | `README.npm.md` |
| 7 | Kedro-Viz ships no agent skill | **Confirmed.** No `SKILL.md` or `AGENTS.md` in the repository on `main` or in the wheel. The separate `kedro-skills` 0.3.0 has two skills that touch on Kedro-Viz, `kedro-explain-project` and `kedro-build-demo`; neither inspects the exported graph | File list of `main`; `<env>/site-packages/kedro_skills/skills/` |
| 8 | Wrap `kedro viz build --include-previews` and `kedro viz run --lite` in a check skill | **Wrong as a default.** The first puts data rows into the output and exits 0 on failure. The second starts a server, still runs the project's code, and loses pandas datasets. The export script is the better base | Sections 3.5, 3.6, 4.3, 4.7, 13.7 |
| 9 | Kedro-Viz produces a graph difference | **Wrong**, if meant as a feature. There is no such command. Section 13.4 has a script | `launchers/cli/main.py` |

No lead was wrong about a name or an option. Leads 8 and 9 are wrong; 1a misleads, because the addresses that the index
itself prints do not work yet.
