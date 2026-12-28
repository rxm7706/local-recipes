"""Steward's `keys` duty-adapter module (AD-1/AD-2) — Epic 1's single file.

Story 1.2 slice: a host-scoped credential resolver (FR-7) and a drift-detection
primitive (FR-4) that AST-scans a Python source file for the historical
unconditional-injection shape `_http.py` had before commit ``a4137cdfa3``.
Both pieces delegate entirely to `.agents/skills/conda-forge-expert/scripts/
_http.py`'s ``auth_headers_for`` — this module decides only *host membership*
and *whether a function's header-attachment is gated*; it never builds its own
request/header logic (AD-1, AD-2: delegate, never reimplement).

Story 1.3 slice: `encrypt_file`/`decrypt_file`, thin subprocess wraps of the
real `age` CLI (AD-1/AD-3 — never vendored/reimplemented crypto), and a
second, distinct scan primitive — `PlaintextSecretFinding`, a small fixed
pattern table, `scan_file_for_secrets`/`scan_directory_for_secrets` — that
flags committed content plausibly matching a known secret shape. `KeysDuty`
is the `Duty`-conforming adapter `cli.py`'s `resolve_duty("keys")` now
returns, wiring `steward keys encrypt`/`steward keys decrypt`. There is still
no `steward keys audit` verb — Story 1.6 exposes both this module's findings
(`DriftFinding` and `PlaintextSecretFinding`) through one CLI verb.

Story 1.4 slice: `.steward/keys-inventory.yaml` (FR-5) — `KeyIdentityEntry`,
`InventoryError`, `load_inventory`/`save_inventory` (`yaml.safe_load`/
`safe_dump` only) — plus `generate_identity` (an `age-keygen` subprocess
wrap) and `rotate_identity`, which re-encrypts every secret an `issued`/
`active` scope owns onto a freshly generated identity and retires the old
one. Wired as `steward keys rotate --scope --new-identity [--inventory]`.
No calendar/cron/scheduler path exists anywhere in this module — rotation
is on-demand only (FR-3), pinned by `tests/meta/test_invariants.py`'s
`test_no_rotation_scheduler_exists`.

Story 1.5 slice: `format_inventory` — read-only text/`--json` rendering of
the inventory (`steward keys list`), built strictly from `KeyIdentityEntry`
fields; never opens `identity_path` or a `secrets` path, so a raw secret
value structurally cannot appear in either format (NFR-7).

Story 1.6 slice: `_run_audit`, wiring `steward keys audit --drift [--path]
--secrets <path>` onto the drift-detection (Story 1.2) and plaintext-secret
(Story 1.3) primitives directly — no new scan logic, only CLI dispatch and
result formatting. This is also this duty's dogfood target (the package's
own `pyforge-steward-dogfood` pixi task runs `steward keys audit --drift`
against this repo's own state).

Story 1.7 slice: `revoke_identity` — marks the `active` inventory entry for
a `--scope` `status="retired"` (a pure local record write, no cryptographic
operation, no network call, no third-party provider API client anywhere)
and `_remediation_for`, which prints provenance-appropriate (or, for a
recognized provider like JFrog, scope-name-specific) manual remediation
guidance alongside it. Epic 1 (Keys) is now complete: encrypt/decrypt
(1.3), rotate (1.4), list (1.5), audit (1.6), revoke (1.7).

Story 75.1 slice (CAP-164 / FR-37, AD-2 amended 2026-09-28): the GitHub
Enterprise host. `HostScopedCredential.bearer_token` lets an inventory-issued
enterprise identity be attached by this module itself, only for the enterprise
host `_http.py`'s `GITHUB_API_BASE_URL` row names (`enterprise_host`,
`enterprise_credential`); two `issued` scopes, `ghe-fleet-read` and
`ghe-fleet-pr-draft`, each with its own age payload; `steward keys exec` is the
only path that hands a token to another process (through the child's
environment, never argv/stdout/stderr/a log); `keys audit` reports one payload
serving both scopes. All of it ships behind the flag
`pyforge.steward.ghe_fleet_credentials`, read through `pyforge.core.flags`.
"""

from __future__ import annotations

import argparse
import ast
import contextlib
import fcntl
import functools
import importlib
import json
import os
import re
import stat
import subprocess
import sys
import tempfile
import tokenize
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from types import ModuleType
from urllib.parse import urlparse

import yaml
from pyforge.core.atomic_write import atomic_write
from pyforge.core.flags import read_boolean, require
from pyforge.core.process import PosixProcess, ProcessError

from .interfaces import DutyResult, render, verdict_details
from .skill_tree import CANONICAL as _SKILLS

# ── Bridge to the real, already-fixed `_http.py` (AD-2: delegate, never reimplement) ──

_HTTP_MODULE_MARKER = _SKILLS / "conda-forge-expert" / "scripts" / "_http.py"


def locate_http_module() -> Path:
    """Return the path to `.agents/skills/conda-forge-expert/scripts/_http.py`.

    Walks up from this file's own resolved location looking for the marker
    path, rather than hardcoding a fixed number of ``.parent`` hops — robust
    to whatever depth the installed/editable `pyforge-steward` package ends
    up at relative to the repo root.
    """
    here = Path(__file__).resolve()
    for ancestor in here.parents:
        candidate = ancestor / _HTTP_MODULE_MARKER
        if candidate.is_file():
            return candidate
    raise RuntimeError(
        f"keys.py: could not locate {_HTTP_MODULE_MARKER} by walking up from "
        f"{here} — this module must live inside a local-recipes checkout."
    )


@functools.cache
def http_bridge() -> ModuleType:
    """Resolve and return the real `_http.py` module, on first use, once.

    The delegate target + host row (AD-1/AD-2/AD-9). Locates `_http.py` through
    `locate_http_module`, puts its directory on ``sys.path`` if absent and
    imports it by name. Nothing here runs at import time, so importing this
    module (or `sync.py`, which takes `open_url` through this function) works
    in a package installed outside a local-recipes checkout and never depends
    on import order, which ``ruff --select I`` rewrites. Outside a checkout the
    first call raises `locate_http_module`'s ``RuntimeError`` naming the marker
    path; ``functools.cache`` does not cache a raised exception, so every
    call outside a checkout re-raises it.
    """
    scripts_dir = str(locate_http_module().parent)
    if scripts_dir not in sys.path:
        sys.path.insert(0, scripts_dir)
    return importlib.import_module("_http")


# ── Host-scoped credential resolver (FR-7) ──────────────────────────────────

# A bearer token becomes an HTTP header value and an environment value: printable
# ASCII with no whitespace (DEL and non-ASCII would later fail as a
# UnicodeEncodeError when the header is encoded).
_HEADER_TOKEN_RE = re.compile(r"[\x21-\x7e]+")


def _is_header_token(value: str) -> bool:
    """True for a non-empty run of printable ASCII without whitespace."""
    return _HEADER_TOKEN_RE.fullmatch(value) is not None


@dataclass(frozen=True)
class HostScopedCredential:
    """A credential explicitly scoped to a declared host allowlist.

    ``hosts`` is the ONLY gate `resolve_headers` honors — a URL whose host is
    not in this tuple never sees this credential's headers, even if the
    backing env var (e.g. ``JFROG_API_KEY``) is set. This is the reusable
    primitive `_http.py`'s per-call-site ``skip_auth`` opt-out did not provide:
    that parameter must be remembered at every call site, while this credential
    declares its allowlist once.

    Scope note: this gate decides *whether* ambient auth may attach to a URL
    at all. When the host is in-allowlist, `_http.py`'s auth chain still
    decides *which* ambient credential attaches (its JFrog env vars take
    priority for any host) — this primitive does not select headers per
    credential. Per-credential selection is a later-story concern (the
    dataclass does not yet carry the credential's identity).

    Matching is by exact canonical hostname — ports, brackets, and trailing
    root dots are normalized away, and subdomains of an entry do NOT match.

    ``bearer_token`` (Story 75.1, AD-2 amended 2026-09-28) is set only for an
    inventory-issued identity `keys` attaches itself — the GitHub Enterprise
    host, to which `_http.py`'s `auth_headers_for` never sends a GitHub token.
    It rides on the object (``repr=False``, ``compare=False``: never printed,
    never part of equality or the hash) so `resolve_headers` stays a pure host
    gate; unset, `resolve_headers` delegates to `auth_headers_for` unchanged.
    """

    hosts: tuple[str, ...]
    bearer_token: str | None = field(default=None, repr=False, compare=False)

    def __post_init__(self) -> None:
        if self.bearer_token is not None:
            # Never echo the value in a message: it is a secret.
            if not isinstance(self.bearer_token, str):
                raise TypeError("HostScopedCredential.bearer_token must be a string or None")
            if not _is_header_token(self.bearer_token):
                raise ValueError(
                    "HostScopedCredential.bearer_token must be a non-empty single token of printable "
                    "ASCII (no whitespace, control or non-ASCII characters — it becomes a header value)"
                )
        if isinstance(self.hosts, str) or not isinstance(self.hosts, tuple):
            raise TypeError(
                f"HostScopedCredential.hosts must be a tuple of hostnames, "
                f"got {type(self.hosts).__name__!r} — a bare string iterates "
                "per-character and silently never matches any real host"
            )
        if not self.hosts:
            raise ValueError(
                "HostScopedCredential.hosts must not be empty — an empty "
                "allowlist can never match any URL, silently disabling the "
                "credential"
            )
        if not all(isinstance(h, str) for h in self.hosts):
            raise TypeError("HostScopedCredential.hosts entries must all be strings")
        for h in self.hosts:
            if "/" in h:
                raise ValueError(
                    f"HostScopedCredential.hosts entry {h!r} looks like a URL "
                    "— entries must be bare hostnames (no scheme or path), or "
                    "the credential silently never matches"
                )
            if any(c.isspace() for c in h) or set(h) & set("@?#*"):
                raise ValueError(
                    f"HostScopedCredential.hosts entry {h!r} contains "
                    "characters that can never appear in a parsed URL "
                    "hostname — the credential would silently never match"
                )
            if not h.startswith("[") and h.count(":") == 1:
                port = h.rsplit(":", 1)[1]
                if not port.isdigit():
                    raise ValueError(
                        f"HostScopedCredential.hosts entry {h!r} looks "
                        f"port-qualified but {port!r} is not a numeric port "
                        "— a mistyped entry (e.g. 'https:host') would "
                        "otherwise silently never match, or match a "
                        "hostname the author never wrote"
                    )
            if not _canonical_host(h):
                raise ValueError(
                    f"HostScopedCredential.hosts entry {h!r} canonicalizes to "
                    "an empty hostname — it could never match a real host, "
                    "and would match hostname-less strings passed as URLs"
                )


