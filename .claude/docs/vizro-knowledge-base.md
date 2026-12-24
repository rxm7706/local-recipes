# Vizro knowledge base (`vizro` 0.1.60 installed, 1.0.1 newest; `vizro-ai`, `vizro-mcp`, `vizro-e2e-flow`)

Captured 2026-12-24 from the installed packages and upstream's primary sources (section 0.3 lists each), on the operator's request for a
knowledge base that lets an AI coding agent build, test, embed and operate Vizro dashboards with little human help, above all dashboards fed by
Kedro pipelines.

Two versions of `vizro` matter, and they do not accept the same code:
- **Installed**: `vizro` 0.1.60 (released 2026-07-30). This is what the `pyforge-atlas` environment runs.
- **Newest upstream**: `vizro` 1.0.1 (released 2026-11-24). It was read, never run.

Agents: read section 1 first, and settle your version with section 1.1 before you write a line. For an error message go to section 13. For a task
from start to finish go to section 14. To plan the upgrade read section 2.

This is a dated snapshot. A later release gets a dated addendum (section 16); the body is not rewritten.

Scope: Vizro, its Kedro integration and its agent tooling. The siblings beside this file cover the rest: the Kedro framework
(`kedro-knowledge-base.md`), Kedro's ecosystem and agent tooling (`kedro-ecosystem-knowledge-base.md`), and Kedro-Viz (its own file).

## 0. Versions, status, sources and marks

### 0.1 Versions
| Package | Installed here | In the lock file | Newest upstream |
|---|---|---|---|
| `vizro` | 0.1.60, in `pyforge-atlas` and `pyforge-foundry-full` | 0.1.60 for the atlas, container and foundry environments; 1.0.1 for `local-recipes` | 1.0.1 (2026-11-24) |
| `vizro-dash-components` | 0.3.1, same two environments | 0.3.1; 0.3.0 for `local-recipes` | 0.3.1 (2026-10-20) |
| `vizro-ai` | in no environment present at capture | 0.4.2, `local-recipes` only | 0.4.2 (2026-08-10), the final release |
| `vizro-mcp` | in no environment present at capture | 0.1.5, `local-recipes` only | 0.1.5 (2026-10-21) |
| `vizro-e2e-flow` | in no environment present at capture | 0.1.7, `local-recipes` only | 0.1.9 (2026-12-04) |
| `vizro-experimental` | no | not locked | 0.1.1 (2026-10-21) |

Installed beside Vizro in `pyforge-atlas`: Python 3.14.10, Dash 4.5.2, Plotly 7.1.0, pydantic 2.13.5, Flask 3.1.3, Flask-Caching 2.5.1,
dash-ag-grid 35.3.0, dash-bootstrap-components 2.0.4, dash-mantine-components 2.8.1, pandas 3.0.6, kedro 1.6.0, kedro-datasets 9.6.0, Playwright
1.66.1. Not installed there: `openpyxl`, `xlsxwriter`, `kaleido`, `selenium`, `gunicorn`.

Three traps follow from that table:
- **The lock holds two Vizro lines.** Code that is right in `local-recipes` (1.0.1) fails in `pyforge-atlas` (0.1.60), and the reverse.
- **The locked agent skills are one step behind the locked library.** `vizro-e2e-flow` 0.1.7 teaches the names of 0.1.60 (`AgGrid`,
  `RangeSlider`, `set_control`), but `local-recipes` locks it beside `vizro` 1.0.1. The skills moved to the 1.0 names in 0.1.8, published as
  0.1.9 (`vizro-e2e-flow/CHANGELOG.md`).
- **`vizro-mcp` 0.1.5 needs `vizro>=1.0.0`** (`vizro-mcp/pyproject.toml` at `vizro-mcp-0.1.5`). The Python it writes uses the 1.0 names, so do
  not paste it into a 0.1.60 environment.

### 0.2 Upstream's development status
| Package | Status, from upstream |
|---|---|
| `vizro` | Semantic versioning; 1.0.0 is the first stable major. On 2026-10-22 a maintainer closing issue 1157 wrote that the team is "reducing active development on the public repo and consolidating into internal tracking". A search for that wording finds 15 issues closed that day. After 1.0.1 the repository shows only continuous-integration work, dependency bumps and one `vizro-e2e-flow` release up to 2026-12-18. The repository is not archived. `README.md` carries no such notice |
| `vizro` security | `SECURITY.md` supports "the latest version" only, so 0.1.60 is outside it |
| `vizro-ai` | Deprecated. "Version 0.4.2 is the final release; no further development or releases are planned" (`vizro-ai/DEPRECATION.md`). Importing it raises a `VizroAIDeprecationWarning` |
| `vizro-mcp`, `vizro-e2e-flow` | The two replacements that `DEPRECATION.md` names |
| `vizro-experimental` | Incubation package; "APIs may change or be removed between releases" |

What this means for planning: treat Vizro as stable and slow. Expect to own gaps (sign-in, embedding, report export) rather than to wait for
them.

### 0.3 What was read
Short names used in citations:
- `vizro/<path>:<symbol>` = the installed 0.1.60 package, `<env>/site-packages/vizro/…`.
- `core@1.0.1/<path>` = `vizro-core/src/vizro/<path>` in the public repository at tag `1.0.1`.
- `docs@1.0.1/<page>` = `vizro-core/docs/pages/<page>.md` at tag `1.0.1`.
- `mcp@0.1.5`, `ai@0.4.2`, `e2e@0.1.9` = those packages at their own tags (`vizro-mcp-0.1.5` and so on).
- `atlas/` = `src/shared/packages/pyforge-atlas/` in this repository.

Note the tag names: core releases are tagged with the bare version (`1.0.1`, `0.1.60`), the sibling packages with a prefixed one
(`vizro-mcp-0.1.5`).

| Source | Extent |
|---|---|
| Installed `vizro` 0.1.60: `_vizro.py`, `managers/`, `integrations/kedro/`, `models/` (base, types, page, dashboard, grid, flex, tooltip, action, containers, graph, tables, cards, buttons, navigation, filter, parameter), `actions/`, `figures/`, `tables/`, `charts/`, `plotly/` | whole |
| Installed `vizro`: the selector files | read whole for `Dropdown` and `Slider`; for the rest every field, validator and raise site, but not every `build` method |
| Installed `vizro/static/` | file list, and `js/models/page.js` in part; CSS not read |
| `core@1.0.1` source | compared with the installed tree file by file; `set_controls`, `update_targets` and `_controls_utils.py` read whole; the other changed files read as differences |
| Release notes 0.1.60 to 1.0.1, and the core changelog back to 0.1.1 | whole for the gap; headings and first lines before it |
| `docs@1.0.1`: migration, "Vizro for LLMs", `llms.txt`, data, Kedro, run and deploy, controls, parameters, page actions, notifications, custom actions, the actions tutorial | whole |
| `docs@1.0.1`: filters, selectors, custom charts, tables, figures and components, layouts, themes, assets, dashboard, pages, containers, schema, FAQ, extensions | prose whole, example code skipped |
| `docs@1.0.1`: card, button, text, tabs, navigation, install, components compendium, cheat sheet, quickstart | not read; the models were read instead |
| `mcp@0.1.5` source | whole |
| `ai@0.4.2` source | the agent, the response models and the safeguard whole; the allow and deny lists in part |
| `e2e@0.1.9` skills | `SKILL.md` files and spec templates whole; long reference files in part |
| The upstream example `vizro-core/examples/kedro-scenario-planner` at `1.0.1` | whole |
| Issues 587, 902, 1157, 1211, 1476 | the maintainers' answers |
| Installed Dash 4.5.2, Flask-Caching 2.5.1, kedro 1.6.0 | only the symbols cited |
| `atlas/src/pyforge/atlas/dashboard/`, its tests, and `src/platform/` | `app.py`, `static_export.py` and the test fixtures in part |

### 0.4 Marks
- **[run]**: also observed on 2026-12-24 with the installed 0.1.60, in process or through Flask's test client. No server was started, no browser
  was opened and no model provider was called. The Python and YAML examples in this file were run the same way on 0.1.60; none was run on 1.0.1.
- **unverified**: could not be checked here. **not stated**: the sources are silent.
- A statement with no mark is a reading of the source cited beside it.

## 1. Operating card for agents

### 1.1 Settle the version first
```bash
<env>/bin/python -c "import vizro; print(vizro.__version__)"
```

Then use one column of this table, never a mixture:

| You want | 0.1.60 (installed) | 0.1.62 (overlap release) | 1.0.0 and later |
|---|---|---|---|
| An AG Grid table | `vm.AgGrid(figure=dash_ag_grid(...))` | either form | `vm.Table(figure=dash_ag_grid(...))` |
| A two-handle slider | `vm.RangeSlider(min=…, max=…)` | either form | `vm.Slider(min=…, max=…, range=True)` |
| Set a control from a click | `va.set_control(control="id", value=…)` | either form | `va.set_controls(controls="id", value=…)` |
| Refresh figures from a button | not available | `va.update_targets()` (from 0.1.61) | `va.update_targets()` |
| Run your own actions on page load | silently ignored | `vm.Page(actions=…)` (from 0.1.61) | `vm.Page(actions=…)` |
| Do nothing when a control changes | silently ignored | `selector=vm.Dropdown(actions=None)` (from 0.1.61) | same |

On 0.1.60 the 1.0 names fail, and loudly **[run]**:
- `vm.Table(figure=dash_ag_grid(df))`: "CapturedCallable was defined with @capture('ag_grid') rather than @capture('table') and so is not
  compatible with the model."
- `vm.Slider(range=True)`: "Extra inputs are not permitted".
- `va.set_controls`: "module 'vizro.actions' has no attribute 'set_controls'".

On 1.0.1 the old names are gone from `vizro.models` and `vizro.actions` (`core@1.0.1/models/__init__.py`, `core@1.0.1/actions/__init__.py`).

Code that must run on both lines can choose once, in one module:

```python
import vizro.actions as va
import vizro.models as vm

GridTable = getattr(vm, "AgGrid", vm.Table)  # 0.1.60: AgGrid; 1.0+: Table

def set_controls(ids: list[str], value):
    if hasattr(va, "set_controls"):
        return [va.set_controls(controls=ids, value=value)]
    return [va.set_control(control=i, value=value) for i in ids]
```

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

It uses only names that both lines have. It is the shape `docs@1.0.1/user-guides/run-deploy` gives for production, because `app` is a WSGI
application.

### 1.3 From a Kedro catalog
Load the catalog with `catalog_from_project`, turn it into loaders with `datasets_from_catalog`, register the ones you need in `data_manager`,
then use the dataset name as the data: `px.bar("orders_by_region", x=…, y=…)`. Only pandas datasets are offered. Section 8.5 is the worked
example; section 8.3 has the trap that stops most first attempts.

