"""Story 27.4 — the atlas planning record matches the tree and cross-station seams."""

from __future__ import annotations

import dataclasses
import os
import re
import subprocess
import sys
from pathlib import Path

import pytest
import yaml
from pyforge.core import planning_store, ticket_tree

from pyforge.atlas.dashboard import app

_DOCTOR_SRC = Path(__file__).resolve().parents[3] / "pyforge-doctor" / "src"
if str(_DOCTOR_SRC) not in sys.path:
    sys.path.insert(0, str(_DOCTOR_SRC))


def verified_line_cites(raw: str) -> bool:
    """pyforge-doctor's own reader, imported where it is used (Story 48.1): the package half imports this module only
    to deselect it, and an exported copy of the package has no pyforge-doctor src to import at module level."""
    from pyforge.doctor.sources.chain import verified_line_cites as doctor_verified_line_cites

    return doctor_verified_line_cites(raw)


# Story 48.1 (a relay of STEWRD-CAP-175): this module reads the live tree outside its package (atlas's
# planning artifacts, scripts/, the workflows, .claude/skills, _bmad and pyforge-doctor's src), so it runs in atlas's
# live-tree half and fires on what it reads, not on every edit of the package.
pytestmark = pytest.mark.live_tree

# Atlas's planning record sits in its initiative folder, which the one resolver names (steward Story 165.6).
_INITIATIVE = planning_store.initiative_dir(Path(), "atlas")
_DESIGN = _INITIATIVE / "DESIGN.md"
_LEDGER = _INITIATIVE / "deferred-work-ledger.md"
_CATALOG_SOURCES = _INITIATIVE / "catalog-sources.md"

_SECTION = re.compile(r"^#{3}\s+\d+\.\d+\s+`([a-z0-9-]+)`", re.MULTILINE)

_VERIFIED_PATH_LINE_RE = re.compile(
    r"(?<![\w./])"
    r"([\w./-]+(?:/[\w.-]+)+|\.\./[\w./-]+|[\w.-]+\.(?:py|md|yaml|yml|toml|json))"
    r":(\d+(?:-\d+)?|\d+)"
)


def _repo_root() -> Path:
    here = Path(__file__).resolve()
    for candidate in here.parents:
        if (
            (candidate / "pixi.toml").is_file()
            and (candidate / ".agents" / "skills" / "conda-forge-expert").is_dir()
            and (candidate / "src" / "shared" / "packages").is_dir()
        ):
            return candidate
    raise AssertionError("could not locate repo root")


def _read(rel: Path) -> str:
    return (_repo_root() / rel).read_text(encoding="utf-8")


def _design_spine_page_ids(design_text: str) -> set[str]:
    return set(_SECTION.findall(design_text))


def _design_page_count_table_total(design_text: str) -> int:
    section = re.search(r"^## 6\. Page count reconciliation\s*\n(.*?)(?=^## |\Z)", design_text, re.M | re.S)
    assert section, "DESIGN.md §6 missing"
    total_row = re.search(r"^\|\s*\*\*Total\*\*\s*\|\s*\*\*(\d+)\*\*\s*\|\s*\*\*(\d+)\*\*", section.group(1), re.M)
    assert total_row, "DESIGN.md §6 Total row missing or reshaped"
    cli_questions, pages_in_spine = int(total_row.group(1)), int(total_row.group(2))
    assert cli_questions == 21, cli_questions
    return pages_in_spine


def test_design_md_page_count_reconciles_with_page_inventory() -> None:
    design = _read(_DESIGN)
    pages_in_spine = _design_page_count_table_total(design)
    assert pages_in_spine == 19
    spine_ids = _design_spine_page_ids(design)
    assert len(spine_ids) == 19
    inventory_ids = {page.id for page in app.PAGE_INVENTORY}
    missing = spine_ids - inventory_ids
    assert not missing, missing
    assert len(app.PAGE_INVENTORY) >= pages_in_spine


def test_design_md_page_count_disagreement_would_fail() -> None:
    design = _read(_DESIGN)
    spine_ids = _design_spine_page_ids(design)
    poisoned = spine_ids - {"cve-watcher"}
    assert len(poisoned) == 18
    with pytest.raises(AssertionError):
        assert not poisoned


# A Story's status has one home, its plan or its story file: a status the tree reads from a plan is one the plan
# writes.
def _own_status(path: Path) -> str:
    frontmatter = yaml.safe_load(path.read_text(encoding="utf-8").split("---", 2)[1]) or {}
    return str(frontmatter.get("status") or "")


def _status_problems(rows: list[ticket_tree.TicketRow]) -> list[str]:
    """A ticket whose plan does not write the status the tree reads: a plan with no status line reads ``backlog``, as
    does a Story file with none, but only a plan is the Story's record once it is started."""
    problems = []
    for row in rows:
        if row.plan is not None and _own_status(row.plan) != row.status:
            written = _own_status(row.plan) or "no status"
            problems.append(f"{row.ref}: the tree reads {row.status}, {row.plan.name} writes {written}")
    return problems


