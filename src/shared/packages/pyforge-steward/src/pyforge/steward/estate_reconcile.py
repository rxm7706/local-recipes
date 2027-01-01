"""``estate reconcile`` — regenerate derived surfaces and reconcile spec drift (Story 100.3)."""

from __future__ import annotations

import hashlib
import json
import os
import shlex
import sys
import time
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path
from typing import Any, Callable

from pyforge.core import planning_store
from pyforge.core.process import PosixProcess, ProcessError

from .estate import (
    EstateDeps,
    _ensure_flag,
    _journal_text,
    _list_journals,
    _load_journal,
    _refusal,
    _write_journal,
)
from .interfaces import DutyResult

EXIT_RECONCILE_CHECKS = 1

# The Dream whose measured matrix ``scripts/pixi_env_matrix.py`` writes. The script takes it only as ``--dream``
# (Story 108.1: a positional path made argparse exit 2 and the matrix never regenerated).
ENV_MATRIX_DREAM = "docs/dreams/pyforge-unifying-strategy.md"

WATCH_PATHS: tuple[str, ...] = (
    "pixi.toml",
    "pixi.lock",
    "environment.yaml",
    "docs/reference/library-llms-full.md",
    "docs/reference/bmad-estate-llms-full.md",
    ENV_MATRIX_DREAM,
    "docs/reference/environments.md",
    "docs/how-to/pixi-tasks.md",
    # a new page's row or a hand edit moves it; no docs generator writes it (doctor Story 30.6)
    "docs/map.yaml",
    "recipes/bmad-suite/recipe.yaml",
)

BASELINE_REL = Path("scripts") / ".spec-surface-baseline.json"


def _sha1(path: Path) -> str | None:
    if not path.is_file():
        return None
    return hashlib.sha1(path.read_bytes()).hexdigest()


def _fingerprints(root: Path, paths: tuple[str, ...]) -> dict[str, str | None]:
    return {rel: _sha1(root / rel) for rel in paths}


def _moved_paths(before: dict[str, str | None], after: dict[str, str | None]) -> set[str]:
    moved: set[str] = set()
    for rel in before:
        if before.get(rel) != after.get(rel):
            moved.add(rel)
    return moved


def _journal_moves_include(journal: dict[str, Any], predicate: Callable[[str], bool]) -> bool:
    for move in journal.get("moves") or []:
        if isinstance(move, dict) and predicate(str(move.get("package") or "")):
            return True
    return False


def _parse_bmad_suite_report(stdout: str | None) -> dict[str, Any] | None:
    if not stdout or not stdout.strip():
        return None
    try:
        data = json.loads(stdout)
    except json.JSONDecodeError:
        return None
    if not isinstance(data, dict) or not isinstance(data.get("members"), list):
        return None
    return data


def _bmad_suite_floor_summary(report: dict[str, Any]) -> list[str]:
    lines: list[str] = []
    for row in report.get("members") or []:
        if not isinstance(row, dict):
            continue
        name = row.get("name")
        floor_before = row.get("floor_before")
        floor = row.get("floor")
        source = row.get("source")
        if name is None or floor is None:
            continue
        if floor_before != floor:
            lines.append(f"{name} {floor_before} -> {floor} [{source}]")
    return lines