### 1.4 From a request in plain words
1. Write down the audience, the questions and the pages before any code (section 14.2; upstream's `dashboard-design` skill does the same).
2. Look at the data: column names, types, null counts, row counts.
3. Write the configuration. In a 1.0 environment `vizro-mcp` can check it (section 10). In 0.1.60, check it in process (section 12.3).
4. Do not reach for `vizro-ai`. It is deprecated, it sends sample rows to the model provider, and it runs generated code in your process (section
   9).

### 1.5 Run it
| Purpose | How | Note |
|---|---|---|
| Development | `app.run(debug=True, port=8050)` | Flask's development server; arguments go to `Dash.run`. Default port 8050 |
| Development with an actions log | the same, on 0.1.60 or later | Debug mode adds a "Vizro logs" panel to the Dash tools |
| Production | `gunicorn app:app --workers 4` | `Vizro` implements WSGI itself (`vizro/_vizro.py:Vizro.__call__`); no `server = app.server` line is needed |
| This repository's dashboard | the `dashboard-serve` task (`scripts/dashboard_serve.py`) | Loopback only by default |

### 1.6 Do and do not
| Do | Do not | Why |
|---|---|---|
| Give every page, figure, control and button an explicit `id` | Rely on generated ids | Generated ids change when the configuration changes; links, tests and targets break |
| Import `vizro.plotly.express as px` | Import `plotly.express` for a figure you give to `vm.Graph` | A plain Plotly figure is refused **[run]** |
| Build one dashboard for each process | Build a second `Vizro()` beside a live first one | The managers and Dash's page registry are process globals (section 11.4) |
| Call `Vizro._reset()` before a rebuild in a test or a notebook | Call it between `Vizro()` and `.build()` | It empties the new app's own configuration; `build` then fails with `AttributeError: assets_folder` **[run]** |
| Set `data_manager.cache` after any reset and before `Vizro()` | Set it after `Vizro()` | The cache is attached to the Flask app in the constructor, and a reset puts back the null cache **[run]** |
| Aggregate in the pipeline, the loader or the chart function | Put business rules in an action or callback | Loaders and chart functions can be tested alone; an action needs a running page |
| Register data that must refresh as a function | Pass the result of the function | `data_manager["x"] = load()` freezes the data for the life of the process |
| Give every argument of a loader a default | Expect the page to supply it first | A `Filter` calls the loader with no arguments while the dashboard is built |
| Treat YAML and JSON configuration as code | Accept configuration from users | `_target_` imports any dotted path (section 3.2) |
| Validate every value that reaches an action or a loader | Trust that it came from the options on screen | A client can post any value; upstream's tutorial says so directly |
| Copy a frame before you change it in a chart function | Change it in place | Two figures on one page can receive the same object **[run]** |

### 1.7 Five defaults that surprise
- **A default filter hides null rows.** All options are selected, but `isin` and `between` are false for a null, so rows with a null in the
  filtered column disappear on first load **[run]** (`vizro/models/_controls/filter.py:_filter_isin`, `:_filter_between`). Fill or label nulls in
  the pipeline.
- **A default filter on a boolean column shows only the `False` rows.** The selector is a `Switch`, whose default value is `False` **[run]**. To
  show every row at first, use `vm.Checklist(options=[{"label": "Yes", "value": True}, {"label": "No", "value": False}])`.
- **A column of dates held as strings gets a dropdown**, not a date picker **[run]**. Convert with `pd.to_datetime` in the loader.
- **A bar chart over raw rows draws one rectangle for each row.** Plotly Express does not aggregate for bar and line charts
  (`e2e@0.1.9/skills/selecting-vizro-charts/SKILL.md`).
- **An empty frame plus a filter stops the build.** `Filter.pre_build` refuses a column with no values **[run]**, so a pipeline that has not run
  yet breaks start-up. `atlas/src/pyforge/atlas/dashboard/app.py:_declared_filter_bundle` shows a guard.

## 2. Version map: 0.1.60 to 1.0.1

Sources: the release notes of 0.1.61, 0.1.62, 1.0.0 and 1.0.1; `docs@1.0.1/API-reference/migration`; and a comparison of the two source trees.

### 2.1 Removed or renamed
| 0.1.60 | 1.0.1 | Deprecated in | Removed in |
|---|---|---|---|
| `vm.AgGrid(figure=dash_ag_grid(…))`, YAML `type: ag_grid` | `vm.Table(figure=dash_ag_grid(…))`, `type: table` | 0.1.62 | 1.0.0 |
| `vm.Table(figure=dash_data_table(…))`, `@capture("table")` | no equivalent; use an AG Grid and `@capture("ag_grid")` | 0.1.62 | 1.0.0 |
| `vm.RangeSlider(…)`, `type: range_slider` | `vm.Slider(range=True, …)`, `type: slider` with `range: true` | 0.1.62 | 1.0.0 |
| `vm.Layout(grid=…)` | `vm.Grid(grid=…)`, which 0.1.60 also has | 0.1.37 | 1.0.0 |
| `va.set_control(control="id", …)` | `va.set_controls(controls="id" or [ids], …)` | 0.1.62 | 1.0.0 |
| `va.filter_interaction(targets=…)` | an explicit `vm.Filter(id=…)` plus `va.set_controls` | 0.1.46 | 1.0.0 |
| `vm.Action(function=f(), inputs=[…])` | `vm.Action(function=f("dropdown_id"))` | 0.1.45 | 1.0.0 |
| `vm.Action(function=f(static=1))` | close over the value, or write it in the function body | 0.1.45 | 1.0.0 |
| `vm.Action(function=va.export_data(…))` | `va.export_data(…)` directly | 0.1.45 | 1.0.0 |
| YAML or JSON action without `type` | `type: action`, `type: export_data` and so on | warned in 0.1.60 | 1.0.0 |
| YAML or JSON layout without `type` | `type: grid` or `type: flex` | warned in 0.1.60 | 1.0.0 |

The deprecation messages in 0.1.60 say "will not exist in Vizro 0.2.0". There was no 0.2.0; the removals shipped in 1.0.0.

### 2.2 Changed behaviour with the same spelling
These do not raise. They are the ones a test must catch.

| Topic | 0.1.60 | Newer | Since |
|---|---|---|---|
| `Cascader.full_path` default | `False`: a value is a bare leaf | `True`: a value is a root-to-leaf path | 1.0.0 |
| `Page.actions` | replaced by the automatic refresh whenever the page has a figure or a dynamic filter **[run]** | respected; `actions=[]` or `None` switches the refresh off | 0.1.61 |
| Selector `actions=[]` or `None` in a `Filter` or `Parameter` | replaced by the default refresh **[run]** | respected: the control no longer refreshes its targets | 0.1.61 |
| `kpi_card_reference` default text | `reference_format="{delta_relative:+.1%} vs. reference ({reference})"` | split in two: `delta_format="{delta_relative:+.1%}"` and `reference_format="vs. reference ({reference})"` | 0.1.61 |
| Negative reference value in a KPI card | `delta_relative` has the wrong sign | fixed | 1.0.0 |
| Built-in action feedback | none | `export_data` and `set_controls` show notifications; a refresh that fails shows "Updating figures failed." | 0.1.61 |
| A chart function that raises | the callback answers HTTP 500 | the callback answers 200, shows an error notification and logs "Action failed" (section 12.5) | 0.1.61 |
| Drill-through to another page | target control needs `show_in_url=True`, or the build raises | not needed | 0.1.61 |
| Filter on `datetime.date` objects, or on date and time strings with a `DateTimePicker` | matches no rows | works | 1.0.0 |
| `DateTimePicker` in a dynamic filter | bounds fixed at build time | the date part refreshes | 0.1.61 |

New in the gap: `va.update_targets`; `va.set_controls` with several ids; controls kept in sync by naming one control in another's `targets`, on
the same page or across pages; `kpi_sparkline_card`; `units` and `size` on KPI cards; Markdown copies of the documentation for agents.

### 2.3 Page structure and element ids
Custom CSS, browser tests and `Dashboard` subclasses depend on these (`vizro/models/_dashboard.py`, `core@1.0.1/models/_dashboard.py`):

| Element | 0.1.60 | 1.0.1 |
|---|---|---|
| Theme state | `#theme-selector` is a `dbc.Switch`; read `value` | `#theme-selector` is a `dcc.Store`; read `data`. The button is `#theme-toggle` |
| Navigation and controls | inside `#nav-control-panel` | inside `#left-side-inner`; there is no `#nav-control-panel` |
| Reset button | text "Reset controls" | text "Reset all", inside `#reset-button-container` |
| Collapse icon | `#collapse-icon`, an arrow | `#collapse-icon`, a panel icon with `role="button"` |

A custom clientside callback with `Input("theme-selector", "value")` must become `Input("theme-selector", "data")`.
`atlas/src/pyforge/atlas/dashboard/app.py:LandmarkDashboard` already handles both navigation containers.

### 2.4 Dependencies
| Requirement | 0.1.60 | 1.0.1 | Effect here |
|---|---|---|---|
| Python | >=3.10 | >=3.11, up to 3.15 | none |
| `dash` | >=4,<5 | >=4,<5 | none |
| `flask-caching` | >=2 | >=2,<2.5 (capped from 0.1.61) | **the installed 2.5.1 is too new**: an upgrade must take 2.4.x |
| `dash-mantine-components` | >=2.0.0 | >=2.0.0,<3 (capped in 1.0.1 to fix a blank page on a fresh install) | 2.8.1 fits |
| `pydantic` | >=2.7.0 | >=2.7.0 | none |
| `plotly` | >=5.24.0 | >=5.24.0 | none |
| `kedro` extra | >=0.19.9 | >=0.19.9 | none |

Upstream's reason for the Flask-Caching cap is a needless warning about the null cache from 2.5.0 on (`vizro-core/pyproject.toml` at `1.0.1`). On
0.1.60 with 2.5.1 that warning is noise, not a fault.

### 2.5 What older examples and model memory get wrong
| Old habit | Now | Changed in |
|---|---|---|
| Pydantic 1 idioms (`Field(regex=…)`, `.dict()`, `class Config`) in custom components | Pydantic 2 | 0.1.32 |
| `catalog.list()`, `KedroDataCatalog` | Kedro 1's `DataCatalog`; Vizro supports both lines | 0.1.49 |
| `catalog_from_project(path)` with a required path | the path is optional inside a project | 0.1.49 |
| A page's id is its title | the id is independent; navigation accepts an id or a title | 0.1.45 |
| `actions=[vm.Action(function=va.export_data())]` | `actions=va.export_data()` | 0.1.45 |
| `Container` always needs a `title` | only inside `Tabs`, or when `collapsed` is set | 0.1.37 |
| Only chart names from `vizro.plotly.express` in YAML `_target_` | any import path | 0.1.42 |
| `vm.Table` is the plain table and `vm.AgGrid` the rich one | in 1.0 `vm.Table` **is** the AG Grid | 1.0.0 |
| Dash 2 or 3 | Dash 4 | 0.1.52 |
| Transparent chart backgrounds | not transparent | 0.1.52 |
| `vizro_ai.VizroAI().plot(df, "…")` | `chart_agent.run_sync(…)`; and the package is deprecated | 0.4.0 of `vizro-ai` |

### 2.6 A safe order for upgrading this repository
1. Move to **0.1.62** first. It is the only release that accepts both spellings, and it warns for each old one
   (`vizro-core/src/vizro/models/_components/table.py` and `…/actions/__init__.py` at tag `0.1.62`). It also needs Flask-Caching below 2.5.
2. Turn `FutureWarning` into an error in the dashboard tests. Rename until they pass.
3. Set `Cascader(full_path=…)` explicitly.
4. Read section 2.2 line by line. Those changes raise nothing.
5. Move to 1.0.x. Run the browser tests, because the page structure changed (section 2.3).

Places in this repository that use names removed in 1.0: `vm.AgGrid` in `atlas/src/pyforge/atlas/dashboard/app.py` and `static_export.py`, and in
six test modules under `atlas/tests/`. No use of `RangeSlider`, `set_control`, `filter_interaction`, `dash_data_table`, `vm.Layout` or a KPI card
was found under `atlas/` or `src/platform/`.

## 3. The model system

### 3.1 What a dashboard is
A dashboard is a tree of pydantic models. `Dashboard` holds `Page`s; a page holds components, controls and a layout. Every model inherits
`VizroBaseModel` (`vizro/models/_base.py:VizroBaseModel`), which sets two rules:
- `extra="forbid"`: an unknown field is an error, so a typing mistake cannot pass silently.
- `validate_assignment=True`: validators also run when you assign a field later.

### 3.2 Four ways to write the same configuration
Upstream documents four syntaxes: pydantic models, Python dictionaries, YAML and JSON (`docs@1.0.1/user-guides/dashboard`). They all end in
`vm.Dashboard(**config)` or `vm.Dashboard.model_validate(config)`.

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
| Give every component, control, selector, layout and action a `type` | 0.1.60 warns when a layout or an action has none; 1.0 refuses | `vizro/models/types.py:_get_layout_discriminator` |
| `Page`, `Dashboard`, `Navigation`, `NavLink` and `Tooltip` have no `type` field | they sit in fixed places | `vizro/models/` |
| `figure` and `function` use `_target_` | the other keys are the keyword arguments | `vizro/models/types.py:CapturedCallable._parse_json` |
| How `_target_` is resolved | first in the field's own module (`vizro.plotly.express`, `vizro.tables`, `vizro.figures`, `vizro.actions`), then as a full import path such as `my_project.charts.waterfall` | same |
| `data_frame` is always a name | register it in `data_manager` before the page is used | `docs@1.0.1/user-guides/data` |
| Quote column names that hold `#`, `:` or `%` | YAML reads them as syntax | `e2e@0.1.9/skills/writing-vizro-yaml` |

**Validating a dictionary changes it.** The validator pops `_target_` out of your dictionary, so a second validation of the same object fails
with "CapturedCallable object must contain the key '_target_'" **[run]**. Validate a `copy.deepcopy`, or load the file again.

**Configuration is code.** `_target_` can import and call any function. Upstream says a person with access to the YAML can run arbitrary Python
(`docs@1.0.1/user-guides/extensions`). Never take configuration from an end user.

What only Python can express (`docs@1.0.1/for-llms`): custom component classes, custom action functions, `add_type`, custom headers, and the
captured functions themselves. YAML can *refer* to such functions by import path.

### 3.3 Discriminated unions and `add_type`
Fields that accept several models are unions keyed on `type` (`vizro/models/types.py`):

| Union | Members in 0.1.60 | Change in 1.0.1 |
|---|---|---|
| `ComponentType` | `AgGrid`, `Button`, `Card`, `Container`, `Figure`, `Graph`, `Text`, `Table`, `Tabs` | `AgGrid` gone |
| `ControlType` | `Filter`, `Parameter` | none |
| `SelectorType` | `Cascader`, `Checklist`, `DatePicker`, `DateTimePicker`, `Dropdown`, `RadioItems`, `RangeSlider`, `Slider`, `Switch`, `TimePicker` | `RangeSlider` gone |
| `LayoutType` | `Grid`, `Flex`, and `Layout` as `legacy_layout` | `Layout` gone |
| `NavSelectorType` | `Accordion`, `NavBar` | none |
| `ActionType` | `Action`, `export_data`, `filter_interaction`, `set_control`, `show_notification`, `update_notification`, plus private ones | `set_controls` and `update_targets` replace the two old ones |

`Model.add_type(field, NewType)` widens a union. Use it for a custom component, or to place a form component on a page:

```python
import vizro.models as vm

vm.Page.add_type("components", vm.RadioItems)       # a bare selector as a page component
vm.Container.add_type("components", vm.RadioItems)  # each parent needs its own call
```

- It changes the class for the whole process, and nothing undoes it. `Vizro._reset()` does not. Call it once, at import time.
- If two types share a `type` value, the last one added wins (`vizro/models/_base.py:_add_type_to_union`).
- `vm.UserInput` and `vm.TextArea` exist on both lines but are not in `vm.__all__`; upstream's own Kedro example imports `UserInput` from the
  private path `vizro.models._components.form._user_input`. Treat both as unsupported and pin the version.
  `atlas/src/pyforge/atlas/dashboard/app.py` uses `vm.Page.add_type("components", vm.UserInput)`.

### 3.4 Custom components
Subclass an existing model to change it, or `VizroBaseModel` to make a new one (`docs@1.0.1/user-guides/custom-components`):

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
- To let the component *trigger* actions, add `actions: ActionsType = []`, an `_action_triggers` property, and the `make_actions_chain` model
  validator. These names start with an underscore or live in private modules, so pin the version.
- A custom component does not react to filters. Use `vm.Figure` with `@capture("figure")` for that.
- Try `extra={…}` first: many models pass it straight to the Dash component (section 4). `vizro_dash_components` adds only `Cascader` and
  `Markdown`.

### 3.5 Ids and the model manager
- Creating a model registers it in `vizro.managers.model_manager` under its `id` (`VizroBaseModel.model_post_init`). A second model with the same
  id raises `DuplicateIDError`, shown inside a pydantic `ValidationError` **[run]**.
- `Grid` is the exception: it overrides `model_post_init` without calling the parent, so it is not registered
  (`vizro/models/_grid.py:Grid.model_post_init`).
- Generated ids come from a random generator seeded with 0, so that several workers building the same dashboard in the same order agree
  (`vizro/models/_base.py:_generate_model_id`). Anything that changes the order of creation changes the ids. `_reset()` does not restart the
  generator.
- A page's path comes from `path`, else from an explicit `id`, else from `title`. It is lower-cased, spaces become hyphens, and other punctuation
  is dropped (`vizro/models/_page.py:clean_path`). The first page is always at `/`, whatever you set.
- Two pages with the same title, and no id or path, collide **[run]**.
- An inner table id can be set through the figure's own `id` argument; it must also be unique (`vizro/models/_components/ag_grid.py`).

### 3.6 Lifecycle: what runs when
| Moment | What runs | Data loaded? |
|---|---|---|
| `import vizro` | templates `vizro_dark` and `vizro_light` are registered with Plotly, but not made the default; logging is configured from `VIZRO_LOG_LEVEL` | no |
| Creating models | validators; registration in the model manager; a DataFrame passed directly to a figure is moved into the data manager under a random name | no |
| Calling a captured chart function with a DataFrame | the function runs once, so that a notebook can show the figure | uses the frame you gave |
| Calling it with a data source *name* | the function does **not** run; an empty figure is returned | no |
| `Vizro(**kwargs)` | makes the Dash and Flask apps; adds CSS and JavaScript; attaches the cache | no |
| `.build(dashboard)`, first step | `pre_build` on every `Filter`, then on every other model | **yes, once for each filter's targets**, with no arguments, to find the column type and options |
| `.build(dashboard)`, second step | pages are registered with Dash; every page is built once; callbacks are defined | no |
| A browser opens a page | the layout is made with empty placeholders; then the on-page-load action runs | **yes** for dynamic data, unless cached |
| A control changes | the action for its targets runs | **yes** for dynamic data, unless cached |
| `app.run()` | freezes the managers, refuses undefined captured functions, warns about `SimpleCache` with several processes | no |

**[run]**: with one filter on a page of three figures sharing one source, `build` called the loader once, and fetching the pages over HTTP called
it zero times: the figures are filled by a callback. Posting the page-load callback for two figures on one source loaded it once.

Two consequences:
- `gunicorn app:app` never calls `run()`, so its three checks do not happen in production.
- A page without a filter builds even if its data source is missing or its loader needs arguments **[run]**. The error appears in the browser.
  Section 12.3 shows how to catch it earlier.

### 3.7 Reading a validation error
- The first line names the model that failed. The second is the path inside it: `components.0` is the first item of `components`.
- One mistake can give several errors: a misspelt required field gives "Field required" and "Extra inputs are not permitted" **[run]**.
- "Value error, …" is Vizro's own message; section 13 lists them. Other texts are pydantic's.
- "Unable to extract tag using discriminator 'type'" means the item has no `type`.

### 3.8 Schema and code generation
- `vm.Dashboard.model_json_schema()` gives the JSON schema of the running version. `figure` is left out of it **[run]**; upstream calls the
  schema incomplete for that reason (`docs@1.0.1/explanation/schema`).
- Upstream keeps one schema for each release: `vizro-core/schemas/<version>.json`. At a release tag the folder holds only that release's file.
- `model._to_python()` writes Python that would recreate a model. It is private; `vizro-mcp` relies on it. Call it before `Vizro().build()`:
  afterwards the output holds private action objects and no longer parses **[run]**.
- To check a configuration whose chart functions do not exist yet, or are not trusted, pass a context. The dashboard then builds but refuses to
  run (`vizro/_vizro.py:Vizro.run`), and calling such a figure raises "Cannot call CapturedCallable when function is provided as string"
  **[run]**:

```python
import copy

dashboard = vm.Dashboard.model_validate(
    copy.deepcopy(config), context={"allow_undefined_captured_callable": ["my_chart"]}
)
```

## 4. Every model, as reference

Fields and defaults were read from the installed classes, then compared with 1.0.1 by syntax tree. Unless a row says so, 1.0.1 is the same. Every
model also has `id: str` (generated when absent).

Shared fields, not repeated below:

| Field | Type, default | Meaning |
|---|---|---|
| `description` | `Tooltip`, str or `None` | A string becomes a tooltip with the "Info" icon. On most models it shows only if `title` is set; otherwise a `UserWarning` says so |
| `actions` | one action or a list, `[]` | What the component triggers (section 7) |
| `extra` | dict, `{}` | Keyword arguments for the underlying Dash component. They override Vizro's defaults and are outside the schema, so an upgrade may break them |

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
| `actions` | actions | `[]` | Runs on page load from 0.1.61; ignored in 0.1.60 when the page has figures |

### 4.2 Layouts
`Grid` (`vizro/models/_grid.py`):

| Field | Type | Default |
|---|---|---|
| `grid` | `list[list[int]]` | required |
| `row_gap`, `col_gap` | str in `px`, `rem`, `em` or `%` | `"24px"` |
| `row_min_height`, `col_min_width` | same units | `"0px"` |

- Each number is the index of a component. Repeat a number to span cells. `-1` leaves a cell empty.
- Rules: all rows have the same length; numbers run from 0 without gaps; each component's area is a rectangle; the count of numbers equals the
  count of components.
- With `row_min_height="0px"` everything is squeezed to fit one screen. Upstream's layout skill advises 12 columns and `"140px"` rows, one row
  for a KPI card and at least three for a chart (`e2e@0.1.9/skills/designing-vizro-layouts`).

`Flex` (`vizro/models/_flex.py`): `direction` (`"column"` or `"row"`, default `"column"`), `gap` (`"24px"`), `wrap` (`False`), `extra` for
`dmc.Flex` (for example `justify`, `align`). Items keep their own size and the page scrolls. Prefer it for pages of cards, for collapsible
containers, and for text.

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

`Tabs`: `tabs` (list of `Container`, each with a `title`), `title`. The open tab is kept for the browser session. All tabs are built, and their
figures load, when the page opens (`vizro/models/_components/tabs.py`, `_page.py:Page.pre_build`).

`ControlGroup`: `controls` (at least one), `title`. For page controls only: `Container.controls` does not accept it.

### 4.4 Components
| Model | Own fields (type, default) | Renders | Reacts to controls |
|---|---|---|---|
| `Graph` | `figure` (required, mode `graph`); `title`, `header`, `footer` (str, `""`) | `dcc.Graph` | yes |
| `AgGrid` (0.1.60 only) | `figure` (required, mode `ag_grid`); `title`, `header`, `footer` | `dash_ag_grid.AgGrid` | yes |
| `Table` | 0.1.60: `figure` of mode `table`; 1.0.1: `figure` of mode `ag_grid`; `title`, `header`, `footer` | Dash `DataTable`, or AG Grid in 1.0.1 | yes |
| `Figure` | `figure` (required, mode `figure`). **No `title`** | any Dash component | yes |
| `Card` | `text` (required Markdown); `header`, `footer`, `href` (`""`) | `dbc.Card` | no |
| `Text` | `text` (required Markdown) | Markdown | no |
| `Button` | `text` (`"Click me!"`); `icon` (`""`); `href` (`""`); `variant` (`"filled"`, also `"plain"`, `"outlined"`) | `dbc.Button` | no |
| `Tooltip` | `text` (required), `icon` (required) | an icon with hover text | no |

Notes:
- `Graph.title` is the component heading. A `title=` inside the Plotly call gives a `UserWarning`, because the two do not line up **[run]**.
- `Card` and `Button` refuse `href` together with `actions`. `Button` needs `text` or `icon`.
- An internal `href` is a path from the application root, such as `"/overview"`; Vizro adds the URL prefix. Links open in the top frame
  (`target="_top"`), which matters inside an iframe.
- `Card` and `Text` render Markdown with raw HTML switched off (`dangerously_allow_html=False`).
- `AgGrid` and the plain `Table` have no `extra` field. Pass grid options in the figure call.
- Icons are names from Google's Material icon set; the font is served locally.

### 4.5 Navigation
| Model | Fields | Meaning |
|---|---|---|
| `Navigation` | `pages` (list of page ids or titles, or a dict of group name to list), `nav_selector` (`Accordion` or `NavBar`) | Default selector: `Accordion` |
| `Accordion` | `pages` (dict or list) | A list becomes one group called "Select Page". Hidden when there is one page |
| `NavBar` | `pages`, `items` (list of `NavLink`), `position` (`"left"` or `"top"`) | Default icons `filter_1` to `filter_9`, then `filter_9+`. With `"top"`, icons are not supported and a warning is given |
| `NavLink` | `label` (required), `pages`, `icon` | One entry of a `NavBar` |

Pages must exist before a navigation model that names them, because the validator looks them up. A title shared by two pages must be replaced by
an id: "Ambiguous page reference". A page left out of the navigation is still reachable by its URL.

### 4.6 Filter
`vizro/models/_controls/filter.py:Filter`:

| Field | Type | Default | Meaning |
|---|---|---|---|
| `column` | str, or a list of at least two | required | A list makes a hierarchical filter, from the top level to the leaf |
| `targets` | list of ids | `[]` | Empty: every figure on the page (or in the container) whose data has the column. From 0.1.61 it may also name other controls to keep in sync |
| `selector` | a selector or `None` | `None` | `None`: chosen from the data |
| `show_in_url` | bool | `False` | Puts the value in the query string. Give the control an `id`, or a `UserWarning` follows |
| `visible` | bool | `True` | `False` hides it; it still applies |

How the column type is found, and what follows (`:_validate_column_type`, `:DEFAULT_SELECTORS`, `:DISALLOWED_SELECTORS`):

| Column type | Test | Default selector | Refused selectors |
|---|---|---|---|
| boolean | pandas `is_bool_dtype` | `Switch`, starting at `False` | sliders, date and time pickers |
| numerical | `is_numeric_dtype` | 0.1.60 `RangeSlider`; 1.0.1 `Slider(range=True)` | date and time pickers |
| date | `datetime64`, every time at midnight | `DatePicker(range=True)` | sliders, `Switch`, `DateTimePicker`, `TimePicker` |
| datetime | `datetime64` with some time of day | `DatePicker(range=True)` | sliders, `Switch` |
| time | holds `datetime.time` objects | `TimePicker(range=True)` | sliders, `Switch`, date pickers |
| categorical | anything else, strings included | `Dropdown(multi=True)` | sliders, date and time pickers, `Switch` |
| hierarchical | `column` is a list | `Cascader` | every other selector |

- The column must have one type across all targets.
- With no `targets`, figures without the column are skipped; the build fails only when **no** figure has it **[run]**. Upstream's YAML skill says
  omitting `targets` raises for any dataset that lacks the column; the source of both versions disagrees.
- With explicit `targets`, a missing column in any of them is an error.
- Matching: single and multiple values use `isin`; ranges use `between`, both ends included. A `TimePicker` range that crosses midnight is read
  as "later than the start or earlier than the end".
- Clearing a multi-select filter means "match nothing", not "match everything": an empty list keeps no rows **[run]**.

### 4.7 Parameter
`vizro/models/_controls/parameter.py:Parameter`: `targets` (required list), `selector` (required), `show_in_url`, `visible`.

| Target | Reaches |
|---|---|
| `"chart_id.argument"` | a keyword argument of the figure function |
| `"chart_id.argument.key"` | a key inside a dictionary argument, to any depth |
| `"chart_id.data_frame.argument"` | an argument of the **data loader**; top level only; the source must be dynamic |
| `"other_control_id"` (from 0.1.61) | another control, kept in sync; at least one figure target is still needed |

- Never write `chart_id.figure.argument`; it is refused.
- An argument may be the target of one parameter only: "Duplicate parameter targets".
- **A wrong argument name is not caught at build time [run].** The chart function fails when the page loads. Check names in a test.
- Categorical selectors need `options`; numeric and date selectors need `min` and `max`.
- The option string `"NONE"` reaches the function as Python `None` (`vizro/actions/_actions_utils.py:_validate_selector_value_none`).
- A parameter on `data_frame.…` also refreshes the page's dynamic filters that share the figure.

### 4.8 Selectors
Common fields: `title` (`""`; a filter uses the column name), `description`, `actions`, `extra`.

| Selector | Own fields (type, default) | Default value | Note |
|---|---|---|---|
| `Dropdown` | `options` (`[]`), `value`, `multi` (`True`), `variant` (`"filled"` or `"plain"`) | all options, or the first when `multi=False` | A list as value needs `multi=True` |
| `Checklist` | `options`, `value`, `show_select_all` (`True`) | all | |
| `RadioItems` | `options`, `value` | first | 0.1.60 raises `IndexError` with no options; fixed in 0.1.61 |
| `Slider` | `min`, `max`, `step`, `marks` (`{}`), `value`; 1.0.1 adds `range` (`False`) | `min`; `[min, max]` when `range=True` | |
| `RangeSlider` (0.1.60 only) | `min`, `max`, `step`, `marks`, `value` (two numbers) | `[min, max]` | |
| `DatePicker` | `min`, `max`, `value`, `range` (`True`) | `[min, max]` | Dates, or ISO strings |
| `DateTimePicker` | `min`, `max`, `value`, `range` (`True`) | date bounds, no time | Its value lives in a store: the action property is `<id>.data` |
| `TimePicker` | `value`, `range` (`True`) | empty, meaning no filter | `"HH:MM"` or `"HH:MM:SS"` |
| `Switch` | `value` (`False`) | `False` | |
| `Cascader` | `options` (nested dict with lists as leaves), `value`, `multi` (`True`), `full_path` (`False` in 0.1.60, `True` in 1.0.1; cannot change once set) | everything under the **first** branch | Leaf mode forbids a leaf that appears twice |

- `options` is a list of values, or of `{"label": str, "value": …}`. Use labels for booleans.
- All selectors keep their value for the browser session, so a user who returns to a page finds the last choice, not the default.
- A `Cascader` starts with only its first branch selected, not everything.

### 4.9 Dynamic filters
A filter is dynamic when at least one target uses a loader function, the selector has no `options`, `min` or `max`, and the column type is
numerical, categorical, date, datetime or hierarchical (`Filter.pre_build`). Then:
- its options or bounds are worked out again on every page load, and when a `data_frame` parameter changes;
- the user's choice is kept, and is added to the options if it is no longer in the data;
- the column must keep its type while the dashboard runs, or "has changed type" is raised (1.0.1 tolerates date and datetime changing places);
- the selector is built invisible and shown once the callback answers. This repository met that as an empty control in browser tests, and pins a
  frame to avoid it (`atlas/src/pyforge/atlas/dashboard/app.py:_data_page`).

To make a filter static on dynamic data, give its selector `options`, or `min` and `max`.

## 5. Figures, charts and tables

### 5.1 The `@capture` decorator
A figure that must react to controls has to be called again later with other data. `@capture(mode)` makes that possible: it stores the function
and its arguments in a `CapturedCallable` (`vizro/models/types.py:capture`, `:CapturedCallable`).

| Mode | The function must return | Goes into | 0.1.60 | 1.0.1 |
|---|---|---|---|---|
| `"graph"` | a Plotly `go.Figure` | `vm.Graph(figure=…)` | yes | yes |
| `"ag_grid"` | a `dash_ag_grid.AgGrid` | `vm.AgGrid`, or `vm.Table` in 1.0 | yes | yes |
| `"table"` | a Dash `DataTable` | `vm.Table` | yes | removed; the "for LLMs" page still names it in one list |
| `"figure"` | any Dash component | `vm.Figure(figure=…)` | yes | yes |
| `"action"` | values for the action's outputs | `vm.Action(function=…)` | yes | yes |

Rules for the data modes:
1. The function has a parameter named exactly `data_frame`, and the call gives it a value.
2. No positional-only parameters and no `*args`: "CapturedCallable does not accept functions with positional-only or variadic positional
   parameters". `**kwargs` is allowed.
3. `data_frame` receives a pandas DataFrame **after** filters and data parameters are applied. In the configuration it is either a DataFrame or
   the name of a registered source.
4. Every other argument can be the target of a `Parameter`, by name. It keeps the value from the configuration until then.
5. Use one frame only. Frames passed through other arguments do not react to filters.
6. Do not change `data_frame` in place. Figures that share a source, with the same loader arguments and no filter, receive the same object
   (`vizro/managers/_data_manager.py:DataManager._multi_load`) **[run]**.

What a call gives back differs by mode **[run]**:

| Call | `graph` | `ag_grid`, `table`, `figure`, `action` |
|---|---|---|
| `f(df)` | a real figure; the function ran | a `CapturedCallable`; the function has not run |
| `f("name")` | an empty figure; the function did not run | a `CapturedCallable` |
| To run it in a test | `f(df)` | `f(df)()`, or `f.__wrapped__(df)` for any mode |

### 5.2 Charts
`vizro.plotly.express` wraps each Plotly Express chart function with `@capture("graph")` at the moment you use it. Anything that is not a chart
(`px.data`, `px.colors`) passes through (`vizro/plotly/express.py:__getattr__`).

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

A click handler that reads a column (section 7.4) needs that column in `custom_data`, so a custom chart must accept `custom_data` and pass it on.

Vizro changes the figure after your function returns (`vizro/models/_components/graph.py:Graph._optimise_fig_layout_for_dashboard`):
- `margin.t` becomes 64 if the figure has its own title and set no margin; parallel coordinates get wider margins;
- with `actions`, `clickmode` becomes `"event+select"` unless you set it;
- without `actions`, the box and lasso tools leave the toolbar unless you set `modebar.remove`.

### 5.3 Tables
`vizro.tables.dash_ag_grid(data_frame, **kwargs)` passes `kwargs` to `dash_ag_grid.AgGrid` and merges these defaults under them
(`vizro/tables/_dash_ag_grid.py`): every column of the frame, sortable, filterable and resizable; pagination at 20 rows; `domLayout`
`"autoHeight"`; `columnSize` `"responsiveSizeToFit"`; the Vizro theme.

- Extra cell data types: `"dollar"`, `"euro"`, `"percent"`, `"numeric"`, used as `columnDefs=[{"field": "revenue", "cellDataType": "dollar"}]`.
- Nested options merge with the defaults, so `dashGridOptions={"pagination": False}` keeps the rest.
- All rows go to the browser. For a large frame, aggregate, or cap the rows, in the loader.
- When the table has no actions, cell focus and row hover are switched off. With a row-based `set_control`, multi-row selection with check boxes
  is switched on (`vizro/models/_components/ag_grid.py:AgGrid.__call__`).
- For a custom grid, write `@capture("ag_grid")` with `data_frame` and return `AgGrid(...)`.

`dash_data_table` (0.1.60 only) does the same for `dash_table.DataTable`. Do not use it in new code.

### 5.4 KPI cards and other figures
| Function | Installed signature (after `data_frame, value_column`) | Added since |
|---|---|---|
| `kpi_card` | `*, value_format="{value}", agg_func="sum", title=None, icon=None` | `units=None`, `size="default"` (0.1.61) |
| `kpi_card_reference` | `reference_column, *, value_format, reference_format, agg_func="sum", title, icon, reverse_color=False` | `delta_format`, `units`, `size` (0.1.61) |
| `kpi_sparkline_card` | not in 0.1.60 | `x_column, *, value_format, agg_func, title, icon, units, chart_type="area", reverse_color` (0.1.61) |

- Formats are Python format strings: `"${value:,.0f}"`, `"{value:.0%}"`. The reference card also knows `{reference}`, `{delta}` and
  `{delta_relative}`. Upstream warns that the format string is evaluated: never build it from user input (`vizro/figures/library.py`).
- `title` belongs in the function call. `vm.Figure` has no `title`.
- `delta_relative` is NaN when the reference is zero.
- The same functions without the decorator are in `vizro.figures.library`, for a plain Dash application.

### 5.5 Themes, templates and colours
- Importing Vizro registers the Plotly templates `vizro_dark` and `vizro_light` but leaves Plotly's default alone. `Vizro().build()` sets
  `plotly.io.templates.default` to the dashboard's theme for the whole process (`vizro/_vizro.py:Vizro.build`).
- The browser switches templates by itself when the user changes theme. Do not set `plot_bgcolor`, and make hover text readable on both.
- `vizro.themes.colors` holds named colours. `vizro.themes.palettes` holds `qualitative` (10 colours), `sequential`, `sequential_minus`,
  `sequential_blue` and nine more hues or meanings, `diverging` and four variants **[run]**.
- Plotly charts get the palette without help. AG Grid does not, so take cell colours from `vizro.themes`.
- Plotly gives colours to categories in the order it meets them, chart by chart. To keep a category's colour stable, pass the same
  `color_discrete_map` to every chart (`docs@1.0.1/user-guides/themes`).
- `Vizro(external_stylesheets=[…bootstrap…])` replaces Vizro's Bootstrap theme; detection looks for the word "bootstrap" in the URL.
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

`data_manager["sales"]` returns a wrapper, not the frame. To see the data call `data_manager["sales"].load()`. Inside a chart function use
`data_frame`; do not look the data up again.

### 6.2 When a loader runs, and how often
- Once while building, for each distinct source used by a `Filter`'s targets, with default arguments.
- On each page load: once for each distinct pair of source and arguments on that page, however many figures share it (`DataManager._multi_load`).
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

- Give every argument a default. Otherwise a page with a filter fails to build, and a page without one fails in the browser **[run]**.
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

- Default time to live once a cache is on: 300 seconds (`docs@1.0.1/user-guides/data`).
- The key covers the data source name, the function and its arguments (`DataManager.__setitem__`, `_DynamicData.load`). Two sources over the same
  function are cached apart. It does **not** cover the user: if results differ by person, put the identity in an argument that the server sets,
  or do not cache.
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

Upstream builds on Dash's stateless design (`docs@1.0.1/user-guides/run-deploy`). Do not keep per-user state in module globals. Whether a
particular loader or a shared Kedro catalog is safe under several threads is the author's duty: Vizro adds no lock (none appears in
`_data_manager.py`).

