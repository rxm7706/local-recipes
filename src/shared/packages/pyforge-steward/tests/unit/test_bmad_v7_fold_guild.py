"""steward Story 164.10 (spec-pyforge-steward CAP-194, CAP-195): the four governance Specs fold into the guild
initiative, every capability one requirement line under its Spec's prefix, and what the fold drops is carried.

The fixture is a small v7 store holding the guild initiative as Story 164.3 wrote it, the four governance Spec folders
under ``docs/governance/`` with the repository's own four ``SPEC.md`` files (read from ``docs/governance/`` before the
fold, from the guild's archive copies after it: the copies are byte for byte the Specs), a companion and memlogs
written here, a Spec of each other station whose numbers the Specs cite, upstream's scripts, the prefix table and a
ledger row per capability. The cases run this repository's ``scripts/bmad_v7_fold.py --station guild`` and
``scripts/bmad_v7_fold_check.py --station guild`` on copies of it.
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
import re
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path

import pytest
import yaml

# The cases copy upstream's scripts and the repository's four governance Specs: they read outside the package.
pytestmark = pytest.mark.live_tree

REPO = Path(__file__).resolve().parents[6]
SCRIPTS = ("bmad_v7_fold.py", "bmad_v7_fold_check.py", "bmad_v7_fold_guild.py")
GUILD_PY = REPO / "scripts" / "bmad_v7_fold_guild.py"
JUDGMENTS = REPO / "docs" / "governance" / "bmad-v7-conversion-judgments.toml"
MAP = REPO / "docs" / "foundry" / "capability-id-map.yaml"
PROGRAM = "_bmad-output/program-pyforge"
GUILD = f"{PROGRAM}/tickets/initiative-pyforge-guild"
TICKET = f"{GUILD}/initiative-pyforge-guild.md"
FOLDERS = (
    "spec-pyforge-charter",
    "spec-coverage-gate-independence",
    "spec-feature-flag-governance",
    "spec-one-chain-per-station",
)
PREFIX = {
    "spec-pyforge-charter": "GLDCHR",
    "spec-coverage-gate-independence": "GATCOV",
    "spec-feature-flag-governance": "FTFLAG",
    "spec-one-chain-per-station": "CHNSTN",
}
#: The capabilities each Spec holds, counted by hand from the four ``SPEC.md`` files (30 in all).
HELD = {
    "spec-pyforge-charter": 8,
    "spec-coverage-gate-independence": 4,
    "spec-feature-flag-governance": 7,
    "spec-one-chain-per-station": 11,
}
#: Specs of other initiatives the four cite by number, with the numbers the fixture gives each.
OTHERS = {
    "initiative-pyforge-doctor": {"pyforge-doctor": (85, 92)},
    "initiative-pyforge-marshal": {"pyforge-marshal": (270, 297), "pyforge-testing-charter": (4,)},
    "initiative-pyforge-mason": {"pyforge-mason": (1,)},
    "initiative-pyforge-steward": {
        "pyforge-steward": (132, 138, 194),
        "pyforge-unifying-strategy": (13, 16),
        "foundry-regenerate-not-fold": (5,),
    },
}
GUILD_TICKET = """---
type: initiative
title: "guild: the governance every station shares"
parent: program-pyforge
covers: [INIT-09]
sources: []
companions: []
after: []
status: in-progress
risk: low
---

# guild

## Description

The governance every PyForge station follows: the four Specs under `docs/governance/`. Steward Story 164.10 folds
them into this initiative; until then it holds no epic.

## Outcome

Each station reads its shared rules from one initiative of the program.

## Done when

- Steward Story 164.10 has folded the four governance Specs into this initiative.

## References

- parent — _bmad-output/program-pyforge/program-pyforge.md, section Capabilities

## Notes

- Written by hand (steward Story 164.3, spec-pyforge-steward CAP-194).
"""
CHAIN_STANDARD = """---
title: the chain standard, a fixture
type: companion
spec: one-chain-per-station
---

# The chain standard

