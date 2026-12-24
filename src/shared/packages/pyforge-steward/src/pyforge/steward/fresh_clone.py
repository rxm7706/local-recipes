"""Story 31.3 / install-class CAP-29 — prove the documented fresh-clone class-path.

A recorded/scripted walk, never a chat transcript driving npm Installer
classes. Native commands must appear in install-matrix.md. After 30.2 the
dashboard class path is Kedro-Viz (operator console is Lane 1 ``/console/``),
not Guildhall generate.py. After atlas Story 30.1 the Kedro-Viz export is a
build product, never tracked: it is produced by ``viz-publish-stage`` and
reaches Pages as the ``kedro-viz-export`` workflow artifact, so the class is
runnable when that producer is wired -- a fresh clone has no export to find.
"""

from __future__ import annotations

import json
import re
import tomllib
from dataclasses import dataclass
from pathlib import Path

import yaml

from .provision import _read_module_set
from .skill_tree import MODULE_SET
from .suite import (
    INSTALL_CLASS_PLAYBOOK_REL,
    INSTALL_MATRIX_REL,
    SUITE_PACKAGES,
    probe_wired,
)
from .suite import (
    repo_root as suite_repo_root,
)

# The fold (Story 164.4) wrote the heading with the prefixed id; Story 165.5 reads it as written.
FRESH_CLONE_HEADING = "## Fresh-clone class-path (STEWRD-CAP-29)"
#: A native command in a code span: each must be cited in install-matrix.md. The matrix names no package runner, so one
#: written here is a failure of the proof (steward Story 173.3). The recipe build is the dashboards' native command.
NATIVE_CMD = re.compile(
    r"`((?:npx |npm |node |bmad-method |uv tool install |corepack |pnpm |cd |pixi run -e cfe recipe-build )[^`]+)`"
)
_IMPROVISED_INSTALLER = re.compile(r"\bnew\s+Installer\b|\bInstaller\s*\(")
#: A module or plugin the class-path provisions, by name: each is a row of the module set.
_PROVISIONED_ROW = re.compile(r"\bprovision\s+--(?:module|plugin)\s+([\w-]+)")
#: ``provision --runner`` provisions nothing: it answers with ``marshal init`` and a failure (Story 5.1).
_RETIRED_RUNNER = re.compile(r"\bprovision\s+--runner\b")
_LOOP_HOME_COMMAND = "marshal init"
_SKILL_FORGE_COMMAND = "steward provision --module skf"
_DELETED_DASHBOARD_TASKS = (
    "dashboard-gen",
    "dashboard-watch",
    "dashboard-check",
    "dashboard-drift-check",
)
#: The Kedro-Viz producer (atlas Story 30.1): the pixi task that stages the export and the
#: workflow that uploads it. The bmad-dashboard class is runnable when both are wired.
_KEDRO_VIZ_STAGE_TASK = "[feature.pyforge-atlas.tasks.viz-publish-stage]"
_KEDRO_VIZ_WORKFLOW_REL = ".github/workflows/kedro-viz-publish.yml"
_KEDRO_VIZ_ARTIFACT = "kedro-viz-export"
_SIX = (
    "bmad-method",
    "bmad-loop",
    "bmad-module-skill-forge",
    "bmad-labs-skills",
    "bmad-dashboard",
    "bmad-module-template",
)
_EXPECTED_WIRED = {
    "bmad-method": "present",
    "bmad-loop": "provisionable",
    "bmad-module-skill-forge": "present",
    # Story 46.9: the plugin-path probe now reads the real .claude/skills
    # census (Story 46.5's four consented dirs are actually provisioned in
    # this repo) instead of only the playbook-text check -- "wired", not the
    # stale "documented".
    "bmad-labs-skills": "wired",
    "bmad-module-template": "n/a",
}


class FreshCloneError(RuntimeError):
    """The documented class-path is missing, invented, or improvised."""


@dataclass(frozen=True)
class ClassOutcome:
    name: str
    expected: str
    actual: str | None
    ok: bool
    detail: str


@dataclass(frozen=True)
class FreshCloneReport:
    outcomes: tuple[ClassOutcome, ...]
    failures: tuple[str, ...]

    @property
    def ok(self) -> bool:
        return not self.failures

    def summary(self) -> str:
        if self.ok:
            rows = ", ".join(f"{o.name}={o.actual}" for o in self.outcomes)
            return f"provision --prove-class-path: PASS ({rows})"
        joined = "; ".join(self.failures)
        return f"provision --prove-class-path: FAIL ({joined})"

    def as_json(self) -> str:
        return json.dumps(
            {
                "ok": self.ok,
                "failures": list(self.failures),
                "outcomes": [
                    {
                        "name": o.name,
                        "expected": o.expected,
                        "actual": o.actual,
                        "ok": o.ok,
                        "detail": o.detail,
                    }
                    for o in self.outcomes
                ],
            },
            indent=2,
        )