def _canonical_host(host: str) -> str:
    """Lowercase, drop any port suffix, IPv6 brackets, and trailing root dot.

    Matches ``urlparse(url).hostname``'s own canonicalization (lowercase,
    unbracketed, no port) so a declared allowlist entry and the URL being
    checked compare on the same basis — without this, a `hosts` entry written
    with a port (e.g. ``"artifactory.example.com:8081"``) or a trailing-dot
    FQDN would never match and silently disable the credential. An IPv6
    literal keeps all its colon groups: only a bracketed suffix
    (``"[::1]:8081"``) or a single-colon ``host:port`` is treated as
    port-qualified — a bare multi-colon host is an address, and blindly
    ``rsplit``-ing it would collapse distinct IPv6 hosts into one. A
    single-colon suffix is stripped only when it is all digits (a real
    port): treating an arbitrary suffix as a port would mis-canonicalize a
    mistyped entry like ``"https:host"`` into ``"https"`` — a hostname the
    author never wrote (`__post_init__` rejects such entries loudly).
    """
    host = host.strip().lower()
    if host.startswith("["):
        end = host.find("]")
        host = host[1:end] if end != -1 else host[1:]
    elif host.count(":") == 1:
        base, _, port = host.rpartition(":")
        if port.isdigit():
            host = base
    return host.rstrip(".")


def resolve_headers(credential: HostScopedCredential, url: str) -> dict[str, str]:
    """Return the auth headers `_http.py` would produce for `url`, host-gated.

    Computes only whether `url`'s host is inside `credential.hosts`, then
    passes that decision straight through as `_http.py`'s existing
    ``skip_auth`` parameter (AD-2) — the header-building itself stays entirely
    inside `auth_headers_for`. Outside the allowlist: ``{}``, unconditionally,
    even when the matching env var is set. Inside the allowlist: whatever
    `auth_headers_for` resolves for that host (including ``{}`` if no
    credential env var is set).

    A credential that carries a `bearer_token` (an inventory-issued enterprise
    identity, Story 75.1) is the one exception: it returns
    ``{"Authorization": "Bearer <token>"}`` on an exact canonical-host match and
    ``{}`` otherwise, and never consults `auth_headers_for` or any ambient
    variable — a suffix or prefix look-alike of the host gets nothing.

    A `url` with no parseable hostname (e.g. a scheme-less string, which
    ``urlparse`` reads as all-path) fails closed to ``{}``; a malformed
    bracketed-IPv6 `url` raises ``ValueError`` from ``urlparse`` —
    propagated, not swallowed.
    """
    host = _canonical_host(urlparse(url).hostname or "")
    in_allowlist = host in {_canonical_host(h) for h in credential.hosts}
    if credential.bearer_token is not None:
        return {"Authorization": f"Bearer {credential.bearer_token}"} if in_allowlist else {}
    headers: dict[str, str] = http_bridge().auth_headers_for(url, skip_auth=not in_allowlist)
    return headers


# ── Drift-detection primitive (FR-4) ────────────────────────────────────────
#
# Targets exactly one defect shape — not a pluggable static-analysis
# framework. See "Design Notes" in this story's spec for the full heuristic;
# summarized here where the code implements it.


@dataclass(frozen=True)
class DriftFinding:
    """One occurrence of the pre-fix unconditional-injection shape."""

    function: str
    line: int
    message: str


def scan_source(source: str) -> list[DriftFinding]:
    """Scan Python `source` for the pre-fix unconditional-injection shape.

    For every function, walks its top-level statements in order looking for
    an ``os.environ``-sourced value assigned into a subscripted target (e.g.
    ``headers["X"] = os.environ["Y"]`` — not necessarily a variable literally
    named ``headers``) that is not preceded by a **scope gate** — a top-level
    ``if <cond>: return ...`` whose `<cond>` is not itself just a presence
    check of the same env var being read (e.g. ``if
    os.environ.get("JFROG_API_KEY"):`` guarding its own attachment is NOT a
    scope gate: it narrows on whether the secret exists, never on which host
    it may attach to). ``if skip_auth: return {}`` IS a scope gate, and once
    one is seen, no later statement in that function is flagged.

    This targets exactly the `_http.py` unconditional-injection shape, not
    general env-to-dict flows — it is deliberately not a general-purpose
    static-analysis framework (see this story's spec, "Never"), so it can
    still flag env-sourced dict assignments that have nothing to do with
    credentials if pointed at unrelated source.

    Raises ``SyntaxError`` on malformed `source` — propagated, not swallowed.
    """
    tree = ast.parse(source)
    findings: list[DriftFinding] = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            findings.extend(_scan_function(node))
    return findings


def scan_file(path: str | Path) -> list[DriftFinding]:
    """`scan_source` over the contents of the file at `path`.

    Opened with ``tokenize.open`` so a PEP 263 encoding cookie is honored —
    a non-UTF-8 source file is scanned rather than raising
    ``UnicodeDecodeError``.
    """
    with tokenize.open(path) as f:
        return scan_source(f.read())


def _scan_function(func: ast.FunctionDef | ast.AsyncFunctionDef) -> list[DriftFinding]:
    findings: list[DriftFinding] = []
    for stmt in func.body:
        if _is_scope_gate(stmt):
            break
        findings.extend(_find_credential_assignments(stmt, func.name))
    return findings


def _is_scope_gate(stmt: ast.stmt) -> bool:
    """A top-level ``if <cond>: return ...`` that is not an env-presence check.

    This is exactly what ``if skip_auth: return {}`` provides in the fixed
    `auth_headers_for`: everything after it is unreachable unless the gate
    condition is false, so nothing later in the function can be an
    *unconditional* attachment.
    """
    if not isinstance(stmt, ast.If):
        return False
    if _is_env_presence_check(stmt.test):
        return False
    return any(isinstance(inner, ast.Return) for inner in stmt.body)


def _is_env_presence_check(test: ast.expr) -> bool:
    """True if `test` is exactly ``os.environ.get(...)`` or ``os.environ[...]``."""
    if isinstance(test, ast.Call):
        func = test.func
        return isinstance(func, ast.Attribute) and func.attr == "get" and _is_os_environ_expr(func.value)
    if isinstance(test, ast.Subscript):
        return _is_os_environ_expr(test.value)
    return False


def _is_os_environ_expr(node: ast.expr) -> bool:
    """True if `node` is the expression ``os.environ``."""
    return (
        isinstance(node, ast.Attribute)
        and node.attr == "environ"
        and isinstance(node.value, ast.Name)
        and node.value.id == "os"
    )


def _reads_os_environ(node: ast.AST) -> bool:
    """True if ``os.environ[...]`` or ``os.environ.get(...)`` appears anywhere in `node`."""
    for sub in ast.walk(node):
        if isinstance(sub, ast.Subscript) and _is_os_environ_expr(sub.value):
            return True
        if (
            isinstance(sub, ast.Call)
            and isinstance(sub.func, ast.Attribute)
            and sub.func.attr == "get"
            and _is_os_environ_expr(sub.func.value)
        ):
            return True
    return False


def _find_credential_assignments(stmt: ast.stmt, func_name: str) -> list[DriftFinding]:
    """Recurse into `stmt` for header-dict assignments sourced from `os.environ`.

    Descends into ``if`` bodies (both branches) so a credential attachment
    nested inside a presence check (``if os.environ.get("X"): headers["Y"] =
    os.environ["X"]``) is still found — a presence check narrows on *whether
    the secret exists*, never on *which host it may attach to*, so it
    provides no host protection and the assignment beneath it is still
    unconditional with respect to the URL.
    """
    findings: list[DriftFinding] = []
    if isinstance(stmt, ast.Assign):
        for target in stmt.targets:
            if isinstance(target, ast.Subscript) and _reads_os_environ(stmt.value):
                findings.append(
                    DriftFinding(
                        function=func_name,
                        line=stmt.lineno,
                        message=(
                            f"{func_name}:{stmt.lineno} attaches a credential "
                            "header sourced from os.environ with no preceding "
                            "host-scope gate"
                        ),
                    )
                )
    elif isinstance(stmt, ast.If):
        for inner in (*stmt.body, *stmt.orelse):
            findings.extend(_find_credential_assignments(inner, func_name))
    return findings


