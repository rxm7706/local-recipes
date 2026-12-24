# Vizro knowledge base (`vizro` 1.0.1, `vizro-mcp` 0.1.5)

Captured 2026-12-24 from the packages and upstream's primary sources (section 0.3 lists each), on the operator's request for a
knowledge base that lets an AI coding agent build, test, embed and operate Vizro dashboards with little human help, above all
dashboards fed by Kedro pipelines.

This page describes one version: `vizro` 1.0.1, the newest release and the newest on conda-forge on that day, with `vizro-mcp`
0.1.5 and `kedro` 1.9.0. This repository's `pyforge-atlas` environment holds `vizro` 1.0.1 in the lock, with `pandas`
3.0.6 where this page's checks ran on 2.3.3 (section 15). It moved there from 0.1.60 on 2026-12-24; section 2 says what a
move from 0.1.x takes and what this one took.

Agents: read section 1 first. For an error message go to section 13. For a task from start to finish go to section 14.

This is a dated snapshot of one version. When a newer one reaches conda-forge the page is rewritten for it (section 16).

Scope: Vizro, its Kedro integration and its agent tooling. The siblings beside this file cover the rest: the Kedro framework
(`kedro-knowledge-base.md`), Kedro's ecosystem and agent tooling (`kedro-ecosystem-knowledge-base.md`), and Kedro-Viz
(`kedro-viz-knowledge-base.md`).

## 0. Versions, status, sources and marks

### 0.1 Versions
| Package | Version | Requires |
|---|---|---|
| `vizro` | 1.0.1 (2026-11-24) | Python 3.11 to 3.15; `dash>=4,<5`; `flask-caching>=2,<2.5`; `dash-mantine-components>=2.0.0,<3`; `dash-ag-grid>=34.3.0,!=35.2.0`; `pydantic>=2.7.0`; `plotly>=5.24.0`; `pandas>=2`; extra `kedro`: `kedro>=0.19.9`, `kedro-datasets` |
| `vizro-mcp` | 0.1.5 (2026-10-21) | Python 3.11; `vizro>=1.0.0`; `mcp[cli]>=2.0.0` |
| `vizro-dash-components` | 0.3.1 (2026-10-20) | installed with `vizro`; adds only the `Cascader` and `Markdown` components |
| `vizro-e2e-flow` | 0.1.9 (2026-12-04) | agent skills, not a Python library (section 14.2) |
| `vizro-ai` | 0.4.2 (2026-08-10), final | deprecated (section 9) |

Checked together, on Python 3.14.11: Dash 4.5.2, Plotly 7.3.0, pydantic 2.14.4, Flask 3.1.3, Flask-Caching 2.4.1, dash-ag-grid
35.3.0, dash-bootstrap-components 2.0.4, dash-mantine-components 2.8.1, pandas 2.3.3, kedro 1.9.0, kedro-datasets 9.6.0, mcp
2.4.1.

Vizro does not pull in `gunicorn`, `openpyxl` or `xlsxwriter` (Excel export), `kaleido` (chart images), `playwright` or
`selenium`. Add what you need.

### 0.2 Upstream's development status
| Package | Status, from upstream |
|---|---|
| `vizro` | Semantic versioning; 1.0.0 is the first stable major. On 2026-10-22 a maintainer closing issue 1157 wrote that the team is "reducing active development on the public repo and consolidating into internal tracking". A search for that wording finds 15 issues closed that day. After 1.0.1 the repository shows only continuous-integration work, dependency bumps and one `vizro-e2e-flow` release up to 2026-12-18. The repository is not archived, and `README.md` carries no such notice. `SECURITY.md` supports "the latest version" only |
| `vizro-ai` | Deprecated; `vizro-ai/DEPRECATION.md` names `vizro-e2e-flow` and `vizro-mcp` as replacements |
| `vizro-experimental` | A separate incubation package (chat components); "APIs may change or be removed between releases" |

What this means for planning: treat Vizro as stable and slow. Expect to own gaps (sign-in, embedding, report export) rather than
to wait for them. Upstream does not count visual changes as breaking (`docs/explanation/faq`), so custom CSS can break in any
release.

### 0.3 What was read
Short names used in citations:
- `vizro/<path>:<symbol>` = `<env>/site-packages/vizro/…`, and `vizro_mcp/<path>` the same for the MCP server. Every Python file
  of both was compared with upstream's tags `1.0.1` and `vizro-mcp-0.1.5` and is identical.
- `docs/<page>` = `vizro-core/docs/pages/<page>.md` in the public repository at tag `1.0.1`.
- `e2e/<path>` = `vizro-e2e-flow/<path>` at tag `vizro-e2e-flow-0.1.9`.
- `atlas/` = `src/shared/packages/pyforge-atlas/` in this repository.

| Source | Extent |
|---|---|
| `vizro`: `_vizro.py`, `managers/`, `integrations/kedro/`, `models/`, `actions/`, `figures/`, `tables/`, `charts/`, `plotly/`, `themes/` (Python) | whole, except the `build` methods of some selectors and the Mantine theme |
| `vizro/static/` | `js/models/page.js` whole; the rest as a file list; CSS not read |
| `vizro_mcp` | whole |
| `docs/`: migration, "Vizro for LLMs", `llms.txt`, data, Kedro, run and deploy, controls, parameters, page actions, notifications, custom actions, the actions tutorial | whole |
| `docs/`: the other component, layout, theme, asset, schema and extension guides, FAQ | prose; example code skipped |
| `docs/`: quickstart, components compendium, cheat sheet, install | not read |
| `e2e/skills/` | `SKILL.md` files and spec templates whole; long reference files in part |
| `vizro-core/examples/kedro-scenario-planner` at `1.0.1` | whole |
| Release notes from 0.1.60 to 1.0.1; the core changelog back to 0.1.1 | whole for the gap; first lines before it |
| Issues 587, 902, 1157, 1211, 1476 | the maintainers' answers |
| Dash 4.5.2, Flask-Caching 2.4.1, kedro 1.9.0 | only the symbols cited |
| `atlas/src/pyforge/atlas/dashboard/`, its tests, and `src/platform/` | in part, as a worked example. That code was written for 0.1.60 and moved to 1.0.1 on 2026-12-24 |

### 0.4 Marks
- **[run]**: also observed on 2026-12-24 with the versions of section 0.1, in process or through Flask's test client. No server
  was started, no browser was opened and no model provider was called. The Python and YAML examples in this file were run the same
  way.
- **unverified**: could not be checked here. **not stated**: the sources are silent.
- A statement with no mark is a reading of the source cited beside it.

## 1. Operating card for agents

### 1.1 Check what you have
```bash
<env>/bin/python -c "import vizro; print(vizro.__version__)"
```

If it prints 0.1.x, stop: the code on this page will not run there. Section 2 has the differences. The names that model memory
most often gets wrong:

| Write | Not |
|---|---|
| `vm.Table(figure=dash_ag_grid(...))` | `vm.AgGrid`, `dash_data_table` |
| `vm.Slider(range=True, ...)` | `vm.RangeSlider` |
| `vm.Grid(grid=...)` | `vm.Layout` |
| `va.set_controls(controls="id", value=...)` | `va.set_control`, `va.filter_interaction` |
| `actions=va.export_data()` | `actions=vm.Action(function=va.export_data())` |
| `vm.Action(function=f("dropdown_id"), outputs="text_id")` | `vm.Action(function=f(), inputs=[...])` |
| `@capture("ag_grid")` | `@capture("table")` |

### 1.2 From a DataFrame
```python
import vizro.models as vm
import vizro.plotly.express as px  # not plotly.express
from vizro import Vizro

df = px.data.iris()
page = vm.Page(
    id="iris",
    title="Iris",
    components=[vm.Graph(id="scatter", figure=px.scatter(df, x="sepal_length", y="petal_width", color="species"))],
    controls=[vm.Filter(id="species", column="species")],
)
app = Vizro().build(vm.Dashboard(title="Demo", pages=[page]))

if __name__ == "__main__":
    app.run(debug=True)
```

It is the shape `docs/user-guides/run-deploy` gives for production, because `app` is a WSGI application.

### 1.3 From a Kedro catalog
Load the catalog with `catalog_from_project`, turn it into loaders with `datasets_from_catalog`, register the ones you need in
`data_manager`, then use the dataset name as the data: `px.bar("orders_by_region", x=…, y=…)`. Only pandas datasets are offered.
Section 8.5 is the worked example; section 8.3 has the trap that stops most first attempts.

### 1.4 From a request in plain words
1. Write down the audience, the questions and the pages before any code (section 14.2; upstream's `dashboard-design` skill does
   the same).
2. Look at the data: column names, types, null counts, row counts.
3. Write the configuration. `vizro-mcp` can check its shape (section 10); sections 12.3 and 12.4 check far more, in process.
4. Render it headless, look at it, test it (section 12).

### 1.5 Run it
| Purpose | How | Note |
|---|---|---|
| Development | `app.run(debug=True, port=8050)` | Flask's development server; arguments go to `Dash.run`. Default port 8050. Debug mode adds a "Vizro logs" panel to the Dash tools |
| Production | `gunicorn app:app --workers 4` | `Vizro` implements WSGI itself (`vizro/_vizro.py:Vizro.__call__`); no `server = app.server` line is needed |
| This repository's dashboard | the `dashboard-serve` task (`scripts/dashboard_serve.py`) | Loopback only by default |

### 1.6 Do and do not
| Do | Do not | Why |
|---|---|---|
| Give every page, figure, control and button an explicit `id` | Rely on generated ids | Generated ids change when the configuration changes; links, tests and targets break |
| Import `vizro.plotly.express as px` | Import `plotly.express` for a figure you give to `vm.Graph` | A plain Plotly figure is refused **[run]** |
| Build one dashboard for each process | Build a second `Vizro()` beside a live first one | The managers and Dash's page registry are process globals (section 11.4) |
| Call `Vizro._reset()` before a rebuild in a test or a notebook | Call it between `Vizro()` and `.build()` | It empties the new app's own configuration; `build` then fails with `AttributeError: assets_folder` **[run]** |
| Set `data_manager.cache` after any reset and before `Vizro()` | Set it after `Vizro()` | The cache is attached to the Flask app in the constructor, and a reset puts back the null cache |
| Aggregate in the pipeline, the loader or the chart function | Put business rules in an action or callback | Loaders and chart functions can be tested alone; an action needs a running page |
| Register data that must refresh as a function | Pass the result of the function | `data_manager["x"] = load()` freezes the data for the life of the process |
| Give every argument of a loader a default | Expect the page to supply it first | A `Filter` calls the loader with no arguments while the dashboard is built |
| Treat YAML and JSON configuration as code | Accept configuration from users | `_target_` imports any dotted path (section 3.2) |
| Validate every value that reaches an action or a loader | Trust that it came from the options on screen | A client can post any value; upstream's tutorial says so directly |
| Copy a frame before you change it in a chart function | Change it in place | Two figures on one page can receive the same object **[run]** |
| Look for error notifications and log lines in tests | Look only for HTTP 500 | A broken chart answers 200 **[run]** (section 12.6) |

### 1.7 Defaults that surprise
- **A default filter hides null rows.** All options are selected, but `isin` and `between` are false for a null, so rows with a
  null in the filtered column disappear on first load **[run]** (`vizro/models/_controls/filter.py:_filter_isin`,
  `:_filter_between`). Fill or label nulls in the pipeline.
- **A default filter on a boolean column shows only the `False` rows.** The selector is a `Switch`, whose default value is `False`
  **[run]**. To show every row at first, use `vm.Checklist(options=[{"label": "Yes", "value": True}, {"label": "No", "value":
  False}])`.
- **A hierarchical filter starts with only its first branch selected** **[run]**, not with everything.
- **A column of dates held as strings gets a dropdown**, not a date picker **[run]**. Convert with `pd.to_datetime` in the loader.
- **A bar chart over raw rows draws one rectangle for each row.** Plotly Express does not aggregate for bar and line charts
  (`e2e/skills/selecting-vizro-charts/SKILL.md`).
- **An empty frame plus a filter stops the build.** `Filter.pre_build` refuses a column with no values **[run]**, so a pipeline
  that has not run yet breaks start-up. `atlas/src/pyforge/atlas/dashboard/app.py:_declared_filter_bundle` shows a guard.

## 2. Coming from 0.1.x

For code written for 0.1.x. Sources: `docs/API-reference/migration` and the release notes of 0.1.61, 0.1.62, 1.0.0 and
1.0.1.

| 0.1.x | 1.0 |
|---|---|
| `vm.AgGrid(...)`, YAML `type: ag_grid` | `vm.Table(...)`, `type: table`, with the same `dash_ag_grid` figure |
| `vm.Table(figure=dash_data_table(...))`, `@capture("table")` | gone; use an AG Grid and `@capture("ag_grid")` |
| `vm.RangeSlider(...)`, `type: range_slider` | `vm.Slider(range=True, ...)`, `type: slider` with `range: true` |
| `vm.Layout(...)` | `vm.Grid(...)` |
| `va.set_control(control=...)` | `va.set_controls(controls=...)` |
| `va.filter_interaction(targets=...)` | a `vm.Filter(id=...)` plus `va.set_controls` |
| `vm.Action(..., inputs=[...])`, or a plain value as an argument | references as arguments; close over constants |
| `vm.Action(function=va.export_data())` | `va.export_data()` |
| YAML or JSON action or layout without `type` | `type` is required |