### 6.6 Large data
1. Aggregate in the pipeline to the grain the page shows.
2. Load only the columns and rows the page needs; use a data parameter for the time window.
3. Cache slow loaders.
4. Put few points in a chart: every point goes to the browser.
5. From 0.1.61, defer an expensive page: `vm.Page(actions=[])` plus a button with `va.update_targets()`.

## 7. Actions and interactivity

### 7.1 Principles
- An action is a Python function that runs on the server when something is clicked or changed. Under it is a Dash callback
  (`vizro/models/_action/_action.py:_BaseAction._define_callback`).
- One trigger; any number of inputs and outputs.
- `actions=[a, b]` is an explicit chain: `b` runs only if `a` finished without an exception.
- An action that sets a control also starts that control's own actions: an implicit chain.
- Actions that do not depend on each other can run at the same time, if the server has threads or workers for it.

### 7.2 Built-in actions
| Action | Fields (default) | Version | Notes |
|---|---|---|---|
| `va.export_data` | `targets` (`[]` = all figures on the page), `file_format` (`"csv"` or `"xlsx"`) | both | Applies the current filters and data parameters. It exports data, not pictures. One file for each target. `xlsx` needs `openpyxl` or `xlsxwriter`, checked at build time; neither is in `pyforge-atlas` **[run]** |
| `va.set_control` | `control` (one id; a list from 0.1.61), `value` | 0.1.46 to 0.1.62 | Section 7.4 |
| `va.set_controls` | `controls` (an id or a list), `value` (`None`) | 0.1.62 on | Section 7.4 |
| `va.update_targets` | `targets` (`[]` = every figure and dynamic filter) | 0.1.61 on | Must sit on a component of a page |
| `va.show_notification` | `text`; `variant` (`"info"`, `"success"`, `"warning"`, `"error"`, `"progress"`); `title`, `icon`; `auto_close` (4000 ms; `False` for progress) | both | |
| `va.update_notification` | the same plus `notification` (id of the `show_notification`) | both | |
| `va.filter_interaction` | `targets` | removed in 1.0.0 | Warns in 0.1.60 |