# ── `age` subprocess primitives (FR-2) ──────────────────────────────────────
#
# Thin subprocess wraps of the real `age` CLI — no vendored/reimplemented
# crypto (AD-1, AD-3). Argument names mirror `age`'s own flags rather than
# inventing Steward-specific ones (see this story's spec, "Design Notes").
# `subprocess.CalledProcessError` is left to propagate here — caught only at
# the `KeysDuty` boundary — matching `scan_source`'s `SyntaxError` precedent
# of not swallowing errors at the primitive level.


def _reject_dash(role: str, value: str | Path) -> None:
    """Refuse `age`'s `-` stdin/stdout sentinel for a single named `role`.

    `-` survives the `--` separator (it is a positional value `age`/
    `age-keygen` special-case, not a flag), but every subprocess wrap in this
    module closes stdin and discards captured stdout — so `-` as an input
    would read the empty DEVNULL stream and `-` as an output would report
    success while the real payload vanished into the discarded capture. Both
    are silent data loss; raise instead. Generalized out of the original
    two-role `encrypt_file`/`decrypt_file` check (Story 1.3) so `rotate`'s
    single `--new-identity` path (Story 1.4) reuses the exact same message
    shape without a role-less pairwise loop.
    """
    if str(value) == "-":
        raise ValueError(
            f"{role} path '-' means stdin/stdout to age, which this "
            "wrapper closes/discards — pass a real path (e.g. ./-)"
        )


def _reject_stdio_sentinel(input_path: str | Path, output: str | Path) -> None:
    """`_reject_dash` for both of `encrypt_file`/`decrypt_file`'s paths."""
    _reject_dash("input", input_path)
    _reject_dash("output", output)


_AGE_TIMEOUT_S = 60


def _age_to(output: str | Path, argv: list[str], *, private: bool) -> None:
    """Run age into a sibling temp file and replace ``output`` only on success."""
    dest = Path(output)
    temporary = dest.with_name(f".{dest.name}.age-tmp")
    if "--" in argv:
        cut = argv.index("--")
        command = [*argv[:cut], "--output", str(temporary), *argv[cut:]]
    else:
        command = [*argv, "--output", str(temporary)]
    try:
        subprocess.run(
            command,
            check=True,
            capture_output=True,
            text=True,
            errors="replace",
            stdin=subprocess.DEVNULL,
            timeout=_AGE_TIMEOUT_S,
        )
        if private:
            os.chmod(temporary, 0o600)
        os.replace(temporary, dest)
        if private:
            os.chmod(dest, 0o600)
    except BaseException:
        temporary.unlink(missing_ok=True)
        raise


def encrypt_file(input_path: str | Path, *, recipient: str, output: str | Path) -> None:
    """`age --encrypt` `input_path` to `output` for `recipient`.

    Raises `subprocess.CalledProcessError` on a non-zero `age` exit (e.g. a
    malformed recipient) — propagated, not swallowed — and `ValueError` for a
    `-` input/output path (see `_reject_stdio_sentinel`). The `--` separator
    keeps a flag-shaped filename (`-r`) from being parsed as an `age` flag,
    the closed stdin keeps `age`'s stdin fallback from hanging an unattended
    run, and the lenient capture decode keeps a non-UTF-8 byte on `age`'s
    stderr (e.g. an echoed filename) from crashing the error path itself.
    """
    _reject_stdio_sentinel(input_path, output)
    _age_to(
        output,
        ["age", "--encrypt", "--recipient", recipient, "--", str(input_path)],
        private=False,
    )


def decrypt_file(input_path: str | Path, *, identity: str | Path, output: str | Path) -> None:
    """`age --decrypt` `input_path` to `output` using the identity at `identity`.

    Raises `subprocess.CalledProcessError` on a non-zero `age` exit — most
    notably an identity that does not match any recipient the file was
    encrypted to (`age: error: no identity matched any of the recipients`) —
    and `ValueError` for a `-` input/output path. `--`, the closed stdin, and
    the lenient capture decode: same rationale as `encrypt_file`.
    """
    _reject_stdio_sentinel(input_path, output)
    _age_to(
        output,
        ["age", "--decrypt", "--identity", str(identity), "--", str(input_path)],
        private=True,
    )


# ── Plaintext-secret scan primitive ─────────────────────────────────────────
#
# A small, fixed, named pattern table — not a pluggable/extensible rule
# engine (see this story's spec, "Never"). Targeted three known secret
# shapes: an Anthropic API key, a plaintext `age` identity (the exact
# unencrypted shape `encrypt_file` above exists to protect against), and a
# PEM private-key header; Story 118.9 adds four (see the table). This is `PlaintextSecretFinding`, deliberately a
# distinct type from `DriftFinding` above — a committed plaintext secret and
# an ungated credential-attachment code path are unrelated defect shapes, and
# a caller must never conflate them. Story 1.6 wires a CLI verb; this story
# only proves the primitive (mirrors how 1.2 framed its own drift scan).


@dataclass(frozen=True)
class PlaintextSecretFinding:
    """One line of file content plausibly matching a known secret shape."""

    path: Path
    line: int
    pattern_name: str
    message: str


# Story 118.9 (STEWRD-CAP-178) adds the shapes a cloud GitOps run can leak: a
# PEM private-key header in any case (a PGP `PRIVATE KEY BLOCK` included); a base64-encoded
# PEM block (`-----BEGIN` encodes to `LS0tLS1CRUdJ` then `Ti`, written with a one-letter class
# so this table never matches its own source) unless what follows encodes a public type (a
# certificate, a public key, a CRL, a certificate request, a PGP public block); GitHub tokens;
# and a Hetzner API token: exactly 64 alphanumerics with both cases, so a lowercase-hex sha256
# digest never matches, not bordered by `+`, `/` or a trailing `=`, so a run inside a base64
# string never matches, and not after an SRI `sha256-`/`sha384-`/`sha512-` (a sha384 is 64).
# Base64 wrapped at 64 characters, as PEM is, is the exception: each line is a run of its own,
# and about one line in eight has no `+` or `/` and matches. A tracked fixture holds its base64
# at another width (django-pyforge's `assertion/golden.py`, Story 118.10).
# Flags are inline (`(?i)`), never a `flags=` argument: `scripts/nic_config_secret_scan.py`
# reads this table from source and refuses any argument beyond the pattern.
_SECRET_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("anthropic-api-key", re.compile(r"sk-ant-[A-Za-z0-9_-]{20,}")),
    ("age-identity", re.compile(r"AGE-SECRET-KEY-1[A-Z0-9]{20,}")),
    ("pem-private-key-header", re.compile(r"(?i)-----BEGIN [A-Z0-9 ]*PRIVATE KEY(?: BLOCK)?-----")),
    (
        "pem-block-base64",
        # The lookahead is the base64 of ` CERTIFICAT`, ` PUBLIC KEY`, ` RSA PUBLIC KE`, ` X509 CR`,
        # ` TRUSTED CERTIFICATE`, ` NEW CERTIFICATE REQUES` and ` PGP PUBLIC KEY BLOC` after `-----BEGIN`.
        re.compile(
            r"LS0tLS1CRUdJ[T]i(?!BDRVJUSUZJQ0FU|BQVUJMSUMgS0VZ|BSU0EgUFVCTElDIEtF|BYNTA5IENS"
            r"|BUUlVTVEVEIENFUlRJRklDQVRF|BORVcgQ0VSVElGSUNBVEUgUkVRVUVT|BQR1AgUFVCTElDIEtFWSBCTE9D)"
        ),
    ),
    ("github-token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{36,}\b")),
    ("github-fine-grained-token", re.compile(r"\bgithub_pat_[A-Za-z0-9_]{22,}\b")),
    (
        "hetzner-api-token",
        re.compile(
            r"(?<![A-Za-z0-9+/])(?<!sha256-)(?<!sha384-)(?<!sha512-)"
            r"(?=[A-Za-z0-9]{0,63}[A-Z])(?=[A-Za-z0-9]{0,63}[a-z])[A-Za-z0-9]{64}(?![A-Za-z0-9+/=])"
        ),
    ),
)
# A match of these opens a key block, so redaction runs from it to the end of the line: a
# `\n`-escaped PEM printed on one line is masked with its header (Story 118.9).
_REDACT_TO_LINE_END: frozenset[str] = frozenset({"pem-private-key-header", "pem-block-base64"})
# A resolved value's own lines this long or longer are masked wherever they appear.
_MIN_REDACTED_LINE = 8
# A resolved value shorter than this is not masked literally: a one-character value would mask
# every occurrence of that character.
_MIN_REDACTED_VALUE = 4
_SCAN_MAX_BYTES = 16 * 1024 * 1024