The steward capabilities live on as `spec-pyforge-steward:CAP-132` and (Spec CAP-7) holds here.
A vocabulary row (vocabulary CAP-6) keeps its Spec's own number.
`fr-without-cap` (doctor CAP-92) enforces it, re-pointed by marshal Story 108.1 (FR-125 to marshal
CAP-297), and the mason fold went to `spec-pyforge-mason`
CAP-1..27 in one pass.
"""


def _load(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


F = _load(REPO / "scripts" / "bmad_v7_fold.py", "bmad_v7_fold_for_guild_tests")
G = _load(GUILD_PY, "bmad_v7_fold_guild_under_test")


def write(root: Path, rel: str, text: str) -> None:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def real_spec(folder: str) -> str:
    """The repository's own `SPEC.md` of a governance Spec: in `docs/governance/` before the fold, else its archive."""
    for path in (REPO / "docs/governance" / folder / "SPEC.md", REPO / GUILD / "archive-v6/specs" / folder / "SPEC.md"):
        if path.is_file():
            return path.read_text(encoding="utf-8")
    raise AssertionError(f"neither docs/governance/{folder}/SPEC.md nor its archive copy is in the repository")


def build(root: Path) -> Path:
    for rel in ("_bmad/method/scripts", ".agents/skills/bmad"):
        shutil.copytree(REPO / rel, root / rel, ignore=shutil.ignore_patterns("__pycache__"))
    for name in SCRIPTS:
        write(root, f"scripts/{name}", (REPO / "scripts" / name).read_text(encoding="utf-8"))
    head = MAP.read_text(encoding="utf-8").split("\ncapabilities:", 1)[0]
    write(root, "docs/foundry/capability-id-map.yaml", head + "\ncapabilities: []\n")
    ledger = [
        {
            "id": f"{folder.removeprefix('spec-')}:CAP-{n}",
            "spec": "x",
            "station": "x",
            "heading": "x",
            "path": "x",
            "mode": "rebuild",
        }
        for folder in FOLDERS
        for n in range(1, HELD[folder] + 1)
    ]
    write(
        root,
        "docs/foundry/capability-ledger.yaml",
        yaml.safe_dump({"schema": "pyforge.capability-ledger/v1", "capabilities": ledger}),
    )
    write(
        root,
        f"{PROGRAM}/program-pyforge.md",
        '---\ntype: program\ntitle: "fixture"\nsources: []\ncompanions: []\nafter: []\nstatus: in-progress\nrisk: low\n---\n\n# fixture\n',
    )
    write(
        root,
        f"{PROGRAM}/tickets/tickets.toml",
        '[[initiative]]\nid = 9\nslug = "initiative-pyforge-guild"\ntitle = "guild"\ndescription = "guild"\ncovers = ["INIT-09"]\n',
    )
    write(root, TICKET, GUILD_TICKET)
    write(root, f"{PROGRAM}/migration-v6-v7/fold-v6-v7.md", "---\ntype: migration\n---\n\n# Fold record\n")
    for init, specs in OTHERS.items():
        for slug, numbers in specs.items():
            caps = "".join(
                f"- **CAP-{n} — capability {n}.**\n  - **intent:** one.\n  - **success:** two.\n" for n in numbers
            )
            write(
                root,
                f"{PROGRAM}/tickets/{init}/archive-v6/specs/spec-{slug}/SPEC.md",
                f"---\nspec: {slug}\n---\n\n# {slug}\n\n## Capabilities\n\n{caps}",
            )
    fm = F.load_module(REPO / F.FRONTMATTER_PY, "bmad_v7_fold_guild_tests_frontmatter")
    for folder in FOLDERS:
        text = real_spec(folder)
        write(root, f"docs/governance/{folder}/SPEC.md", text)
        write(
            root,
            f"docs/governance/{folder}/.memlog.md",
            f"---\ntopic: {folder}\n---\n\n- (decision) 2026-12-12 a fixture entry of {folder}, naming CAP-1.\n",
        )
        meta, _body = F.split_fm(fm, text)
        for item in (fm.load(meta) or {}).get("sources") or []:
            target = (root / "docs/governance" / folder / str(item)).resolve()
            write(root, target.relative_to(root.resolve()).as_posix(), f"# {target.name}\n")
    write(root, "docs/governance/spec-one-chain-per-station/CHAIN-STANDARD.md", CHAIN_STANDARD)
    return root


