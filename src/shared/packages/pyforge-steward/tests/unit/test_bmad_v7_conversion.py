"""The v6-to-v7 conversion script and its verifier (steward Story 164.3, spec-pyforge-steward CAP-194).

Every case runs on a fixture tree built in ``tmp_path``: two station projects in the v6 shape, the hand-written program
container, and upstream's ``tickets.py`` and ``frontmatter.py`` copied from this repository's ``_bmad/method/scripts/``
(upstream's scripts are called, never copied into the estate's code). Nothing here reads or writes the live store.
"""

from __future__ import annotations

import filecmp
import json
import os
import re
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path

import pytest

# The cases copy upstream's scripts and run this repository's two scripts: they read outside the package.
pytestmark = pytest.mark.live_tree

REPO = Path(__file__).resolve().parents[6]
CONVERT = REPO / "scripts" / "bmad_v7_convert.py"
VERIFY = REPO / "scripts" / "bmad_v7_verify.py"
JUDGMENTS = REPO / "docs" / "governance" / "bmad-v7-conversion-judgments.toml"
UPSTREAM = REPO / "_bmad" / "method" / "scripts"

ATLAS_V6 = "_bmad-output/projects/pyforge-atlas/planning-artifacts"
STEWARD_V6 = "_bmad-output/projects/pyforge-steward/planning-artifacts"
PROGRAM = "_bmad-output/program-pyforge"
ATLAS = f"{PROGRAM}/tickets/initiative-pyforge-atlas"
STEWARD = f"{PROGRAM}/tickets/initiative-pyforge-steward"

ATLAS_EPICS = """\
# pyforge-atlas - Epic Breakdown

## Epic 1: The atlas reads the channel (spec-pyforge-atlas CAP-1)

The atlas reads the conda-forge channel once a day.

### Story 1.1: the channel is read

As an operator,
I want the channel read once a day,
So that the atlas is current.

**Type:** feature • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-atlas CAP-1; FR-1
**Given** a channel **When** the atlas runs **Then** the channel is read
**Status:** done

### Story 1.2: the read is cached

As an operator,
I want the read cached,
So that a rerun is fast.

**Type:** chore • **Effort:** S • **Deps:** S-1.1 • **FR/AD:** spec-pyforge-atlas CAP-1
**Given** a read **When** it reruns **Then** the cache answers
**Status:** backlog

### Story 1.3: the cache waits on steward

As an operator,
I want the cache to use steward's store,
So that one store holds it.

**Type:** chore • **Effort:** S • **Deps:** steward:S-2.1, S-1.1 • **FR/AD:** spec-pyforge-atlas CAP-1
**Given** steward's store **When** the cache writes **Then** it lands there
**Status:** blocked

## Epic 2: The atlas publishes (spec-pyforge-atlas CAP-2)

The atlas publishes what it read.

### Story 2.1: stamp advisory data

As an operator,
I want advisory data stamped,
So that its build is known.

**Type:** feature • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-atlas CAP-2
**Given** advisory data **When** it is built **Then** it carries a stamp
**Status:** done

### Story 2.2: the page is never specced

As an operator,
I want a page,
So that it shows.

**Type:** feature • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-atlas CAP-2
**Given** a page **When** it renders **Then** it shows
**Status:** backlog
"""

ATLAS_LEDGER = """\
# GENERATED - do not hand-edit.
development_status:
  epic-1: in-progress
  1-1-the-channel-is-read: done
  1-2-the-read-is-cached: backlog
  1-3-the-cache-waits-on-steward: blocked
  epic-1-retrospective: optional
  epic-2: in-progress
  2-1-stamp-advisory-data: done
  2-2-the-page-is-never-specced: backlog
  epic-2-retrospective: optional
"""

STEWARD_EPICS = """\
# pyforge-steward - Epic Breakdown

## Epic 2: The store is one place

The store is one place.

### Story 2.1: the store exists

As an operator,
I want one store,
So that everything is in it.

**Type:** chore • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-steward CAP-3
**Given** a tree **When** it converts **Then** one store holds it
**Status:** done

### Story 2.2: the retired host

As an operator,
I want the old host retired,
So that it is gone.

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-steward CAP-3
**Given** the old host **When** it retires **Then** it is gone
**Status:** blocked

### Story 2.3: the login is real

As an operator,
I want a real login,
So that the deployed profile is proven.

**Type:** feature • **Effort:** L • **Deps:** — • **FR/AD:** spec-pyforge-steward CAP-3
**Given** an IdP **When** the operator logs in **Then** the login returns 200
**Status:** done

### Story 2.4: the store is checked

As an operator,
I want the store checked,
So that a broken file is caught.

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-steward CAP-3
**Given** a broken file **When** the check runs **Then** it names the file
**Status:** done

### Story 2.6: the store is signed

As an operator,
I want a signed store,
So that a change is seen.

**Type:** feature • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-steward CAP-3
**Given** a store **When** it is signed **Then** a change breaks the signature
**Status:** done

## Epic 3: The store is kept

The store is kept.

### Story 3.1: the store is backed up

As an operator,
I want a backup,
So that the store survives a loss.

**Type:** chore • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-steward CAP-3
**Given** a store **When** it is backed up **Then** a copy exists
**Status:** backlog

### Story 2.5: the store is mirrored

As an operator,
I want a mirror,
So that the store is read near.

**Type:** chore • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-steward CAP-3
**Given** a store **When** it is mirrored **Then** a mirror reads the same
**Status:** backlog
"""

STEWARD_LEDGER = """\
development_status:
  epic-2: in-progress
  2-1-the-store-exists: done
  2-2-the-retired-host: blocked
  2-3-the-login-is-real: done
  2-4-the-store-is-checked: done
  2-6-the-store-is-signed: done
  epic-2-retrospective: optional
  epic-3: backlog
  3-1-the-store-is-backed-up: backlog
  2-5-the-store-is-mirrored: backlog
"""

DEFERRED_LEDGER = """\
---
doc_type: deferred-work-ledger
---

# pyforge-atlas - deferred-work ledger

### DW-atlas-1-1-1

- source_spec: `_bmad-output/projects/pyforge-atlas/planning-artifacts/specs/spec-1-1-the-channel-is-read.md`
  summary: the cache key ignores the channel label
  location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/cache.py:12
  status: open

### DW-atlas-1-1-2

- source_spec: `_bmad-output/projects/pyforge-atlas/planning-artifacts/specs/spec-1-1-the-channel-is-read.md`
  summary: a second note
  location: _bmad-output/projects/pyforge-atlas/planning-artifacts/epics.md:3
  status: open
"""


def spec(title: str, status: str, body: str = "", **extra: str) -> str:
    lines = ["---", f"title: '{title}'", "type: 'feature'", "created: '2026-08-01'", f"status: '{status}'"]
    lines += [f"{k}: {v}" for k, v in extra.items()]
    lines += ["---", "", f"# {title}", "", "## Intent", "", body or "The story's intent.", ""]
    return "\n".join(lines)


