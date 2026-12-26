"""Doctor Story 58.1 (DOCTOR-CAP-97) -- the live-tree half of
``test_sources_hygiene.py``.

The live-repo tests (zero false positives against warden; the one file of no
convention a record cites stays cited) run ``hygiene.gather`` against this
repository's own root, so they run in the station's live-tree half; every
fixture test stays in ``test_sources_hygiene.py`` (the package half).
"""

from __future__ import annotations

from pathlib import Path

import pytest
from pyforge.core import planning_store
from test_sources_hygiene import _isolate_git_env  # noqa: F401 -- the module's autouse scrub

from pyforge.doctor.hygiene_definitions import HygieneFindingKind
from pyforge.doctor.sources import hygiene

# Story 117.4 (STEWRD-CAP-175): this module reads the live tree outside its package, so it runs in the
# station's live-tree half (pyforge-<station>-live-test) and fires on what it reads, not on every edit of the package.
pytestmark = pytest.mark.live_tree


def _require_repo_root() -> Path:
    """This repository's root, resolved when a test runs (never at import time)."""
    root = Path(__file__).resolve().parents[6]
    assert (root / ".claude").is_dir(), f"{root} is not the local-recipes checkout root (no .claude/)"
    return root


# --- Row: zero false positives against warden (live) -----------------------


def test_live_repo_gather_reports_no_finding_naming_warden() -> None:
    repo_root = _require_repo_root()
    findings = hygiene.gather(repo_root)
    assert not any(f.evidence.get("station") == "warden" for f in findings)


# --- Row: a file of no convention stays cited by its record (live) ----------


def _initiative(station: str) -> str:
    """``station``'s initiative folder, relative to the repository root, as the resolver names it."""
    return planning_store.initiative_dir(Path(), station).as_posix() + "/"


#: The file of no convention beside an initiative ticket, with the record that cites it (doctor Story 30.4). The file
#: name is joined from two parts so this test's own text never holds the whole basename (`gather()`'s orphan check
#: greps the repo, this file included). The row reads the citing record itself, because other text also names the file
#: and would keep `gather()` quiet after the citation is lost.
_CITED = (
    _initiative("herald") + "deckcraft-board-epics-displaced-2026-08-08",
    ".json",
    _initiative("marshal") + "deferred-work-ledger.md",
)


def test_live_repo_the_cited_file_of_no_convention_stays_cited_by_its_record() -> None:
    """Guards that one citation, and only that, so an orphan added elsewhere stays a warn, not a red doctor suite.
    Detection is proven on a fixture: ``test_orphan_file_with_no_inbound_references_resolves_true_not_a_warn`` and
    the all-classes fixture in ``test_sources_hygiene.py``."""
    repo_root = _require_repo_root()
    stem, ext, citing = _CITED
    relpath = stem + ext
    assert (repo_root / relpath).is_file(), f"{relpath} moved -- update this row"
    basename = relpath.rsplit("/", 1)[1]
    assert basename in (repo_root / citing).read_text(encoding="utf-8"), (
        f"{citing} no longer cites {basename} -- restore the citation or update this row"
    )
    findings = hygiene.gather(repo_root)
    reported = {f.evidence.get("path") for f in findings if f.check == HygieneFindingKind.ORPHAN_FILE.value}
    assert relpath not in reported