### 7.3 Which models can trigger, and with what
| Model | Trigger |
|---|---|
| `Graph` | clicking or selecting points |
| `AgGrid`, or `Table` in 1.0 | a cell click or a change of selected rows |
| `Table` with a DataTable (0.1.60) | the active cell |
| `Button`, `Card`, `Figure` | a click |
| Any selector | its value changes |
| `Page` | page load (from 0.1.61) |

### 7.4 Clicks that set controls
Upstream's pattern is always **source → control → target**. The clicked component sets a `Filter` or `Parameter` that has an explicit `id`; that
control then updates its targets. You never join two components directly.

| Source | `value` means |
|---|---|
| `Graph` | a column that is listed in the figure's `custom_data`; or a position such as `"x"`, `"y"`, `"location"` |
| AG Grid | a column name, read from the **selected rows**; or `"cell"`, `"column"`, `"row"`, read from the clicked cell |
| `Button`, `Card`, `Figure` | the literal value to set. In 1.0, `None` resets the control |
| A selector (1.0) | leave it out; the live value is sent |

```python
vm.Graph(
    id="by_region",
    header="Click a bar to filter the table",
    figure=px.bar("orders_by_region", x="revenue", y="region", orientation="h"),
    actions=va.set_control(control="region_filter", value="y"),  # 1.0: va.set_controls(controls="region_filter", value="y")
)
vm.Filter(id="region_filter", column="region", targets=["orders_table"])
```

