"""Story 29.2 — deck export list/stream routes and refresh projection."""

from __future__ import annotations

import asyncio
import json
from datetime import UTC
from datetime import datetime
from http import HTTPStatus
from pathlib import Path

import pytest
from django.conf import settings
from django.contrib.sessions.backends.db import SessionStore
from django.test import override_settings
from django_herald_portal import portal_runner
from django_herald_portal.deck_export_sync import sync_slug_exports
from django_herald_portal.models import DeckExport
from django_pyforge.assertion.client import PortalClient
from django_pyforge.assertion.golden import GOLDEN_PRIVATE_PEM
from django_pyforge.assertion.golden import GOLDEN_PUBLIC_PEM
from django_pyforge.roles import IDP_TOKEN_CLAIMS_SESSION_KEY
from django_pyforge.roles import prefixed_station
from httpx import ASGITransport
from httpx import AsyncClient

from config.station_api import station_application

DECK_PUBLISH_FLAG = "pyforge.herald.deck_publish"

# ASGI route handlers use sync_to_async for ORM; committed rows are visible across threads.
pytestmark = pytest.mark.django_db(transaction=True)


def _flag_tree(tmp_path: Path, *, enabled: bool) -> Path:
    variant = "on" if enabled else "off"
    payload = {
        "flags": {
            DECK_PUBLISH_FLAG: {
                "state": "ENABLED",
                "variants": {"on": True, "off": False},
                "defaultVariant": variant,
            }
        }
    }
    path = tmp_path / "flags.json"
    path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    return path


def _session_cookies(*, sub: str, groups: list[str]) -> dict[str, str]:
    store = SessionStore()
    store[IDP_TOKEN_CLAIMS_SESSION_KEY] = {"sub": sub, "groups": groups}
    store.save()
    session_key = store.session_key
    assert session_key is not None
    name = getattr(settings, "SESSION_COOKIE_NAME", "sessionid")
    return {str(name): session_key}


def _herald_get(
    path: str,
    *,
    headers: dict[str, str] | None = None,
    cookies: dict[str, str] | None = None,
):
    async def _call():
        app = station_application("herald", 1)
        transport = ASGITransport(app=app)
        async with AsyncClient(
            transport=transport, base_url="http://testserver"
        ) as client:
            return await client.get(path, headers=headers or {}, cookies=cookies or {})

    try:
        return asyncio.run(_call())
    finally:
        from django.db import connections

        connections.close_all()


@pytest.fixture
def deck_export_row(db) -> DeckExport:
    return DeckExport.objects.create(
        slug="pyforge-herald",
        topic="pyforge-herald",
        kind="html",
        export_date="2026-09-28",
        size=5,
        content_type="text/html",
        sha256="b" * 64,
        source_commit="deadbeef",
        published_at=datetime(2026, 9, 28, tzinfo=UTC),
    )


@override_settings(
    PYFORGE_ASSERTION_PRIVATE_KEY=GOLDEN_PRIVATE_PEM,
    PYFORGE_ASSERTION_PUBLIC_KEY=GOLDEN_PUBLIC_PEM,
)
def test_list_requires_identity(
    deck_export_row, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(_flag_tree(tmp_path, enabled=True)))
    response = _herald_get("/stations/herald/api/v1/deck-exports")
    assert response.status_code == HTTPStatus.UNAUTHORIZED


@override_settings(
    PYFORGE_ASSERTION_PRIVATE_KEY=GOLDEN_PRIVATE_PEM,
    PYFORGE_ASSERTION_PUBLIC_KEY=GOLDEN_PUBLIC_PEM,
)
def test_list_forbidden_without_herald_role(
    deck_export_row, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(_flag_tree(tmp_path, enabled=True)))
    token = PortalClient().emit(
        "other-user",
        [prefixed_station("steward")],
        "herald",
        private_pem=GOLDEN_PRIVATE_PEM,
    )
    response = _herald_get(
        "/stations/herald/api/v1/deck-exports",
        headers={"Authorization": f"Bearer {token}"},
    )
    assert response.status_code == HTTPStatus.FORBIDDEN


