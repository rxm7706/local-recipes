"""Skill Forge on BMAD v7: the harness links of a skill it compiled, and its skills' customization lookup (steward
Story 164.7, STEWRD-CAP-193).

Skill Forge is a row of the module set (``docs/governance/bmad-module-set.toml``; operator ruling 2026-12-24, 'Module-set
row at v14 (Recommended)', which overturns ruling 2026-12-07 (y); steward Story 173.1): the Skills CLI lays its skills
and the lock check holds them, as for every other row. The step here that laid them from a conda package, and its
check of ``_bmad/skf/`` across a setup run, are retired. Two steps stay:

- ``link`` makes the harness links of a skill Skill Forge compiled into ``.agents/skills/<name>``, its
  ``skills_output_folder``: Skill Forge makes none (``ides = ["other"]``). A name that is not a real skill folder there
  is refused, as is every write ``skill_tree.refuse_write`` refuses, with nothing written. A harness link it finds
  reading another text is left as it is and is a finding: the skill is not linked.
- ``lookup`` runs each skill's customization lookup as its ``SKILL.md`` runs it: Skill Forge's own helper,
  ``_bmad/skf/scripts/skf-resolve-customization.py``, which setup copies from the module's record and which runs the
  resolver setup installs, ``_bmad/scripts/resolve_customization.py``. The skill's ``SKILL.md`` runs the helper with
  ``uv run``, which picks a Python 3.11 or later; this step runs it with its own interpreter, which meets that. It
  names each skill whose lookup fails.

``python -m pyforge.steward.skill_forge link NAME|lookup`` runs each: exit 0 when it holds, 1 on a finding or a refusal,
2 when it cannot judge (no Skill Forge helper or no Skill Forge skill in this checkout).
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import tomllib
from collections.abc import Sequence
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from pyforge.core.errors import PyforgeError
from pyforge.core.process import PosixProcess, ProcessError

from . import skill_tree, upgrade

#: Skill Forge's customization helper, where each ``SKILL.md`` binds ``{resolveCustomizationHelper}``: the module's
#: scripts, which v7 setup copies from the record folder ``bmod-skf``.
LOOKUP_HELPER = Path("_bmad/skf/scripts/skf-resolve-customization.py")
#: The tables a skill's ``customize.toml`` holds, each the ``--key`` its ``SKILL.md`` passes: ``agent`` for the
#: Forger, ``workflow`` for every other skill.
LOOKUP_KEYS = ("agent", "workflow")
LOOKUP_TIMEOUT_SECONDS = 300

EXIT_HOLDS = 0
EXIT_FINDINGS = 1
EXIT_CANNOT_JUDGE = 2


class CannotJudge(PyforgeError, RuntimeError):
    """The step cannot judge this checkout: what it reads is not there."""


def link(repo: Path, name: str) -> tuple[str, ...]:
    """Make the harness links of the skill Skill Forge compiled into ``.agents/skills/<name>``.

    Raises ``skill_tree.SkillWriteRefused``, with nothing written, when ``.agents/skills/<name>`` is not a real folder
    holding a ``SKILL.md``, or when ``skill_tree.refuse_write`` refuses the name. Returns a note for each link that
    resolves and is left as it is.
    """
    skill_tree.refuse_write(repo, (name,))
    folder = skill_tree.canonical_dir(repo, name)
    shown = (skill_tree.CANONICAL / name).as_posix()
    if not folder.is_dir():
        raise skill_tree.SkillWriteRefused(f"{shown} is not a folder, so there is no compiled skill to link")
    if not (folder / "SKILL.md").is_file():
        raise skill_tree.SkillWriteRefused(f"{shown} holds no SKILL.md, so it is not a skill to link")
    return skill_tree.link_harnesses(repo, name)


def lookup_helper(repo: Path) -> Path:
    if (repo / LOOKUP_HELPER).is_file():
        return repo / LOOKUP_HELPER
    raise CannotJudge(f"no Skill Forge customization helper: {LOOKUP_HELPER.as_posix()} is missing; run bmad-setup")


def skills(repo: Path) -> tuple[str, ...]:
    """The Skill Forge skills of the real tree: each ``.agents/skills/skf-*`` folder that holds a ``SKILL.md``."""
    root = repo / skill_tree.CANONICAL
    if not root.is_dir():
        return ()
    return tuple(
        sorted(
            entry.name for entry in root.iterdir() if entry.name.startswith("skf-") and (entry / "SKILL.md").is_file()
        )
    )


def lookup_key(skill_dir: Path) -> str:
    """The ``--key`` a skill's lookup passes: the one table of ``LOOKUP_KEYS`` its ``customize.toml`` holds."""
    with (skill_dir / "customize.toml").open("rb") as handle:
        bundled = tomllib.load(handle)
    tables = [key for key in LOOKUP_KEYS if isinstance(bundled.get(key), dict)]
    if len(tables) != 1:
        raise ValueError(f"customize.toml holds {len(tables)} of the tables {', '.join(LOOKUP_KEYS)}, not one")
    return tables[0]


