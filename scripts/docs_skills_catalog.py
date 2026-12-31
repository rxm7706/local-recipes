"""Generator: ``docs/reference/skills-catalog.md`` from the frontmatter of each
``.agents/skills/*/`` directory git keeps (Story 30.3,
DOCTOR-CAP-84; the real skill tree since Story 83.14).

Three real on-disk layouts, all read directly (never imported, never
assumed -- a skill directory is data, not code):

* a plain skill (`bmad-*`, most curated skills, `skf-forger`): frontmatter
  lives in the directory's own top-level ``SKILL.md``.
* an SKF-exported skill (`pyforge-*`): no top-level
  ``SKILL.md`` at all -- an ``active`` symlink names a versioned
  subdirectory, and the real ``SKILL.md`` sits one level deeper, at
  ``active/<dir-name>/SKILL.md`` (verified live 2026-09-24 against
  ``pyforge-doctor``). ``skill-brief.yaml`` at the
  top level is the fallback when that nested file is somehow absent.
* not a skill at all (a folder with neither): neither shape resolves --
  skipped, not a finding.

Only the directories git keeps are read (Story 79.1,
DOCTOR-CAP-84). In a git work tree whose top is the root, a directory counts only
when ``git ls-files --cached --others --exclude-standard`` lists a file under
it: tracked, or untracked and not ignored (a new skill renders before its
first commit). A gitignored directory a hook deploys into each checkout (the
caveman SessionStart hook's ``.agents/skills/caveman/``) never renders, so the
page is the same in every checkout, CI's included. Any other root reads every
directory, as before. If git cannot list the files there (a corrupt index, say),
the generator never falls back to every directory: it prints one could-not-run
line naming the root and git's error and exits 2 (Story 81.1).

Usage::

    python scripts/docs_skills_catalog.py            # regenerate + write + stamp
    python scripts/docs_skills_catalog.py --check     # exit 0 if current, 1 if stale, 2 could not run
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _docs_gen_common as common

PAGE_REL = "reference/skills-catalog.md"
GENERATOR_REL = "scripts/docs_skills_catalog.py"
TASK_NAME = "docs-skills-catalog"
#: The one real skill tree, relative to the root (steward Story 164.9: `.claude/skills/` holds only links to it, and git
#: matches no path below a link). A script, run where `pyforge.doctor` may not be installed, so its own constant.
SKILLS_ROOT = ".agents/skills"


class SkillListingError(RuntimeError):
    """``git ls-files`` failed inside the work tree whose top is the root, so
    which skill directories git keeps is unknown (Story 81.1)."""


_INTRO = """\
# Skills catalog

