"""steward Story 164.4 (spec-pyforge-steward CAP-195): each station's Specs fold into its initiative, every id is
written with its Spec's prefix, the citations are restored, and one map joins the ids.

Every tree here is a fixture under ``tmp_path`` in the v7 form the conversion (Story 164.3) writes: two initiatives,
steward's with two Specs that share ``CAP-1`` (and the ``pap:`` and ``daf:`` forms) and warden's with one, an epic of
each, plans that cite the Specs every way the estate does. The cases copy upstream's scripts (``_bmad/method/scripts``
and ``.agents/skills/bmad``) and run this repository's ``scripts/bmad_v7_fold.py`` and ``bmad_v7_fold_check.py``.
"""

from __future__ import annotations

import datetime
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path

import pytest
import yaml

from pyforge.steward.cutover_ledger_check import check as cutover_check

# The cases copy upstream's scripts and run this repository's scripts: they read outside the package.
pytestmark = pytest.mark.live_tree

REPO = Path(__file__).resolve().parents[6]
FOLD = REPO / "scripts" / "bmad_v7_fold.py"
CHECK = REPO / "scripts" / "bmad_v7_fold_check.py"
JUDGMENTS = REPO / "docs" / "governance" / "bmad-v7-conversion-judgments.toml"
# The linter Doctor's package carries (doctor Story 87.1): BMAD v7.3.0 ships none under ``_bmad/method/scripts``.
SPEC_LINT = REPO / "src/shared/packages/pyforge-doctor/src/pyforge/doctor/bmad_spec_lint/spec_lint.py"
MAP = REPO / "docs" / "foundry" / "capability-id-map.yaml"

PROGRAM = "_bmad-output/program-pyforge"
STEWARD = f"{PROGRAM}/tickets/initiative-pyforge-steward"
WARDEN = f"{PROGRAM}/tickets/initiative-pyforge-warden"


def _load(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


F = _load(FOLD, "bmad_v7_fold_under_test")


def write(root: Path, rel: str, text: str) -> None:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def ticket(title: str, body: str) -> str:
    return (
        f'---\ntype: initiative\ntitle: "{title}"\nparent: program-pyforge\nsources: []\ncompanions: []\nafter: []\n'
        f"status: in-progress\nrisk: low\n---\n\n# {title}\n\n## Description\n\nA fixture.\n\n## Requirements\n\n{body}\n"
        "## References\n\n- none\n"
    )


def epic(title: str, parent: str, covers: str, reqs: str, done: str) -> str:
    return (
        f'---\ntype: epic\ntitle: "{title}"\nparent: {parent}\ncovers: [{covers}]\nsources: []\ncompanions: []\n'
        f"after: []\nstatus: in-progress\nrisk: low\n---\n\n# {title}\n\n## Description\n\nA fixture epic.\n\n"
        f"## Requirements\n\n{reqs}\n## Done when\n\n- Every story of this epic is done and requirements {done} hold.\n"
    )


def entries(covers: str) -> str:
    return (
        '[[entry]]\nid = 1\ntype = "story"\ntitle = "the one story"\ndescription = "a story"\nverify = "it holds"\n'
        f'covers = [{covers}]\nafter = []\nhitl = false\nrisk = "low"\nv6_key = "1-1-the-one-story"\n'
    )


def plan(body: str) -> str:
    return f"---\ntype: chore\nticket: 1\nstatus: done\n---\n\n# the one story\n\n{body}\n"


STEWARD_SPEC = """---
id: spec-pyforge-steward
spec: pyforge-steward
status: ready
owner-dream: docs/dreams/pyforge-steward.md
covers-dreams: [docs/dreams/pyforge-steward.md]
surface: [src/steward/**]
surface-drift-exclude: [src/steward/gen.py]
companions: [contract.md]
---

# steward

## Why

Cites spec-pyforge-unifying-strategy CAP-1 in prose the fold does not carry.

## Capabilities

- **CAP-1 — keys rotate.** (shipped 2026-09-01)
  - **intent:** An operator rotates keys with one verb.
  - **success:** `steward keys rotate` exits 0.
  - **verified:** live in `tests/test_keys.py:10-20`; the
    rotation clock not exercised.
- **CAP-2 — the store exists** ← spec-old-store CAP-7 (shipped 2026-09-02)
  - **intent:** The store holds one row per key.
  - **success:** a row is read back. See spec-pyforge-warden CAP-1 and CAP-2.
  - **constraints:** never two rows.

## Constraints

- **CAP-9 — a line of the capability shape under Constraints.**
"""

UNIFY_SPEC = """---
id: spec-pyforge-unifying-strategy
spec: pyforge-unifying-strategy
status: ready
owner-dream: docs/dreams/pyforge-unifying-strategy.md
covers-dreams: [docs/dreams/pyforge-unifying-strategy.md]
surface: [src/platform/**]
fold-exemption: governance   # a gate over every station's stories
companions: [contract.md]
---

# unifying strategy

## Capabilities

- **CAP-1 — the shared chrome.**
  - **intent:** One app supplies the chrome.
  - **success:** two portals render one chrome; spec-pyforge-steward CAP-2 keeps its rows.
  - **verified:** chrome scan live in `src/platform/tests/test_chrome.py:1-9`.

## Host platform (python-agent-platform)

- **pap:CAP-1 — The host renders from the accelerator shape.**
  - **intent:** The host renders from one shape.
  - **success:** a test renders it.

## Absorbed

### `daf:CAP-1` — the accelerator contract

*Intent.* A named shape every Django surface renders to.

*Success.* A test holds the shape.
"""

WARDEN_SPEC = """---
id: spec-pyforge-warden
spec: pyforge-warden
status: ready
owner-dream: docs/dreams/pyforge-warden.md
covers-dreams: [docs/dreams/pyforge-warden.md]
surface: [src/warden/**]
companions: [contract.md]
---

# warden

## Capabilities

- **CAP-1 — the gate reads a manifest.** (shipped 2026-08-01)
  - **intent:** The gate reads a pixi manifest.
  - **success:** `warden scan` exits 0 on a clean manifest; an inline `<!--` in it is text, not a comment.
- **CAP-2 — the gate is offline** ← spec-warden-offline CAP-7 (shipped 2026-08-02)
  - **intent:** The gate needs no network.
  - **success:** a scan with no network exits 0.
"""

WARDEN_EPICS = """# pyforge-warden - Epic Breakdown

## Epic 1: The warden converted history

### Story 1.1: the one story

**Type:** chore • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-steward CAP-1; spec-pyforge-warden CAP-1
**Status:** done
"""

LEDGER_ROWS = [
    "pyforge-steward:CAP-1",
    "pyforge-steward:CAP-2",
    "pyforge-unifying-strategy:CAP-1",
    "pap:CAP-1",
    "daf:CAP-1",
    "pyforge-warden:CAP-1",
    "pyforge-warden:CAP-2",
]


def build(root: Path) -> Path:
    for rel in ("_bmad/method/scripts", ".agents/skills/bmad"):
        shutil.copytree(REPO / rel, root / rel, ignore=shutil.ignore_patterns("__pycache__"))
    for rel in ("scripts/bmad_v7_fold.py", "scripts/bmad_v7_fold_check.py", "scripts/bmad_v7_fold_guild.py"):
        write(root, rel, (REPO / rel).read_text(encoding="utf-8"))
    head = MAP.read_text(encoding="utf-8").split("\ncapabilities:", 1)[0]
    write(root, "docs/foundry/capability-id-map.yaml", head + "\ncapabilities: []\n")
    rows = [{"id": r, "spec": "x", "station": "x", "heading": "x", "path": "x", "mode": "rebuild"} for r in LEDGER_ROWS]
    write(
        root,
        "docs/foundry/capability-ledger.yaml",
        yaml.safe_dump({"schema": "pyforge.capability-ledger/v1", "capabilities": rows}),
    )
    write(
        root,
        "docs/governance/spec-one-chain-per-station/SPEC.md",
        "---\nspec: one-chain-per-station\nstatus: ready\n---\n\n# chain\n\n## Capabilities\n\n"
        "- **CAP-3 — a chain per station.**\n  - **intent:** one.\n  - **success:** two.\n"
        "- **CAP-5 — a memlog per Spec.**\n  - **intent:** one.\n  - **success:** two.\n",
    )
    write(
        root,
        f"{PROGRAM}/program-pyforge.md",
        '---\ntype: program\ntitle: "fixture"\nsources: []\ncompanions: []\nafter: []\nstatus: in-progress\nrisk: low\n---\n\n# fixture\n',
    )
    write(
        root,
        f"{PROGRAM}/tickets/tickets.toml",
        '[[initiative]]\nid = 1\nslug = "initiative-pyforge-steward"\ntitle = "steward"\ndescription = "steward"\ncovers = []\n\n'
        '[[initiative]]\nid = 2\nslug = "initiative-pyforge-warden"\ntitle = "warden"\ndescription = "warden"\ncovers = []\n',
    )
    # steward: two PRD lines, two Specs that share CAP-1, one epic with the J13 placeholder of the station's CAP-1
    write(
        root,
        f"{STEWARD}/initiative-pyforge-steward.md",
        ticket("pyforge-steward", "- R1 (FR-1): Keys are scoped to a host ← CAP-1\n- R2 (FR-2): The store is local\n"),
    )
    write(root, f"{STEWARD}/spec-pyforge-steward/SPEC.md", STEWARD_SPEC)
    write(root, f"{STEWARD}/spec-pyforge-steward/contract.md", "# steward contract\n\nCAP-2 holds the store.\n")
    write(
        root,
        f"{STEWARD}/spec-pyforge-steward/.memlog.md",
        "# memlog\n\n- (event 2026-09-01) seeded; spec-pyforge-steward CAP-1.\n",
    )
    write(root, f"{STEWARD}/spec-pyforge-unifying-strategy/SPEC.md", UNIFY_SPEC)
    write(
        root,
        f"{STEWARD}/spec-pyforge-unifying-strategy/contract.md",
        "# unifying contract\n\nCAP-1 is the chrome; see `modes.md`, `../spec-pyforge-unifying-strategy/modes.md`"
        " and `../spec-pyforge-steward/contract.md`.\n",
    )
    write(root, f"{STEWARD}/spec-pyforge-unifying-strategy/modes.md", "# modes\n")
    write(root, f"{STEWARD}/spec-pyforge-unifying-strategy/.memlog.md", "# memlog\n\n- (event 2026-09-01) seeded.\n")
    write(
        root,
        f"{STEWARD}/tickets/tickets.toml",
        '[[epic]]\nid = 1\nslug = "epic-keys"\ntitle = "keys"\ndescription = "keys"\ncovers = ["R1", "CAP-1"]\n',
    )
    write(
        root,
        f"{STEWARD}/tickets/epic-keys/epic-keys.md",
        epic(
            "keys",
            "initiative-pyforge-steward",
            "R1, CAP-1",
            "- R1 (parent R1): Keys are scoped to a host ← CAP-1\n"
            "- R2 (parent R3): the Spec capability the fold lists as R3 in initiative-pyforge-steward.md\n",
            "R1, R2",
        ),
    )
    write(root, f"{STEWARD}/tickets/epic-keys/tickets/tickets.toml", entries('"R1", "R2"'))
    write(
        root,
        f"{STEWARD}/tickets/epic-keys/tickets/story-the-one-story-plan.md",
        plan(
            f"Reads `{STEWARD}/spec-pyforge-unifying-strategy/modes.md`.\n"
            "Realizes spec-pyforge-steward CAP-1 and CAP-2; reads spec-pyforge-unifying-strategy CAP-1 and CAP-2;\n"
            "the pap:CAP-1 host and `daf:CAP-1`; spec-pyforge-warden's CAP-2; bare CAP-1; spec-one-chain-per-station CAP-5 and CAP-3."
        ),
    )
    # warden: one Spec, an epic that realizes steward's CAP-1, plans with bare and provenance ids
    write(
        root,
        f"{WARDEN}/initiative-pyforge-warden.md",
        ticket("pyforge-warden", "- R1 (FR-1): The gate is offline ← CAP-2\n"),
    )
    write(root, f"{WARDEN}/spec-pyforge-warden/SPEC.md", WARDEN_SPEC)
    write(
        root,
        f"{WARDEN}/spec-pyforge-warden/contract.md",
        "# warden contract\n\nCAP-1 reads the manifest.\nCAP-8 is no capability of warden's.\n",
    )
    write(root, f"{WARDEN}/spec-pyforge-warden/.memlog.md", "# memlog\n\n- (event 2026-08-01) seeded.\n")
    write(root, f"{WARDEN}/archive-v6/epics.md", WARDEN_EPICS)
    write(
        root,
        f"{WARDEN}/tickets/tickets.toml",
        '[[epic]]\nid = 1\nslug = "epic-history"\ntitle = "history"\ndescription = "history"\ncovers = ["CAP-1"]\n',
    )
    write(
        root,
        f"{WARDEN}/tickets/epic-history/epic-history.md",
        epic(
            "history",
            "initiative-pyforge-warden",
            "CAP-1",
            "- R1 (parent R2): the Spec capability the fold lists as R2 in initiative-pyforge-warden.md\n",
            "R1",
        ),
    )
    write(root, f"{WARDEN}/tickets/epic-history/tickets/tickets.toml", entries('"R1"'))
    write(
        root,
        f"{WARDEN}/tickets/epic-history/tickets/story-the-one-story-plan.md",
        plan(
            "From spec-warden-offline: bare CAP-7 is the offline gate; bare CAP-1 reads the manifest; CAP-99 is unknown.\n"
            "The range CAP-1-CAP-2 is glued and stays as written."
        ),
    )
    write(
        root,
        f"{PROGRAM}/migration-v6-v7/homes-pyforge-steward.tsv",
        "# v6 path\tits home\n"
        "specs/spec-pyforge-steward/SPEC.md\tspec-pyforge-steward/SPEC.md\n"
        "specs/spec-pyforge-steward/.memlog.md\tspec-pyforge-steward/.memlog.md\n"
        "specs/spec-pyforge-steward/contract.md\tspec-pyforge-steward/contract.md\n"
        "epics.md\tarchive-v6/epics.md\n",
    )
    return root


def run(script: Path, root: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(root / "scripts" / script.name), "--root", str(root), *args],
        capture_output=True,
        text=True,
        check=False,
    )