def _first_line(text: str) -> str:
    return next((line.strip() for line in text.splitlines() if line.strip()), "")


def lookup(repo: Path, name: str, helper: Path) -> str | None:
    """Run one skill's customization lookup; ``None`` when it resolves, else why it failed."""
    skill_dir = skill_tree.canonical_dir(repo, name)
    try:
        key = lookup_key(skill_dir)
    except (OSError, ValueError, tomllib.TOMLDecodeError) as exc:
        return f"its customize.toml cannot be read: {exc}"
    argv = [
        sys.executable,
        str(helper),
        "--skill",
        str(skill_dir),
        "--project-root",
        str(repo),
        "--key",
        key,
        "--facts",
    ]
    env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}
    try:
        done = PosixProcess().run(argv, cwd=repo, timeout_s=LOOKUP_TIMEOUT_SECONDS, env=env)
    except ProcessError as exc:  # not launched, or over the timeout
        return f"the lookup did not finish: {exc}"
    if done.returncode != 0:
        return f"exit {done.returncode}: {_first_line(done.stderr) or '(no error message)'}"
    try:
        resolved = json.loads(done.stdout)
    except json.JSONDecodeError:
        return "exit 0 and no JSON"
    if not isinstance(resolved, dict) or not isinstance(resolved.get(key), dict):
        return f"exit 0 and no `{key}` table in its JSON"
    return None


def lookup_failures(repo: Path, names: Sequence[str] | None = None) -> dict[str, str]:
    """Run the lookup of each Skill Forge skill (default: every one ``skills`` finds); name each that fails."""
    helper = lookup_helper(repo)
    chosen = tuple(names) if names is not None else skills(repo)
    if not chosen:
        raise CannotJudge(f"no Skill Forge skill under {skill_tree.CANONICAL.as_posix()}")
    with ThreadPoolExecutor(max_workers=min(8, len(chosen))) as pool:
        results = dict(zip(chosen, pool.map(lambda name: lookup(repo, name, helper), chosen), strict=True))
    return {name: why for name, why in results.items() if why is not None}


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="python -m pyforge.steward.skill_forge", description=__doc__.splitlines()[0])
    parser.add_argument("--repo-root", type=Path, default=None, help="the checkout (default: steward's repo root)")
    sub = parser.add_subparsers(dest="step", required=True)
    link_parser = sub.add_parser("link", help="make the harness links of a skill Skill Forge compiled")
    link_parser.add_argument("name")
    sub.add_parser("lookup", help="run each Skill Forge skill's customization lookup")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    repo = (args.repo_root or upgrade.repo_root()).resolve()
    lines: list[str] = []
    code = EXIT_HOLDS
    try:
        if args.step == "link":
            shown = (skill_tree.CANONICAL / args.name).as_posix()
            left = link(repo, args.name)
            lines.extend(left)
            if left:
                lines.append(
                    f"not linked: {len(left)} harness link(s) of {shown} do not read "
                    f"{skill_tree.link_text(args.name)}; each is left as it is, named above"
                )
                code = EXIT_FINDINGS
            else:
                lines.append(f"linked {shown} into the harness folders")
        else:
            failures = lookup_failures(repo)
            lines.extend(f"lookup failed: {name}: {why}" for name, why in failures.items())
            lines.append(f"{len(skills(repo)) - len(failures)} of {len(skills(repo))} lookups resolved")
            code = EXIT_FINDINGS if failures else EXIT_HOLDS
    except skill_tree.SkillWriteRefused as exc:
        lines.append(f"refused: {exc}")
        code = EXIT_FINDINGS
    except CannotJudge as exc:
        lines.append(f"cannot judge: {exc}")
        code = EXIT_CANNOT_JUDGE
    print("\n".join(f"skill-forge: {line}" for line in lines))
    return code


if __name__ == "__main__":
    raise SystemExit(main())