These change behaviour and raise nothing, so a test must catch them:
- `Cascader.full_path` now defaults to `True`: a value is a path, not a leaf. Leaf mode is needed for a control that a click sets.
- `Page.actions`, and `actions=[]` or `None` on a selector, are now obeyed. 0.1.60 replaced them without a word.
- A failing refresh now answers HTTP 200 with a notification. 0.1.60 answered 500.
- `kpi_card_reference`: the change figure moved from `reference_format` to the new `delta_format`.
- Page structure: `#nav-control-panel` became `#left-side-inner`; `#theme-selector` is a `dcc.Store` (read `data`, not `value`)
  with the button `#theme-toggle`; the reset button says "Reset all".

Steps for a project on 0.1.x, with what this repository's move of 2026-12-24 took:
1. The dependencies must move together: `flask-caching` below 2.5 and `dash-mantine-components` below 3. Here the lock
   went from `flask-caching` 2.5.1 to 2.4.1 and holds `dash-mantine-components` 2.8; the floor in `atlas/pyproject.toml`
   is `vizro>=1.0.1`.
2. 0.1.62 accepts both the old and the new names and warns for each old one. It is a safe half-way stop, with `FutureWarning`
   turned into an error in the tests.
3. Rename `vm.AgGrid` to `vm.Table`. Here that was 22 places: six in `atlas/src/pyforge/atlas/dashboard/app.py`, one in
   `static_export.py`, fifteen in six test modules. None is left, and no use of the other removed names was found under
   `atlas/` or `src/platform/`.
4. `app.py:LandmarkDashboard` accepted both navigation containers before the move and names only the new one now. Run the
   browser tests again, because the page structure changed. The session that did the move reported atlas's suite green on `vizro` 1.0.1 with `pandas` 3.0.6
   after the rename alone.
5. If agent skills are used, take `vizro-e2e-flow` 0.1.9. The lock file held 0.1.7, which teaches the 0.1.x names.

## 3. The model system

### 3.1 What a dashboard is
A dashboard is a tree of pydantic models. `Dashboard` holds `Page`s; a page holds components, controls and a layout. Every model
inherits `VizroBaseModel` (`vizro/models/_base.py:VizroBaseModel`), which sets two rules:
- `extra="forbid"`: an unknown field is an error, so a typing mistake cannot pass silently.
- `validate_assignment=True`: validators also run when you assign a field later.

### 3.2 Four ways to write the same configuration
Upstream documents four syntaxes: pydantic models, Python dictionaries, YAML and JSON (`docs/user-guides/dashboard`). They all end
in `vm.Dashboard(**config)` or `vm.Dashboard.model_validate(config)`.

```yaml
title: Orders
pages:
  - id: overview
    title: Overview
    layout: {type: grid, grid: [[0, 0], [1, 2]]}
    components:
      - type: graph
        id: by_region
        title: Revenue by region
        figure: {_target_: bar, data_frame: orders_by_region, x: region, y: revenue}
      - type: figure
        id: total
        figure: {_target_: kpi_card, data_frame: orders_by_region, value_column: revenue, title: Revenue}
      - {type: card, id: note, text: "Source: the reporting pipeline."}
    controls:
      - {type: filter, id: region, column: region}
```

```python
import yaml
from pathlib import Path
import vizro.models as vm
from vizro import Vizro
from vizro.managers import data_manager

data_manager["orders_by_region"] = load_orders_by_region  # register data before parsing
config = yaml.safe_load(Path("dashboard.yaml").read_text(encoding="utf-8"))
app = Vizro().build(vm.Dashboard(**config))
```

Rules for dictionaries, YAML and JSON:

| Rule | Detail | Source |
|---|---|---|
| Give every component, control, selector, layout and action a `type` | without it: "Unable to extract tag using discriminator 'type'" **[run]** | `vizro/models/types.py` |
| `Page`, `Dashboard`, `Navigation`, `NavLink` and `Tooltip` have no `type` field | they sit in fixed places | `vizro/models/` |
| `figure` and `function` use `_target_` | the other keys are the keyword arguments | `vizro/models/types.py:CapturedCallable._parse_json` |
| How `_target_` is resolved | first in the field's own module (`vizro.plotly.express`, `vizro.tables`, `vizro.figures`, `vizro.actions`), then as a full import path such as `my_project.charts.waterfall` | same |
| `data_frame` is always a name | register it in `data_manager` before the page is used | `docs/user-guides/data` |
| Quote column names that hold `#`, `:` or `%` | YAML reads them as syntax | `e2e/skills/writing-vizro-yaml` |

**Validating a dictionary changes it.** The validator pops `_target_` out of your dictionary, so a second validation of the same
object fails with "CapturedCallable object must contain the key '_target_'" **[run]**. Validate a `copy.deepcopy`, or load the
file again.

**Configuration is code.** `_target_` can import and call any function. Upstream says a person with access to the YAML can run
arbitrary Python (`docs/user-guides/extensions`). Never take configuration from an end user.

What only Python can define (`docs/for-llms`): custom component classes, custom action functions, `add_type`, custom headers, and
the captured functions themselves. YAML can *refer* to such functions by import path.

### 3.3 Discriminated unions and `add_type`
Fields that accept several models are unions keyed on `type` (`vizro/models/types.py`):

| Union | Members |
|---|---|
| `ComponentType` | `Button`, `Card`, `Container`, `Figure`, `Graph`, `Text`, `Table`, `Tabs` |
| `ControlType` | `Filter`, `Parameter` |
| `SelectorType` | `Cascader`, `Checklist`, `DatePicker`, `DateTimePicker`, `Dropdown`, `RadioItems`, `Slider`, `Switch`, `TimePicker` |
| `LayoutType` | `Grid`, `Flex` |
| `NavSelectorType` | `Accordion`, `NavBar` |
| `ActionType` | `Action`, `export_data`, `set_controls`, `show_notification`, `update_notification`, `update_targets` |

`Model.add_type(field, NewType)` widens a union. Use it for a custom component, or to place a form component on a page:

```python
import vizro.models as vm

vm.Page.add_type("components", vm.RadioItems)       # a bare selector as a page component
vm.Container.add_type("components", vm.RadioItems)  # each parent needs its own call
```

- It changes the class for the whole process, and nothing undoes it. `Vizro._reset()` does not. Call it once, at import time.
- If two types share a `type` value, the last one added wins (`vizro/models/_base.py:_add_type_to_union`).
- `vm.UserInput` and `vm.TextArea` (free text) can be reached **[run]** but are not in `vm.__all__`, and they cannot trigger
  actions; upstream's own Kedro example imports `UserInput` from the private path `vizro.models._components.form._user_input`.
  Treat both as unsupported and pin the version. `atlas/src/pyforge/atlas/dashboard/app.py` uses `vm.Page.add_type("components",
  vm.UserInput)`.

### 3.4 Custom components
Subclass an existing model to change it, or `VizroBaseModel` to make a new one (`docs/user-guides/custom-components`):

```python
from typing import Literal

import dash_mantine_components as dmc
import vizro.models as vm
from dash import html

class Rating(vm.VizroBaseModel):
    type: Literal["rating"] = "rating"
    title: str = ""

    @property
    def _action_inputs(self):
        return {"__default__": f"{self.id}.value"}

    _action_outputs = _action_inputs

    def build(self):
        return html.Div([html.Legend(self.title), dmc.Rating(id=self.id)])

vm.Page.add_type("components", Rating)
```

- The core Dash component gets `id=self.id`; every other id starts with `self.id`.
- `_action_inputs` and `_action_outputs` let an action name the component by its id alone. Without them, use `"my_rating.value"`.
- To let the component *trigger* actions, add `actions: ActionsType = []`, an `_action_triggers` property, and the
  `make_actions_chain` model validator. These names start with an underscore or live in private modules, so pin the version.
- A custom component does not react to filters. Use `vm.Figure` with `@capture("figure")` for that.
- Try `extra={…}` first: many models pass it straight to the Dash component (section 4).

### 3.5 Ids and the model manager
- Creating a model registers it in `vizro.managers.model_manager` under its `id` (`VizroBaseModel.model_post_init`). A second
  model with the same id raises `DuplicateIDError`, shown inside a pydantic `ValidationError` **[run]**.
- `Grid` is the exception: it overrides `model_post_init` without calling the parent, so it is not registered
  (`vizro/models/_grid.py:Grid.model_post_init`).
- Generated ids come from a random generator seeded with 0, so that several workers building the same dashboard in the same order
  agree (`vizro/models/_base.py:_generate_model_id`). Anything that changes the order of creation changes the ids. `_reset()` does
  not restart the generator.
- A page's path comes from `path`, else from an explicit `id`, else from `title`. It is lower-cased, spaces become hyphens, and
  other punctuation is dropped (`vizro/models/_page.py:clean_path`). The first page is always at `/`, whatever you set.
- Two pages with the same title, and no id or path, collide **[run]**.
- The inner grid of a `Table` has its own id, `__input_<table id>` unless you pass `id` to the figure function. It must be unique
  too; a clash raises `DuplicateIDError` at build time **[run]** (`vizro/models/_components/table.py`).

### 3.6 Lifecycle: what runs when
| Moment | What runs | Data loaded? |
|---|---|---|
| `import vizro` | templates `vizro_dark` and `vizro_light` are registered with Plotly, but not made the default; logging is configured from `VIZRO_LOG_LEVEL` | no |
| Creating models | validators; registration in the model manager; a DataFrame passed directly to a figure is moved into the data manager under a random name | no |
| Calling a captured chart function with a DataFrame | the function runs once, so that a notebook can show the figure | uses the frame you gave |
| Calling it with a data source *name* | the function does **not** run; an empty figure is returned | no |
| `Vizro(**kwargs)` | makes the Dash and Flask apps; adds CSS and JavaScript; attaches the cache | no |
| `.build(dashboard)`, first step | `pre_build` on every `Filter`, then on every other model; then groups of controls kept in sync are collapsed into one chain | **yes, once for each filter's targets**, with no arguments, to find the column type and options |
| `.build(dashboard)`, second step | pages are registered with Dash; every page is built once; callbacks are defined | no |
| A browser opens a page | the layout is made with empty placeholders; then the on-page-load action runs | **yes** for dynamic data, unless cached |
| A control changes | the action for its targets runs | **yes** for dynamic data, unless cached |
| `app.run()` | freezes the managers, refuses undefined captured functions, warns about `SimpleCache` with several processes | no |

**[run]**: with one filter on a page of three figures sharing one source, `build` called the loader once, and fetching the pages
over HTTP called it zero times: the figures are filled by a callback. Posting the page-load callback for two figures on one source
loaded it once.

Two consequences:
- `gunicorn app:app` never calls `run()`, so its three checks do not happen in production.
- A page without a filter builds even if its data source is missing or its loader needs arguments **[run]**. The error appears in
  the browser. Section 12.3 shows how to catch it earlier.

### 3.7 Reading a validation error
- The first line names the model that failed. The second is the path inside it: `components.0` is the first item of `components`.
- One mistake can give several errors: a misspelt required field gives "Field required" and "Extra inputs are not permitted"
  **[run]**.
- "Value error, …" is Vizro's own message; section 13 lists them. Other texts are pydantic's.
- "Unable to extract tag using discriminator 'type'" means the item has no `type`.

### 3.8 Schema and code generation
- `vm.Dashboard.model_json_schema()` gives the JSON schema of the running version. `figure` is left out of it **[run]**; upstream
  calls the schema incomplete for that reason (`docs/explanation/schema`).
- Upstream keeps one schema for each release: `vizro-core/schemas/<version>.json`. At a release tag the folder holds only that
  release's file.
- `model._to_python()` writes Python that would recreate a model. It is private; `vizro-mcp` relies on it. Call it before
  `Vizro().build()`: afterwards the output also holds everything the build worked out, such as options read from the data
  **[run]**.
- To check a configuration whose chart functions do not exist yet, or are not trusted, pass a context. The dashboard then builds
  but refuses to run (`vizro/_vizro.py:Vizro.run`), and calling such a figure raises "Cannot call CapturedCallable when function
  is provided as string" **[run]**:

```python
import copy

dashboard = vm.Dashboard.model_validate(
    copy.deepcopy(config), context={"allow_undefined_captured_callable": ["my_chart"]}
)
```

## 4. Every model, as reference

Fields and defaults were read from the running classes **[run]**. Every model also has `id: str` (generated when absent).

Shared fields, not repeated below:

| Field | Type, default | Meaning |
|---|---|---|
| `description` | `Tooltip`, str or `None` | A string becomes a tooltip with the "Info" icon. On most models it shows only if `title` is set; otherwise a `UserWarning` says so |
| `actions` | one action or a list, `[]` | What the component triggers (section 7) |
| `extra` | dict, `{}` | Keyword arguments for the underlying Dash component. They override Vizro's defaults and are outside the schema, so an upgrade may break them. On `Graph`, `Card`, `Text`, `Button`, `Container`, `ControlGroup`, `Flex`, `Tooltip` and every selector; **not** on `Table`, `Figure`, `Tabs`, `Page` or `Grid` |

