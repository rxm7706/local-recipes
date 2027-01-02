"""Run the install commands the bmad-method package documents, and compare the result with upstream's own route.

    python documented_install.py <new folder> [--channel <channel with unpublished packages>]

The commands are read from the description in `recipes/bmad-method/recipe.yaml`, so what a user reads is what runs here, in
the order it is written. With --channel, `pixi init` takes that channel in front of conda-forge; without it, the published
packages are tested. Upstream's route is the one of its README: `npx bmad-method install` and `uv tool install`.

With --channel it also sets up one project with the official packages and every optional one, which are not all on
conda-forge.

It needs pixi, npx, uv and git on PATH and reads the network. `.github/workflows/bmad-recipes.yml` runs it on Linux, Windows
and macOS.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

RECIPES = Path(__file__).resolve().parents[1]
MODULES = "method,toolsmith,tea,bmad-loop,creative,founder"
TARGETS = "-t claude-code,universal"
LOOP_GIT = "bmad-loop[tui] @ git+https://github.com/bmad-code-org/bmad-loop.git"
SKILL_FORGE = "armelhbobdad/bmad-module-skill-forge"
#: The least number of skills of each module, by the start of their names. test_skills.mjs counts them.
OFFICIAL = "bmad-agent-:6 bmad-toolsmith:1 bmad-founder-:1 bmad-creative-:1 bmad-tea:9 bmad-loop-:3"
#: The programs of Test Architect and the one that `tea-evaluate` scores with. The recipe of each package starts them all.
PROGRAMS = ("tea-evaluate", "tea-trace", "tea-test-review", "tea-unit-check", "eval-quality")
#: The optional packages: each one's install command, the skills that brings, and a script that stands for a skill with
#: no start of its own. The sample data is the last of the ten packages.
OPTIONAL = {
    "bmad-module-skill-forge": ("bmad-skill-forge-install", "skf-:16", ""),
    "bmad-manticore": ("bmad-manticore-install", "mc-:15", "mc-setup/scripts/check_deps.py"),
    "bmad-animotion": ("bmad-animotion-install", "bmad-animotion:1", "bmad-animotion/scripts/help.py"),
    "bmad-holodeck-simulator": (
        "bmad-holodeck-simulator-install",
        "holodeck-simulator:1",
        "holodeck-simulator/scripts/milo.py",
    ),
    "bmad-blender-cinematographer": (
        "bmad-blender-cinematographer-install",
        "blender-cinematographer:1",
        "blender-cinematographer/scripts/framing.py",
    ),
}
SECTIONS = (
    "Installing in a new repository",
    "Installing the official BMad modules and programs",
    "Installing released versions instead",
    "Installing an optional module",
    "Updating the official BMad modules and programs",
    "Updating an optional module",
)


def documented() -> dict[str, list[str]]:
    """`{section: its commands}` of the description, in order."""
    text = (RECIPES / "bmad-method" / "recipe.yaml").read_text(encoding="utf-8")
    description = re.search(r"(?m)^  description: \|\n((?:    .*\n|\n)+)", text).group(1)
    found: dict[str, list[str]] = {}
    for line in description.splitlines():
        if heading := re.fullmatch(r"    \*\*(.+)\*\*", line):
            found[heading.group(1)] = []
        elif line.startswith("        pixi ") and found:
            found[next(reversed(found))].append(line.strip())
    assert tuple(found) == SECTIONS, f"the description's sections are {tuple(found)}"
    assert all(found.values()), f"a section gives no command: {found}"
    return found


def run(command: str, cwd: Path, **env: str) -> str:
    """Run a command line as a user would type it, show its output, and return it."""
    print(f"::group::{command}", flush=True)
    done = subprocess.run(
        command,
        shell=True,
        cwd=cwd,
        env={**os.environ, **env},
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        check=False,
    )
    said = done.stdout.decode("utf-8", "replace")
    print(said[-6000:].encode("ascii", "replace").decode(), "\n::endgroup::", sep="", flush=True)
    if done.returncode:
        sys.exit(f"exit {done.returncode}: {command}")
    return said


def files(folder: Path) -> dict[str, bytes]:
    """Each file's bytes. Git for Windows writes CRLF where conda-forge's git writes LF, so line ends are made one."""
    return {
        path.relative_to(folder).as_posix(): path.read_bytes().replace(b"\r\n", b"\n")
        for path in folder.rglob("*")
        if path.is_file() and "__pycache__" not in path.parts
    }


def skills(project: Path) -> dict[str, dict[str, str]]:
    """The installed skills, each whole for Claude Code and in the shared folder."""
    locked = json.loads((project / "skills-lock.json").read_text(encoding="utf-8"))["skills"]
    for name in locked:
        shared, claude = (files(project / folder / "skills" / name) for folder in (".agents", ".claude"))
        assert "SKILL.md" in shared, f"{name} has no SKILL.md in .agents/skills"
        assert shared == claude, f"{name} differs between .agents/skills and .claude/skills"
    return locked


def same_skills(ours: Path, theirs: Path, names: set[str]) -> None:
    for name in sorted(names):
        mine, upstream = (files(project / ".agents" / "skills" / name) for project in (ours, theirs))
        differing = sorted(path for path in mine.keys() | upstream.keys() if mine.get(path) != upstream.get(path))
        assert not differing, f"{name} differs from upstream's route in {differing}"


def loop_reads_the_sample_tickets(project: Path) -> None:
    """The loop's program plans BMad's own sample initiative, which the sample-data package holds. It starts no agent."""
    run("pixi run bmad-sample-data copy sample-initiatives/initiative-clean-field-ops", project)
    with (project / "_bmad" / "custom" / "config.user.toml").open("a", encoding="utf-8") as config:
        config.write('\n[core]\nactive_initiative = "initiative-clean-field-ops"\n')
    run("pixi run bmad-loop init", project)
    policy = project / ".bmad-loop" / "policy.toml"
    text, changed = re.subn(
        r'(?m)^source = "sprint-status"', 'source = "tickets"', policy.read_text(encoding="utf-8"), count=1
    )
    assert changed, "the policy file has no [stories] source line"
    policy.write_text(text, encoding="utf-8")
    run("pixi run git add -A", project)
    run('pixi run git -c user.name=test -c user.email=test@example.invalid commit -q -m "Set up"', project)
    plan = run("pixi run bmad-loop run --dry-run", project)
    assert "3 ready of 5 tickets" in plan and "bmad-build-auto ticket 1.2" in plan


def new_project(project: Path, channel: str | None) -> None:
    project.mkdir()
    run("git init --quiet", project)
    (project / ".gitignore").write_text(".pixi/\n")
    (init,) = documented()[SECTIONS[0]]
    assert init == "pixi init"
    run(f"{init} -c {channel} -c conda-forge" if channel else init, project)


def start_programs(project: Path) -> None:
    installed = project / ".pixi" / "envs" / "default" / ("Scripts" if os.name == "nt" else "bin")
    for program in PROGRAMS:
        # `pixi run` would find one elsewhere on the machine as well.
        assert (installed / (f"{program}.bat" if os.name == "nt" else program)).is_file(), f"{program} is not installed"
        assert run(f"pixi run {program} --help", project).strip(), f"{program} --help prints nothing"


def start_skills(project: Path, expected: str, scripts: str = "") -> None:
    """`bmad setup`, then each skill's first step, as the recipes test them."""
    check = RECIPES / "bmad-method" / "test_skills.mjs"
    env = {"SKILLS_PROJECT": str(project), "EXPECTED_SKILLS": expected, "SKILL_SCRIPT": scripts}
    run(f'pixi run node "{check}"', project, **env)