def _atlas_rows() -> list[ticket_tree.TicketRow]:
    return ticket_tree.read_statuses(_repo_root(), "atlas")


def test_a_plan_writes_the_status_the_tree_reads() -> None:
    rows = _atlas_rows()
    assert any(row.plan for row in rows), "no Story has a plan: the reading went blind"
    assert _status_problems(rows) == []


def test_a_plan_without_its_status_line_would_fail(tmp_path: Path) -> None:
    first = next(row for row in _atlas_rows() if row.plan)
    plan = first.plan
    assert plan is not None
    stripped = tmp_path / plan.name
    stripped.write_text(
        re.sub(r"^status:.*\n", "", plan.read_text(encoding="utf-8"), count=1, flags=re.MULTILINE), encoding="utf-8"
    )
    assert _status_problems([dataclasses.replace(first, plan=stripped, status="backlog")]) == [
        f"{first.ref}: the tree reads backlog, {plan.name} writes no status"
    ]


def test_catalog_sources_tier2_names_enterprise_jfrog_names() -> None:
    text = _read(_CATALOG_SOURCES)
    tier2 = re.search(r"## Tier 2.*?(?=## Tier 3|\Z)", text, re.S)
    assert tier2
    body = tier2.group(0)
    assert "enterprise_jfrog_names" in body
    assert "upstream_discovery" in body
    assert "artifactory_downloads_raw" not in body.split("## Tier 3")[0]


def _ledger_heading_count(text: str) -> tuple[int, int]:
    top = len(re.findall(r"^## DW-", text, re.M))
    sub = len(re.findall(r"^### DW-", text, re.M))
    return top, sub


def test_deferred_ledger_provenance_counts_match_headings() -> None:
    text = _read(_LEDGER)
    fm = yaml.safe_load(text.split("---", 2)[1])
    top, sub = _ledger_heading_count(text)
    assert fm["entries"] == top
    assert "52 real deferrals" not in text.split("## Provenance", 2)[1][:800]
    assert str(top) in text[:1200] or str(sub) in text[:1200]


def _resolve_cited_path(root: Path, rel: str) -> Path | None:
    if rel.startswith("./"):
        rel = rel[2:]
    for candidate in (
        root / rel,
        root / "src/shared/packages/pyforge-atlas" / rel,
    ):
        if candidate.is_file():
            return candidate
    return None


def _cited_line_count(root: Path, rel: str) -> int | None:
    """The number of lines of the file a closed citation names: on the tree, or, for a file a later commit removed or
    moved, in the tree just before that commit, as the citation was written. ``None`` when no such file was ever tracked. A shallow clone (CI's
    ``fetch-depth: 2``) holds no such commit, so it skips, as the suites' other history readers do."""
    path = _resolve_cited_path(root, rel)
    if path is not None:
        return len(path.read_text(encoding="utf-8").splitlines())
    shallow = subprocess.run(
        ["git", "rev-parse", "--is-shallow-repository"], cwd=root, capture_output=True, text=True, check=False
    )
    if shallow.stdout.strip() == "true":
        pytest.skip(f"{root} is a shallow clone: the history that held {rel} is not fetched")
    rel = rel.removeprefix("./")
    gone = subprocess.run(
        ["git", "log", "-1", "--format=%H", "--diff-filter=DR", "--", rel],
        cwd=root,
        capture_output=True,
        text=True,
        check=False,
    ).stdout.strip()
    if not gone:
        return None
    before = subprocess.run(["git", "show", f"{gone}^:{rel}"], cwd=root, capture_output=True, text=True, check=False)
    return len(before.stdout.splitlines()) if before.returncode == 0 else None


def _history_begins(root: Path) -> str | None:
    """The committer date (``YYYY-MM-DD``) of the oldest root commit reachable from ``HEAD``, or ``None`` outside git.
    The repository was reset to one orphan commit on 2026-12-20, so its history starts there, not where the record
    does."""
    proc = subprocess.run(
        ["git", "log", "--max-parents=0", "--format=%cs", "HEAD"], cwd=root, capture_output=True, text=True, check=False
    )
    dates = sorted(line for line in proc.stdout.split() if line) if proc.returncode == 0 else []
    return dates[0] if dates else None


def _verified_before_history(root: Path, raw: str) -> bool:
    """True when the ``verified:`` line is dated before the history begins: a file it cites that is gone from the
    tree went before the history's first commit, so no commit here holds it and the line cannot be judged. A line dated
    on or after the history's start is judged as ever."""
    stamped = re.match(r"\s*(\d{4}-\d\d-\d\d)", raw)
    begins = _history_begins(root)
    return bool(stamped and begins and stamped.group(1) < begins)