def run(script: str, root: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(root / "scripts" / script), "--root", str(root), *args],
        capture_output=True,
        text=True,
        check=False,
    )


def fold(root: Path) -> subprocess.CompletedProcess[str]:
    return run("bmad_v7_fold.py", root, "--station", "guild")


def check(before: Path, root: Path) -> tuple[subprocess.CompletedProcess[str], list[str]]:
    proc = run("bmad_v7_fold_check.py", root, "--before", str(before), "--station", "guild")
    return proc, [line for line in proc.stderr.splitlines() if line.startswith("FINDING ")]


def tree(base: Path) -> dict[str, str]:
    return {
        p.relative_to(base).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
        for p in sorted(base.rglob("*"))
        if p.is_file() and "__pycache__" not in p.parts
    }


def text(root: Path, rel: str) -> str:
    return (root / rel).read_text(encoding="utf-8")


@pytest.fixture(scope="module")
def folded_template(tmp_path_factory: pytest.TempPathFactory) -> tuple[Path, Path, subprocess.CompletedProcess[str]]:
    base = tmp_path_factory.mktemp("guild")
    before = build(base / "before")
    root = base / "root"
    shutil.copytree(before, root)
    return before, root, fold(root)


@pytest.fixture
def folded(folded_template, tmp_path: Path) -> tuple[Path, Path]:
    before, root, proc = folded_template
    assert proc.returncode == 0, proc.stderr
    copy = tmp_path / "root"
    shutil.copytree(root, copy)
    return before, copy


@pytest.fixture
def unfolded(folded_template, tmp_path: Path) -> Path:
    before, _root, _proc = folded_template
    copy = tmp_path / "before"
    shutil.copytree(before, copy)
    return copy


# --------------------------------------------------------------------------------------------- the fold


def test_the_four_specs_fold_into_thirty_requirement_lines_in_the_folds_order(folded_template) -> None:
    _before, root, proc = folded_template
    assert proc.returncode == 0, proc.stderr
    report = json.loads(proc.stdout)["guild"]
    assert report["specs"] == list(FOLDERS)
    assert report["requirements_after"] == [8, 12, 19, 30]
    _meta, body = F.split_fm(F.load_module(REPO / F.FRONTMATTER_PY, "fm_t1"), text(root, TICKET))
    ids = [m.group(1) for ln in F.requirement_lines_any(body) if (m := re.match(r"^- ([A-Z]+-CAP-\d+): ", ln))]
    assert ids == [f"{PREFIX[f]}-CAP-{n}" for f in FOLDERS for n in range(1, HELD[f] + 1)]
    assert len(F.requirement_lines_any(body)) == 30
    # each line is `<intent>. Success: <success>`, the Charter's inline `*Intent:*` and `*Success:*` read as fields
    lines = [ln for ln in F.requirement_lines_any(body) if re.match(r"^- [A-Z]+-CAP-\d+: ", ln)]
    assert all(ln.count(" Success: ") == 1 and "Intent:*" not in ln and "Success:*" not in ln for ln in lines)


def test_no_governance_spec_folder_remains_and_nothing_is_left_in_the_initiative(folded) -> None:
    _before, root = folded
    assert sorted((root / "docs/governance").glob("spec-*")) == []
    assert sorted((root / GUILD).glob("spec-*")) == []
    assert (root / GUILD / "one-chain-per-station/CHAIN-STANDARD.md").is_file()


def test_the_archive_copies_equal_the_specs_byte_for_byte(folded) -> None:
    before, root = folded
    for folder in FOLDERS:
        assert (root / GUILD / "archive-v6/specs" / folder / "SPEC.md").read_bytes() == (
            before / "docs/governance" / folder / "SPEC.md"
        ).read_bytes()