### 4.1 Dashboard and Page
`Dashboard` (`vizro/models/_dashboard.py`):

| Field | Type | Default | Meaning |
|---|---|---|---|
| `pages` | `list[Page]` | required | The first page is served at `/` |
| `theme` | `"vizro_dark"` or `"vizro_light"` | `"vizro_dark"` | Theme at first load; the user can switch |
| `navigation` | `Navigation` or `None` | `None` | Filled with all pages when absent |
| `title` | str | `""` | Header text, and the prefix of the browser title |
| `description` | as above | `None` | Also the fallback for each page's meta description |

Override `custom_header(self)` in a subclass to return Dash components for the header, left of the theme button.

`Page` (`vizro/models/_page.py`):

| Field | Type | Default | Meaning |
|---|---|---|---|
| `components` | list of `ComponentType`, at least one | required | |
| `title` | str | required | Need not be unique if `id` or `path` differ |
| `layout` | `Grid`, `Flex` or `None` | `None` | `None` stacks the components in one column |
| `controls` | list of `Filter`, `Parameter`, `ControlGroup` | `[]` | Shown in the left panel |
| `path` | str | `""` | See section 3.5 |
| `actions` | actions | unset | Unset: every figure and dynamic filter refreshes when the page opens. Set: your chain runs **instead**, so include `va.update_targets()` to keep the refresh. `[]` or `None`: nothing runs, and figures stay empty until something refreshes them **[run]** |

### 4.2 Layouts
`Grid` (`vizro/models/_grid.py`):

| Field | Type | Default |
|---|---|---|
| `grid` | `list[list[int]]` | required |
| `row_gap`, `col_gap` | str in `px`, `rem`, `em` or `%` | `"24px"` |
| `row_min_height`, `col_min_width` | same units | `"0px"` |

- Each number is the index of a component. Repeat a number to span cells. `-1` leaves a cell empty.
- Rules: all rows have the same length; numbers run from 0 without gaps; each component's area is a rectangle; the count of
  numbers equals the count of components.
- With `row_min_height="0px"` everything is squeezed to fit one screen. Upstream's layout skill advises 12 columns and `"140px"`
  rows, one row for a KPI card and at least three for a chart (`e2e/skills/designing-vizro-layouts`).

`Flex` (`vizro/models/_flex.py`): `direction` (`"column"` or `"row"`, default `"column"`), `gap` (`"24px"`), `wrap` (`False`),
`extra` for `dmc.Flex` (for example `justify`, `align`). Items keep their own size and the page scrolls. Prefer it for pages of
cards, for collapsible containers, and for text.

### 4.3 Containers, tabs and groups
`Container` (`vizro/models/_components/container.py`):

| Field | Type | Default | Meaning |
|---|---|---|---|
| `components` | list, at least one | required | Any component, including another container |
| `title` | str | `""` | Required inside `Tabs`, and when `collapsed` is set |
| `layout` | `Grid`, `Flex`, `None` | `None` | As on a page |
| `collapsed` | bool or `None` | `None` | `None`: cannot collapse. `True`: starts closed. `False`: starts open |
| `variant` | `"plain"`, `"filled"`, `"outlined"` | `"plain"`; `"outlined"` if collapsible | |
| `controls` | list of `Filter`, `Parameter` | `[]` | Shown above the content; they can target only this container's components |

`Tabs`: `tabs` (list of `Container`, each with a `title`), `title`. The open tab is kept for the browser session. All tabs are
built, and their figures load, when the page opens (`vizro/models/_components/tabs.py`, `_page.py:Page.pre_build`).

`ControlGroup`: `controls` (at least one), `title`. For page controls only: `Container.controls` does not accept it.

### 4.4 Components
| Model | Own fields (type, default) | Renders | Reacts to controls |
|---|---|---|---|
| `Graph` | `figure` (required, mode `graph`); `title`, `header`, `footer` (str, `""`) | `dcc.Graph` | yes |
| `Table` | `figure` (required, mode `ag_grid`); `title`, `header`, `footer` | `dash_ag_grid.AgGrid` | yes |
| `Figure` | `figure` (required, mode `figure`). **No `title`** | any Dash component | yes |
| `Card` | `text` (required Markdown); `header`, `footer`, `href` (`""`) | `dbc.Card` | no |
| `Text` | `text` (required Markdown) | Markdown | no |
| `Button` | `text` (`"Click me!"`); `icon` (`""`); `href` (`""`); `variant` (`"filled"`, also `"plain"`, `"outlined"`) | `dbc.Button` | no |
| `Tooltip` | `text` (required), `icon` (required) | an icon with hover text | no |

Notes:
- `Graph.title` is the component heading. A `title=` inside the Plotly call gives a `UserWarning`, because the two do not line up
  **[run]**.
- `Card` and `Button` refuse `href` together with `actions`. `Button` needs `text` or `icon`.
- An internal `href` is a path from the application root, such as `"/overview"`; Vizro adds the URL prefix. Links open in the top
  frame (`target="_top"`), which matters inside an iframe.
- `Card` and `Text` render Markdown with raw HTML switched off (`dangerously_allow_html=False`).
- `Table` has no `extra` field. Pass grid options in the figure call.
- Icons are names from Google's Material icon set; the font is served locally.

### 4.5 Navigation
| Model | Fields | Meaning |
|---|---|---|
| `Navigation` | `pages` (list of page ids or titles, or a dict of group name to list), `nav_selector` (`Accordion` or `NavBar`) | Default selector: `Accordion` |
| `Accordion` | `pages` (dict or list) | A list becomes one group called "Select Page". Hidden when there is one page |
| `NavBar` | `pages`, `items` (list of `NavLink`), `position` (`"left"` or `"top"`) | Default icons `filter_1` to `filter_9`, then `filter_9+`. With `"top"`, icons are not supported and a warning is given |
| `NavLink` | `label` (required), `pages`, `icon` | One entry of a `NavBar` |

Pages must exist before a navigation model that names them, because the validator looks them up. A title shared by two pages must
be replaced by an id: "Ambiguous page reference". A page left out of the navigation is still reachable by its URL.

### 4.6 Filter
`vizro/models/_controls/filter.py:Filter`:

| Field | Type | Default | Meaning |
|---|---|---|---|
| `column` | str, or a list of at least two | required | A list makes a hierarchical filter, from the top level to the leaf |
| `targets` | list of ids | `[]` | Empty: every figure on the page (or in the container) whose data has the column. It may also name other controls, to keep them in sync (section 7.6) |
| `selector` | a selector or `None` | `None` | `None`: chosen from the data |
| `show_in_url` | bool | `False` | Puts the value in the query string. Give the control an `id`, or a `UserWarning` follows |
| `visible` | bool | `True` | `False` hides it; it still applies |

How the column type is found, and what follows (`:_validate_column_type`, `:DEFAULT_SELECTORS`, `:DISALLOWED_SELECTORS`):

| Column type | Test | Default selector | Refused selectors |
|---|---|---|---|
| boolean | pandas `is_bool_dtype` | `Switch`, starting at `False` | `Slider`, date and time pickers |
| numerical | `is_numeric_dtype` | `Slider(range=True)` | date and time pickers |
| date | `datetime64`, every time at midnight | `DatePicker(range=True)` | `Slider`, `Switch`, `DateTimePicker`, `TimePicker` |
| datetime | `datetime64` with some time of day | `DatePicker(range=True)` | `Slider`, `Switch` |
| time | holds `datetime.time` objects | `TimePicker(range=True)` | `Slider`, `Switch`, `DatePicker`, `DateTimePicker` |
| categorical | anything else, strings included | `Dropdown(multi=True)` | `Slider`, date and time pickers, `Switch` |
| hierarchical | `column` is a list | `Cascader(full_path=True)` | every other selector |

- The column must have one type across all targets.
- With no `targets`, figures without the column are skipped; the build fails only when **no** figure has it **[run]**. Upstream's
  YAML skill says otherwise; the code disagrees with it.
- With explicit `targets`, a missing column in any of them is an error.
- Matching: single and multiple values use `isin`; ranges use `between`, both ends included. Dates and times are converted first,
  also when the column holds `datetime.date` objects or ISO strings **[run]**. A `TimePicker` range that crosses midnight is read
  as "later than the start or earlier than the end" **[run]**.
- Clearing a multi-select filter means "match nothing", not "match everything": an empty list keeps no rows **[run]**.

### 4.7 Parameter
`vizro/models/_controls/parameter.py:Parameter`: `targets` (required list), `selector` (required), `show_in_url`, `visible`.

| Target | Reaches |
|---|---|
| `"chart_id.argument"` | a keyword argument of the figure function |
| `"chart_id.argument.key"` | a key inside a dictionary argument, to any depth |
| `"chart_id.data_frame.argument"` | an argument of the **data loader**; top level only; the source must be dynamic |
| `"other_control_id"` | another control, kept in sync; at least one figure target is still needed **[run]** |

- Never write `chart_id.figure.argument`; it is refused.
- An argument may be the target of one parameter only: "Duplicate parameter targets".
- **A wrong argument name is not caught at build time [run].** The chart function fails when the page loads. Section 12.4 catches
  it.
- Categorical selectors need `options`; numeric and date selectors need `min` and `max`.
- The option string `"NONE"` reaches the function as Python `None`
  (`vizro/actions/_actions_utils.py:_validate_selector_value_none`).
- A parameter on `data_frame.…` also refreshes the page's dynamic filters that share the figure.

### 4.8 Selectors
Common fields: `title` (`""`; a filter uses the column name), `description`, `actions`, `extra`.

| Selector | Own fields (type, default) | Default value | Note |
|---|---|---|---|
| `Dropdown` | `options` (`[]`), `value`, `multi` (`True`), `variant` (`"filled"` or `"plain"`) | all options, or the first when `multi=False` | A list as value needs `multi=True` |
| `Checklist` | `options`, `value`, `show_select_all` (`True`) | all | |
| `RadioItems` | `options`, `value` | first | |
| `Slider` | `min`, `max`, `step`, `marks` (`{}`), `value`, `range` (`False`) | `min`; `[min, max]` when `range=True` | The shape of `value` must match `range`: one number, or `[start, end]` |
| `DatePicker` | `min`, `max`, `value`, `range` (`True`) | `[min, max]` | Dates, or ISO strings |
| `DateTimePicker` | `min`, `max`, `value`, `range` (`True`) | date bounds, no time | Its value lives in a store: the action property is `<id>.data` |
| `TimePicker` | `value`, `range` (`True`) | empty, meaning no filter | `"HH:MM"` or `"HH:MM:SS"`. With `range=True` the action property is `<id>.data` |
| `Switch` | `value` (`False`) | `False` | |
| `Cascader` | `options` (nested dict with lists as leaves), `value`, `multi` (`True`), `full_path` (`True`; cannot change once set) | everything under the **first** branch | Path mode: a value is `["Europe", "France"]`, or a list of such lists. Leaf mode (`full_path=False`): a value is `"France"`; no leaf may appear twice; needed when a click sets the control |

- `options` is a list of values, or of `{"label": str, "value": …}`. Use labels for booleans.
- Selectors ask Dash to keep their value for the browser session (`persistence_type="session"`). Whether a changed value is still
  there when the user comes back to a page needs a browser to check: comments in `page.js` and `_dashboard.py` say other controls
  "reset on navigation", while the guide on graph and table interactions says a control's value persists. **Unverified.** Controls
  set from another page, and controls in the URL, are restored.

### 4.9 Dynamic filters
A filter is dynamic when at least one target uses a loader function, the selector has no `options`, `min` or `max`, the column
type is numerical, categorical, date, datetime or hierarchical, and the selector is not a `TimePicker` (`Filter.pre_build`). Then:
- its options or bounds are worked out again on every page load, and when a `data_frame` parameter changes (a `DateTimePicker`
  refreshes its dates, not its times);
- the user's choice is kept, and is added to the options if it is no longer in the data;
- the column must keep its type while the dashboard runs, or "has changed type" is raised (date and datetime may change places);
- the selector is built invisible and shown once the callback answers. This repository met that as an empty control in browser
  tests, and pins a frame to avoid it (`atlas/src/pyforge/atlas/dashboard/app.py:_data_page`).

To make a filter static on dynamic data, give its selector `options`, or `min` and `max`.


## 5. Figures, charts and tables

### 5.1 The `@capture` decorator
A figure that must react to controls has to be called again later with other data. `@capture(mode)` makes that possible: it stores
the function and its arguments in a `CapturedCallable` (`vizro/models/types.py:capture`, `:CapturedCallable`).

| Mode | The function must return | Goes into |
|---|---|---|
| `"graph"` | a Plotly `go.Figure` | `vm.Graph(figure=…)` |
| `"ag_grid"` | a `dash_ag_grid.AgGrid` | `vm.Table(figure=…)` |
| `"figure"` | any Dash component | `vm.Figure(figure=…)` |
| `"action"` | values for the action's outputs | `vm.Action(function=…)` |

There is no `"table"` mode, although one list on upstream's "for LLMs" page still names it. `@capture("table")` fails with a bare
`KeyError: 'table'` **[run]**.

