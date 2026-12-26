"""Story 27.2: /stations/marshal/ lists provisioned loop homes via PortalClient."""

from __future__ import annotations

import ast
from http import HTTPStatus
from pathlib import Path

import pytest
from django.test import RequestFactory
from django_marshal_portal import mcp_asgi as marshal_mcp
from django_marshal_portal import views as marshal_views
from django_pyforge.assertion.client import PortalClient
from django_pyforge.roles import group_claim_name

PORTAL = (
    Path(__file__).resolve().parents[2]
    / "shared"
    / "packages"
    / "django-marshal"
    / "src"
    / "django_marshal_portal"
)
_HTTP_TOPLEVEL = frozenset({"httpx", "requests", "http.client"})


def _provision(root: Path, slug: str, target: str | None = None) -> None:
    """A loop home as ``marshal init`` leaves it: the top-level link that names its
    station's project folder."""
    link = root / slug / "_bmad-output" / "implementation-artifacts"
    link.parent.mkdir(parents=True, exist_ok=True)
    link.symlink_to(target or f"projects/{slug}/implementation-artifacts")


def test_portal_client_lists_only_provisioned_homes(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """A home is listed under its folder's name, with the station its link names."""
    monkeypatch.setenv("BMAD_LOOP_HOME_ROOT", str(tmp_path))
    _provision(tmp_path, "pyforge-herald")
    _provision(tmp_path, "atlas-two", "projects/pyforge-atlas/implementation-artifacts")
    (tmp_path / "scratch.txt").write_text("no", encoding="utf-8")
    (tmp_path / "not-provisioned").mkdir()
    homes = PortalClient().list_loop_homes()
    assert [(row["slug"], row["project"]) for row in homes] == [
        ("atlas-two", "pyforge-atlas"),
        ("pyforge-herald", "pyforge-herald"),
    ]


@pytest.mark.parametrize(
    "target",
    [
        "projects/pyforge-x",
        "elsewhere/pyforge-x/implementation-artifacts",
        "/abs/projects/pyforge-x/implementation-artifacts",
    ],
)
def test_portal_client_skips_a_link_that_names_no_project(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    target: str,
) -> None:
    monkeypatch.setenv("BMAD_LOOP_HOME_ROOT", str(tmp_path))
    _provision(tmp_path, "pyforge-x", target)
    assert PortalClient().list_loop_homes() == []


def test_portal_client_skips_a_folder_where_the_link_belongs(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("BMAD_LOOP_HOME_ROOT", str(tmp_path))
    (tmp_path / "pyforge-x" / "_bmad-output" / "implementation-artifacts").mkdir(
        parents=True,
    )
    assert PortalClient().list_loop_homes() == []


def test_portal_client_empty_root_is_empty_list(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("BMAD_LOOP_HOME_ROOT", str(tmp_path / "missing"))
    assert PortalClient().list_loop_homes() == []


def test_portal_client_without_declared_root_lists_nothing(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """No BMAD_LOOP_HOME_ROOT means no loop homes -- never a home-directory scrape.

    HOME holds a provisioned loop home under its default root (marshal Story 136.1),
    so a client that fell back to the home default would list it.
    """
    home = tmp_path / "home"
    _provision(home / ".bmad-loops", "pyforge-x")
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.delenv("BMAD_LOOP_HOME_ROOT", raising=False)
    assert PortalClient().list_loop_homes() == []


def test_authenticated_marshal_role_sees_homes(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("BMAD_LOOP_HOME_ROOT", str(tmp_path))
    _provision(tmp_path, "pyforge-atlas")
    request = RequestFactory().get("/stations/marshal/")
    request.idp_roles = ["pyforge:station:marshal"]
    response = marshal_views.chrome_home(request)
    assert response.status_code == HTTPStatus.OK
    body = response.content.decode()
    assert 'id="marshal-loop-homes"' in body
    assert 'data-loop-home-slug="pyforge-atlas"' in body
    assert "pyforge-atlas" in body


def test_authenticated_marshal_role_empty_homes(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("BMAD_LOOP_HOME_ROOT", str(tmp_path))
    request = RequestFactory().get("/stations/marshal/")
    request.idp_roles = ["pyforge:station:marshal"]
    response = marshal_views.chrome_home(request)
    assert response.status_code == HTTPStatus.OK
    assert b'id="marshal-loop-homes-empty"' in response.content


def test_marshal_role_required() -> None:
    denied = RequestFactory().get("/stations/marshal/")
    denied.idp_roles = ["pyforge:station:steward"]
    response = marshal_views.chrome_home(denied)
    assert response.status_code == HTTPStatus.FORBIDDEN


def test_watch_report_renders_injected_envelope(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    payload = {
        "command": "watch",
        "verdict": "clean",
        "data": {
            "quiet": False,
            "sections": {
                "session_completions": ["21.5 -- done"],
                "delta": ["first observation -- no prior cache"],
                "currently_running": {"story": "21.6", "phase": "dev-running"},
                "up_next": ["21.7"],
                "user_action_required": "None",
            },
            "delay_seconds": 120,
            "delay_reason": "actively progressing",
        },
        "findings": [],
    }

    def fake_call(self, station, job, body, **kwargs):
        assert station == "marshal"
        assert job == "marshal_watch"
        assert body["project"] == "pyforge-herald"
        assert body["run"] == "20260914-201759-bd47"
        return payload

    monkeypatch.setattr(PortalClient, "call", fake_call)
    request = RequestFactory().get(
        "/stations/marshal/watch/",
        {"project": "pyforge-herald", "run": "20260914-201759-bd47"},
    )
    request.idp_roles = ["pyforge:station:marshal"]
    response = marshal_views.watch_report(request)
    assert response.status_code == HTTPStatus.OK
    body = response.content.decode()
    assert 'id="marshal-watch-report"' in body
    assert "21.5 -- done" in body
    assert "21.6" in body
    assert "first observation" in body


def test_watch_report_carries_each_callers_own_subject(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Steward Story 133.4: the subject is read from the caller's claims.

    The view read ``request.idp_sub``, which nothing sets, so every caller ran
    as ``marshal-portal`` and shared that subject's rate-limit bucket.
    """
    subjects: list[str] = []

    def fake_call(self, station, job, body, **kwargs):
        subjects.append(kwargs["sub"])
        return {"command": "watch", "verdict": "clean", "data": {}, "findings": []}

    monkeypatch.setattr(PortalClient, "call", fake_call)
    for caller in ("operator-one", "operator-two"):
        request = RequestFactory().get("/stations/marshal/watch/")
        request.idp_token_claims = {
            "sub": caller,
            group_claim_name(): ["pyforge:station:marshal"],
        }
        response = marshal_views.watch_report(request)
        assert response.status_code == HTTPStatus.OK
    assert subjects == ["operator-one", "operator-two"]


def test_watch_report_requires_marshal_role() -> None:
    denied = RequestFactory().get("/stations/marshal/watch/")
    denied.idp_roles = ["pyforge:station:steward"]
    response = marshal_views.watch_report(denied)
    assert response.status_code == HTTPStatus.FORBIDDEN


def test_mcp_asgi_registers_marshal_watch_tool() -> None:
    class _FakeServer:
        def __init__(self) -> None:
            self.tools: dict[str, object] = {}

        def tool(self, name):
            def deco(fn):
                self.tools[name] = fn
                return fn

            return deco

    server = marshal_mcp.attach_held_loop_tools(_FakeServer())
    assert marshal_mcp.WATCH_TOOL in server.tools


def test_view_uses_portal_client_only() -> None:
    source = (PORTAL / "views.py").read_text(encoding="utf-8")
    tree = ast.parse(source)
    assert "PortalClient" in source
    assert "list_loop_homes" in source
    hits: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                top = alias.name.split(".")[0]
                if (
                    top in _HTTP_TOPLEVEL
                    or top == "pyforge"
                    or alias.name.startswith("pyforge.")
                ):
                    hits.append(alias.name)
        elif isinstance(node, ast.ImportFrom):
            module = node.module or ""
            top = module.split(".")[0]
            if top in _HTTP_TOPLEVEL or top == "pyforge":
                hits.append(module)
    assert hits == []