def test_the_map_gains_a_row_per_capability_naming_its_ledger_row_handle_and_marker(folded) -> None:
    _before, root = folded
    rows = yaml.safe_load(text(root, "docs/foundry/capability-id-map.yaml"))["capabilities"]
    assert [r["id"] for r in rows] == [f"{PREFIX[f]}-CAP-{n}" for f in FOLDERS for n in range(1, HELD[f] + 1)]
    assert all(r["initiative"] == "initiative-pyforge-guild" for r in rows)
    assert all(r["ledger"] == f"{r['spec']}:CAP-{r['n']}" for r in rows)
    by_id = {r["id"]: r for r in rows}
    assert by_id["GATCOV-CAP-4"]["marker"].startswith("(shipped 2026-09-27; kinships `marshal:CAP-270`")
    assert by_id["GLDCHR-CAP-1"]["handle"] == "amendment, never silent edit."


def test_the_check_finds_nothing_and_holds_each_carried_item_by_count(folded) -> None:
    before, root = folded
    proc, found = check(before, root)
    assert proc.returncode == 0 and found == [], proc.stderr
    stats = json.loads(proc.stdout)["stations"]["guild"]
    # 30 handles in the map, the four titles, every frontmatter key with its 99 comment lines, the six sections the
    # fold has no name for (coverage: the investigation, Open Questions, Who does the work; flag: the operator
    # rulings, Open Questions, Who does the work), the text before each first section and two dated headings.
    assert (stats["capabilities"], stats["handles"], stats["map_rows"], stats["requirements"]) == (30, 30, 30, 30)
    assert (stats["titles"], stats["frontmatter_keys"], stats["comment_lines"], stats["sections"]) == (4, 36, 99, 6)
    assert stats["carried"] == 52
    assert stats["trace"] == {"declared": 30, "uncovered": 30}


def test_a_changed_capability_word_is_a_finding(folded) -> None:
    before, root = folded
    ticket = text(root, TICKET)
    line = next(ln for ln in ticket.splitlines() if ln.startswith("- FTFLAG-CAP-5: "))
    write(root, TICKET, ticket.replace(line, line.replace(" value", " setting", 1)))
    _proc, found = check(before, root)
    assert any(f.startswith("FINDING guild FTFLAG-CAP-5: its words differ") for f in found), found


def test_a_carried_item_missing_from_the_memlog_is_a_finding(folded) -> None:
    before, root = folded
    memlog = text(root, f"{GUILD}/.memlog.md")
    title = next(
        ln for ln in memlog.splitlines() if ln.startswith("- (note) title, from spec-feature-flag-governance: ")
    )
    comment = next(
        ln
        for ln in memlog.splitlines()
        if ln.startswith("- (note) frontmatter updated, from spec-one-chain-per-station: ")
    )
    write(root, f"{GUILD}/.memlog.md", memlog.replace(title + "\n", "").replace(comment, comment.replace("# ", "", 1)))
    _proc, found = check(before, root)
    assert any("spec-feature-flag-governance: the memlog holds 0 `(note)` lines for its title" in f for f in found), (
        found
    )
    assert any(
        "spec-one-chain-per-station: the memlog holds 0 `(note)` lines for its frontmatter updated" in f for f in found
    )


def test_an_archive_copy_that_differs_from_its_spec_is_a_finding(folded) -> None:
    before, root = folded
    arch = root / GUILD / "archive-v6/specs/spec-pyforge-charter/SPEC.md"
    arch.write_bytes(arch.read_bytes() + b"\n")
    _proc, found = check(before, root)
    assert any("spec-pyforge-charter: its archive copy does not equal the Spec" in f for f in found), found


def test_every_sources_path_names_a_file_and_a_dead_one_is_a_finding(folded) -> None:
    before, root = folded
    fm = F.load_module(REPO / F.FRONTMATTER_PY, "fm_t2")
    meta, _body = F.split_fm(fm, text(root, TICKET))
    sources = (fm.load(meta) or {}).get("sources")
    assert sources and all((root / s).is_file() for s in sources)
    assert "docs/dreams/one-chain-per-station.md" in sources
    (root / "docs/dreams/one-chain-per-station.md").unlink()
    _proc, found = check(before, root)
    assert any("the ticket's source docs/dreams/one-chain-per-station.md names no file" in f for f in found), found


