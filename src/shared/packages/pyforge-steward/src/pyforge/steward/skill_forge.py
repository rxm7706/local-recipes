"""Skill Forge beside BMAD v7: the estate step that lays its folders and links them (steward Story 164.7).

STEWRD-CAP-193, which extends STEWRD-CAP-15: Skill Forge 12 stays outside the Skills CLI lock (operator ruling
2026-12-07 (y), 'Outside, from conda package (Recommended)'). Its sixteen ``skf-*`` skill folders and the ``shared``
and ``knowledge`` folders beside them are laid from the conda package ``pixi.lock`` pins, as real folders under
``.agents/skills/`` with a link to each in the harness folders (STEWRD-CAP-191; operator ruling 2026-12-07 (bd), 'One real
tree for everything'). v7's Skills CLI and v7 setup lay none of them, so this step runs beside v7's installs:

- ``lay`` lays each folder that differs from the packaged source or is missing, and makes each missing harness link,
  through the upgrade duty's lay step of Stories 100.12 and 164.13 (``skill_tree.refuse_write`` before each write,
  ``skill_tree.link_harnesses`` after it); then it holds the folders to the check Story 100.12 added, the duty's
  skill-folder verification. Both are called, never copied. A folder ``skill_tree.refuse_write`` refuses is left
  as it is and is a finding, even when it equals the packaged one. Before any write it refuses, with nothing
  written, uncommitted changes under the paths it writes (each folder and its harness links), which the packaged
  copy would replace, as the upgrade duty's apply refuses a dirty tree (``upgrade.assert_clean_tree``); a change
  elsewhere, such as the one v7 setup or the Skills CLI leaves, is not its to judge.
- ``verify`` is that check alone and writes nothing.
- ``link`` makes the harness links of a skill Skill Forge compiled into ``.agents/skills/<name>``, its
  ``skills_output_folder``: Skill Forge makes none (``ides: [other]``). A name that is not a real skill folder there
  is refused, as is every write ``skill_tree.refuse_write`` refuses, with nothing written. A harness link it finds
  reading another text is left as it is and is a finding: the skill is not linked.
- ``lookup`` runs each skill's customization lookup as its ``SKILL.md`` runs it: Skill Forge's own helper,
  ``_bmad/skf/shared/scripts/skf-resolve-customization.py``, which runs the resolver v7 setup installs,
  ``_bmad/scripts/resolve_customization.py``. The skill's ``SKILL.md`` runs the helper with ``uv run``, which picks a
  Python 3.11 or later; this step runs it with its own interpreter, which meets that. It names each skill whose
  lookup fails.
- ``skf_tree`` and ``skf_tree_findings`` hold the tracked files of ``_bmad/skf/`` and its manifest
  ``_bmad/_config/skf-manifest.yaml`` at two commits equal, for a setup or cleanup run between them.

``python -m pyforge.steward.skill_forge lay|verify|link NAME|lookup|skf-tree BEFORE AFTER`` runs each: exit 0 when it
holds, 1 on a finding or a refusal, 2 when it cannot judge (no packaged source or no Skill Forge helper in this
checkout, a commit git cannot read, or a checkout whose changes git cannot read).
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import tomllib
from collections.abc import Mapping, Sequence
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from pyforge.core.errors import PyforgeError
from pyforge.core.process import PosixProcess, ProcessError

from . import skill_tree, upgrade

#: Skill Forge, the estate's one custom module (STEWRD-CAP-15): the upgrade duty's own definition, which its v7 apply's
#: ``skill-forge`` step lays and verifies (Story 165.1), taken and never copied, so the two steps lay one module.
#: ``packaged_source`` is the Guild environment's copy of the conda package ``pixi.lock`` pins.
SKILL_FORGE: dict[str, Any] = upgrade.SKILL_FORGE_MODULE
#: Where a Skill Forge skill finds the customization helper: the first that exists, as each ``SKILL.md`` binds
#: ``{resolveCustomizationHelper}`` (the module tree, then Skill Forge's own source layout).
LOOKUP_HELPERS = (
    Path("_bmad/skf/shared/scripts/skf-resolve-customization.py"),
    Path("src/shared/scripts/skf-resolve-customization.py"),
)
#: The tables a skill's ``customize.toml`` holds, each the ``--key`` its ``SKILL.md`` passes: ``agent`` for the
#: Forger, ``workflow`` for every other skill.
LOOKUP_KEYS = ("agent", "workflow")
LOOKUP_TIMEOUT_SECONDS = 300
#: What ``skf_tree`` reads at a commit: the module tree v7 setup neither reads nor removes, and its manifest.
SKF_TREE_PATHS = ("_bmad/skf", "_bmad/_config/skf-manifest.yaml")

EXIT_HOLDS = 0
EXIT_FINDINGS = 1
EXIT_CANNOT_JUDGE = 2


class CannotJudge(PyforgeError, RuntimeError):
    """The step cannot judge this checkout: what it reads is not there."""


@dataclass(frozen=True)
class SkillForgeLay:
    """What ``lay`` laid, its notes, why it refused each folder it did not write, and the check Story 100.12 added,
    read after it."""

    laid: tuple[str, ...]
    notes: tuple[str, ...]
    verification: upgrade.SkillDirVerification
    refused: tuple[str, ...] = ()

    @property
    def ok(self) -> bool:
        return self.verification.ok and not self.refused

    def to_dict(self) -> dict[str, Any]:
        return {
            "laid": list(self.laid),
            "notes": list(self.notes),
            "refused": list(self.refused),
            "verification": self.verification.to_dict(),
            "ok": self.ok,
        }


def module() -> upgrade.CustomModuleDef:
    """Skill Forge as the upgrade duty's lay step and verification take a custom module."""
    return upgrade.load_custom_modules({"custom_modules": [SKILL_FORGE]})[0]


