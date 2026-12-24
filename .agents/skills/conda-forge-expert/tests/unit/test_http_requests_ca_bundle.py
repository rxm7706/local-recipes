"""`REQUESTS_CA_BUNDLE` reaches the scripts' urllib calls, as `_http.py` says it does.

OpenSSL reads `SSL_CERT_FILE` by itself. Nothing in urllib reads `REQUESTS_CA_BUNDLE`, so on
2026-12-23 a machine with only that one set was refused by its own mirror. The server here is
one of this process on 127.0.0.1, with a certificate of a CA made for the test; the client is a
process of its own, because OpenSSL reads its environment and `_http` keeps state.
"""
from __future__ import annotations

import http.server
import os
import ssl
import subprocess
import sys
import threading
from pathlib import Path

import pytest

SCRIPTS = Path(__file__).resolve().parents[2] / "scripts"
_VARIABLES = ("REQUESTS_CA_BUNDLE", "SSL_CERT_FILE", "SSL_CERT_DIR")

_CLIENT = """
import sys
sys.path.insert(0, sys.argv[1])
if sys.argv[3] == "without-truststore":
    sys.modules["truststore"] = None
import urllib.request
import _http
_http.inject_ssl_truststore()
_http.inject_ssl_truststore()
for opened in (urllib.request.urlopen(sys.argv[2], timeout=20), _http.open_url(sys.argv[2], timeout=20)):
    with opened as response:
        print(response.read().decode())
"""


def _openssl(folder: Path, *args: str) -> None:
    """The `openssl` beside this interpreter: conda's python depends on the package that ships it."""
    subprocess.run([Path(sys.prefix) / "bin" / "openssl", *args], cwd=folder, check=True, capture_output=True)


@pytest.fixture(scope="module")
def mirror(tmp_path_factory):
    """The URL of an HTTPS server and the folder that holds `ca.pem`, the CA it is signed by."""
    folder = tmp_path_factory.mktemp("ca")
    key = ("-newkey", "ec", "-pkeyopt", "ec_paramgen_curve:prime256v1", "-nodes")
    for name in ("ca", "other"):
        _openssl(folder, "req", "-x509", *key, "-keyout", f"{name}.key", "-out", f"{name}.pem", "-days", "2",
                 "-subj", f"/CN=test {name}", "-addext", "keyUsage=critical,keyCertSign")
    _openssl(folder, "req", "-x509", *key, "-keyout", "server.key", "-out", "server.pem", "-days", "2",
             "-subj", "/CN=mirror", "-CA", "ca.pem", "-CAkey", "ca.key",
             "-addext", "basicConstraints=critical,CA:FALSE", "-addext", "subjectAltName=IP:127.0.0.1")
    (folder / "certs").mkdir()
    (folder / "certs" / "ca.pem").write_bytes((folder / "ca.pem").read_bytes())
    _openssl(folder, "rehash", "certs")

    class Answer(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_response(200)
            self.send_header("Content-Length", "2")
            self.end_headers()
            self.wfile.write(b"ok")

        def log_message(self, *args):
            pass

    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Answer)
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.load_cert_chain(folder / "server.pem", folder / "server.key")
    server.socket = context.wrap_socket(server.socket, server_side=True)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    yield f"https://127.0.0.1:{server.server_address[1]}/", folder
    server.shutdown()
    server.server_close()
    thread.join()


def _fetch(mirror, truststore: str, **variables: str) -> subprocess.CompletedProcess[str]:
    url, folder = mirror
    env = {
        name: value for name, value in os.environ.items()
        if name not in _VARIABLES and not name.lower().endswith("_proxy")
    }
    env.update({name: str(folder / value) for name, value in variables.items()}, NO_PROXY="127.0.0.1", no_proxy="127.0.0.1")
    return subprocess.run(
        [sys.executable, "-c", _CLIENT, str(SCRIPTS), url, truststore],
        env=env, capture_output=True, text=True, timeout=60, check=False,
    )


@pytest.mark.parametrize("truststore", ["with-truststore", "without-truststore"])
@pytest.mark.parametrize(
    "variables",
    [
        {"REQUESTS_CA_BUNDLE": "ca.pem"},
        {"REQUESTS_CA_BUNDLE": "certs"},
        {"SSL_CERT_FILE": "ca.pem"},
        {"REQUESTS_CA_BUNDLE": "ca.pem", "SSL_CERT_FILE": "other.pem"},
    ],
    ids=["bundle", "bundle-folder", "cert-file", "bundle-beside-another-cert-file"],
)
def test_the_named_ca_is_trusted(mirror, truststore, variables):
    done = _fetch(mirror, truststore, **variables)
    assert done.stdout.split() == ["ok", "ok"], done.stderr[-600:]


@pytest.mark.parametrize(
    "variables",
    [{}, {"REQUESTS_CA_BUNDLE": "other.pem"}, {"REQUESTS_CA_BUNDLE": "absent.pem"}],
    ids=["none", "another-ca", "missing-file"],
)
def test_an_unknown_ca_is_still_refused(mirror, variables):
    done = _fetch(mirror, "with-truststore", **variables)
    assert done.returncode != 0
    assert "CERTIFICATE_VERIFY_FAILED" in done.stderr
