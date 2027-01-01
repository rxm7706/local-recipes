"""The `bmad-sample-data` command: list BMad's sample inputs, and copy one into a project."""

import argparse
import os
import shutil
import sys
from pathlib import Path

DATA = Path(__file__).resolve().parent / "data"


def main() -> int:
    parser = argparse.ArgumentParser(prog="bmad-sample-data", description=__doc__)
    verbs = parser.add_subparsers(dest="verb", required=True)
    verbs.add_parser("path", help="print the folder that holds the samples")
    listing = verbs.add_parser("list", help="list the sections, or what one folder holds")
    listing.add_argument("folder", nargs="?", default=".")
    copy = verbs.add_parser("copy", help="copy a sample into the current project")
    copy.add_argument("sample", help="a path that `list` prints")
    copy.add_argument("to", nargs="?", type=Path, help="where to; a sample initiative goes to _bmad-output/ by default")
    options = parser.parse_args()
    if options.verb == "path":
        print(DATA)
        return 0

    asked = options.folder if options.verb == "list" else options.sample
    found = (DATA / asked).resolve()
    whole = options.verb == "copy" and found == DATA
    if whole or not found.is_relative_to(DATA) or not found.exists():
        print(f"bmad-sample-data: no sample {asked!r}; see `bmad-sample-data list`", file=sys.stderr)
        return 1
    if options.verb == "list":
        for entry in sorted(found.iterdir()) if found.is_dir() else [found]:
            print(entry.relative_to(DATA).as_posix() + ("/" if entry.is_dir() else ""))
        return 0

    initiative = found.parent == DATA / "sample-initiatives" and found.is_dir()
    to = options.to or (Path("_bmad-output") / found.name if initiative else Path(found.name))
    if os.path.lexists(to):
        print(f"bmad-sample-data: {to} exists already; nothing was copied", file=sys.stderr)
        return 1
    try:
        to.parent.mkdir(parents=True, exist_ok=True)
        if found.is_dir():
            shutil.copytree(found, to)
        else:
            shutil.copy(found, to)
    except OSError as error:
        print(f"bmad-sample-data: cannot copy to {to}: {error}", file=sys.stderr)
        return 1
    print(f"copied {asked} to {to.as_posix()}")
    if initiative:
        print(f'To work on it, set active_initiative = "{to.name}" under [core] in _bmad/custom/config.user.toml.')
        print('For bmad-loop, also set source = "tickets" under [stories] in .bmad-loop/policy.toml.')
    return 0


if __name__ == "__main__":
    sys.exit(main())