Rules for the data modes:
1. The function has a parameter named exactly `data_frame`, and the call gives it a value.
2. No positional-only parameters and no `*args`: "CapturedCallable does not accept functions with positional-only or variadic
   positional parameters". `**kwargs` is allowed.
3. `data_frame` receives a pandas DataFrame **after** filters and data parameters are applied. In the configuration it is either a
   DataFrame or the name of a registered source.
4. Every other argument can be the target of a `Parameter`, by name. It keeps the value from the configuration until then.
5. Use one frame only. Frames passed through other arguments do not react to filters.
6. Do not change `data_frame` in place. Figures that share a source, with the same loader arguments and no filter, receive the
   same object (`vizro/managers/_data_manager.py:DataManager._multi_load`) **[run]**.

What a call gives back differs by mode **[run]**:

| Call | `graph` | `ag_grid`, `figure`, `action` |
|---|---|---|
| `f(df)` | a real figure; the function ran | a `CapturedCallable`; the function has not run |
| `f("name")` | an empty figure; the function did not run | a `CapturedCallable` |
| To run it in a test | `f(df)` | `f(df)()`, or `f.__wrapped__(df)` for any mode |

### 5.2 Charts
`vizro.plotly.express` wraps each Plotly Express chart function with `@capture("graph")` at the moment you use it. Anything that
is not a chart (`px.data`, `px.colors`) passes through (`vizro/plotly/express.py:__getattr__`).

Write a custom chart when you need aggregation, `update_layout`, a reference line, or `go.Figure`:

```python
import vizro.plotly.express as px
from vizro.models.types import capture

@capture("graph")
def revenue_by(data_frame, dimension="region", highlight=None, custom_data=None):
    totals = data_frame.groupby(dimension, as_index=False)["revenue"].sum().sort_values("revenue")
    figure = px.bar(totals, x="revenue", y=dimension, orientation="h", custom_data=custom_data)
    if highlight is not None:
        figure.update_traces(marker_opacity=[1 if value == highlight else 0.3 for value in totals[dimension]])
    figure.update_layout(xaxis_title=None, yaxis_title=None)
    return figure
```

A click handler that reads a column (section 7.4) needs that column in `custom_data`, so a custom chart must accept `custom_data`
and pass it on.

Vizro changes the figure after your function returns
(`vizro/models/_components/graph.py:Graph._optimise_fig_layout_for_dashboard`):
- `margin.t` becomes 64 if the figure has its own title and set no margin; parallel coordinates get wider margins;
- with `actions`, `clickmode` becomes `"event+select"` unless you set it;
- without `actions`, the box and lasso tools leave the toolbar unless you set `modebar.remove`.

### 5.3 Tables
`vizro.tables.dash_ag_grid(data_frame, **kwargs)` passes `kwargs` to `dash_ag_grid.AgGrid` and merges these defaults under them
(`vizro/tables/_dash_ag_grid.py`): every column of the frame, sortable, filterable and resizable; pagination at 20 rows;
`domLayout` `"autoHeight"`; `columnSize` `"responsiveSizeToFit"`; the Vizro theme.

- Extra cell data types: `"dollar"`, `"euro"`, `"percent"`, `"numeric"`, used as `columnDefs=[{"field": "revenue", "cellDataType":
  "dollar"}]`.
- Nested options merge with the defaults, so `dashGridOptions={"pagination": False}` keeps the rest.
- All rows go to the browser. For a large frame, aggregate, or cap the rows, in the loader.
- When the table has no actions, cell focus and row hover are switched off. When any action needs selected rows, multi-row
  selection with check boxes is switched on (`vizro/models/_components/table.py:Table.__call__`). For one row at a time pass
  `dashGridOptions={"rowSelection": {"mode": "singleRow"}}`.
- For a custom grid, write `@capture("ag_grid")` with `data_frame` and return `AgGrid(...)`.

### 5.4 KPI cards and other figures
| Function | Arguments after `data_frame, value_column` **[run]** |
|---|---|
| `kpi_card` | `*, value_format="{value}", agg_func="sum", title=None, icon=None, units=None, size="default"` |
| `kpi_card_reference` | `reference_column, *, value_format="{value}", delta_format="{delta_relative:+.1%}", reference_format="vs. reference ({reference})", agg_func="sum", title=None, icon=None, units=None, reverse_color=False, size="default"` |
| `kpi_sparkline_card` | `x_column, *, value_format="{value}", agg_func="sum", title=None, icon=None, units=None, chart_type="area", reverse_color=False` |

- Formats are Python format strings: `"${value:,.0f}"`, `"{value:.0%}"`. The reference card also knows `{reference}`, `{delta}`
  and `{delta_relative}`. Upstream warns that the format string is evaluated: never build it from user input
  (`vizro/figures/library.py`).
- `size` is `"compact"`, `"default"` or `"large"`. `chart_type` is `"area"` or `"line"`. The sparkline sorts by `x_column` and
  compares the first value with the last.
- `title` belongs in the function call. `vm.Figure` has no `title`.
- `delta_relative` is NaN when the reference is zero.
- The same functions without the decorator are in `vizro.figures.library`, for a plain Dash application.

### 5.5 Themes, templates and colours
- Importing Vizro registers the Plotly templates `vizro_dark` and `vizro_light` but leaves Plotly's default alone.
  `Vizro().build()` sets `plotly.io.templates.default` to the dashboard's theme for the whole process
  (`vizro/_vizro.py:Vizro.build`).
- The browser switches templates by itself when the user changes theme. Do not set `plot_bgcolor`, and make hover text readable on
  both.
- `vizro.themes.colors` holds named colours. `vizro.themes.palettes` holds `qualitative` (10 colours), `sequential`,
  `sequential_minus`, `sequential_blue` and nine more hues or meanings, `diverging` and four variants **[run]**.
- Plotly charts get the palette without help. AG Grid does not, so take cell colours from `vizro.themes`.
- Plotly gives colours to categories in the order it meets them, chart by chart. To keep a category's colour stable, pass the same
  `color_discrete_map` to every chart (`docs/user-guides/themes`).
- `Vizro(external_stylesheets=[…bootstrap…])` replaces Vizro's Bootstrap theme; detection looks for the word "bootstrap" in the
  URL.
- For a plain Dash application, `vizro.bootstrap` is the URL of Vizro's stylesheet.

## 6. Data

### 6.1 Static and dynamic
`vizro.managers.data_manager` holds every frame (`vizro/managers/_data_manager.py`).

| | Static | Dynamic |
|---|---|---|
| Register | `data_manager["sales"] = df`, or pass `df` to the figure | `data_manager["sales"] = load_sales` (no parentheses) |
| Refresh while running | never | on each page load or control change, unless cached |
| Arguments from the page | no | yes |
| Cache | not needed; setting `timeout` raises | optional |
| Load returns | a copy each time | whatever the function returns |
| Name in the figure | a DataFrame or the name | the name only |

`data_manager["sales"]` returns a wrapper, not the frame. To see the data call `data_manager["sales"].load()`. Inside a chart
function use `data_frame`; do not look the data up again.

### 6.2 When a loader runs, and how often
- Once while building, for each distinct source used by a `Filter`'s targets, with default arguments.
- On each page load: once for each distinct pair of source and arguments on that page, however many figures share it
  (`DataManager._multi_load`).
- Each control change loads the sources of its targets again.
- Without a cache there is no other protection: ten users opening a page means ten loads.

### 6.3 Parametrised loading
```python
def load_orders(region="all", days=90):
    allowed = {"all", "north", "south"}
    if region not in allowed:
        raise ValueError("unknown region")
    return query_orders(region=region, days=int(days))

data_manager["orders"] = load_orders
vm.Parameter(
    id="days", targets=["orders_chart.data_frame.days"], selector=vm.Slider(min=30, max=365, step=30, value=90)
)
```

- Give every argument a default. Otherwise a page with a filter fails to build, and a page without one fails in the browser
  **[run]**.
- Values must survive JSON, because the manager builds its key with `json.dumps`. Dates arrive as strings.
- Return the same columns and types whatever the arguments.
- Only top-level arguments can be reached, not keys inside a dictionary.
- Treat every value as hostile: check it against a list, bind it as a query parameter, and use `secure_filename` for file names.

### 6.4 Cache
The cache is off at first (`NullCache`). It is a Flask-Caching object that you replace:

```python
from flask_caching import Cache
from vizro.managers import data_manager

data_manager.cache = Cache(config={"CACHE_TYPE": "FileSystemCache", "CACHE_DIR": "cache", "CACHE_DEFAULT_TIMEOUT": 600})
data_manager["orders"] = load_orders
data_manager["orders"].timeout = 60      # seconds; 0 means never expire
```

| Backend (`CACHE_TYPE`) | Shared by worker processes | Survives a restart | Use |
|---|---|---|---|
| `NullCache` | — | — | default |
| `SimpleCache` | no | no | development; `run(processes=…)` warns about it |
| `FileSystemCache` (`CACHE_DIR`) | yes, on one machine | yes | one host |
| `RedisCache` (`CACHE_REDIS_HOST`, `CACHE_REDIS_PORT`) | yes | yes | several hosts |

- Default time to live once a cache is on: 300 seconds (`docs/user-guides/data`). Flask-Caching must be below 2.5; 2.4.1 was used
  here.
- The key covers the data source name, the function and its arguments (`DataManager.__setitem__`, `_DynamicData.load`). Two
  sources over the same function are cached apart. It does **not** cover the user: if results differ by person, put the identity
  in an argument that the server sets, or do not cache.
- Values are pickled. Never let an untrusted party write to the cache store.
- A persistent cache outlives a deployment. Clear it when the schema of the data changes.
- To drop everything at once, call `data_manager.cache.clear()` after `Vizro()` exists; before that no application is attached.

### 6.5 What is shared
| State | Scope |
|---|---|
| Static frames | one copy for each worker process, for its whole life |
| Model manager, data manager, Dash page registry | one worker process |
| Control values, open tab, theme | one browser session (`sessionStorage`) |
| Figures and filtered data | computed for each request, sent to the browser, then dropped |

Upstream builds on Dash's stateless design (`docs/user-guides/run-deploy`). Do not keep per-user state in module globals. Whether
a particular loader or a shared Kedro catalog is safe under several threads is the author's duty: Vizro adds no lock (none appears
in `_data_manager.py`).

### 6.6 Large data
1. Aggregate in the pipeline to the grain the page shows.
2. Load only the columns and rows the page needs; use a data parameter for the time window.
3. Cache slow loaders.
4. Put few points in a chart: every point goes to the browser.
5. Defer an expensive page: `vm.Page(actions=[])` plus a button with `va.update_targets()`.

## 7. Actions and interactivity

### 7.1 Principles
- An action is a Python function that runs on the server when something is clicked or changed. Under it is a Dash callback
  (`vizro/models/_action/_action.py:_BaseAction._define_callback`).
- One trigger; any number of inputs and outputs.
- `actions=[a, b]` is an explicit chain: `b` runs only if `a` finished without an exception.
- An action that sets a control also starts that control's own actions: an implicit chain.
- Actions that do not depend on each other can run at the same time, if the server has threads or workers for it.

### 7.2 Built-in actions
| Action | Fields (default) | Default notifications | Notes |
|---|---|---|---|
| `va.export_data` | `targets` (`[]` = all figures on the page), `file_format` (`"csv"` or `"xlsx"`) | "Exporting data...", then "Data exported." or "Exporting data failed." | Applies the current filters and data parameters. Data only, not pictures. One file for each target. `xlsx` needs `openpyxl` or `xlsxwriter`, checked at build time **[run]** |
| `va.set_controls` | `controls` (an id or a list, required), `value` (`None`) | "Controls updated." or "Setting controls failed." | Section 7.4 |
| `va.update_targets` | `targets` (`[]` = every figure and dynamic filter on the page) | only on failure: "Updating figures failed." | Runs the page's figures again with the current controls. Filters, parameters and page load use the same action |
| `va.show_notification` | `text` (required); `variant` (`"info"`; also `"success"`, `"warning"`, `"error"`, `"progress"`); `title`, `icon`; `auto_close` (4000 ms; `False` for progress) | — | Markdown text |
| `va.update_notification` | the same plus `notification`, the id of a `show_notification` | — | Any other id is refused at build time **[run]** |

A built-in action goes straight into `actions=`; wrapping it in `vm.Action` is refused **[run]**. To silence or change its
messages, subclass it and override the `notifications` property, as upstream's Kedro example does.

### 7.3 Which models can trigger, receive and supply values
| Model | Trigger | Can source `set_controls` | As an output, the bare id means | As an input, the bare id means |
|---|---|---|---|---|
| `Graph` | click or selection of points | yes | the figure | not allowed; use `"id.clickData"` |
| `Table` | cell click, or a change of selected rows | yes | the whole grid | not allowed; use `"id.selectedRows"`, `"id.cellClicked"` |
| `Figure` | click | yes | the component inside | not allowed |
| `Card` | click | yes | the text | not allowed |
| `Button` | click | yes | the click count | the click count |
| Any selector | its value changes | yes | the value | the value |
| `Filter`, `Parameter` | — | — | the value | the value |
| `Text`, `Tooltip` | — | no | the text | not allowed |
| `UserInput`, `TextArea` | — | no | the value | the value |
| `Page` | the page opens | no | needs a field, such as `"id.title"` | not allowed |
| `Container`, `Tabs`, `ControlGroup` | — | no | needs a field, such as `"id.title"` | not allowed |