def everything_route(project: Path, channel: str) -> None:
    """The ten packages in one project: the official ones, and each optional one with its own command."""
    add, install = documented()[SECTIONS[1]]
    new_project(project, channel)
    run(" ".join([add, *OPTIONAL, "bmad-method-sample-data"]), project)
    run(install, project)
    flags = install.partition("bmad-install-all")[2]
    for command, *_ in OPTIONAL.values():
        run(f"pixi run {command}{flags}", project)
    start_programs(project)
    _, expected, scripts = zip(*OPTIONAL.values(), strict=True)
    start_skills(project, " ".join([OFFICIAL, *expected]), " ".join(filter(None, scripts)))
    loop_reads_the_sample_tickets(project)
    print(f"{len(skills(project))} skills of the ten packages in one project")


def pinned_route(project: Path, channel: str | None) -> None:
    """The released versions, in a project of their own: each skill comes from a release tag, and so does the loop."""
    new_project(project, channel)
    for command in documented()[SECTIONS[2]]:
        run(command, project)
    unpinned = sorted(
        name for name, skill in skills(project).items() if not re.fullmatch(r"v\d+\.\d+\.\d+", skill.get("ref", ""))
    )
    assert not unpinned, f"these skills come from no release tag: {unpinned}"
    assert "bmad-loop runs the packaged release" in run("pixi run bmad-loop-install --status", project)
    start_programs(project)
    start_skills(project, OFFICIAL)