def scan_file_for_secrets(path: str | Path) -> list[PlaintextSecretFinding]:
    """Scan the file at `path` for content matching `_SECRET_PATTERNS`.

    Reads raw bytes and decodes leniently (``errors="replace"``) rather than
    `scan_file`'s ``tokenize.open`` above — this primitive scans arbitrary
    file content, not just Python source, so a binary `.age` ciphertext
    sitting in the same directory must not crash the scan with a decode
    error. NUL bytes are stripped before matching so a UTF-16-encoded secret
    (interleaved NULs — e.g. a PowerShell-redirected key file) cannot
    silently scan as clean; other non-UTF-8 encodings remain out of scope.
    Lines split on ``\\n`` only (not ``str.splitlines``, which also splits on
    form feed/NEL/LS/PS) so a finding's `line` matches `grep -n`/editor
    numbering.
    """
    path = Path(path)
    size = path.stat().st_size
    if size > _SCAN_MAX_BYTES:
        return [
            PlaintextSecretFinding(
                path=path,
                line=0,
                pattern_name="oversize",
                message=f"{path} is {size} bytes, over the {_SCAN_MAX_BYTES}-byte scan cap",
            )
        ]
    return scan_text_for_secrets(path.read_bytes().decode("utf-8", errors="replace"), path)


def scan_text_for_secrets(text: str, label: str | Path) -> list[PlaintextSecretFinding]:
    """`scan_file_for_secrets` over text already in hand, each finding named by `label`.

    Story 118.9 (STEWRD-CAP-178): `deploy nic` scans the output of
    `git log -p` over the cloud GitOps range with the same pattern table. A finding
    names the label, the line and the pattern, never the matched value.
    """
    path = Path(label)
    text = text.replace("\x00", "")
    findings: list[PlaintextSecretFinding] = []
    for lineno, line in enumerate(text.split("\n"), start=1):
        for pattern_name, pattern in _SECRET_PATTERNS:
            for _match in pattern.finditer(line):
                findings.append(
                    PlaintextSecretFinding(
                        path=path,
                        line=lineno,
                        pattern_name=pattern_name,
                        message=(f"{path}:{lineno} matches the {pattern_name!r} plaintext-secret pattern"),
                    )
                )
    return findings


def redact_secret_shapes(text: str, values: tuple[str, ...] = ()) -> str:
    """`text` with each known secret value and each `_SECRET_PATTERNS` match replaced.

    Story 118.9 (STEWRD-CAP-178): the `deploy nic` summary carries
    `nic`'s last output line only through this, so neither a secret the verb
    resolved nor a secret-shaped value reaches the summary. A PEM-header match is masked to
    the end of its line first, before any literal mask can hide the header it keys on (a key
    JSON-dumped with `\\/` escapes matches no literal form). Then a multi-line value is masked
    whole, in its `\\n`-escaped form, and line by line (each line of at least
    `_MIN_REDACTED_LINE` characters); a value under `_MIN_REDACTED_VALUE` characters is not
    masked literally. The remaining patterns run last.
    """
    to_line_end = [(name, pattern) for name, pattern in _SECRET_PATTERNS if name in _REDACT_TO_LINE_END]
    for _name, pattern in to_line_end:
        text = re.compile(pattern.pattern + r"[^\n]*", pattern.flags).sub(_REDACTED, text)
    forms: set[str] = set()
    for value in values:
        if len(value) >= _MIN_REDACTED_VALUE:
            forms.update({value, value.replace("\n", "\\n")})
            forms.update(line.strip() for line in value.splitlines() if len(line.strip()) >= _MIN_REDACTED_LINE)
    for form in sorted(forms, key=len, reverse=True):
        text = text.replace(form, _REDACTED)
    for name, pattern in _SECRET_PATTERNS:
        if name not in _REDACT_TO_LINE_END:
            text = pattern.sub(_REDACTED, text)
    return text


_SCAN_PRUNE_DIRS = frozenset({".git", ".pixi", "node_modules"})


def scan_directory_for_secrets(directory: str | Path) -> list[PlaintextSecretFinding]:
    """`scan_file_for_secrets` over every regular file under `directory`.

    Recurses — a committed secret can land at any depth in a tree, not just
    the top level. A directory with no secret-shaped content returns ``[]``.

    Raises `NotADirectoryError` if `directory` doesn't exist or isn't a
    directory, and propagates any `OSError` from the walk, an entry `stat`,
    or a file read (e.g. an unreadable subtree, a dangling symlink) — an
    audit primitive must never let a typo'd path or a permission wall
    silently read as "clean" when it never actually scanned everything.
    `Path.walk` (not ``rglob``) because the glob machinery swallows
    per-directory `PermissionError`, and its symlink-traversal default
    changed across 3.12/3.13; `walk` propagates via ``on_error`` and (pinned
    explicitly) never descends into directory symlinks. File symlinks are
    still followed — the follow/no-follow policy is a Story 1.6 decision
    (see deferred-work) — but one whose target can't be stat'd raises
    instead of silently skipping.
    """
    directory = Path(directory)
    if not directory.is_dir():
        raise NotADirectoryError(f"scan_directory_for_secrets: not a directory: {directory}")

    def _propagate(error: OSError) -> None:
        raise error

    findings: list[PlaintextSecretFinding] = []
    for dirpath, dirnames, filenames in directory.walk(on_error=_propagate, follow_symlinks=False):
        dirnames[:] = sorted(name for name in dirnames if name not in _SCAN_PRUNE_DIRS)
        for name in sorted(filenames):
            path = dirpath / name
            # stat(), not is_file(): is_file() swallows OSError, so a dangling
            # symlink or one into an unreadable tree would silently scan as
            # "clean" — the exact failure mode this contract forbids. The
            # S_ISREG check still skips non-regular files (FIFOs, sockets) so
            # a blocking special file can't hang the scan.
            if stat.S_ISREG(path.stat().st_mode):
                findings.extend(scan_file_for_secrets(path))
    return findings


# ── Credential inventory + rotation (FR-3/FR-5) ─────────────────────────────
#
# `.steward/keys-inventory.yaml`, the tracked, repo-root config location
# (ARCHITECTURE-SPINE.md's Consistency Conventions table). Stores only
# identity NAME/SCOPE/PROVENANCE/STATUS/LAST_ROTATED and a filesystem
# pointer (`identity_path`) to the actual `age` identity file — never the
# identity's own secret-key CONTENT. `load_inventory`/`save_inventory` are
# `yaml.safe_load`/`yaml.safe_dump` only (never `yaml.load`/`unsafe_load`),
# mirroring `pyforge-warden`'s `waiver.py` precedent.

_INVENTORY_RELATIVE_PATH = Path(".steward/keys-inventory.yaml")


def repo_root() -> Path:
    """The local-recipes checkout root.

    Reuses `locate_http_module`'s own walk-up search: the module it finds
    lives at ``<repo_root>/.agents/skills/conda-forge-expert/scripts/
    _http.py``, four `.parent` hops down from that file — so the ancestor
    the walk already matched IS the repo root, recovered without a second
    filesystem walk.
    """
    return locate_http_module().parents[4]


def default_inventory_path() -> Path:
    """`.steward/keys-inventory.yaml` at the repo root."""
    return repo_root() / _INVENTORY_RELATIVE_PATH


@dataclass(frozen=True)
class KeyIdentityEntry:
    """One row of the credential inventory. Never carries a secret value —
    `identity_path` is a filesystem pointer, not key material."""

    name: str
    scope: str
    provenance: str  # "issued" | "observed"
    status: str  # "active" | "retired"
    last_rotated: str | None
    identity_path: str | None
    secrets: tuple[str, ...] = ()


class InventoryError(ValueError):
    """A malformed inventory file, or an operation the inventory can't
    satisfy (e.g. rotating a scope with no issued/active entry)."""


_VALID_PROVENANCE = ("issued", "observed")
_VALID_STATUS = ("active", "retired")


def load_inventory(path: str | Path) -> tuple[KeyIdentityEntry, ...]:
    """Load `.steward/keys-inventory.yaml`-shaped YAML from `path`.

    A missing file loads as ``()`` — mirrors `pyforge-warden`'s
    `load_waivers` precedent (no inventory yet is a normal, not an error,
    state). Raises `InventoryError` for a malformed document (not a mapping,
    a missing required field, or an unrecognized `provenance`/`status`
    value) — a corrupt inventory must never silently read as empty.
    """
    path = Path(path)
    if not path.is_file():
        return ()
    with path.open("r", encoding="utf-8") as f:
        document = yaml.safe_load(f) or {}
    if not isinstance(document, dict):
        raise InventoryError(f"{path}: top-level document must be a mapping, got {type(document).__name__}")
    entries: list[KeyIdentityEntry] = []
    for raw in document.get("identities") or []:
        if not isinstance(raw, dict):
            raise InventoryError(f"{path}: each identity entry must be a mapping")
        try:
            entry = KeyIdentityEntry(
                name=raw["name"],
                scope=raw["scope"],
                provenance=raw["provenance"],
                status=raw["status"],
                last_rotated=raw.get("last_rotated"),
                identity_path=raw.get("identity_path"),
                secrets=tuple(raw.get("secrets") or ()),
            )
        except KeyError as exc:
            raise InventoryError(f"{path}: identity entry missing required field {exc}") from exc
        if entry.provenance not in _VALID_PROVENANCE:
            raise InventoryError(f"{path}: identity {entry.name!r} has unknown provenance {entry.provenance!r}")
        if entry.status not in _VALID_STATUS:
            raise InventoryError(f"{path}: identity {entry.name!r} has unknown status {entry.status!r}")
        entries.append(entry)
    return tuple(entries)