- How the value is fitted: a multi-select gets a list; a range gets the smallest and largest value; a single-value control changes only when
  exactly one value was selected (`vizro/actions/_set_control.py:set_control.function`).
- Clearing the selection resets the control to its first value.
- **Cross-highlight**: use a hidden `Parameter` on a custom chart argument, with `"NONE"` as its first option.
- **Drill-through**: put the control on another page. In 0.1.60 it needs `show_in_url=True`, and the value travels in the page address. From
  0.1.61 the value travels in browser storage and needs no URL. With several target pages, or with a target on the current page too, 1.0.1 sets
  the values but does not navigate (`core@1.0.1/actions/_set_controls.py`).
- A `Cascader` in path mode cannot be set by a click, because one value is not a path.
- Two different values from one click need two chained actions. The same value for several controls: a list, from 0.1.61.

A link with preset controls can be built by hand. The parameter name is the control's id; the value is `b64_` plus the URL-safe Base64 of the
value's JSON, without padding (`vizro/actions/_set_control.py:_encode_to_base64`). The control needs `show_in_url=True`.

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
- Each argument is a **string reference**, resolved in the browser at the moment of the click: a model id (its main value), `"id.field"` (a model
  field such as `title`), or `"dash_id.property"`.
- Arguments are never plain values. `f(5)` is deprecated in 0.1.60 and refused in 1.0. Close over constants instead, as
  `atlas/src/pyforge/atlas/dashboard/app.py:_scan_action` does.
- A string that is neither a model id nor of the form `a.b` counts as a static value: 0.1.60 warns and takes the old path **[run]**, so a
  misspelt id can look like working code. 1.0.1 raises `Model with ID … not found` instead.
- Names the framework fills in: `_controls`, `_trigger`, `_controls_store`. Upstream says the format of `_controls` may change.

Outputs:

| `outputs` | The function returns |
|---|---|
| none | `None`, or a notification key |
| one string | one value |
| a list | a tuple or list of the same length |
| a dictionary | a dictionary with exactly the same keys |

Any of them may be followed by a notification: `return value, "key"` or `return value, ("key", detail)`.

A figure or table can be an output: `outputs="chart_id"` replaces the figure of a `Graph`. The result lasts only until the next refresh of that
figure.

Stopping and skipping: return `dash.no_update` for one output to leave it alone; raise `dash.exceptions.PreventUpdate` to change nothing and stop
the chain. Both count as success for notifications.

Errors: from 0.1.55 a custom action that raises shows "Action failed." by default and the trace goes to the server log. The browser sees no
failed request. Set `"error": None` to let the exception surface in debug mode.

### 7.6 Keeping controls in step (from 0.1.61)
Name one control in another's `targets`: `vm.Filter(id="species", column="species", targets=["chart", "title_parameter"])`. It works on one page
or across pages. Across pages the value is applied when the other page opens, not live; it does not pass on from page to page; and "Reset" acts
on one page only (`docs@1.0.1/user-guides/controls`). Both controls must hold the same kind of value; Vizro does not check.

### 7.7 What actions cannot do
- Have two triggers, or run on a timer. A `dcc.Interval` in a custom component could be a trigger: **unverified**.
- Add pages, or change the structure of the dashboard, while it runs. Maintainers call the first "basically not possible", because Dash fixes the
  page registry at start (issue 902).
- Start a chain in the middle.
- Stand in for permission checks. Anyone who can reach the server can call any action with any input.
- Run long jobs well. The request stays open until the function returns; upstream's Kedro example runs a pipeline that way as a demonstration.
  For real work, submit a job and show its state.

You can still write ordinary Dash callbacks with `@dash.callback` in the same file (`docs@1.0.1/user-guides/extensions`).

## 8. Kedro integration

### 8.1 Versions
- The module is `vizro.integrations.kedro`. It is **the same in 0.1.60 and 1.0.1**: a file comparison shows no difference.
- It needs `kedro>=0.19.9`; the `vizro[kedro]` extra also pulls `kedro-datasets`. There is no upper limit. Upstream tests two sample projects,
  0.19.9 and 1.0.0. It was run here with kedro 1.6.0 **[run]**. Kedro 1.9.0 with Vizro: **unverified**.
- Support for Kedro 1 arrived in Vizro 0.1.49.

### 8.2 The three functions
`vizro/integrations/kedro/_data_manager.py`. There are only three.

| Function | Signature | Behaviour |
|---|---|---|
| `catalog_from_project` | `(project_path=None, **kwargs) -> DataCatalog` | Finds the project (the given path, else a project at or above the working directory, else the working directory), calls Kedro's `bootstrap_project`, opens a `KedroSession` with `save_on_close=False`, returns `load_context().catalog`. `kwargs` go to `KedroSession.create`; in kedro 1.6.0 those are `env`, `runtime_params`, `conf_source`. Passing a true `save_on_close` raises |
| `pipelines_from_project` | `(project_path=None) -> dict[str, Pipeline]` | Bootstraps the project and returns Kedro's registered `pipelines` |
| `datasets_from_catalog` | `(catalog, *, pipeline=None) -> dict[str, callable]` | Returns `{dataset name: loader}` for the pandas datasets. `pipeline` is keyword-only: passing it by position raises `TypeError` **[run]** |

Each loader does two things: `catalog.release(name)`, then `catalog.load(name)`. The release makes a versioned dataset look for its newest
version each time.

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

**One missing dependency breaks the whole call [run].** To read the type names, Kedro imports the class of *every* catalog entry. If the catalog
has a Polars entry and the dashboard's environment has no Polars, `datasets_from_catalog` raises `DatasetError: No module named 'polars'`,
although you never wanted that dataset. Three ways out: install the extras; give the dashboard its own small catalog; or skip the helper and
register the few names the dashboard needs:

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
- A page with a `Filter` loads its sources once while the dashboard is built. The data must exist and must not be empty at that moment.
- After that, every page load reads the file again, unless a cache is set.
- The claim "data refreshes when a pipeline runs, without a restart" is **true for data**: a changed CSV was picked up by the next call
  **[run]**, and upstream documents it. It is not true for structure: new datasets, new columns, a changed column type or a new page need a
  restart. With a cache, the new data shows after the timeout.

### 8.5 From a Kedro project to a page
Assume a reporting pipeline that writes `orders_by_region` as `pandas.ParquetDataset`, with columns `region`, `month` and `revenue`.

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
- The file uses only names that 0.1.60 and 1.0.1 share.

### 8.6 Running a pipeline from a dashboard
The upstream example `vizro-core/examples/kedro-scenario-planner` (at `1.0.1`) shows one way. A form collects parameters; a button runs a custom
action; the action builds a small `DataCatalog`, adds the inputs as `MemoryDataset`s and runs a `SequentialRunner` in the web process; then
`va.update_targets` refreshes the table. Read it for the wiring of notifications and for its input checks (`secure_filename`, a duplicate-name
test).

It is a demonstration, not a production design. It uses no Kedro project or session, it blocks the request while the pipeline runs, and it takes
no lock, so two users can write the same file. In production, hand the run to an orchestrator and let the dashboard only read results.

No upstream starter that joins a Kedro project, Kedro-Viz and Vizro was found, and no Vizro skill or MCP tool mentions Kedro (searched in
`e2e@0.1.9` and `mcp@0.1.5`).

