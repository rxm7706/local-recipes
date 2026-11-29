"""Story 87.3: herald webhook on mcp-host sidecar and host forward."""

from __future__ import annotations

import asyncio
import hashlib
import hmac
import importlib
import json
import logging
import sys
import time
from http import HTTPStatus
from pathlib import Path
from unittest.mock import MagicMock
from unittest.mock import patch

import pytest
from django_pyforge.assertion.crypto import mint_assertion
from django_pyforge.flags import ENV_FLAGD_PATH
from django_pyforge.flags import ENV_FLAGS_PATH
from django_pyforge.flags import configure_file_provider
from django_pyforge.flags import evaluate_boolean
from django_pyforge.sidecar_forward import HERALD_WEBHOOK_SIDECAR_FLAG
from django_pyforge.sidecar_forward import dispatch_herald_webhook_forward
from starlette.testclient import TestClient

_PLATFORM_ROOT = Path(__file__).resolve().parents[1]
if str(_PLATFORM_ROOT) not in sys.path:
    sys.path.insert(0, str(_PLATFORM_ROOT))

import mcp_host.app as mcp_host_module  # noqa: E402
from mcp_host.app import app as mcp_host_app  # noqa: E402

_ON_SHIP_PATH = "/stations/herald/api/v1/webhooks/on-ship"


def _herald_modules():
    webhook = importlib.import_module("pyforge.herald.webhook")
    webhook_host = importlib.import_module("pyforge.herald.webhook_host")
    return webhook, webhook_host


def _sign(secret: bytes, timestamp: str, body: bytes) -> str:
    return (
        "sha256="
        + hmac.new(
            secret,
            timestamp.encode("ascii") + b"." + body,
            hashlib.sha256,
        ).hexdigest()
    )


def _timestamp() -> str:
    return str(int(time.time()))


def _signed_headers(secret: bytes, body: bytes) -> dict[str, str]:
    ts = _timestamp()
    return {
        "Content-Type": "application/json",
        "X-Hub-Signature-256": _sign(secret, ts, body),
        "X-Hub-Timestamp": ts,
    }


@pytest.fixture(autouse=True)
def _reset_herald_application_cache():
    _, webhook_host = _herald_modules()
    webhook_host._application = None  # noqa: SLF001
    yield
    webhook_host._application = None  # noqa: SLF001


@pytest.fixture(scope="module")
def mcp_client():
    # No lifespan: the webhook routes never touch the MCP apps, and entering the
    # lifespan here would start mcp_host's module-global station apps a second
    # time in test_mcp_host_sidecar.py (each session manager runs once per process).
    return TestClient(mcp_host_app)