def playbook_path(repo: Path) -> Path:
    return repo / INSTALL_CLASS_PLAYBOOK_REL


def matrix_path(repo: Path) -> Path:
    return repo / INSTALL_MATRIX_REL


def fresh_clone_section(playbook_text: str) -> str:
    idx = playbook_text.find(FRESH_CLONE_HEADING)
    if idx < 0:
        raise FreshCloneError(f"playbook missing {FRESH_CLONE_HEADING!r} — CAP-29 path is undocumented")
    rest = playbook_text[idx:]
    nxt = rest.find("\n## ", 1)
    return rest if nxt < 0 else rest[:nxt]


def native_fragments_in_section(section: str) -> tuple[str, ...]:
    return tuple(NATIVE_CMD.findall(section))


def _module_set_rows(repo: Path) -> set[str]:
    """The names of the rows of the checkout's module set; none when it has no module set, or one that does not read."""
    try:
        rows = _read_module_set(repo).get("source") or ()
    except RuntimeError:
        return set()
    return {str(row.get("name")) for row in rows if isinstance(row, dict)}


def _manifest_task_names(text: str) -> set[str]:
    """Every task name a pixi manifest defines: the top-level table, each feature's, and each target's of either, as a
    table header or an inline key (steward Story 159.4 and its review: the factory's tasks left `local-recipes`, so a
    retired task can return in any of them). A manifest that does not parse falls back to table headers."""
    try:
        manifest = tomllib.loads(text)
    except tomllib.TOMLDecodeError:
        return set(re.findall(r"^\[(?:feature\.[\w-]+\.)?(?:target\.[\w-]+\.)?tasks\.([\w-]+)\]", text, re.MULTILINE))
    tables = [manifest, *(f for f in (manifest.get("feature") or {}).values() if isinstance(f, dict))]
    names: set[str] = set()
    for table in tables:
        names.update(table.get("tasks") or {})
        for target in (table.get("target") or {}).values():
            if isinstance(target, dict):
                names.update(target.get("tasks") or {})
    return names


def _pixi_task_table_present(pixi: str, task: str) -> bool:
    """Whether the manifest defines ``task`` anywhere (``_manifest_task_names``)."""
    return task in _manifest_task_names(pixi)


def _scan_improvised(section: str, rows: set[str]) -> list[str]:
    failures: list[str] = []
    if _IMPROVISED_INSTALLER.search(section):
        failures.append("improvised npm Installer class in the documented class-path")
    failures.extend(
        f"documented class-path provisions {name!r}, and {MODULE_SET.as_posix()} holds no row of that name"
        for name in sorted(set(_PROVISIONED_ROW.findall(section)) - rows)
    )
    if _RETIRED_RUNNER.search(section):
        failures.append(f"documented class-path runs the retired provision --runner ({_LOOP_HOME_COMMAND} replaced it)")
    for task in _DELETED_DASHBOARD_TASKS:
        if re.search(rf"`pixi run {re.escape(task)}`", section):
            failures.append(f"documented class-path runs deleted pixi task {task}")
    return failures


def _uploads_artifact(workflow: Path, name: str) -> bool:
    """True when ``workflow`` has an ``actions/upload-artifact`` step uploading ``name``."""
    try:
        document = yaml.safe_load(workflow.read_text(encoding="utf-8"))
    except OSError, yaml.YAMLError:
        return False
    jobs = document.get("jobs") if isinstance(document, dict) else None
    for job in (jobs or {}).values():
        for step in (job or {}).get("steps") or []:
            if (
                isinstance(step, dict)
                and str(step.get("uses", "")).startswith("actions/upload-artifact")
                and (step.get("with") or {}).get("name") == name
            ):
                return True
    return False


def _kedro_viz_producer_failures(repo: Path, pixi: str) -> list[str]:
    """Why the Kedro-Viz producer is not wired; empty when it is (atlas Story 30.1)."""
    failures: list[str] = []
    if _KEDRO_VIZ_STAGE_TASK not in pixi:
        failures.append(f"pixi task table {_KEDRO_VIZ_STAGE_TASK} missing (the Kedro-Viz producer)")
    workflow = repo / _KEDRO_VIZ_WORKFLOW_REL
    if not workflow.is_file():
        failures.append(f"{_KEDRO_VIZ_WORKFLOW_REL} missing (the Kedro-Viz producer)")
    elif not _uploads_artifact(workflow, _KEDRO_VIZ_ARTIFACT):
        failures.append(f"{_KEDRO_VIZ_WORKFLOW_REL} uploads no {_KEDRO_VIZ_ARTIFACT} artifact")
    return failures