def _packaged_source(repo: Path) -> Path:
    source = repo / SKILL_FORGE["packaged_source"]
    if not source.is_dir():
        raise CannotJudge(
            f"no packaged source at {SKILL_FORGE['packaged_source']}: install the pyforge-guild environment, which "
            "holds the bmad-module-skill-forge package pixi.lock pins"
        )
    return source


def verify(repo: Path) -> tuple[upgrade.SkillDirVerification, tuple[str, ...]]:
    """The check Story 100.12 added: each laid folder equal to the packaged source. Writes nothing."""
    _packaged_source(repo)
    verification, notes = upgrade._verify_custom_module_skill_dirs(repo, module())
    if verification is None:
        raise CannotJudge("; ".join(notes) or "the packaged source holds no skf-* folder")
    return verification, notes


def _refusal(repo: Path, name: str) -> str | None:
    """Why ``skill_tree.refuse_write`` refuses to write *name*, as the lay step judges it before each write."""
    try:
        skill_tree.refuse_write(repo, (name,))
    except skill_tree.SkillWriteRefused as exc:
        return str(exc)
    return None


def _uncommitted(repo: Path, names: Sequence[str]) -> list[str]:
    """``git status --porcelain`` of each path ``lay`` writes for *names*: the real folder and its harness links."""
    folders = (skill_tree.CANONICAL, *skill_tree.HARNESS_FOLDERS)
    paths = [(folder / name).as_posix() for name in names for folder in folders]
    try:
        done = PosixProcess().run(
            ["git", "-C", str(repo), "status", "--porcelain", "--untracked-files=all", "--", *paths], cwd=repo
        )
    except ProcessError as exc:
        raise CannotJudge(f"git cannot read the changes of this checkout: {exc}") from None
    if done.returncode != 0:
        raise CannotJudge(f"git cannot read the changes of this checkout: {_first_line(done.stderr)}")
    return [line for line in done.stdout.splitlines() if line.strip()]


def lay(repo: Path) -> SkillForgeLay:
    """Lay Skill Forge's folders under ``.agents/skills/`` from the packaged source, link each, then verify them.

    Raises ``skill_tree.SkillWriteRefused``, with nothing written, when a path it writes holds uncommitted changes. A
    folder the lay step refuses to write is left as it is; its refusal is in ``refused``, and ``ok`` is false.
    """
    source = _packaged_source(repo)
    skf = module()
    names, _absent = upgrade._packaged_skill_dir_names(source, skf)
    dirty = _uncommitted(repo, names)
    if dirty:
        raise skill_tree.SkillWriteRefused(
            "uncommitted changes under the folders it writes, which the packaged copy would replace; commit or "
            "discard them first, as the upgrade duty's apply refuses a dirty tree: " + "; ".join(dirty[:20])
        )
    refused = tuple(why for why in (_refusal(repo, name) for name in names) if why is not None)
    laid, lay_notes = upgrade._lay_custom_module_skill_dirs(repo, skf)
    verification, verify_notes = verify(repo)
    return SkillForgeLay(laid=laid, notes=(*lay_notes, *verify_notes), verification=verification, refused=refused)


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
    for helper in LOOKUP_HELPERS:
        if (repo / helper).is_file():
            return repo / helper
    raise CannotJudge(f"no Skill Forge customization helper: none of {', '.join(h.as_posix() for h in LOOKUP_HELPERS)}")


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


