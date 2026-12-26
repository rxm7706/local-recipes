"""Read the fixture store's statuses with the leaf loaded by path (marshal Story 139.1, CORE-CAP-17).

A caller with neither ``uv`` nor an installed ``pyforge-core`` (herald's page and deck scripts, which run in the
``site`` environment or from a blobless clone) reads statuses this way: it puts the leaf's ``src`` on ``sys.path``
and loads ``pyforge.core.planning_store`` and ``pyforge.core.ticket_tree`` from the tree. This script does the same
on the fixture tree tracked beside it (``tests/fixtures/ticket_store/``, a checkout root holding a program store) and
prints one line per ticket, ``<initiative> <ref> <status> <ledger_key or ->``, for each initiative the fixture holds.

    pixi run --frozen -e site python src/shared/packages/pyforge-core/tests/by_path/read_fixture_store.py
    python -S -I src/shared/packages/pyforge-core/tests/by_path/read_fixture_store.py

It imports only the standard library before the leaf, so it runs under ``python -S -I`` too, with no
site-packages and no environment variable on the path. Exit 0 when every initiative of the fixture reads; any
error is the reader's own and exits non-zero with its traceback.
"""

from __future__ import annotations

import sys
from pathlib import Path

PACKAGE_DIR = Path(__file__).resolve().parents[2]
FIXTURE_ROOT = PACKAGE_DIR / "tests" / "fixtures" / "ticket_store"

sys.path.insert(0, str(PACKAGE_DIR / "src"))

from pyforge.core import planning_store, ticket_tree  # noqa: E402  (the leaf comes from the tree, by path)


def main() -> int:
    loaded = Path(ticket_tree.__file__).resolve()
    if PACKAGE_DIR not in loaded.parents:
        print(f"the leaf did not load from the tree: {loaded}", file=sys.stderr)
        return 1
    read = 0
    for name in planning_store.initiatives():
        if not planning_store.initiative_dir(FIXTURE_ROOT, name).is_dir():
            continue
        rows = ticket_tree.read_statuses(FIXTURE_ROOT, name)
        read += 1
        if not rows:
            print(f"{name} (no tickets)")
        for row in rows:
            print(f"{name} {row.ref} {row.status} {row.ledger_key or '-'}")
    if read == 0:
        print(f"no initiative found under {planning_store.store_root(FIXTURE_ROOT)}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