def pixi_route(project: Path, channel: str | None) -> None:
    commands = documented()
    new_project(project, channel)
    for command in commands[SECTIONS[1]]:
        run(command, project)
    official = set(skills(project))
    assert "bmad-loop runs the source copy" in run("pixi run bmad-loop-install --status", project)
    start_programs(project)
    for command in commands[SECTIONS[3]]:
        run(command, project)
    optional = set(skills(project)) - official
    assert {"skf-forger", "mc-agent"} <= optional, sorted(optional)

    for section in SECTIONS[4:]:
        for command in commands[section]:
            run(command, project)
    assert set(skills(project)) == official | optional
    assert "bmad-loop runs the source copy" in run("pixi run bmad-loop-install --status", project)

    start_skills(project, f"{OFFICIAL} skf-:16 mc-:15")


def upstream_route(project: Path, skill_forge: str) -> Path:
    """Upstream's README, with the same modules and targets. Returns the loop program's package folder."""
    project.mkdir()
    run("git init --quiet", project)
    run(f"npx --yes bmad-method install -m {MODULES} {TARGETS} -y --no-telemetry", project)
    run(
        f'npx --yes skills@~1.13.1 add "{SKILL_FORGE}#{skill_forge}" --skill "*" --agent claude-code universal -y',
        project,
    )
    tools = project.parent / "uv-tools"
    run(
        f'uv tool install "{LOOP_GIT}"', project, UV_TOOL_DIR=str(tools), UV_TOOL_BIN_DIR=str(project.parent / "uv-bin")
    )
    (package,) = (path for path in (tools / "bmad-loop").rglob("bmad_loop") if path.parent.name == "site-packages")
    return package


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("folder", type=Path)
    parser.add_argument("--channel")
    parser.add_argument("--list", action="store_true", help="print the documented commands and stop")
    options = parser.parse_args()
    if options.list:
        for section, commands in documented().items():
            print(f"{section}\n  " + "\n  ".join(commands))
        return
    folder = options.folder.resolve()
    folder.mkdir(parents=True)
    ours, theirs = folder / "pixi", folder / "upstream"
    pixi_route(ours, options.channel)
    pinned_route(folder / "pinned", options.channel)
    if options.channel:
        everything_route(folder / "everything", options.channel)

    locked = skills(ours)
    loop = upstream_route(theirs, locked["skf-forger"]["ref"])
    upstream = set(skills(theirs))
    extra = set(locked) - upstream
    assert upstream <= set(locked), f"upstream's route also lays {sorted(upstream - set(locked))}"
    assert all(name.startswith(("mc-", "bmod-mc", "bmod-manticore")) for name in extra), sorted(extra)
    same_skills(ours, theirs, upstream)
    (mine,) = (
        path
        for path in (ours / ".pixi" / "envs" / "default" / "share" / "bmad-loop").rglob("bmad_loop")
        if path.is_dir() and path.parent.name == "site-packages"
    )
    assert files(mine) == files(loop), "the bmad-loop program differs from `uv tool install`"
    print(f"Same as upstream's route: {len(upstream)} skills and the bmad-loop program ({len(files(mine))} files)")


if __name__ == "__main__":
    main()