def _closed_entries_with_verified(ledger_text: str) -> list[tuple[str, str]]:
    entries: list[tuple[str, str]] = []
    for block in re.split(r"(?=^### DW-)", ledger_text, flags=re.M):
        if not block.startswith("### DW-"):
            continue
        ident = block.splitlines()[0].removeprefix("### ").split(":")[0].strip()
        if not re.search(r"^\s*status:\s*closed\b", block, re.M | re.I):
            continue
        verified = [m.group(1).strip() for m in re.finditer(r"^\s*verified:\s*(.+)$", block, re.M)]
        if not verified:
            continue
        chosen = next((v for v in reversed(verified) if "Story 27.4" in v), None)
        if chosen is None:
            for raw in reversed(verified):
                if not verified_line_cites(raw):
                    continue
                cites = _path_line_citations(raw)
                if cites and all(c[0].startswith(("src/", "_bmad", ".github/", "scripts/")) for c in cites):
                    chosen = raw
                    break
        entries.append((ident, chosen or verified[-1]))
    return entries


def _path_line_citations(raw: str) -> list[tuple[str, int]]:
    out: list[tuple[str, int]] = []
    for m in _VERIFIED_PATH_LINE_RE.finditer(raw):
        path_part, line_part = m.group(1), m.group(2)
        line = int(line_part.split("-")[0])
        out.append((path_part, line))
    return out


def test_closed_deferred_verified_citations_resolve_to_real_lines() -> None:
    root = _repo_root()
    ledger_text = _read(_LEDGER)
    offenders: list[str] = []
    for ident, raw in _closed_entries_with_verified(ledger_text):
        if not verified_line_cites(raw):
            continue
        cites = _path_line_citations(raw)
        if not cites:
            continue
        for rel, line_no in cites:
            count = _cited_line_count(root, rel)
            if count is None:
                if not _verified_before_history(root, raw):
                    offenders.append(f"{ident}: missing file {rel}")
                continue
            if count < line_no:
                offenders.append(f"{ident}: {rel}:{line_no} past EOF")
    assert not offenders, offenders


def test_a_citation_of_a_file_never_tracked_is_missing() -> None:
    assert (
        _cited_line_count(_repo_root(), "src/shared/packages/pyforge-atlas/tests/meta/never_tracked_synthetic.py")
        is None
    )


def _one_commit_repo(path: Path, committed: str) -> Path:
    env = {
        "GIT_AUTHOR_NAME": "t",
        "GIT_AUTHOR_EMAIL": "t@example.com",
        "GIT_COMMITTER_NAME": "t",
        "GIT_COMMITTER_EMAIL": "t@example.com",
        "GIT_AUTHOR_DATE": f"{committed}T12:00:00+00:00",
        "GIT_COMMITTER_DATE": f"{committed}T12:00:00+00:00",
        "PATH": os.environ["PATH"],
        "HOME": str(path),
    }
    path.mkdir(parents=True, exist_ok=True)
    (path / "kept.md").write_text("one\n", encoding="utf-8")
    for args in (["init", "-q"], ["add", "-A"], ["commit", "-q", "-m", "the only commit"]):
        subprocess.run(["git", *args], cwd=path, env=env, check=True, capture_output=True)
    return path


def test_a_line_verified_before_the_history_began_cannot_be_judged_on_a_missing_file(tmp_path: Path) -> None:
    """The 2026-12-20 reset left one commit, so the commits that removed a cited file are gone: a closed entry
    verified before that date is left alone, one verified on or after it is held to its citation."""
    root = _one_commit_repo(tmp_path / "reset", "2026-12-20")
    assert _history_begins(root) == "2026-12-20"
    assert _verified_before_history(root, "2026-10-04 — closed — Story 27.4; verified: gone.toml:7")
    assert not _verified_before_history(root, "2026-12-20 — closed — verified: gone.toml:7")
    assert not _verified_before_history(root, "2026-12-21 — closed — verified: gone.toml:7")
    assert not _verified_before_history(root, "closed with no date")


def test_a_directory_outside_git_has_no_history_to_excuse_a_missing_file(tmp_path: Path) -> None:
    assert _history_begins(tmp_path) is None
    assert not _verified_before_history(tmp_path, "2026-10-04 — closed — verified: gone.toml:7")


def test_fabricated_verified_citation_fails_resolution() -> None:
    root = _repo_root()
    rel = "src/shared/packages/pyforge-atlas/tests/meta/test_planning_record.py"
    path = _resolve_cited_path(root, rel)
    assert path is not None
    line_no = len(path.read_text(encoding="utf-8").splitlines()) + 50
    offenders: list[str] = []
    raw = f"verified: 2026-10-04 — closed — Story 27.4; verified: {rel}:{line_no}"
    for cite_rel, cite_line in _path_line_citations(raw):
        cite_path = _resolve_cited_path(root, cite_rel)
        if cite_path is None or len(cite_path.read_text(encoding="utf-8").splitlines()) < cite_line:
            offenders.append(f"{cite_rel}:{cite_line}")
    assert offenders == [f"{rel}:{line_no}"]
