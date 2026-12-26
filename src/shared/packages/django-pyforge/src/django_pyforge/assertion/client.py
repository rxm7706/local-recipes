"""Portal emitter: in-process RS256 sign. Portals must not open HTTP to services."""

from __future__ import annotations

import os
import shutil
import subprocess
from collections.abc import Callable
from pathlib import Path
from typing import Any

from pyforge.core.loop_home import loop_home_root_override

InvokeRunner = Callable[..., dict[str, Any]]
StationJob = Callable[..., dict[str, Any]]

LAST_DIAGNOSE_TOOL = "last_diagnose"

_portal_jobs: dict[tuple[str, str], Callable[..., dict[str, Any]]] = {}

#: The top-level link `marshal init` lays in each loop home; its target names the home's station.
_HOME_LINK = Path("_bmad-output") / "implementation-artifacts"


def _linked_project(home: Path) -> str | None:
    """The project a loop home's link names, ``projects/<slug>/implementation-artifacts``, as marshal reads it
    (``cli/init.py``, ``_slug_from_symlink_target``); None for no link or a target of another shape."""
    try:
        parts = (home / _HOME_LINK).readlink().parts
    except OSError:
        return None
    if len(parts) == 3 and parts[0] == "projects" and parts[2] == _HOME_LINK.name:
        return parts[1]
    return None


def register_portal_job(station: str, tool: str, fn: Callable[..., dict[str, Any]]) -> None:
    """Bind an in-process portal job. Portals must not open HTTP to reach it."""
    _portal_jobs[(station, tool)] = fn


def lookup_portal_job(station: str, tool: str) -> Callable[..., dict[str, Any]]:
    try:
        return _portal_jobs[(station, tool)]
    except KeyError as exc:
        msg = f"no portal job for {station}/{tool}"
        raise KeyError(msg) from exc


def parse_recall_cli(stdout: str) -> dict[str, Any]:
    """Turn ``scribe recall`` stdout into cited portal results."""
    citation: str | None = None
    body: list[str] = []
    for line in stdout.splitlines():
        if line.startswith("[source: ") and line.endswith("]"):
            citation = line[len("[source: ") : -1]
        else:
            body.append(line)
    text = "\n".join(body).strip() or "no grounded answer found"
    grounded = citation is not None and text != "no grounded answer found"
    if text == "no grounded answer found":
        return {"grounded": False, "text": text, "citation": None}
    return {"grounded": grounded, "text": text, "citation": citation}


def recall_cli_argv(query: str, mode: str | None = None) -> list[str]:
    """Portal recall grammar. Story 12.1: never ``--kind``. Story 18.1:
    ``mode`` is optional and never defaults to planning or code."""
    pyforge = shutil.which("pyforge")
    argv = [pyforge, "scribe", "recall"] if pyforge else ["scribe", "recall"]
    if mode:
        argv.extend(["--mode", str(mode)])
    return [*argv, "--", query]  # Story 119.2: a query is never read as a flag.


def _grammar_recall(payload: dict[str, Any]) -> dict[str, Any]:
    from django_pyforge.station_cli import ENVIRONMENT_ALLOWLIST

    query = str(payload.get("query", ""))
    raw_mode = payload.get("mode")
    mode = str(raw_mode) if raw_mode else None
    completed = subprocess.run(
        recall_cli_argv(query, mode=mode),
        capture_output=True,
        text=True,
        check=False,
        env={key: os.environ[key] for key in ("PATH", *ENVIRONMENT_ALLOWLIST) if key in os.environ},
    )
    if completed.returncode != 0:  # Story 119.2: a failed recall never reads as an answer.
        detail = completed.stderr.strip()[-500:]
        text = f"scribe recall failed (exit {completed.returncode}): {detail}"
        return {"grounded": False, "text": text, "citation": None}
    return parse_recall_cli(completed.stdout)


def _scribe_recall_job(
    *,
    assertion: str,
    payload: dict[str, Any] | None = None,
    **_: Any,
) -> dict[str, Any]:
    del assertion
    return _grammar_recall(payload or {})


register_portal_job("scribe", "recall", _scribe_recall_job)


def _default_station_job(
    *,
    station: str,
    job: str,
    payload: dict[str, Any],
    assertion: str,
) -> dict[str, Any]:
    from django_pyforge.assertion.crypto import verify_assertion
    from django_pyforge.assertion.schema import audience_for

    verify_assertion(assertion, audience=audience_for(station))
    registered = lookup_portal_job(station, job)
    return registered(assertion=assertion, payload=payload)