def _build_generators(
    journal: dict[str, Any], root: Path, *, journal_path: Path | None = None
) -> list[tuple[str, list[str], str | None]]:
    """Return ordered (label, argv, output_rel) rows; output_rel when stdout must be captured."""
    py = sys.executable
    gens: list[tuple[str, list[str], str | None]] = [
        (
            "environment.yaml",
            ["pixi", "project", "export", "conda-environment", "-e", "build"],
            "environment.yaml",
        ),
        ("library-catalog-floors", [py, "scripts/llms_full_check.py", "--fix-floors"], None),
        # scribe's own command, in the Guild env: the steward env the duty runs in has no ``pyforge.scribe``, so
        # ``sys.executable -m pyforge.scribe.cli`` always exited 1 (Story 108.1).
        ("bmad-estate-catalog", _guild_python("-m", "pyforge.scribe.cli", "catalog", "bmad-estate", "--write"), None),
    ]
    from pyforge.steward.shared_registries import pixi_pages_on_demand

    if not pixi_pages_on_demand():
        gens.extend(
            [
                ("env-matrix", [py, "scripts/pixi_env_matrix.py", "--update", "--dream", ENV_MATRIX_DREAM], None),
                ("docs-environments", [py, "scripts/docs_environments.py"], None),
                ("docs-pixi-tasks", [py, "scripts/docs_pixi_tasks.py"], None),
            ]
        )
    if _journal_moves_include(journal, lambda pkg: pkg == "pixi"):
        gens.append(("bump-pixi-version", [py, "scripts/bump_pixi_version.py"], None))
    if _journal_moves_include(journal, lambda pkg: pkg == "bmad-method" or pkg.startswith("bmad-")):
        argv = [py, ".agents/scripts/conda-forge-expert/bmad_suite_metapackage.py"]
        if journal_path is not None:
            argv.extend(["--journal", str(journal_path)])
        argv.append("--json")
        gens.append(("generate-bmad-suite", argv, None))
    return gens


def _guild_python(*args: str) -> list[str]:
    """A Guild-env Python argv. The steward env the duty runs in carries no ``pyforge.doctor`` or ``pyforge.scribe``,
    so the checks and the BMAD-estate catalog generator run in pyforge-guild."""
    return ["pixi", "run", "--as-is", "-x", "-e", "pyforge-guild", "python", *args]


GATING_CHECKS: tuple[tuple[str, list[str]], ...] = (
    ("llms-full-check", _guild_python("scripts/llms_full_check.py")),
    ("bmad-estate-check", _guild_python("scripts/bmad_estate_check.py")),
    ("pixi-env-matrix-check", _guild_python("scripts/pixi_env_matrix.py", "--check", "--dream", ENV_MATRIX_DREAM)),
    ("pixi-version-check", _guild_python("scripts/pixi_version_check.py")),
    ("target-version-check", _guild_python("scripts/target_version_check.py")),
    ("sbom-gaps-check", _guild_python("scripts/sbom_gap_derive.py")),
    ("platform-policy-suite-check", _guild_python("-m", "pyforge.doctor.sources", "platform-policy-suite")),
    ("pin-policy-check", _guild_python("scripts/pin_policy_check.py", "--check")),
    ("pixi-lock-check", ["pixi", "lock", "--check"]),
)


def _gating_checks() -> tuple[tuple[str, list[str]], ...]:
    from pyforge.steward.shared_registries import pixi_pages_on_demand

    if pixi_pages_on_demand():
        return tuple(item for item in GATING_CHECKS if item[0] != "pixi-env-matrix-check")
    return GATING_CHECKS


# Checks that run after the gating ones and never fail the reconcile; each is journaled with ``warn_only``.
# Empty since doctor Story 21.17 retired its one member, pixi-currency-staleness-check (2026-12-06).
WARN_CHECKS: tuple[tuple[str, list[str]], ...] = ()


def _memlog_has_frontmatter(memlog: Path) -> bool:
    if not memlog.is_file():
        return False
    text = memlog.read_text(encoding="utf-8")
    return text.startswith("---\n") and "\n---\n" in text[4:]


def specs_for_moved_paths(baseline: dict[str, Any], moved: set[str]) -> dict[str, set[str]]:
    """Map spec keys to the subset of ``moved`` paths that spec governs (baseline file keys)."""
    by_spec: dict[str, set[str]] = {}
    for spec_name, entry in baseline.items():
        if not isinstance(entry, dict):
            continue
        files = entry.get("files") or {}
        if not isinstance(files, dict):
            continue
        overlap = set(files).intersection(moved)
        if overlap:
            by_spec[spec_name] = overlap
    return by_spec