def findings(proc: subprocess.CompletedProcess[str]) -> list[str]:
    return [line for line in proc.stderr.splitlines() if line.startswith("FINDING ")]


@pytest.fixture(scope="module")
def folded_template(tmp_path_factory: pytest.TempPathFactory) -> tuple[Path, Path, subprocess.CompletedProcess[str]]:
    base = tmp_path_factory.mktemp("fold")
    before = build(base / "before")
    root = base / "root"
    shutil.copytree(before, root)
    proc = run(FOLD, root)
    return before, root, proc


@pytest.fixture
def folded(folded_template, tmp_path: Path) -> tuple[Path, Path]:
    before, root, proc = folded_template
    assert proc.returncode == 0, proc.stderr
    copy = tmp_path / "root"
    shutil.copytree(root, copy)
    return before, copy


def text(root: Path, rel: str) -> str:
    return (root / rel).read_text(encoding="utf-8")


def trace(root: Path, initiative: str) -> dict:
    proc = subprocess.run(
        [
            sys.executable,
            str(root / "_bmad/method/scripts/tickets.py"),
            "--project-root",
            str(root),
            "trace",
            str(root / PROGRAM / "tickets" / initiative),
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    return json.loads(proc.stdout)


def check(before: Path, root: Path) -> subprocess.CompletedProcess[str]:
    return run(CHECK, root, "--before", str(before))


# --------------------------------------------------------------------------------------------- the fold and the map


def test_the_fold_reports_no_refusal_and_counts_each_specs_requirement_lines(folded_template) -> None:
    _before, _root, proc = folded_template
    assert proc.returncode == 0, proc.stderr
    report = json.loads(proc.stdout)
    assert report["stations"]["steward"]["specs"] == ["spec-pyforge-steward", "spec-pyforge-unifying-strategy"]
    assert report["stations"]["steward"]["requirements_after"] == [4, 7]  # 2 PRD lines + 2, then + 3
    assert report["stations"]["warden"]["requirements_after"] == [3]


def test_the_map_has_one_row_per_capability_each_naming_its_ledger_row(folded) -> None:
    _before, root = folded
    rows = yaml.safe_load(text(root, "docs/foundry/capability-id-map.yaml"))["capabilities"]
    assert [(r["id"], r["ledger"]) for r in rows] == [
        ("STEWRD-CAP-1", "pyforge-steward:CAP-1"),
        ("STEWRD-CAP-2", "pyforge-steward:CAP-2"),
        ("UNIFY-CAP-1", "pyforge-unifying-strategy:CAP-1"),
        ("PLTFRM-CAP-1", "pap:CAP-1"),
        ("ACCEL-CAP-1", "daf:CAP-1"),
        ("WARDEN-CAP-1", "pyforge-warden:CAP-1"),
        ("WARDEN-CAP-2", "pyforge-warden:CAP-2"),
    ]
    by_id = {r["id"]: r for r in rows}
    assert by_id["STEWRD-CAP-2"]["handle"] == "the store exists"
    assert by_id["STEWRD-CAP-2"]["marker"] == "(shipped 2026-09-02)"
    assert "spec-old-store CAP-7" in by_id["STEWRD-CAP-2"]["cited_as"]
    assert "pap:CAP-1" in by_id["PLTFRM-CAP-1"]["cited_as"]


@pytest.mark.parametrize(
    ("line", "marker", "provenance"),
    [
        (
            "- **CAP-3 — pages.** (shipped 2026-10-15; extends CAP-2) and then (shipped 2026-11-22, Story 130.1: a note)",
            "(shipped 2026-10-15; extends CAP-2)",
            "",
        ),
        ("- **CAP-4 — later.** (ready 2026-10-21) (backlog)", "(ready 2026-10-21)", ""),
        ("- **CAP-7 — scans.** (shipped 2026-11-12) *(amended 2026-11-10)*", "(shipped 2026-11-12)", ""),
        (
            "- **CAP-59 — prune.** (shipped 2026-09-17) (amended 2026-11-10 on the audit: the `--prune` clause, Story 58.3)",
            "(shipped 2026-09-17)",
            "",
        ),
        (
            "- **CAP-2 — the store exists** ← spec-old-store CAP-7 (shipped 2026-09-02)",
            "(shipped 2026-09-02)",
            "spec-old-store CAP-7",
        ),
        (
            "- **CAP-27 — one file.** (shipped 2026-11-11; amended: (rulings (x), (aa) and (bd)) hold) (unbuilt; Story 43.n)",
            "(shipped 2026-11-11; amended: (rulings (x), (aa) and (bd)) hold)",
            "",
        ),
        ("- **CAP-1 — the shared chrome.** (amended 2026-11-10)", "", ""),
    ],
)
def test_a_capabilitys_marker_is_its_first_dated_status_group_never_a_later_parenthetical(
    line: str, marker: str, provenance: str
) -> None:
    # CHAIN-STANDARD § 4: a capability's status is its first `(shipped|ready|retired) <date>` group; a later remark,
    # an amendment or a ledger status written after it is never the marker (herald Story 74.1 found 22 map rows that
    # took the last parenthetical)
    caps = F.inventory(f"## Capabilities\n\n{line}\n  - **intent:** a sentence.\n", "pyforge-steward")["caps"]
    assert [(c["marker"], c["provenance"]) for c in caps] == [(marker, provenance)]


def test_two_specs_that_share_cap_1_keep_both_and_trace_declares_both(folded) -> None:
    before, root = folded
    lines = text(root, f"{STEWARD}/initiative-pyforge-steward.md")
    assert "- STEWRD-CAP-1: An operator rotates keys with one verb." in lines
    assert "- UNIFY-CAP-1: One app supplies the chrome." in lines
    declared = trace(root, "initiative-pyforge-steward")["declared_ids"]
    assert {"STEWRD-CAP-1", "UNIFY-CAP-1", "PLTFRM-CAP-1", "ACCEL-CAP-1"} <= set(declared)
    for folder in ("spec-pyforge-steward", "spec-pyforge-unifying-strategy"):
        archived = root / STEWARD / "archive-v6" / "specs" / folder / "SPEC.md"
        assert archived.read_bytes() == (before / STEWARD / folder / "SPEC.md").read_bytes()
    assert check(before, root).returncode == 0, check(before, root).stderr


def test_every_requirement_line_carries_a_prefix_and_none_keeps_an_r_wrapper(folded) -> None:
    _before, root = folded
    reqs = [ln for ln in text(root, f"{STEWARD}/initiative-pyforge-steward.md").splitlines() if ln.startswith("- ")]
    assert reqs[:2] == [
        "- STEWRD-REQ-1 (FR-1): Keys are scoped to a host ← STEWRD-CAP-1",
        "- STEWRD-REQ-2 (FR-2): The store is local",
    ]
    assert not [ln for ln in reqs if re.match(r"- R\d+ ", ln)]
    assert trace(root, "initiative-pyforge-steward")["declared_ids"][:2] == ["STEWRD-REQ-1", "STEWRD-REQ-2"]


def test_each_verified_line_stands_under_its_requirement_line_word_for_word(folded) -> None:
    _before, root = folded
    lines = text(root, f"{STEWARD}/initiative-pyforge-steward.md").splitlines()
    at = lines.index("- STEWRD-CAP-1: An operator rotates keys with one verb. Success: `steward keys rotate` exits 0.")
    assert lines[at + 1 : at + 3] == [
        "  - **verified:** live in `tests/test_keys.py:10-20`; the",
        "    rotation clock not exercised.",
    ]


def test_the_ticket_keeps_the_four_frontmatter_keys_as_mappings_by_spec_slug(folded) -> None:
    _before, root = folded
    meta = yaml.safe_load(text(root, f"{STEWARD}/initiative-pyforge-steward.md").split("---\n")[1])
    assert meta["surface"] == {"pyforge-steward": ["src/steward/**"], "pyforge-unifying-strategy": ["src/platform/**"]}
    assert meta["surface-drift-exclude"] == {"pyforge-steward": ["src/steward/gen.py"]}
    assert meta["owner-dream"]["pyforge-unifying-strategy"] == "docs/dreams/pyforge-unifying-strategy.md"
    assert set(meta["covers-dreams"]) == {"pyforge-steward", "pyforge-unifying-strategy"}
    status = subprocess.run(
        [
            sys.executable,
            str(root / "_bmad/method/scripts/tickets.py"),
            "--project-root",
            str(root),
            "status",
            str(root / STEWARD),
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    assert status.returncode == 0, status.stdout + status.stderr


def front(root: Path, rel: str) -> dict:
    return yaml.safe_load(text(root, rel).split("---\n")[1])


def test_the_ticket_keeps_fold_exemption_by_spec_slug_and_a_spec_without_it_gets_no_entry(folded) -> None:
    # doctor's chain-sprawl reads `by_spec("fold-exemption").get(slug)`: the fold dropped the key before this
    _before, root = folded
    meta = front(root, f"{STEWARD}/initiative-pyforge-steward.md")
    assert meta["fold-exemption"] == {"pyforge-unifying-strategy": "governance"}
    assert "pyforge-steward" not in meta["fold-exemption"]
    assert "fold-exemption" not in front(root, f"{WARDEN}/initiative-pyforge-warden.md")


def test_a_planted_dropped_fold_exemption_fails_the_check(folded) -> None:
    before, root = folded
    path = root / STEWARD / "initiative-pyforge-steward.md"
    path.write_text(
        re.sub(r"(?m)^fold-exemption:\n(?:  .*\n)+", "", path.read_text(encoding="utf-8")), encoding="utf-8"
    )
    assert any("fold-exemption" in f for f in findings(check(before, root)))


def test_a_planted_dropped_frontmatter_key_fails(folded) -> None:
    before, root = folded
    path = root / STEWARD / "initiative-pyforge-steward.md"
    path.write_text(re.sub(r"(?m)^owner-dream:\n(?:  .*\n)+", "", path.read_text(encoding="utf-8")), encoding="utf-8")
    assert any("owner-dream" in f for f in findings(check(before, root)))


def test_every_place_that_carries_an_id_carries_the_prefixed_one(folded) -> None:
    _before, root = folded
    assert tomllib.loads(text(root, f"{STEWARD}/tickets/tickets.toml"))["epic"][0]["covers"] == [
        "STEWRD-REQ-1",
        "STEWRD-CAP-1",
    ]
    epic_text = text(root, f"{STEWARD}/tickets/epic-keys/epic-keys.md")
    assert "covers: [STEWRD-REQ-1, STEWRD-CAP-1]" in epic_text
    assert "- STEWRD-REQ-1 (FR-1): Keys are scoped to a host ← STEWRD-CAP-1" in epic_text
    assert "- STEWRD-CAP-1: keys rotate" in epic_text  # Story 164.3's placeholder R3 is gone
    assert "requirements STEWRD-REQ-1, STEWRD-CAP-1 hold." in epic_text
    entry = tomllib.loads(text(root, f"{STEWARD}/tickets/epic-keys/tickets/tickets.toml"))["entry"][0]
    assert entry["covers"] == ["STEWRD-REQ-1", "STEWRD-CAP-1"]
    tr = trace(root, "initiative-pyforge-steward")
    assert tr["dangling_covers"] == [] and tr["covers_drift"] == []


def test_a_placeholder_left_in_the_tree_fails(folded) -> None:
    before, root = folded
    path = root / STEWARD / "tickets/epic-keys/epic-keys.md"
    path.write_text(
        path.read_text(encoding="utf-8").replace(
            "- STEWRD-CAP-1: keys rotate", "- R2 (parent R3): the Spec capability"
        ),
        encoding="utf-8",
    )
    assert any("placeholder" in f for f in findings(check(before, root)))


def test_a_prefix_written_on_the_requirement_lines_alone_fails_naming_the_covers_left_plain(folded) -> None:
    before, root = folded
    path = root / STEWARD / "tickets/tickets.toml"
    path.write_text(
        path.read_text(encoding="utf-8").replace('"STEWRD-REQ-1", "STEWRD-CAP-1"', '"R1", "CAP-1"'), encoding="utf-8"
    )
    assert "FINDING steward epic 1: its `[[epic]]` covers are left plain: R1, CAP-1" in findings(check(before, root))


# --------------------------------------------------------------------------------------------- citations


def test_citations_name_their_spec_and_number_with_its_prefix_and_bare_ids_read_through_provenance(folded) -> None:
    _before, root = folded
    steward_plan = text(root, f"{STEWARD}/tickets/epic-keys/tickets/story-the-one-story-plan.md")
    assert "spec-pyforge-steward STEWRD-CAP-1 and STEWRD-CAP-2" in steward_plan
    # the unifying Spec defines no CAP-2: that citation stays as written (JUDGMENT F10)
    assert "spec-pyforge-unifying-strategy UNIFY-CAP-1 and CAP-2" in steward_plan
    assert "pap:PLTFRM-CAP-1" in steward_plan and "`daf:ACCEL-CAP-1`" in steward_plan
    assert "spec-pyforge-warden's WARDEN-CAP-2" in steward_plan
    assert "spec-one-chain-per-station CHNSTN-CAP-5 and CHNSTN-CAP-3" in steward_plan
    warden_plan = text(root, f"{WARDEN}/tickets/epic-history/tickets/story-the-one-story-plan.md")
    assert (
        "bare WARDEN-CAP-2 is the offline gate; bare WARDEN-CAP-1 reads the manifest; CAP-99 is unknown." in warden_plan
    )
    record = text(root, f"{PROGRAM}/migration-v6-v7/fold-v6-v7.md")
    assert "story-the-one-story-plan.md` CAP-99" in record


def test_the_citation_check_exits_one_on_a_planted_rewritten_citation(folded) -> None:
    before, root = folded
    path = root / STEWARD / "tickets/epic-keys/tickets/story-the-one-story-plan.md"
    path.write_text(
        path.read_text(encoding="utf-8").replace(
            "spec-pyforge-steward STEWRD-CAP-1", "spec-pyforge-steward STEWRD-CAP-2"
        ),
        encoding="utf-8",
    )
    proc = check(before, root)
    assert proc.returncode == 1
    assert any(
        "a citation of pyforge-steward/CAP CAP-1 now reads pyforge-steward/CAP CAP-2" in f for f in findings(proc)
    )


def test_the_citation_check_exits_one_on_a_planted_rewritten_list_continuation(folded) -> None:
    before, root = folded
    path = root / STEWARD / "tickets/epic-keys/tickets/story-the-one-story-plan.md"
    path.write_text(
        path.read_text(encoding="utf-8").replace("CHNSTN-CAP-5 and CHNSTN-CAP-3", "CHNSTN-CAP-5 and STEWRD-CAP-3"),
        encoding="utf-8",
    )
    proc = check(before, root)
    assert proc.returncode == 1
    assert any("one-chain-per-station/CAP CAP-3 now reads pyforge-steward/CAP CAP-3" in f for f in findings(proc))


# --------------------------------------------------------------------------------------------- another initiative's capability


def test_an_epic_that_realizes_another_initiatives_capability_reads_clean_and_the_same_id_in_its_row_dangles(
    folded,
) -> None:
    _before, root = folded
    epic_text = text(root, f"{WARDEN}/tickets/epic-history/epic-history.md")
    assert "- STEWRD-CAP-1: keys rotate" in epic_text
    assert "STEWRD" not in epic_text.split("---\n")[1]  # not in the epic's frontmatter covers
    entry = tomllib.loads(text(root, f"{WARDEN}/tickets/epic-history/tickets/tickets.toml"))["entry"][0]
    assert entry["covers"] == ["WARDEN-CAP-1", "STEWRD-CAP-1"]
    assert trace(root, "initiative-pyforge-warden")["dangling_covers"] == []
    # planted in the epic's two cover places, which stay in step (in the row alone, trace reports a covers drift)
    path = root / WARDEN / "tickets/tickets.toml"
    path.write_text(
        path.read_text(encoding="utf-8").replace(
            'covers = ["WARDEN-CAP-1"]', 'covers = ["WARDEN-CAP-1", "STEWRD-CAP-1"]'
        ),
        encoding="utf-8",
    )
    path = root / WARDEN / "tickets/epic-history/epic-history.md"
    path.write_text(
        path.read_text(encoding="utf-8").replace("covers: [WARDEN-CAP-1]", "covers: [WARDEN-CAP-1, STEWRD-CAP-1]"),
        encoding="utf-8",
    )
    dangling = trace(root, "initiative-pyforge-warden")["dangling_covers"]
    assert any("STEWRD-CAP-1" in d["missing"] for d in dangling)


# --------------------------------------------------------------------------------------------- companions


def test_companions_sit_where_the_table_leads_and_two_on_one_path_fail(folded) -> None:
    before, root = folded
    assert (root / STEWARD / "pyforge-steward" / "contract.md").is_file()
    assert (root / STEWARD / "pyforge-unifying-strategy" / "contract.md").is_file()
    assert (root / WARDEN / "contract.md").is_file()
    assert not list((root / STEWARD).glob("spec-*"))
    mp = root / "docs/foundry/capability-id-map.yaml"
    mp.write_text(
        mp.read_text(encoding="utf-8").replace(
            'companions: "pyforge-unifying-strategy"', 'companions: "pyforge-steward"'
        ),
        encoding="utf-8",
    )
    assert any(
        "two companions on one path: spec-pyforge-steward/contract.md" in f for f in findings(check(before, root))
    )


def test_references_follow_a_moved_companion_and_siblings_still_name_each_other(folded) -> None:
    _before, root = folded
    contract = text(root, f"{STEWARD}/pyforge-unifying-strategy/contract.md")
    assert "see `modes.md`, `modes.md` and `../pyforge-steward/contract.md`." in contract
    assert (root / STEWARD / "pyforge-unifying-strategy" / "modes.md").is_file()
    plan_text = text(root, f"{STEWARD}/tickets/epic-keys/tickets/story-the-one-story-plan.md")
    assert f"`{STEWARD}/pyforge-unifying-strategy/modes.md`" in plan_text


def test_a_companion_its_table_row_does_not_lead_to_fails(folded) -> None:
    before, root = folded
    (root / WARDEN / "contract.md").rename(root / WARDEN / "contract-moved.md")
    assert any(
        "the companion spec-pyforge-warden/contract.md is not where its table row leads" in f
        for f in findings(check(before, root))
    )


# --------------------------------------------------------------------------------------------- the map's form and the table


def test_the_map_is_plain_data_and_a_planted_anchor_or_tag_fails(folded) -> None:
    before, root = folded
    mp = root / "docs/foundry/capability-id-map.yaml"
    assert isinstance(yaml.safe_load(mp.read_text(encoding="utf-8")), dict)
    plain = mp.read_text(encoding="utf-8")
    mp.write_text(plain.replace('  - prefix: "ATLAS"', '  - &first\n    prefix: "ATLAS"', 1), encoding="utf-8")
    assert any("an anchor or alias" in f for f in findings(check(before, root)))
    mp.write_text(
        plain.replace('schema: "pyforge.capability-id-map/v1"', 'schema: !!str "pyforge.capability-id-map/v1"'),
        encoding="utf-8",
    )
    assert any("a tag (tag:yaml.org,2002:str)" in f for f in findings(check(before, root)))


def test_a_map_row_that_names_no_ledger_row_fails(folded) -> None:
    before, root = folded
    mp = root / "docs/foundry/capability-id-map.yaml"
    mp.write_text(
        mp.read_text(encoding="utf-8").replace('ledger: "pyforge-warden:CAP-2"', 'ledger: ""'), encoding="utf-8"
    )
    assert "FINDING map WARDEN-CAP-2: the row names no capability-ledger row" in findings(check(before, root))


@pytest.mark.parametrize(
    ("prefix", "why"),
    [
        ("Atlas", "not uppercase"),
        ("STEWARD", "longer than six"),
        ("1ATLAS", "starts with no letter"),
        ("WARDEN", "given to two Specs"),
    ],
)
def test_a_bad_prefix_is_refused(prefix: str, why: str) -> None:
    table = [{"prefix": "WARDEN", "spec": "pyforge-warden"}, {"prefix": prefix, "spec": "pyforge-atlas"}]
    with pytest.raises(F.Refusal) as caught:
        F.check_table(table)
    assert why.split()[0] in str(caught.value) or "given to two Specs" in str(caught.value)


def test_the_tracked_prefix_table_names_each_spec_once_within_v7s_six_characters() -> None:
    table = yaml.safe_load(MAP.read_text(encoding="utf-8"))["prefixes"]
    F.check_table(table)
    assert {(r["spec"], r.get("space", "CAP")): r["prefix"] for r in table} == {
        ("pyforge-atlas", "CAP"): "ATLAS",
        ("pyforge-doctor", "CAP"): "DOCTOR",
        ("pyforge-herald", "CAP"): "HERALD",
        ("pyforge-marshal", "CAP"): "MARSHL",
        ("pyforge-core", "CAP"): "CORE",
        ("pyforge-testing-charter", "CAP"): "TEST",
        ("pyforge-mason", "CAP"): "MASON",
        ("pyforge-scribe", "CAP"): "SCRIBE",
        ("pyforge-steward", "CAP"): "STEWRD",
        ("pyforge-unifying-strategy", "CAP"): "UNIFY",
        ("pyforge-unifying-strategy", "pap"): "PLTFRM",
        ("pyforge-unifying-strategy", "daf"): "ACCEL",
        ("python-foundry-cutover", "CAP"): "CUTOVR",
        ("foundry-regenerate-not-fold", "CAP"): "REGEN",
        ("foundry-capability-ledger", "CAP"): "CAPBLT",
        ("pyforge-pipeline-workbench", "CAP"): "PPLWKB",
        ("pyforge-knowledge-packs", "CAP"): "KNWPCK",
        ("pyforge-machine-setup", "CAP"): "MCHSTP",
        ("pyforge-governed-analytics", "CAP"): "GOVANL",
        ("pyforge-warden", "CAP"): "WARDEN",
        ("one-chain-per-station", "CAP"): "CHNSTN",
        ("feature-flag-governance", "CAP"): "FTFLAG",
        ("coverage-gate-independence", "CAP"): "GATCOV",
        ("pyforge-charter", "CAP"): "GLDCHR",
    }


# --------------------------------------------------------------------------------------------- reruns, forms, judgments


def test_two_folds_of_one_input_differ_in_no_byte_and_a_rerun_changes_nothing(folded_template, tmp_path: Path) -> None:
    before, root, _proc = folded_template
    again = tmp_path / "again"
    shutil.copytree(before, again)
    assert run(FOLD, again).returncode == 0

    def tree(base: Path) -> dict[str, bytes]:
        return {
            p.relative_to(base).as_posix(): p.read_bytes()
            for p in sorted(base.rglob("*"))
            if p.is_file() and "__pycache__" not in p.parts
        }

    first = tree(root)
    assert tree(again) == first
    rerun = run(FOLD, again)
    assert rerun.returncode == 0 and json.loads(rerun.stdout)["folded"] == []
    assert tree(again) == first


def test_the_req_form_gives_the_r_forms_trace_counts_and_lint_findings(folded_template, tmp_path: Path) -> None:
    before, root, _proc = folded_template
    plain = tmp_path / "plain"
    shutil.copytree(before, plain)
    assert run(FOLD, plain, "--id-form", "fold").returncode == 0
    for initiative in ("initiative-pyforge-steward", "initiative-pyforge-warden"):
        a, b = trace(root, initiative), trace(plain, initiative)
        assert (len(a["declared_ids"]), len(a["uncovered_ids"])) == (len(b["declared_ids"]), len(b["uncovered_ids"]))

    def lint(base: Path) -> list[tuple[str, int, str]]:
        folder = base / STEWARD
        proc = subprocess.run(
            [
                sys.executable,
                str(SPEC_LINT),
                str(folder / "initiative-pyforge-steward.md"),
                str(folder / "tickets"),
            ],
            capture_output=True,
            text=True,
            check=False,
        )
        return sorted((Path(f["file"]).name, f["line"], f["rule"]) for f in json.loads(proc.stdout)["findings"])

    assert lint(root) == lint(plain)


def test_every_judgment_of_the_fold_is_listed_once_with_the_line_that_fixes_it() -> None:
    data = tomllib.loads(JUDGMENTS.read_text(encoding="utf-8"))
    tags = {}
    for number, line in enumerate(FOLD.read_text(encoding="utf-8").splitlines(), start=1):
        for tag in re.findall(r"JUDGMENT (F\d+)\b", line):
            assert tag not in tags, f"{tag} tagged twice"
            tags[tag] = number
    listed = {j["id"]: j for j in data["fold_judgment"]}
    assert sorted(listed) == sorted(tags)
    for tag, number in tags.items():
        assert listed[tag]["line"] == number, (tag, listed[tag]["line"], number)
        assert listed[tag]["text"].strip()


# --------------------------------------------------------------------------------------------- the reading a file permits

READINGS_WARDEN_SPEC = (
    WARDEN_SPEC
    + """- **CAP-3 — the offline gate reads its manifest** ← spec-warden-offline CAP-1 (shipped 2026-08-03)
  - **intent:** The offline gate reads its own manifest.
  - **success:** a scan with no network reads it.
- **CAP-4 — the offline gate caches its index** ← spec-warden-offline CAP-5 (shipped 2026-08-03)
  - **intent:** The offline gate caches its index.
  - **success:** a second scan reads the cache.
- **CAP-5 — the scan names its source** ← spec-warden-scan CAP-5 (shipped 2026-08-04)
  - **intent:** The scan names its source.
  - **success:** each finding names a file.
"""
)


def build_readings(root: Path) -> Path:
    """The fixture with a warden capability whose marker names `spec-warden-offline CAP-1`: a bare `CAP-1` beside that
    Spec's name could read either warden's CAP-1 or its CAP-3."""
    build(root)
    write(root, f"{WARDEN}/spec-pyforge-warden/SPEC.md", READINGS_WARDEN_SPEC)
    ledger = yaml.safe_load(text(root, "docs/foundry/capability-ledger.yaml"))
    for n in (3, 4, 5):
        ledger["capabilities"].append(dict(ledger["capabilities"][-1], id=f"pyforge-warden:CAP-{n}"))
    write(root, "docs/foundry/capability-ledger.yaml", yaml.safe_dump(ledger))
    write(
        root,
        f"{WARDEN}/initiative-pyforge-warden.md",
        ticket("pyforge-warden", "- R1 (FR-1): The gate is offline (spec-warden-offline) ← CAP-1\n"),
    )
    write(
        root,
        f"{WARDEN}/prd-pyforge-warden/prd.md",
        "# warden PRD\n\nspec-warden-offline folded into warden.\n\n### FR-9: offline scans <- CAP-1\n\n"
        "The gate CAP-1 reads one manifest.\n",
    )
    write(
        root,
        f"{WARDEN}/architecture-pyforge-warden/architecture.md",
        "# warden architecture\n\nspec-warden-offline is absorbed.\n\n- AD-1 ← CAP-1, CAP-2\n",
    )
    write(
        root,
        f"{WARDEN}/tickets/epic-history/epic-history.md",
        epic(
            "history",
            "initiative-pyforge-warden",
            "CAP-1",
            "- R1 (parent R2): the Spec capability the fold lists as R2 in initiative-pyforge-warden.md\n",
            "R1",
        ).replace("A fixture epic.", "spec-warden-offline is absorbed; its gate CAP-1 holds.\n\nFR-1 ← CAP-1."),
    )
    epics = root / WARDEN / "tickets/tickets.toml"
    epics.write_text(
        epics.read_text(encoding="utf-8").replace(
            'description = "history"', 'description = "spec-warden-offline history"'
        ),
        encoding="utf-8",
    )
    path = root / WARDEN / "tickets/epic-history/tickets/story-the-one-story-plan.md"
    path.write_text(
        path.read_text(encoding="utf-8")
        + "One list: CAP-1 and CAP-7 come from spec-warden-offline.\nAnother: CAP-1, CAP-2 and CAP-7 mix.\n"
        + "A third: CAP-1 and CAP-5 of spec-warden-offline and spec-warden-scan.\n"
        + "Moved: CAP-2 (← CAP-1, the offline gate's first number).\n",
        encoding="utf-8",
    )
    write(
        root,
        f"{WARDEN}/tickets/epic-history/tickets/story-the-station-story-plan.md",
        "---\ntype: chore\nticket: 2\nstatus: done\nspec: pyforge-warden\n---\n\n# the station story\n\n"
        "spec-warden-offline is folded in; this plan's CAP-1 is warden's own.\n",
    )
    return root


@pytest.fixture(scope="module")
def readings_template(tmp_path_factory: pytest.TempPathFactory) -> tuple[Path, Path, subprocess.CompletedProcess[str]]:
    base = tmp_path_factory.mktemp("readings")
    before = build_readings(base / "before")
    root = base / "root"
    shutil.copytree(before, root)
    return before, root, run(FOLD, root)


@pytest.fixture
def readings(readings_template, tmp_path: Path) -> tuple[Path, Path]:
    before, root, proc = readings_template
    assert proc.returncode == 0, proc.stderr
    copy = tmp_path / "root"
    shutil.copytree(root, copy)
    return before, copy


def test_an_id_an_arrow_points_at_reads_the_station_spec_in_a_prd_an_architecture_and_the_ticket(readings) -> None:
    _before, root = readings
    assert "### FR-9: offline scans <- WARDEN-CAP-1" in text(root, f"{WARDEN}/prd-pyforge-warden/prd.md")
    assert "- AD-1 ← WARDEN-CAP-1, WARDEN-CAP-2" in text(root, f"{WARDEN}/architecture-pyforge-warden/architecture.md")
    assert "- WARDEN-REQ-1 (FR-1): The gate is offline (spec-warden-offline) ← WARDEN-CAP-1" in text(
        root, f"{WARDEN}/initiative-pyforge-warden.md"
    )
    assert "FR-1 ← WARDEN-CAP-1." in text(root, f"{WARDEN}/tickets/epic-history/epic-history.md")


def test_a_provenance_remark_after_a_capability_id_keeps_its_number_and_is_listed(readings) -> None:
    before, root = readings
    plan = root / WARDEN / "tickets/epic-history/tickets/story-the-one-story-plan.md"
    assert "Moved: WARDEN-CAP-2 (← CAP-1, the offline gate's first number)." in text(root, str(plan.relative_to(root)))
    record = text(root, f"{PROGRAM}/migration-v6-v7/fold-v6-v7.md")
    assert "story-the-one-story-plan.md` CAP-1: a provenance remark names an absorbed Spec's number" in record
    plan.write_text(plan.read_text(encoding="utf-8").replace("(← CAP-1,", "(← WARDEN-CAP-1,"), encoding="utf-8")
    assert any(
        "bare CAP-1 reads WARDEN-CAP-1; the reading its file permits is none: it names the number an absorbed Spec "
        "gave a capability" in f
        for f in findings(check(before, root))
    )


def test_outside_a_plan_and_an_epic_an_id_a_marker_could_read_stays_as_written_and_is_listed(readings) -> None:
    _before, root = readings
    assert "The gate CAP-1 reads one manifest." in text(root, f"{WARDEN}/prd-pyforge-warden/prd.md")
    station_plan = text(root, f"{WARDEN}/tickets/epic-history/tickets/story-the-station-story-plan.md")
    assert "this plan's CAP-1 is warden's own." in station_plan
    record = text(root, f"{PROGRAM}/migration-v6-v7/fold-v6-v7.md")
    why = "an absorbed Spec's marker could read it in a file that cites the station's Spec"
    assert f"`initiative-pyforge-warden/prd-pyforge-warden/prd.md` CAP-1: {why}" in record
    assert f"story-the-station-story-plan.md` CAP-1: {why}" in record


def test_a_plan_and_an_epic_read_a_bare_id_through_the_absorbed_specs_marker(readings) -> None:
    _before, root = readings
    plan_text = text(root, f"{WARDEN}/tickets/epic-history/tickets/story-the-one-story-plan.md")
    assert "bare WARDEN-CAP-2 is the offline gate; bare WARDEN-CAP-3 reads the manifest" in plan_text
    assert "its gate WARDEN-CAP-3 holds." in text(root, f"{WARDEN}/tickets/epic-history/epic-history.md")


def test_a_list_takes_one_reading_or_stays_as_written_and_is_listed_whole(readings) -> None:
    _before, root = readings
    plan_text = text(root, f"{WARDEN}/tickets/epic-history/tickets/story-the-one-story-plan.md")
    assert "One list: WARDEN-CAP-3 and WARDEN-CAP-2 come from spec-warden-offline." in plan_text
    assert "Another: CAP-1, CAP-2 and CAP-7 mix." in plan_text
    # CAP-5 has two markers, so its list takes no reading though both members name spec-warden-offline
    assert "A third: CAP-1 and CAP-5 of spec-warden-offline and spec-warden-scan." in plan_text
    record = text(root, f"{PROGRAM}/migration-v6-v7/fold-v6-v7.md")
    for n in (1, 2, 7):
        assert f"story-the-one-story-plan.md` CAP-{n}: its list would take two readings" in record
    assert "story-the-one-story-plan.md` CAP-5: two provenance markers name it" in record


def test_the_check_reads_every_bare_id_the_fold_changed_against_the_reading_its_file_permits(readings) -> None:
    before, root = readings
    assert check(before, root).returncode == 0, check(before, root).stderr
    prd = root / WARDEN / "prd-pyforge-warden/prd.md"
    prd.write_text(
        prd.read_text(encoding="utf-8")
        .replace("<- WARDEN-CAP-1", "<- WARDEN-CAP-3")
        .replace("The gate CAP-1", "The gate WARDEN-CAP-3"),
        encoding="utf-8",
    )
    found = findings(check(before, root))
    assert (
        "FINDING warden initiative-pyforge-warden/prd-pyforge-warden/prd.md:5: bare CAP-1 reads WARDEN-CAP-3; the "
        "reading its file permits is the station's (an arrow points at it, or no marker reads it)" in found
    )
    assert (
        "FINDING warden initiative-pyforge-warden/prd-pyforge-warden/prd.md:7: bare CAP-1 reads WARDEN-CAP-3; the "
        "reading its file permits is none: a marker could read it, and a station file lists it" in found
    )


# --------------------------------------------------------------------------------------------- a plan's declared Spec

DECLARED_PLAN = (
    "---\ntype: chore\nticket: {ticket}\nstatus: done\nspec: {spec}\n---\n\n# the declared story\n\n{body}\n"
)


def build_annotated(root: Path) -> Path:
    """The fixture with steward's CAP-2 carrying an annotation in its provenance (it `reads spec-warden-scan:CAP-1`),
    and a build plan (it declares no table Spec) that cites CAP-1 of spec-warden-scan, and a research note of the station
    that cites CAP-1 bare."""
    build(root)
    write(
        root,
        f"{STEWARD}/spec-pyforge-steward/SPEC.md",
        STEWARD_SPEC.replace(
            "← spec-old-store CAP-7 (shipped 2026-09-02)",
            "← spec-old-store CAP-7 (shipped 2026-09-02; reads `spec-warden-scan:CAP-1`); amended 2026-09-03",
        ),
    )
    write(
        root,
        f"{STEWARD}/tickets/epic-keys/tickets/story-the-scan-story-plan.md",
        DECLARED_PLAN.format(ticket=4, spec="spec-the-scan", body="The scan cites CAP-1 of spec-warden-scan."),
    )
    write(
        root,
        f"{STEWARD}/research/scan-note.md",
        "# The scan note\n\nThe Spec spec-warden-scan has a CAP-1, and this note cites CAP-1 bare.\n",
    )
    return root


@pytest.fixture(scope="module")
def annotated_template(tmp_path_factory: pytest.TempPathFactory) -> tuple[Path, Path, subprocess.CompletedProcess[str]]:
    base = tmp_path_factory.mktemp("annotated")
    before = build_annotated(base / "before")
    root = base / "root"
    shutil.copytree(before, root)
    return before, root, run(FOLD, root)


@pytest.fixture
def annotated(annotated_template, tmp_path: Path) -> tuple[Path, Path]:
    before, root, proc = annotated_template
    assert proc.returncode == 0, proc.stderr
    copy = tmp_path / "root"
    shutil.copytree(root, copy)
    return before, copy


def test_a_provenance_marker_is_a_spec_and_number_written_with_a_space_not_a_name_in_an_annotation() -> None:
    found = F.PROVENANCE.findall(
        "spec-a CAP-1 (shipped 2026-09-02; reads `spec-b:CAP-2`, works with spec-c:CAP-3); amended"
    )
    assert found == [("spec-a", "1")]
    assert F.PROVENANCE.findall("spec-a `CAP-1` and spec-b CAP-2") == [("spec-a", "1"), ("spec-b", "2")]


def test_an_annotation_in_a_provenance_is_no_marker_in_the_map_nor_in_a_reading(annotated) -> None:
    before, root = annotated
    rows = yaml.safe_load(text(root, "docs/foundry/capability-id-map.yaml"))["capabilities"]
    cited = next(r["cited_as"] for r in rows if r["id"] == "STEWRD-CAP-2")
    assert "spec-old-store CAP-7" in cited and not [c for c in cited if "spec-warden-scan" in c]
    scan = text(root, f"{STEWARD}/tickets/epic-keys/tickets/story-the-scan-story-plan.md")
    assert (
        "The scan cites CAP-1 of spec-warden-scan." in scan
    )  # no table Spec to read it as: listed, never the station's
    # outside a build plan and an epic file an annotation still shows the number could be the named Spec's, so the id
    # stays as written and is listed, as it did when the annotation was read as a marker (F13)
    note = text(root, f"{STEWARD}/research/scan-note.md")
    assert "and this note cites CAP-1 bare." in note
    assert "scan-note.md` CAP-1:" in text(root, f"{PROGRAM}/migration-v6-v7/fold-v6-v7.md")
    assert check(before, root).returncode == 0, check(before, root).stderr


def build_evidence(root: Path) -> Path:
    """The annotated fixture with a second annotation, `reads spec-pyforge-warden:CAP-2` (warden is a table Spec that
    defines CAP-2), and four build plans that name warden and carry a bare CAP-2."""
    build_annotated(root)
    spec = STEWARD_SPEC.replace(
        "← spec-old-store CAP-7 (shipped 2026-09-02)",
        "← spec-old-store CAP-7 (shipped 2026-09-02; reads `spec-warden-scan:CAP-1` and `spec-pyforge-warden:CAP-2`); amended 2026-09-03",
    )
    write(root, f"{STEWARD}/spec-pyforge-steward/SPEC.md", spec)
    plans = {
        # the file cites warden's CAP-2 itself: the annotation and the file agree
        "story-the-cited-plan.md": (5, "The gate reads `spec-pyforge-warden:CAP-2`.\nThe gate CAP-2 is offline."),
        # the line cites warden: the annotation and the line agree
        "story-the-same-line-plan.md": (6, "The `spec-pyforge-warden:CAP-1` gate; and (bare) CAP-2 reads it."),
        # warden is only named: nothing in the file backs the annotation
        "story-the-named-plan.md": (7, "spec-pyforge-warden is named here.\nThe gate CAP-2 stays."),
        # the file cites the number of another Spec as well: the annotation and the file disagree
        "story-the-disputed-plan.md": (
            8,
            "`spec-pyforge-warden:CAP-2` and spec-pyforge-steward CAP-2.\nThe gate CAP-2 disagrees.",
        ),
    }
    for name, (ticket_no, body) in plans.items():
        write(
            root,
            f"{STEWARD}/tickets/epic-keys/tickets/{name}",
            DECLARED_PLAN.format(ticket=ticket_no, spec="spec-the-gate", body=body),
        )
    return root


@pytest.fixture(scope="module")
def evidence_template(tmp_path_factory: pytest.TempPathFactory) -> tuple[Path, Path, subprocess.CompletedProcess[str]]:
    base = tmp_path_factory.mktemp("evidence")
    before = build_evidence(base / "before")
    root = base / "root"
    shutil.copytree(before, root)
    return before, root, run(FOLD, root)


@pytest.fixture
def evidence(evidence_template, tmp_path: Path) -> tuple[Path, Path]:
    before, root, proc = evidence_template
    assert proc.returncode == 0, proc.stderr
    copy = tmp_path / "root"
    shutil.copytree(root, copy)
    return before, copy


def test_an_annotation_reads_a_bare_id_of_a_plan_only_where_the_plan_itself_cites_that_spec_and_number(
    evidence,
) -> None:
    before, root = evidence
    plans = f"{STEWARD}/tickets/epic-keys/tickets"
    # cited by the file, or by the line: the Spec the annotation names, never the station's (F22)
    assert "The gate WARDEN-CAP-2 is offline." in text(root, f"{plans}/story-the-cited-plan.md")
    assert "`spec-pyforge-warden:WARDEN-CAP-1` gate; and (bare) WARDEN-CAP-2 reads it." in text(
        root, f"{plans}/story-the-same-line-plan.md"
    )
    # named only, or disputed by a citation of another Spec's number: as written and listed, never the station's
    assert "The gate CAP-2 stays." in text(root, f"{plans}/story-the-named-plan.md")
    assert "The gate CAP-2 disagrees." in text(root, f"{plans}/story-the-disputed-plan.md")
    record = text(root, f"{PROGRAM}/migration-v6-v7/fold-v6-v7.md")
    assert "story-the-named-plan.md` CAP-2:" in record and "story-the-disputed-plan.md` CAP-2:" in record
    assert check(before, root).returncode == 0, check(before, root).stderr


def test_the_check_holds_a_bare_id_an_annotation_names_to_the_same_reading(evidence) -> None:
    before, root = evidence
    path = root / STEWARD / "tickets/epic-keys/tickets/story-the-named-plan.md"
    path.write_text(
        path.read_text(encoding="utf-8").replace("The gate CAP-2 stays.", "The gate STEWRD-CAP-2 stays."),
        encoding="utf-8",
    )
    found = findings(check(before, root))
    assert any("story-the-named-plan.md:" in f and "bare CAP-2 reads STEWRD-CAP-2" in f for f in found), found
    path = root / STEWARD / "tickets/epic-keys/tickets/story-the-cited-plan.md"
    path.write_text(
        path.read_text(encoding="utf-8").replace("The gate WARDEN-CAP-2", "The gate STEWRD-CAP-2"), encoding="utf-8"
    )
    found = findings(check(before, root))
    assert any("story-the-cited-plan.md:" in f and "bare CAP-2 reads STEWRD-CAP-2" in f for f in found), found


def build_declared(root: Path) -> Path:
    """The annotated fixture with two more plans in steward's epic: one declaring the unifying-strategy Spec (a table
    Spec the station is not), one the station's own, each with a re-key."""
    build_annotated(root)
    epic_dir = f"{STEWARD}/tickets/epic-keys/tickets"
    write(
        root,
        f"{epic_dir}/story-the-unify-story-plan.md",
        DECLARED_PLAN.format(
            ticket=2,
            spec="spec-pyforge-unifying-strategy",
            body="The chrome CAP-1 renders once; a number it does not define, CAP-7, stays as written.\n"
            "The chrome was re-keyed (CAP-1 -> CAP-2).",
        ),
    )
    write(
        root,
        f"{epic_dir}/story-the-rekey-story-plan.md",
        DECLARED_PLAN.format(
            ticket=3,
            spec="spec-pyforge-steward",
            body="Re-keyed (CAP-1 -> CAP-2, CAP-2 -> CAP-1).\n"
            "Carried as `spec-pyforge-steward` CAP-1..CAP-2 (CAP-1 -> CAP-2, CAP-2 -> CAP-1) once it lands.\n"
            "Re-keyed also (CAP-2 ->\nCAP-1, CAP-1 -> CAP-2) after the wrap.",
        ),
    )
    return root


@pytest.fixture(scope="module")
def declared_template(tmp_path_factory: pytest.TempPathFactory) -> tuple[Path, Path, subprocess.CompletedProcess[str]]:
    base = tmp_path_factory.mktemp("declared")
    before = build_declared(base / "before")
    root = base / "root"
    shutil.copytree(before, root)
    return before, root, run(FOLD, root)


@pytest.fixture
def declared(declared_template, tmp_path: Path) -> tuple[Path, Path]:
    before, root, proc = declared_template
    assert proc.returncode == 0, proc.stderr
    copy = tmp_path / "root"
    shutil.copytree(root, copy)
    return before, copy


def test_a_plan_declaring_a_table_spec_reads_an_unmarked_bare_id_as_that_specs_and_lists_one_it_does_not_define(
    declared,
) -> None:
    _before, root = declared
    plan_text = text(root, f"{STEWARD}/tickets/epic-keys/tickets/story-the-unify-story-plan.md")
    assert "The chrome UNIFY-CAP-1 renders once; a number it does not define, CAP-7, stays as written." in plan_text
    record = text(root, f"{PROGRAM}/migration-v6-v7/fold-v6-v7.md")
    assert "story-the-unify-story-plan.md` CAP-7: the plan's Spec defines no such number" in record
    # the plan that declares the station's own Spec keeps the station's reading
    scan = text(root, f"{STEWARD}/tickets/epic-keys/tickets/story-the-scan-story-plan.md")
    assert (
        "The scan cites CAP-1 of spec-warden-scan." in scan
    )  # no table Spec to read it as: listed, never the station's


def test_an_id_a_re_key_leaves_reads_the_declared_spec_or_stays_as_written_and_is_listed(declared) -> None:
    _before, root = declared
    unify = text(root, f"{STEWARD}/tickets/epic-keys/tickets/story-the-unify-story-plan.md")
    assert "The chrome was re-keyed (UNIFY-CAP-1 -> STEWRD-CAP-2)." in unify
    rekey_path = f"{STEWARD}/tickets/epic-keys/tickets/story-the-rekey-story-plan.md"
    # the id an arrow points at is the station's; each left-hand id stays as written, also after a `(` that follows a
    # qualified list and after a comma that follows an arrow's target, and a repair of the folded tree leaves it
    for repaired in (False, True):
        if repaired:
            assert run(FOLD, root, "--repair").returncode == 0
        rekey = text(root, rekey_path)
        assert "Re-keyed (CAP-1 -> STEWRD-CAP-2, CAP-2 -> STEWRD-CAP-1)." in rekey, repaired
        assert (
            "Carried as `spec-pyforge-steward` STEWRD-CAP-1..STEWRD-CAP-2 (CAP-1 -> STEWRD-CAP-2, CAP-2 -> STEWRD-CAP-1) once it lands."
            in rekey
        ), repaired
        # the arrow is on the line before: the list the line opens is the station's, and the left-hand id the list
        # carries on (`CAP-1, CAP-1 -> `) stays as written all the same
        assert "Re-keyed also (CAP-2 ->\nSTEWRD-CAP-1, CAP-1 -> STEWRD-CAP-2) after the wrap." in rekey, repaired
    record = text(root, f"{PROGRAM}/migration-v6-v7/fold-v6-v7.md")
    why = "an id a re-key leaves names an absorbed Spec's number, and its plan names no such Spec"
    for n in (1, 2):
        assert f"story-the-rekey-story-plan.md` CAP-{n}: {why}" in record


def test_the_check_reads_a_declared_plan_and_a_re_key_by_the_same_rules(declared) -> None:
    before, root = declared
    assert check(before, root).returncode == 0, check(before, root).stderr
    path = root / STEWARD / "tickets/epic-keys/tickets/story-the-unify-story-plan.md"
    path.write_text(
        path.read_text(encoding="utf-8").replace("The chrome UNIFY-CAP-1", "The chrome STEWRD-CAP-1"), encoding="utf-8"
    )
    found = findings(check(before, root))
    assert any(
        "bare CAP-1 reads STEWRD-CAP-1; the reading its file permits is the plan's Spec's (UNIFY-CAP-1)" in f
        for f in found
    ), found
    path = root / STEWARD / "tickets/epic-keys/tickets/story-the-rekey-story-plan.md"
    path.write_text(
        path.read_text(encoding="utf-8").replace("Re-keyed (CAP-1 ->", "Re-keyed (STEWRD-CAP-1 ->"), encoding="utf-8"
    )
    found = findings(check(before, root))
    assert any(
        "bare CAP-1 reads STEWRD-CAP-1; the reading its file permits is none: it names the number an absorbed Spec "
        "gave it, and its plan names no such Spec" in f
        for f in found
    ), found


# --------------------------------------------------------------------------------------------- a refusal writes nothing


def tree(base: Path) -> dict[str, bytes]:
    return {
        p.relative_to(base).as_posix(): p.read_bytes()
        for p in sorted(base.rglob("*"))
        if p.is_file() and "__pycache__" not in p.parts
    }


@pytest.mark.parametrize(
    ("plant", "why"),
    [
        (lambda t: t.replace("## Capabilities", "## Capability list"), "has no `## Capabilities` section"),
        (lambda t: t + "- **CAP-2 — a second CAP-2.**\n  - **intent:** two.\n  - **success:** two.\n", "refused"),
    ],
    ids=["heading", "duplicate-number"],
)
def test_a_refusal_in_the_last_initiative_leaves_the_tree_as_it_was(plant, why: str, tmp_path: Path) -> None:
    root = build(tmp_path / "root")
    spec = root / WARDEN / "spec-pyforge-warden/SPEC.md"
    spec.write_text(plant(spec.read_text(encoding="utf-8")), encoding="utf-8")
    held = tree(root)
    proc = run(FOLD, root)
    assert proc.returncode == 1 and why in proc.stderr, proc.stderr
    assert tree(root) == held


STUB = '''"""upstream's fold, its --fold-specs run replaced by a report the case names."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from migrate_v6_real import *  # noqa: F403

if __name__ == "__main__":
    print(json.dumps({"folded": [{"ids": IDS}], "problems": []}))
'''


@pytest.mark.parametrize(
    ("ids", "why"),
    [
        (
            {"CAP-1": "R2", "CAP-2": "R3"},
            "warden spec-pyforge-warden: the ticket holds 1 requirement lines after the fold, not 3",
        ),
        ({}, "warden spec-pyforge-warden: the fold gave CAP-1 (CAP) no requirement"),
    ],
    ids=["ticket-short", "no-requirement"],
)
def test_an_upstream_fold_that_writes_too_few_requirement_lines_is_refused(ids: dict, why: str, tmp_path: Path) -> None:
    root = build(tmp_path / "root")
    scripts = root / ".agents/skills/bmad/scripts"
    (scripts / "migrate_v6.py").rename(scripts / "migrate_v6_real.py")
    (scripts / "migrate_v6.py").write_text(STUB.replace("IDS", repr(ids)), encoding="utf-8")
    held = tree(root)
    proc = run(FOLD, root, "--station", "warden")
    assert proc.returncode == 1 and f"refused: {why}" in proc.stderr, proc.stderr
    assert tree(root) == held


# --------------------------------------------------------------------------------------------- the check option


def test_the_check_option_passes_the_store_before_the_fold_through_and_needs_it(folded) -> None:
    before, root = folded
    proc = run(FOLD, root, "--check", "--before", str(before))
    assert proc.returncode == 0, proc.stderr
    assert json.loads(proc.stdout)["findings"] == 0
    bare = run(FOLD, root, "--check")
    assert bare.returncode == 2
    assert "--check needs --before" in bare.stderr


# --------------------------------------------------------------------------------------------- planted defects the check finds


def plant(root: Path, rel: str, old: str, new: str) -> None:
    path = root / rel
    held = path.read_text(encoding="utf-8")
    assert old in held
    path.write_text(held.replace(old, new), encoding="utf-8")


def test_a_planted_changed_number_in_a_glued_range_fails(folded) -> None:
    before, root = folded
    plant(root, f"{WARDEN}/tickets/epic-history/tickets/story-the-one-story-plan.md", "CAP-1-CAP-2", "CAP-1-CAP-3")
    assert (
        "FINDING warden initiative-pyforge-warden/tickets/epic-history/tickets/story-the-one-story-plan.md:10: the "
        "line's words differ from before the fold, beyond its ids and paths" in findings(check(before, root))
    )


def test_a_planted_changed_word_of_a_requirement_fails(folded) -> None:
    before, root = folded
    plant(root, f"{STEWARD}/initiative-pyforge-steward.md", "rotates keys with one verb", "rotates keys with two verbs")
    assert any(
        f.startswith("FINDING steward STEWRD-CAP-1: its intent or success words on the requirement line differ")
        for f in findings(check(before, root))
    )


def test_a_planted_changed_word_of_a_sub_entry_fails(folded) -> None:
    before, root = folded
    plant(
        root,
        f"{STEWARD}/initiative-pyforge-steward.md",
        "[constraints] never two rows",
        "[constraints] never three rows",
    )
    assert any(
        f.startswith("FINDING steward STEWRD-CAP-2: a sub-entry's words on the requirement line differ")
        for f in findings(check(before, root))
    )


def test_a_planted_removed_memlog_line_fails(folded) -> None:
    before, root = folded
    plant(root, f"{STEWARD}/.memlog.md", "- (event 2026-09-01) seeded; spec-pyforge-steward CAP-1.\n", "")
    assert (
        "FINDING steward .memlog.md: 1 memlog line(s) held before the fold are gone: - (event 2026-09-01) seeded; "
        "spec-pyforge-steward CAP-1." in findings(check(before, root))
    )


def test_a_planted_edit_of_a_companion_fails(folded) -> None:
    before, root = folded
    plant(root, f"{WARDEN}/contract.md", "reads the manifest", "reads the lockfile")
    assert (
        "FINDING warden initiative-pyforge-warden/contract.md:3: the line's words differ from before the fold, beyond "
        "its ids and paths" in findings(check(before, root))
    )


# --------------------------------------------------------------------------------------------- judgments each case holds


def test_a_sub_entry_is_carried_on_its_requirement_line_after_the_success_text(folded) -> None:
    _before, root = folded
    lines = text(root, f"{STEWARD}/initiative-pyforge-steward.md").splitlines()
    line = next(ln for ln in lines if ln.startswith("- STEWRD-CAP-2: "))
    assert line.endswith(
        "Success: a row is read back. See spec-pyforge-warden WARDEN-CAP-1 and WARDEN-CAP-2. [constraints] never two rows."
    )


def test_an_html_comment_marker_in_a_capability_is_written_escaped_and_the_archive_keeps_it(folded) -> None:
    _before, root = folded
    line = next(
        ln
        for ln in text(root, f"{WARDEN}/initiative-pyforge-warden.md").splitlines()
        if ln.startswith("- WARDEN-CAP-1: ")
    )
    assert "an inline `&lt;!--` in it is text" in line
    assert "an inline `<!--` in it is text" in text(root, f"{WARDEN}/archive-v6/specs/spec-pyforge-warden/SPEC.md")


def test_a_citation_of_a_number_its_spec_does_not_define_and_an_owner_files_unknown_id_are_listed(folded) -> None:
    _before, root = folded
    record = text(root, f"{PROGRAM}/migration-v6-v7/fold-v6-v7.md")
    assert (
        "`initiative-pyforge-steward/tickets/epic-keys/tickets/story-the-one-story-plan.md` CAP-2: "
        "pyforge-unifying-strategy/CAP defines no such number" in record
    )
    assert (
        "`initiative-pyforge-warden/spec-pyforge-warden/contract.md` CAP-8: its Spec defines no such number" in record
    )
    assert "CAP-8 is no capability of warden's." in text(root, f"{WARDEN}/contract.md")


def test_a_glued_range_stays_as_written(folded) -> None:
    _before, root = folded
    plan_text = text(root, f"{WARDEN}/tickets/epic-history/tickets/story-the-one-story-plan.md")
    assert "The range CAP-1-CAP-2 is glued and stays as written." in plan_text


def test_the_homes_file_names_where_each_folded_spec_file_went(folded) -> None:
    _before, root = folded
    assert text(root, f"{PROGRAM}/migration-v6-v7/homes-pyforge-steward.tsv").splitlines()[1:] == [
        "specs/spec-pyforge-steward/SPEC.md\tarchive-v6/specs/spec-pyforge-steward/SPEC.md",
        "specs/spec-pyforge-steward/.memlog.md\t.memlog.md",
        "specs/spec-pyforge-steward/contract.md\tpyforge-steward/contract.md",
        "epics.md\tarchive-v6/epics.md",
    ]


def test_the_fold_order_the_script_holds_is_the_order_judgment_f02_states() -> None:
    data = tomllib.loads(JUDGMENTS.read_text(encoding="utf-8"))
    stated = next(j["text"] for j in data["fold_judgment"] if j["id"] == "F02").split(": ", 1)[1].rstrip(".")
    for group in stated.split("; "):
        station, *rest = [w.strip() for w in group.split(",")]
        held = F.FOLD_ORDER[station]
        assert [h.removeprefix("spec-").removeprefix("pyforge-") for h in held] == [station, *rest], (station, held)


def test_a_partial_run_keeps_the_map_rows_of_the_stations_it_does_not_fold(folded_template, tmp_path: Path) -> None:
    before, root, _proc = folded_template
    part = tmp_path / "part"
    shutil.copytree(before, part)
    assert run(FOLD, part, "--station", "steward").returncode == 0
    assert run(FOLD, part, "--station", "warden").returncode == 0
    assert text(part, "docs/foundry/capability-id-map.yaml") == text(root, "docs/foundry/capability-id-map.yaml")


# --------------------------------------------------------------------------------------------- the repair of a folded tree


def plant_late(root: Path) -> dict[str, str]:
    """Late v6-form citations and stale paths written into a folded tree, as a Story landing after the fold would;
    and the places the repair leaves alone."""
    steward_plan = f"{STEWARD}/tickets/epic-keys/tickets/story-the-one-story-plan.md"
    plant(
        root, steward_plan, "spec-pyforge-steward STEWRD-CAP-1 and STEWRD-CAP-2", "spec-pyforge-steward CAP-1 and CAP-2"
    )
    plant(
        root,
        steward_plan,
        f"`{STEWARD}/pyforge-unifying-strategy/modes.md`",
        f"`{STEWARD}/spec-pyforge-steward/contract.md`",
    )
    plant(
        root,
        f"{STEWARD}/pyforge-unifying-strategy/contract.md",
        "`../pyforge-steward/contract.md`",
        "`../spec-pyforge-steward/.memlog.md`",
    )
    warden_plan = f"{WARDEN}/tickets/epic-history/tickets/story-the-one-story-plan.md"
    plant(
        root,
        warden_plan,
        "bare WARDEN-CAP-2 is the offline gate; bare WARDEN-CAP-1",
        "bare CAP-7 is the offline gate; bare CAP-1",
    )
    plant(
        root,
        f"{STEWARD}/tickets/epic-keys/epic-keys.md",
        "A fixture epic.",
        "A fixture epic of `../../spec-pyforge-steward/`.",
    )
    old = f"{PROGRAM}/tickets/initiative-pyforge-steward/spec-pyforge-steward"
    write(
        root,
        f"{STEWARD}/deferred-work-ledger.md",
        f"# deferred work\n\n- id: DW-1\n  summary: spec-pyforge-steward CAP-1 is late\n  evidence: `{old}/contract.md`\n"
        f"  location: {old}/contract.md:3\n  sealed: {old}/.memlog.md\n",
    )
    write(
        root,
        f"{STEWARD}/marshal-policy.toml",
        f'"1" = [  # spec-pyforge-steward CAP-1\n  "{old}/.memlog.md",\n  "{old}/**",\n]\n',
    )
    homes = root / PROGRAM / "migration-v6-v7/homes-pyforge-steward.tsv"
    # a PRD the conversion moved one folder deeper, with relative paths written from where it stood under v6
    homes.write_text(
        homes.read_text(encoding="utf-8")
        + "PRD.md\tprd-pyforge-steward/prd-pyforge-steward.md\nbriefs/b.md\tbrief-b/brief-b.md\n",
        encoding="utf-8",
    )
    write(root, f"{STEWARD}/brief-b/brief-b.md", "# brief\n")
    write(root, "docs/x.md", "# x\n")
    write(
        root,
        f"{STEWARD}/prd-pyforge-steward/prd-pyforge-steward.md",
        "# PRD\n\nSee `./briefs/b.md#x`, ../../../../docs/x.md and ../gone.md.\n",
    )
    return {"old": old}


def test_the_repair_rewrites_late_citations_and_stale_paths_and_leaves_the_rest(folded) -> None:
    before, root = folded
    old = plant_late(root)["old"]
    archived = (root / STEWARD / "archive-v6/specs/spec-pyforge-steward/SPEC.md").read_bytes()
    proc = run(FOLD, root, "--repair")
    assert proc.returncode == 0, proc.stderr
    report = json.loads(proc.stdout)
    steward_plan = text(root, f"{STEWARD}/tickets/epic-keys/tickets/story-the-one-story-plan.md")
    assert "spec-pyforge-steward STEWRD-CAP-1 and STEWRD-CAP-2" in steward_plan
    assert f"`{STEWARD}/pyforge-steward/contract.md`" in steward_plan
    assert "`../.memlog.md`" in text(root, f"{STEWARD}/pyforge-unifying-strategy/contract.md")
    warden_plan = text(root, f"{WARDEN}/tickets/epic-history/tickets/story-the-one-story-plan.md")
    assert "bare CAP-7 is the offline gate; bare WARDEN-CAP-1 reads the manifest" in warden_plan
    ledger = text(root, f"{STEWARD}/deferred-work-ledger.md")
    assert "summary: spec-pyforge-steward CAP-1 is late" in ledger  # a deferral ledger's ids are verbatim
    assert f"evidence: `{STEWARD}/pyforge-steward/contract.md`" in ledger
    assert f"location: {old}/contract.md:3" in ledger and f"sealed: {old}/.memlog.md" in ledger
    policy = text(root, f"{STEWARD}/marshal-policy.toml")
    assert (
        f'"{STEWARD}/.memlog.md",' in policy and f'"{old}/**",' in policy and "# spec-pyforge-steward CAP-1" in policy
    )
    assert "A fixture epic of `../../spec-pyforge-steward/`." in text(root, f"{STEWARD}/tickets/epic-keys/epic-keys.md")
    assert (root / STEWARD / "archive-v6/specs/spec-pyforge-steward/SPEC.md").read_bytes() == archived
    left = "\n".join(report["left_items"])
    assert "story-the-one-story-plan.md:9 CAP-7: a bare id of a plan its station's Spec does not define" in left
    assert f"marshal-policy.toml:3 {old}/**: a glob over a folded Spec's folder" in left
    assert "epic-keys.md:17 ../../spec-pyforge-steward/: a folded Spec's folder whose files went to two places" in left
    # the PRD stood at the planning folder's root under v6, four steps below the repo's root
    prd = text(root, f"{STEWARD}/prd-pyforge-steward/prd-pyforge-steward.md")
    assert "See `../brief-b/brief-b.md#x`, ../../../../../docs/x.md and ../gone.md." in prd
    assert report["changed_by_kind"] == {"citation": 2, "path": 4, "relative path": 1}
    assert check(before, root).returncode == 0, check(before, root).stderr


def test_a_second_repair_changes_nothing(folded) -> None:
    _before, root = folded
    plant_late(root)
    assert run(FOLD, root, "--repair").returncode == 0
    held = tree(root)
    again = run(FOLD, root, "--repair")
    assert again.returncode == 0 and json.loads(again.stdout)["changed"] == 0
    assert tree(root) == held


def drop_fold_exemption(root: Path) -> str:
    """The steward ticket as a tree folded before the key was kept holds it; returns the ticket as the fold writes it."""
    path = root / STEWARD / "initiative-pyforge-steward.md"
    held = path.read_text(encoding="utf-8")
    stripped = re.sub(r"(?m)^fold-exemption:\n(?:  .*\n)+", "", held)
    assert stripped != held
    path.write_text(stripped, encoding="utf-8")
    return held


def test_the_repair_writes_fold_exemption_onto_a_folded_tree_and_a_rerun_changes_nothing(folded) -> None:
    before, root = folded
    ticket_rel = f"{STEWARD}/initiative-pyforge-steward.md"
    held = drop_fold_exemption(root)
    proc = run(FOLD, root, "--repair")
    assert proc.returncode == 0, proc.stderr
    report = json.loads(proc.stdout)
    assert text(root, ticket_rel) == held
    assert report["changed_by_kind"] == {"frontmatter": 1}
    line = held.split("\n").index("fold-exemption:") + 1
    assert report["changes"] == [
        f"{ticket_rel}:{line} frontmatter: fold-exemption pyforge-unifying-strategy: no entry -> governance"
    ]
    assert check(before, root).returncode == 0, check(before, root).stderr
    after = tree(root)
    again = run(FOLD, root, "--repair")
    assert again.returncode == 0 and json.loads(again.stdout)["changed"] == 0
    assert tree(root) == after


def test_the_repair_gives_a_spec_without_the_key_no_entry_and_leaves_an_entry_the_ticket_holds(folded) -> None:
    _before, root = folded
    ticket_rel = f"{STEWARD}/initiative-pyforge-steward.md"
    path = root / ticket_rel
    held = path.read_text(encoding="utf-8")
    path.write_text(
        held.replace("pyforge-unifying-strategy: governance", "pyforge-unifying-strategy: different-owner"),
        encoding="utf-8",
    )
    assert run(FOLD, root, "--repair").returncode == 0
    meta = front(root, ticket_rel)
    assert meta["fold-exemption"] == {"pyforge-unifying-strategy": "different-owner"}
    assert "fold-exemption" not in front(root, f"{WARDEN}/initiative-pyforge-warden.md")


def test_the_repair_writes_back_a_map_marker_the_archived_spec_marks_first_and_a_rerun_changes_nothing(folded) -> None:
    _before, root = folded
    path = root / "docs/foundry/capability-id-map.yaml"
    held = path.read_text(encoding="utf-8")
    assert held.count('marker: "(shipped 2026-09-02)"') == 1
    path.write_text(
        held.replace('marker: "(shipped 2026-09-02)"', 'marker: "(amended 2026-11-10: a later remark)"'),
        encoding="utf-8",
    )
    proc = run(FOLD, root, "--repair")
    assert proc.returncode == 0, proc.stderr
    report = json.loads(proc.stdout)
    assert path.read_text(encoding="utf-8") == held
    assert report["changed_by_kind"] == {"marker": 1}
    line = held.split("\n").index('    marker: "(shipped 2026-09-02)"') + 1
    assert [c for c in report["changes"] if " marker: " in c] == [
        f"docs/foundry/capability-id-map.yaml:{line} "
        'marker: STEWRD-CAP-2 "(amended 2026-11-10: a later remark)" -> "(shipped 2026-09-02)"'
    ]
    again = run(FOLD, root, "--repair")
    assert again.returncode == 0 and json.loads(again.stdout)["changed"] == 0
    assert path.read_text(encoding="utf-8") == held


def test_a_companion_outside_the_store_is_typed_and_written_from_the_project_root(tmp_path: Path) -> None:
    root = build(tmp_path / "root")
    write(root, "docs/notes/test-charter.md", "# test charter\n")
    spec = root / WARDEN / "spec-pyforge-warden/SPEC.md"
    spec.write_text(
        spec.read_text(encoding="utf-8").replace(
            "companions: [contract.md]", "companions: [contract.md, docs/notes/test-charter.md]"
        ),
        encoding="utf-8",
    )
    proc = run(FOLD, root, "--station", "warden")
    assert proc.returncode == 0, proc.stderr
    ticket = text(root, f"{WARDEN}/initiative-pyforge-warden.md")
    assert "- test — docs/notes/test-charter.md" in ticket.splitlines()
    assert "docs/notes/test-charter.md]" in next(ln for ln in ticket.splitlines() if ln.startswith("companions:"))


def test_the_check_reads_upstreams_join_and_a_path_it_points_at_the_ticket_as_the_fold_writes_them(
    tmp_path: Path,
) -> None:
    before = build(tmp_path / "before")
    spec = before / WARDEN / "spec-pyforge-warden/SPEC.md"
    spec.write_text(
        spec.read_text(encoding="utf-8").replace(
            "  - **intent:** The gate needs no network.",
            "  - **intent:** The gate needs no network (as `spec-pyforge-warden/SPEC.md` says)",
        ),
        encoding="utf-8",
    )
    write(before, f"{WARDEN}/notes.md", "# notes\n\nThe verbs are listed in spec-pyforge-warden/contract.md.\n")
    root = tmp_path / "root"
    shutil.copytree(before, root)
    assert run(FOLD, root).returncode == 0
    line = next(
        ln
        for ln in text(root, f"{WARDEN}/initiative-pyforge-warden.md").splitlines()
        if ln.startswith("- WARDEN-CAP-2: ")
    )
    # upstream's join adds a stop after the parenthesis, and the fold names the Spec's file anew
    assert (
        line.endswith(" says). Success: a scan with no network exits 0.")
        and "`spec-pyforge-warden/SPEC.md`" not in line
    )
    assert "listed in contract.md." in text(root, f"{WARDEN}/notes.md")
    proc = check(before, root)
    assert proc.returncode == 0, proc.stderr


def test_a_repair_right_after_the_fold_changes_nothing_the_fold_listed_or_carried(tmp_path: Path) -> None:
    root = build(tmp_path / "root")
    spec = root / STEWARD / "spec-pyforge-steward/SPEC.md"
    spec.write_text(
        spec.read_text(encoding="utf-8").replace(
            "    rotation clock not exercised.",
            "    rotation clock not exercised (spec-pyforge-warden:CAP-1 reads it).",
        ),
        encoding="utf-8",
    )
    moved = f"{WARDEN}/tickets/epic-history/tickets/story-moved-plan.md"
    write(
        root,
        moved,
        "---\ntype: chore\nticket: 3\nstatus: done\n---\n\n# moved\n\nMoved: CAP-2 (← CAP-1, its first number).\n",
    )
    assert run(FOLD, root).returncode == 0
    # the fold carries a `verified:` entry raw, and lists a provenance remark's id
    assert (
        "    rotation clock not exercised (spec-pyforge-warden:CAP-1 reads it)."
        in text(root, f"{STEWARD}/initiative-pyforge-steward.md").splitlines()
    )
    assert "Moved: WARDEN-CAP-2 (← CAP-1, its first number)." in text(root, moved)
    held = tree(root)
    proc = run(FOLD, root, "--repair")
    assert proc.returncode == 0, proc.stderr
    report = json.loads(proc.stdout)
    assert report["changed"] == 0, report["changes"]
    assert "story-moved-plan.md:9 CAP-1: the fold listed it" in "\n".join(report["left_items"])
    assert tree(root) == held


# --------------------------------------------------------------------------------------------- a capability minted after the fold
# steward Story 167.1 (STEWRD-CAP-201; operator ruling 2026-12-19 (ej)): `--append-row` appends the map row of a
# capability whose line was written on its initiative ticket after the fold, so its id resolves.

ID_MAP = "docs/foundry/capability-id-map.yaml"
STEWARD_TICKET = f"{STEWARD}/initiative-pyforge-steward.md"
WARDEN_TICKET = f"{WARDEN}/initiative-pyforge-warden.md"


def mint(root: Path, rel: str, after: str, line: str) -> None:
    """A capability line minted after the fold, written under the requirement line of `after`."""
    path = root / rel
    lines = path.read_text(encoding="utf-8").split("\n")
    at = next(i for i, held in enumerate(lines) if held.startswith(f"- {after}: "))
    lines.insert(at + 1, line)
    path.write_text("\n".join(lines), encoding="utf-8")


def row_block(text: str, rid: str) -> str:
    """The lines of the map's row `rid` as the file holds them."""
    lines = text.split("\n")
    start = lines.index(f'  - id: "{rid}"')
    end = next(i for i in range(start + 1, len(lines)) if not lines[i].startswith("    "))
    return "\n".join(lines[start:end]) + "\n"


def test_append_row_writes_each_rows_after_its_prefix_and_no_other_byte(folded) -> None:
    _before, root = folded
    mint(root, WARDEN_TICKET, "WARDEN-CAP-2", "- WARDEN-CAP-3: The gate shall read a lock file (ready 2026-12-01).")
    mint(root, STEWARD_TICKET, "STEWRD-CAP-2", "- STEWRD-CAP-3: Steward shall keep one key per host.")
    held = text(root, ID_MAP)
    proc = run(FOLD, root, "--append-row", "WARDEN-CAP-3", "--append-row", "STEWRD-CAP-3")
    assert proc.returncode == 0, proc.stderr
    after = text(root, ID_MAP)
    assert [r["id"] for r in yaml.safe_load(after)["capabilities"]] == [
        "STEWRD-CAP-1",
        "STEWRD-CAP-2",
        "STEWRD-CAP-3",
        "UNIFY-CAP-1",
        "PLTFRM-CAP-1",
        "ACCEL-CAP-1",
        "WARDEN-CAP-1",
        "WARDEN-CAP-2",
        "WARDEN-CAP-3",
    ]
    # the map differs from before by the two rows alone
    assert after.replace(row_block(after, "STEWRD-CAP-3"), "").replace(row_block(after, "WARDEN-CAP-3"), "") == held
    assert json.loads(proc.stdout)["appended"] == ["WARDEN-CAP-3", "STEWRD-CAP-3"]


def test_an_appended_row_takes_the_fold_rows_forms_and_its_lines_marker_or_todays_ready(folded) -> None:
    _before, root = folded
    mint(root, WARDEN_TICKET, "WARDEN-CAP-2", "- WARDEN-CAP-3: The gate shall read a lock file (ready 2026-12-01).")
    mint(root, STEWARD_TICKET, "STEWRD-CAP-2", "- STEWRD-CAP-3: Steward shall keep one key per host.")
    proc = run(FOLD, root, "--append-row", "WARDEN-CAP-3", "--append-row", "STEWRD-CAP-3")
    assert proc.returncode == 0, proc.stderr
    by_id = {r["id"]: r for r in yaml.safe_load(text(root, ID_MAP))["capabilities"]}
    assert by_id["STEWRD-CAP-3"] == {
        "id": "STEWRD-CAP-3",
        "spec": "pyforge-steward",
        "n": "3",
        "initiative": "initiative-pyforge-steward",
        "ledger": "pyforge-steward:CAP-3",
        "cited_as": ["spec-pyforge-steward CAP-3", "spec-pyforge-steward:CAP-3", "pyforge-steward:CAP-3"],
        "handle": "Steward shall keep one key per host.",
        "marker": f"(ready {datetime.date.today().isoformat()})",
        "provenance": "",
    }
    # the line's own status marker is the row's, and leaves the handle
    assert (by_id["WARDEN-CAP-3"]["handle"], by_id["WARDEN-CAP-3"]["marker"]) == (
        "The gate shall read a lock file.",
        "(ready 2026-12-01)",
    )
    assert by_id["WARDEN-CAP-3"]["ledger"] == "pyforge-warden:CAP-3"


def test_an_appended_row_whose_prefix_has_no_row_goes_after_the_last_row_of_its_initiative(folded) -> None:
    """The fallback of the insert position: CUTOVR is a prefix of the steward initiative with no row of its own, so
    its row follows the last row of the initiative (ACCEL-CAP-1) and stays ahead of the warden initiative's rows."""
    _before, root = folded
    mint(root, STEWARD_TICKET, "STEWRD-CAP-2", "- CUTOVR-CAP-1: The cutover shall keep one row per capability.")
    held = text(root, ID_MAP)
    proc = run(FOLD, root, "--append-row", "CUTOVR-CAP-1")
    assert proc.returncode == 0, proc.stderr
    after = text(root, ID_MAP)
    assert [r["id"] for r in yaml.safe_load(after)["capabilities"]] == [
        "STEWRD-CAP-1",
        "STEWRD-CAP-2",
        "UNIFY-CAP-1",
        "PLTFRM-CAP-1",
        "ACCEL-CAP-1",
        "CUTOVR-CAP-1",
        "WARDEN-CAP-1",
        "WARDEN-CAP-2",
    ]
    assert after.replace(row_block(after, "CUTOVR-CAP-1"), "") == held


def test_an_appended_row_whose_prefix_and_initiative_have_no_row_goes_last(folded) -> None:
    """The last fallback: no row of the prefix and none of its initiative, so the row ends the map."""
    _before, root = folded
    atlas = root / PROGRAM / "tickets" / "initiative-pyforge-atlas"
    atlas.mkdir()
    (atlas / "initiative-pyforge-atlas.md").write_text(
        "---\ntype: initiative\ntitle: pyforge-atlas\nparent: program-pyforge\n---\n\n# pyforge-atlas\n\n"
        "## Requirements\n\n- ATLAS-CAP-1: Atlas shall keep one row per pipeline.\n",
        encoding="utf-8",
    )
    held = text(root, ID_MAP)
    proc = run(FOLD, root, "--append-row", "ATLAS-CAP-1")
    assert proc.returncode == 0, proc.stderr
    after = text(root, ID_MAP)
    assert [r["id"] for r in yaml.safe_load(after)["capabilities"]][-2:] == ["WARDEN-CAP-2", "ATLAS-CAP-1"]
    assert after.replace(row_block(after, "ATLAS-CAP-1"), "") == held


@pytest.mark.parametrize(
    ("rid", "why"),
    [
        ("WARDEN-CAP-2", "already has a row"),
        ("WARDEN-CAP-9", "holds no capability line"),
        ("NOPE-CAP-1", "has no prefix"),
        ("WARDEN-REQ-1", "is not a capability id"),
    ],
    ids=["has-a-row", "no-line", "unknown-prefix", "not-a-capability-id"],
)
def test_append_row_refuses_and_leaves_the_tree_as_it_was(folded, rid: str, why: str) -> None:
    _before, root = folded
    held = tree(root)
    proc = run(FOLD, root, "--append-row", rid)
    assert proc.returncode == 1 and rid in proc.stderr and why in proc.stderr, proc.stderr
    assert tree(root) == held


@pytest.mark.parametrize("second", ["WARDEN-CAP-9", "WARDEN-CAP-3"], ids=["refused", "named-twice"])
def test_one_refused_id_writes_no_row_for_the_others(folded, second: str) -> None:
    _before, root = folded
    mint(root, WARDEN_TICKET, "WARDEN-CAP-2", "- WARDEN-CAP-3: The gate shall read a lock file.")
    held = tree(root)
    proc = run(FOLD, root, "--append-row", "WARDEN-CAP-3", "--append-row", second)
    assert proc.returncode == 1 and second in proc.stderr, proc.stderr
    assert tree(root) == held


@pytest.mark.parametrize("other", ["--repair", "--check"])
def test_append_row_with_another_mode_is_a_usage_error(folded, other: str) -> None:
    before, root = folded
    held = tree(root)
    extra = ["--before", str(before)] if other == "--check" else []
    proc = run(FOLD, root, "--append-row", "WARDEN-CAP-2", other, *extra)
    assert proc.returncode == 2 and "--append-row: not allowed with" in proc.stderr, proc.stderr
    assert tree(root) == held


# --------------------------------------------------------------- a capability's marker moves to shipped (Story 179.1)


def set_marker(root: Path, rid: str, marker: str) -> None:
    """The marker of the map's row `rid`, written by hand; no other byte moves."""
    held = text(root, ID_MAP)
    block = row_block(held, rid)
    write(root, ID_MAP, held.replace(block, re.sub(r"(?m)^    marker: .*$", f"    marker: {F.q(marker)}", block)))


def marker_of(root: Path, rid: str) -> str:
    return {r["id"]: r["marker"] for r in yaml.safe_load(text(root, ID_MAP))["capabilities"]}[rid]


def set_status(root: Path, initiative: str, status: str) -> None:
    """The status of the one plan of the initiative's one epic, which reads `done` as the fixture writes it."""
    (path,) = (root / initiative / "tickets").rglob("*-plan.md")
    held = path.read_text(encoding="utf-8")
    assert held.count("\nstatus: ") == 1
    path.write_text(re.sub(r"(?m)^status: .*$", f"status: {status}", held), encoding="utf-8")


def today() -> str:
    return datetime.date.today().isoformat()


def test_ship_writes_the_shipped_marker_with_the_text_after_the_date_and_no_other_byte(folded) -> None:
    # STEWRD-CAP-1 is covered by steward's one entry and by warden's, WARDEN-CAP-1 by warden's; each reads done
    _before, root = folded
    set_marker(root, "STEWRD-CAP-1", "(ready 2026-09-01; amended 2026-10-02 (Story 1.1); superseded by CAP-2)")
    set_marker(root, "WARDEN-CAP-1", "(ready 2026-08-01)")
    held = text(root, ID_MAP)
    proc = run(FOLD, root, "--ship", "STEWRD-CAP-1", "--ship", "WARDEN-CAP-1")
    assert proc.returncode == 0, proc.stderr
    assert json.loads(proc.stdout) == {"shipped": ["STEWRD-CAP-1", "WARDEN-CAP-1"]}
    assert (
        marker_of(root, "STEWRD-CAP-1") == f"(shipped {today()}; amended 2026-10-02 (Story 1.1); superseded by CAP-2)"
    )
    assert marker_of(root, "WARDEN-CAP-1") == f"(shipped {today()})"
    # the map differs from before by the two marker lines alone
    want = held.replace("(ready 2026-09-01; amended", f"(shipped {today()}; amended")
    assert text(root, ID_MAP) == want.replace("(ready 2026-08-01)", f"(shipped {today()})")


@pytest.mark.parametrize(
    ("rid", "marker", "why"),
    [
        ("WARDEN-CAP-9", None, "has no row"),
        ("WARDEN-CAP-2", "(ready 2026-08-02)", "no Story of the live ticket tree covers it"),
        ("WARDEN-CAP-1", "(shipped 2026-08-01)", "reads shipped"),
        ("WARDEN-CAP-1", "(retired 2026-12-23: gone)", "reads retired"),
        ("WARDEN-CAP-1", "", "carries no marker"),
        ("WARDEN-CAP-1", "(ready 2026-08-01; not met: a clause, DW-warden-1)", "not met"),
        ("WARDEN-CAP-1", "(ready 2026-08-01; operator act open, DW-warden-1)", "operator act open"),
    ],
    ids=["no-row", "no-story", "shipped", "retired", "no-marker", "not-met", "operator-act"],
)
def test_ship_refuses_and_leaves_the_tree_as_it_was(folded, rid: str, marker: str | None, why: str) -> None:
    _before, root = folded
    if marker is not None:
        set_marker(root, rid, marker)
    held = tree(root)
    proc = run(FOLD, root, "--ship", rid)
    assert proc.returncode == 1 and f"{rid}: " in proc.stderr and why in proc.stderr, proc.stderr
    assert tree(root) == held


@pytest.mark.parametrize("status", ["built", "in-review", "blocked", "dropped"])
def test_ship_refuses_a_capability_with_a_covering_story_that_does_not_read_done(folded, status: str) -> None:
    _before, root = folded
    set_marker(root, "WARDEN-CAP-1", "(ready 2026-08-01)")
    set_status(root, WARDEN, status)
    held = tree(root)
    proc = run(FOLD, root, "--ship", "WARDEN-CAP-1")
    assert proc.returncode == 1 and f"WARDEN-CAP-1: covering Story not done: warden 1.1 ({status})" in proc.stderr
    assert tree(root) == held


def test_ship_reads_a_covering_story_of_another_initiative(folded) -> None:
    # steward's own entry reads done, and warden's, which covers STEWRD-CAP-1 too, does not
    _before, root = folded
    set_marker(root, "STEWRD-CAP-1", "(ready 2026-09-01)")
    set_status(root, WARDEN, "in-progress")
    held = tree(root)
    proc = run(FOLD, root, "--ship", "STEWRD-CAP-1")
    assert proc.returncode == 1 and "warden 1.1 (in-progress)" in proc.stderr, proc.stderr
    assert tree(root) == held


def test_ship_reads_a_story_that_covers_the_capability_through_a_requirement_line(folded) -> None:
    # warden's ticket holds `- WARDEN-REQ-1 ... ← WARDEN-CAP-2`, and steward's entry covers the requirement
    _before, root = folded
    set_marker(root, "WARDEN-CAP-2", "(ready 2026-08-02)")
    (toml,) = (root / STEWARD / "tickets").glob("epic-*/tickets/tickets.toml")
    held = toml.read_text(encoding="utf-8")
    assert held.count('covers = ["STEWRD-REQ-1", ') == 1 and "WARDEN-" not in held
    toml.write_text(held.replace('covers = ["STEWRD-REQ-1", ', 'covers = ["WARDEN-REQ-1", "STEWRD-REQ-1", '), "utf-8")
    set_status(root, STEWARD, "in-progress")
    before = tree(root)
    proc = run(FOLD, root, "--ship", "WARDEN-CAP-2")
    assert proc.returncode == 1, proc.stdout
    assert "WARDEN-CAP-2: covering Story not done: steward 1.1 (in-progress)" in proc.stderr, proc.stderr
    assert tree(root) == before
    set_status(root, STEWARD, "done")
    assert run(FOLD, root, "--ship", "WARDEN-CAP-2").returncode == 0
    assert marker_of(root, "WARDEN-CAP-2") == f"(shipped {today()})"


@pytest.mark.parametrize("order", [1, -1], ids=["refused-last", "refused-first"])
def test_one_refused_id_ships_none_of_the_others_and_every_refusal_is_named(folded, order: int) -> None:
    _before, root = folded
    set_marker(root, "STEWRD-CAP-1", "(ready 2026-09-01)")
    set_marker(root, "WARDEN-CAP-2", "(ready 2026-08-02)")
    held = tree(root)
    ids = ["STEWRD-CAP-1", "WARDEN-CAP-2", "WARDEN-CAP-9"][::order]
    proc = run(FOLD, root, *sum((["--ship", rid] for rid in ids), []))
    assert proc.returncode == 1 and proc.stdout == ""
    assert "WARDEN-CAP-2: " in proc.stderr and "WARDEN-CAP-9: " in proc.stderr and "STEWRD-CAP-1" not in proc.stderr
    assert tree(root) == held


def test_ship_refuses_an_id_named_twice(folded) -> None:
    _before, root = folded
    set_marker(root, "STEWRD-CAP-1", "(ready 2026-09-01)")
    held = tree(root)
    proc = run(FOLD, root, "--ship", "STEWRD-CAP-1", "--ship", "STEWRD-CAP-1")
    assert proc.returncode == 1 and "STEWRD-CAP-1: named twice" in proc.stderr, proc.stderr
    assert tree(root) == held


def test_ship_refuses_a_ticket_tree_it_cannot_read(folded) -> None:
    _before, root = folded
    set_marker(root, "STEWRD-CAP-1", "(ready 2026-09-01)")
    write(root, f"{WARDEN}/tickets/tickets.toml", "[[epic]\n")
    held = tree(root)
    proc = run(FOLD, root, "--ship", "STEWRD-CAP-1")
    assert proc.returncode == 1 and proc.stderr.startswith("refused: ") and "TOML" in proc.stderr, proc.stderr
    assert tree(root) == held


@pytest.mark.parametrize("name", ["tickets.toml", "initiative-pyforge-warden.md"])
def test_ship_refuses_a_ticket_file_that_is_not_utf_8(folded, name: str) -> None:
    _before, root = folded
    set_marker(root, "STEWRD-CAP-1", "(ready 2026-09-01)")
    path = root / WARDEN / ("tickets" if name == "tickets.toml" else "") / name
    path.write_bytes(path.read_bytes() + b"\n# \xff\n")
    held = tree(root)
    proc = run(FOLD, root, "--ship", "STEWRD-CAP-1")
    assert proc.returncode == 1 and proc.stderr.startswith("refused: ") and "utf-8" in proc.stderr, proc.stderr
    assert tree(root) == held


def test_ship_refuses_a_ticket_file_it_may_not_open(folded) -> None:
    _before, root = folded
    set_marker(root, "STEWRD-CAP-1", "(ready 2026-09-01)")
    held = tree(root)
    path = root / WARDEN_TICKET
    path.chmod(0)
    try:
        if os.access(path, os.R_OK):
            pytest.skip("this user reads a file of mode 0")
        proc = run(FOLD, root, "--ship", "STEWRD-CAP-1")
    finally:
        path.chmod(0o644)
    assert proc.returncode == 1 and proc.stderr.startswith("refused: "), proc.stderr
    assert "Permission denied" in proc.stderr and "initiative-pyforge-warden.md" in proc.stderr
    assert tree(root) == held


def test_ship_refuses_a_marker_line_it_cannot_write(folded) -> None:
    """The row is valid YAML and its marker reads ready, but its line is not one `write_map` writes."""
    _before, root = folded
    set_marker(root, "STEWRD-CAP-1", "(ready 2026-09-01)")
    set_marker(root, "WARDEN-CAP-1", "(ready 2026-08-01)")
    held = text(root, ID_MAP)
    block = row_block(held, "STEWRD-CAP-1")
    write(root, ID_MAP, held.replace(block, block.replace("    marker: ", '    "marker": ')))
    assert marker_of(root, "STEWRD-CAP-1") == "(ready 2026-09-01)"
    before = tree(root)
    proc = run(FOLD, root, "--ship", "STEWRD-CAP-1", "--ship", "WARDEN-CAP-1")
    assert proc.returncode == 1 and "no marker line as `write_map` writes one for STEWRD-CAP-1" in proc.stderr
    assert tree(root) == before


@pytest.mark.parametrize("other", ["--repair", "--check", "--append-row", "--station"])
def test_ship_with_another_mode_is_a_usage_error(folded, other: str) -> None:
    before, root = folded
    held = tree(root)
    extra = {"--check": ["--before", str(before)], "--append-row": ["WARDEN-CAP-3"], "--station": ["warden"]}
    proc = run(FOLD, root, "--ship", "STEWRD-CAP-1", other, *extra.get(other, []))
    assert proc.returncode == 2 and "--ship: not allowed with" in proc.stderr, proc.stderr
    assert tree(root) == held


@pytest.mark.parametrize("status", ["done", "in-review"])
@pytest.mark.parametrize(
    ("marker", "moves"),
    [
        ("(ready 2026-08-01)", True),
        ("(ready 2026-08-01; amended 2026-09-01)", True),
        ("(ready 2026-08-01; not met: a clause, DW-warden-1)", False),
        ("(ready 2026-08-01; operator act open, DW-warden-1)", False),
        ("(shipped 2026-08-01)", False),
        ("(retired 2026-08-01: gone)", False),
        ("", False),
    ],
)
def test_ship_moves_the_markers_the_cutover_check_reports_and_refuses_the_rest(
    folded, marker: str, moves: bool, status: str
) -> None:
    """One rule in two places: the finding `stale-ready-marker` of `steward cutover plan --check` and the option."""
    _before, root = folded
    set_marker(root, "WARDEN-CAP-1", marker)
    set_status(root, WARDEN, status)
    reported = {item for code, item, _ in cutover_check(root).findings if code == "stale-ready-marker"}
    assert ("WARDEN-CAP-1" in reported) is (moves and status == "done"), reported
    proc = run(FOLD, root, "--ship", "WARDEN-CAP-1")
    assert (proc.returncode == 0) is ("WARDEN-CAP-1" in reported), (reported, proc.stderr)
    assert "WARDEN-CAP-1" not in {i for code, i, _ in cutover_check(root).findings if code == "stale-ready-marker"}


# the markers a step of the tool must leave: a retired one, one the option moved, and one whose qualifier was written
# after the fold; the archived Spec marks WARDEN-CAP-1 `(shipped 2026-08-01)`
LATER = [
    "(retired 2026-12-23: marshal Story 141.2; the subject left the estate)",
    "(shipped 2026-12-24)",
    "(ready 2026-12-24; not met: a clause, DW-warden-1)",
]


@pytest.mark.parametrize("marker", LATER, ids=["retired", "moved", "qualified"])
def test_the_repair_leaves_a_dated_marker_written_after_the_fold(folded, marker: str) -> None:
    _before, root = folded
    set_marker(root, "WARDEN-CAP-1", marker)
    held = tree(root)
    proc = run(FOLD, root, "--repair")
    assert proc.returncode == 0 and json.loads(proc.stdout)["changed"] == 0, proc.stdout
    assert tree(root) == held


def test_the_repair_does_not_turn_back_a_marker_the_option_moved(folded) -> None:
    # the archived Spec marks the capability ready, as it does the folded ones the option moves on the tree
    _before, root = folded
    spec = f"{WARDEN}/archive-v6/specs/spec-pyforge-warden/SPEC.md"
    write(root, spec, text(root, spec).replace("(shipped 2026-08-01)", "(ready 2026-08-01)"))
    set_marker(root, "WARDEN-CAP-1", "(ready 2026-08-01)")
    assert run(FOLD, root, "--ship", "WARDEN-CAP-1").returncode == 0
    held = tree(root)
    proc = run(FOLD, root, "--repair")
    assert proc.returncode == 0 and tree(root) == held, proc.stdout


@pytest.mark.parametrize("marker", LATER, ids=["retired", "moved", "qualified"])
def test_a_fold_of_a_spec_put_back_leaves_a_dated_marker_the_map_holds(folded, marker: str) -> None:
    _before, root = folded
    set_marker(root, "WARDEN-CAP-1", marker)
    shutil.copytree(root / WARDEN / "archive-v6/specs/spec-pyforge-warden", root / WARDEN / "spec-pyforge-warden")
    proc = run(FOLD, root)
    assert proc.returncode == 0 and json.loads(proc.stdout)["folded"] == ["warden"], proc.stderr
    assert marker_of(root, "WARDEN-CAP-1") == marker


def test_write_map_leaves_a_dated_marker_the_map_holds_whoever_calls_it(folded) -> None:
    """The guild's fold (`bmad_v7_fold_guild.py`) writes the map through the same `write_map`."""
    _before, root = folded
    rows = yaml.safe_load(text(root, ID_MAP))["capabilities"]
    set_marker(root, "WARDEN-CAP-1", LATER[0])
    set_marker(root, "WARDEN-CAP-2", "(amended 2026-11-10: a later remark)")
    F.write_map(root, rows)
    assert marker_of(root, "WARDEN-CAP-1") == LATER[0]
    assert marker_of(root, "WARDEN-CAP-2") == "(shipped 2026-08-02)"