def save_inventory(path: str | Path, entries: tuple[KeyIdentityEntry, ...]) -> None:
    """Write `entries` to `path` as `.steward/keys-inventory.yaml`-shaped YAML.

    Creates parent directories as needed. `yaml.safe_dump` only.

    Writes atomically via `pyforge.core.atomic_write` (Story 14.2, CORE-CAP-2 --
    the one shared temp-file-then-`os.replace` primitive, mkstemp-based) --
    review finding: a concurrent `load_inventory` reader (e.g. `steward keys
    list` running at the same moment as a `rotate`/`revoke`) could otherwise
    observe a partially written file mid-`yaml.safe_dump`. `os.replace` is
    atomic on POSIX, so a reader always sees either the fully-old or
    fully-new document, never a torn one.
    """
    path = Path(path)
    document = {
        "identities": [
            {
                "name": e.name,
                "scope": e.scope,
                "provenance": e.provenance,
                "status": e.status,
                "last_rotated": e.last_rotated,
                "identity_path": e.identity_path,
                "secrets": list(e.secrets),
            }
            for e in entries
        ]
    }

    def _write(tmp: Path) -> None:
        with tmp.open("w", encoding="utf-8") as f:
            yaml.safe_dump(document, f, sort_keys=False)

    atomic_write(path, _write)


@contextlib.contextmanager
def _locked_inventory(path: str | Path):
    """Hold an exclusive advisory lock (`fcntl.flock`) on `<path>.lock` for
    the duration of a read-modify-write cycle against the inventory at
    `path`.

    Review finding: `rotate_identity`/`revoke_identity` each did an
    independent load -> mutate -> `save_inventory` with no cross-process
    exclusion. Two concurrent invocations (e.g. two `steward keys rotate`
    calls for different scopes, or a race between `rotate` and `revoke`)
    could each load the SAME starting entries, mutate independently, and
    have the second `save_inventory` silently clobber the first's write --
    a lost update, with no error surfaced anywhere. This lock serializes
    the whole load-mutate-save cycle across processes on the same machine
    (POSIX `flock` is not effective over NFS; this tool's own credential
    store is local-only, so that limitation does not apply here).

    The lock file itself is never deleted (removing it would reopen a
    race between "another process still holds the fd" and "we just
    unlinked the path a new locker would create") -- an empty, permanently
    present `.keys-inventory.yaml.lock` sentinel is the accepted cost,
    mirroring the standard flock-sentinel idiom.
    """
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    lock_path = path.parent / f".{path.name}.lock"
    fd = os.open(lock_path, os.O_CREAT | os.O_RDWR, 0o666)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX)
        try:
            yield
        finally:
            fcntl.flock(fd, fcntl.LOCK_UN)
    finally:
        os.close(fd)


def generate_identity(output_path: str | Path) -> str:
    """`age-keygen -o output_path`; returns the newly generated identity's
    PUBLIC key (never its secret content).

    Raises `ValueError` for a `-` `output_path` (mirrors `_reject_dash`'s
    rationale for `age`'s own stdin/stdout sentinel), propagates
    `subprocess.CalledProcessError` on a non-zero `age-keygen` exit (e.g. the
    output path already exists and refuses overwrite), and raises
    `RuntimeError` if `age-keygen` exits 0 but emits no ``Public key: ``
    line on stderr (an unexpected shape this wrapper does not silently
    tolerate).
    """
    _reject_dash("output", output_path)
    result = subprocess.run(
        ["age-keygen", "-o", str(output_path)],
        check=True,
        capture_output=True,
        text=True,
        errors="replace",
        stdin=subprocess.DEVNULL,
    )
    try:
        pubkey_line = next(line for line in result.stderr.splitlines() if line.startswith("Public key: "))
    except StopIteration:
        raise RuntimeError(
            f"age-keygen exited 0 but wrote no 'Public key: ' line to stderr (stderr={result.stderr!r})"
        ) from None
    return pubkey_line.removeprefix("Public key: ")


def rotate_identity(inventory_path: str | Path, *, scope: str, new_identity_path: str | Path) -> KeyIdentityEntry:
    """Rotate the `issued`/`active` identity for `scope`.

    Generates a fresh `age` identity at `new_identity_path`, re-encrypts
    every secret path the current active entry lists (decrypt under the old
    identity, encrypt under the new one, staged entirely through a private
    `tempfile.TemporaryDirectory` — plaintext never lands anywhere durable),
    then rewrites the inventory: the old entry becomes `status="retired"`
    and a NEW entry (same `scope`, an incremented generation `name`) is
    appended as `status="active"`. Every secret decrypts under the new
    identity when this returns; none decrypts under the old one any more,
    because each `.age` file at that path has been overwritten in place.

    Raises `InventoryError` if no `issued`/`active` entry exists for `scope`
    (covers: no entry at all, an `observed` entry, or an already-`retired`
    one) OR if MORE THAN ONE such entry exists (an ambiguous/corrupt
    inventory is never resolved by silently acting on the first match),
    `ValueError` for a `-` `new_identity_path`, and propagates
    `subprocess.CalledProcessError` from `age-keygen`/`age` — never
    swallowed. A failure partway through re-encrypting a multi-secret scope
    leaves the inventory UNCHANGED (still pointing at the old, still-valid
    identity) and the already-processed secrets re-encrypted — a known,
    deliberately unsolved non-atomicity (see this story's spec, "Never").

    The whole load-mutate-save cycle holds `_locked_inventory`'s exclusive
    lock (review finding: two concurrent `rotate`/`revoke` invocations
    against the same inventory previously raced, one silently clobbering
    the other's write).
    """
    _reject_dash("new_identity_path", new_identity_path)

    with _locked_inventory(inventory_path):
        entries = load_inventory(inventory_path)

        candidates = [
            entry
            for entry in entries
            if entry.scope == scope and entry.provenance == "issued" and entry.status == "active"
        ]
        if not candidates:
            raise InventoryError(f"rotate: no issued/active identity found for scope {scope!r} in {inventory_path}")
        if len(candidates) > 1:
            # Review finding: silently acting on the first match (a
            # for/break loop) would rotate ONE of several ambiguous active
            # entries and leave the other(s) untouched but indistinguishable
            # from the real one in `steward keys list` -- a corrupt/
            # hand-edited inventory must never be resolved silently.
            raise InventoryError(
                f"rotate: {len(candidates)} issued/active identities found for "
                f"scope {scope!r} in {inventory_path} (expected exactly one) -- "
                "the inventory is ambiguous or corrupt; resolve by hand before "
                "rotating"
            )
        active = candidates[0]
        if not active.identity_path:
            raise InventoryError(
                f"rotate: identity {active.name!r} (scope {scope!r}) has no "
                "identity_path recorded — cannot decrypt its secrets"
            )

        new_pubkey = generate_identity(new_identity_path)

        with tempfile.TemporaryDirectory(prefix="steward-keys-rotate-") as tmpdir:
            staging = Path(tmpdir)
            for index, secret_path_str in enumerate(active.secrets):
                secret_path = Path(secret_path_str)
                staged_plaintext = staging / f"secret-{index}"
                decrypt_file(secret_path, identity=active.identity_path, output=staged_plaintext)
                encrypt_file(staged_plaintext, recipient=new_pubkey, output=secret_path)

        same_scope_count = sum(1 for e in entries if e.scope == scope)
        generation = same_scope_count + 1
        new_name = scope if generation == 1 else f"{scope}-{generation}"
        now = datetime.now(timezone.utc).isoformat()

        retired = KeyIdentityEntry(
            name=active.name,
            scope=active.scope,
            provenance=active.provenance,
            status="retired",
            last_rotated=active.last_rotated,
            identity_path=active.identity_path,
            secrets=active.secrets,
        )
        new_entry = KeyIdentityEntry(
            name=new_name,
            scope=scope,
            provenance="issued",
            status="active",
            last_rotated=now,
            identity_path=str(new_identity_path),
            secrets=active.secrets,
        )

        updated = tuple(retired if e is active else e for e in entries) + (new_entry,)
        save_inventory(inventory_path, updated)
        return new_entry


# ── Inventory display (FR-5/NFR-7, Story 1.5) ───────────────────────────────


def _entry_to_dict(entry: KeyIdentityEntry) -> dict[str, object]:
    """`entry`'s existing fields only — `identity_path`/`secrets` are
    filesystem pointers (Story 1.4's Design Notes), never key material or
    file content. This function never opens either path."""
    return {
        "name": entry.name,
        "scope": entry.scope,
        "provenance": entry.provenance,
        "status": entry.status,
        "last_rotated": entry.last_rotated,
        "identity_path": entry.identity_path,
        "secrets": list(entry.secrets),
    }


