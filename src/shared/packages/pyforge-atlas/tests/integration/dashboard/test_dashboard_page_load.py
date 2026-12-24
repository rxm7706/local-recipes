"""Page-load gate (Story 59.1, ATLAS-REQ-79): every page opens its data with no error notification.

Vizro 1.0 answers a failing chart, filter or page load with HTTP 200 and an error notification, where 0.1.60 answered
500. A check that looks only at the status code therefore passes on a page whose data never arrived. This module posts
the request a browser sends when a page opens (the page's own ``on_page_load`` callback, each control at its default)
through Flask's test client, with no server and no browser, and reads the answer:

* the answer carries no notification of the error kind;
* every table and chart of the page is in the answer, so "no error" cannot mean "nothing was drawn".

Each control's value in that request is the one the page's own layout gives it, as a browser would send it: a request
that left a range filter's value out failed a healthy page.

It does so over the static fixture data root the browser tests use, where the grounded pages have rows, and over a data
root that does not exist, where each page owes its honest-empty state and not a failure. Two tests hold the gate itself:
a loader that raises still answers 200, and the gate fails on it. One runs the submit callback of one of the two
live-scan pages, with the scan itself replaced. A filter's own callback and a page's reset callback are not run here.

The request relies on names private to Vizro (``__on_page_load_action_<page id>``, the ``vizro-notifications``
component), read against Vizro 1.0.1. A release that renames the action fails ``open_page`` on its own assertion; one
that renames the notifications component fails the test of the loader that raises.
"""

from __future__ import annotations

import contextvars
import json
import shutil
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import pandas as pd
import pytest
import vizro.models as vm
from vizro import Vizro
from vizro.managers import data_manager
from vizro.tables import dash_ag_grid

from pyforge.atlas.dashboard import app, scan_submit
from pyforge.atlas.dashboard import data as dash_data

FIXTURE_DATA_ROOT = Path(__file__).resolve().parents[2] / "fixtures" / "data"
NOW = 1_700_000_000
STAMP = "2026-07-18T12:00:00Z"
#: The Dash component Vizro sends its notifications through, and the class it gives an error.
NOTIFICATIONS_ID = "vizro-notifications"
ERROR_CLASS = "alert-error"
#: The two pages that are a Card and nothing else while ``pyforge.atlas.board_projections`` is off.
SHELL_PAGES = frozenset({"behind-upstream", "whodepends"})


@dataclass(frozen=True)
class PageLoad:
    """What one page-load request answered."""

    status: int
    response: dict[str, Any]

    def error_notifications(self) -> list[str]:
        """The text of each error notification in the answer."""
        sent = self.response.get(NOTIFICATIONS_ID, {}).get("sendNotifications") or []
        return [
            str(note.get("message", {}).get("props", {}).get("children", note))
            for note in sent
            if ERROR_CLASS in str(note.get("className", ""))
        ]


def _in_fresh_context(method: Any, *args: Any, **kwargs: Any) -> Any:
    """Dash remembers the application a request ran in; a copied context keeps that out of the next build."""
    return contextvars.copy_context().run(method, *args, **kwargs)


def post_action(vizro_app: Vizro, action_id: str, state: dict[str, Any]) -> PageLoad | None:
    """Post the server callback of the Vizro action ``action_id`` and return its answer; ``None`` when it has none.

    ``state`` gives a value by component id for each state the callback takes; an id it does not name is sent as None.
    """
    client = vizro_app.dash.server.test_client()
    callbacks = _in_fresh_context(client.get, "/_dash-dependencies").get_json()
    matching = [c for c in callbacks if f"{action_id}_finished" in c["output"] and not c.get("clientside_function")]
    if not matching:
        return None
    assert len(matching) == 1, f"{len(matching)} server callbacks for {action_id!r}; Vizro's private names moved"
    callback = matching[0]
    outputs = [reference.rsplit(".", 1) for reference in callback["output"].strip(".").split("...")]
    body = json.dumps(
        {
            "output": callback["output"],
            "outputs": [{"id": component, "property": prop} for component, prop in outputs],
            "inputs": [{**callback["inputs"][0], "value": 1}],
            "changedPropIds": [f"{action_id}_guarded_trigger.data"],
            "state": [{**item, "value": state.get(item["id"])} for item in callback["state"]],
        },
        default=str,
    )
    answer = _in_fresh_context(client.post, "/_dash-update-component", data=body, content_type="application/json")
    payload = answer.get_json(silent=True) or {}
    return PageLoad(status=answer.status_code, response=payload.get("response", {}))