def skf_tree(repo: Path, ref: str) -> dict[str, str]:
    """``{path: "<mode> <blob>"}`` of each tracked file of ``SKF_TREE_PATHS`` at *ref*: a changed mode is a change."""
    try:
        done = PosixProcess().run(
            ["git", "-C", str(repo), "ls-tree", "-r", "--full-tree", ref, "--", *SKF_TREE_PATHS], cwd=repo
        )
    except ProcessError as exc:  # git not launched, or no checkout at repo
        raise CannotJudge(f"git cannot read {ref}: {exc}") from None
    if done.returncode != 0:
        raise CannotJudge(f"git cannot read {ref}: {_first_line(done.stderr)}")
    tree: dict[str, str] = {}
    for line in done.stdout.splitlines():
        meta, _, path = line.partition("\t")
        mode, _kind, blob = meta.split()
        tree[path] = f"{mode} {blob}"
    return tree


def skf_tree_findings(before: Mapping[str, str], after: Mapping[str, str]) -> list[str]:
    """One line for each tracked file of ``SKF_TREE_PATHS`` a run between two commits removed, added or changed."""
    findings = [f"{path}: removed" for path in sorted(set(before) - set(after))]
    findings += [f"{path}: added" for path in sorted(set(after) - set(before))]
    findings += [f"{path}: changed" for path in sorted(set(before) & set(after)) if before[path] != after[path]]
    return findings


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="python -m pyforge.steward.skill_forge", description=__doc__.splitlines()[0])
    parser.add_argument("--repo-root", type=Path, default=None, help="the checkout (default: steward's repo root)")
    sub = parser.add_subparsers(dest="step", required=True)
    sub.add_parser("lay", help="lay Skill Forge's folders from the packaged source, link them, verify them")
    sub.add_parser("verify", help="the folders equal the packaged source (writes nothing)")
    link_parser = sub.add_parser("link", help="make the harness links of a skill Skill Forge compiled")
    link_parser.add_argument("name")
    sub.add_parser("lookup", help="run each Skill Forge skill's customization lookup")
    tree_parser = sub.add_parser("skf-tree", help="the tracked files of _bmad/skf/ and its manifest at two commits")
    tree_parser.add_argument("before")
    tree_parser.add_argument("after")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    repo = (args.repo_root or upgrade.repo_root()).resolve()
    lines: list[str] = []
    code = EXIT_HOLDS
    try:
        if args.step in ("lay", "verify"):
            refused: tuple[str, ...] = ()
            if args.step == "lay":
                result = lay(repo)
                verification, notes, refused = result.verification, result.notes, result.refused
                lines.append(f"laid: {', '.join(result.laid) or 'nothing'}")
            else:
                verification, notes = verify(repo)
            lines.extend(notes)
            lines.append(f"verification: {json.dumps(verification.to_dict(), sort_keys=True)}")
            lines.extend(f"refused: {why}" for why in refused)
            code = EXIT_HOLDS if verification.ok and not refused else EXIT_FINDINGS
        elif args.step == "link":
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
        elif args.step == "lookup":
            failures = lookup_failures(repo)
            lines.extend(f"lookup failed: {name}: {why}" for name, why in failures.items())
            lines.append(f"{len(skills(repo)) - len(failures)} of {len(skills(repo))} lookups resolved")
            code = EXIT_FINDINGS if failures else EXIT_HOLDS
        else:
            before, after = skf_tree(repo, args.before), skf_tree(repo, args.after)
            if not before and not after:
                raise CannotJudge(
                    f"neither {args.before} nor {args.after} holds a tracked file of {', '.join(SKF_TREE_PATHS)}, "
                    "so there is nothing to compare"
                )
            findings = skf_tree_findings(before, after)
            lines.extend(findings)
            lines.append(f"{len(findings)} tracked file(s) of {', '.join(SKF_TREE_PATHS)} moved")
            code = EXIT_FINDINGS if findings else EXIT_HOLDS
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