def format_inventory(entries: tuple[KeyIdentityEntry, ...], *, as_json: bool) -> str:
    """Render `entries` for `steward keys list`.

    `as_json=True`: a JSON array, one object per entry (all fields) —
    `[]` for an empty inventory, the correct machine-parseable empty state.
    `as_json=False`: an aligned text table (name/scope/provenance/status/
    last_rotated); a plain sentence for an empty inventory.

    Reads only `KeyIdentityEntry`'s own fields — never opens `identity_path`
    or any `secrets` entry, so a raw secret value cannot appear in either
    format (NFR-7; `tests/meta/test_invariants.py`'s
    `test_keys_list_output_never_contains_a_planted_secret_value` proves
    this by execution, not just by this docstring's claim).
    """
    if as_json:
        return json.dumps([_entry_to_dict(e) for e in entries], indent=2)
    if not entries:
        return "keys list: no identities in the inventory"
    header = f"{'NAME':<20} {'SCOPE':<20} {'PROVENANCE':<10} {'STATUS':<8} LAST_ROTATED"
    lines = [header]
    for e in entries:
        lines.append(f"{e.name:<20} {e.scope:<20} {e.provenance:<10} {e.status:<8} {e.last_rotated or '-'}")
    return "\n".join(lines)


# ── Revocation: a local record-and-guide action only (Story 1.7) ───────────
#
# NO third-party provider API client, NO network call, anywhere below. This
# is a pure filesystem read/write via load_inventory/save_inventory — see
# tests/meta/test_invariants.py's test_no_third_party_provider_api_client_
# imported for the regression-tested version of this claim.

_PROVENANCE_REMEDIATION: dict[str, str] = {
    "issued": (
        "this identity was Steward-issued, but revoking it only updates "
        "Steward's OWN record -- the age identity file itself can still "
        "decrypt anything it was ever used to encrypt. If any of its "
        "secrets need to stop being decryptable by it, run "
        "`steward keys rotate --scope {scope}` to re-encrypt them to a "
        "fresh identity."
    ),
    "observed": (
        "this is an observed (non-Steward-issued) credential -- Steward has "
        "no upstream API to revoke it. Rotate or revoke it directly at its "
        "own origin (the issuing provider's own dashboard/CLI), then update "
        "anywhere it is referenced."
    ),
}

# Scope-name-keyed overrides (substring match, case-insensitive) for a
# provider this epic already names by its own historical incident (the
# JFrog cross-host leak). Deliberately a small, literal, hand-curated table
# -- not a provider SDK, not a pluggable rule engine (mirrors the
# plaintext-secret pattern table's own restraint, Story 1.3).
_SCOPE_SPECIFIC_REMEDIATION: dict[str, str] = {
    "jfrog": "rotate the upstream JFrog token; this tool cannot call JFrog's revocation API.",
}


def _remediation_for(entry: KeyIdentityEntry) -> str:
    """The remediation text `revoke` prints for `entry`.

    A scope-name match against `_SCOPE_SPECIFIC_REMEDIATION` wins over the
    generic per-`provenance` text in `_PROVENANCE_REMEDIATION`.
    """
    scope_lower = entry.scope.lower()
    for keyword, guidance in _SCOPE_SPECIFIC_REMEDIATION.items():
        if keyword in scope_lower:
            return guidance
    return _PROVENANCE_REMEDIATION[entry.provenance].format(scope=entry.scope)


def revoke_identity(inventory_path: str | Path, *, scope: str) -> KeyIdentityEntry:
    """Mark the `active` identity for `scope` `status="retired"`.

    Works for BOTH `provenance == "issued"` and `"observed"` entries (unlike
    `rotate_identity`, which only ever touches `issued` ones) — revoke never
    re-encrypts anything, so there is no cryptographic operation that
    provenance would need to gate. Every field besides `status` is carried
    over unchanged; the retired entry stays in the inventory (visible via
    `steward keys list`) rather than being removed — "leaves a record, not a
    silent gap."

    Raises `InventoryError` if no `active` entry exists for `scope` (no
    entry at all, or every entry for that scope is already `retired`) OR if
    MORE THAN ONE active entry exists for `scope` (never resolved by
    silently acting on the first match) — never a silent no-op on a repeat
    call. Holds `_locked_inventory`'s exclusive lock across the whole
    load-mutate-save cycle (see `rotate_identity`'s identical review-finding
    note).
    """
    with _locked_inventory(inventory_path):
        entries = load_inventory(inventory_path)

        candidates = [entry for entry in entries if entry.scope == scope and entry.status == "active"]
        if not candidates:
            raise InventoryError(f"revoke: no active identity found for scope {scope!r} in {inventory_path}")
        if len(candidates) > 1:
            # Review finding (mirrors rotate_identity's identical fix): a
            # scope with two active entries (e.g. an `issued` one and a
            # separately-recorded `observed` one sharing a name) must never
            # have the ambiguity resolved silently by revoking whichever
            # happens to appear first -- that would report success while
            # leaving the OTHER active credential for the same scope live.
            raise InventoryError(
                f"revoke: {len(candidates)} active identities found for scope "
                f"{scope!r} in {inventory_path} (expected exactly one) -- the "
                "inventory is ambiguous or corrupt; resolve by hand before "
                "revoking"
            )
        active = candidates[0]

        retired = KeyIdentityEntry(
            name=active.name,
            scope=active.scope,
            provenance=active.provenance,
            status="retired",
            last_rotated=active.last_rotated,
            identity_path=active.identity_path,
            secrets=active.secrets,
        )
        updated = tuple(retired if e is active else e for e in entries)
        save_inventory(inventory_path, updated)
        return retired


# ── The GitHub Enterprise host: two issued scopes, one delivery path (Story 75.1) ──
#
# CAP-164 / FR-37, AD-2 amended 2026-09-28. `_http.py`'s `auth_headers_for`
# never sends a GitHub token to a GHES host (it falls to the JFrog branch or
# netrc), and `_http.py` does not change here (no CFE retro is owed) — `keys`
# attaches its OWN inventory-issued identity, only for the one host the
# `GITHUB_API_BASE_URL` row names (AD-9: no Steward-owned URL config).
#
# Two scopes, each an `issued` inventory row with its own age payload (one
# token, one line, encrypted to that row's identity):
#   * `ghe-fleet-read`     — clone and contents read, for the fleet scan.
#   * `ghe-fleet-pr-draft` — pull-request drafts, ONLY for an approved proposal.
# The token's permissions are set when the operator issues it in GitHub
# Enterprise; nothing here calls GitHub (no provider API client).
#
# `steward keys exec` is the ONLY path that hands a token to another process,
# through the child's environment. The token never rides argv, stdout, stderr or
# a log; a secret is never accepted through a CLI flag.

GHE_FLAG_KEY = "pyforge.steward.ghe_fleet_credentials"
GHE_READ_SCOPE = "ghe-fleet-read"
GHE_PR_DRAFT_SCOPE = "ghe-fleet-pr-draft"
GHE_SCOPES: tuple[str, ...] = (GHE_READ_SCOPE, GHE_PR_DRAFT_SCOPE)

_PUBLIC_GITHUB_HOSTS = frozenset({"github.com", "api.github.com"})
# Ambient variables `gh` / git tooling read a GitHub token from — removed from a
# child's environment before the one scoped token is added.
_GHE_SCRUBBED_ENV: tuple[str, ...] = ("GITHUB_TOKEN", "GH_TOKEN", "GH_ENTERPRISE_TOKEN", "GITHUB_ENTERPRISE_TOKEN")
_EXEC_LOG_NAME = "keys-exec.log"
_REDACTED = "***"


def enterprise_host() -> str | None:
    """The GitHub Enterprise hostname, or ``None`` when no enterprise host resolves.

    The hostname of ``_http.resolve_github_api_urls()[0]`` when
    ``GITHUB_API_BASE_URL`` is set, that host is not ``github.com`` /
    ``api.github.com``, and the flag ``pyforge.steward.ghe_fleet_credentials``
    reads ON (`pyforge.core.flags`; OFF resolves no enterprise host, exactly
    github.com-only as before). Unset, nothing resolves.
    """
    if not read_boolean(GHE_FLAG_KEY):
        return None
    if not os.environ.get("GITHUB_API_BASE_URL"):
        return None
    urls = http_bridge().resolve_github_api_urls()
    if not urls:
        return None
    host = _canonical_host(urlparse(urls[0]).hostname or "")
    if not host or host in _PUBLIC_GITHUB_HOSTS:
        return None
    return host


def _active_issued(entries: tuple[KeyIdentityEntry, ...], scope: str) -> KeyIdentityEntry | None:
    """The one `issued`/`active` row for `scope`, or ``None``; more than one is ambiguous."""
    candidates = [e for e in entries if e.scope == scope and e.provenance == "issued" and e.status == "active"]
    if len(candidates) > 1:
        raise InventoryError(
            f"{len(candidates)} issued/active identities found for scope {scope!r} "
            "(expected exactly one) -- the inventory is ambiguous or corrupt; resolve by hand"
        )
    return candidates[0] if candidates else None


