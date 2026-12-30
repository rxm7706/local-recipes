"""Story 43.1 (spec-fleet-consistency-standard CAP-6, DW-AD-CITATION-2026-09-14-2):
the citation detector shows everything it knows.

Two defects, both found live on 2026-09-14 when `detectors-ci` was red on
`origin/main`:

* `main()` printed at most ten NEW rows per class (`new[:10]`, `cap_new[:10]`)
  under a headline carrying the full count, so a red with 4 + 57 NEW findings
  was read from the printed rows and recorded as 14. The NEW set is the
  actionable set; a detector that exits 1 must show what it exits on.
* `--write-baseline` / `--write-cap-baseline` stamped `recorded:` with two
  hard-coded literals, so every later re-stamp still claimed 2026-09-08 /
  2026-09-10.

Marshal Story 139.19 moves the check onto the planning store: the fixture is a
minimal conformant store, built where ``pyforge.core.planning_store`` resolves
it under ``tmp_path``. Marshal's initiative holds one dated spine run folder
(`architecture-pyforge-marshal-<date>`, the rule the detector itself enforces)
defining `AD-1` in canonical form, and an initiative ticket whose requirement
lines define `MARSHL-CAP-1`, `MARSHL-REQ-1` and a second Spec's `CORE-CAP-2`;
the guild's ticket defines `CHNSTN-CAP-9`; `docs/foundry/capability-id-map.yaml`
holds the three prefixes and their rows. Nothing in the real repo is read:
`ROOT` and both baseline paths are monkeypatched into `tmp_path`.

PyYAML reads the id map, so this file runs in `scripts-lib-test` (pyforge-guild).
"""

from __future__ import annotations

import datetime
import json
import sys
from pathlib import Path

import pytest

yaml = pytest.importorskip("yaml")

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import ad_citation_check as m
from pyforge.core import planning_store

MAP = "docs/foundry/capability-id-map.yaml"


def _initiative(root: Path, name: str) -> Path:
    folder = planning_store.initiative_dir(root, name)
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def _id_map(root: Path) -> None:
    """The table of prefixes and the rows of the fixture's four capabilities, written as JSON (which YAML reads)."""

    def prefix(p: str, spec: str, station: str) -> dict[str, object]:
        initiative = planning_store.initiative_dir(root, station).name
        return {"prefix": p, "spec": spec, "space": "CAP", "initiative": initiative, "companions": spec,
                "cited_by": [f"spec-{spec}", spec]}

    def row(p: str, spec: str, n: int) -> dict[str, object]:
        return {"id": f"{p}-CAP-{n}", "spec": spec, "n": str(n),
                "cited_as": [f"spec-{spec} CAP-{n}", f"spec-{spec}:CAP-{n}", f"{spec}:CAP-{n}"]}

    data = {
        "schema": "pyforge.capability-id-map/v1",
        "prefixes": [
            prefix("MARSHL", "pyforge-marshal", "marshal"),
            prefix("CORE", "pyforge-core", "marshal"),
            prefix("CHNSTN", "one-chain-per-station", "guild"),
        ],
        "capabilities": [
            row("MARSHL", "pyforge-marshal", 1),
            row("CORE", "pyforge-core", 2),
            row("CHNSTN", "one-chain-per-station", 9),
        ],
    }
    path = root / MAP
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=1), encoding="utf-8")


def _store(tmp_path: Path, n_ad: int, n_cap: int) -> Path:
    """Marshal's initiative with exactly ``n_ad`` bare undefined AD citations and ``n_cap`` bare undefined CAP
    citations, one per file, plus one defined id of each kind so the initiative is not degenerate."""
    marshal = _initiative(tmp_path, "marshal")
    spine_dir = marshal / "architecture-pyforge-marshal-2026-01-01"
    spine_dir.mkdir()
    (spine_dir / f"{spine_dir.name}.md").write_text(
        "# Spine\n\n### AD-1 — The one defined decision\n\nBody.\n", encoding="utf-8"
    )
    (marshal / f"{marshal.name}.md").write_text(
        "# Marshal\n\n## Requirements\n\n- MARSHL-CAP-1: the one defined capability. Success: it holds.\n"
        "- MARSHL-REQ-1 (FR-1): a line derived from the PRD; its block may cite CAP-99, never read.\n"
        "- CORE-CAP-2: a capability of the second Spec marshal holds.\n\n## Constraints\n\nNone.\n",
        encoding="utf-8",
    )
    guild = _initiative(tmp_path, "guild")
    (guild / f"{guild.name}.md").write_text(
        "# Guild\n\n## Requirements\n\n- CHNSTN-CAP-9: the citation standard.\n", encoding="utf-8"
    )
    _id_map(tmp_path)
    notes = marshal / "notes"
    notes.mkdir()
    # Ids start well above anything the fixture defines; each file cites one.
    for i in range(n_ad):
        (notes / f"ad-{i:02d}.md").write_text(f"This note cites AD-{50 + i} bare.\n", encoding="utf-8")
    for i in range(n_cap):
        (notes / f"cap-{i:02d}.md").write_text(f"This note cites CAP-{50 + i} bare.\n", encoding="utf-8")
    return marshal