def control_values(vizro_app: Vizro, page: vm.Page) -> dict[str, Any]:
    """``{selector id: the value the page's layout gives it}`` for every control of ``page``."""
    selectors = [control.selector for control in page.controls if getattr(control, "selector", None) is not None]
    if not selectors:
        return {}
    with vizro_app.dash.server.test_request_context(page.path):
        layout = page.build()
    return {selector.id: layout[selector.id].value for selector in selectors}


def open_page(vizro_app: Vizro, page: vm.Page) -> PageLoad | None:
    """Post ``page``'s page-load callback, as a browser does on opening it, and return the answer.

    A page with no table and no chart has nothing to load and no such callback: the answer is ``None``.
    """
    load = post_action(vizro_app, f"__on_page_load_action_{page.id}", control_values(vizro_app, page))
    assert load is not None or not _figure_ids(page), f"page {page.id!r} has no page-load callback"
    return load


def _figure_ids(page: vm.Page) -> list[str]:
    return [component.id for component in page.components if isinstance(component, vm.Table | vm.Graph)]


def page_load_problems(vizro_app: Vizro, dashboard: vm.Dashboard) -> dict[str, str]:
    """``{page id: what went wrong}`` for every page whose data did not arrive; empty when all did."""
    problems: dict[str, str] = {}
    for page in dashboard.pages:
        load = open_page(vizro_app, page)
        if load is None:
            continue
        errors = load.error_notifications()
        missing = [figure for figure in _figure_ids(page) if figure not in load.response]
        if load.status != 200:
            problems[page.id] = f"HTTP {load.status}"
        elif errors:
            problems[page.id] = f"error notification: {errors}"
        elif missing:
            problems[page.id] = f"no answer for {missing}"
    return problems


@pytest.fixture()
def built():
    """Build the dashboard over a data root and hand back ``(Vizro app, Dashboard)``; Vizro's globals are reset after."""

    def _build(data_root: str, planning_root: str | None = None) -> tuple[Vizro, vm.Dashboard]:
        dashboard = app.build_dashboard(build_stamp=STAMP, data_root=data_root, now=NOW, planning_root=planning_root)
        return Vizro().build(dashboard), dashboard

    yield _build
    Vizro._reset()


@pytest.fixture()
def fixture_data_root(tmp_path) -> str:
    data_root = tmp_path / "data"
    shutil.copytree(FIXTURE_DATA_ROOT, data_root, ignore=shutil.ignore_patterns("*.py", "*.md", "__pycache__"))
    return str(data_root)


def _assert_every_data_page_is_checked(dashboard: vm.Dashboard) -> None:
    """The gate reads tables and charts, so name the pages that hold none: a page that lost its table would pass."""
    assert {page.id for page in dashboard.pages} == {page.id for page in app.PAGE_INVENTORY}
    without = {page.id for page in dashboard.pages if not _figure_ids(page)}
    assert without == (set() if dash_data.board_projections() else SHELL_PAGES), (
        f"pages with no table and no chart: {sorted(without)}"
    )


def test_every_page_opens_its_data_on_the_fixture_root_with_no_error_notification(
    built, fixture_data_root, bmad_fixture
):
    vizro_app, dashboard = built(fixture_data_root, bmad_fixture["planning_root"])
    _assert_every_data_page_is_checked(dashboard)
    assert any(page.controls for page in dashboard.pages), "no page built a filter on the fixture data root"
    assert page_load_problems(vizro_app, dashboard) == {}