def find_shared_payloads(entries: tuple[KeyIdentityEntry, ...]) -> list[str]:
    """One finding per age payload that both GHE scopes' active `issued` rows list.

    Compares RESOLVED paths, so a symlink or a differently-spelled path to one
    file still counts. A shared payload means the read scope would hand a
    consumer the draft-capable token — `keys audit` reports it and `keys exec`
    refuses to run while it stands. Names paths only, never a value.
    """

    def paths(scope: str) -> set[Path]:
        return {
            Path(secret).resolve()
            for e in entries
            if e.scope == scope and e.provenance == "issued" and e.status == "active"
            for secret in e.secrets
        }

    shared = sorted(paths(GHE_READ_SCOPE) & paths(GHE_PR_DRAFT_SCOPE))
    return [
        f"scopes {GHE_READ_SCOPE!r} and {GHE_PR_DRAFT_SCOPE!r} share the payload {path} "
        "-- each scope needs its own age payload (issue two tokens)"
        for path in shared
    ]


def _read_payload_token(entry: KeyIdentityEntry) -> str:
    """Decrypt `entry`'s one age payload and return the token it holds.

    Plaintext lands only in a private (``0700``) temporary directory that is
    removed on return. Raises `InventoryError` for a row with no identity, not
    exactly one payload, or a payload that is not one single-token text line
    (the message never quotes the content), and propagates
    `subprocess.CalledProcessError` from `age` (e.g. no identity matched).
    """
    if not entry.identity_path:
        raise InventoryError(f"identity {entry.name!r} (scope {entry.scope!r}) has no identity_path recorded")
    if len(entry.secrets) != 1:
        raise InventoryError(
            f"identity {entry.name!r} (scope {entry.scope!r}) lists {len(entry.secrets)} payloads "
            "(expected exactly one age-encrypted token)"
        )
    with tempfile.TemporaryDirectory(prefix="steward-keys-exec-") as tmpdir:
        plaintext = Path(tmpdir) / "token"
        decrypt_file(entry.secrets[0], identity=entry.identity_path, output=plaintext)
        try:
            token = plaintext.read_text(encoding="utf-8").strip()
        except UnicodeDecodeError:
            raise InventoryError(f"the payload of scope {entry.scope!r} is not UTF-8 text") from None
    if not _is_header_token(token):
        raise InventoryError(
            f"the payload of scope {entry.scope!r} must hold exactly one token (one line of printable ASCII, no spaces)"
        )
    return token


def enterprise_credential(
    inventory_path: str | Path | None = None, scope: str = GHE_READ_SCOPE
) -> HostScopedCredential | None:
    """An issued enterprise identity as a `HostScopedCredential`, or ``None``.

    For in-process HTTP callers: ``resolve_headers(credential, url)`` then
    attaches ``Authorization: Bearer <token>`` only when the URL's canonical
    host is the enterprise host. ``None`` when no enterprise host resolves
    (flag OFF, ``GITHUB_API_BASE_URL`` unset or github.com) or the scope has no
    `issued`/`active` row. Only the read scope resolves here — the draft scope
    is delivered by `keys exec --approval` alone, so a `ValueError` for any
    other `scope`. Refuses (`InventoryError`) while both scopes share a payload.
    """
    if scope != GHE_READ_SCOPE:
        raise ValueError(
            f"enterprise_credential resolves only {GHE_READ_SCOPE!r}; "
            f"{scope!r} is delivered through `steward keys exec --approval <ref>` alone"
        )
    host = enterprise_host()
    if host is None:
        return None
    path = Path(inventory_path) if inventory_path else default_inventory_path()
    entries = load_inventory(path)
    entry = _active_issued(entries, scope)
    if entry is None:
        return None
    _refuse_shared_payloads(entries)
    return HostScopedCredential(hosts=(host,), bearer_token=_read_payload_token(entry))


def issued_row_refusal(name: str, inventory_path: str | Path | None = None) -> str | None:
    """Why `keys` refuses to resolve the credential `name`, or ``None`` when it may (Story 118.9).

    A credential on CAP-164's pattern (``GITOPS_DEPLOY_KEY``, STEWRD-CAP-178)
    resolves only while `.steward/keys-inventory.yaml` holds exactly one `issued`, `active`
    row named `name`; its scope and expiry are the operator's to record. Nothing here
    writes the inventory, and a message never carries a value.
    """
    path = Path(inventory_path) if inventory_path else default_inventory_path()
    try:
        entries = load_inventory(path)
    except (ValueError, yaml.YAMLError, OSError) as exc:
        return f"the credential inventory {path} cannot be read: {' '.join(str(exc).split())}"
    rows = [e for e in entries if e.name == name and e.provenance == "issued" and e.status == "active"]
    if not rows:
        return (
            f"{name} has no issued, active row in {path}; the operator records it there "
            "(scope and expiry theirs) before keys resolves it"
        )
    if len(rows) > 1:
        return f"{name} has {len(rows)} issued, active rows in {path}; exactly one may resolve"
    return None


def _refuse_shared_payloads(entries: tuple[KeyIdentityEntry, ...]) -> None:
    shared = find_shared_payloads(entries)
    if shared:
        raise InventoryError(f"{shared[0]} (run `steward keys audit --inventory <path>`)")


def _redact(text: str, token: str) -> str:
    return text.replace(token, _REDACTED)


def _append_exec_log(path: Path, *, scope: str, approval: str, argv0: str) -> None:
    """Append one journal line: UTC time, scope, approval reference, the child's `argv[0]`.

    Never the token. Approval and `argv0` are JSON-quoted with ``ensure_ascii``
    so a reference carrying a newline, U+2028, U+2029 or U+0085 (all of which
    ``str.splitlines`` splits on) cannot forge a second line. Raises `OSError` when the
    line cannot be written — the caller then refuses to start the child.
    """
    stamp = datetime.now(timezone.utc).isoformat()
    line = (
        f"{stamp} scope={scope} approval={json.dumps(approval, ensure_ascii=True)} "
        f"argv0={json.dumps(argv0, ensure_ascii=True)}\n"
    )
    path.parent.mkdir(parents=True, exist_ok=True)
    fd = os.open(path, os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o600)
    with os.fdopen(fd, "a", encoding="utf-8") as journal:
        journal.write(line)


def _run_exec(ns: argparse.Namespace) -> DutyResult:
    """`keys exec --scope <scope> [--approval <ref>] [--inventory <path>] -- <argv>` (Story 75.1).

    The only path that hands a token to another process. Flag OFF raises
    `FlagOff` (main() returns steward's usage code 2). The draft scope refuses
    (exit 2, the child never starts) without a non-empty `--approval`, and
    journals one line beside the inventory (`.steward/keys-exec.log` by
    default) before the child runs. The child's environment is the parent's
    minus the four ambient GitHub token variables, plus `GH_HOST` (the
    enterprise host) and `GH_ENTERPRISE_TOKEN` (the scope's token), run through
    `pyforge.core.process`; its streams are relayed with the token redacted and
    its exit code is returned through `details["exit_code"]` (a signal `-N`
    becomes `128 + N`, so main() never returns a negative code).
    """
    from .cli import EXIT_USAGE  # local, as budget.py does: cli.py imports keys.py lazily

    require(GHE_FLAG_KEY)

    def usage(message: str) -> DutyResult:
        return DutyResult(ok=False, summary=f"keys exec: {message}", details={"exit_code": EXIT_USAGE})

    scope = ns.scope
    if scope not in GHE_SCOPES:
        return usage(f"unknown scope {scope!r}; expected one of {', '.join(GHE_SCOPES)}")
    argv = list(getattr(ns, "argv", None) or ())
    if argv and argv[0] == "--":
        argv = argv[1:]
    if not argv:
        return usage("no command given (pass it after `--`)")
    approval = (getattr(ns, "approval", None) or "").strip()
    if scope == GHE_PR_DRAFT_SCOPE and not approval:
        return usage(f"scope {GHE_PR_DRAFT_SCOPE!r} needs --approval <ref> naming the approved proposal")

    host = enterprise_host()
    if host is None:
        return DutyResult(
            ok=False,
            summary="keys exec: GITHUB_API_BASE_URL names no GitHub Enterprise host (unset, or github.com)",
        )
    inventory_path = Path(ns.inventory) if getattr(ns, "inventory", None) else default_inventory_path()
    entries = load_inventory(inventory_path)
    entry = _active_issued(entries, scope)
    if entry is None:
        return DutyResult(
            ok=False,
            summary=f"keys exec: no issued/active identity found for scope {scope!r} in {inventory_path}",
        )
    _refuse_shared_payloads(entries)
    try:
        token = _read_payload_token(entry)
    except OSError as exc:
        return DutyResult(ok=False, summary=f"keys exec: cannot read the {scope!r} payload: {exc}")

    if scope == GHE_PR_DRAFT_SCOPE:
        try:
            _append_exec_log(inventory_path.parent / _EXEC_LOG_NAME, scope=scope, approval=approval, argv0=argv[0])
        except OSError as exc:
            return DutyResult(ok=False, summary=f"keys exec: cannot journal the draft use, refusing to run: {exc}")

    env = {k: v for k, v in os.environ.items() if k not in _GHE_SCRUBBED_ENV}
    env["GH_HOST"] = host
    env["GH_ENTERPRISE_TOKEN"] = token
    try:
        result = PosixProcess().run(argv, cwd=Path.cwd(), env=env)
    except ProcessError as exc:
        return DutyResult(ok=False, summary=f"keys exec: {_redact(str(exc), token)}")
    sys.stdout.write(_redact(result.stdout, token))
    sys.stdout.flush()
    sys.stderr.write(_redact(result.stderr, token))
    sys.stderr.flush()
    code = result.returncode if result.returncode >= 0 else 128 - result.returncode
    return DutyResult(ok=code == 0, summary="", details={"exit_code": code})