def _patch(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(m, "ROOT", tmp_path)  # finding messages are ROOT-relative
    monkeypatch.setattr(m, "_BASELINE_PATH", tmp_path / ".ad-citation-baseline.json")
    monkeypatch.setattr(m, "_CAP_BASELINE_PATH", tmp_path / ".cap-citation-baseline.json")
    monkeypatch.setattr(sys, "argv", ["ad_citation_check.py"])


@pytest.fixture
def isolated(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    _store(tmp_path, n_ad=13, n_cap=17)
    _patch(tmp_path, monkeypatch)
    return tmp_path


def test_every_new_row_is_printed_not_just_the_first_ten(isolated: Path, capsys: pytest.CaptureFixture[str]) -> None:
    rc = m.main()
    out = capsys.readouterr().out.splitlines()

    ad_rows = [l for l in out if l.startswith("[ad-citation]   NEW: ")]
    cap_rows = [l for l in out if l.startswith("[cap-citation]   NEW: ")]

    assert rc == 1
    # The headline and the rows must agree: 13 and 17 are both past the old
    # `[:10]` slice, so the pre-fix detector printed 10 + 10 here.
    assert "[ad-citation] 13 NEW issue(s), not in the baseline:" in out
    assert "[cap-citation] 17 NEW issue(s), not in the baseline:" in out
    assert len(ad_rows) == 13
    assert len(cap_rows) == 17
    # Every cited id appears exactly once -- the rows are the real findings,
    # deduplicated per (file, id), not a padded or repeated list.
    assert sorted(int(l.split("bare AD-")[1].split(",")[0]) for l in ad_rows) == list(range(50, 63))
    assert sorted(int(l.split("bare CAP-")[1].split(",")[0]) for l in cap_rows) == list(range(50, 67))


def test_baseline_stamps_carry_the_stamping_date(isolated: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    today = datetime.date.today().isoformat()

    monkeypatch.setattr(sys, "argv", ["ad_citation_check.py", "--write-baseline"])
    assert m.main() == 0
    ad = json.loads((isolated / ".ad-citation-baseline.json").read_text(encoding="utf-8"))
    assert ad["recorded"] == today
    assert len(ad["known"]) == 13

    monkeypatch.setattr(sys, "argv", ["ad_citation_check.py", "--write-cap-baseline"])
    assert m.main() == 0
    cap = json.loads((isolated / ".cap-citation-baseline.json").read_text(encoding="utf-8"))
    assert cap["recorded"] == today
    assert len(cap["known"]) == 17

    # The ratchet is unchanged by the fix: with both baselines written, the
    # same tree is green and prints no NEW rows at all.
    capsys.readouterr()
    monkeypatch.setattr(sys, "argv", ["ad_citation_check.py"])
    assert m.main() == 0
    out = capsys.readouterr().out
    assert "NEW:" not in out
    assert "[ad-citation] ok: no new issues" in out
    assert "[cap-citation] ok: no new issues" in out


def test_a_baselined_subset_still_prints_every_remaining_new_row(isolated: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    """Baseline the first three CAP findings by hand; the other fourteen must
    all still print -- the count and the rows agree at every size, not only
    at zero and at everything."""
    monkeypatch.setattr(sys, "argv", ["ad_citation_check.py", "--write-cap-baseline"])
    assert m.main() == 0
    path = isolated / ".cap-citation-baseline.json"
    full = json.loads(path.read_text(encoding="utf-8"))
    path.write_text(json.dumps({"recorded": full["recorded"], "known": full["known"][:3]}), encoding="utf-8")
    capsys.readouterr()

    monkeypatch.setattr(sys, "argv", ["ad_citation_check.py"])
    rc = m.main()
    out = capsys.readouterr().out.splitlines()
    cap_rows = [l for l in out if l.startswith("[cap-citation]   NEW: ")]

    assert rc == 1
    assert "[cap-citation] 14 NEW issue(s), not in the baseline:" in out
    assert len(cap_rows) == 14


# --- marshal Story 139.19: ids and names resolve after the fold --------------------------------------------------


@pytest.fixture
def store(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """The fixture store with no broken citation: marshal's initiative folder."""
    marshal = _store(tmp_path, n_ad=0, n_cap=0)
    _patch(tmp_path, monkeypatch)
    return marshal


def _plan(folder: Path, text: str, name: str = "story-x-plan.md") -> Path:
    path = folder / "tickets" / "epic-x" / "tickets" / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def test_the_fixture_store_is_green(store: Path, capsys: pytest.CaptureFixture[str]) -> None:
    assert m.main() == 0, capsys.readouterr().out


def test_a_folded_id_resolves_bare_or_parenthesised_in_its_initiative(
    store: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """The fold wrote `R<n> (CAP-n)` before its repair: a bare or parenthesised id resolves against the requirement
    lines of every Spec the table gives the initiative, the second Spec's `CORE-CAP-2` among them."""
    _plan(store, "R1 (CAP-1) and the kernel's CAP-2 resolve; a dated record keeps both as written.\n")
    assert m.main() == 0, capsys.readouterr().out
    rel = _plan(store, "CAP-3 is defined by no requirement line.\n", "story-y-plan.md").relative_to(store.parents[3])
    assert m.main() == 1
    assert f"pyforge-marshal: {rel} cites bare CAP-3, which this initiative does not define" in capsys.readouterr().out


def test_a_prefixed_id_resolves_directly_in_any_initiative(store: Path, capsys: pytest.CaptureFixture[str]) -> None:
    _plan(store, "MARSHL-CAP-1, CORE-CAP-2 and the guild's CHNSTN-CAP-9; pap:MARSHL-CAP-1 after a qualifier.\n")
    assert m.main() == 0, capsys.readouterr().out


def test_a_line_derived_from_the_prd_resolves_and_the_ticket_s_own_lines_are_definitions(
    store: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """`MARSHL-REQ-1 (FR-1)` is defined by its requirement line; the ticket's `## Requirements` block is never read
    as citations (its `CAP-99` is no finding), and a REQ id no line defines is."""
    path = _plan(store, "MARSHL-REQ-1 resolves.\n")
    assert m.main() == 0, capsys.readouterr().out
    path.write_text("MARSHL-REQ-2 does not.\n", encoding="utf-8")
    assert m.main() == 1
    initiative = planning_store.initiative_dir(store.parents[3], "marshal").name
    assert f"cites MARSHL-REQ-2, which no requirement line of {initiative} defines" in capsys.readouterr().out


def test_a_planted_prefixed_id_no_requirement_line_defines_fails_naming_file_and_id(
    store: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    rel = _plan(store, "MARSHL-CAP-7 was never written.\n").relative_to(store.parents[3])
    assert m.main() == 1
    initiative = planning_store.initiative_dir(store.parents[3], "marshal").name
    assert f"pyforge-marshal: {rel} cites MARSHL-CAP-7, which no requirement line of {initiative} defines" in (
        capsys.readouterr().out
    )


def test_a_planted_prefix_the_table_lacks_fails_naming_file_and_id(
    store: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """An open question's id, `OQ-CAP-66-1`, carries a further number and is no capability id."""
    _plan(store, "OQ-CAP-66-1 is an open question.\n")
    assert m.main() == 0, capsys.readouterr().out
    rel = _plan(store, "ZZZ-CAP-1 names no Spec.\n", "story-y-plan.md").relative_to(store.parents[3])
    assert m.main() == 1
    assert f"pyforge-marshal: {rel} cites ZZZ-CAP-1, and the table of prefixes in {MAP} has no `ZZZ`" in (
        capsys.readouterr().out
    )


def test_a_qualified_citation_in_a_dated_record_resolves_through_the_map(
    store: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """A memlog line keeps resolving as written: each form the map's rows carry, the space form among them. A
    qualifier the table does not list is no form of this map's and is not read."""
    (store / ".memlog.md").write_text(
        "- 2026-09-01 spec-pyforge-marshal:CAP-1, spec-pyforge-marshal CAP-1, pyforge-core:CAP-2 and "
        "spec-one-chain-per-station:CAP-9 as written; canopy:CAP-3 is another space's.\n",
        encoding="utf-8",
    )
    assert m.main() == 0, capsys.readouterr().out


def test_a_planted_citation_the_map_lacks_fails_naming_file_and_id(
    store: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    memlog = store / ".memlog.md"
    memlog.write_text("- 2026-09-01 spec-pyforge-marshal:CAP-4 was never a capability.\n", encoding="utf-8")
    assert m.main() == 1
    rel = memlog.relative_to(store.parents[3])
    assert f"pyforge-marshal: {rel} cites spec-pyforge-marshal:CAP-4, which {MAP} lacks" in capsys.readouterr().out


def test_the_guild_s_capabilities_are_read_and_only_its_bare_ids_are_not(
    store: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """The guild holds four Specs and no spine: a bare id there names no one Spec and is not read, a prefixed one
    is."""
    guild = planning_store.initiative_dir(store.parents[3], "guild")
    (guild / "CHAIN-STANDARD.md").write_text("CAP-77 and AD-5 bare; CHNSTN-CAP-9 prefixed.\n", encoding="utf-8")
    assert m.main() == 0, capsys.readouterr().out
    (guild / "CHAIN-STANDARD.md").write_text("CHNSTN-CAP-10 prefixed.\n", encoding="utf-8")
    assert m.main() == 1
    assert "pyforge-guild:" in capsys.readouterr().out


def test_spines_are_the_initiative_s_dated_run_folders_and_its_companion_folders(
    store: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """An undated `architecture-<part>/` write-up defines no decision and is read as prose; a companion folder the
    table names holds a spine; a spine in any other folder, or a run folder naming another project, is misnamed."""
    companion = store / "pyforge-core"
    companion.mkdir()
    (companion / "ARCHITECTURE-SPINE.md").write_text("### AD-6 — the companion's decision\n", encoding="utf-8")
    _plan(store, "AD-6 resolves in the companion spine.\n")
    assert m.main() == 0, capsys.readouterr().out
    part = store / "architecture-bmad-infra"
    part.mkdir()
    (part / f"{part.name}.md").write_text("### AD-5 — a part's heading, not a decision\n", encoding="utf-8")
    assert m.main() == 1
    assert "architecture-bmad-infra/architecture-bmad-infra.md cites bare AD-5, which this initiative does not" in (
        capsys.readouterr().out
    )

    (part / f"{part.name}.md").unlink()
    stray = store / "elsewhere"
    stray.mkdir()
    (stray / "ARCHITECTURE-SPINE.md").write_text("# a spine outside a companion folder\n", encoding="utf-8")
    other = store / "architecture-a-chain-2026-02-02"
    other.mkdir()
    (other / f"{other.name}.md").write_text("# a spine run under a chain's name\n", encoding="utf-8")
    assert m.main() == 1
    out = capsys.readouterr().out
    assert "misnamed-spine: pyforge-marshal: elsewhere/ARCHITECTURE-SPINE.md sits in no companion folder" in out
    assert "misnamed-spine: pyforge-marshal: architecture-a-chain-2026-02-02 does not match" in out


def test_a_station_s_project_folder_files_are_read_against_its_initiative(
    store: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    root = store.parents[3]
    project = planning_store.execution_dir(root, "marshal").parent
    project.mkdir(parents=True)
    (project / "README.md").write_text("AD-1 resolves in the initiative's spine; AD-99 does not.\n", encoding="utf-8")
    assert m.main() == 1
    out = capsys.readouterr().out
    assert f"pyforge-marshal: {(project / 'README.md').relative_to(root)} cites bare AD-99" in out
    assert "bare AD-1," not in out


def test_a_capabilities_companion_s_sections_are_definition_text_never_read_as_citations(
    store: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """A capability's former text sat in the ticket's `## Requirements` block, which is never read as citations. The
    rewrite of converted history keeps that text byte for byte in the initiative's capabilities companion
    (`capabilities-<slug>/capabilities-<slug>.md`, one `## <PREFIX>-CAP-<n>` section each), so its sections are
    skipped the same way and a dated id inside one is no finding. The companion's own preface, and any other file of
    its folder, are still read."""
    companion = store / "capabilities-pyforge-marshal" / "capabilities-pyforge-marshal.md"
    companion.parent.mkdir()
    companion.write_text(
        "---\ntype: companion\n---\n\n# the former text\n\nThe preface names no id.\n\n"
        "## MARSHL-CAP-1\n\nThe former text cites spec-pyforge-marshal:CAP-4, CAP-99 and MARSHL-CAP-77 as dated.\n"
        "  verified: a line under it cites CAP-98.\n\n"
        "## CORE-CAP-2\n\nA second section cites spec-pyforge-marshal:CAP-5.\n",
        encoding="utf-8",
    )
    assert m.main() == 0, capsys.readouterr().out
    companion.write_text(companion.read_text(encoding="utf-8").replace("names no id", "cites CAP-97"), encoding="utf-8")
    assert m.main() == 1
    assert "capabilities-pyforge-marshal.md cites bare CAP-97, which this initiative does not define" in (
        capsys.readouterr().out
    )
    companion.write_text(companion.read_text(encoding="utf-8").replace("cites CAP-97", "names no id"), encoding="utf-8")
    (companion.parent / "notes.md").write_text("A sibling file cites CAP-96.\n", encoding="utf-8")
    assert m.main() == 1
    assert "notes.md cites bare CAP-96, which this initiative does not define" in capsys.readouterr().out


def test_an_unreadable_id_map_cannot_run(store: Path, capsys: pytest.CaptureFixture[str]) -> None:
    (store.parents[3] / MAP).write_text("prefixes: not a list\n", encoding="utf-8")
    assert m.main() == 2
    assert f"cannot run: {MAP} is unreadable" in capsys.readouterr().err


def test_the_committed_baselines_only_shrink() -> None:
    """The fold re-keyed both baselines to the paths it moved their files to, and neither grew: seven AD rows were
    recorded before it. The CAP baseline was re-based ONCE, in the fix after Story 139.19's review: the check read
    no qualified or prefixed id before the fold, so 22 rows of two classes it reads for the first time joined the
    4 it holds from the fold's re-key (14 were recorded before it; mason's ten healed): 13 rows of 4 forms no
    capability carries and 9 ids no requirement line defines, each a dated record citing an id its Spec never
    defined, each with its file:line and that reason in `reasons`. They are first reads of new classes, not re-keyed
    rows. From this count on the baseline only shrinks."""
    for name, before in ((".ad-citation-baseline.json", 7), (".cap-citation-baseline.json", 26)):
        known = json.loads((REPO_ROOT / "scripts" / name).read_text(encoding="utf-8"))["known"]
        assert len(known) <= before, name
        assert all("/planning-artifacts/" not in row for row in known), name


# --- marshal Story 139.19, fix after its review: the forms a dated record cites that no row can carry ---------------

REMODE = "foundry-capability-ledger/remode-2026-11-10.md"
PAP = range(7, 21)  # `pap:CAP-7` to `pap:CAP-20`: the 14 rows of the remode table's "The Unifying rename"
NO_TARGET = "dated record cites an id its Spec never defined"


def _unifying(
    root: Path,
    *,
    table: tuple[int, ...] = tuple(PAP),
    rows: tuple[int, ...] = tuple(PAP),
    requirement: tuple[int, ...] = tuple(PAP),
) -> Path:
    """Steward's initiative: the remode table's ``pap:CAP-n`` rows (``table``), the map's ``UNIFY`` rows (``rows``)
    and the ticket's requirement lines (``requirement``). The map is rewritten as YAML text, which the step edits."""
    steward = _initiative(root, "steward")
    (steward / f"{steward.name}.md").write_text(
        "# Steward\n\n## Requirements\n\n" + "".join(f"- UNIFY-CAP-{n}: unifying capability {n}.\n" for n in requirement),
        encoding="utf-8",
    )
    record = steward / REMODE
    record.parent.mkdir(parents=True, exist_ok=True)
    record.write_text(
        "# Remode\n\n## The Unifying rename\n\n| was | is |\n|---|---|\n"
        + "".join(f"| pap:CAP-{n} | pyforge-unifying-strategy:UNIFY-CAP-{n} |\n" for n in table)
        + "\n## Changed rows\n\nNothing else is read.\n",
        encoding="utf-8",
    )
    data = yaml.safe_load((root / MAP).read_text(encoding="utf-8"))
    data["prefixes"] += [
        {"prefix": "UNIFY", "spec": "pyforge-unifying-strategy", "space": "CAP", "initiative": steward.name,
         "companions": "pyforge-unifying-strategy", "cited_by": ["spec-pyforge-unifying-strategy"]},
        {"prefix": "PLTFRM", "spec": "pyforge-unifying-strategy", "space": "pap", "initiative": steward.name,
         "companions": "pyforge-unifying-strategy", "cited_by": ["pap"]},
    ]
    data["capabilities"] += [
        {"id": f"UNIFY-CAP-{n}", "spec": "pyforge-unifying-strategy", "n": str(n), "initiative": steward.name,
         "ledger": f"pyforge-unifying-strategy:CAP-{n}",
         "cited_as": [f"spec-pyforge-unifying-strategy CAP-{n}", f"spec-pyforge-unifying-strategy:CAP-{n}"],
         "handle": f"unifying capability {n}", "marker": "", "provenance": ""}
        for n in rows
    ]
    (root / MAP).write_text("# the id map\n" + yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    return steward


@pytest.fixture
def unifying(store: Path) -> Path:
    """The fixture store plus steward's initiative; the root."""
    _unifying(store.parents[3])
    return store.parents[3]


def _step(monkeypatch: pytest.MonkeyPatch) -> int:
    monkeypatch.setattr(sys, "argv", ["ad_citation_check.py", "--write-dated-forms"])
    return m.main()


def test_the_dated_forms_step_is_idempotent_and_changes_no_other_byte_of_the_map(
    unifying: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    path = unifying / MAP
    before = path.read_text(encoding="utf-8")

    assert _step(monkeypatch) == 0, capsys.readouterr().err
    once = path.read_text(encoding="utf-8")
    assert _step(monkeypatch) == 0, capsys.readouterr().err
    assert path.read_text(encoding="utf-8") == once

    # the key sits before `capabilities:`, and neither the head nor the capabilities block moved
    assert once.index("\ndated_forms:") < once.index("\ncapabilities:")
    assert once.startswith(before.split("\ncapabilities:", 1)[0].rstrip("\n") + "\n")
    assert once.split("\ncapabilities:", 1)[1] == before.split("\ncapabilities:", 1)[1]

    forms = yaml.safe_load(once)["dated_forms"]
    assert [(e["form"], e["id"]) for e in forms] == [(f"pap:CAP-{n}", f"UNIFY-CAP-{n}") for n in PAP]
    record = _unifying_record(unifying)
    for entry in forms:
        file, line = entry["source"].rsplit(":", 1)
        assert (unifying / file) == record
        assert record.read_text(encoding="utf-8").splitlines()[int(line) - 1].startswith(f"| {entry['form']} |")


def _unifying_record(root: Path) -> Path:
    return planning_store.initiative_dir(root, "steward") / REMODE


@pytest.mark.parametrize(
    ("kwargs", "named"),
    [
        ({"table": (*PAP, 21), "rows": (*PAP, 21)}, "UNIFY-CAP-21, which no requirement line of initiative-pyforge-steward defines"),
        ({"table": (*PAP, 21), "requirement": (*PAP, 21)}, f"UNIFY-CAP-21, which {MAP} has no row for"),
    ],
)
def test_the_dated_forms_step_refuses_a_row_whose_target_is_no_capability_and_writes_nothing(
    store: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], kwargs: dict, named: str
) -> None:
    root = store.parents[3]
    _unifying(root, **kwargs)
    before = (root / MAP).read_bytes()

    assert _step(monkeypatch) == 2
    err = capsys.readouterr().err
    assert "cannot write dated forms" in err and "pap:CAP-21" in err and named in err
    assert (root / MAP).read_bytes() == before


def test_a_dated_form_the_step_derived_resolves_and_one_it_did_not_is_named(
    unifying: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """The remode record itself cites each form: red before the step, green after it; `pap:CAP-21` is in no table."""
    assert m.main() == 1
    assert "cites pap:CAP-7, which docs/foundry/capability-id-map.yaml lacks" in capsys.readouterr().out
    assert _step(monkeypatch) == 0
    monkeypatch.setattr(sys, "argv", ["ad_citation_check.py"])
    assert m.main() == 0, capsys.readouterr().out
    memlog = planning_store.initiative_dir(unifying, "marshal") / ".memlog.md"
    memlog.write_text("- 2026-11-10 pap:CAP-7 and pap:CAP-20 as written; pap:CAP-21 is no capability.\n", encoding="utf-8")
    assert m.main() == 1
    out = capsys.readouterr().out
    assert "cites pap:CAP-21, which docs/foundry/capability-id-map.yaml lacks" in out
    assert "cites pap:CAP-7," not in out and "cites pap:CAP-20," not in out


def test_a_renamed_prefix_keeps_its_dated_citations_resolving(
    unifying: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """A ruled prefix rename derives `<old>-CAP-n` for each capability row, so a record keeps the id it wrote."""
    names = unifying / "docs/governance/canonical-names.toml"
    names.parent.mkdir(parents=True, exist_ok=True)
    names.write_text('[[term]]\nid = "product-id-prefix"\npattern = \'OLDPX\'\nuse = "UNIFY"\n', encoding="utf-8")
    memlog = planning_store.initiative_dir(unifying, "marshal") / ".memlog.md"
    memlog.write_text("- 2026-11-10 OLDPX-CAP-7 as written; OLDPX-CAP-99 is no capability.\n", encoding="utf-8")

    assert _step(monkeypatch) == 0, capsys.readouterr().err
    forms = yaml.safe_load((unifying / MAP).read_text(encoding="utf-8"))["dated_forms"]
    assert {"form": "OLDPX-CAP-7", "id": "UNIFY-CAP-7", "source": "docs/governance/canonical-names.toml:3"} in forms
    monkeypatch.setattr(sys, "argv", ["ad_citation_check.py"])
    assert m.main() == 1
    out = capsys.readouterr().out
    assert "cites OLDPX-CAP-99" in out
    assert "cites OLDPX-CAP-7," not in out


def test_a_dated_form_resolves_only_while_its_id_is_a_row_of_the_map(
    unifying: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    assert _step(monkeypatch) == 0
    monkeypatch.setattr(sys, "argv", ["ad_citation_check.py"])
    path = unifying / MAP
    text = path.read_text(encoding="utf-8")
    path.write_text(text.replace('id: "UNIFY-CAP-7"\n    source', 'id: "UNIFY-CAP-99"\n    source', 1), encoding="utf-8")
    assert m.main() == 1
    assert "cites pap:CAP-7, which docs/foundry/capability-id-map.yaml lacks" in capsys.readouterr().out
    path.write_text(text.replace("\ndated_forms:", "\ndated_forms: nope\n_x:", 1), encoding="utf-8")
    assert m.main() == 2
    assert f"cannot run: {MAP} is unreadable" in capsys.readouterr().err


def _tree(root: Path) -> dict[str, bytes]:
    return {p.relative_to(root).as_posix(): p.read_bytes() for p in sorted((root / "_bmad-output").rglob("*")) if p.is_file()}


@pytest.mark.parametrize("held_in", ["dated_forms", "cited_as"])
def test_the_folds_repair_and_write_map_keep_the_dated_forms_and_rewrite_no_dated_record(
    unifying: Path, monkeypatch: pytest.MonkeyPatch, held_in: str
) -> None:
    """Run on a scratch tree. The forms live in ``dated_forms``, outside every row's ``cited_as``: ``--repair`` reads
    only ``cited_as`` and ``write_map`` keeps the head of the map. The control plants the same forms into
    ``cited_as``, where the review found ``--repair`` rewrites the dated records that hold them."""
    import bmad_v7_fold as fold

    steward = planning_store.initiative_dir(unifying, "steward")
    plan = steward / "tickets" / "epic-x" / "tickets" / "story-y-plan.md"
    plan.parent.mkdir(parents=True)
    plan.write_text("---\nspec: spec-pyforge-unifying-strategy\n---\n\nThe board is pap:CAP-7 in the dated ledger.\n", encoding="utf-8")
    frontmatter = unifying / fold.FRONTMATTER_PY
    frontmatter.parent.mkdir(parents=True)
    frontmatter.write_bytes((REPO_ROOT / fold.FRONTMATTER_PY).read_bytes())
    if held_in == "dated_forms":
        assert _step(monkeypatch) == 0
    else:
        path = unifying / MAP
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        for row in data["capabilities"]:
            if row["id"].startswith("UNIFY-CAP-"):
                row["cited_as"].append(f"pap:CAP-{row['n']}")
        path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    before, map_before = _tree(unifying), (unifying / MAP).read_text(encoding="utf-8")

    result = fold.repair(unifying, ["steward"])
    rewritten = sorted(rel for rel, held in _tree(unifying).items() if before.get(rel) != held)
    if held_in == "cited_as":
        assert result["changed"] > 0 and any(rel.endswith(REMODE) for rel in rewritten), result
        return
    assert result["changed"] == 0 and rewritten == [], (result, rewritten)

    rows = [row for row in yaml.safe_load(map_before)["capabilities"] if row["id"].startswith("UNIFY-CAP-")]
    fold.write_map(unifying, rows)
    after = (unifying / MAP).read_text(encoding="utf-8")
    assert yaml.safe_load(after)["dated_forms"] == yaml.safe_load(map_before)["dated_forms"]
    assert after.index("\ndated_forms:") < after.index("\ncapabilities:")
    assert _tree(unifying) == before


def test_the_committed_dated_forms_are_what_the_step_derives_from_the_remode_table() -> None:
    """Never typed by hand: the map's key equals the derivation, which holds the 14 `pap:CAP-7..20` rows first and
    then one row for each capability of a renamed prefix."""
    forms = m._read_id_map(REPO_ROOT)["dated_forms"]
    assert forms == m.derive_dated_forms(REPO_ROOT)
    pairs = [(e["form"], e["id"]) for e in forms]
    assert pairs[: len(PAP)] == [(f"pap:CAP-{n}", f"UNIFY-CAP-{n}") for n in PAP]
    renamed = pairs[len(PAP) :]
    assert renamed and all(e["source"].startswith("docs/governance/canonical-names.toml:") for e in forms[len(PAP) :])
    assert all(form.rsplit("-", 1)[1] == target.rsplit("-", 1)[1] for form, target in renamed)


def test_each_row_baselined_as_a_dated_record_s_undefined_id_names_its_line_and_its_reason() -> None:
    """22 rows joined the CAP baseline once: 13 of the 4 forms no capability carries (`daf:CAP-2`, `fnr:CAP-6`,
    `spec-foundry-regenerate-not-fold CAP-7`, `spec-foundry-capability-ledger:CAP-4`) and 9 ids no requirement line
    defines. Each has the file:line of its first citation, which still holds the token, and one reason."""
    baseline = json.loads((REPO_ROOT / "scripts" / ".cap-citation-baseline.json").read_text(encoding="utf-8"))
    reasons = baseline["reasons"]
    assert set(reasons) <= set(baseline["known"])
    assert len(reasons) == 22
    forms = set()
    for row, why in reasons.items():
        assert why["reason"] == NO_TARGET, row
        file, line = why["at"].rsplit(":", 1)
        token = row.split(" cites ", 1)[1].removeprefix("bare ").split(", ", 1)[0]
        forms.add(token)
        assert row.split(": ", 1)[1].startswith(file), row
        assert token in (REPO_ROOT / file).read_text(encoding="utf-8").splitlines()[int(line) - 1], row
    assert {t for t in forms if not t.startswith(("CAP-", "STW-"))} == {
        "daf:CAP-2", "fnr:CAP-6", "spec-foundry-regenerate-not-fold CAP-7", "spec-foundry-capability-ledger:CAP-4",
    }
    assert len([t for t in forms if t.startswith(("CAP-", "STW-"))]) == 9


def test_writing_the_cap_baseline_keeps_the_reasons_of_the_rows_still_found(
    isolated: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    path = isolated / ".cap-citation-baseline.json"
    monkeypatch.setattr(sys, "argv", ["ad_citation_check.py", "--write-cap-baseline"])
    assert m.main() == 0
    known = json.loads(path.read_text(encoding="utf-8"))["known"]
    why = {"at": "x.md:1", "reason": NO_TARGET}
    path.write_text(json.dumps({"recorded": "2026-01-01", "known": known, "reasons": {known[0]: why, "a row since fixed": why}}),
                    encoding="utf-8")
    assert m.main() == 0
    assert json.loads(path.read_text(encoding="utf-8"))["reasons"] == {known[0]: why}


# --- marshal Story 123.1: station source is held to the same rule as planning prose -------------------------------


def _source(tmp_path: Path, package: str, name: str, text: str) -> Path:
    path = tmp_path / "src" / "shared" / "packages" / package / "src" / "pyforge" / "fixture" / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


@pytest.fixture
def clean(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """The fixture store with no broken planning citation, a spine that also defines the qualified
    ``suite:AD-9`` and ``canopy:AD-14``, and a second initiative, atlas, so only source findings show."""
    marshal = _store(tmp_path, n_ad=0, n_cap=0)
    spine = next(marshal.glob("architecture-*/architecture-*.md"))
    spine.write_text(
        spine.read_text(encoding="utf-8") + "\n#### suite:AD-9 — A satellite decision\n\n#### canopy:AD-14 — Another\n",
        encoding="utf-8",
    )
    other = _initiative(tmp_path, "atlas") / "architecture-pyforge-atlas-2026-01-01"
    other.mkdir()
    (other / f"{other.name}.md").write_text("# Spine\n\n### AD-24 — The other initiative's decision\n", encoding="utf-8")
    _patch(tmp_path, monkeypatch)
    return tmp_path


def test_a_bare_tag_in_station_source_that_its_own_spine_lacks_is_a_finding(
    clean: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    _source(clean, "pyforge-marshal", "ok.py", "# AD-1 is this station's own decision\n")
    _source(clean, "pyforge-marshal", "bad.py", "# the AD-9 module roster is another spine's\n")
    assert m.main() == 1
    out = capsys.readouterr().out
    assert "SOURCE: pyforge-marshal: src/shared/packages/pyforge-marshal/src/pyforge/fixture/bad.py cites bare AD-9" in out
    assert "ok.py" not in out


def test_a_qualified_tag_that_resolves_is_not_a_finding(clean: Path) -> None:
    _source(
        clean,
        "pyforge-marshal",
        "qualified.py",
        "# suite:AD-9 by colon, canopy AD-14 by space, pyforge-atlas:AD-24 by initiative,\n"
        "# spec-pyforge-marshal:AD-1 by the station Spec's name\n",
    )
    assert m.main() == 0


@pytest.mark.parametrize(
    ("line", "named"),
    [
        ("# suit:AD-9 is a typo of the prefix\n", "cites suit:AD-9, and no spine is named `suit`"),
        ("# suite:AD-99 is an id that spine lacks\n", "cites suite:AD-99, which `suite` does not define"),
        ("# pyforge-atlas:AD-7 is an id that initiative lacks\n", "cites pyforge-atlas:AD-7, which `pyforge-atlas` does not define"),
        ("# canopy AD-15 is an id the canopy lacks\n", "cites canopy:AD-15, which `canopy` does not define"),
    ],
)
def test_a_qualified_tag_that_does_not_resolve_is_a_finding(
    clean: Path, capsys: pytest.CaptureFixture[str], line: str, named: str
) -> None:
    _source(clean, "pyforge-marshal", "wrong.py", line)
    assert m.main() == 1
    assert named in capsys.readouterr().out


@pytest.mark.parametrize(
    "line",
    ["# the roster AD-9 names is another spine's\n", "# the test suite AD-9 must not read as qualified\n", "# Canopy AD-9\n"],
)
def test_a_word_before_a_tag_is_not_a_qualifier(clean: Path, capsys: pytest.CaptureFixture[str], line: str) -> None:
    _source(clean, "pyforge-marshal", "prose.py", line)
    assert m.main() == 1
    assert "prose.py cites bare AD-9" in capsys.readouterr().out


def test_a_source_finding_is_never_absolved_by_the_baseline(
    clean: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """``--write-baseline`` records prose debt only: a source finding still fails on the next run."""
    _source(clean, "pyforge-marshal", "bad.py", "# AD-9 is another spine's\n")
    monkeypatch.setattr(sys, "argv", ["ad_citation_check.py", "--write-baseline"])
    assert m.main() == 0
    assert json.loads((clean / ".ad-citation-baseline.json").read_text(encoding="utf-8"))["known"] == []
    monkeypatch.setattr(sys, "argv", ["ad_citation_check.py"])
    capsys.readouterr()
    assert m.main() == 1
    assert "bad.py cites bare AD-9" in capsys.readouterr().out


def test_a_kernel_package_is_held_to_its_home_initiative_s_spine(
    clean: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """``pyforge-core`` has no initiative of its own; ``_SOURCE_HOME`` names the one its Spec lives in."""
    monkeypatch.setattr(m, "_SOURCE_HOME", {"pyforge-core": "pyforge-marshal"})
    _source(clean, "pyforge-core", "home.py", "# AD-1 resolves in the home initiative; AD-7 does not\n")
    assert m.main() == 1
    out = capsys.readouterr().out
    assert "home.py cites bare AD-7" in out and "AD-1," not in out


def test_a_package_with_no_home_initiative_is_a_finding_and_tests_are_not_scanned(
    clean: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    tests = clean / "src" / "shared" / "packages" / "pyforge-marshal" / "tests" / "test_x.py"
    tests.parent.mkdir(parents=True)
    tests.write_text("# a fixture may quote AD-99\n", encoding="utf-8")
    assert m.main() == 0
    _source(clean, "pyforge-orphan", "x.py", "# anything\n")
    assert m.main() == 1
    assert "pyforge-orphan: no initiative `pyforge-orphan`" in capsys.readouterr().out


def test_the_two_kernel_packages_are_homed_in_marshals_project() -> None:
    assert m._SOURCE_HOME == {"pyforge-core": "pyforge-marshal", "pyforge-testing-kit": "pyforge-marshal"}


def test_the_committed_baseline_holds_no_source_row() -> None:
    known = json.loads((REPO_ROOT / "scripts" / ".ad-citation-baseline.json").read_text(encoding="utf-8"))["known"]
    assert [row for row in known if "src/shared/packages" in row] == []


def test_a_planted_form_of_before_the_move_fails(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """Story 246.1: cap_citation_check folds into this detector, so a planted old form fails here."""
    tests_dir = str(Path(__file__).resolve().parent)
    if tests_dir not in sys.path:
        sys.path.insert(0, tests_dir)
    from test_cap_citation_check import PAGE, PLANTED, _repo

    root = _repo(tmp_path, {PAGE: PLANTED})
    monkeypatch.setattr(m, "ROOT", root)
    monkeypatch.setattr(sys, "argv", ["ad_citation_check.py"])
    code = m.main()
    out = capsys.readouterr().out
    assert code == 1, out
    assert "form of before the move" in out