@dataclass(frozen=True)
class ReconcileSeams:
    memlog_append: Callable[[Path, str], int]
    git_add: Callable[[Path, list[str]], int]
    stamp_spec: Callable[[Path, str], int]


def _story_ticket_name(filename: str) -> str | None:
    """``story-<slug>.md`` for a Story ticket, plan, result or bookkeeping file."""
    if not filename.startswith("story-") or not filename.endswith(".md"):
        return None
    for suffix in ("-result.md", "-plan.md", "-bookkeeping.md"):
        if filename.endswith(suffix):
            return filename[: -len(suffix)] + ".md"
    return filename


def _stories_changed_under(initiative: Path, names: list[str]) -> list[Path]:
    found: list[Path] = []
    for name in names:
        ticket = _story_ticket_name(Path(name).name)
        if ticket is None:
            continue
        found.extend(p for p in initiative.glob(f"tickets/epic-*/tickets/{ticket}") if p.is_file())
    return list(dict.fromkeys(found))


def _unique_changed_story(memlog_path: Path) -> Path | None:
    """The unique Story this branch changed, or ``None``.

    Looks under ``memlog_path``'s initiative first, then across sibling
    initiatives, so a doctor Story that reconciles steward still names ``--story``.
    """
    initiative = memlog_path.parent
    repo = _repo_of(memlog_path)
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    names: list[str] = []
    for args in (
        ["git", "diff", "--name-only", "origin/main"],
        ["git", "diff", "--name-only", "HEAD"],
        ["git", "ls-files", "--others", "--exclude-standard"],
    ):
        try:
            proc = PosixProcess().run(args, cwd=repo, env=env)
        except ProcessError:
            continue
        if proc.returncode == 0:
            names.extend(proc.stdout.splitlines())
    unique = _stories_changed_under(initiative, names)
    if len(unique) == 1:
        return unique[0]
    if unique:
        return None
    parent = initiative.parent
    if not parent.is_dir():
        return None
    found: list[Path] = []
    for sibling in sorted(parent.iterdir()):
        if sibling == initiative or not sibling.is_dir():
            continue
        found.extend(_stories_changed_under(sibling, names))
    unique_across = tuple(dict.fromkeys(found))
    if len(unique_across) == 1:
        return unique_across[0]
    return None


def production_reconcile_seams(runner: Callable[[list[str], Path], Any]) -> ReconcileSeams:
    """The memlog, git-add and stamp seams the CLI duty runs; the dataclass defaults are no-ops."""

    def memlog_append(memlog_path: Path, text: str) -> int:
        argv = [
            sys.executable,
            "scripts/memlog.py",
            "append",
            "--path",
            str(memlog_path),
            "--type",
            "event",
            "--text",
            text,
        ]
        story = _unique_changed_story(memlog_path)
        if story is not None:
            argv.extend(["--story", str(story)])
        return int(runner(argv, _repo_of(memlog_path)).returncode)

    def git_add(root: Path, paths: list[str]) -> int:
        return int(runner(["git", "add", "--", *paths], root).returncode)

    def stamp_spec(root: Path, spec_name: str) -> int:
        argv = [sys.executable, "scripts/spec_surface_check.py", "--write-baseline", "--spec", spec_name]
        return int(runner(argv, root).returncode)

    return ReconcileSeams(memlog_append=memlog_append, git_add=git_add, stamp_spec=stamp_spec)


def initiative_memlog(root: Path, spec_name: str) -> Path:
    """The memlog a ``<project>/<spec>`` key's surface reconcile is written to: the initiative's ``.memlog.md``
    (Story 165.5; the fold of Story 164.4 put each Spec's memlog there). ``pyforge-guild`` keys the guild initiative."""
    project = spec_name.partition("/")[0]
    initiative = "guild" if project in ("guild", "pyforge-guild") else project
    return planning_store.initiative_dir(root, initiative) / ".memlog.md"


def _repo_of(memlog_path: Path) -> Path:
    """The repo root above the store folder that holds ``memlog_path``."""
    for parent in memlog_path.parents:
        if parent.name == "_bmad-output":
            return parent.parent
    return memlog_path.parent