# ── KeysDuty (Duty-protocol adapter) ────────────────────────────────────────

_KEYS_VERBS: tuple[str, ...] = ("encrypt", "decrypt", "rotate", "list", "audit", "revoke", "exec")
# The two binaries `KeysDuty.run` reports as a duty failure when absent from PATH (Story 83.1).
_AGE_BINARIES: tuple[str, ...] = ("age", "age-keygen")


def _run_audit(ns: argparse.Namespace) -> DutyResult:
    """`keys audit --drift [--path] --secrets <path> [--inventory <path>]` (Story 1.6, 75.1).

    `--drift` always scans exactly one file (`--path`, defaulting to
    `locate_http_module()`'s delegate target) via `scan_file` — never a
    directory walk (AD-2/Never: not a general-purpose static-analysis
    framework). `--secrets <path>` dispatches on `is_dir()` onto
    `scan_directory_for_secrets`/`scan_file_for_secrets` (Story 1.3).
    Neither flag given degrades to `ok=True` naming the available flags
    (AD-7). `ok=False` iff at least one scan that ran reported a finding.

    Story 75.1: every audit also reads the inventory (``--inventory``, default
    the repo-root one) and reports one payload serving both GHE scopes, or an
    inventory it cannot read, as an `[inventory]` finding (``ok=False``; the
    requested scans still run). It prints `[inventory] clean` only when
    ``--inventory`` is given, so the flag-less and ``--drift``/``--secrets``
    output is otherwise unchanged; ``--inventory`` alone is a valid request.
    """
    inventory_path = Path(ns.inventory) if getattr(ns, "inventory", None) else default_inventory_path()
    try:
        inventory_findings = find_shared_payloads(load_inventory(inventory_path))
    except (ValueError, yaml.YAMLError, OSError) as exc:
        # InventoryError and UnicodeDecodeError are ValueErrors. A broken
        # inventory is one finding, never an early return: every requested scan
        # below still runs and reports.
        inventory_findings = [" ".join(str(exc).split())]

    if not ns.drift and not ns.secrets and not getattr(ns, "inventory", None) and not inventory_findings:
        nothing = {"ok": True, "drift": None, "secrets": None, "inventory": None}
        return DutyResult(ok=True, summary=render(ns, "keys audit: pass --drift and/or --secrets <path>", nothing))

    ok = True
    lines: list[str] = []
    blocks: dict[str, object] = {"drift": None, "secrets": None, "inventory": None}

    if ns.drift:
        target = Path(ns.path) if ns.path else locate_http_module()
        try:
            drift_findings = scan_file(target)
        except OSError as exc:
            return DutyResult(ok=False, summary=f"keys audit: [drift] {exc}")
        except SyntaxError as exc:
            return DutyResult(ok=False, summary=f"keys audit: [drift] {target}: {exc}")
        if drift_findings:
            ok = False
            lines.extend(f"[drift] {f.message}" for f in drift_findings)
        else:
            lines.append(f"[drift] clean: {target}")
        blocks["drift"] = {"target": str(target), "findings": [f.message for f in drift_findings]}

    if ns.secrets:
        secrets_target = Path(ns.secrets)
        try:
            if secrets_target.is_dir():
                secret_findings = scan_directory_for_secrets(secrets_target)
            else:
                secret_findings = scan_file_for_secrets(secrets_target)
        except OSError as exc:
            return DutyResult(ok=False, summary=f"keys audit: [secrets] {exc}")
        if secret_findings:
            ok = False
            lines.extend(f"[secrets] {f.message}" for f in secret_findings)
        else:
            lines.append(f"[secrets] clean: {secrets_target}")
        blocks["secrets"] = {"target": str(secrets_target), "findings": [f.message for f in secret_findings]}

    if inventory_findings:
        ok = False
        lines.extend(f"[inventory] {message}" for message in inventory_findings)
        blocks["inventory"] = {"path": str(inventory_path), "findings": list(inventory_findings)}
    elif getattr(ns, "inventory", None):
        lines.append(f"[inventory] clean: {inventory_path}")
        blocks["inventory"] = {"path": str(inventory_path), "findings": []}

    payload = {"ok": ok, **blocks}
    return DutyResult(ok=ok, summary=render(ns, "\n".join(lines), payload), details=verdict_details(ns))


class KeysDuty:
    """The real `keys` duty — dispatches `encrypt`/`decrypt` onto the `age`
    subprocess primitives above (and, Story 75.1, `exec` — the one token
    delivery path — behind the `pyforge.steward.ghe_fleet_credentials` flag:
    OFF raises `pyforge.core.flags.FlagOff`, which `main()` projects to its
    usage code 2; this adapter never chooses an exit code for it).

    Bare `steward keys` (no verb) reaches this adapter with no ``keys_verb``
    and degrades to `DutyResult(ok=True, ...)` naming the available verbs
    (AD-7 — dispatch never crashes on a missing/unrecognized verb). Via the
    CLI that is the only path into the degrade branch — argparse rejects an
    unknown verb with a usage error before dispatch — so the
    ``verb not in _KEYS_VERBS`` guard otherwise protects programmatic
    callers handing this adapter an arbitrary namespace. `age` failing
    (bad identity, bad file) is caught here as `subprocess.CalledProcessError`,
    and a rejected `-` sentinel path as `ValueError` — both reported as
    duty-level failures (bad input, not a broken Steward), never conflated
    with an internal crash (AD-8: that boundary is `cli.main()`'s alone).
    So is a missing binary (Story 83.1): `age` or `age-keygen` absent from
    PATH raises `FileNotFoundError` from the subprocess spawn, caught here by
    ``exc.filename`` and reported as `DutyResult(ok=False, ...)` naming the
    binary (exit 1); a `FileNotFoundError` for any other name propagates.
    """

    name = "keys"

    def run(self, ns: argparse.Namespace) -> DutyResult:
        verb = getattr(ns, "keys_verb", None)
        if verb not in _KEYS_VERBS:
            return DutyResult(
                ok=True,
                summary=f"keys: available verbs are {', '.join(_KEYS_VERBS)}",
            )
        try:
            if verb == "encrypt":
                encrypt_file(ns.file, recipient=ns.recipient, output=ns.output)
            elif verb == "decrypt":
                decrypt_file(ns.file, identity=ns.identity, output=ns.output)
            elif verb == "rotate":
                inventory_path = ns.inventory or default_inventory_path()
                entry = rotate_identity(inventory_path, scope=ns.scope, new_identity_path=ns.new_identity)
                # Names the new entry and where its identity file lives —
                # never the public key or any secret content (Boundaries &
                # Constraints: rotate never prints a secret value).
                text = (
                    f"keys rotate: scope {ns.scope!r} now active as {entry.name!r} (identity at {entry.identity_path})"
                )
                payload = {"scope": ns.scope, "name": entry.name, "identity_path": entry.identity_path}
                return DutyResult(ok=True, summary=render(ns, text, payload))
            elif verb == "list":
                inventory_path = ns.inventory or default_inventory_path()
                entries = load_inventory(inventory_path)
                return DutyResult(ok=True, summary=format_inventory(entries, as_json=ns.json))
            elif verb == "audit":
                return _run_audit(ns)
            elif verb == "exec":
                return _run_exec(ns)
            else:  # verb == "revoke"
                inventory_path = ns.inventory or default_inventory_path()
                entry = revoke_identity(inventory_path, scope=ns.scope)
                guidance = _remediation_for(entry)
                text = f"keys revoke: scope {ns.scope!r} ({entry.name!r}) marked retired.\n{guidance}"
                payload = {"scope": ns.scope, "name": entry.name, "status": entry.status, "remediation": guidance}
                return DutyResult(ok=True, summary=render(ns, text, payload))
        except ValueError as exc:
            return DutyResult(ok=False, summary=f"keys {verb}: {exc}")
        except subprocess.CalledProcessError as exc:
            stderr = (exc.stderr or "").strip()
            return DutyResult(
                ok=False,
                summary=f"keys {verb}: age exited {exc.returncode}: {stderr}",
            )
        except FileNotFoundError as exc:
            # Only the `age` / `age-keygen` subprocess spawn is a duty failure; any other
            # missing file (a bad input path is `age`'s own non-zero exit, above) is not
            # this clause's to catch and propagates to `cli.main()`'s boundary unchanged.
            if exc.filename not in _AGE_BINARIES:
                raise
            return DutyResult(
                ok=False,
                summary=f"keys {verb}: {exc.filename} not found on PATH -- install age (https://age-encryption.org) and retry",
            )
        return DutyResult(
            ok=True, summary=render(ns, f"keys {verb}: wrote {ns.output}", {"verb": verb, "wrote": ns.output})
        )