### 8.7 Limits and failure messages
| Symptom | Cause | Fix |
|---|---|---|
| `RuntimeError: Could not find the project configuration file 'pyproject.toml' in …` | wrong `project_path`, or not inside a project | give the project root |
| `` ValueError: `catalog_from_project` always runs with `save_on_close=False` `` | you passed `save_on_close` | drop it |
| `DatasetError: No module named '…'. Please install the missing dependencies for …` | any catalog entry whose library is absent | section 8.3 |
| `DatasetError: <name>: Failed while loading data from dataset …` when a page loads or the app starts | the file is not there: the pipeline has not run | run it first; check at start (section 14.4) |
| `KeyError: 'Data source <name> does not exist.'` | not a pandas dataset, or a factory dataset without `pipeline=` | register it by hand |
| Page shows old data | a cache | wait for the timeout, or clear the cache |
| Long log lines at each load | importing Kedro installs its own logging, and `catalog.load` logs at INFO **[run]** | configure Kedro's logging; see the Kedro file |

Also know:
- `catalog_from_project` runs project code: settings, hooks, resolvers. Credentials come from the project's `conf/`, read by the dashboard's
  process.
- The helper gives no way to pick a dataset version. Write a loader with `catalog.load(name, version=…)`.
- Each generated loader has one defaulted argument, `dataset_name` **[run]**. It is an implementation detail. Never point a `Parameter` at
  `….data_frame.dataset_name`: a client could then load any dataset in the catalog.

## 9. `vizro-ai`

### 9.1 Status
Deprecated, and not installed in any environment that was present. 0.4.2 is the final release; no more fixes are promised (section 0.2). Do not
start new work on it. This section is for reading old code and for deciding what to remove. Source: `ai@0.4.2`.

0.4.0 was a complete rewrite. Code that uses `VizroAI().plot(...)` or `.dashboard(...)` is for 0.3.x and does not run on 0.4.x.

### 9.2 What it does
It makes **one chart** from a request in plain words. In 0.4.x it does not make dashboards. It is a Pydantic AI agent with a structured answer.

| Name | Where | What |
|---|---|---|
| `chart_agent` | `vizro_ai.agents` | `Agent[pd.DataFrame, BaseChartPlan]`. Call `chart_agent.run_sync(model=…, user_prompt=…, deps=df, output_type=…)`, or `await chart_agent.run(…)` |
| `BaseChartPlan` | `vizro_ai.agents.response_models` | Fields `chart_type`, `imports`, `chart_code`. The code must define `custom_chart(data_frame, …)` and return a `go.Figure` |
| `ChartPlan` | same | Adds `chart_insights` and `code_explanation` |
| `ChartPlanFactory(data_frame, chart_plan=ChartPlan)` | same | Returns a model class whose validation **runs** the generated code on 10 sampled rows |

Reading the answer, `result.output`:

| Member | Gives | Runs generated code? |
|---|---|---|
| `.code` | plain Plotly code | no |
| `.code_vizro` | the same with `@capture("graph")` and Vizro's `px` | no |
| `.chart_function`, `.vizro_chart_function` | a callable `(data_frame, **kwargs)` | **yes, `exec`** |
| `.get_chart_function(chart_name, vizro)` | the same with a name | **yes, `exec`** |

### 9.3 Providers
Any Pydantic AI model object. Extras exist for `openai`, `anthropic`, `google` and `mistral`. Keys are set on the provider object or by the
provider's own environment variable, for example `OPENAI_API_KEY`; a custom `base_url` is allowed. The package needs `pydantic-ai-slim>=1.56.0`
and does not depend on `vizro`.

### 9.4 What leaves your machine
The agent's instructions hold **five random rows of the DataFrame** and the text of `df.info()`: column names, types, null counts
(`ai@0.4.2/src/vizro_ai/agents/_chart_agent.py:add_df`). So real values go to the provider. Give it a synthetic or masked frame with the same
schema if the data is not public.

### 9.5 Validation, retries and safety
- The answer is checked for a function of the right name with `data_frame` as its argument. If you use `ChartPlanFactory`, the code is also run.
  A failed check is a `ValueError` or `TypeError` inside validation; how often the agent then tries again is Pydantic AI's setting, not one that
  this package sets.
- Before `exec`, a static check allows a list of packages (`pandas`, `numpy`, `vizro`, `plotly`, `datetime`, `matplotlib`, `dash`, `scipy`,
  `sklearn`, `random`) and a list of built-ins, and refuses file formats and input or output methods.
- Upstream calls that check "best-effort" and warns with a `VizroAICodeExecutionWarning`. A bypass through NumPy file methods was fixed in 0.4.1.
  Run it only in a sandbox with no secrets, or take `.code_vizro`, review it, and commit it as ordinary source.

`atlas/src/pyforge/atlas/nl/query.py` only probes whether `vizro_ai` can be imported; it makes no model call. The probe's comment speaks of a
`VizroAI` entry point, which 0.4.x no longer has.

## 10. `vizro-mcp`

Source: `mcp@0.1.5`. Not installed here; the server was read, not started.

### 10.1 Start it
The package installs a command `vizro-mcp`, whose `main()` calls `mcp.run()`. Upstream's host configuration is:

```json
{"mcpServers": {"vizro-mcp": {"command": "uvx", "args": ["vizro-mcp"]}}}
```

A Docker image `mcp/vizro` also exists; local data must then be mounted at the same path. It needs Python 3.11, `vizro>=1.0.0`,
`mcp[cli]>=2.0.0`. The transport is the SDK's default; that this is standard input and output is **unverified** here. Upstream says to run it
only on your own machine, because it has no authentication (`vizro-mcp/docs/pages/API-reference`).

### 10.2 Tools
| Tool | Arguments (default) | Returns |
|---|---|---|
| `get_vizro_chart_or_dashboard_plan` | `user_plan`: `"chart"` or `"dashboard"`; `user_host`: `"generic_host"` or `"ide"`; `advanced_mode` (`False`) | Instructions as text. Meant to be called first. `advanced_mode=True` only for custom CSS, components or actions |
| `get_model_json_schema` | `model_name`, for example `"Page"` | `model_name`, `json_schema`, `additional_info`. For names removed in 1.0 it returns an empty schema and the new name |
| `get_sample_data_info` | `data_name`: `"iris"`, `"tips"`, `"stocks"`, `"gapminder"` | File name, address, column types |
| `load_and_analyze_data` | `path_or_url`: an **absolute** path or a URL | `valid`, `message`, `df_info` (`df.info()` text and up to five sample rows), `df_metadata`. Reads CSV, JSON, HTML, Excel, ODS, Parquet |
| `validate_dashboard_config` | `dashboard_config` (dict); `data_infos` (list of file metadata); `custom_charts` (list of chart plans); `auto_open` (`True`) | `valid`, `message`, `python_code`, `pycafe_url`, `browser_opened` |
| `validate_chart_code` | `chart_config` (a chart plan), `data_info`, `auto_open` (`True`) | the same shape |

A data info has `file_name`, `file_path_or_url`, `file_location_type` (`"local"` or `"remote"`), `read_function_string` (such as
`"pd.read_csv"`), and optional `column_names_types`. A chart plan has `chart_type`, `chart_name` (snake case), `imports`, `chart_code`; the code
must define `chart_name(data_frame, …)`.

Prompts: `create_starter_dashboard()`, `create_dashboard(file_path_or_url, context=None)`, `create_vizro_chart(file_path_or_url, context=None)`.
There are **no resources**.

### 10.3 The intended workflow
1. `get_vizro_chart_or_dashboard_plan` with `advanced_mode=False`.
2. `load_and_analyze_data`, or your own look at the data.
3. `get_model_json_schema` for `Dashboard`, `Page`, `Graph` and each other model you plan to use. Always set a layout.
4. Write the configuration as a dictionary; name frames by `file_name`.
5. `validate_dashboard_config`. On an error, fix it and call again. Validate again after every change.
6. Use the returned Python as it stands.

### 10.4 What the validation does and does not prove
It builds the pydantic models and writes code. From the source of `validate_dashboard_config`:
- It checks field names, types, layouts and ids.
- It does **not** run `Vizro().build()`. So a filter on a missing column, a wrong selector, a bad target or an unknown control id is **not**
  found.
- It does **not** run your custom chart code. It only marks the chart names as allowed but undefined.
- It does not check that `data_infos` match the frames you name; the source has a to-do note for that.

After the tool says "valid", still build and render the dashboard yourself (section 12.3).

### 10.5 Live preview and privacy
- "Live preview" is a link to `py.cafe`, a third-party site. It is made only when **every** data source is remote, and with `auto_open=True` the
  server opens your browser on it.
- The link holds the whole program, compressed, in its address. Pass `auto_open=False` for anything that is not public, and do not share the
  link.
- For local files there is no preview; you get code to run.
- `load_and_analyze_data` returns up to five sample rows to the calling model. Use masked files, or give the column types yourself.
- It reads data and never writes files. It does not start a dashboard, know about Kedro, or read a catalog. To use it with Kedro, export a small
  sample, or describe the columns, and swap the generated `pd.read_…` lines for registered catalog loaders afterwards.

## 11. Running in production

### 11.1 The application object
`Vizro(**kwargs)` creates a Dash application at `app.dash`; its Flask application is `app.dash.server`. The `Vizro` object is itself a WSGI
callable.

`kwargs` go to `dash.Dash`. Four are taken by Vizro and raise `TypeError: … got multiple values for keyword argument` if you pass them **[run]**:
`title` (use `Dashboard.title`), `pages_folder`, `use_pages`, `suppress_callback_exceptions`.

Useful ones, from Dash 4.5.2: `url_base_pathname`, `requests_pathname_prefix`, `routes_pathname_prefix`, `assets_folder`, `serve_locally`,
`external_stylesheets`, `server`, `health_endpoint`, `compress`, `csrf_token_name`, `csrf_header_name`.

### 11.2 Workers and state
- `gunicorn app:app --workers 4 --bind 0.0.0.0:<port>`. Workers share nothing in memory, so use a shared cache backend.
- Every worker builds the dashboard, and so loads the data that filters need. Start-up time and memory grow with the number of workers.
- `gunicorn` is not in `pyforge-atlas`; it is in the platform environments.

### 11.3 Under a path prefix
| Proxy behaviour | Constructor |
|---|---|
| passes `/viz/…` through unchanged | `Vizro(url_base_pathname="/viz/")`, or the environment variable `DASH_URL_BASE_PATHNAME=/viz/` |
| strips `/viz` before forwarding | `Vizro(routes_pathname_prefix="/", requests_pathname_prefix="/viz/")` |

Observed with the test client **[run]**: with `url_base_pathname="/viz/"`, `/viz/` answers 200 and `/` answers 404. With the second form, `/`
answers 200 and the HTML refers to `/viz/_dash…`. A prefix begins and ends with a slash. Internal `href`s and the logo follow the prefix
(`dash.get_relative_path`).

### 11.4 Several dashboards, and other web frameworks
- **One process, one dashboard.** Models, data sources and Dash's page registry are process globals. Building a second dashboard in the same
  process fails with "Path / cannot be used by more than one page" **[run]**; a reset in between breaks the first one. Run one process for each
  dashboard, each with its own prefix.
- **Your own Flask application** can host it: `Vizro(server=flask_app, url_base_pathname="/viz/")`; other routes keep working **[run]**.
- **Inside another Dash application**: not supported. A maintainer's answer (issue 1476, 2026-10-22) is to run Vizro as its own application and
  join them at the deployment or routing layer.
- **Django or an ASGI host**: upstream says nothing. The supported shape is a separate process behind the reverse proxy at a prefix. Wrapping the
  WSGI object in an ASGI adapter is **unverified**, as is Dash 4.5's `backend="fastapi"`: Vizro attaches Flask-Caching to `app.dash.server`,
  which expects Flask.
- In this repository nothing mounts Vizro in the web host, and a test asserts so
  (`src/platform/tests/test_host_board_row_isolation.py:test_atlas_vizro_cli_is_not_mounted_on_host_urlconf`).

### 11.5 Sign-in and permissions
Vizro has none. There is no user object, no role and no check. A maintainer's words on issue 1157: authentication "generally lives at the
Flask/Dash layer that Vizro builds on". So:
- put sign-in in the proxy, or in Flask with `@app.dash.server.before_request`;
- remember that hiding a control (`visible=False`), a page or an option hides nothing from someone who posts to `/_dash-update-component`;
- `/_dash-layout` and `/_dash-dependencies` describe the application to anyone who can reach it;
- filter rows by user in the loader on the server, never with a `Filter`;
- a shared cache must not mix users (section 6.4).