@dataclass
class ReconcileDeps(EstateDeps):
    """Extra seams for reconcile (spec-surface, git add, memlog)."""

    read_baseline: Callable[[Path], dict[str, Any]] = field(
        default=lambda root: json.loads((root / BASELINE_REL).read_text(encoding="utf-8"))
    )
    memlog_append: Callable[[Path, str], int] = field(default=lambda _path, _text: 0)
    git_add: Callable[[Path, list[str]], int] = field(default=lambda _root, _paths: 0)
    stamp_spec: Callable[[Path, str], int] = field(default=lambda _root, _spec: 0)


def _run_generator(
    deps: ReconcileDeps,
    label: str,
    argv: list[str],
    output_rel: str | None,
    steps: list[dict],
) -> int:
    """Run one generator and journal it as the ``generate-bmad-suite`` row is: label, argv, exit, seconds."""
    started = time.monotonic()
    proc = deps.runner(argv, deps.root)
    if output_rel is not None and proc.returncode == 0:
        out_path = deps.root / output_rel
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(proc.stdout or "", encoding="utf-8")
    step: dict[str, Any] = {
        "label": label,
        "argv": list(argv),
        "exit": int(proc.returncode),
        "seconds": round(time.monotonic() - started, 3),
    }
    if proc.returncode != 0:
        step["error"] = "non-zero exit"
    steps.append(step)
    return int(proc.returncode)


def _exit_line(text: str | None, root: Path, *, limit: int = 300) -> str:
    """The line of a command's stderr that says why it stopped, portable and cut to *limit* characters.

    A command that exits with its own message says the file and the cause on
    the first line, and a parser's error then runs on for several more and ends
    in a caret; an uncaught error is a traceback whose last line names it, and
    an argument error prints the usage first and the error last. The journal is
    tracked, so the repository root and the home directory are cut from the
    line as they are from every row's ``output_tail``.
    """
    lines = [line.strip() for line in (text or "").splitlines() if line.strip()]
    if not lines:
        return ""
    says_why_last = lines[0].startswith("usage:") or any(
        line.startswith("Traceback (most recent call last)") for line in lines
    )
    return _journal_text(lines[-1] if says_why_last else lines[0], root)[:limit]


def _generator_failure_lines(failed_steps: list[dict]) -> list[str]:
    """One summary line per failed generator, in run order: its label, exit code and command (Story 108.1)."""
    return [
        f"estate reconcile: generator {s['label']} failed (exit {s['exit']}): {shlex.join(s['argv'])}"
        for s in failed_steps
    ]


def _run_check(
    deps: ReconcileDeps,
    name: str,
    argv: list[str],
    checks: list[dict],
) -> int:
    started = time.monotonic()
    proc = deps.runner(argv, deps.root)
    checks.append(
        {
            "name": name,
            "argv": list(argv),
            "exit": int(proc.returncode),
            "seconds": round(time.monotonic() - started, 3),
            "warn_only": False,
        }
    )
    return int(proc.returncode)


