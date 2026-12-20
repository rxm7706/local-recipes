#!/usr/bin/env python3
"""Copy the BMad Method v7 skills into a project's skills directory.

This is the offline replacement for `npx bmad-method install`, which fetches
every module from GitHub. The skills ship in this package under
share/bmad-method-skills/skills/<module>/<skill>/, and each skill folder is
copied flat into the destination, like `npx skills add ... --skill '*'` does.
"""

import argparse
import os
import shutil
import sys

PACKAGE = "bmad-method-skills"
# core-tools holds the BMad Agent (`bmad`) every other module needs.
REQUIRED = ["core-tools"]
# Same defaults as the upstream installer's modules.yaml.
DEFAULT = ["core-tools", "method", "toolsmith"]

_IGNORE = shutil.ignore_patterns(".memlog.md", ".analysis", ".eval-results", "__pycache__")


def _share():
    # sys.prefix is the env this script's interpreter runs from, which works
    # even where CONDA_PREFIX is unset (some subshells and IDE launches).
    prefixes = [sys.prefix, os.environ.get("CONDA_PREFIX", "")]
    for prefix in filter(None, prefixes):
        share = os.path.join(prefix, "share", PACKAGE, "skills")
        if os.path.isdir(share):
            return share
    sys.exit(
        f"Error: {PACKAGE} data not found under {sys.prefix}. "
        "Activate the pixi/conda environment that has it installed."
    )


def _skills(module_dir):
    return sorted(name for name in os.listdir(module_dir) if os.path.isfile(os.path.join(module_dir, name, "SKILL.md")))


def main():
    parser = argparse.ArgumentParser(
        prog=f"{PACKAGE}-install",
        description="Install BMad Method v7 skills into a project without network access.",
    )
    parser.add_argument(
        "dest",
        nargs="?",
        default=os.path.join(".claude", "skills"),
        help="Destination skills directory (default: .claude/skills)",
    )
    parser.add_argument(
        "-m",
        "--modules",
        default=",".join(DEFAULT),
        help=f"Comma separated modules to install (default: {','.join(DEFAULT)}). "
        "Use 'all' for every module. core-tools is always included.",
    )
    parser.add_argument("--list", action="store_true", help="List available modules and exit")
    args = parser.parse_args()

    share = _share()
    available = sorted(d for d in os.listdir(share) if os.path.isdir(os.path.join(share, d)))

    if args.list:
        for module in available:
            print(f"{module}: {', '.join(_skills(os.path.join(share, module)))}")
        return

    wanted = available if args.modules.strip() == "all" else [m.strip() for m in args.modules.split(",") if m.strip()]
    unknown = [m for m in wanted if m not in available]
    if unknown:
        sys.exit(f"Error: unknown module(s): {', '.join(unknown)}. Available: {', '.join(available)}")
    modules = REQUIRED + [m for m in wanted if m not in REQUIRED]

    os.makedirs(args.dest, exist_ok=True)
    count = 0
    for module in modules:
        names = _skills(os.path.join(share, module))
        for name in names:
            dst = os.path.join(args.dest, name)
            if os.path.exists(dst):
                shutil.rmtree(dst)
            shutil.copytree(os.path.join(share, module, name), dst, ignore=_IGNORE)
        count += len(names)
        print(f"  {module}: {len(names)} skill(s)")
    print(f"Installed {count} skill(s) to '{args.dest}'.")

    if os.path.isfile(os.path.join("_bmad", "_config", "manifest.yaml")):
        print(
            "\nThis project has a BMad v6 install. Ask your agent to run `bmad setup`, "
            "then `bmad migrate method` to upgrade it."
        )
    else:
        print("\nNext: ask your agent to run `bmad setup` to create _bmad/ for this project.")


if __name__ == "__main__":
    main()