@override_settings(
    PYFORGE_ASSERTION_PRIVATE_KEY=GOLDEN_PRIVATE_PEM,
    PYFORGE_ASSERTION_PUBLIC_KEY=GOLDEN_PUBLIC_PEM,
)
def test_list_returns_projection_with_bearer(
    deck_export_row,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(_flag_tree(tmp_path, enabled=True)))
    token = PortalClient().emit(
        "herald-operator",
        [prefixed_station("herald")],
        "herald",
        private_pem=GOLDEN_PRIVATE_PEM,
    )
    response = _herald_get(
        "/stations/herald/api/v1/deck-exports",
        headers={"Authorization": f"Bearer {token}"},
    )
    assert response.status_code == HTTPStatus.OK
    body = response.json()
    assert len(body) == 1
    assert body[0]["sha256"] == "b" * 64
    assert "access-control-allow-origin" not in {k.lower() for k in response.headers}


@override_settings(
    PYFORGE_ASSERTION_PRIVATE_KEY=GOLDEN_PRIVATE_PEM,
    PYFORGE_ASSERTION_PUBLIC_KEY=GOLDEN_PUBLIC_PEM,
)
def test_list_returns_projection_with_portal_session(
    deck_export_row,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(_flag_tree(tmp_path, enabled=True)))
    cookies = _session_cookies(
        sub="herald-operator",
        groups=[prefixed_station("herald")],
    )
    response = _herald_get(
        "/stations/herald/api/v1/deck-exports",
        cookies=cookies,
    )
    assert response.status_code == HTTPStatus.OK
    assert response.json()[0]["sha256"] == "b" * 64


@override_settings(
    PYFORGE_ASSERTION_PRIVATE_KEY=GOLDEN_PRIVATE_PEM,
    PYFORGE_ASSERTION_PUBLIC_KEY=GOLDEN_PUBLIC_PEM,
)
def test_list_forbidden_with_portal_session_wrong_role(
    deck_export_row,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(_flag_tree(tmp_path, enabled=True)))
    cookies = _session_cookies(
        sub="other-user",
        groups=[prefixed_station("steward")],
    )
    response = _herald_get(
        "/stations/herald/api/v1/deck-exports",
        cookies=cookies,
    )
    assert response.status_code == HTTPStatus.FORBIDDEN


def _role_revoked_at_the_idp(request: object) -> dict[str, object]:
    """A wired userinfo hook: the identity provider no longer gives any role."""
    return {"sub": "herald-operator", "groups": []}


def _claims_unconfirmed(request: object) -> None:
    """A wired userinfo hook that cannot confirm the caller's claims."""
    return