DONE_DEFERRED = (
    "\n  - summary: the read retries forever\n    evidence: |-\n      `src/shared/packages/pyforge-atlas/src/pyforge/atlas/read.py` loops.\n"
    "    location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/read.py:40\n    severity: low"
)


CHECKED_KEPT = (
    "surface-drift-exclude:\n  - _bmad-output/projects/pyforge-steward/planning-artifacts/epics.md\n"
    "difficulty: 'low'\n"
    "deferred:\n  - summary: the check reads the old store by path\n    evidence: |-\n"
    "      `_bmad-output/projects/pyforge-steward/planning-artifacts/epics.md` is read by its v6 path.\n"
    "    location: _bmad-output/projects/pyforge-steward/planning-artifacts/epics.md:3\n    severity: low\n"
)
CHECKED_LOCATION = "- location: _bmad-output/projects/pyforge-steward/planning-artifacts/epics.md:3"
CHECKED = (
    "---\ntitle: '2.4: The store is checked'\ntype: 'fix'\ncreated: '2026-08-01'\nstatus: 'in-progress'\n"
    "baseline_revision: 'unknown'\n" + CHECKED_KEPT + "---\n\n# 2.4: The store is checked\n\n## Intent\n\n"
    "The check names a broken file.\n\n## Review findings\n\n" + CHECKED_LOCATION + "\n"
)


# Upstream's `set_fields` reads the lines after the first of a multi-line double-quoted list item as comments and
# glues each to the entry before it, so from the third line on one earlier entry is swallowed per line (marshal's
# spec 33.14 lost five keys so). This item is eight lines long.
LOGIN_WARNINGS = (
    '\n  - "Effort L: a real flow, hand-rolled on the stdlib (core'
    "\n    stays free of third-party dependencies by its own constraint; the station's list"
    "\n    is curated, so add no client library). If the full live"
    "\n    round-trip cannot complete in one dispatch, land the"
    "\n    mechanics with mocked-transport unit coverage"
    "\n    and document the deferred live test in this story's log"
    "\n    and in the Spec's memlog, and never mark this story done while the"
    "\n    'returns 200 ... in the deployed profile' criterion is unverified.\""
)
LOGIN_CONTEXT = (
    "\n  - src/shared/packages/pyforge-steward/src/pyforge/steward/login.py"
    "\n  - _bmad-output/projects/pyforge-steward/planning-artifacts/epics.md"
)


# Text the path rewriter must leave as it reads: each shape once put a token's start at a `/` (after a glob's `*`, a
# URL's `:`, a template's `}` or a quote) or right after a `rev:` (the review of Story 164.3 counted 59 such tokens on
# the real tree). The planning root holds `README.md`, `.memlog.md`, `epics.md` and `retros/`, so each bare `/<name>`
# names a file the old rewriter found and rewrote.
NOT_PATHS = {
    "glob-star-slash-dot": "`_bmad-output/projects/*/planning-artifacts/specs/spec-*/.memlog.md`",
    "glob-star-slash": "`src/shared/packages/pyforge-*/README.md`",
    "glob-double-star": "`src/platform/**/README.md`",
    "glob-double-star-dot": "`archive/**/.memlog.md`",
    "url": '"https://..."',
    "file-url": "`--import=file://...`",
    "bare-root-file": "`/README.md`",
    "bare-root-ledger": "`/epics.md`",
    "bare-root-folder": "`/retros/`",
    "template-variable": "`{planning_artifacts}/epics.md`",
    "revision-path": "`origin/main:_bmad-output/projects/pyforge-atlas/planning-artifacts/epics.md`",
}
# ... beside paths it rewrites: a relative one, one in markdown bold, one under `{project-root}`
REWRITTEN = {
    "`retros/epic-1-retro-2026-08-02.md`": "`archive-v6/retros/epic-1-retro-2026-08-02.md`",
    "**_bmad-output/projects/pyforge-atlas/planning-artifacts/epics.md**": f"**{ATLAS}/archive-v6/epics.md**",
    "`{project-root}/_bmad-output/projects/pyforge-atlas/planning-artifacts/sprint-status-ledger.yaml`": (
        f"`{{project-root}}/{ATLAS}/archive-v6/sprint-status-ledger.yaml`"
    ),
}
TEST_ARCHITECTURE = (
    "# Test architecture\n\nNot paths:\n\n"
    + "".join(f"- {v}\n" for v in NOT_PATHS.values())
    + "\nPaths:\n\n"
    + "".join(f"- {k}\n" for k in REWRITTEN)
)