class PortalClient:
    """In-process portal client. Sign assertions; list provisioned loop homes.

    Station jobs that are not an MCP hop (read-only inventory) also go
    through this client — never raw HTTP and never a portal import of
    ``pyforge.*`` in ``src/platform/``. ``call`` is the named-job path:
    emit, verify, then the registered in-process job (or an injectable
    runner). ``start`` / ``get`` are the supervisor handle path.
    """

    def emit(
        self,
        sub: str,
        roles: list[str],
        station: str,
        *,
        private_pem: str | None = None,
    ) -> str:
        from django_pyforge.assertion.crypto import sign_assertion

        return sign_assertion(
            sub=sub,
            roles=roles,
            station=station,
            private_pem=private_pem,
        )

    def list_loop_homes(self) -> list[dict[str, str]]:
        """Return provisioned loop homes under ``BMAD_LOOP_HOME_ROOT``.

        In-process filesystem read only. No HTTP. A home is a child directory
        with the link ``marshal init`` lays (Story 1.4), and ``project`` is the
        station that link names.
        """
        root = self._loop_home_root()
        if root is None:
            return []
        try:
            if not root.is_dir():
                return []
            children = list(root.iterdir())
        except OSError:
            return []
        homes: list[dict[str, str]] = []
        for child in sorted(children, key=lambda path: path.name):
            project = _linked_project(child)
            if project is not None:
                homes.append({"slug": child.name, "path": str(child.resolve()), "project": project})
        return homes

    def _loop_home_root(self) -> Path | None:
        """The provisioned loop-home root, or None when the deploy declares none.

        Only ``BMAD_LOOP_HOME_ROOT`` names it. There is deliberately no
        home-directory fallback: the front door never scrapes laptop state
        (tests/test_supervisor_tables.py guards ``Path.home()`` here), and a
        container with no root declared simply lists no loop homes.
        """
        # Marshal Story 136.1 (CORE-CAP-15): the one resolver, asked for the override alone.
        return loop_home_root_override()

    def last_diagnose(
        self,
        sub: str,
        roles: list[str],
        station: str = "mason",
        *,
        private_pem: str | None = None,
    ) -> dict[str, Any]:
        """Return one last diagnose (or equivalent) via in-process emit + job."""
        from django_pyforge.assertion.crypto import verify_assertion
        from django_pyforge.assertion.schema import audience_for

        assertion = self.emit(sub, roles, station, private_pem=private_pem)
        verify_assertion(assertion, audience=audience_for(station))
        job = lookup_portal_job(station, LAST_DIAGNOSE_TOOL)
        return job(assertion=assertion)

    def invoke(
        self,
        sub: str,
        roles: list[str],
        station: str,
        argv: list[str],
        *,
        private_pem: str | None = None,
        runner: InvokeRunner | None = None,
    ) -> dict[str, Any]:
        """Emit, verify in-process, then project station argv (no HTTP)."""
        from django_pyforge.assertion.crypto import verify_assertion
        from django_pyforge.assertion.schema import audience_for

        token = self.emit(sub, roles, station, private_pem=private_pem)
        verify_assertion(token, audience=audience_for(station))
        if runner is not None:
            return runner(station=station, argv=argv, token=token)
        return self._argv_projection(station, argv)

    @staticmethod
    def _argv_projection(station: str, argv: list[str]) -> dict[str, Any]:
        slug = ""
        if station == "herald" and len(argv) >= 3 and argv[:2] == ["deck", "status"]:
            slug = argv[2]
        elif argv:
            slug = argv[-1]
        return {
            "slug": slug,
            "linked": False,
            "project_id": None,
            "sync": None,
            "last_pull": None,
            "stale_mirror": False,
        }

    def provision_list(
        self,
        *,
        cwd: str | Path | None = None,
    ) -> dict[str, tuple[str, ...]]:
        """Named pixi environments as ``steward provision --list`` (in-process)."""
        from pyforge.steward.provision import load_pixi_environments, repo_root

        return load_pixi_environments(cwd=cwd if cwd is not None else repo_root())

    def call(
        self,
        station: str,
        job: str,
        payload: dict[str, Any],
        *,
        sub: str,
        roles: list[str],
        private_pem: str | None = None,
        runner: StationJob | None = None,
    ) -> dict[str, Any]:
        assertion = self.emit(
            sub,
            roles,
            station,
            private_pem=private_pem,
        )
        run = runner or _default_station_job
        return run(
            station=station,
            job=job,
            payload=payload,
            assertion=assertion,
        )

    def start(
        self,
        *,
        station: str,
        sub: str,
        roles: list[str],
        tool: str,
        payload: dict[str, Any] | None = None,
        private_pem: str | None = None,
    ) -> str:
        """Emit an assertion, then publish through the supervisor. No HTTP."""
        from django_pyforge.supervisor import publish_start  # noqa: PLC0415

        assertion = self.emit(sub, roles, station, private_pem=private_pem)
        return publish_start(
            station=station,
            assertion=assertion,
            tool=tool,
            payload=payload,
        )

    def get(
        self,
        *,
        station: str,
        handle: str,
        sub: str,
        roles: list[str],
        private_pem: str | None = None,
    ) -> dict[str, Any]:
        """Emit a fresh assertion, then read the same supervisor run. No HTTP."""
        from django_pyforge.supervisor import get_run as supervisor_get_run  # noqa: PLC0415

        assertion = self.emit(sub, roles, station, private_pem=private_pem)
        return supervisor_get_run(station=station, handle=handle, assertion=assertion)