def test_the_kept_frontmatter_keys_are_mappings_by_spec_slug(folded) -> None:
    _before, root = folded
    fm = F.load_module(REPO / F.FRONTMATTER_PY, "fm_t3")
    meta, _body = F.split_fm(fm, text(root, TICKET))
    data = fm.load(meta)
    assert data["owner-dream"] == {
        "pyforge-charter": "docs/dreams/pyforge-charter.md",
        "coverage-gate-independence": "docs/dreams/coverage-gate-independence.md",
        "feature-flag-governance": "docs/dreams/feature-flag-governance.md",
        "one-chain-per-station": "docs/dreams/one-chain-per-station.md",
    }


# --------------------------------------------------------------------------------------------- the ids


def test_an_id_after_another_specs_name_or_word_takes_that_specs_prefix(folded) -> None:
    _before, root = folded
    ticket = text(root, TICKET)
    chain = text(root, f"{GUILD}/one-chain-per-station/CHAIN-STANDARD.md")
    assert "`spec-pyforge-testing-charter` TEST-CAP-4's" in ticket  # the name ends one line, the id starts the next
    assert "(doctor DOCTOR-CAP-92)" in chain and "(FR-125 to marshal\nMARSHL-CAP-297)" in chain
    assert "`spec-pyforge-mason`\nMASON-CAP-1..27" in chain
    assert "`spec-pyforge-steward:STEWRD-CAP-132`" in chain and "(Spec CHNSTN-CAP-7)" in chain


def test_an_id_the_words_do_not_place_stays_as_written_and_is_listed(folded) -> None:
    _before, root = folded
    assert "five-fields (its CAP-5," in text(root, TICKET)
    assert "(vocabulary CAP-6)" in text(root, f"{GUILD}/one-chain-per-station/CHAIN-STANDARD.md")
    record = text(root, f"{PROGRAM}/migration-v6-v7/fold-v6-v7.md")
    assert "CAP-5: `its` names a Spec the sentence named before" in record
    assert "CAP-6: `vocabulary` names a Spec outside the table" in record


def test_a_citation_the_fold_gives_another_specs_prefix_is_a_finding(folded) -> None:
    before, root = folded
    ticket = text(root, TICKET)
    write(
        root,
        TICKET,
        ticket.replace("`spec-pyforge-testing-charter` TEST-CAP-4's", "`spec-pyforge-testing-charter` GATCOV-CAP-4's"),
    )
    _proc, found = check(before, root)
    assert any(f.startswith("FINDING guild pyforge-testing-charter/CAP CAP-4: 1 citation(s)") for f in found), found


# --------------------------------------------------------------------------------------------- refusals


def refused(root: Path) -> tuple[subprocess.CompletedProcess[str], dict[str, str], dict[str, str]]:
    start = tree(root)
    proc = fold(root)
    return proc, start, tree(root)


def test_a_dated_capabilities_heading_in_another_form_is_refused_naming_the_spec_and_leaves_the_tree(unfolded) -> None:
    spec = unfolded / "docs/governance/spec-coverage-gate-independence/SPEC.md"
    spec.write_text(
        spec.read_text(encoding="utf-8").replace("## Capabilities — chosen 2026-09-14", "## Capabilities (2026-09-14)"),
        encoding="utf-8",
    )
    proc, start, end = refused(unfolded)
    assert proc.returncode == 1
    assert "spec-coverage-gate-independence: the fold would read 0 capabilities, the Spec holds 4" in proc.stderr
    assert end == start


def test_a_fold_that_reads_fewer_capabilities_than_the_spec_holds_is_refused_and_leaves_the_tree(unfolded) -> None:
    spec = unfolded / "docs/governance/spec-feature-flag-governance/SPEC.md"
    body = spec.read_text(encoding="utf-8")
    assert body.count("\n- **CAP-3 — ") == 1
    spec.write_text(body.replace("\n- **CAP-3 — ", "\n- **guild:CAP-3 — "), encoding="utf-8")
    proc, start, end = refused(unfolded)
    assert proc.returncode == 1
    assert "spec-feature-flag-governance: the fold would read 6 capabilities, the Spec holds 7" in proc.stderr
    assert end == start