@override_settings(
    PYFORGE_ASSERTION_PRIVATE_KEY=GOLDEN_PRIVATE_PEM,
    PYFORGE_ASSERTION_PUBLIC_KEY=GOLDEN_PUBLIC_PEM,
    IDP_USERINFO=_role_revoked_at_the_idp,
)
def test_list_forbidden_once_the_idp_no_longer_gives_the_role(
    deck_export_row,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Steward Story 133.4: the roles come through the configured claims getter.

    The session still holds the herald role it was given at login; the live
    re-read production wires (``IDP_USERINFO``) says it is gone.
    """
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(_flag_tree(tmp_path, enabled=True)))
    cookies = _session_cookies(
        sub="herald-operator",
        groups=[prefixed_station("herald")],
    )
    response = _herald_get(
        "/stations/herald/api/v1/deck-exports",
        cookies=cookies,
    )
    assert response.status_code == HTTPStatus.FORBIDDEN


@override_settings(
    PYFORGE_ASSERTION_PRIVATE_KEY=GOLDEN_PRIVATE_PEM,
    PYFORGE_ASSERTION_PUBLIC_KEY=GOLDEN_PUBLIC_PEM,
    IDP_USERINFO=_claims_unconfirmed,
)
def test_list_requires_identity_when_the_idp_cannot_confirm_the_session(
    deck_export_row,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(_flag_tree(tmp_path, enabled=True)))
    cookies = _session_cookies(
        sub="herald-operator",
        groups=[prefixed_station("herald")],
    )
    response = _herald_get(
        "/stations/herald/api/v1/deck-exports",
        cookies=cookies,
    )
    assert response.status_code == HTTPStatus.UNAUTHORIZED


@override_settings(
    PYFORGE_ASSERTION_PRIVATE_KEY=GOLDEN_PRIVATE_PEM,
    PYFORGE_ASSERTION_PUBLIC_KEY=GOLDEN_PUBLIC_PEM,
)
def test_routes_answer_404_when_flag_off(
    deck_export_row, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(_flag_tree(tmp_path, enabled=False)))
    token = PortalClient().emit(
        "herald-operator",
        [prefixed_station("herald")],
        "herald",
        private_pem=GOLDEN_PRIVATE_PEM,
    )
    headers = {"Authorization": f"Bearer {token}"}
    assert (
        _herald_get("/stations/herald/api/v1/deck-exports", headers=headers).status_code
        == HTTPStatus.NOT_FOUND
    )
    assert (
        _herald_get(
            f"/stations/herald/api/v1/deck-exports/{'b' * 64}", headers=headers
        ).status_code
        == HTTPStatus.NOT_FOUND
    )


@override_settings(
    PYFORGE_ASSERTION_PRIVATE_KEY=GOLDEN_PRIVATE_PEM,
    PYFORGE_ASSERTION_PUBLIC_KEY=GOLDEN_PUBLIC_PEM,
)
def test_stream_unknown_sha_is_not_found(
    deck_export_row,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(_flag_tree(tmp_path, enabled=True)))
    token = PortalClient().emit(
        "herald-operator",
        [prefixed_station("herald")],
        "herald",
        private_pem=GOLDEN_PRIVATE_PEM,
    )
    response = _herald_get(
        f"/stations/herald/api/v1/deck-exports/{'c' * 64}",
        headers={"Authorization": f"Bearer {token}"},
    )
    assert response.status_code == HTTPStatus.NOT_FOUND


@override_settings(
    PYFORGE_ASSERTION_PRIVATE_KEY=GOLDEN_PRIVATE_PEM,
    PYFORGE_ASSERTION_PUBLIC_KEY=GOLDEN_PUBLIC_PEM,
)
def test_stream_uses_memory_store(
    deck_export_row,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    import importlib

    deck_store = importlib.import_module("pyforge.herald.deck_store")

    monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(_flag_tree(tmp_path, enabled=True)))
    mem = deck_store.MemoryDeckStore()
    payload = b"<html>deck</html>"
    mem.put_bytes(f"sha256/{'b' * 64}", payload, content_type="text/html")
    monkeypatch.setattr(deck_store, "open_deck_store", lambda **_: mem)

    token = PortalClient().emit(
        "herald-operator",
        [prefixed_station("herald")],
        "herald",
        private_pem=GOLDEN_PRIVATE_PEM,
    )
    response = _herald_get(
        f"/stations/herald/api/v1/deck-exports/{'b' * 64}",
        headers={"Authorization": f"Bearer {token}"},
    )
    assert response.status_code == HTTPStatus.OK
    assert response.content == payload
    assert response.headers["content-type"].startswith("text/html")
    assert "filename=" in response.headers.get("content-disposition", "")


def test_refresh_writes_nothing_when_flag_off(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, db
) -> None:
    from django.core.management import call_command

    off = _flag_tree(tmp_path, enabled=False)
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(off))
    monkeypatch.setattr(
        "django_herald_portal.management.commands.refresh_deck_exports.evaluate_boolean",
        lambda _key, default=False: False,
    )
    call_command("refresh_deck_exports", slug=["pyforge-herald"])
    assert DeckExport.objects.count() == 0


def test_refresh_upserts_from_portal_runner(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path, db
) -> None:
    from django.core.management import call_command

    on = _flag_tree(tmp_path, enabled=True)
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(on))
    monkeypatch.setattr(
        "django_herald_portal.management.commands.refresh_deck_exports.evaluate_boolean",
        lambda _key, default=False: True,
    )

    sample = json.dumps(
        [
            {
                "topic": "pyforge-herald",
                "kind": "html",
                "date": "2026-09-28",
                "size": 9,
                "content_type": "text/html",
                "sha256": "d" * 64,
                "source_commit": "abc",
            }
        ]
    )

    def _fake_runner(
        *, station: str, argv: list[str], token: str, **_: object
    ) -> dict[str, str]:
        assert station == "herald"
        assert argv[:3] == ["deck", "exports", "pyforge-herald"]
        return {"stdout": sample}

    monkeypatch.setattr(
        "django_herald_portal.management.commands.refresh_deck_exports.deck_exports_json_runner",
        _fake_runner,
    )
    call_command("refresh_deck_exports", slug=["pyforge-herald"])
    row = DeckExport.objects.get(sha256="d" * 64)
    assert row.slug == "pyforge-herald"
    assert row.size == 9


def test_refresh_removes_stale_rows_for_slug(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path, db
) -> None:
    from django.core.management import call_command

    DeckExport.objects.create(
        slug="pyforge-herald",
        topic="pyforge-herald",
        kind="html",
        export_date="2026-09-27",
        size=1,
        content_type="text/html",
        sha256="e" * 64,
        source_commit="old",
        published_at=datetime(2026, 9, 27, tzinfo=UTC),
    )
    on = _flag_tree(tmp_path, enabled=True)
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(on))
    monkeypatch.setattr(
        "django_herald_portal.management.commands.refresh_deck_exports.evaluate_boolean",
        lambda _key, default=False: True,
    )

    sample = json.dumps(
        [
            {
                "topic": "pyforge-herald",
                "kind": "html",
                "date": "2026-09-28",
                "size": 9,
                "content_type": "text/html",
                "sha256": "d" * 64,
                "source_commit": "abc",
            }
        ]
    )

    def _fake_runner(
        *, station: str, argv: list[str], token: str, **_: object
    ) -> dict[str, str]:
        return {"stdout": sample}

    monkeypatch.setattr(
        "django_herald_portal.management.commands.refresh_deck_exports.deck_exports_json_runner",
        _fake_runner,
    )
    call_command("refresh_deck_exports", slug=["pyforge-herald"])
    assert not DeckExport.objects.filter(sha256="e" * 64).exists()
    assert DeckExport.objects.get(sha256="d" * 64).size == 9


def test_sync_rejects_a_bad_row_before_any_upsert() -> None:
    before = DeckExport.objects.count()
    missing = json.dumps([{"kind": "html", "size": 1}])
    with pytest.raises(ValueError, match="pyforge-herald export row 0 is missing"):
        sync_slug_exports("pyforge-herald", missing)
    bad_date = json.dumps(
        [
            {
                "sha256": "a" * 64,
                "date": "not-a-date",
                "kind": "html",
                "size": 1,
                "content_type": "text/html",
                "source_commit": "abc",
            }
        ]
    )
    with pytest.raises(ValueError, match="pyforge-herald export row 0 has a bad date"):
        sync_slug_exports("pyforge-herald", bad_date)
    assert DeckExport.objects.count() == before


def test_deck_exports_runner_checks_argv_exit_and_json(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    unused = "unused"
    with pytest.raises(ValueError, match="unexpected argv"):
        portal_runner.deck_exports_json_runner(
            station="herald", argv=["nope"], token=unused
        )

    class _Result:
        returncode = 1
        stderr = "no"
        stdout = ""

    monkeypatch.setattr(portal_runner.shutil, "which", lambda _name: None)

    seen: dict[str, list[str]] = {}

    def _run(cmd: list[str], **_kwargs: object) -> _Result:
        seen["cmd"] = cmd
        return _Result()

    monkeypatch.setattr(portal_runner.subprocess, "run", _run)
    with pytest.raises(RuntimeError, match="exited 1"):
        portal_runner.deck_exports_json_runner(
            station="herald", argv=["deck", "exports", "slug"], token=unused
        )
    _Result.returncode = 0
    _Result.stdout = "not-json"
    with pytest.raises(json.JSONDecodeError):
        portal_runner.deck_exports_json_runner(
            station="herald", argv=["deck", "exports", "slug"], token=unused
        )
    _Result.stdout = "[]"
    portal_runner.deck_exports_json_runner(
        station="herald", argv=["deck", "exports", "slug"], token=unused
    )
    assert seen["cmd"] == ["herald", "deck", "exports", "slug"]
