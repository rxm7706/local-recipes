"""The `bmad-loop` and `bmad-loop-install` commands of the conda package.

The package holds the last release. `bmad-loop-install` puts the newest code of the default branch beside it, in this
environment, and `bmad-loop` then runs that copy. `bmad-loop-install --pinned` goes back to the release.
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
from importlib import metadata
from pathlib import Path

REPOSITORY = "https://github.com/bmad-code-org/bmad-loop.git"
#: A source copy is used only when these import: the command line, the dashboard and the HTTP client.
CHECK = "import bmad_loop.cli, bmad_loop.tui.app, httpx"
#: Hooks that `bmad-loop init` writes name the command in argv[0], so the source copy is started under that name.
START = "import sys; sys.argv[0] = sys.argv.pop(1); from bmad_loop.cli import main; sys.exit(main())"


def _source() -> Path:
    return Path(sys.prefix) / "share" / "bmad-loop" / "source"


def _python(folder: Path) -> Path:
    return folder / ("Scripts/python.exe" if os.name == "nt" else "bin/python")


def _commit(folder: Path) -> str:
    """The commit a source copy was installed from, as its installer recorded it."""
    for record in folder.glob("**/bmad_loop-*.dist-info/direct_url.json"):
        return json.loads(record.read_text(encoding="utf-8")).get("vcs_info", {}).get("commit_id", "unknown")
    return "unknown"


def main() -> int:
    """Run the source copy if there is one, else the packaged release."""
    if os.name == "nt":
        # `bmad-loop init` writes the command's own path into the hooks. conda starts it through Scripts/bmad-loop-script.py,
        # and the program would then look for bmad-loop.exe beside python.exe, where conda has none.
        sys.argv[0] = str(Path(sys.prefix) / "Scripts" / "bmad-loop.exe")
    if not _source().exists():
        from bmad_loop.cli import main as release

        return release()
    python = _python(_source())
    if not python.exists():
        print(f"bmad-loop: {_status()}", file=sys.stderr)
        return 1
    # -P keeps the folder the user is in off the import path: a project may hold a yaml.py of its own.
    command = [str(python), "-P", "-c", START, sys.argv[0], *sys.argv[1:]]
    if os.name == "nt":
        return _wait(subprocess.Popen(command))
    os.execv(command[0], command)


def _wait(child: subprocess.Popen[bytes]) -> int:
    """The child's exit code. Ctrl-C reaches the child as well, which stops by itself after it has saved its run."""
    while True:
        try:
            return child.wait()
        except KeyboardInterrupt:
            continue


def _status() -> str:
    if _source().exists():
        if not _python(_source()).exists():
            # The copy links to the Python it was made with, which an update of the environment can replace.
            return (
                "the source copy was made for another Python and cannot start. Run `bmad-loop-install` to fetch it "
                "again, or `bmad-loop-install --pinned` for the packaged release"
            )
        return f"bmad-loop runs the source copy, commit {_commit(_source())}"
    return f"bmad-loop runs the packaged release, {metadata.version('bmad-loop')}"


def _install_source(ref: str | None, dry_run: bool) -> int:
    new = _source().with_name("source.new")
    wanted = f"bmad-loop @ git+{REPOSITORY}" + (f"@{ref}" if ref else "")
    # The copy reads its dependencies from this environment, so only bmad-loop itself is fetched.
    steps = [
        ["uv", "venv", "--quiet", "--relocatable", "--system-site-packages", "--python", sys.executable, str(new)],
        ["uv", "pip", "install", "--python", str(_python(new)), "--no-deps", "--refresh", wanted],
        [str(_python(new)), "-P", "-c", CHECK],
    ]
    if dry_run:
        for step in steps:
            print(" ".join(f'"{word}"' if " " in word else word for word in step))
        return 0
    shutil.rmtree(new, ignore_errors=True)
    for step in steps:
        try:
            code = subprocess.call(step)
        except OSError as error:
            print(f"bmad-loop-install: cannot run {step[0]}: {error}", file=sys.stderr)
            code = 1
        if code:
            shutil.rmtree(new, ignore_errors=True)
            print(f"bmad-loop-install: failed, nothing changed; {_status()}", file=sys.stderr)
            return code
    return _replace(new)


def _replace(new: Path | None) -> int:
    """Put `new` where the source copy is, or only take that copy away. The old copy stays whole until the new one is in."""
    source = _source()
    old = source.with_name(f"source.old-{os.getpid()}")
    try:
        if source.exists():
            source.rename(old)
        if new:
            new.rename(source)
    except OSError as error:
        if old.exists():
            old.rename(source)
        if new:
            shutil.rmtree(new, ignore_errors=True)
        print(f"bmad-loop-install: failed, nothing changed: {error}. Is a bmad-loop running?", file=sys.stderr)
        return 1
    for left in source.parent.glob("source.old-*"):
        shutil.rmtree(left, ignore_errors=True)
    print(_status())
    return 0


def install() -> int:
    parser = argparse.ArgumentParser(
        prog="bmad-loop-install",
        description="Choose the bmad-loop program this environment runs. With no option: the newest code of the default "
        "branch, fetched from GitHub.",
    )
    which = parser.add_mutually_exclusive_group()
    which.add_argument("--pinned", action="store_true", help="run the release this package holds; fetches nothing")
    which.add_argument("--ref", help="run a tag, a commit or another branch, fetched from GitHub")
    which.add_argument("--status", action="store_true", help="say which program runs now, and change nothing")
    parser.add_argument("--dry-run", action="store_true", help="print what would run, and change nothing")
    options = parser.parse_args()
    if options.status:
        print(_status())
        return 0
    if not options.pinned:
        return _install_source(options.ref, options.dry_run)
    if options.dry_run:
        print(f"remove {_source()}")
        return 0
    return _replace(None)