Observed by reading each model's `_action_triggers`, `_action_outputs` and `_action_inputs` **[run]**. A field such as
`"id.title"`, `"id.header"` or `"id.description"` can be an output only if the model was created with it.

### 7.4 Clicks that set controls
Upstream's pattern is always **source → control → target**. The clicked component sets a `Filter` or `Parameter` that has an
explicit `id`; that control then updates its targets. You never join two components directly.

| Source | `value` means |
|---|---|
| `Graph` | a column that is listed in the figure's `custom_data`; or a position such as `"x"`, `"y"`, `"location"` |
| `Table` | a column name, read from the **selected rows**; or `"cell"`, `"column"`, `"row"`, read from the clicked cell |
| `Button`, `Card`, `Figure` | the literal value to set; `None` resets the control |
| A selector | leave it out; the live value is sent |

```python
vm.Graph(
    id="by_region",
    header="Click a bar to filter the table",
    figure=px.bar("orders_by_region", x="revenue", y="region", orientation="h"),
    actions=va.set_controls(controls="region_filter", value="y"),
)
vm.Filter(id="region_filter", column="region", targets=["orders_table"])
```

- `value` is required for `Graph` and `Table`; leaving it out fails at build time **[run]**.
- How the value is fitted **[run]**: a multi-select gets a list; a range gets the smallest and largest value; a single-value
  control changes only when exactly one value was selected.
- Clearing the selection resets the control to its first value **[run]**.
- `controls` may be a list: every control gets the same value, in one request. Two different values from one click need two
  chained actions.
- **Cross-highlight**: use a hidden `Parameter` on a custom chart argument, with `"NONE"` as its first option.
- **Drill-through**: put the control on another page. The value travels in browser storage, and the browser goes to that page if
  *every* target is on one single other page. With several target pages, or with a target on the current page too, the values are
  set and nobody moves (`vizro/actions/_set_controls.py:set_controls.pre_build`). `show_in_url` is not needed.
- A `Cascader` in path mode cannot be set by a click, because one value is not a path **[run]**. Give it `full_path=False`.

A link with preset controls can be built by hand. For a control with `show_in_url=True`, the query parameter is the control's id
and the value is `b64_` plus the URL-safe Base64 of the value's JSON, without padding
(`vizro/static/js/models/page.js:encodeUrlParams`). The address wins over the stored value. Controls without `show_in_url` cannot
be set from the address.

### 7.5 Custom actions
```python
from vizro.models.types import capture

@capture("action")
def approve(selected_rows, note):
    if not selected_rows:
        raise Exception("Select a row first.", "nothing_selected")
    count = save_approvals(selected_rows, note)
    return f"{count} rows approved", ("success", str(count))

vm.Button(
    text="Approve",
    actions=vm.Action(
        function=approve(selected_rows="orders_table.selectedRows", note="note_input"),
        outputs="status_text",
        notifications={
            "progress": "Saving…", "success": "Saved {result} rows.",
            "error": "Failed: {error_msg}", "nothing_selected": "{error_msg}",
        },
    ),
)
```

Inputs:
- Each argument is a **string reference**, resolved in the browser at the moment of the click: a model id where section 7.3 allows
  it, or `"id.property"` for any Dash property.
- Arguments are never plain values: `f(5)` fails at build time with "Input should be a valid string" **[run]**. Close over
  constants instead, as `atlas/src/pyforge/atlas/dashboard/app.py:_scan_action` does.
- A misspelt id fails at build time: "Model with ID … not found" **[run]**. A misspelt *property* does not; it fails in the
  browser.
- Names the framework fills in: `_controls`, `_trigger`, `_controls_store`. Upstream says the format of `_controls` may change.

Outputs:

| `outputs` | The function returns |
|---|---|
| none | `None`, or a notification key |
| one string | one value |
| a list | a tuple or list of the same length |
| a dictionary | a dictionary with exactly the same keys |

Any of them may be followed by a notification: `return value, "key"` or `return value, ("key", detail)`.

A figure or table can be an output: `outputs="chart_id"` replaces the figure of a `Graph`. The result lasts only until the next
refresh of that figure.

Stopping and skipping: return `dash.no_update` for one output to leave it alone; raise `dash.exceptions.PreventUpdate` to change
nothing and stop the chain. Both count as success for notifications.

Errors: a custom action that raises shows "Action failed." by default, the trace goes to the server log, and the request answers
200. The exception text is shown only if you ask for it with `{error_msg}`. With `"error": None` the request answers 500
**[run]**. The rest of the chain does not run.

### 7.6 Keeping controls in step
Name one control in another's `targets`: `vm.Filter(id="species", column="species", targets=["chart", "title_parameter"])`. It
works on one page or across pages. Across pages the value is applied when the other page opens, not live; it does not pass on from
page to page; and "Reset" acts on one page only (`docs/user-guides/controls`). Both controls must hold the same kind of value;
Vizro does not check. If the first control's selector has its own `actions`, the sync is dropped with a `UserWarning` **[run]**.

To let the user set several controls and then apply them, give each selector `actions=None` and add a button with
`va.update_targets()`.

### 7.7 What actions cannot do
- Have two triggers, or run on a timer. A `dcc.Interval` in a custom component could be a trigger: **unverified**.
- Add pages, or change the structure of the dashboard, while it runs. Maintainers call the first "basically not possible", because
  Dash fixes the page registry at start (issue 902).
- Start a chain in the middle.
- Stand in for permission checks. Anyone who can reach the server can call any action with any input.
- Run long jobs well. The request stays open until the function returns; upstream's Kedro example runs a pipeline that way as a
  demonstration. For real work, submit a job and show its state.

You can still write ordinary Dash callbacks with `@dash.callback` in the same file (`docs/user-guides/extensions`).

## 8. Kedro integration

### 8.1 Versions
- The module is `vizro.integrations.kedro`. It needs `kedro>=0.19.9`; the `vizro[kedro]` extra pulls `kedro` and `kedro-datasets`.
  There is no upper limit.
- What is marked **[run]** in this section was observed with kedro 1.9.0 and kedro-datasets 9.6.0, on a small project made for the
  purpose. Upstream itself tests two sample projects, 0.19.9 and 1.0.0.

### 8.2 The three functions
`vizro/integrations/kedro/_data_manager.py`. There are only three.

| Function | Signature | Behaviour |
|---|---|---|
| `catalog_from_project` | `(project_path=None, **kwargs) -> DataCatalog` | Finds the project (the given path, else a project at or above the working directory, else the working directory), calls Kedro's `bootstrap_project`, opens a `KedroSession` with `save_on_close=False`, returns `load_context().catalog`. `kwargs` go to `KedroSession.create`: `env`, `runtime_params`, `conf_source`. Passing a true `save_on_close` raises |
| `pipelines_from_project` | `(project_path=None) -> dict[str, Pipeline]` | Bootstraps the project and returns Kedro's registered `pipelines` |
| `datasets_from_catalog` | `(catalog, *, pipeline=None) -> dict[str, callable]` | Returns `{dataset name: loader}` for the pandas datasets. `pipeline` is keyword-only: passing it by position raises `TypeError` **[run]** |

Each loader does two things: `catalog.release(name)`, then `catalog.load(name)`. The release makes a versioned dataset look for
its newest version each time: a version added while the program ran was picked up by the next call **[run]**.

### 8.3 Which datasets are found
The rule is one line: `catalog.filter(type_regex="pandas")`. Kedro searches that text anywhere in the full type name.

| Entry | Registered? | Evidence |
|---|---|---|
| `pandas.CSVDataset`, `ParquetDataset`, `ExcelDataset`, `SQLTableDataset`, `DeltaTableDataset` and the rest of `kedro_datasets.pandas` | yes | **[run]** for CSV |
| `geopandas.GenericDataset` | its type name contains "pandas", so the rule matches | reading of the rule; not run |
| Your own dataset class whose module path contains "pandas" | yes, same reason | reading of the rule |
| `partitions.PartitionedDataset` over pandas files | **no** | **[run]** |
| `MemoryDataset`, `ibis.TableDataset` | no | **[run]** |
| Polars, Spark, DuckDB through Ibis, JSON, pickle, Plotly, matplotlib | no: the type name has no "pandas" | reading of the rule |
| A dataset that matches only a factory pattern | only when you pass `pipeline=`, and only names that the pipeline uses | **[run]** |

So the integration is **pandas only**. For anything else, write the loader yourself:

```python
data_manager["orders"] = lambda: catalog.load("orders_ibis").to_pandas()
```

**One missing dependency breaks the whole call [run].** To read the type names, Kedro imports the class of *every* catalog entry.
If the catalog has a Polars entry and the dashboard's environment has no Polars, `datasets_from_catalog` raises `DatasetError: No
module named 'polars'`, although you never wanted that dataset. Three ways out: install the extras; give the dashboard its own
small catalog; or skip the helper and register the few names the dashboard needs:

```python
def loader(name):
    def load():
        catalog.release(name)
        return catalog.load(name)
    return load

for name in ("orders_by_region", "daily_revenue"):
    data_manager[name] = loader(name)
```

This form is also the safer default for an application: it publishes only the datasets you list.

### 8.4 When data is loaded
- Registering loads nothing.
- A page with a `Filter` loads its sources once while the dashboard is built. The data must exist and must not be empty at that
  moment.
- After that, every page load reads the file again, unless a cache is set.
- The claim "data refreshes when a pipeline runs, without a restart" is **true for data**: a changed CSV was picked up by the next
  call **[run]**, and upstream documents it. It is not true for structure: new datasets, new columns, a changed column type or a
  new page need a restart. With a cache, the new data shows after the timeout.

### 8.5 From a Kedro project to a page
Assume a reporting pipeline that writes `orders_by_region` as `pandas.ParquetDataset`, with columns `region`, `month` and
`revenue`.

```python
"""dashboard/app.py, inside the Kedro project."""
import vizro.models as vm
import vizro.plotly.express as px
from flask_caching import Cache
from vizro import Vizro
from vizro.figures import kpi_card
from vizro.integrations import kedro as kedro_integration
from vizro.managers import data_manager

data_manager.cache = Cache(config={"CACHE_TYPE": "FileSystemCache", "CACHE_DIR": ".vizro-cache"})
catalog = kedro_integration.catalog_from_project(env="prod")
loaders = kedro_integration.datasets_from_catalog(catalog)
data_manager["orders_by_region"] = loaders["orders_by_region"]
data_manager["orders_by_region"].timeout = 300