Every `.agents/skills/*/` directory git keeps (tracked, or untracked and not
ignored) that carries a `SKILL.md` (directly, or one level under its
`active/` symlink for an SKF-exported skill), with the `name`/`description`
its own frontmatter declares. A gitignored directory a hook deploys into a
checkout is not listed. Category is derived
from the directory name's prefix (`bmad-`, `pyforge-`, `skf-`; everything
else is "project"). See `.agents/skills/*/SKILL.md` itself for the full
skill body -- this page is a lookup index, not a substitute for reading one.
"""


def _clean(text: str) -> str:
    return " ".join(str(text).split())


def _category(dir_name: str) -> str:
    if dir_name.startswith("bmad-"):
        return "bmad"
    if dir_name.startswith("pyforge-"):
        return "pyforge station"
    if dir_name.startswith("skf-"):
        return "skf"
    return "project"


def _skill_frontmatter(entry: Path) -> dict | None:
    skill_md = entry / "SKILL.md"
    if skill_md.is_file():
        return common.parse_frontmatter(skill_md.read_text(encoding="utf-8"))

    active = entry / "active"
    if active.is_dir():
        nested = active / entry.name / "SKILL.md"
        if nested.is_file():
            return common.parse_frontmatter(nested.read_text(encoding="utf-8"))

    brief = entry / "skill-brief.yaml"
    if brief.is_file():
        import yaml

        try:
            data = yaml.safe_load(brief.read_text(encoding="utf-8"))
        except yaml.YAMLError:
            return None
        return data if isinstance(data, dict) else None

    return None


def _git_kept_skill_dirs(root: Path) -> set[str] | None:
    """The ``.agents/skills/`` directory names git lists a file under without
    ignoring it (tracked, or untracked and not ignored), or ``None`` when
    ``root`` is not the top of a git work tree -- then every directory counts."""
    try:
        top = subprocess.run(
            ["git", "rev-parse", "--show-toplevel"],
            cwd=root,
            check=True,
            capture_output=True,
            encoding="utf-8",
        ).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return None
    if not top or Path(top).resolve() != root.resolve():
        return None
    try:
        listed = subprocess.run(
            [
                "git",
                "ls-files",
                "-z",
                "--cached",
                "--others",
                "--exclude-standard",
                "--",
                SKILLS_ROOT,
            ],
            cwd=root,
            check=True,
            capture_output=True,
            encoding="utf-8",
        ).stdout
    except subprocess.CalledProcessError as exc:
        # One line, though git may write two ("error: bad signature ...",
        # then "fatal: index file corrupt"): the could-not-run line is one line.
        detail = (
            "; ".join(
                line.strip() for line in (exc.stderr or "").splitlines() if line.strip()
            )
            or f"exit {exc.returncode}"
        )
        raise SkillListingError(f"git ls-files failed under {root}: {detail}") from exc
    except OSError as exc:
        raise SkillListingError(
            f"git ls-files could not start under {root}: {exc}"
        ) from exc
    kept: set[str] = set()
    for path in listed.split("\0"):
        parts = path.split("/")
        # A tracked symlinked skill directory is one three-part path.
        if len(parts) >= 3 and parts[:2] == SKILLS_ROOT.split("/"):
            kept.add(parts[2])
    return kept


def discover_skills(root: Path) -> list[dict]:
    skills_dir = root / SKILLS_ROOT
    skills: list[dict] = []
    if not skills_dir.is_dir():
        return skills
    kept = _git_kept_skill_dirs(root)
    for entry in sorted(skills_dir.iterdir()):
        if not entry.is_dir():
            continue
        if kept is not None and entry.name not in kept:
            continue
        frontmatter = _skill_frontmatter(entry)
        if frontmatter is None:
            continue
        name = frontmatter.get("name") or entry.name
        description = _clean(frontmatter.get("description") or "")
        version = str(frontmatter.get("version") or "").strip()
        if not version:
            brief = entry / "skill-brief.yaml"
            if brief.is_file():
                import yaml

                try:
                    data = yaml.safe_load(brief.read_text(encoding="utf-8")) or {}
                except yaml.YAMLError:
                    data = {}
                version = str(data.get("version") or "").strip()
        if not version:
            bmod = entry / "bmod.toml"
            if bmod.is_file():
                import tomllib

                version = str((tomllib.loads(bmod.read_text(encoding="utf-8")).get("bmod") or {}).get("version") or "")
        skills.append(
            {
                "dir": entry.name,
                "name": name,
                "description": description,
                "category": _category(entry.name),
                "version": version or "—",
            }
        )
    return skills


def render(root: Path, stamp: dict[str, str]) -> str:
    skills = discover_skills(root)
    by_category: dict[str, int] = {}
    for skill in skills:
        by_category[skill["category"]] = by_category.get(skill["category"], 0) + 1
    counts = ", ".join(
        f"{count} {category}" for category, count in sorted(by_category.items())
    )

    lines = [
        common.render_header(GENERATOR_REL, TASK_NAME, stamp),
        "",
        _INTRO,
        f"{len(skills)} skills ({counts}), as of this render.\n",
        "| Skill | Version | Category | Description |",
        "|---|---|---|---|",
    ]
    for skill in sorted(skills, key=lambda s: s["name"]):
        description = skill["description"].replace("|", "\\|")
        version = skill.get("version") or "—"
        lines.append(f"| `{skill['name']}` | {version} | {skill['category']} | {description} |")
    lines.append("")

    return "\n".join(lines).rstrip("\n") + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check", action="store_true", help="report staleness; never write"
    )
    common.configure_root_argument(parser)
    args = parser.parse_args()

    root = common.resolve_root(args)
    try:
        _, content = common.stamped_render(
            root, PAGE_REL, lambda stamp: render(root, stamp)
        )
    except SkillListingError as exc:
        print(f"docs_skills_catalog: could-not-run: {exc}", file=sys.stderr)
        return 2
    return common.write_generated_page(root, PAGE_REL, content, check=args.check)


if __name__ == "__main__":
    sys.exit(main())