def _reconcile_spec_surface(
    deps: ReconcileDeps,
    *,
    moved: set[str],
    journal_path: Path,
    today: date,
    block: dict[str, Any],
) -> DutyResult | None:
    try:
        baseline = deps.read_baseline(deps.root)
    except (OSError, json.JSONDecodeError) as exc:
        return _refusal(f"estate reconcile: spec-surface baseline unreadable ({exc})")

    by_spec = specs_for_moved_paths(baseline, moved)
    if not by_spec:
        block["spec_surface"] = {"specs": [], "memlogs": [], "stamps": []}
        return None

    memlog_events: list[dict[str, Any]] = []
    stamps: list[dict[str, Any]] = []
    paths_union = sorted({p for paths in by_spec.values() for p in paths})
    for spec_name in sorted(by_spec):
        try:
            memlog_path = initiative_memlog(deps.root, spec_name)
        except planning_store.PlanningStoreError as exc:
            return _refusal(f"estate reconcile: {spec_name} names no initiative: {exc}")
        if not _memlog_has_frontmatter(memlog_path):
            return _refusal(f"estate reconcile: memlog lacks frontmatter: {memlog_path.relative_to(deps.root)}")

        # Operator ruling 2026-12-07 (ak): the line sits on the initiative memlog and names the Spec's slug.
        event_text = (
            f"Surface reconcile {today.isoformat()} ({spec_name.partition('/')[2]}): estate refresh moved "
            f"{', '.join(paths_union)}; journal {journal_path.relative_to(deps.root)}"
        )
        exit_code = deps.memlog_append(memlog_path, event_text)
        memlog_events.append({"spec": spec_name, "path": str(memlog_path.relative_to(deps.root)), "exit": exit_code})
        if exit_code != 0:
            return _refusal(f"estate reconcile: memlog append failed for {spec_name} (exit {exit_code})")

    add_exit = deps.git_add(deps.root, paths_union)
    block["git_add"] = {"paths": paths_union, "exit": add_exit}
    if add_exit != 0:
        return _refusal(f"estate reconcile: git add failed (exit {add_exit})")

    for spec_name in sorted(by_spec):
        stamp_exit = deps.stamp_spec(deps.root, spec_name)
        stamps.append(
            {
                "spec": spec_name,
                "argv": ["spec_surface_check.py", "--write-baseline", "--spec", spec_name],
                "exit": stamp_exit,
            }
        )
        if stamp_exit != 0:
            return _refusal(f"estate reconcile: scoped stamp failed for {spec_name} (exit {stamp_exit})")

    surface_argv = _guild_python("-m", "pyforge.doctor.sources", "spec-surface")
    started = time.monotonic()
    surface_proc = deps.runner(surface_argv, deps.root)
    block["spec_surface"] = {
        "specs": sorted(by_spec),
        "memlogs": memlog_events,
        "stamps": stamps,
        "spec_surface_check": {
            "argv": surface_argv,
            "exit": int(surface_proc.returncode),
            "seconds": round(time.monotonic() - started, 3),
        },
    }
    if surface_proc.returncode != 0:
        return _refusal(
            f"estate reconcile: spec-surface-check failed after scoped stamps (exit {surface_proc.returncode})"
        )
    return None