page = vm.Page(
    id="orders", title="Orders",
    layout=vm.Grid(grid=[[0, -1, -1], [1, 1, 1], [1, 1, 1]], row_min_height="140px"),
    components=[
        vm.Figure(id="revenue", figure=kpi_card("orders_by_region", value_column="revenue", value_format="{value:,.0f}")),
        vm.Graph(id="trend", title="Revenue by month", figure=px.bar("orders_by_region", x="month", y="revenue", color="region")),
    ],
    controls=[vm.Filter(id="region", column="region")],
)
app = Vizro().build(vm.Dashboard(title="Orders", pages=[page]))
```

Notes on the example:
- The bar chart is right only because the pipeline already aggregated to one row for each month and region.
- `catalog_from_project()` works without a path because the file is inside the project.

### 8.6 Running a pipeline from a dashboard
The upstream example `vizro-core/examples/kedro-scenario-planner` (at `1.0.1`) shows one way. A form collects parameters; a button
runs a custom action; the action builds a small `DataCatalog`, adds the inputs as `MemoryDataset`s and runs a `SequentialRunner`
in the web process; then `va.update_targets` refreshes the table. Read it for the wiring of notifications and for its input checks
(`secure_filename`, a duplicate-name test).

It is a demonstration, not a production design. It uses no Kedro project or session, it blocks the request while the pipeline
runs, and it takes no lock, so two users can write the same file. It also imports `UserInput` from a private path. In production,
hand the run to an orchestrator and let the dashboard only read results.

No upstream starter that joins a Kedro project, Kedro-Viz and Vizro was found, and no Vizro skill or MCP tool mentions Kedro
(searched in the versions of section 0.1).

### 8.7 Limits and failure messages
| Symptom | Cause | Fix |
|---|---|---|
| `RuntimeError: Could not find the project configuration file 'pyproject.toml' in …` **[run]** | wrong `project_path`, or not inside a project | give the project root |
| `` ValueError: `catalog_from_project` always runs with `save_on_close=False` `` | you passed `save_on_close` | drop it |
| `DatasetError: No module named '…'. Please install the missing dependencies for …` | any catalog entry whose library is absent | section 8.3 |
| `DatasetError: <name>: Failed while loading data from dataset …` when a page loads or the app starts | the file is not there: the pipeline has not run | run it first; check at start (section 14.4) |
| `KeyError: 'Data source <name> does not exist.'` | not a pandas dataset, or a factory dataset without `pipeline=` | register it by hand |
| Page shows old data | a cache | wait for the timeout, or clear the cache |
| Long log lines at each load | importing Kedro installs its own logging, and `catalog.load` logs at INFO **[run]** | configure Kedro's logging; see the Kedro file |

Also know:
- `catalog_from_project` runs project code: settings, hooks, resolvers. Installed Kedro plugins register their hooks too, so
  telemetry or tracking plugins act in the dashboard's process unless the project's settings switch them off. Credentials come
  from the project's `conf/`, read by the dashboard's process.
- The helper gives no way to pick a dataset version. Write a loader with `catalog.load(name, version=…)` **[run]**.
- Each generated loader has one defaulted argument, `dataset_name` **[run]**. It is an implementation detail. Never point a
  `Parameter` at `….data_frame.dataset_name`: a client could then load any dataset in the catalog.


## 9. `vizro-ai`

Deprecated. "Version 0.4.2 is the final release; no further development or releases are planned" (`vizro-ai/DEPRECATION.md`);
fixes are not promised, and importing it warns. Do not start new work on it. Upstream names two replacements: the `vizro-e2e-flow`
skills (section 14.2) and `vizro-mcp` (section 10).

Two reasons to remove it where it is found: it puts sample rows of the data into the prompt that goes to the model provider, and
it runs generated code in your process with `exec`, behind a check that upstream itself calls "best-effort". In this repository
`atlas/src/pyforge/atlas/nl/query.py` only probes whether it can be imported, and makes no model call.

## 10. `vizro-mcp`

Source: `vizro_mcp/server.py` and its helpers. The server was not started; its tools were called as plain functions **[run]**.

### 10.1 Start it
The package installs a command `vizro-mcp`. It speaks over standard input and output: `main()` calls `mcp.run()`, whose default
transport is `stdio` **[run]**. Upstream's host configuration is:

```json
{"mcpServers": {"vizro-mcp": {"command": "uvx", "args": ["vizro-mcp"]}}}
```

Where the package is installed, use `"command": "vizro-mcp"` with no arguments, so that the server has the same Vizro version as
your code. The server's name states its Vizro version. A Docker image `mcp/vizro` also exists; local data must then be mounted at
the same path. Upstream says to run it only on your own machine, because it has no authentication.

### 10.2 Tools
| Tool | Arguments (default) | Returns |
|---|---|---|
| `get_vizro_chart_or_dashboard_plan` | `user_plan`: `"chart"` or `"dashboard"`; `user_host`: `"generic_host"` or `"ide"`; `advanced_mode` (`False`) | Instructions as text. Meant to be called first. `advanced_mode=True` only for custom CSS, components or actions |
| `get_model_json_schema` | `model_name`, for example `"Page"` | `model_name`, `json_schema`, `additional_info`. For names removed in 1.0 it returns an empty schema and the new name; for an unknown name, an empty schema and "not found" |
| `get_sample_data_info` | `data_name`: `"iris"`, `"tips"`, `"stocks"`, `"gapminder"` | File name, address, column types |
| `load_and_analyze_data` | `path_or_url`: an **absolute** path or a URL | `valid`, `message`, `df_info` (`df.info()` text and up to five sample rows), `df_metadata`. Reads CSV, JSON, HTML, Excel, ODS, Parquet |
| `validate_dashboard_config` | `dashboard_config` (dict); `data_infos` (list of file metadata); `custom_charts` (list of chart plans); `auto_open` (`True`) | `valid`, `message`, `python_code`, `pycafe_url`, `browser_opened` |
| `validate_chart_code` | `chart_config` (a chart plan), `data_info`, `auto_open` (`True`) | the same shape |

A data info has `file_name`, `file_path_or_url`, `file_location_type` (`"local"` or `"remote"`), `read_function_string` (such as
`"pd.read_csv"`), and optional `column_names_types`. A chart plan has `chart_type`, `chart_name` (snake case), `imports`,
`chart_code`; the code must define `chart_name(data_frame, …)`.

Prompts: `create_starter_dashboard()`, `create_dashboard(file_path_or_url, context)`, `create_vizro_chart(file_path_or_url,
context)`. `context` is optional. There are **no resources** **[run]**.

### 10.3 The intended workflow
1. `get_vizro_chart_or_dashboard_plan` with `advanced_mode=False`.
2. `load_and_analyze_data`, or your own look at the data.
3. `get_model_json_schema` for `Dashboard`, `Page`, `Graph` and each other model you plan to use. Always set a layout.
4. Write the configuration as a dictionary; name frames by `file_name`.
5. `validate_dashboard_config`. On an error, fix it and call again. Validate again after every change.
6. Use the returned Python as it stands.

### 10.4 What the validation does and does not prove
It builds the pydantic models and writes code. From the source of `validate_dashboard_config`:
- It checks field names, types, layouts and ids. `data_infos` and `custom_charts` are required; pass `[]` when there are none.
- It does **not** run `Vizro().build()`. A filter on a column that does not exist, with a target that does not exist, came back as
  valid **[run]**.
- It does **not** run your custom chart code. A chart whose body only raises an error came back as valid **[run]**.
- It does not check that `data_infos` match the frames you name; a frame nobody described came back as valid **[run]**.
- It resets Vizro's managers before and after each call, so do not import and call it inside your own application's process.

After the tool says "valid", still build and render the dashboard yourself (section 12.3).

### 10.5 Live preview and privacy
- "Live preview" is a link to `py.cafe`, a third-party site. It is made only when **every** data source is remote, and with
  `auto_open=True` the server opens your browser on it.
- The link holds the whole program, compressed, in its address. Pass `auto_open=False` for anything that is not public, and do not
  share the link.
- For local files there is no preview; you get code to run.
- `load_and_analyze_data` returns up to five sample rows to the calling model. Use masked files, or give the column types
  yourself.
- It reads data and never writes files. It does not start a dashboard, know about Kedro, or read a catalog. To use it with Kedro,
  export a small sample, or describe the columns, and swap the generated `pd.read_…` lines for registered catalog loaders
  afterwards.

## 11. Running in production

### 11.1 The application object
`Vizro(**kwargs)` creates a Dash application at `app.dash`; its Flask application is `app.dash.server`. The `Vizro` object is
itself a WSGI callable.

`kwargs` go to `dash.Dash`. Four are taken by Vizro and raise `TypeError: … got multiple values for keyword argument` if you pass
them: `title` **[run]** (use `Dashboard.title`), `pages_folder`, `use_pages`, `suppress_callback_exceptions`.

Useful ones, from Dash 4.5.2: `url_base_pathname`, `requests_pathname_prefix`, `routes_pathname_prefix`, `assets_folder`,
`serve_locally`, `external_stylesheets`, `server`, `health_endpoint`, `compress`, `csrf_token_name`, `csrf_header_name`.

### 11.2 Workers and state
- `gunicorn app:app --workers 4 --bind 0.0.0.0:<port>`. Workers share nothing in memory, so use a shared cache backend.
- Every worker builds the dashboard, and so loads the data that filters need. Start-up time and memory grow with the number of
  workers.
- `run()` does three checks that `gunicorn` skips (section 3.6). Section 12.3 replaces them.

### 11.3 Under a path prefix
| Proxy behaviour | Constructor |
|---|---|
| passes `/viz/…` through unchanged | `Vizro(url_base_pathname="/viz/")`, or the environment variable `DASH_URL_BASE_PATHNAME=/viz/` |
| strips `/viz` before forwarding | `Vizro(routes_pathname_prefix="/", requests_pathname_prefix="/viz/")` |

Observed with the test client **[run]**: with `url_base_pathname="/viz/"`, `/viz/` answers 200 and `/` answers 404. With the
second form, `/` answers 200 and the HTML refers to `/viz/_dash…`. A prefix begins and ends with a slash. Internal `href`s and the
logo follow the prefix (`dash.get_relative_path`).

### 11.4 Several dashboards, and other web frameworks
- **One process, one dashboard.** Models, data sources and Dash's page registry are process globals. Building a second dashboard
  in the same process fails with "Path / cannot be used by more than one page" **[run]**; a reset in between breaks the first one.
  Run one process for each dashboard, each with its own prefix.
- **Your own Flask application** can host it: `Vizro(server=flask_app, url_base_pathname="/viz/")`; other routes keep working
  **[run]**.
- **Inside another Dash application**: not supported. A maintainer's answer (issue 1476, 2026-10-22) is to run Vizro as its own
  application and join them at the deployment or routing layer.
- **Django or an ASGI host**: upstream says nothing. The supported shape is a separate process behind the reverse proxy at a
  prefix. Wrapping the WSGI object in an ASGI adapter is **unverified**, as is Dash 4.5's `backend="fastapi"`: Vizro attaches
  Flask-Caching to `app.dash.server`, which expects Flask.
- In this repository nothing mounts Vizro in the web host, and a test asserts so
  (`src/platform/tests/test_host_board_row_isolation.py:test_atlas_vizro_cli_is_not_mounted_on_host_urlconf`).

### 11.5 Sign-in and permissions
Vizro has none. There is no user object, no role and no check. A maintainer's words on issue 1157: authentication "generally lives
at the Flask/Dash layer that Vizro builds on". So:
- put sign-in in the proxy, or in Flask with `@app.dash.server.before_request`;
- remember that hiding a control (`visible=False`), a page or an option hides nothing from someone who posts to
  `/_dash-update-component`;
- `/_dash-layout` and `/_dash-dependencies` describe the application to anyone who can reach it;
- filter rows by user in the loader on the server, never with a `Filter`;
- a shared cache must not mix users (section 6.4).

### 11.6 Headers, iframes and offline use
- The response carries only `Content-Type` and `Content-Length` **[run]**. No frame, content-security or transport header is set,
  so any site can put the dashboard in an iframe. Set `Content-Security-Policy: frame-ancestors …` in the proxy, or in a function
  registered with `@app.dash.server.after_request`.
- A strict script policy needs the hashes of Dash's inline scripts: `app.dash.csp_hashes()`, called after `build` **[run]**.
- Session storage and cookies in a third-party iframe follow the browser's rules: **unverified**. `Card` and `Button` links use
  `target="_top"`, so they leave the frame.
- All CSS, JavaScript and fonts are served locally by default. `serve_locally=False` moves them to the jsDelivr CDN. Charts of
  type geo or map can still fetch from third parties at run time;
  `atlas/src/pyforge/atlas/dashboard/static_export.py:THIRD_PARTY_TRACE_TYPES` lists them.

### 11.7 Assets
- The folder is `assets/` next to the application; change it with `Vizro(assets_folder=…)`. Files are served after Vizro's own, so
  your CSS wins.
- Recognised names: `favicon.ico`; `logo.<ext>`; or both `logo_dark` and `logo_light`; `app.<ext>` for the preview image. A single
  `logo` together with the pair, or only one of the pair, is an error.
- Style by id (`#chart_id`) or by page (`#page_id`). Upstream does not count visual changes as breaking, so check custom CSS after
  each upgrade.
- Only Chrome is officially supported (`docs/explanation/faq`).

### 11.8 Getting a page or chart out as a file
| Need | Way |
|---|---|
| The data | `va.export_data` |
| One chart, by hand | the toolbar button for PNG in the chart |
| One chart, by code | `chart_function(df).write_html("chart.html")`; `write_image` needs `kaleido` |
| A page or dashboard as HTML or PDF | not built in; a maintainer confirmed it on issue 587 and offered a `write_html` recipe page by page |
| This repository's boards | `atlas/src/pyforge/atlas/dashboard/static_export.py` renders the same `Dashboard` object to static pages with one local copy of plotly.js |
| A picture of a page | a headless browser screenshot (section 12.5) |

### 11.9 Performance
Aggregate upstream. Cache. Share one source between the figures of a page, because it is loaded once. Prefer one page for each
question over one page with twenty charts, since every figure on the page is computed when it opens, tabs included. Limit table
rows. Watch the number of chained actions: each is one request. Set enough workers or threads for parallel callbacks.

## 12. Testing

### 12.1 Reset between tests
Upstream's own fixture (`vizro-core/tests/conftest.py`):

```python
import pytest
from vizro import Vizro

@pytest.fixture(autouse=True)
def reset_managers():
    Vizro._reset()
    yield
    Vizro._reset()
```

`_reset` clears the data manager (and its cache setting), the model manager, Dash's callback lists and the page registry
(`vizro/_vizro.py:Vizro._reset`). It does not undo `add_type`, the Plotly default template, or an external cache.

**A trap [run].** After a test client asks for `/_dash-layout`, Dash remembers that application in a context variable. The next
`Vizro().build()` in the same context then fails with `AttributeError: assets_folder`. Run such requests in a copied context,
`contextvars.copy_context().run(client.get, "/_dash-layout")`, or in another process.

### 12.2 Unit tests of the pieces
Test the loader and the chart function without a dashboard. A `graph` function called with a frame returns the figure, so assert
on `figure.data[0].x`. For the other modes call `my_card.__wrapped__(frame)` or `my_card(frame)()`. Also test: an empty frame,
nulls, one row, an unknown parameter value.

### 12.3 Validate without a server
This catches almost everything in section 13. Every step was observed here **[run]**.

```python
from vizro import Vizro
from vizro.managers import model_manager
from vizro.managers._model_manager import FIGURE_MODELS

def check(dashboard):
    app = Vizro().build(dashboard)                       # targets, selectors, column types, ids
    client = app.dash.server.test_client()
    for page in dashboard.pages:
        assert client.get(page.path).status_code == 200  # routing
    for model in model_manager._get_models(FIGURE_MODELS, dashboard):
        model()                                          # loads the data and runs the chart function
    return app
```

