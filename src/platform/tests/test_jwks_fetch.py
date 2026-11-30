"""JWKS fetch stays off the network until a verifier asks for keys."""

from __future__ import annotations

import importlib
import socket
import urllib.error

import pytest
from django_pyforge.assertion.exceptions import AssertionRefusedError
from django_pyforge.assertion.jwks import JWKSKeySet


@pytest.fixture(autouse=True)
def _keep_truststore_out_of_ssl(monkeypatch) -> None:
    """``_fetch_https`` injects truststore into ``ssl`` for the whole process.

    Left behind, a later SSL context in the same worker (botocore's, in
    ``test_object_store_seam.py``) recurses in ``ssl.SSLContext.options``.
    """
    try:
        truststore = importlib.import_module("truststore")
    except ImportError:
        return
    monkeypatch.setattr(truststore, "inject_into_ssl", lambda: None)


def test_fetch_https_sends_accept_and_a_ten_second_timeout(monkeypatch) -> None:
    seen: dict[str, object] = {}

    class _Body:
        def __enter__(self):
            return self

        def __exit__(self, *args):
            return False

        def read(self) -> bytes:
            return b'{"keys":[]}'

    def _open(request, timeout=None):
        seen["url"] = request.full_url
        seen["accept"] = request.get_header("Accept")
        seen["timeout"] = timeout
        return _Body()

    monkeypatch.setattr("urllib.request.urlopen", _open)
    text = JWKSKeySet("https://issuer.example/jwks")._fetch_https()  # noqa: SLF001
    assert text == '{"keys":[]}'
    assert seen == {
        "url": "https://issuer.example/jwks",
        "accept": "application/json",
        "timeout": 10,
    }


def test_fetch_https_maps_a_url_error(monkeypatch) -> None:
    def _open(*args, **kwargs):
        msg = "down"
        raise urllib.error.URLError(msg)

    monkeypatch.setattr("urllib.request.urlopen", _open)
    with pytest.raises(AssertionRefusedError, match="JWKS fetch failed"):
        JWKSKeySet("https://issuer.example/jwks")._fetch_https()  # noqa: SLF001


def test_importing_jwks_does_not_open_the_network(monkeypatch) -> None:
    def _boom(*args, **kwargs):
        msg = "network"
        raise AssertionError(msg)

    monkeypatch.setattr("urllib.request.urlopen", _boom)
    monkeypatch.setattr(socket, "create_connection", _boom)
    from django_pyforge.assertion import jwks  # noqa: PLC0415

    importlib.reload(jwks)