def run_reconcile(deps: ReconcileDeps, *, journal_path: Path | None = None) -> DutyResult:
    refused = _ensure_flag(deps)
    if refused is not None:
        return refused

    journals = _list_journals(deps.root)
    if journal_path is None:
        if not journals:
            journal_doc: dict[str, Any] = {"moves": []}
            journal_path = deps.root / ".steward/estate-refresh/reconcile-only.json"
        else:
            journal_path = journals[-1]
            journal_doc = _load_journal(journal_path)
    else:
        journal_doc = _load_journal(journal_path) if journal_path.is_file() else {"moves": []}

    before = _fingerprints(deps.root, WATCH_PATHS)
    gen_steps: list[dict] = []
    failed_steps: list[dict] = []
    bmad_floor_lines: list[str] = []
    generator_failed = False
    for label, argv, output_rel in _build_generators(journal_doc, deps.root, journal_path=journal_path):
        if label == "generate-bmad-suite":
            started = time.monotonic()
            proc = deps.runner(argv, deps.root)
            step: dict[str, Any] = {
                "label": label,
                "argv": list(argv),
                "exit": int(proc.returncode),
                "seconds": round(time.monotonic() - started, 3),
            }
            if proc.returncode != 0:
                step["error"] = "non-zero exit"
                said = _exit_line(proc.stderr, deps.root)
                if said:
                    step["output_tail"] = said  # the generator exits with its own reason (Story 100.13)
                generator_failed = True
            else:
                parsed = _parse_bmad_suite_report(proc.stdout)
                if parsed is None:
                    step["error"] = "stdout is not a JSON report with members"
                    generator_failed = True
                else:
                    bmad_floor_lines = _bmad_suite_floor_summary(parsed)
                    step["bmad_suite"] = parsed
            gen_steps.append(step)
        elif _run_generator(deps, label, argv, output_rel, gen_steps) != 0:
            # A failed generator reds the run once everything else has run, as a failed gating check does (Story
            # 100.3's I/O matrix: "reds naming scribe's command, continues the remaining checks"; Story 108.1).
            failed_steps.append(gen_steps[-1])
    generator_lines = _generator_failure_lines(failed_steps)

    if generator_failed:
        reconcile_block: dict[str, Any] = {
            "generators": gen_steps,
            "checks": [],
            "moved_paths": sorted(_moved_paths(before, _fingerprints(deps.root, WATCH_PATHS))),
        }
        journal_doc["reconcile"] = reconcile_block
        if journal_path.is_file() or journal_path.parent.exists():
            journal_path.parent.mkdir(parents=True, exist_ok=True)
            _write_journal(journal_path, journal_doc, deps.root)
        fail_step = next((s for s in gen_steps if s.get("label") == "generate-bmad-suite"), {})
        reason = fail_step.get("error") or "unknown"
        said = f": {fail_step['output_tail']}" if fail_step.get("output_tail") else ""
        return DutyResult(
            ok=False,
            summary="\n".join([f"estate reconcile: generate-bmad-suite failed ({reason}){said}", *generator_lines]),
            details={"exit_code": EXIT_RECONCILE_CHECKS, "reconcile": reconcile_block},
        )

    after = _fingerprints(deps.root, WATCH_PATHS)
    moved = _moved_paths(before, after)

    checks: list[dict] = []
    gating_failed = False
    first_fail_name = ""
    for name, argv in _gating_checks():
        code = _run_check(deps, name, argv, checks)
        if code != 0 and not gating_failed:
            gating_failed = True
            first_fail_name = name

    for name, argv in WARN_CHECKS:
        started = time.monotonic()
        proc = deps.runner(argv, deps.root)
        checks.append(
            {
                "name": name,
                "argv": list(argv),
                "exit": int(proc.returncode),
                "seconds": round(time.monotonic() - started, 3),
                "warn_only": True,
            }
        )

    today = deps.now().date()
    reconcile_block = {
        "generators": gen_steps,
        "checks": checks,
        "moved_paths": sorted(moved),
    }
    bmad_step = next((s for s in gen_steps if s.get("label") == "generate-bmad-suite"), None)
    if bmad_step and isinstance(bmad_step.get("bmad_suite"), dict):
        reconcile_block["bmad_suite"] = bmad_step["bmad_suite"]
    surface_err = _reconcile_spec_surface(
        deps,
        moved=moved,
        journal_path=journal_path,
        today=today,
        block=reconcile_block,
    )
    if surface_err is not None:
        return surface_err

    recommended = (
        "estate reconcile: regenerate derived surfaces and reconcile spec-surface\n\n"
        f"Journal: {journal_path.relative_to(deps.root)}"
    )
    reconcile_block["recommended_commit"] = recommended
    journal_doc["reconcile"] = reconcile_block
    if journal_path.is_file():
        _write_journal(journal_path, journal_doc, deps.root)

    summary_lines = [
        "estate reconcile: generators and checks journaled",
        f"moved paths: {len(moved)}",
    ]
    summary_lines.extend(bmad_floor_lines)
    summary_lines.append(f"recommended commit:\n{recommended}")
    failure_lines = list(generator_lines)
    if gating_failed:
        failure_lines.append(f"estate reconcile: check {first_fail_name} failed")
    if failure_lines:
        return DutyResult(
            ok=False,
            summary="\n".join([*failure_lines, *summary_lines]),
            details={"exit_code": EXIT_RECONCILE_CHECKS, "reconcile": reconcile_block},
        )
    return DutyResult(
        ok=True,
        summary="\n".join(summary_lines),
        details={"reconcile": reconcile_block},
    )