- The last loop matters most. It finds missing data sources, wrong column names in charts and loaders that need arguments, none of
  which `build` or a page request reveals.
- If the application has a URL prefix, put it before `page.path`.
- It uses each figure's configured arguments and no filters. It does not prove that a `Parameter` target exists; section 12.4
  does.
- `FIGURE_MODELS` and `_get_models` are private; pin the version.
- Turn `UserWarning` into an error here: it reports a URL control without an id, a dropped sync, a hidden tooltip and a misaligned
  title.

Also assert on the dashboard object: page ids and titles, the models on each page, that every control has an id, that a declared
filter column exists in the loader's output. `atlas/tests/integration/dashboard/` does this for 34 pages with no server (the
`dashboard-dryrun` task).

### 12.4 Open a page without a browser
This posts the same request that the browser sends when a page opens, with each control at its default value **[run]**. It proves
what section 12.3 cannot: that default filters leave rows, and that every parameter target exists.

```python
import contextvars
import json
def first_values(app, page):
    """The value each control of the page has when the page is first drawn."""
    found = {}
    def walk(node):
        if isinstance(node, (list, tuple)):
            for item in node:
                walk(item)
            return
        fields = (getattr(node, "to_plotly_json", lambda: None)() or {}).get("props")
        if not fields:
            return
        if isinstance(fields.get("id"), str) and "value" in fields:
            found[fields["id"]] = fields["value"]
        walk(fields.get("children"))
    with app.dash.server.test_request_context("/"):
        walk(page.build())
    return found

def open_page(app, page):
    """Post the page-load callback for one page and return its outputs, or None when the page has none."""
    client = app.dash.server.test_client()
    def ask(method, *args, **kwargs):
        return contextvars.copy_context().run(method, *args, **kwargs)
    name = f"__on_page_load_action_{page.id}"
    call = next((c for c in ask(client.get, "/_dash-dependencies").get_json()
                 if f"{name}_finished" in c["output"] and not c["clientside_function"]), None)
    if call is None:
        return None
    values = first_values(app, page)
    outputs = [ref.rsplit(".", 1) for ref in call["output"].strip(".").split("...")]
    body = json.dumps({
        "output": call["output"], "outputs": [{"id": i, "property": p} for i, p in outputs],
        "inputs": [{**call["inputs"][0], "value": 1}], "changedPropIds": [f"{name}_guarded_trigger.data"],
        "state": [{**s, "value": values.get(s["id"])} for s in call["state"]],
    }, default=str)
    answer = ask(client.post, "/_dash-update-component", data=body, content_type="application/json")
    assert answer.status_code == 200
    return answer.get_json()["response"]
```

- The answer is keyed by component id. Assert that `"vizro-notifications" not in answer`, and look at
  `answer["chart_id"]["figure"]["data"]`.
- When a data loader raises, the answer is still 200. It holds `vizro-notifications` with one `sendNotifications` entry
  (`className` `alert-error`, text "Updating figures failed."), and the figure's id is absent **[run]**. The session that
  moved this repository's atlas environments measured the same on pandas 3.0.6.
- A parameter on an argument that does not exist gave an answer with only the notification **[run]**; the build had accepted it.
- The helper sends each control's value as the page first draws it (`first_values`), which is what the browser sends
  **[run]**. The session that moved this repository's atlas environments reported that a request with no value for
  a range filter fails a healthy page (`TypeError: 'NoneType' object is not iterable`); a plain numeric filter did
  not show it here.
- It relies on private ids (`__on_page_load_action_<page id>`), so pin the version. A page whose `actions` you set yourself has no
  such call, and neither has a page with no figure and no dynamic filter (`vizro/models/_page.py` attaches the action
  only when it has targets): the helper returns `None` for both **[run]**.

### 12.5 Browser tests
Use Playwright. The pattern of `atlas/tests/integration/dashboard/test_dashboard_e2e.py`:
1. Start the server in a **spawned** process, not a forked one: a fork inherits the test process's Vizro state.
2. Use a free port, `debug=False`, `use_reloader=False`.
3. Wait until the port accepts connections; the whole dashboard is built first.
4. Wait for the figure, not only for the page. A grid is ready when `.ag-root-wrapper` appears inside `#<grid id>`; the repository
   allows 60 seconds on a loaded machine.
5. Take screenshots in both themes.

Element ids to use: a graph is `#<id>`; a table wrapper `#<id>`; a `Figure` `#<id>`; a card's text `#<id>-text`; a filter's
wrapper `#<filter id>`; the selector itself has its own id, so set `selector=vm.Dropdown(id="region_dropdown")` when a test must
reach it. The controls panel is `#control-panel`, the content `#page-components`.

Upstream tests with Dash's tools: `dash_duo.start_server(Vizro(...).build(dashboard).dash)` and `assert dash_duo.get_logs() == []`
(`vizro-core/tests/integration/test_examples.py`). That needs `dash[testing]` and Selenium.

### 12.6 What to assert about failures
- **A failing chart, filter, parameter or page load answers 200, not 500 [run].** The page shows a notification with "Updating
  figures failed." and the figures stay as they were. A test that only looks for 500s passes on a broken page, and upstream's own
  build skill still tells you to look for 500s.
- So assert that no element with class `alert-error` is shown, and that the server log has no "Action failed".
- One bad figure stops the whole refresh: with one broken chart on a page of two, neither was updated **[run]**.
- Check that the figure has data: a chart that draws nothing is not an error.
- Click every component that has `actions`.

## 13. Failure catalogue

Messages are shortened with "…". All those marked **[run]** were produced here.

### 13.1 While creating models
Pydantic wraps these in a `ValidationError`.

| Message | Cause | Fix |
|---|---|---|
| `Model with id=… already exists. Models must have a unique id across the whole dashboard.` **[run]** | the same id twice, or a rebuild without a reset | rename; call `Vizro._reset()` before rebuilding |
| `Path … cannot be used by more than one page.` **[run]** | equal titles, ids or paths; a second dashboard in the process | set `id` or `path`; one dashboard for each process |
| `Extra inputs are not permitted` **[run]** | misspelt field, or an old one such as `Action(inputs=…)` | check section 4 |
| `module 'vizro.models' has no attribute 'AgGrid'`, `'RangeSlider'`, `'Layout'`; `module 'vizro.actions' has no attribute 'set_control'` **[run]** | code for 0.1.x | section 2 |
| `Input tag '…' found using 'type' does not match any of the expected tags` **[run]** | wrong `type`, or a custom component without `add_type` | correct it, or call `add_type` first |
| `Unable to extract tag using discriminator 'type'` **[run]** | no `type` in a dictionary: component, layout, action or control | add it |
| ``A callable of mode `graph` has been provided. Please wrap it inside `vm.Graph(figure=...)`.`` **[run]** | a chart put straight into `components` | wrap it |
| `Invalid CapturedCallable. Supply a function imported from vizro.plotly.express or defined with decorator @capture('graph').` **[run]** | a figure from plain `plotly.express` or `go.Figure()` | import Vizro's `px`, or use `@capture` |
| `CapturedCallable was defined with @capture('figure') rather than @capture('ag_grid')` **[run]** | a function of one mode in another mode's model | use the matching model |
| `KeyError: 'table'` when a module is imported **[run]** | `@capture("table")` | `@capture("ag_grid")` |
| `Invalid CapturedCallable. Supply a function imported from vizro.actions or defined with decorator @capture('action').` **[run]** | a built-in action inside `vm.Action` | pass it to `actions=` directly |
| `… must have data_frame argument to use capture('…').` **[run]** | the parameter has another name | rename it to `data_frame` |
| `… must supply a value to data_frame argument.` **[run]** | the function was called without data | pass a frame or a name |
| `Invalid parameter args. CapturedCallable does not accept functions with positional-only or variadic positional parameters` **[run]** | `*args` in the function | remove it |
| `Failed to import function '…' from any of the attempted paths` **[run]** | wrong `_target_` | use a built-in name or a full import path |
| `CapturedCallable object must contain the key '_target_'` **[run]** | missing key, or the dictionary was validated before | add it; validate a copy |
| `Number of page and grid components need to be the same.` **[run]** | `grid` and `components` disagree | count again |
| `Grid must contain consecutive integers starting from 0.` / `All rows must be of same length.` / `Grid areas must be rectangular and not overlap!` **[run]** | bad grid | section 4.2 |
| `Invalid target …. Targets must be supplied in the form <target_component>.<target_argument>` **[run]** | a `Parameter` target with `.figure.` in it; with no dot, the same text appears while building | `id.argument` |
| `'data_frame' target must be supplied in the form <target_component>.data_frame.<dynamic_data_argument>` **[run]** | missing or nested argument | one argument name |
| `Duplicate parameter targets … found.` **[run]** | two parameters set one argument | keep one |
| ``Card cannot have both `href` and `actions` defined.`` **[run]** | both given | choose one; the same for `Button` |
| `` `Container` must have a `title` explicitly set when used inside `Tabs`. `` / ``… when `collapsed` is not None.`` **[run]** | no title | add one |
| `Unknown page ID or title … provided to argument 'pages'.` **[run]** | navigation names a missing page, or was built before the pages | create pages first |
| `Please provide a valid value from options.` **[run]** | `value` is not an option | fix it |
| `Please set multi=True if providing a list of default values.` **[run]** | a list for a single choice | `multi=True`, or one value |
| `Please set range=True if providing a list of values.` / `Please set range=False if providing a single value.` **[run]** | `Slider` or picker: `value` and `range` disagree | match them |
| `A single-select Cascader with full_path=True expects a full root-to-leaf path …, not a bare leaf.` **[run]** | a leaf value in path mode | give the path, or `full_path=False` |
| `Cascader options must not contain duplicate leaf values` **[run]** | leaf mode with repeated leaves | `full_path=True` |
| `Ambiguous page reference '…'` **[run]** | navigation by a title that two pages share | use the id |

### 13.2 While building
| Message | Cause | Fix |
|---|---|---|
| `Selected column … not found in any dataframe for …` **[run]** | no figure has the column | correct the name; check the loader's columns |
| `Selected column … not found in dataframe for …` **[run]** | an explicit target lacks it | remove the target |
| `Selected column … does not contain anything in any dataframe for …` **[run]** | empty data: often the pipeline has not run | run it; or leave the filter out while the frame is empty |
| `Inconsistent types detected in column …` **[run]** | targets hold the column in different types | convert in the loader |
| `Chosen selector … is not compatible with … column '…'.` **[run]** | wrong selector for the type | section 4.6 |
| `Target … not found within the …. A target must be a component on …, or the id of another Filter or Parameter` **[run]** | wrong id, or a target outside the container | fix the id; move the control |
| `Control '…' cannot target itself.` / `Parameter '…' must have at least one target in the form …` **[run]** | wrong sync targets | section 7.6 |
| `Control … should be defined within Page.controls or Container.controls.` **[run]** | a control created but never placed | place it, or delete it |
| `dropdown requires the argument 'options' when used within Parameter.` / `slider requires the arguments 'min' and 'max' …` **[run]** | a parameter's selector is incomplete | add them |
| `… missing 1 required positional argument: …` **[run]** | a loader without defaults | add defaults |
| `KeyError: 'Data source … does not exist.'` **[run]** | not registered; a wrong name; or `_reset()` ran after registering | register before the build |
| `Data source … must be a pandas DataFrame or function that returns a pandas DataFrame.` **[run]** | you registered something else, such as a Polars frame | convert it, or register a function |
| `Static data that is a pandas.DataFrame itself does not support timeout` **[run]** | `timeout` on a frame | register a function |
| ``Model with ID … used as a `control` in `set_controls` action not found in the dashboard.`` **[run]** | wrong control id | fix it |
| `` `set_controls` triggered by `Graph` model … requires a `value` `` **[run]** | `value` left out | give a column or a position |
| `` `set_controls` cannot target control … because its Cascader selector uses full_path=True. `` **[run]** | path mode | `full_path=False` |
| ``… this action can only be used with models that support it`` **[run]** | `set_controls` on a `Page` or another model that cannot source it | section 7.3 |
| `update_targets action targets … are not valid targets on the page.` **[run]** | wrong id | fix it |
| `targets … are not valid figures on the page.` **[run]** | `export_data` with a wrong id | fix it |
| `You must install either openpyxl or xlsxwriter to export to xlsx format.` **[run]** | missing library | install one, or use `csv` |
| `Model with ID … not found. Provide a valid component ID.` **[run]** | wrong id in an action's `outputs` or arguments | fix it |
| `Model with ID '…' does not have implicit input properties defined.` **[run]** | a model that cannot be an input by its bare id | name the property (section 7.3) |
| `Input should be a valid string` for `dict[str,str]` **[run]** | a plain value passed to a custom action | close over it |
| `CapturedCallable with id=… has an id that is already in use` **[run]** | an inner grid id clashes | rename it |
| ``Cannot provide `logo` together with both `logo_dark` and `logo_light`.`` | conflicting files in `assets/` | keep one form |
| `AttributeError: assets_folder` **[run]** | `_reset()` between `Vizro()` and `build`, or section 12.1's trap | order the calls; isolate the request |