def test_mcp_host_sidecar_webhook_signed_on_ship(
    mcp_client: TestClient,
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    webhook, webhook_host = _herald_modules()
    monkeypatch.setenv(webhook_host.REPO_ROOT_ENV_VAR, str(tmp_path))
    monkeypatch.setenv(webhook.SECRET_ENV_VAR, "shared-secret")
    body = json.dumps({"station": "warden"}).encode("utf-8")
    response = mcp_client.post(
        webhook.ON_SHIP_PATH,
        content=body,
        headers=_signed_headers(b"shared-secret", body),
    )
    assert response.status_code == HTTPStatus.CREATED


def test_mcp_host_sidecar_webhook_bad_signature(
    mcp_client: TestClient,
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    webhook, webhook_host = _herald_modules()
    monkeypatch.setenv(webhook_host.REPO_ROOT_ENV_VAR, str(tmp_path))
    monkeypatch.setenv(webhook.SECRET_ENV_VAR, "shared-secret")
    body = json.dumps({"station": "warden"}).encode("utf-8")
    headers = _signed_headers(b"shared-secret", body)
    headers["X-Hub-Signature-256"] = "sha256=deadbeef"
    response = mcp_client.post(webhook.ON_SHIP_PATH, content=body, headers=headers)
    assert response.status_code == HTTPStatus.UNAUTHORIZED


def test_mcp_host_sidecar_webhook_get_is_405(
    mcp_client: TestClient,
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    webhook, webhook_host = _herald_modules()
    monkeypatch.setenv(webhook_host.REPO_ROOT_ENV_VAR, str(tmp_path))
    monkeypatch.setenv(webhook.SECRET_ENV_VAR, "shared-secret")
    response = mcp_client.get(webhook.ON_SHIP_PATH)
    assert response.status_code == HTTPStatus.METHOD_NOT_ALLOWED


def test_mcp_host_health_and_unknown_path_unchanged(mcp_client: TestClient) -> None:
    assert mcp_client.get("/health").status_code == HTTPStatus.OK
    assert mcp_client.get("/stations/nope/mcp").status_code == HTTPStatus.NOT_FOUND


class _HeraldAbsentFinder:
    def find_spec(self, fullname, path, target=None):
        if fullname == "pyforge.herald" or fullname.startswith("pyforge.herald."):
            raise ModuleNotFoundError(name=fullname)


class _PyforgePackageAbsentFinder:
    def find_spec(self, fullname, path, target=None):
        if fullname == "pyforge" or fullname.startswith("pyforge."):
            raise ModuleNotFoundError(name=fullname)


def test_mcp_host_sidecar_no_pyforge_package_returns_404_json(
    mcp_client: TestClient,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    for name in list(sys.modules):
        if name == "pyforge" or name.startswith("pyforge."):
            monkeypatch.delitem(sys.modules, name, raising=False)
    finder = _PyforgePackageAbsentFinder()
    sys.meta_path.insert(0, finder)
    try:
        response = mcp_client.post(_ON_SHIP_PATH, content=b"{}")
    finally:
        sys.meta_path.remove(finder)
    assert response.status_code == HTTPStatus.NOT_FOUND
    # Every absent detail starts "pyforge.herald is not installed"; the missing
    # module's name closes it, so only the suffix proves the parent was named.
    assert response.json()["detail"].endswith("(pyforge)")


def test_mcp_host_sidecar_herald_absent_returns_404_json(
    mcp_client: TestClient,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    for name in list(sys.modules):
        if name == "pyforge.herald" or name.startswith("pyforge.herald."):
            monkeypatch.delitem(sys.modules, name, raising=False)
    finder = _HeraldAbsentFinder()
    sys.meta_path.insert(0, finder)
    try:
        response = mcp_client.post(_ON_SHIP_PATH, content=b"{}")
    finally:
        sys.meta_path.remove(finder)
    assert response.status_code == HTTPStatus.NOT_FOUND
    assert "pyforge.herald" in response.json()["detail"]
    assert mcp_client.get("/health").status_code == HTTPStatus.OK
    # The MCP routes still dispatch with herald absent. A stub stands in for the atlas
    # app: the live one needs the lifespan this module never enters (see mcp_client).
    reached: list[str] = []

    async def _atlas_stub(scope, receive, send) -> None:
        reached.append(scope["path"])
        await send({"type": "http.response.start", "status": 200, "headers": []})
        await send({"type": "http.response.body", "body": b"{}"})

    monkeypatch.setitem(mcp_host_module._apps, "atlas", _atlas_stub)  # noqa: SLF001
    # Steward Story 133.4: the sidecar verifies the assertion the host forwards.
    assertion = mint_assertion(
        sub="agent-sidecar", roles=["pyforge:station:atlas"], station="atlas"
    )
    init = mcp_client.post(
        "/stations/atlas/mcp",
        json={"jsonrpc": "2.0", "id": 1, "method": "initialize"},
        headers={
            "content-type": "application/json",
            "authorization": f"Bearer {assertion}",
        },
    )
    assert init.status_code == HTTPStatus.OK
    assert reached


def test_mcp_host_sidecar_missing_secret_503(
    mcp_client: TestClient,
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    webhook, webhook_host = _herald_modules()
    monkeypatch.setenv(webhook_host.REPO_ROOT_ENV_VAR, str(tmp_path))
    monkeypatch.delenv(webhook.SECRET_ENV_VAR, raising=False)
    response = mcp_client.post(webhook.ON_SHIP_PATH, content=b"{}")
    assert response.status_code == HTTPStatus.SERVICE_UNAVAILABLE
    assert webhook.SECRET_ENV_VAR in response.json()["detail"]
    assert mcp_client.get("/health").status_code == HTTPStatus.OK


def test_mcp_host_sidecar_missing_repo_root_503(
    mcp_client: TestClient,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    webhook, webhook_host = _herald_modules()
    monkeypatch.setenv(webhook.SECRET_ENV_VAR, "shared-secret")
    monkeypatch.delenv(webhook_host.REPO_ROOT_ENV_VAR, raising=False)
    response = mcp_client.post(webhook.ON_SHIP_PATH, content=b"{}")
    assert response.status_code == HTTPStatus.SERVICE_UNAVAILABLE
    assert webhook_host.REPO_ROOT_ENV_VAR in response.json()["detail"]


class _CaptureClient:
    last: dict | None = None

    async def __aenter__(self):
        return self

    async def __aexit__(self, *args):
        return None

    async def request(self, method, url, *, content, headers):
        _CaptureClient.last = {
            "method": method,
            "url": url,
            "content": content,
            "headers": headers,
        }
        response = MagicMock()
        response.status_code = 201
        response.content = b'{"forwarded":true}'
        response.headers = {"content-type": "application/json"}
        return response


def _webhook_scope(body: bytes, extra_headers: list[tuple[bytes, bytes]] | None = None):
    headers = [
        (b"content-type", b"application/json"),
        (b"x-hub-signature-256", b"sha256=abc"),
        (b"x-hub-timestamp", b"1"),
        (b"authorization", b"Bearer secret"),
        (b"cookie", b"s=1"),
    ]
    if extra_headers:
        headers.extend(extra_headers)
    return {
        "type": "http",
        "path": "/stations/herald/api/v1/webhooks/on-ship",
        "raw_path": b"/stations/herald/api/v1/webhooks/on-ship",
        "query_string": b"x=1",
        "method": "POST",
        "headers": headers,
    }


def test_host_forwards_webhook_to_sidecar(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("MCP_HOST_SIDECAR_BASE_URL", "http://127.0.0.1:8090")
    monkeypatch.setenv("PYFORGE_ENVIRONMENT", "dev")
    # Force the forward flag on for this case. The absence caches are reset by the fixture.
    monkeypatch.setattr(
        "django_pyforge.sidecar_forward.evaluate_boolean",
        lambda key, default=False: True,
    )
    body = b"payload-bytes"
    sent: list[dict] = []

    async def receive():
        return {"type": "http.request", "body": body, "more_body": False}

    async def send(message):
        sent.append(message)

    async def _run():
        with patch("httpx.AsyncClient", return_value=_CaptureClient()):
            return await dispatch_herald_webhook_forward(
                _webhook_scope(body),
                receive,
                send,
            )

    assert asyncio.run(_run()) is True
    assert _CaptureClient.last is not None
    assert _CaptureClient.last["method"] == "POST"
    assert _CaptureClient.last["url"] == (
        "http://127.0.0.1:8090/stations/herald/api/v1/webhooks/on-ship"
    )
    assert _CaptureClient.last["content"] == body
    lowered = {k.lower(): v for k, v in _CaptureClient.last["headers"].items()}
    assert lowered["content-type"] == "application/json"
    assert lowered["x-hub-signature-256"] == "sha256=abc"
    assert lowered["x-hub-timestamp"] == "1"
    assert "authorization" not in lowered
    assert "cookie" not in lowered
    start = next(m for m in sent if m["type"] == "http.response.start")
    assert start["status"] == HTTPStatus.CREATED


def test_host_forward_sidecar_down_one_error_log(
    monkeypatch: pytest.MonkeyPatch,
    caplog: pytest.LogCaptureFixture,
) -> None:
    monkeypatch.setenv("MCP_HOST_SIDECAR_BASE_URL", "http://127.0.0.1:1")
    monkeypatch.setenv("PYFORGE_ENVIRONMENT", "dev")
    # Force the forward flag on for this case. The absence caches are reset by the fixture.
    monkeypatch.setattr(
        "django_pyforge.sidecar_forward.evaluate_boolean",
        lambda key, default=False: True,
    )
    sent: list[dict] = []

    async def receive():
        return {"type": "http.request", "body": b"x", "more_body": False}

    async def send(message):
        sent.append(message)

    async def _run():
        with caplog.at_level(logging.ERROR):
            await dispatch_herald_webhook_forward(_webhook_scope(b"x"), receive, send)

    asyncio.run(_run())
    errors = [r for r in caplog.records if r.levelname == "ERROR"]
    assert len(errors) == 1
    assert "http://127.0.0.1:1" in errors[0].getMessage()
    start = next(m for m in sent if m["type"] == "http.response.start")
    assert start["status"] == HTTPStatus.BAD_GATEWAY


def test_host_does_not_forward_when_flag_off(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("MCP_HOST_SIDECAR_BASE_URL", "http://127.0.0.1:8090")
    monkeypatch.setenv("PYFORGE_ENVIRONMENT", "production")
    monkeypatch.setattr(
        "django_pyforge.sidecar_forward.evaluate_boolean",
        lambda key, default=False: False,
    )

    async def receive():
        return {"type": "http.request", "body": b"x", "more_body": False}

    async def send(message):
        msg = "should not forward"
        raise AssertionError(msg)

    async def _run():
        return await dispatch_herald_webhook_forward(
            _webhook_scope(b"x"),
            receive,
            send,
        )

    assert asyncio.run(_run()) is False


def test_host_skips_forward_for_non_webhook_paths(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("MCP_HOST_SIDECAR_BASE_URL", "http://127.0.0.1:8090")
    monkeypatch.setenv("PYFORGE_ENVIRONMENT", "dev")
    scope = {
        "type": "http",
        "path": "/stations/herald/api/v1/health",
        "method": "GET",
        "headers": [],
    }

    async def receive():
        return {"type": "http.request", "body": b"", "more_body": False}

    async def send(message):
        msg = "should not forward health"
        raise AssertionError(msg)

    async def _run():
        return await dispatch_herald_webhook_forward(scope, receive, send)

    assert asyncio.run(_run()) is False


def test_sidecar_forward_does_not_import_pyforge_in_platform() -> None:
    asgi_source = (_PLATFORM_ROOT / "config" / "asgi.py").read_text(encoding="utf-8")
    assert "import pyforge" not in asgi_source
    assert "from pyforge" not in asgi_source
    mcp_source = (_PLATFORM_ROOT / "mcp_host" / "app.py").read_text(encoding="utf-8")
    assert "import pyforge" not in mcp_source
    assert "from pyforge" not in mcp_source


def test_herald_webhook_sidecar_flag_registered() -> None:
    assert HERALD_WEBHOOK_SIDECAR_FLAG == "pyforge.steward.herald_webhook_sidecar"
    assert isinstance(
        evaluate_boolean(HERALD_WEBHOOK_SIDECAR_FLAG, default=False),
        bool,
    )


def _sidecar_flagd_tree(default_variant: str) -> bytes:
    return json.dumps(
        {
            "flags": {
                "pyforge.steward.herald_webhook_sidecar": {
                    "state": "ENABLED",
                    "variants": {"on": True, "off": False},
                    "defaultVariant": default_variant,
                },
            },
        },
    ).encode()


def test_herald_webhook_sidecar_flag_two_states(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    """The FILE provider's herald_webhook_sidecar flag: ON forwards, OFF does not."""
    from openfeature import api  # noqa: PLC0415

    monkeypatch.setenv("MCP_HOST_SIDECAR_BASE_URL", "http://127.0.0.1:8090")
    monkeypatch.setenv(ENV_FLAGS_PATH, str(tmp_path / "unused.json"))
    monkeypatch.setenv(ENV_FLAGD_PATH, str(tmp_path / "unused.json"))
    body = b"payload-bytes"

    async def receive():
        return {"type": "http.request", "body": body, "more_body": False}

    async def send(message):
        return None

    async def _forward() -> bool:
        with patch("httpx.AsyncClient", return_value=_CaptureClient()):
            scope = _webhook_scope(body)
            return await dispatch_herald_webhook_forward(scope, receive, send)

    on_tree = tmp_path / "on.json"
    on_tree.write_bytes(_sidecar_flagd_tree("on"))
    off_tree = tmp_path / "off.json"
    off_tree.write_bytes(_sidecar_flagd_tree("off"))
    try:
        configure_file_provider(on_tree)
        assert evaluate_boolean(HERALD_WEBHOOK_SIDECAR_FLAG, default=False) is True
        assert asyncio.run(_forward()) is True
        configure_file_provider(off_tree)
        assert evaluate_boolean(HERALD_WEBHOOK_SIDECAR_FLAG, default=False) is False
        assert asyncio.run(_forward()) is False
    finally:
        api.clear_providers()


class _CoreErrorsAbsentFinder:
    def find_spec(self, fullname, path, target=None):
        if fullname == "pyforge.core.errors":
            raise ModuleNotFoundError(name=fullname)


def test_mcp_host_sidecar_herald_dependency_missing_not_blamed_on_herald(
    mcp_client: TestClient,
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    monkeypatch.setenv("HERALD_REPO_ROOT", str(tmp_path))
    monkeypatch.setenv("HERALD_WEBHOOK_SECRET", "shared-secret")
    # Through monkeypatch, so every removed module comes back at teardown: a bare
    # pop left later tests a second pyforge.core.errors (and a second HeraldError).
    for name in list(sys.modules):
        if name == "pyforge.core.errors" or name.startswith("pyforge.herald."):
            monkeypatch.delitem(sys.modules, name, raising=False)
    finder = _CoreErrorsAbsentFinder()
    sys.meta_path.insert(0, finder)
    try:
        with pytest.raises(ModuleNotFoundError):
            mcp_client.post(_ON_SHIP_PATH, content=b"{}")
    finally:
        sys.meta_path.remove(finder)
        importlib.reload(mcp_host_module)
    assert mcp_client.get("/health").status_code == HTTPStatus.OK
