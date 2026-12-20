"""Story 17.2, narrowed by steward Story 152.2: the herald home is a chrome projection.

The home used to ask herald for a deck's Claude Design link through ``PortalClient``.
That verb retired with the Design bridge (herald Story 67.3), and Story 152.2 takes the
call and its section off the home. What stays: the home answers 200 for the herald
station role and 403 without it.
"""

from __future__ import annotations

from http import HTTPStatus

from django.test import RequestFactory
from django_herald_portal import views as herald_views


def _herald_request() -> object:
    request = RequestFactory().get("/stations/herald/")
    # Story 42.5: group claims carry the prefixed namespace; a bare "herald"
    # is no station role and the view answers 403.
    request.idp_token_claims = {
        "sub": "herald-operator",
        "groups": ["pyforge:station:herald"],
    }
    request.idp_roles = ["pyforge:station:herald"]
    return request


def test_herald_home_renders_a_chrome_projection() -> None:
    response = herald_views.chrome_home(_herald_request())
    assert response.status_code == HTTPStatus.OK
    body = response.content.decode()
    assert 'id="herald-body"' in body
    assert 'data-console-home="pitch"' in body
    # The retired section and its fields carried ids under ``herald-deck-``.
    assert 'id="herald-deck-' not in body
    assert "herald-stale-mirror" not in body


def test_herald_home_without_role_is_forbidden() -> None:
    denied = RequestFactory().get("/stations/herald/")
    denied.idp_roles = ["pyforge:station:steward"]
    response = herald_views.chrome_home(denied)
    assert response.status_code == HTTPStatus.FORBIDDEN