def test_a_governance_folder_the_table_does_not_fold_is_refused_and_no_folder_is_removed(unfolded) -> None:
    write(
        unfolded,
        "docs/governance/spec-planted/SPEC.md",
        "---\nspec: planted\n---\n\n## Capabilities\n\n- **CAP-1 — x.**\n",
    )
    proc, start, end = refused(unfolded)
    assert proc.returncode == 1
    assert "docs/governance/spec-planted is no Spec the prefix table folds here; nothing is removed" in proc.stderr
    assert end == start


def test_a_store_change_outside_the_guild_initiative_is_refused(unfolded, tmp_path: Path) -> None:
    scratch = tmp_path / "scratch"
    shutil.copytree(unfolded / PROGRAM, scratch / PROGRAM)
    write(scratch, f"{PROGRAM}/program-pyforge.md", "changed\n")
    with pytest.raises(F.Refusal, match="outside the guild initiative"):
        G.store_changes(unfolded, scratch, F)


# --------------------------------------------------------------------------------------------- reruns, judgments


def test_two_folds_of_one_input_differ_in_no_byte_and_a_rerun_changes_nothing(folded_template, tmp_path: Path) -> None:
    before, root, _proc = folded_template
    again = tmp_path / "again"
    shutil.copytree(before, again)
    assert fold(again).returncode == 0
    first = tree(root)
    assert tree(again) == first
    rerun = fold(again)
    assert rerun.returncode == 0 and json.loads(rerun.stdout)["guild"]["folded"] == []
    assert tree(again) == first


def test_the_station_check_of_an_unfolded_guild_has_nothing_to_report(unfolded) -> None:
    proc, found = check(unfolded, unfolded)
    assert proc.returncode == 0 and found == []
    assert json.loads(proc.stdout)["stations"]["guild"] == {"folded": False, "specs": []}


def test_the_live_guild_holds_the_four_specs_either_folded_or_in_docs_governance() -> None:
    folded_live = [f for f in FOLDERS if (REPO / GUILD / "archive-v6/specs" / f / "SPEC.md").is_file()]
    if folded_live:
        assert folded_live == list(FOLDERS)
        assert sorted((REPO / "docs/governance").glob("spec-*")) == []
        # read from the tree, never by handing the repository root to the check (the trigger map's rule)
        ids = re.findall(r"^- ([A-Z]+-CAP-\d+): ", (REPO / TICKET).read_text(encoding="utf-8"), flags=re.M)
        assert ids == [f"{PREFIX[f]}-CAP-{n}" for f in FOLDERS for n in range(1, HELD[f] + 1)]
        rows = yaml.safe_load(MAP.read_text(encoding="utf-8"))["capabilities"]
        guild = [r for r in rows if r["initiative"] == "initiative-pyforge-guild"]
        assert [r["id"] for r in guild] == ids and all(r["handle"] for r in guild)
        memlog = (REPO / GUILD / ".memlog.md").read_text(encoding="utf-8").splitlines()
        assert len([ln for ln in memlog if ln.startswith("- (event) steward Story 164.10 carried")]) == len(FOLDERS)
    else:
        assert {f: len(G.held_caps(real_spec(f))) for f in FOLDERS} == HELD


def test_every_judgment_of_the_guild_step_is_listed_once_with_the_line_that_fixes_it() -> None:
    data = tomllib.loads(JUDGMENTS.read_text(encoding="utf-8"))
    tags: dict[str, int] = {}
    for number, line in enumerate(GUILD_PY.read_text(encoding="utf-8").splitlines(), start=1):
        for tag in re.findall(r"JUDGMENT (G\d+)\b", line):
            assert tag not in tags, f"{tag} tagged twice"
            tags[tag] = number
    listed = {j["id"]: j for j in data["guild_judgment"]}
    assert sorted(listed) == sorted(tags)
    for tag, number in tags.items():
        assert listed[tag]["line"] == number, (tag, listed[tag]["line"], number)
        assert listed[tag]["text"].strip()