def test_every_page_opens_on_a_missing_data_root_with_no_error_notification(built, bmad_fixture):
    """A checkout that has run no pipeline owes each page its honest-empty state, never a failed refresh."""
    vizro_app, dashboard = built("/nonexistent-data-root", bmad_fixture["planning_root"])
    _assert_every_data_page_is_checked(dashboard)
    assert page_load_problems(vizro_app, dashboard) == {}


def test_a_healthy_page_with_a_range_filter_opens_with_no_error_notification():
    """The gate sends each control the value its layout holds. A request that sent none failed this page."""
    Vizro._reset()
    try:
        data_manager["range::probe"] = pd.DataFrame({"since_days": [1, 5, 9], "name": ["a", "b", "c"]})
        page = vm.Page(
            id="range-probe",
            title="Range probe",
            components=[vm.Table(id="range-probe--grid", figure=dash_ag_grid("range::probe"))],
            controls=[vm.Filter(id="range-probe--filter", column="since_days")],
        )
        dashboard = vm.Dashboard(pages=[page])
        vizro_app = Vizro().build(dashboard)

        assert control_values(vizro_app, page) == {page.controls[0].selector.id: [1, 9]}
        assert page_load_problems(vizro_app, dashboard) == {}
    finally:
        Vizro._reset()


def test_the_scan_page_s_submit_callback_fills_its_table_and_its_status(built, bmad_fixture, monkeypatch):
    """A live-scan page's submit callback hands the scanned frame to the page's own table (`env-inspect` shares the code)."""
    frame = pd.DataFrame({"conda_name": ["stub-row-7"], "version": ["1"]})
    seen: list[tuple[str, str | None]] = []

    def _submit(page_id: str, path_value: str | None, **_kwargs: object) -> scan_submit.ScanSubmission:
        seen.append((page_id, path_value))
        return scan_submit.ScanSubmission(status="ok", message="scanned by the test", frame=frame)

    monkeypatch.setattr(scan_submit, "submit_scan", _submit)
    vizro_app, _dashboard = built("/nonexistent-data-root", bmad_fixture["planning_root"])

    answer = post_action(vizro_app, "scan-project--submit-action", {"scan-project--path": "/some/path"})

    assert answer is not None
    assert answer.status == 200
    assert answer.error_notifications() == []
    assert seen == [("scan-project", "/some/path")]
    assert "scanned by the test" in json.dumps(answer.response["scan-project--status"])
    assert "stub-row-7" in json.dumps(answer.response["scan-project--grid"])


def test_a_page_whose_loader_raises_answers_200_with_an_error_notification(built, bmad_fixture, monkeypatch):
    """The trap this module exists for: the request succeeds and only the notification says the data failed."""

    def _raise(*_args: object, **_kwargs: object) -> None:
        raise RuntimeError("loader failed on purpose")

    monkeypatch.setattr(dash_data, "load_identity_workbook", _raise)
    vizro_app, dashboard = built("/nonexistent-data-root", bmad_fixture["planning_root"])
    page = next(page for page in dashboard.pages if page.id == "identity-workbook")

    load = open_page(vizro_app, page)

    assert load is not None
    assert load.status == 200
    assert load.error_notifications() == ["Updating figures failed."]
    assert "identity-workbook--grid" not in load.response


def test_the_gate_names_the_page_whose_loader_raises(built, bmad_fixture, monkeypatch):
    def _raise(*_args: object, **_kwargs: object) -> None:
        raise RuntimeError("loader failed on purpose")

    monkeypatch.setattr(dash_data, "load_identity_workbook", _raise)
    vizro_app, dashboard = built("/nonexistent-data-root", bmad_fixture["planning_root"])

    problems = page_load_problems(vizro_app, dashboard)

    assert list(problems) == ["identity-workbook"]
    assert "Updating figures failed." in problems["identity-workbook"]