def write(root: Path, rel: str, text: str) -> None:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def build_fixture(root: Path) -> Path:
    """A v6 store with two stations, the hand-written program container and upstream's two scripts."""
    for name in ("tickets.py", "frontmatter.py"):
        write(root, f"_bmad/method/scripts/{name}", (UPSTREAM / name).read_text(encoding="utf-8"))
    write(root, "_bmad/config.toml", '[core]\noutput_folder = "{project-root}/_bmad-output"\n')
    write(
        root,
        "_bmad/custom/config.toml",
        '[modules.tea]\nprovisioned_by = "steward"\ntest_artifacts = "{output_folder}/planning-artifacts"\n',
    )
    # the hand-written program container (Story 164.3's second commit) and the guild's empty initiative
    write(
        root,
        f"{PROGRAM}/program-pyforge.md",
        '---\ntype: program\ntitle: "PyForge"\nparent: none\nstatus: in-progress\nrisk: low\n---\n\n# PyForge\n',
    )
    rows = []
    for i, name in enumerate(("atlas", "steward", "guild"), start=1):
        rows.append(f'[[initiative]]\nid = {i}\nslug = "initiative-pyforge-{name}"\ntitle = "{name}"\n')
    write(root, f"{PROGRAM}/tickets/tickets.toml", "\n".join(rows))
    write(
        root,
        f"{PROGRAM}/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md",
        '---\ntype: initiative\ntitle: "guild"\nparent: program-pyforge\nstatus: in-progress\nrisk: low\n---\n\n# guild\n',
    )
    write(
        root,
        "_bmad-output/PROJECTS.md",
        "# Projects\n\nAtlas plans in `_bmad-output/projects/pyforge-atlas/planning-artifacts/epics.md`.\n",
    )
    write(root, "_bmad-output/projects/pyforge-atlas/README.md", "# atlas\n")
    write(
        root,
        "_bmad-output/projects/pyforge-atlas/.bmad-config.toml",
        'output_folder = "_bmad-output/projects/pyforge-atlas"\n',
    )
    # atlas
    write(root, f"{ATLAS_V6}/epics.md", ATLAS_EPICS)
    write(root, f"{ATLAS_V6}/sprint-status-ledger.yaml", ATLAS_LEDGER)
    write(root, f"{ATLAS_V6}/deferred-work-ledger.md", DEFERRED_LEDGER)
    write(
        root,
        f"{ATLAS_V6}/prds/prd-pyforge-atlas-2026-07-17/prd.md",
        "---\ntitle: atlas PRD\n---\n\n# atlas PRD\n\n## Executive Summary\n\nThe atlas knows the channel. It answers fast.\n\n"
        "## Functional Requirements\n\n- **FR-1**: the channel is read daily\n- **FR-2**: advisory data is stamped\n",
    )
    write(
        root,
        f"{ATLAS_V6}/architecture/architecture-pyforge-atlas-2026-07-17/ARCHITECTURE-SPINE.md",
        "# Spine\n\nSee [the epics](../../epics.md).\n",
    )
    write(root, f"{ATLAS_V6}/specs/README.md", "# Story specs\n")
    write(
        root,
        f"{ATLAS_V6}/specs/spec-pyforge-atlas/SPEC.md",
        "---\nname: spec-pyforge-atlas\n---\n\n# atlas\n\n## Capabilities\n",
    )
    write(root, f"{ATLAS_V6}/specs/spec-pyforge-atlas/.memlog.md", "# memlog\n\n- (event 2026-08-01) Spec seeded.\n")
    write(
        root, f"{ATLAS_V6}/retros/epic-1-retro-2026-08-02.md", "---\nepic: 1\n---\n\n# Epic 1 retro\n\nIt went well.\n"
    )
    write(root, f"{ATLAS_V6}/test-architecture.md", TEST_ARCHITECTURE)
    write(root, f"{ATLAS_V6}/README.md", "# atlas planning\n")
    write(root, f"{ATLAS_V6}/.memlog.md", "# memlog\n")
    write(
        root,
        f"{ATLAS_V6}/specs/spec-1-1-the-channel-is-read.md",
        spec(
            "1.1: The channel is read",
            "done",
            "See [the epics](../epics.md).",
            baseline_revision="'0123456789abcdef0123456789abcdef01234567'",
            difficulty="'low'",
            surface='["src/shared/packages/pyforge-atlas/src/pyforge/atlas/read.py"]',
            deferred=DONE_DEFERRED,
        ),
    )
    write(
        root,
        f"{ATLAS_V6}/specs/spec-1-2-the-read-is-cached.md",
        spec(
            "1.2: The read is cached",
            "backlog",
            difficulty="'medium'",
            context="pyforge-atlas",
            surface='["src/shared/packages/pyforge-atlas/src/pyforge/atlas/cache.py"]',
            flag="\n  key: pyforge.atlas.cache\n  default: {production: off, dev: on}",
        ),
    )
    write(
        root,
        f"{ATLAS_V6}/specs/spec-1-3-the-cache-waits-on-steward.md",
        spec("1.3: The cache waits on steward", "blocked"),
    )
    write(
        root,
        f"{ATLAS_V6}/specs/spec-2-1-stamp-advisory-data.md",
        spec("2.1: Stamp advisory data", "superseded", superseded_by="'spec-2-1-stamp-advisory-data-2.md'"),
    )
    write(
        root,
        f"{ATLAS_V6}/specs/spec-2-1-stamp-advisory-data-2.md",
        spec("2.1: Stamp advisory data, again", "done", baseline_revision="'89abcdef0123456789abcdef0123456789abcdef'"),
    )
    # steward
    write(root, f"{STEWARD_V6}/epics.md", STEWARD_EPICS)
    write(root, f"{STEWARD_V6}/sprint-status-ledger.yaml", STEWARD_LEDGER)
    write(root, f"{STEWARD_V6}/deferred-work-ledger.md", "# pyforge-steward - deferred-work ledger\n")
    # eight steward story specs read `context: pyforge-steward`, a word where tickets.py reads a list of paths
    write(
        root,
        f"{STEWARD_V6}/specs/spec-2-1-the-store-exists.md",
        spec("2.1: The store exists", "done", context="pyforge-steward"),
    )
    write(root, f"{STEWARD_V6}/specs/spec-2-2-the-retired-host.md", spec("2.2: The retired host", "superseded"))
    write(
        root,
        f"{STEWARD_V6}/specs/spec-2-3-the-login-is-real.md",
        spec(
            "2.3: The login is real",
            "done",
            review_loop_iteration="0",
            followup_review_recommended="false",
            baseline_revision="'74a53731f475c180d684bcbdc9fd3ccd50ecf530'",
            context=LOGIN_CONTEXT,
            warnings=LOGIN_WARNINGS,
            deferred="[]",
            declared_low_risk="false",
        ),
    )
    # a `fix` whose story spec reads in-progress where the ledger reads done, with a baseline that is no commit, a
    # store path in the keys kept as written, and a `location:` line in its body
    write(root, f"{STEWARD_V6}/specs/spec-2-4-the-store-is-checked.md", CHECKED)
    # ten steward story specs record their baseline as `baseline_commit` and hold no `baseline_revision`
    write(
        root,
        f"{STEWARD_V6}/specs/spec-2-6-the-store-is-signed.md",
        spec("2.6: The store is signed", "done", baseline_commit="784ca512df6a9fba6b7b0fd1843003d53b23b33e"),
    )
    return root


def run(script: Path, *args: str) -> subprocess.CompletedProcess[str]:
    # ``-B``: the script loads upstream's ``frontmatter.py`` from the tree it converts, and a pyc written there carries
    # that file's absolute path, so two runs on copies of one input would differ in ``__pycache__`` alone.
    return subprocess.run([sys.executable, "-B", str(script), *args], capture_output=True, text=True, check=False)