### 13.3 While running
| Symptom | Cause | Fix |
|---|---|---|
| Figures stay empty with "Updating figures failed." **[run]** | a chart function or loader raised; one is enough to stop the page's whole refresh | read the server log; run the loop of section 12.3 |
| Figures stay empty with no message | `Page.actions` is set without `va.update_targets()` | section 4.1 |
| `KeyError: 'Data source … does not exist.'` in the browser only | a page without filters does not load data at build time | register it |
| ``Couldn't find value … in trigger for `set_controls` action.`` **[run]** | the column is not in `custom_data`, or not in the table | add `custom_data`; fix `value` |
| `… has changed type from … to …. A filtered column cannot change type while the dashboard is running.` | the loader's schema drifts | fix types in the loader |
| `Dashboard contains models with undefined CapturedCallable's` | validated with `allow_undefined_captured_callable`, then run | define the functions and build again |
| `Action function has returned a value but the action has no defined outputs.` | outputs missing, or a misspelt notification key | add `outputs`, or fix the key |
| `Keys of action's returned value … do not match …` / `Number of action's returned elements …` | shape mismatch | section 7.5 |
| `Cache does not have Vizro app attached and so is not operational.` | the cache was set after `Vizro()` | set it before |
| `` `SimpleCache` is designed to support only single process environments `` | `run(processes=2)` or more | another backend |
| `… modifies global state. Doing this after the dashboard has been built will not work reliably` | registering data or models after `run()` began | register first |
| Rows missing on first load | nulls in a filtered column, or a `Switch` at `False` | section 1.7 |
| Blank page on a fresh install | `dash-mantine-components` 3 with `vizro` 1.0.0 | 1.0.1, or cap it below 3 |

## 14. Autonomous playbook

### 14.1 Inputs
A question to answer; a Kedro catalog (or files); an environment with the versions of section 0.1.

### 14.2 Upstream's two-phase flow
`vizro-e2e-flow` is a plugin with six skills. Two are workflows and four are references that they load. This is what the skills
themselves define (`e2e/skills/`).

**Phase 1, `dashboard-design`**: three steps, in order; none may be skipped, though a small dashboard may shorten them. Each step
writes a file in `spec/` at the project root and asks the user to agree before the next.

| Step | File | Holds |
|---|---|---|
| 1. Requirements | `spec/1_information_architecture.md` | name and purpose; pages, each with the question it answers and three to five KPIs; data sources; decisions with reasons |
| 2. Layout and interactions | `spec/2_interaction_ux.md` | for each page: layout type, grid, containers, filter placement; an optional interactions list (type, trigger, source value, control id, targets, visibility); one text wireframe for each page; decisions |
| 3. Visual design | `spec/3_visual_design.md` | each chart's type and whether it needs custom code; KPI cards with column and format; decisions. No colour section unless the user asked for colours |

**Phase 2, `dashboard-build`**: needs those three files, or the user's word to go without them.

| Step | File | Holds |
|---|---|---|
| 1. Build | `spec/4_implementation.md` | application file, data sources, deviations from the spec with reasons, custom charts |
| 2. Test | `spec/5_test_report.md` | launch, navigation, console, screenshots, outcome |

Its rules worth copying: read each model's schema before use; start from the example application; run two checkers, for hard-coded
colours and for raw data in bar and line charts; walk every page and click every action in **one** pass, collect all errors, fix
them together, restart once, walk again.

The specs are **Markdown** files made from templates in each skill's `assets/`. They were YAML up to 0.1.6.

Install, as upstream documents it: `/plugin marketplace add mckinsey/vizro`, then `/plugin install
vizro-e2e-flow@vizro-marketplace`. It also starts a Playwright MCP server through `npx`. The marketplace file names five skills
and leaves out `wiring-vizro-actions`; the README promises six. Check that it arrived.

Three statements in the skills do not match `vizro` 1.0.1 **[run]**: that a control on another page needs `show_in_url=True`; that
a filter without `targets` raises for frames that lack the column; and that failed callbacks answer 500.

### 14.3 From catalog to a reviewed dashboard
1. **Check the environment** (section 1.1) and read section 1.7.
2. **Read the catalog.** List datasets and types. Mark which are pandas (section 8.3), which layer they belong to, and who writes
   them. Prefer reporting outputs; never read raw layers from a dashboard.
3. **Profile each candidate** offline: rows, columns, types, nulls, distinct values, smallest and largest dates. Write down the
   grain: "one row for each …".
4. **Write the design**: audience, questions, pages. One question for each page; upstream advises five to nine main metrics at
   most.
5. **Close gaps in the pipeline, not in the dashboard.** If a page needs an aggregate that no dataset has, add a Kedro node that
   writes one.
6. **Choose charts**: bars to compare, lines for time, histogram or box for spread, scatter for relation, KPI card for one number,
   grid for detail.
7. **Choose controls.** A `Filter` when rows should go away; a `Parameter` when the chart should change; a data parameter when
   less data should be loaded. Leave the selector to Vizro unless section 1.7 or a small list of options says otherwise.
8. **Write the code**: loaders, chart functions, pages, application, in separate modules. Explicit ids everywhere.
9. **Validate without a server** (sections 12.3 and 12.4), with `UserWarning` as an error.
10. **Unit tests** for loaders and chart functions.
11. **Render headless** and take one screenshot for each page and theme (section 12.5). Look at them: squeezed charts, cut labels,
    empty charts, unreadable hover text.
12. **Exercise every control and action** once in the browser.
13. **Compare numbers.** Compute each KPI from the dataset on your own and compare it with the page.
14. **Hand over**: the design file, the code, the tests, the screenshots, and a list of assumptions.

### 14.4 Start-up check for a deployed dashboard
Before serving, load each registered source once; check that it has rows and the columns the pages need; check the age of the
file. Fail the start with a clear message, or show a page that says the pipeline has not run. Without this, a page with a filter
stops the whole application (section 13.2), and a page without one fails quietly for the user.

### 14.5 Stop and ask a person when
- the meaning of a metric, or the grain of a dataset, is not written down;
- two sources disagree on the same number;
- data is personal, confidential or licensed, and the audience is not named;
- the dashboard would start a pipeline, write data, or trigger work outside itself;
- sign-in, roles or public exposure are involved;
- a tool would send data or code outside: `vizro-ai`, a preview link of `vizro-mcp`, any hosted model;
- a requirement needs something Vizro does not have: pages at run time, embedding in another Dash application, PDF reports,
  permissions for each row.

## 15. Gaps

The checks behind this page ran with `pandas` 2.3.3. This repository's `pyforge-atlas` environment holds `pandas` 3.0.6, so
behaviour that depends on pandas (filters on column types, null handling, the datasets the Kedro helper loads) is
unverified on pandas 3.

1. No server and no browser were used. What a page looks like, the timing of clientside callbacks, drill-through navigation and
   the restoring of controls from the address were read in the source, not seen.
2. Whether a control keeps a changed value when the user leaves a page and comes back: the sources disagree (section 4.8).
3. `vizro-mcp` was not started; its tools were called as functions, with `auto_open=False` and local data only, so the preview
   link was not made.
4. Vizro with Dash's `backend="fastapi"` or `"quart"`, behind an ASGI adapter, or mounted in Django.
5. Browser storage and cookies when the dashboard sits in a third-party iframe.
6. Whether one Kedro catalog object is safe under several threads. The integration's `release` then `load` is not atomic.
7. `geopandas` datasets through `datasets_from_catalog`: matched by the rule, not run.
8. Shared caches: `FileSystemCache` was only configured, and `RedisCache` not tried; several worker processes were not run.
9. The exact content-security policy that Dash, AG Grid and Plotly need together.
10. Whether upstream will publish another core release, and when. The repository's version is `1.0.2.dev0`.
11. `vizro-experimental`, the components compendium, the cheat sheet, the quickstart and the CSS files were not read.

## 16. How to refresh this snapshot

1. Find the newest versions on conda-forge and solve them together in a scratch environment. Compare with section 0.1.
2. List releases: `gh release list -R mckinsey/vizro --limit 60`. Core tags are bare (`1.0.1`); the others are prefixed.
3. Read the notes: `gh release view <tag> -R mckinsey/vizro`.
4. Read the migration page and the page for agents: `gh api
   "repos/mckinsey/vizro/contents/vizro-core/docs/pages/API-reference/migration.md?ref=<tag>"`, and `…/pages/for-llms.md`.
5. Compare the package trees of the old and the new version: `models`, `actions`, `managers`, `integrations/kedro`, and
   `vizro_mcp`. Dump every model's fields again.
6. Run the checks marked **[run]** again: the messages in 13, the lifecycle counts in 3.6, the table in 7.3, the Kedro cases in 8,
   the tools in 10 and the prefixes in 11.3.
7. Check the status again (section 0.2), then rewrite the sections the release changes, for the new version, and move
   what broke for older code into the section on coming from 0.1.x. Do not add an addendum beside the body.

Machine-readable documentation; the first three were opened on 2026-12-24:

| What | Address |
|---|---|
| Index | `https://vizro.readthedocs.io/en/stable/llms.txt` |
| "Vizro for LLMs", one page | `https://vizro.readthedocs.io/en/stable/pages/for-llms.md` |
| Full bundle (about 840,000 characters, without the API reference) | `https://vizro.readthedocs.io/en/stable/llms-full.txt` |
| Any page as Markdown | drop the last `/` and add `.md` |
| One model's reference | `https://vizro.readthedocs.io/en/stable/pages/API-reference/models/graph.md`, and so on (listed in the index; not opened) |
| JSON schema of a release | `vizro-core/schemas/<version>.json` in the repository |

`stable` always describes the newest release, so check that it is still the version of this page. The index for `vizro-mcp` is
`https://vizro.readthedocs.io/projects/vizro-mcp/llms.txt` (named in the index; not opened).

## 17. Leads checked

An overview from outside upstream was treated as a list of leads. Each was checked against source.

| Lead | Verdict | What settles it |
|---|---|---|
| `Table` with a `dash_ag_grid` figure replaces a removed `AgGrid` | Confirmed **[run]**. `AgGrid` went in 1.0.0 | `vizro/models/__init__.py`; `vizro/models/_components/table.py` |
| `Slider(range=True)` replaces `RangeSlider` | Confirmed **[run]**. `RangeSlider` went in 1.0.0 | `vizro/models/_components/form/slider.py` |
| `set_controls` replaces `set_control` | Confirmed **[run]**. The argument is now `controls`: one id or a list. `set_control` went in 1.0.0 | `vizro/actions/_set_controls.py` |
| `vizro-ai` is deprecated, final release 0.4.2, replaced by Vizro-MCP | Confirmed, but incomplete: upstream names **two** replacements, `vizro-e2e-flow` and `vizro-mcp` | `vizro-ai/DEPRECATION.md` |
| Vizro-MCP has a tool `get_model_json_schema` | Confirmed | `vizro_mcp/server.py` **[run]** |
| Vizro-MCP gives live previews | Partly. A link to a third-party site, and only when all data is remote | same file, `validate_dashboard_config` |
| Vizro-MCP binds real data from local paths or URLs | Confirmed for absolute paths and URLs, six file kinds. It writes `pd.read_…` lines; it knows nothing of Kedro | same file; `_utils/utils.py` |
| Vizro-MCP prevents broken code through schema checks | Partly. It checks the models, but never builds the dashboard or runs chart code **[run]** | section 10.4 |
| Skills `dashboard-design` and `dashboard-build` exist in `vizro-e2e-flow` | Confirmed, with four more reference skills | `e2e/skills/` |
| `dashboard-design` has three steps before any Python | Confirmed | its `SKILL.md` |
| The specs are YAML files | **Wrong since 0.1.7** (2026-06-02): they are Markdown | `vizro-e2e-flow/CHANGELOG.md`; the templates in `assets/` |
| Install with `npx skills add https://github.com/mckinsey/vizro --skill dashboard-design-mckinsey` | **Not supported by upstream's own files.** The skill's name is `dashboard-design`; a search of the repository found neither the `-mckinsey` name nor an `npx skills` line. Upstream documents the plugin marketplace. Whether some outside index offers that name is unverified | `vizro-e2e-flow/README.md`; a code search on 2026-12-24 |
| A "Vizro for LLMs" page and `llms.txt` exist | Confirmed, plus `llms-full.txt` | section 16; the pages were opened |
| `pip install vizro[kedro]` needs `kedro>=0.19` | Partly: the floor is `kedro>=0.19.9` | `vizro-1.0.1.dist-info/METADATA` |
| `catalog_from_project(project_path, **kwargs)`, `pipelines_from_project(project_path)`, `datasets_from_catalog(catalog, pipeline=…)` | Confirmed. The paths are optional, and `pipeline` is keyword-only | `vizro/integrations/kedro/_data_manager.py`; **[run]** |
| Catalog data refreshes when pipelines run again, without a restart | Confirmed for data **[run]**; not for schema, new datasets or new pages; a cache delays it | section 8.4 |
| Supported dataset types | Pandas only, by a text match on the type name | section 8.3 |
| Four configuration syntaxes: pydantic, Python dict, YAML, JSON | Confirmed. The last three need explicit `type` keys, and cannot define custom classes | `docs/user-guides/dashboard`; section 3.2 |