### 11.6 Headers, iframes and offline use
- The response carries only `Content-Type` and `Content-Length` **[run]**. No frame, content-security or transport header is set, so any site can
  put the dashboard in an iframe. Set `Content-Security-Policy: frame-ancestors …` in the proxy, or in a function registered with
  `@app.dash.server.after_request`.
- A strict script policy needs the hashes of Dash's inline scripts: `app.dash.csp_hashes()`, called after `build` **[run]**: it returned five.
- Session storage and cookies in a third-party iframe follow the browser's rules: **unverified**. `Card` and `Button` links use `target="_top"`,
  so they leave the frame.
- All CSS, JavaScript and fonts are served locally by default. `serve_locally=False` moves them to the jsDelivr CDN. Charts of type geo or map
  can still fetch from third parties at run time; `atlas/src/pyforge/atlas/dashboard/static_export.py:THIRD_PARTY_TRACE_TYPES` lists them.

### 11.7 Assets
- The folder is `assets/` next to the application; change it with `Vizro(assets_folder=…)`. Files are served after Vizro's own, so your CSS wins.
- Recognised names: `favicon.ico`; `logo.<ext>`; or both `logo_dark` and `logo_light`; `app.<ext>` for the preview image. A single `logo`
  together with the pair, or only one of the pair, is an error.
- Style by id (`#chart_id`) or by page (`#page_id`). Upstream does not count visual changes as breaking (`docs@1.0.1/explanation/faq`), so custom
  CSS can break in a minor release.
- Only Chrome is officially supported (same page).

### 11.8 Getting a page or chart out as a file
| Need | Way |
|---|---|
| The data | `va.export_data` |
| One chart, by hand | the toolbar button for PNG in the chart |
| One chart, by code | `chart_function(df).write_html("chart.html")`; `write_image` needs `kaleido`, which is not installed |
| A page or dashboard as HTML or PDF | not built in; a maintainer confirmed it on issue 587 and offered a `write_html` recipe page by page |
| This repository's boards | `atlas/src/pyforge/atlas/dashboard/static_export.py` renders the same `Dashboard` object to static pages with one local copy of plotly.js |
| A picture of a page | a headless browser screenshot (section 12.4) |

### 11.9 Performance
Aggregate upstream. Cache. Share one source between the figures of a page, because it is loaded once. Prefer one page for each question over one
page with twenty charts, since every figure on the page is computed when it opens, tabs included. Limit table rows. Watch the number of chained
actions: each is one request. Set enough workers or threads for parallel callbacks.

## 12. Testing

### 12.1 Reset between tests
Upstream's own fixture (`vizro-core/tests/conftest.py` at `1.0.1`):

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

**A trap [run].** After a test client asks for `/_dash-layout`, Dash remembers that application in a context variable. The next `Vizro().build()`
in the same context then fails with `AttributeError: assets_folder`. Run such requests in a copied context,
`contextvars.copy_context().run(client.get, "/_dash-layout")`, or in another process.

### 12.2 Unit tests of the pieces
Test the loader and the chart function without a dashboard. A `graph` function called with a frame returns the figure, so assert on
`figure.data[0].x`. For the other modes call `my_card.__wrapped__(frame)` or `my_card(frame)()`. Also test: an empty frame, nulls, one row, an
unknown parameter value.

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

- The last loop matters most. It finds missing data sources, wrong column names in charts and loaders that need arguments, none of which `build`
  or a page request reveals.
- If the application has a URL prefix, put it before `page.path`.
- It uses each figure's configured arguments and no filters. It does not prove that a `Parameter` target exists; compare each target with
  `inspect.signature` of the chart function.
- `FIGURE_MODELS` and `_get_models` are private, but present on both lines.
- Turn warnings into errors here, to catch deprecated names and missing ids: `warnings.simplefilter("error", FutureWarning)`.

Also assert on the dashboard object: page ids and titles, the models on each page, that every control has an id, that a declared filter column
exists in the loader's output. `atlas/tests/integration/dashboard/` does this for 34 pages with no server (the `dashboard-dryrun` task).

### 12.4 Browser tests
Playwright is installed in `pyforge-atlas`. The pattern of `atlas/tests/integration/dashboard/test_dashboard_e2e.py`:
1. Start the server in a **spawned** process, not a forked one: a fork inherits the test process's Vizro state.
2. Use a free port, `debug=False`, `use_reloader=False`.
3. Wait until the port accepts connections; the whole dashboard is built first.
4. Wait for the figure, not only for the page. A grid is ready when `.ag-root-wrapper` appears inside `#<grid id>`; the repository allows 60
   seconds on a loaded machine.
5. Take screenshots in both themes.

Element ids to use: a graph is `#<id>`; a table wrapper `#<id>`; a `Figure` `#<id>`; a card's text `#<id>-text`; a filter's wrapper `#<filter
id>`; the selector itself has its own id, so set `selector=vm.Dropdown(id="region_dropdown")` when a test must reach it. The controls panel is
`#control-panel`, the content `#page-components`.

Upstream tests with Dash's tools: `dash_duo.start_server(Vizro(...).build(dashboard).dash)` and `assert dash_duo.get_logs() == []`
(`vizro-core/tests/integration/test_examples.py`). That needs `dash[testing]` and Selenium, which this environment does not have.

### 12.5 What to assert about failures
- In 0.1.60 a failing filter, parameter or page load makes `/_dash-update-component` answer 500 **[run]**. **From 0.1.61 it answers 200 and shows
  a notification.** A test that only looks for 500s passes on a broken page. Also assert that no element with class `alert-error` is shown, and
  that the server log has no "Action failed".
- A custom action behaves that way in both versions, unless `"error": None`.
- Check that the figure has data: a chart that draws nothing is not an error.
- Click every component that has `actions`.

## 13. Failure catalogue

Messages are from 0.1.60, shortened with "…". All those marked **[run]** were produced here. In 1.0.1 the texts are nearly the same, with
`set_controls` for `set_control` and `Table` for `AgGrid`.

### 13.1 While creating models
Pydantic wraps these in a `ValidationError`.

| Message | Cause | Fix |
|---|---|---|
| `Model with id=… already exists. Models must have a unique id across the whole dashboard.` **[run]** | the same id twice, or a rebuild without a reset | rename; call `Vizro._reset()` before rebuilding |
| `Path … cannot be used by more than one page.` **[run]** | equal titles, ids or paths; a second dashboard in the process | set `id` or `path`; one dashboard for each process |
| `Extra inputs are not permitted` **[run]** | misspelt field, or a field of the other version | check section 4 for your version |
| `Input tag '…' found using 'type' does not match any of the expected tags` **[run]** | wrong `type`, or a custom component without `add_type` | correct it, or call `add_type` first |
| `Unable to extract tag using discriminator 'type'` **[run]** | no `type` in a dictionary | add it |
| ``A callable of mode `graph` has been provided. Please wrap it inside `vm.Graph(figure=...)`.`` **[run]** | a chart put straight into `components` | wrap it |
| `Invalid CapturedCallable. Supply a function imported from vizro.plotly.express or defined with decorator @capture('graph').` **[run]** | a figure from plain `plotly.express` or `go.Figure()` | import Vizro's `px`, or use `@capture` |
| `CapturedCallable was defined with @capture('ag_grid') rather than @capture('table')` **[run]** | `vm.Table(figure=dash_ag_grid(…))` on 0.1.60 | `vm.AgGrid` |
| `… must have data_frame argument to use capture('…').` **[run]** | the parameter has another name | rename it to `data_frame` |
| `… must supply a value to data_frame argument.` **[run]** | the function was called without data | pass a frame or a name |
| `Invalid parameter args. CapturedCallable does not accept functions with positional-only or variadic positional parameters` **[run]** | `*args` in the function | remove it |
| `Failed to import function '…' from any of the attempted paths` **[run]** | wrong `_target_` | use a built-in name or a full import path |
| `CapturedCallable object must contain the key '_target_'` **[run]** | missing key, or the dictionary was validated before | add it; validate a copy |
| `Number of page and grid components need to be the same.` **[run]** | `grid` and `components` disagree | count again |
| `Grid must contain consecutive integers starting from 0.` / `All rows must be of same length.` / `Grid areas must be rectangular and not overlap!` **[run]** | bad grid | section 4.2 |
| `Invalid target …. Targets must be supplied in the form <target_component>.<target_argument>` **[run]** | a `Parameter` target with no dot, or `.figure.` | `id.argument` |
| `'data_frame' target must be supplied in the form <target_component>.data_frame.<dynamic_data_argument>` **[run]** | missing or nested argument | one argument name |
| `Duplicate parameter targets … found.` **[run]** | two parameters set one argument | keep one |
| ``Card cannot have both `href` and `actions` defined.`` **[run]** | both given | choose one; the same for `Button` |
| `` `Container` must have a `title` explicitly set when used inside `Tabs`. `` / ``… when `collapsed` is not None.`` **[run]** | no title | add one |
| `Unknown page ID or title … provided to argument 'pages'.` **[run]** | navigation names a missing page, or was built before the pages | create pages first |
| `Please provide a valid value from options.` | `value` is not an option | fix it |
| `Please set multi=True if providing a list of default values.` | a list for a single choice | `multi=True`, or one value |
| `Cascader options must not contain duplicate leaf values` **[run]** | leaf mode with repeated leaves | `full_path=True` |

### 13.2 While building
| Message | Cause | Fix |
|---|---|---|
| `Selected column … not found in any dataframe for …` **[run]** | no figure has the column | correct the name; check the loader's columns |
| `Selected column … not found in dataframe for …` **[run]** | an explicit target lacks it | remove the target |
| `Selected column … does not contain anything in any dataframe for …` **[run]** | empty data: often the pipeline has not run | run it; or leave the filter out while the frame is empty |
| `Inconsistent types detected in column …` **[run]** | targets hold the column in different types | convert in the loader |
| `Chosen selector … is not compatible with … column '…'.` **[run]** | wrong selector for the type | section 4.6 |
| `Target … not found within the ….` **[run]** | wrong id, or a target outside the container | fix the id; move the control |
| `Control … should be defined within Page.controls or Container.controls.` **[run]** | a control created but never placed | place it, or delete it |
| `dropdown requires the argument 'options' when used within Parameter.` / `slider requires the arguments 'min' and 'max' …` **[run]** | a parameter's selector is incomplete | add them |
| `… missing 1 required positional argument: …` **[run]** | a loader without defaults | add defaults |
| `KeyError: 'Data source … does not exist.'` **[run]** | not registered; a wrong name; or `_reset()` ran after registering | register before the build |
| `Data source … must be a pandas DataFrame or function that returns a pandas DataFrame.` **[run]** | you registered something else, such as a Polars frame | convert it, or register a function |
| `Static data that is a pandas.DataFrame itself does not support timeout` **[run]** | `timeout` on a frame | register a function |
| `Model with ID … used as a control in set_control action not found in the dashboard.` **[run]** | wrong control id | fix it |
| ``… is on a different page from the trigger and so must have `show_in_url=True`.`` **[run]** | drill-through on 0.1.60 | set it |
| `targets … are not valid figures on the page.` **[run]** | `export_data` with a wrong id | fix it |
| `You must install either openpyxl or xlsxwriter to export to xlsx format.` **[run]** | missing library | install one, or use `csv` |
| `Model with ID … not found. Provide a valid component ID.` **[run]** | wrong id in an action's `outputs` | fix it |
| ``Cannot provide `logo` together with both `logo_dark` and `logo_light`.`` | conflicting files in `assets/` | keep one form |
| `AttributeError: assets_folder` **[run]** | `_reset()` between `Vizro()` and `build`, or section 12.1's trap | order the calls; isolate the request |