def _dashboard_runnable(repo: Path, playbook: str, pixi: str) -> ClassOutcome:
    """Runnable when the playbook documents the Kedro-Viz path and its producer is wired.

    The export itself (``docs/dashboard/kedro-viz/``) is a gitignored build product since atlas
    Story 30.1, so a fresh clone never has it and the proof never asks for it."""
    probe = probe_wired(repo, next(p for p in SUITE_PACKAGES if p.name == "bmad-dashboard"))
    failures: list[str] = []
    if _KEDRO_VIZ_ARTIFACT not in playbook:
        failures.append(f"playbook does not name the {_KEDRO_VIZ_ARTIFACT} workflow artifact")
    if "/console/" not in playbook:
        failures.append("playbook does not name Lane 1 /console/")
    failures.extend(_kedro_viz_producer_failures(repo, pixi))
    for task in _DELETED_DASHBOARD_TASKS:
        if _pixi_task_table_present(pixi, task):
            failures.append(f"resurrected pixi task table {task}")
    ok = not failures
    detail = probe.detail or ""
    if failures:
        detail = "; ".join(failures)
    return ClassOutcome(
        name="bmad-dashboard",
        expected="runnable",
        # Never "runnable" on a failure: the probe's own value is "runnable" whenever its pixi
        # task exists, which made the CI line read "expected 'runnable' got 'runnable'".
        actual="runnable" if ok else "not-runnable",
        ok=ok,
        detail=detail,
    )


def _resolve_repo(repo: Path | None) -> Path:
    """Prefer an explicit path, then cwd (CI checkout), then the installed-package walk."""
    if repo is not None:
        return Path(repo)
    cwd = Path.cwd()
    if (cwd / "pixi.toml").is_file() and (cwd / "_bmad-output").is_dir():
        return cwd
    return suite_repo_root()


def prove(repo: Path | None = None) -> FreshCloneReport:
    """Prove the six-class fresh-clone path against *repo* (default: this checkout)."""
    root = _resolve_repo(repo)
    failures: list[str] = []
    playbook = playbook_path(root)
    matrix = matrix_path(root)
    if not playbook.is_file():
        failures.append(f"missing playbook {INSTALL_CLASS_PLAYBOOK_REL}")
    if not matrix.is_file():
        failures.append("missing install-matrix.md")
    playbook_text = playbook.read_text(encoding="utf-8") if playbook.is_file() else ""
    matrix_text = matrix.read_text(encoding="utf-8") if matrix.is_file() else ""
    section = ""
    if playbook_text:
        try:
            section = fresh_clone_section(playbook_text)
        except FreshCloneError as exc:
            failures.append(str(exc))
    if section:
        failures.extend(_scan_improvised(section, _module_set_rows(root)))
        for fragment in native_fragments_in_section(section):
            if fragment not in matrix_text:
                failures.append(f"invented native fragment {fragment!r} not in install-matrix.md")
        if _LOOP_HOME_COMMAND not in section:
            failures.append(f"class-path does not cite {_LOOP_HOME_COMMAND} (the bmad-loop runner's home)")
        if _KEDRO_VIZ_ARTIFACT not in section:
            failures.append(f"class-path does not cite the {_KEDRO_VIZ_ARTIFACT} workflow artifact (Kedro-Viz)")
        if _SKILL_FORGE_COMMAND not in section:
            failures.append(f"class-path does not cite {_SKILL_FORGE_COMMAND} (Skill Forge's row)")

    pixi_text = (root / "pixi.toml").read_text(encoding="utf-8") if (root / "pixi.toml").is_file() else ""
    by_name = {p.name: p for p in SUITE_PACKAGES}
    outcomes: list[ClassOutcome] = []
    for name in _SIX:
        if name == "bmad-dashboard":
            outcomes.append(_dashboard_runnable(root, playbook_text, pixi_text))
            continue
        pkg = by_name[name]
        probe = probe_wired(root, pkg)
        expected = _EXPECTED_WIRED[name]
        actual = probe.value
        ok = actual == expected
        outcomes.append(
            ClassOutcome(
                name=name,
                expected=expected,
                actual=actual,
                ok=ok,
                detail=probe.detail or "",
            )
        )
    for outcome in outcomes:
        if not outcome.ok:
            failures.append(f"{outcome.name}: expected {outcome.expected!r} got {outcome.actual!r} ({outcome.detail})")
    return FreshCloneReport(outcomes=tuple(outcomes), failures=tuple(failures))