def convert(root: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return run(CONVERT, "--root", str(root), *args)


def verify(root: Path, before: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return run(VERIFY, "--root", str(root), "--before", str(before), *args)


def tickets(root: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(root / "_bmad/method/scripts/tickets.py"), "--project-root", str(root), *args],
        capture_output=True,
        text=True,
        check=False,
    )


def findings(proc: subprocess.CompletedProcess[str]) -> list[str]:
    """The verifier's own finding lines; a traceback is never taken for one."""
    return [line for line in proc.stderr.splitlines() if line.startswith("FINDING ")]


@pytest.fixture
def converted(tmp_path: Path) -> tuple[Path, Path]:
    """A converted fixture and a copy of the tree before the conversion."""
    root = build_fixture(tmp_path / "repo")
    before = tmp_path / "before"
    shutil.copytree(root, before)
    proc = convert(root)
    assert proc.returncode == 0, proc.stderr
    return root, before


def entries(root: Path, initiative: str) -> list[dict]:
    out = []
    for toml in sorted((root / initiative / "tickets").glob("epic-*/tickets/tickets.toml")):
        out += tomllib.loads(toml.read_text(encoding="utf-8")).get("entry", [])
    return out


def entry(root: Path, initiative: str, v6_key: str) -> dict:
    hits = [e for e in entries(root, initiative) if e.get("v6_key") == v6_key]
    assert len(hits) == 1, (v6_key, hits)
    return hits[0]


def frontmatter_of(path: Path) -> dict:
    sys.path.insert(0, str(UPSTREAM))
    try:
        import frontmatter  # noqa: PLC0415  upstream's reader, the one v7 parses a plan with

        meta, _ = frontmatter.split(path.read_text(encoding="utf-8"))
        return frontmatter.load(meta, typed=True)
    finally:
        sys.path.remove(str(UPSTREAM))


def status_rows(root: Path, initiative: str) -> dict[tuple[str, object], dict]:
    proc = tickets(root, "status", str(root / initiative))
    assert proc.returncode == 0, proc.stdout + proc.stderr
    return {(t["epic"], t["id"]): t for t in json.loads(proc.stdout)["tickets"]}


def row_for(root: Path, initiative: str, v6_key: str) -> dict:
    for toml in sorted((root / initiative / "tickets").glob("epic-*/tickets/tickets.toml")):
        for e in tomllib.loads(toml.read_text(encoding="utf-8")).get("entry", []):
            if e.get("v6_key") == v6_key:
                return status_rows(root, initiative)[(toml.parent.parent.name, e["id"])]
    raise AssertionError(v6_key)


# ------------------------------------------------------------------------------------------------- the converter


def test_program_status_exits_zero_with_no_problem_and_the_guild_holds_no_epic(converted):
    root, _ = converted
    proc = tickets(root, "status", str(root / PROGRAM))
    assert proc.returncode == 0, proc.stdout + proc.stderr
    out = json.loads(proc.stdout)
    assert "problems" not in out, out.get("problems")
    text = json.dumps(out)
    assert "initiative-pyforge-guild" in text
    guild = tickets(root, "status", str(root / f"{PROGRAM}/tickets/initiative-pyforge-guild"))
    assert guild.returncode == 0, guild.stdout + guild.stderr
    assert json.loads(guild.stdout)["tickets"] == []
    for initiative in (ATLAS, STEWARD):
        one = tickets(root, "status", str(root / initiative))
        assert one.returncode == 0, one.stdout + one.stderr
        assert "problems" not in json.loads(one.stdout)


def test_the_v6_planning_folders_are_gone_and_the_tracking_sources_are_archived_unchanged(converted):
    root, before = converted
    assert not (root / ATLAS_V6).exists()
    assert not (root / STEWARD_V6).exists()
    assert filecmp.cmp(root / ATLAS / "archive-v6/epics.md", before / ATLAS_V6 / "epics.md", shallow=False)
    assert filecmp.cmp(
        root / ATLAS / "archive-v6/sprint-status-ledger.yaml",
        before / ATLAS_V6 / "sprint-status-ledger.yaml",
        shallow=False,
    )
    # what the guide leaves in place stays
    assert (root / "_bmad-output/projects/pyforge-atlas/README.md").is_file()
    assert (root / "_bmad-output/projects/pyforge-atlas/.bmad-config.toml").is_file()
    # the Spec folder moves whole and unchanged; Story 164.4 folds it
    assert filecmp.cmp(
        root / ATLAS / "spec-pyforge-atlas/SPEC.md",
        before / ATLAS_V6 / "specs/spec-pyforge-atlas/SPEC.md",
        shallow=False,
    )
    assert (root / ATLAS / "spec-pyforge-atlas/.memlog.md").is_file()


def test_every_entry_carries_its_ledger_key_and_a_blocked_story_stays_blocked(converted):
    root, _ = converted
    keys = sorted(e["v6_key"] for e in entries(root, ATLAS))
    assert keys == [
        "1-1-the-channel-is-read",
        "1-2-the-read-is-cached",
        "1-3-the-cache-waits-on-steward",
        "2-1-stamp-advisory-data",
        "2-2-the-page-is-never-specced",
    ]
    assert row_for(root, ATLAS, "1-3-the-cache-waits-on-steward")["status"] == "blocked"
    assert row_for(root, ATLAS, "1-1-the-channel-is-read")["status"] == "done"
    assert row_for(root, ATLAS, "1-2-the-read-is-cached")["status"] == ""


def test_a_superseded_story_spec_with_no_successor_converts_to_dropped(converted):
    root, _ = converted
    row = row_for(root, STEWARD, "2-2-the-retired-host")
    assert row["status"] == "dropped"
    notes = " ".join(entry(root, STEWARD, "2-2-the-retired-host").get("notes", []))
    assert "spec-2-2-the-retired-host.md" in notes
    assert "blocked" in notes  # the status its ledger row held


def test_a_superseded_story_spec_with_a_done_successor_is_one_done_ticket_whose_plan_is_the_successor(converted):
    root, _ = converted
    row = row_for(root, ATLAS, "2-1-stamp-advisory-data")
    assert row["status"] == "done"
    plan = root / ATLAS / "tickets" / row["epic"] / "tickets" / row_plan(root, ATLAS, row)
    assert "Stamp advisory data, again" in plan.read_text(encoding="utf-8")
    notes = " ".join(entry(root, ATLAS, "2-1-stamp-advisory-data").get("notes", []))
    assert "spec-2-1-stamp-advisory-data.md" in notes
    assert (root / ATLAS / "archive-v6/specs/spec-2-1-stamp-advisory-data.md").is_file()


def row_plan(root: Path, initiative: str, row: dict) -> str:
    folder = root / initiative / "tickets" / row["epic"] / "tickets"
    hits = [p.name for p in folder.glob("*-plan.md") if frontmatter_of(p).get("ticket") == row["id"]]
    assert len(hits) == 1, hits
    return hits[0]


def test_a_planted_superseded_by_that_names_no_story_spec_is_refused(tmp_path):
    root = build_fixture(tmp_path / "repo")
    path = root / ATLAS_V6 / "specs/spec-2-1-stamp-advisory-data.md"
    path.write_text(
        path.read_text(encoding="utf-8").replace("advisory-data-2.md", "advisory-data-9.md"), encoding="utf-8"
    )
    proc = convert(root)
    assert proc.returncode == 1
    assert "atlas 2.1" in proc.stderr and "spec-2-1-stamp-advisory-data-9.md" in proc.stderr
    assert (root / ATLAS_V6 / "epics.md").is_file()  # nothing moved


def test_a_dependency_on_another_stations_story_is_one_needs_note(converted):
    root, _ = converted
    notes = entry(root, ATLAS, "1-3-the-cache-waits-on-steward").get("notes", [])
    assert [n for n in notes if n.startswith("needs: ")] == ["needs: steward:2.1"]
    assert entry(root, ATLAS, "1-3-the-cache-waits-on-steward")["after"] == ["1.1"]


def test_a_dependency_that_would_close_a_cycle_is_kept_as_a_note(tmp_path):
    root = build_fixture(tmp_path / "repo")
    plant(
        root,
        f"{ATLAS_V6}/epics.md",
        "**Type:** feature • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-atlas CAP-1; FR-1",
        "**Type:** feature • **Effort:** S • **Deps:** S-1.3 • **FR/AD:** spec-pyforge-atlas CAP-1; FR-1",
    )
    assert convert(root).returncode == 0
    assert entry(root, ATLAS, "1-1-the-channel-is-read")["after"] == ["1.3"]
    closing = entry(root, ATLAS, "1-3-the-cache-waits-on-steward")
    assert closing["after"] == []
    assert "v6 Deps names 1.1; as `after` it would close a cycle" in closing["notes"]
    assert tickets(root, "status", str(root / ATLAS)).returncode == 0


def test_an_unstarted_story_spec_becomes_a_story_file_with_its_surface_difficulty_and_flag(converted):
    root, _ = converted
    row = row_for(root, ATLAS, "1-2-the-read-is-cached")
    assert row["file"], row
    fm = frontmatter_of(root / ATLAS / "tickets" / row["epic"] / "tickets" / row["file"])
    assert fm["type"] == "story"
    assert fm["surface"] == ["src/shared/packages/pyforge-atlas/src/pyforge/atlas/cache.py"]
    assert fm["difficulty"] == "medium"
    assert fm["flag"]["key"] == "pyforge.atlas.cache"
    assert "status" not in fm


def test_a_started_story_keeps_its_surface_and_difficulty_in_its_plan(converted):
    root, _ = converted
    row = row_for(root, ATLAS, "1-1-the-channel-is-read")
    fm = frontmatter_of(root / ATLAS / "tickets" / row["epic"] / "tickets" / row_plan(root, ATLAS, row))
    assert fm["surface"] == ["src/shared/packages/pyforge-atlas/src/pyforge/atlas/read.py"]
    assert fm["difficulty"] == "low"
    assert fm["status"] == "done"
    assert fm["type"] == "feature"
    assert fm["baseline_revision"] == "0123456789abcdef0123456789abcdef01234567"


def test_a_multi_line_quoted_list_item_costs_the_plan_no_frontmatter_key(converted):
    root, before = converted
    old = frontmatter_of(before / STEWARD_V6 / "specs/spec-2-3-the-login-is-real.md")
    row = row_for(root, STEWARD, "2-3-the-login-is-real")
    new = frontmatter_of(root / STEWARD / "tickets" / row["epic"] / "tickets" / row_plan(root, STEWARD, row))
    assert (new["type"], new["status"], new["ticket"]) == ("feature", "done", row["id"])
    kept = {k: v for k, v in old.items() if k not in ("type", "status", "context")}
    assert {k: new.get(k) for k in kept} == kept
    assert len(new["warnings"]) == 1 and new["warnings"][0].endswith(
        "'returns 200 ... in the deployed profile' criterion is unverified."
    )
    # a path into the moved planning folder is rewritten; the rest of the list reads as before
    assert new["context"] == [
        "src/shared/packages/pyforge-steward/src/pyforge/steward/login.py",
        f"{STEWARD}/archive-v6/epics.md",
    ]


def test_a_context_that_is_no_list_of_paths_is_kept_as_v6_context_and_trace_reads_the_initiative(converted):
    root, _ = converted
    row = row_for(root, STEWARD, "2-1-the-store-exists")
    plan = frontmatter_of(root / STEWARD / "tickets" / row["epic"] / "tickets" / row_plan(root, STEWARD, row))
    assert plan.get("v6_context") == "pyforge-steward"
    assert "context" not in plan
    row = row_for(root, ATLAS, "1-2-the-read-is-cached")
    story = frontmatter_of(root / ATLAS / "tickets" / row["epic"] / "tickets" / row["file"])
    assert story.get("v6_context") == "pyforge-atlas"
    assert "context" not in story
    for initiative in (STEWARD, ATLAS):
        proc = tickets(root, "trace", str(root / initiative))
        assert proc.returncode == 0, proc.stdout + proc.stderr
        assert "must be a list of strings" not in proc.stdout + proc.stderr


def test_a_frontmatter_key_the_rewrite_cannot_keep_is_refused_naming_the_file_and_the_key(tmp_path):
    root = build_fixture(tmp_path / "repo")
    # the untrustworthy baseline is removed (J18), and another key is an alias of it: no rewrite keeps that key
    write(
        root,
        f"{STEWARD_V6}/specs/spec-2-1-the-store-exists.md",
        spec("2.1: The store exists", "done", baseline_revision="&b 'see the PR'", baseline_note="*b"),
    )
    proc = convert(root)
    assert proc.returncode == 1, proc.stderr
    assert proc.stderr.startswith("refused: "), proc.stderr
    assert "spec-2-1-the-store-exists.md" in proc.stderr and "baseline_note" in proc.stderr
    assert (root / ATLAS_V6 / "epics.md").is_file() and (root / STEWARD_V6 / "epics.md").is_file()  # nothing moved
    assert not (root / ATLAS).exists()


def test_a_story_written_under_another_epics_heading_has_a_note_naming_its_v6_story(converted):
    root, _ = converted
    assert "v6 Story 2.5 sits under v6 Epic 3" in entry(root, STEWARD, "2-5-the-store-is-mirrored").get("notes", [])
    assert not any("sits under" in n for n in entry(root, STEWARD, "3-1-the-store-is-backed-up").get("notes", []))


def test_a_story_that_never_had_a_story_spec_is_an_entry_with_no_file(converted):
    root, _ = converted
    row = row_for(root, ATLAS, "2-2-the-page-is-never-specced")
    assert row["file"] is None
    assert row["state"] == "planned"


def test_every_deferral_location_line_reads_byte_for_byte_as_before(converted):
    root, before = converted
    old = (before / ATLAS_V6 / "deferred-work-ledger.md").read_bytes()
    assert (root / ATLAS / "deferred-work-ledger.md").read_bytes() == old
    row = row_for(root, ATLAS, "1-1-the-channel-is-read")
    plan = (root / ATLAS / "tickets" / row["epic"] / "tickets" / row_plan(root, ATLAS, row)).read_text(encoding="utf-8")
    assert "    location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/read.py:40\n" in plan


def test_paths_into_a_moved_folder_are_rewritten(converted):
    root, _ = converted
    projects = (root / "_bmad-output/PROJECTS.md").read_text(encoding="utf-8")
    assert f"`{ATLAS}/archive-v6/epics.md`" in projects
    spine = next((root / ATLAS).glob("architecture-pyforge-atlas-2026-07-17/*.md"))
    link = re.search(r"\]\(([^)]+)\)", spine.read_text(encoding="utf-8")).group(1)
    assert (spine.parent / link).resolve() == (root / ATLAS / "archive-v6/epics.md").resolve()
    config = (root / "_bmad/custom/config.toml").read_text(encoding="utf-8")
    assert "planning-artifacts" not in config


@pytest.mark.parametrize("shape", list(NOT_PATHS), ids=list(NOT_PATHS))
def test_text_that_is_not_a_path_is_left_as_it_reads(converted, shape):
    root, _ = converted
    assert NOT_PATHS[shape] in (root / ATLAS / "test-architecture.md").read_text(encoding="utf-8")


def test_the_paths_beside_it_are_still_rewritten(converted):
    root, _ = converted
    text = (root / ATLAS / "test-architecture.md").read_text(encoding="utf-8")
    assert [new for new in REWRITTEN.values() if new not in text] == []


def test_a_plan_with_no_baseline_is_listed_and_given_none(converted):
    root, _ = converted
    row = row_for(root, STEWARD, "2-1-the-store-exists")
    fm = frontmatter_of(root / STEWARD / "tickets" / row["epic"] / "tickets" / row_plan(root, STEWARD, row))
    assert "baseline_revision" not in fm
    record = (root / PROGRAM / "migration-v6-v7/migration-v6-v7.md").read_text(encoding="utf-8")
    assert "steward 2.1" in record


def checked_plan(root: Path) -> Path:
    row = row_for(root, STEWARD, "2-4-the-store-is-checked")
    return root / STEWARD / "tickets" / row["epic"] / "tickets" / row_plan(root, STEWARD, row)


def test_a_v6_fix_is_a_bugfix(converted):
    root, _ = converted
    assert frontmatter_of(checked_plan(root))["type"] == "bugfix"


def test_the_ledger_row_is_the_status_and_the_story_specs_other_status_is_listed(converted):
    root, _ = converted
    assert frontmatter_of(checked_plan(root))["status"] == "done"
    assert row_for(root, STEWARD, "2-4-the-store-is-checked")["status"] == "done"
    record = (root / PROGRAM / "migration-v6-v7/migration-v6-v7.md").read_text(encoding="utf-8")
    assert "2.4: story spec reads 'in-progress', ledger reads 'done'" in record


def test_a_baseline_that_is_no_commit_is_removed_and_listed(converted):
    root, _ = converted
    assert "baseline_revision" not in frontmatter_of(checked_plan(root))
    record = (root / PROGRAM / "migration-v6-v7/migration-v6-v7.md").read_text(encoding="utf-8")
    assert "steward 2.4" in record


def test_the_keys_kept_as_written_hold_their_store_paths_byte_for_byte(converted):
    root, _ = converted
    lines = checked_plan(root).read_text(encoding="utf-8").splitlines()
    assert [line for line in CHECKED_KEPT.splitlines() if line not in lines] == []


def test_a_location_line_in_a_plans_body_reads_as_written(converted):
    root, _ = converted
    assert CHECKED_LOCATION in checked_plan(root).read_text(encoding="utf-8").splitlines()


def test_a_baseline_recorded_as_baseline_commit_is_carried_as_the_plans_baseline(converted):
    root, _ = converted
    row = row_for(root, STEWARD, "2-6-the-store-is-signed")
    fm = frontmatter_of(root / STEWARD / "tickets" / row["epic"] / "tickets" / row_plan(root, STEWARD, row))
    assert fm["baseline_revision"] == "784ca512df6a9fba6b7b0fd1843003d53b23b33e"
    assert fm["baseline_commit"] == "784ca512df6a9fba6b7b0fd1843003d53b23b33e"
    record = (root / PROGRAM / "migration-v6-v7/migration-v6-v7.md").read_text(encoding="utf-8")
    assert "steward 2.6" not in record


def test_two_runs_on_one_input_differ_in_no_byte(tmp_path):
    one = build_fixture(tmp_path / "one")
    two = tmp_path / "two"
    shutil.copytree(one, two)
    assert convert(one).returncode == 0
    assert convert(two).returncode == 0
    files_one = sorted(p.relative_to(one).as_posix() for p in one.rglob("*") if p.is_file())
    files_two = sorted(p.relative_to(two).as_posix() for p in two.rglob("*") if p.is_file())
    assert files_one == files_two
    differ = [f for f in files_one if (one / f).read_bytes() != (two / f).read_bytes()]
    assert differ == []


def test_a_merge_of_main_after_the_conversion_is_carried_into_the_converted_tree(converted, tmp_path):
    root, before = converted
    # what a merge of main brings under the v6 paths: the freeze check's four allowed kinds of line
    ledger = (before / ATLAS_V6 / "deferred-work-ledger.md").read_text(encoding="utf-8")
    ledger = ledger.replace("  status: open\n\n### DW-atlas-1-1-2", "  status: resolved\n\n### DW-atlas-1-1-2")
    ledger += "\n### DW-atlas-1-1-3\n\n- summary: added on main\n  location: src/x.py:1\n  status: open\n"
    write(root, f"{ATLAS_V6}/deferred-work-ledger.md", ledger)
    memlog = (before / ATLAS_V6 / "specs/spec-pyforge-atlas/.memlog.md").read_text(encoding="utf-8")
    memlog += "- (event 2026-12-13) Surface reconcile: `src/x.py` joins the surface.\n- (event 2026-12-13) Story 1.1 landed.\n"
    write(root, f"{ATLAS_V6}/specs/spec-pyforge-atlas/.memlog.md", memlog)
    proc = convert(root)
    assert proc.returncode == 0, proc.stderr
    assert not (root / ATLAS_V6).exists()
    carried = (root / ATLAS / "deferred-work-ledger.md").read_text(encoding="utf-8")
    assert "### DW-atlas-1-1-3" in carried and "  location: src/x.py:1\n" in carried
    assert carried.count("status: resolved") == 1
    log = (root / ATLAS / "spec-pyforge-atlas/.memlog.md").read_text(encoding="utf-8")
    assert "Surface reconcile: `src/x.py`" in log and "Story 1.1 landed." in log
    assert verify(root, before).returncode == 0


def test_a_carry_refuses_a_file_it_cannot_place(converted):
    root, _ = converted
    write(root, f"{ATLAS_V6}/epics.md", "## Epic 9: new\n")
    proc = convert(root)
    assert proc.returncode == 1
    assert "epics.md" in proc.stderr


# ------------------------------------------------------------------------------------------------- the verifier


def test_the_verifier_exits_zero_on_the_converted_tree_and_lists_the_superseded(converted):
    root, before = converted
    proc = verify(root, before)
    assert proc.returncode == 0, proc.stderr
    out = json.loads(proc.stdout)
    atlas, steward = out["stations"]["atlas"], out["stations"]["steward"]
    assert steward["dropped_superseded"] == [{"key": "2-2-the-retired-host", "ledger": "blocked"}]
    assert atlas["successor_superseded"] == [
        {
            "key": "2-1-stamp-advisory-data",
            "superseded": "spec-2-1-stamp-advisory-data.md",
            "successor": "spec-2-1-stamp-advisory-data-2.md",
            "status": "done",
            "ledger": "done",
        }
    ]
    assert atlas["needs_notes"] == 1
    assert atlas["entries_without_story_spec"] == 1


def plant(root: Path, rel: str, old: str, new: str) -> None:
    path = root / rel
    text = path.read_text(encoding="utf-8")
    assert old in text, (rel, old)
    path.write_text(text.replace(old, new, 1), encoding="utf-8")


def epic_toml(root: Path, initiative: str, v6_key: str) -> str:
    for toml in sorted((root / initiative / "tickets").glob("epic-*/tickets/tickets.toml")):
        if f'"{v6_key}"' in toml.read_text(encoding="utf-8"):
            return toml.relative_to(root).as_posix()
    raise AssertionError(v6_key)


def test_the_verifier_names_station_and_key_on_a_planted_missing_entry(converted):
    root, before = converted
    rel = epic_toml(root, ATLAS, "1-2-the-read-is-cached")
    text = (root / rel).read_text(encoding="utf-8")
    blocks = text.split("[[entry]]")
    kept = [b for b in blocks if '"1-2-the-read-is-cached"' not in b]
    (root / rel).write_text("[[entry]]".join(kept), encoding="utf-8")
    proc = verify(root, before)
    assert proc.returncode == 1
    assert any("atlas" in f and "1-2-the-read-is-cached" in f for f in findings(proc)), proc.stderr


def test_the_verifier_names_station_and_key_on_a_planted_duplicate_key(converted):
    root, before = converted
    plant(
        root, epic_toml(root, ATLAS, "1-2-the-read-is-cached"), '"1-2-the-read-is-cached"', '"1-1-the-channel-is-read"'
    )
    proc = verify(root, before)
    assert proc.returncode == 1
    assert any("atlas" in f and "1-1-the-channel-is-read" in f for f in findings(proc)), proc.stderr


def test_the_verifier_names_station_and_key_on_a_planted_changed_status(converted):
    root, before = converted
    row = row_for(root, ATLAS, "1-3-the-cache-waits-on-steward")
    rel = (Path(ATLAS) / "tickets" / row["epic"] / "tickets" / row_plan(root, ATLAS, row)).as_posix()
    plant(root, rel, "status: blocked", "status: ready-for-dev")
    proc = verify(root, before)
    assert proc.returncode == 1
    assert any("atlas" in f and "1-3-the-cache-waits-on-steward" in f for f in findings(proc)), proc.stderr


def test_the_verifier_fails_a_successor_whose_status_differs_from_the_ledger(tmp_path):
    root = build_fixture(tmp_path / "repo")
    plant(
        root,
        f"{ATLAS_V6}/sprint-status-ledger.yaml",
        "2-1-stamp-advisory-data: done",
        "2-1-stamp-advisory-data: blocked",
    )
    before = tmp_path / "before"
    shutil.copytree(root, before)
    assert convert(root).returncode == 0
    proc = verify(root, before)
    assert proc.returncode == 1
    assert any("atlas" in f and "2-1-stamp-advisory-data" in f for f in findings(proc)), proc.stderr


def test_the_verifier_fails_a_planted_superseded_by_that_names_no_story_spec(converted):
    root, before = converted
    plant(before, f"{ATLAS_V6}/specs/spec-2-1-stamp-advisory-data.md", "advisory-data-2.md", "advisory-data-9.md")
    proc = verify(root, before)
    assert proc.returncode == 1
    assert any("2-1-stamp-advisory-data" in f and "superseded_by" in f for f in findings(proc)), proc.stderr


def test_the_verifier_fails_a_planted_rewritten_location(converted):
    root, before = converted
    plant(root, f"{ATLAS}/deferred-work-ledger.md", "atlas/cache.py:12", "atlas/cache.py:13")
    proc = verify(root, before)
    assert proc.returncode == 1
    assert any("location" in f for f in findings(proc)), proc.stderr


def test_the_verifier_fails_a_rewritten_location_in_a_plan(converted):
    root, before = converted
    row = row_for(root, ATLAS, "1-1-the-channel-is-read")
    rel = (Path(ATLAS) / "tickets" / row["epic"] / "tickets" / row_plan(root, ATLAS, row)).as_posix()
    plant(root, rel, "atlas/read.py:40", "atlas/read.py:41")
    proc = verify(root, before)
    assert proc.returncode == 1
    assert any("location" in f for f in findings(proc)), proc.stderr


def test_the_verifier_fails_a_line_left_behind_under_a_v6_path(converted):
    root, before = converted
    write(root, f"{ATLAS_V6}/deferred-work-ledger.md", "### DW-atlas-9-9-9\n\n- summary: left behind\n")
    proc = verify(root, before)
    assert proc.returncode == 1
    assert any("atlas" in f and ATLAS_V6 in f for f in findings(proc)), proc.stderr


def test_the_verifier_fails_a_story_file_that_lost_its_surface(converted):
    root, before = converted
    row = row_for(root, ATLAS, "1-2-the-read-is-cached")
    rel = (Path(ATLAS) / "tickets" / row["epic"] / "tickets" / row["file"]).as_posix()
    text = (root / rel).read_text(encoding="utf-8")
    (root / rel).write_text(re.sub(r"(?m)^surface:.*\n", "", text), encoding="utf-8")
    proc = verify(root, before)
    assert proc.returncode == 1
    assert any("1-2-the-read-is-cached" in f and "surface" in f for f in findings(proc)), proc.stderr


def test_the_verifier_fails_a_plan_that_lost_its_surface(converted):
    root, before = converted
    row = row_for(root, ATLAS, "1-1-the-channel-is-read")
    rel = (Path(ATLAS) / "tickets" / row["epic"] / "tickets" / row_plan(root, ATLAS, row)).as_posix()
    text = (root / rel).read_text(encoding="utf-8")
    (root / rel).write_text(re.sub(r"(?m)^surface:.*\n", "", text), encoding="utf-8")
    proc = verify(root, before)
    assert proc.returncode == 1
    assert any("1-1-the-channel-is-read" in f and "surface" in f for f in findings(proc)), proc.stderr


@pytest.mark.parametrize(
    ("old", "new", "key"),
    [
        ("review_loop_iteration: 0\n", "", "review_loop_iteration"),
        ("followup_review_recommended: false\n", "followup_review_recommended: true\n", "followup_review_recommended"),
        ("and in the Spec's memlog, and never", "and never", "warnings"),
    ],
    ids=["lost", "changed", "cut-prose"],
)
def test_the_verifier_names_station_key_and_file_on_a_story_spec_key_its_plan_lost(converted, old, new, key):
    root, before = converted
    row = row_for(root, STEWARD, "2-3-the-login-is-real")
    plan = (Path(STEWARD) / "tickets" / row["epic"] / "tickets" / row_plan(root, STEWARD, row)).as_posix()
    plant(root, plan, old, new)
    proc = verify(root, before)
    assert proc.returncode == 1
    hits = [f for f in findings(proc) if f.startswith("FINDING steward 2-3-the-login-is-real:")]
    assert any(f"`{key}`" in f and "spec-2-3-the-login-is-real.md" in f for f in hits), proc.stderr


def test_the_verifier_fails_a_context_word_not_kept_as_v6_context(converted):
    root, before = converted
    row = row_for(root, STEWARD, "2-1-the-store-exists")
    plan = (Path(STEWARD) / "tickets" / row["epic"] / "tickets" / row_plan(root, STEWARD, row)).as_posix()
    plant(root, plan, "v6_context: pyforge-steward\n", "")
    proc = verify(root, before)
    assert proc.returncode == 1
    hits = [f for f in findings(proc) if f.startswith("FINDING steward 2-1-the-store-exists:")]
    assert any("`context`" in f and "v6_context" in f and "spec-2-1-the-store-exists.md" in f for f in hits), (
        proc.stderr
    )


def test_the_verifier_fails_a_plan_that_did_not_carry_its_baseline_commit(converted):
    root, before = converted
    row = row_for(root, STEWARD, "2-6-the-store-is-signed")
    rel = (Path(STEWARD) / "tickets" / row["epic"] / "tickets" / row_plan(root, STEWARD, row)).as_posix()
    text = (root / rel).read_text(encoding="utf-8")
    (root / rel).write_text(re.sub(r"(?m)^baseline_revision:.*\n", "", text), encoding="utf-8")
    proc = verify(root, before)
    assert proc.returncode == 1
    hits = [f for f in findings(proc) if f.startswith("FINDING steward 2-6-the-store-is-signed:")]
    assert any("`baseline_revision`" in f and "784ca512df6a9fba6b7b0fd1843003d53b23b33e" in f for f in hits), (
        proc.stderr
    )


def test_the_verifier_fails_a_lost_needs_note(converted):
    root, before = converted
    plant(root, epic_toml(root, ATLAS, "1-3-the-cache-waits-on-steward"), '"needs: steward:2.1"', '"steward 2.1"')
    proc = verify(root, before)
    assert proc.returncode == 1
    assert any("needs" in f for f in findings(proc)), proc.stderr


def test_the_verifier_fails_a_v6_file_with_no_home(converted):
    root, before = converted
    os.remove(root / ATLAS / "test-architecture.md")
    proc = verify(root, before)
    assert proc.returncode == 1
    assert any("test-architecture.md" in f for f in findings(proc)), proc.stderr


def home_of(root: Path, station: str, v6_rel: str) -> Path:
    """The converted home of a v6 file, from the conversion's record."""
    record = root / PROGRAM / "migration-v6-v7" / f"homes-pyforge-{station}.tsv"
    for line in record.read_text(encoding="utf-8").splitlines():
        if line and not line.startswith("#") and line.split("\t")[0] == v6_rel:
            return root / PROGRAM / "tickets" / f"initiative-pyforge-{station}" / line.split("\t")[1]
    raise AssertionError(v6_rel)


@pytest.mark.parametrize(
    ("v6_rel", "change", "what"),
    [
        ("specs/spec-pyforge-atlas/SPEC.md", lambda t: t.replace("# atlas", "# atlaS", 1), "byte for byte"),
        ("prds/prd-pyforge-atlas-2026-07-17/prd.md", lambda t: t[: len(t) // 2], "its home"),
        (
            "specs/spec-pyforge-atlas/.memlog.md",
            lambda t: t.replace("- (event 2026-08-01) Spec seeded.\n", ""),
            "memlog",
        ),
        ("specs/spec-1-1-the-channel-is-read.md", lambda t: t[: t.index("## Criteria from v6 epics.md")], "criteria"),
    ],
    ids=["spec-byte-flip", "prd-cut-in-half", "memlog-cut-by-a-line", "plan-criteria-removed"],
)
def test_the_verifier_fails_a_home_whose_content_is_not_its_v6_files(converted, v6_rel, change, what):
    root, before = converted
    home = home_of(root, "atlas", v6_rel)
    home.write_text(change(home.read_text(encoding="utf-8")), encoding="utf-8")
    proc = verify(root, before)
    assert proc.returncode == 1
    assert any(f.startswith(f"FINDING atlas {v6_rel}:") and what in f for f in findings(proc)), proc.stderr


def test_the_verifier_fails_an_own_station_after_edge_dropped(converted):
    root, before = converted
    plant(root, epic_toml(root, ATLAS, "1-2-the-read-is-cached"), 'after = ["1.1"]', "after = []")
    proc = verify(root, before)
    assert proc.returncode == 1
    assert any(f.startswith("FINDING atlas 1-2-the-read-is-cached:") and "after" in f for f in findings(proc)), (
        proc.stderr
    )


def test_the_verifier_fails_a_path_longer_than_the_bound(converted):
    root, before = converted
    bound = tomllib.loads(JUDGMENTS.read_text(encoding="utf-8"))["max_path"]
    rel = f"{ATLAS}/" + "x" * (bound - len(ATLAS)) + ".md"
    write(root, rel, "too long\n")
    proc = verify(root, before)
    assert proc.returncode == 1
    assert any("longer" in f for f in findings(proc)), proc.stderr


# ------------------------------------------------------------------------------------------------- the companion


def test_every_judgment_of_the_script_is_listed_once_with_the_line_that_fixes_it():
    data = tomllib.loads(JUDGMENTS.read_text(encoding="utf-8"))
    script_lines = CONVERT.read_text(encoding="utf-8").splitlines()
    tags = {}
    for number, line in enumerate(script_lines, start=1):
        for tag in re.findall(r"JUDGMENT (J\d+)\b", line):
            assert tag not in tags, f"{tag} tagged twice"
            tags[tag] = number
    listed = {j["id"]: j for j in data["judgment"]}
    assert sorted(listed) == sorted(tags)
    for tag, number in tags.items():
        assert listed[tag]["line"] == number, (tag, listed[tag]["line"], number)
        assert listed[tag]["text"].strip()
        assert isinstance(listed[tag]["operator"], bool)
    bound = data["max_path"]
    assert isinstance(bound, int) and bound < 260
    assert f"\nMAX_PATH = {bound}\n" in CONVERT.read_text(encoding="utf-8")
    assert {row["path"] for row in data["left_in_place"]} >= {
        "_bmad-output/PROJECTS.md",
        "_bmad-output/projects/*/README.md",
        "_bmad-output/projects/*/.bmad-config.toml",
        "_bmad-output/brainstorming/",
        "_bmad-output/policy-defaults.toml",
        "_bmad-output/harness-profiles/",
    }
    assert all(row["owner"].strip() for row in data["left_in_place"])