### 13.3 While running
| Symptom | Cause | Fix |
|---|---|---|
| Chart stays empty, HTTP 500 (0.1.60), or "Updating figures failed." (0.1.61 on) | the chart function or loader raised | read the server log; run the loop of section 12.3 |
| `KeyError: 'Data source … does not exist.'` in the browser only | a page without filters does not load data at build time | register it |
| `Couldn't find value … in trigger for set_control action.` | the column is not in `custom_data`, or not in the table | add `custom_data`; fix `value` |
| `… has changed type from … to …. A filtered column cannot change type while the dashboard is running.` | the loader's schema drifts | fix types in the loader |
| `Dashboard contains models with undefined CapturedCallable's` | validated with `allow_undefined_captured_callable`, then run | define the functions and build again |
| `Action function has returned a value but the action has no defined outputs.` | outputs missing, or a misspelt notification key | add `outputs`, or fix the key |
| `Keys of action's returned value … do not match …` / `Number of action's returned elements …` | shape mismatch | section 7.5 |
| `Cache does not have Vizro app attached and so is not operational.` | the cache was set after `Vizro()` | set it before |
| `` `SimpleCache` is designed to support only single process environments `` | `run(processes=2)` or more | another backend |
| `… modifies global state. Doing this after the dashboard has been built will not work reliably` | registering data or models after `run()` began | register first |
| Rows missing on first load | nulls in a filtered column, or a `Switch` at `False` | section 1.7 |
| Blank page on a fresh install of 1.0.0 | `dash-mantine-components` 3 | 1.0.1, or cap it below 3 |

## 14. Autonomous playbook

### 14.1 Inputs
A question to answer; a Kedro catalog (or files); the version of Vizro (section 1.1).

### 14.2 Upstream's two-phase flow
`vizro-e2e-flow` is a plugin with six skills. Two are workflows and four are references that they load. This is what the skills themselves define
(`e2e@0.1.9`).

**Phase 1, `dashboard-design`**: three steps, in order; none may be skipped, though a small dashboard may shorten them. Each step writes a file
in `spec/` at the project root and asks the user to agree before the next.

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

Its rules worth copying: read each model's schema before use; start from the example application; run two checkers, for hard-coded colours and
for raw data in bar and line charts; walk every page and click every action in **one** pass, collect all errors, fix them together, restart once,
walk again.

The specs are **Markdown** files made from templates in each skill's `assets/`. They were YAML until 0.1.6; 0.1.7 changed them.

Install, as upstream documents it: `/plugin marketplace add mckinsey/vizro`, then `/plugin install vizro-e2e-flow@vizro-marketplace`. It also
starts a Playwright MCP server through `npx`. The marketplace file at that tag names five skills and leaves out `wiring-vizro-actions`; the
README promises six. Check that it arrived.

Two statements in the 0.1.9 skills do not match the 1.0.1 source: that cross-page `set_controls` requires `show_in_url=True`, and that a filter
without `targets` raises for frames that lack the column.

### 14.3 From catalog to a reviewed dashboard
1. **Settle the version** and read section 1.7.
2. **Read the catalog.** List datasets and types. Mark which are pandas (section 8.3), which layer they belong to, and who writes them. Prefer
   reporting outputs; never read raw layers from a dashboard.
3. **Profile each candidate** offline: rows, columns, types, nulls, distinct values, smallest and largest dates. Write down the grain: "one row
   for each …".
4. **Write the design**: audience, questions, pages. One question for each page; upstream advises five to nine main metrics at most.
5. **Close gaps in the pipeline, not in the dashboard.** If a page needs an aggregate that no dataset has, add a Kedro node that writes one.
6. **Choose charts**: bars to compare, lines for time, histogram or box for spread, scatter for relation, KPI card for one number, grid for
   detail.
7. **Choose controls.** A `Filter` when rows should go away; a `Parameter` when the chart should change; a data parameter when less data should
   be loaded. Leave the selector to Vizro unless section 1.7 or a small list of options says otherwise.
8. **Write the code**: loaders, chart functions, pages, application, in separate modules. Explicit ids everywhere.
9. **Validate without a server** (section 12.3), with `FutureWarning` as an error.
10. **Unit tests** for loaders and chart functions.
11. **Render headless** and take one screenshot for each page and theme (section 12.4). Look at them: squeezed charts, cut labels, empty charts,
    unreadable hover text.
12. **Exercise every control and action** once in the browser.
13. **Compare numbers.** Compute each KPI from the dataset on your own and compare it with the page.
14. **Hand over**: the design file, the code, the tests, the screenshots, and a list of assumptions.

### 14.4 Start-up check for a deployed dashboard
Before serving, load each registered source once; check that it has rows and the columns the pages need; check the age of the file. Fail the
start with a clear message, or show a page that says the pipeline has not run. Without this, a page with a filter stops the whole application
(section 13.2), and a page without one fails quietly for the user.

### 14.5 Stop and ask a person when
- the meaning of a metric, or the grain of a dataset, is not written down;
- two sources disagree on the same number;
- data is personal, confidential or licensed, and the audience is not named;
- the dashboard would start a pipeline, write data, or trigger work outside itself;
- sign-in, roles or public exposure are involved;
- a tool would send data or code outside: `vizro-ai`, a preview link of `vizro-mcp`, any hosted model;
- the choice is between moving the environment to 1.0 and writing for 0.1.60;
- a requirement needs something Vizro does not have: pages at run time, embedding in another Dash application, PDF reports, permissions for each
  row.

## 15. Gaps

1. Nothing was run on 1.0.1. Every statement about it is a reading of source and documentation.
2. No server and no browser were used. What a page looks like, and the timing of clientside callbacks, were not observed.
3. Whether `vizro-mcp` uses standard input and output by default with `mcp` 2.x.
4. Vizro with Dash's `backend="fastapi"` or `"quart"`, behind an ASGI adapter, or mounted in Django.
5. Browser storage and cookies when the dashboard sits in a third-party iframe.
6. Kedro versions above 1.6.0 with this integration, and whether one catalog object is safe under several threads. The integration's `release`
   then `load` is not atomic.
7. `geopandas` datasets through `datasets_from_catalog`: matched by the rule, not run.
8. The exact content-security policy that Dash, AG Grid and Plotly need together; and how often `vizro-ai` tries again after a failed validation.
9. Whether upstream will publish another core release, and on what schedule. The repository's version is `1.0.2.dev0`.
10. The components compendium, the cheat sheet, the quickstart and the CSS files were not read.
11. `vizro-experimental` (a chat component and a chat pop-up over registered data) was looked at only through its README and release notes.

## 16. How to refresh this snapshot

1. Read the installed versions: `<env>/bin/python -c "import vizro; print(vizro.__version__)"`, and the lock file.
2. List releases: `gh release list -R mckinsey/vizro --limit 60`. Core tags are bare (`1.0.1`); the others are prefixed.
3. Read the notes: `gh release view <tag> -R mckinsey/vizro`.
4. Read the migration page and the page for agents: `gh api
   "repos/mckinsey/vizro/contents/vizro-core/docs/pages/API-reference/migration.md?ref=<tag>"`, and `…/pages/for-llms.md`.
5. Compare trees at two tags for `vizro-core/src/vizro/models`, `actions`, `managers` and `integrations/kedro`. Compare model fields by syntax
   tree; do not run downloaded code.
6. If an environment moved, run the checks marked **[run]** again: the version table in 1.1, the messages in 13, the lifecycle counts in 3.6, the
   Kedro cases in 8.3 and the prefixes in 11.3.
7. Check the status again (section 0.2), then add a dated addendum below with what changed. Do not rewrite the body.

Machine-readable documentation; the first three were opened on 2026-12-24:

| What | Address |
|---|---|
| Index | `https://vizro.readthedocs.io/en/stable/llms.txt` |
| "Vizro for LLMs", one page | `https://vizro.readthedocs.io/en/stable/pages/for-llms.md` |
| Full bundle (about 840,000 characters, without the API reference) | `https://vizro.readthedocs.io/en/stable/llms-full.txt` |
| Any page as Markdown | drop the last `/` and add `.md` |
| One model's reference | `https://vizro.readthedocs.io/en/stable/pages/API-reference/models/graph.md`, and so on (listed in the index; not opened) |
| JSON schema of a release | `vizro-core/schemas/<version>.json` in the repository |

`stable` describes the newest release. It is **wrong for 0.1.60** wherever section 2 lists a change. The index for `vizro-mcp` is
`https://vizro.readthedocs.io/projects/vizro-mcp/llms.txt` (named in the index; not opened).

## 17. Leads checked

An overview from outside upstream was treated as a list of leads. Each was checked against source.

| Lead | Verdict | What settles it |
|---|---|---|
| `Table` with a `dash_ag_grid` figure replaces a removed `AgGrid` | **Confirmed for 1.0.0 and later. Wrong for the installed version.** 0.1.60: `vm.AgGrid(figure=dash_ag_grid(…))`; the 1.0 form raises **[run]**. 0.1.62: both. 1.0 on: `vm.Table(figure=dash_ag_grid(…))` | release notes 0.1.62 and 1.0.0; `vizro/models/_components/ag_grid.py`; `core@1.0.1/models/_components/table.py` |
| `Slider(range=True)` replaces `RangeSlider` | **Confirmed for 1.0.0 and later. Wrong for the installed version.** 0.1.60: `vm.RangeSlider(…)`; `range=True` raises **[run]**. 0.1.62: both. 1.0 on: `vm.Slider(range=True, …)` | the same notes; `vizro/models/_components/form/range_slider.py`; `core@1.0.1/models/_components/form/slider.py` |
| `set_controls` replaces `set_control` | **Confirmed for 1.0.0 and later. Wrong for the installed version.** 0.1.60: `va.set_control(control="id", value=…)`; `set_controls` does not exist **[run]**. 0.1.62: both. 1.0 on: `va.set_controls(controls="id" or [ids], value=…)`. The argument name changes too | the same notes; `vizro/actions/_set_control.py`; `core@1.0.1/actions/_set_controls.py` |
| `vizro-ai` is deprecated, final release 0.4.2, replaced by Vizro-MCP | Confirmed, but incomplete: upstream names **two** replacements, `vizro-e2e-flow` and `vizro-mcp` | `vizro-ai/DEPRECATION.md` |
| Vizro-MCP has a tool `get_model_json_schema` | Confirmed | `mcp@0.1.5/src/vizro_mcp/server.py` |
| Vizro-MCP gives live previews | Partly. A link to a third-party site, and only when all data is remote | same file, `validate_dashboard_config` |
| Vizro-MCP binds real data from local paths or URLs | Confirmed for absolute paths and URLs, six file kinds. It writes `pd.read_…` lines; it knows nothing of Kedro | same file; `_utils/utils.py` |
| Vizro-MCP prevents broken code through schema checks | Partly. It checks the models, but never builds the dashboard or runs chart code | section 10.4 |
| Skills `dashboard-design` and `dashboard-build` exist in `vizro-e2e-flow` | Confirmed, with four more reference skills | `e2e@0.1.9/skills/` |
| `dashboard-design` has three steps before any Python | Confirmed | its `SKILL.md` |
| The specs are YAML files | **Wrong since 0.1.7** (2026-06-02): they are Markdown | `vizro-e2e-flow/CHANGELOG.md`; the templates in `assets/` |
| Install with `npx skills add https://github.com/mckinsey/vizro --skill dashboard-design-mckinsey` | **Not supported by upstream's own files.** The skill's name is `dashboard-design`; a search of the repository found neither the `-mckinsey` name nor an `npx skills` line. Upstream documents the plugin marketplace. Whether some outside index offers that name is unverified | `vizro-e2e-flow/README.md`; a code search on 2026-12-24 |
| A "Vizro for LLMs" page and `llms.txt` exist | Confirmed, plus `llms-full.txt` | section 16; the pages were opened |
| `pip install vizro[kedro]` needs `kedro>=0.19` | Partly: the floor is `kedro>=0.19.9` | `vizro-0.1.60.dist-info/METADATA`; `vizro-core/pyproject.toml` at `1.0.1` |
| `catalog_from_project(project_path, **kwargs)`, `pipelines_from_project(project_path)`, `datasets_from_catalog(catalog, pipeline=…)` | Confirmed. The paths are optional, and `pipeline` is keyword-only | `vizro/integrations/kedro/_data_manager.py`; **[run]** |
| Catalog data refreshes when pipelines run again, without a restart | Confirmed for data **[run]**; not for schema, new datasets or new pages; a cache delays it | section 8.4 |
| Supported dataset types | Pandas only, by a text match on the type name | section 8.3 |
| Four configuration syntaxes: pydantic, Python dict, YAML, JSON | Confirmed. The last three need explicit `type` keys from 1.0, and cannot express custom classes | `docs@1.0.1/user-guides/dashboard`; section 3.2 |

