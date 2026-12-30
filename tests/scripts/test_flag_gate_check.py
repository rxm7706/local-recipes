"""Unit tests for ``scripts/flag_gate_check.py`` -- the flag gate (doctor Story 34.2,
FTFLAG-CAP-2; the two-state-test check is Story 34.5, FTFLAG-CAP-4's gate clause).

One test per acceptance-criteria row and per I/O-matrix row of each story spec. Every judgement runs
against a fixture repo written under ``tmp_path`` (its own roster, baseline, tree, ``src/`` and
``scripts/``), so no test depends on which flags or stories the live tree holds today; the two live-tree
tests pin only the properties that hold whatever stories the tree carries.

Doctor Story 83.6: the gate's subjects are the planning store's plans, and the story files of entries with no plan,
listed through Doctor's store adapter. Each fixture's store is built by the testing kit's builder (marshal Story
139.3): ``_spec`` adds one entry to its station's initiative, rebuilds the store and then writes the plan's text,
since the kit writes only frontmatter that parses and some cases need a block that does not.

The suite runs from ``pyforge-guild`` (``pixi run -e pyforge-guild python -m pytest
tests/scripts/test_flag_gate_check.py -q``), and in CI from ``scripts-lib-test`` (the ``scripts-suite`` lane's
``pyforge-guild`` step). ``pyforge-ci`` is stdlib-only (steward Story 103.3), so ``pytest.importorskip("yaml")``
skips the file there; it mirrors ``test_flag_rule.py``.
"""

from __future__ import annotations

import ast
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

pytest.importorskip("yaml")
kit = pytest.importorskip("pyforge.testing_kit.ticket_store")
planning_store = pytest.importorskip("pyforge.core.planning_store")

REPO_ROOT = Path(__file__).resolve().parents[2]
_SCRIPTS_DIR = REPO_ROOT / "scripts"
if str(_SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS_DIR))

import detectors  # noqa: E402
import flag_gate_check  # noqa: E402
import flag_rule  # noqa: E402

GATE = _SCRIPTS_DIR / "flag_gate_check.py"
ORPHAN_KEY = "pyforge.test.orphan"

FLAG_BLOCK = """\
flag:
  key: {key}
  provider: openfeature-file
  default: {{production: off, staging: on, dev: on}}
  scope: global
  fallback: "the legacy behaviour"
  cleanup: 90 days after ON in every environment (Q4)
"""

git = shutil.which("git")


def _fixture(
    tmp_path: Path,
    *,
    exemptions=("alpha", "beta"),
    baseline=(),
    tree_keys=(),
    rule_date: str | None = "2026-09-28",
) -> Path:
    """A repo root with its own roster, baseline, tree and planning store (an initiative with no epic until ``_spec``
    adds one); no `src/`, no `scripts/`."""
    gov = tmp_path / "docs" / "governance"
    gov.mkdir(parents=True, exist_ok=True)
    (gov / "guild-roster.json").write_text(
        json.dumps({"flag_exemptions": list(exemptions)}), encoding="utf-8"
    )
    document: dict = {"specs": sorted(baseline)}
    if rule_date is not None:
        document["rule_date"] = rule_date
    (gov / "flag-rule-baseline.json").write_text(json.dumps(document), encoding="utf-8")
    tree = tmp_path / "src" / "platform" / "config" / "flags.json"
    tree.parent.mkdir(parents=True, exist_ok=True)
    flags = {key: _boolean_flag_entry(key) for key in tree_keys}
    tree.write_text(json.dumps({"flags": flags}, indent=2), encoding="utf-8")
    _build_store(tmp_path)
    return tmp_path


#: Per fixture root: station -> (epic id, entry id) -> (title, kind, text, story frontmatter, v6 key).
_STORES: dict[
    Path,
    dict[str, dict[tuple[int, int], tuple[str, str, str | None, dict, str | None]]],
] = {}


def _build_store(root: Path):
    """Build ``root``'s store from what ``_spec`` and ``_story_file`` added, then write each file's own text."""
    stations = _STORES.setdefault(root, {})
    initiatives = []
    for station in stations or {"doctor": {}}:
        epics: dict[int, list] = {}
        for (epic, entry), (title, kind, _text, story, v6_key) in sorted(
            stations.get(station, {}).items()
        ):
            epics.setdefault(epic, []).append(
                kit.Entry(
                    id=entry,
                    title=title,
                    v6_key=v6_key,
                    plan=kit.Plan() if kind == "plan" else None,
                    story=story if kind == "story" else None,
                )
            )
        initiatives.append(
            kit.Initiative(
                name=station,
                epics=tuple(
                    kit.Epic(id=e, title=f"Epic {e}", entries=tuple(es))
                    for e, es in sorted(epics.items())
                ),
            )
        )
    built = kit.build_store(root, initiatives)
    for station, entries in stations.items():
        for (epic, entry), (_title, kind, text, _story, _v6) in entries.items():
            ref = f"{station}:{epic}.{entry}"
            path = built.plans[ref] if kind == "plan" else built.story_files[ref]
            if text is not None:
                path.write_text(text, encoding="utf-8")
    return built


def _add_entry(
    root: Path, project: str, name: str, kind: str, text: str | None, story: dict
) -> str:
    """Add an entry to ``project``'s initiative, numbered from ``name`` (``spec-<epic>-<entry>-...``), rebuild the
    store and return the repo-relative path of the entry's plan (``kind`` ``plan``) or story file."""
    station = project.removeprefix("pyforge-")
    match = re.match(r"^spec-(\d+)-(\d+)-", name)
    epic, entry = (int(match.group(1)), int(match.group(2))) if match else (1, 1)
    entries = _STORES.setdefault(root, {}).setdefault(station, {})
    title = Path(name).stem
    while (epic, entry) in entries and entries[(epic, entry)][0] != title:
        entry += 1
    v6_key = title.removeprefix("spec-") if match else None
    if text is not None and kind == "plan":
        text = text.replace("---\n", f"---\nticket: {entry}\n", 1)
    entries[(epic, entry)] = (title, kind, text, story, v6_key)
    built = _build_store(root)
    ref = f"{station}:{epic}.{entry}"
    path = built.plans[ref] if kind == "plan" else built.story_files[ref]
    return path.relative_to(root).as_posix()


def _boolean_flag_entry(
    key: str,
    *,
    default_variant: str = "on",
    owner: str | None = None,
    story: str = "fixture-story",
    on_everywhere: str = "",
) -> dict:
    """One boolean flag with the Story 76.2 metadata shape the gate reads (Story 34.3). ``owner`` defaults to the
    key's ``pyforge.<station>.`` prefix, so a fixture never disagrees with it by accident (Story 34.7)."""
    return {
        "state": "ENABLED",
        "variants": {"on": True, "off": False},
        "defaultVariant": default_variant,
        "metadata": {
            "owner": owner
            if owner is not None
            else (flag_gate_check.prefix_station(key) or "doctor"),
            "story": story,
            "created": "2026-09-01",
            "on_everywhere": on_everywhere,
            "cleanup_by": "",
        },
    }


def _write_overlays(root: Path, overlays: dict) -> None:
    path = root / "src" / "platform" / "config" / "flag-overlays.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(overlays, indent=2), encoding="utf-8")


def _patch_tree_flag(root: Path, key: str, entry: dict) -> None:
    path = root / "src" / "platform" / "config" / "flags.json"
    payload = json.loads(path.read_text(encoding="utf-8"))
    payload.setdefault("flags", {})[key] = entry
    path.write_text(json.dumps(payload, indent=2), encoding="utf-8")


def _spec(
    root: Path,
    frontmatter: str = "",
    *,
    name: str = "spec-1-1-a-story.md",
    project: str = "pyforge-doctor",
    type_: str = "feature",
    status: str = "backlog",
    body: str = "body\n",
) -> str:
    """Write one story's build plan under ``root``'s store and return its repo-relative posix path (doctor Story
    83.6: the entry ``name`` numbers, in ``project``'s initiative)."""
    return _add_entry(
        root,
        project,
        name,
        "plan",
        f"---\ntitle: a story\ntype: {type_}\nstatus: {status}\n{frontmatter}---\n\n{body}",
        {},
    )


def _story_file(
    root: Path,
    frontmatter: str = "",
    *,
    name: str = "spec-1-1-a-story.md",
    project: str = "pyforge-doctor",
    fields: dict | None = None,
) -> str:
    """Write the story file of an entry with no plan (doctor Story 83.6), its frontmatter the kit's keys, ``fields``
    (a converted story file's ``v6_type: feature`` by default) and ``frontmatter`` (a flag block's text) before the
    closing fence; return its repo-relative posix path."""
    rel = _add_entry(
        root,
        project,
        name,
        "story",
        None,
        dict(fields if fields is not None else {"v6_type": "feature"}),
    )
    path = root / rel
    head, rest = path.read_text(encoding="utf-8")[4:].split("\n---\n", 1)
    text = f"---\n{head}\n{frontmatter}---\n{rest}"
    path.write_text(text, encoding="utf-8")
    entries = _STORES[root][project.removeprefix("pyforge-")]
    (key,) = [
        k
        for k, item in entries.items()
        if item[1] == "story" and item[0] == Path(name).stem
    ]
    entries[key] = (
        *entries[key][:2],
        text,
        *entries[key][3:],
    )  # kept across the next rebuild
    return rel


def _write(root: Path, rel: str, text: str = "") -> Path:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def _run(
    root: Path, *args: str, capsys: pytest.CaptureFixture[str]
) -> tuple[int, str, str]:
    rc = flag_gate_check.main(["--root", str(root), *args])
    captured = capsys.readouterr()
    return rc, captured.out, captured.err


def _tree_json(
    root: Path, capsys: pytest.CaptureFixture[str], *args: str
) -> tuple[int, dict]:
    rc, out, _ = _run(root, "--json", *args, capsys=capsys)
    return rc, json.loads(out)


def _kinds(payload: dict) -> list[str]:
    return [f["kind"] for f in payload["findings"]]


# The two-state test (Story 34.5): what a `done` flagged spec's Verification must name, and what that test holds.

KEY = "pyforge.test.landed"

KIT_TEST = """\
from pyforge.testing_kit.flags import flag_states


@flag_states("{key}")
def test_the_thing(flag_provider):
    assert True
"""
TWO_TREES_TEST = """\
KEY = "{key}"


def test_on(tmp_path):
    _flagd_tree("on")


def test_off(tmp_path):
    _flagd_tree("off")
"""


def _write_test(
    root: Path, key: str, template: str, *, rel: str = "tests/test_flagged.py"
) -> str:
    """Write a test file holding ``template`` for ``key``; return its repo-relative path."""
    _write(root, rel, template.format(key=key))
    return rel


def _verification(*names: str) -> str:
    """A story-spec body whose `## Verification` runs each named test file."""
    commands = "".join(
        f"- `python -m pytest {name} -q` -- expected: pass\n" for name in names
    )
    return f"## Verification\n\n**Commands:**\n{commands}\n## Review Triage Log\n"


def _landed_root(tmp_path: Path, key: str = KEY) -> Path:
    """A fixture whose tree holds ``key`` and whose ``src/`` reads it: a landed spec has no other finding."""
    root = _fixture(tmp_path, tree_keys=[key])
    _write(root, "src/pkg/reader.py", f'flag("{key}")\n')
    _write_overlays(
        root,
        {
            "dev": {key: "on"},
            "staging": {key: "on"},
            "production": {key: "off"},
        },
    )
    return root


def _landed_spec(
    root: Path,
    body: str,
    *,
    name: str = "spec-1-1-landed.md",
    status: str = "done",
    key: str = KEY,
) -> str:
    return _spec(root, FLAG_BLOCK.format(key=key), name=name, status=status, body=body)


# --- new feature, no block ------------------------------------------------------------------


def test_a_post_rule_feature_with_neither_exits_1_with_one_fail_naming_the_spec_and_the_missing_block(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path)
    rel = _spec(root)

    rc, out, _ = _run(root, capsys=capsys)

    fails = [
        ln
        for ln in out.splitlines()
        if ln.startswith("[flag-gate] fail -- flag-missing")
    ]
    assert rc == 1
    assert len(fails) == 1
    assert rel in fails[0]
    assert "`flag:` block" in fails[0]
    assert "`flag-exempt:`" in fails[0]
    assert out.splitlines()[-1].startswith("[flag-gate] fail --")


def test_a_post_rule_feature_with_a_partial_block_is_flag_missing_and_names_each_missing_field(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path)
    _spec(root, "flag:\n  key: pyforge.test.partial\n  provider: openfeature-file\n")

    rc, payload = _tree_json(root, capsys)

    assert rc == 1
    assert _kinds(payload) == ["flag-missing"]
    message = payload["findings"][0]["message"]
    assert all(
        f"`{field}`" in message for field in ("default", "scope", "fallback", "cleanup")
    )


# --- backlog feature, no block: a warning under its station ----------------------------------


def test_the_same_spec_in_the_baseline_exits_0_with_one_warn_naming_it_under_its_station(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path)
    rel = _spec(root, project="pyforge-scribe")
    _fixture(tmp_path, baseline=[rel])

    rc, out, _ = _run(root, capsys=capsys)

    lines = out.splitlines()
    warn_lines = [ln for ln in lines if ln.startswith("[flag-gate] warn --")]
    assert rc == 0
    assert len(warn_lines) == 1
    assert "pyforge-scribe" in warn_lines[0]
    assert f"    {rel}" in lines
    assert not [ln for ln in lines if ln.startswith("[flag-gate] fail")]
    assert lines[-1].startswith("[flag-gate] ok --")


def test_warnings_group_by_station_and_a_default_run_lists_a_few_while_verbose_lists_all(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path)
    rels = [
        _spec(root, name=f"spec-1-{n}-story.md", project="pyforge-atlas")
        for n in range(1, 6)
    ]
    rels.append(_spec(root, name="spec-2-1-other.md", project="pyforge-herald"))
    _fixture(tmp_path, baseline=rels)

    rc, out, _ = _run(root, capsys=capsys)
    rc_verbose, out_verbose, _ = _run(root, "-v", capsys=capsys)

    assert rc == rc_verbose == 0
    assert "pyforge-atlas: 5 pre-rule" in out
    assert "pyforge-herald: 1 pre-rule" in out
    assert "... and 2 more (-v lists them all)" in out
    assert all(f"    {rel}" in out_verbose.splitlines() for rel in rels)
    assert "more (-v lists them all)" not in out_verbose


def test_the_json_report_lists_every_pre_rule_warning_with_its_station(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path)
    rels = [
        _spec(root, name=f"spec-1-{n}-story.md", project="pyforge-mason")
        for n in range(1, 6)
    ]
    _fixture(tmp_path, baseline=rels)

    rc, payload = _tree_json(root, capsys)

    assert rc == 0
    assert payload["verdict"] == "warn"
    assert payload["rule_date"] == "2026-09-28"
    assert payload["specs_judged"] == 5
    assert [f["station"] for f in payload["findings"]] == ["pyforge-mason"] * 5
    assert {f["path"] for f in payload["findings"]} == set(rels)


# --- fix / chore / docs: nothing (Q1) --------------------------------------------------------


@pytest.mark.parametrize("kind", ["fix", "chore", "docs"])
def test_a_fix_chore_or_docs_spec_needs_no_flag_even_after_the_rule_date(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], kind: str
):
    root = _fixture(tmp_path)
    _spec(root, type_=kind)

    rc, payload = _tree_json(root, capsys)

    assert rc == 0
    assert payload["findings"] == []
    assert payload["verdict"] == "pass"


def test_a_pre_rule_fix_spec_is_not_warned_about(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path)
    rel = _spec(root, type_="fix")
    _fixture(tmp_path, baseline=[rel])

    rc, payload = _tree_json(root, capsys)

    assert rc == 0
    assert payload["findings"] == []


def test_a_done_or_superseded_pre_rule_feature_spec_is_not_warned_about(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    """Story 51.1: the warned population is the live pre-rule stories (ruling 3, 2026-09-28); a done story's
    capability is retrofitted at the CAP, and its spec is never rewritten."""
    root = _fixture(tmp_path)
    done = _spec(root, status="done")
    superseded = _spec(root, name="spec-1-2-b-story.md", status="superseded")
    live = _spec(root, name="spec-1-3-c-story.md", status="blocked")
    _fixture(tmp_path, baseline=[done, superseded, live])

    rc, payload = _tree_json(root, capsys)

    assert rc == 0
    assert _kinds(payload) == ["flag-pre-rule"]
    assert payload["findings"][0]["path"] == live
    # Doctor Story 83.6: v7's `built` is judged as `done` is, and `dropped` is v7's `superseded` (ruling (af)).
    assert flag_gate_check.ENDED_STORY_STATUSES == {
        "done",
        "built",
        "superseded",
        "dropped",
    }


def test_a_memlog_and_a_folder_spec_file_are_not_story_specs(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path)
    base = "_bmad-output/projects/pyforge-doctor/planning-artifacts/specs"
    _write(root, f"{base}/spec-1-1-a-story.memlog.md", "---\ntype: feature\n---\n")
    _write(root, f"{base}/spec-a-folder/SPEC.md", "---\ntype: feature\n---\n")

    rc, payload = _tree_json(root, capsys)

    assert rc == 0
    assert payload["specs_judged"] == 0
    assert payload["findings"] == []


# --- flagged and exempt specs pass ------------------------------------------------------------


def test_a_full_flag_block_and_a_listed_exemption_both_pass(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path, tree_keys=["pyforge.test.flagged"])
    _spec(
        root, FLAG_BLOCK.format(key="pyforge.test.flagged"), name="spec-1-1-flagged.md"
    )
    _spec(root, "flag-exempt: alpha\n", name="spec-1-2-exempt.md")
    _write(root, "src/pkg/reader.py", 'flag("pyforge.test.flagged")\n')

    rc, payload = _tree_json(root, capsys)

    assert rc == 0
    assert payload["findings"] == []
    assert payload["specs_judged"] == 2


# --- unknown exemption ------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("name", "kwargs", "baselined"),
    [
        ("post-rule feature", {}, False),
        ("pre-rule feature", {}, True),
        ("post-rule fix", {"type_": "fix"}, False),
        ("post-rule docs", {"type_": "docs"}, False),
    ],
)
def test_an_unknown_exemption_on_any_spec_is_one_fail_naming_the_value(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
    name: str,
    kwargs: dict,
    baselined: bool,
):
    root = _fixture(tmp_path)
    rel = _spec(root, "flag-exempt: someday\n", **kwargs)
    if baselined:
        _fixture(tmp_path, baseline=[rel])

    rc, payload = _tree_json(root, capsys)

    assert rc == 1, name
    assert _kinds(payload) == ["flag-exempt-unknown"], name
    finding = payload["findings"][0]
    assert finding["path"] == rel
    assert "`flag-exempt: someday`" in finding["message"]
    assert "alpha, beta" in finding["message"]


def test_an_unknown_exemption_is_named_in_the_text_report(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path)
    _spec(root, "flag-exempt: someday\n")

    rc, out, _ = _run(root, capsys=capsys)

    assert rc == 1
    assert (
        len([ln for ln in out.splitlines() if ln.startswith("[flag-gate] fail --")])
        == 2
    )  # the finding, then the summary
    assert "someday" in out


def test_a_blank_exemption_stays_neither_and_a_doubled_declaration_is_never_an_unknown_value(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path)
    _spec(root, "flag-exempt:\n", name="spec-1-1-blank.md")
    _spec(
        root,
        FLAG_BLOCK.format(key="pyforge.test.both") + "flag-exempt: someday\n",
        name="spec-1-2-both.md",
    )

    rc, payload = _tree_json(root, capsys)

    assert rc == 1
    assert _kinds(payload) == ["flag-missing", "flag-missing"]
    assert any("declares exactly one" in f["message"] for f in payload["findings"])
    assert any("`flag-exempt:` is empty" in f["message"] for f in payload["findings"])


# --- landed, key missing ----------------------------------------------------------------------


def test_a_done_flagged_spec_whose_key_the_tree_lacks_is_one_fail_naming_the_key(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path, tree_keys=["pyforge.test.other"])
    body = _verification(_write_test(root, KEY, KIT_TEST))
    rel = _spec(root, FLAG_BLOCK.format(key=KEY), status="done", body=body)
    _write(root, "src/pkg/reader.py", 'flag("pyforge.test.other")\n')

    rc, payload = _tree_json(root, capsys)

    assert rc == 1
    assert _kinds(payload) == ["flag-key-not-in-tree"]
    finding = payload["findings"][0]
    assert finding["path"] == rel
    assert finding["key"] == KEY
    assert f"`{KEY}`" in finding["message"]


# --- a retired key (doctor Story 34.7, CAP-2's retirement path; herald Story 42.3 was the first) -------------

RETIRED = "pyforge.warden.retired"  # owned by the `warden` station: its `pyforge.<station>.` prefix
OWNER_PROJECT = "pyforge-warden"  # doctor Story 83.6: a station's initiative (the store holds no `test` initiative)
RETIRE_BLOCK = f"flag-exempt: alpha\nretires-flag: {RETIRED}\n"


#: Stands for the owning station's marshal policy in a case table; ``_policy_rel`` names it under a root.
_POLICY = "<the owning initiative's marshal-policy.toml>"


def _policy_rel(root: Path) -> str:
    """The owning station's ``marshal-policy.toml``, beside its initiative's ticket (doctor Story 83.6), named from
    the planning store's resolver and the file's own name, never from the gate under test."""
    folder = planning_store.initiative_dir(root, OWNER_PROJECT)
    return (folder / "marshal-policy.toml").relative_to(root).as_posix()


def _retired_root(tmp_path: Path) -> tuple[Path, str]:
    """The tree no longer holds ``RETIRED``; the `done` spec that introduced it still names it."""
    root = _fixture(tmp_path, tree_keys=["pyforge.test.other"])
    _write(root, "src/pkg/reader.py", 'flag("pyforge.test.other")\n')
    landed = _spec(
        root,
        FLAG_BLOCK.format(key=RETIRED),
        name="spec-1-1-landed.md",
        project=OWNER_PROJECT,
        status="done",
        body=_verification("tests/test_gone_with_the_flag.py"),
    )
    return root, landed


def test_the_owners_retirement_of_a_key_no_reader_names_leaves_its_done_spec_unjudged(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    """A story spec of the key's owning station declares `retires-flag: <key>`; with the key out of the tree and
    no reader left, the `done` spec that introduced it is history -- no not-in-tree finding and no missing-test
    finding (its tests left with the flag)."""
    root, landed = _retired_root(tmp_path)

    rc, payload = _tree_json(root, capsys)
    assert rc == 1
    assert sorted(_kinds(payload)) == ["flag-key-not-in-tree", "flag-test-file-missing"]
    assert {f["path"] for f in payload["findings"]} == {landed}

    retire = _spec(
        root,
        RETIRE_BLOCK,
        name="spec-1-2-retire.md",
        project=OWNER_PROJECT,
        status="backlog",
    )
    rc, payload = _tree_json(root, capsys)
    assert rc == 0
    assert payload["findings"] == []
    for rel in (landed, retire):
        rc, out, _ = _run(root, "--spec", rel, capsys=capsys)
        assert (rc, json.loads(out)["verdict"]) == (0, "pass")


def test_a_reader_left_on_a_retired_key_is_one_fail_per_reader_file(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    """The leak the review proved: the key leaves the tree, a reader still calls `read_boolean` on it and silently
    gets the default. Every reader file that names the key is a FAIL; tests, `*.md`, and a longer or dotted name
    that merely starts with the key (`_two`, `.head`) are not reads of it."""
    root, _landed = _retired_root(tmp_path)
    retire = _spec(
        root,
        RETIRE_BLOCK,
        name="spec-1-2-retire.md",
        project=OWNER_PROJECT,
        status="done",
    )
    host = _write(
        root, "src/pkg/host.py", f'enabled = read_boolean("{RETIRED}", default=False)\n'
    )
    script = _write(root, "scripts/export_host.py", f"KEY = '{RETIRED}'\n")
    _write(root, "src/pkg/tests/test_host.py", f'read_boolean("{RETIRED}")\n')
    _write(root, "src/pkg/README.md", f"`{RETIRED}` was retired\n")
    _write(root, "src/pkg/longer.py", f'read_boolean("{RETIRED}_two")\n')
    _write(root, "src/pkg/partition.py", f'_PARTITION_HEAD_KEY = b"{RETIRED}.head"\n')

    rc, payload = _tree_json(root, capsys)

    assert rc == 1
    assert _kinds(payload) == ["flag-retired-still-read", "flag-retired-still-read"]
    assert [f["path"] for f in payload["findings"]] == [
        script.relative_to(root).as_posix(),
        host.relative_to(root).as_posix(),
    ]
    finding = payload["findings"][0]
    assert finding["key"] == RETIRED
    assert finding["station"] == OWNER_PROJECT
    assert retire in finding["message"]
    assert "silently returns its default" in finding["message"]

    rc_retire, out_retire, _ = _run(root, "--spec", retire, capsys=capsys)
    assert rc_retire == 1
    spec_payload = json.loads(out_retire)
    assert spec_payload["verdict"] == "red"
    assert [f["kind"] for f in spec_payload["findings"]] == [
        "flag-retired-still-read"
    ] * 2

    host.unlink()
    script.unlink()
    rc, payload = _tree_json(root, capsys)
    assert (rc, payload["findings"]) == (0, [])


@pytest.mark.parametrize(
    ("rel", "text"),
    [
        (
            "docsite/tools/k.py",
            'FLAG_KEY = "{key}"\nenabled = read_boolean(FLAG_KEY)\n',
        ),
        ("docsite/content/site.yml", "nav:\n  - title: Status\n    flag: {key}\n"),
        (
            ".github/workflows/pages.yml",
            "    run: python -c \"read_boolean('{key}')\"\n",
        ),
        ("pixi.toml", '[tasks.export]\ncmd = "python -m reader --flag {key}"\n'),
        ("docs-site/src/lib/flags.ts", 'export const FLAG = "{key}";\n'),
        ("_bmad/custom/bmad-build.toml", 'persistent_facts = ["read {key} first"]\n'),
        ("src/pkg/docs/k.py", 'read_boolean("{key}")\n'),
        ("src/pkg/fixtures/k.py", 'read_boolean("{key}")\n'),
        ("src/pkg/host.py", "# {key} was retired here\n"),
        ("docs-site/src/data/board.spec.json", '{{"flag": "{key}"}}\n'),
        (_POLICY, 'verify_commands = ["python -m reader --flag {key}"]\n'),
        (_POLICY, "broken = [\n# {key}\n"),
    ],
)
def test_a_reader_anywhere_that_can_act_on_a_flag_is_found(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], rel: str, text: str
):
    """The walk reads every tracked file that can act on a flag, not only `src/` and `scripts/`: site code and
    content, workflows, task files and BMAD config (the review's proof cases). A root the orphan check skips
    is a false red there and would be a silent green here. A comment counts; a `*.spec.json` is data, not a test;
    a marshal policy's values are read (dispatch runs them), and one that does not parse is read whole."""
    root, _landed = _retired_root(tmp_path)
    _spec(root, RETIRE_BLOCK, name="spec-1-2-retire.md", project=OWNER_PROJECT)
    rel = _policy_rel(root) if rel == _POLICY else rel
    _write(root, rel, text.format(key=RETIRED))

    rc, payload = _tree_json(root, capsys)

    assert rc == 1
    assert [(f["kind"], f["path"]) for f in payload["findings"]] == [
        ("flag-retired-still-read", rel)
    ]


@pytest.mark.parametrize(
    ("rel", "text"),
    [
        ("_bmad-output/brainstorming/notes.yaml", "flag: {key}\n"),
        ("archive/docsite/tools/k.py", 'read_boolean("{key}")\n'),
        ("docs/dreams/a-dream.md", "`{key}` retired\n"),
        ("presentations/deck/facts.yaml", "flag: {key}\n"),
        (".agents/memory/project/a.md", "{key}\n"),
        ("recipes/pkg/recipe.yaml", "about: {key}\n"),
        ("scripts/.spec-surface-baseline.json", '{{"x": "{key}"}}\n'),
        ("docs/how-to/a.md", "set `{key}`\n"),
        ("src/pkg/tests/test_absence.py", 'RETIRED_FLAG = "{key}"\n'),
        ("src/pkg/test/helper.py", 'read_boolean("{key}")\n'),
        ("docs-site/src/lib/flags.test.ts", 'expect("{key}")\n'),
        ("docs-site/src/lib/flags.spec.ts", 'expect("{key}")\n'),
        ("src/pkg/k_test.py", 'read_boolean("{key}")\n'),
        ("src/pkg/conftest.py", 'read_boolean("{key}")\n'),
        (
            "src/pkg/module_user.py",
            "from {key} import enabled\nimport {key} as k\nm = import_module('{key}')\n",
        ),
        ("docs-site/src/components/board.test.jsx", 'expect("{key}")\n'),
        (
            _POLICY,
            '# {key} was retired by Story 9.9\nverify_commands = ["pytest -q"]\n',
        ),
    ],
)
def test_the_record_prose_tests_and_import_lines_are_not_readers(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], rel: str, text: str
):
    """Not readers: the planning and history record, the recipe factory, the spec-surface baseline, prose, tests
    (so a retiring story's own absence test never reds), and a module path named like the key on an import line
    or in `import_module(...)`."""
    root, _landed = _retired_root(tmp_path)
    _spec(root, RETIRE_BLOCK, name="spec-1-2-retire.md", project=OWNER_PROJECT)
    rel = _policy_rel(root) if rel == _POLICY else rel
    _write(root, rel, text.format(key=RETIRED))

    rc, payload = _tree_json(root, capsys)

    assert (rc, payload["findings"]) == (0, [])


def test_a_binary_file_is_never_read_for_a_key(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root, _landed = _retired_root(tmp_path)
    _spec(root, RETIRE_BLOCK, name="spec-1-2-retire.md", project=OWNER_PROJECT)
    path = root / "docsite" / "assets" / "logo.png"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(b"\x89PNG\0\0" + RETIRED.encode("utf-8"))

    rc, payload = _tree_json(root, capsys)

    assert (rc, payload["findings"]) == (0, [])


def test_the_reader_boundary_is_the_two_state_readers_boundary() -> None:
    """One definition of "names the key" in the gate (`key_pattern`, shared with `_names_key`)."""
    key = "pyforge.atlas.dependency_history"
    for text in (f'"{key}"', f"`{key}`", f"{key}.", f"read_boolean('{key}')"):
        assert flag_gate_check._names_key(text, key), text
    for text in (f"{key}.head", f"{key}_two", f"{key}-two", f"x.{key}", f"x{key}"):
        assert not flag_gate_check._names_key(text, key), text
        assert not flag_gate_check.key_pattern(key).search(text), text


def test_a_retirement_declared_by_another_station_fails_naming_the_spec_and_retires_nothing(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    """Any status, any other station: the declaration is a FAIL naming its spec, and the key is judged as if no
    retirement existed -- the `done` spec that introduced it is red again."""
    root, landed = _retired_root(tmp_path)
    for status in ("backlog", "done"):
        foreign = _spec(
            root,
            RETIRE_BLOCK,
            name="spec-1-2-retire.md",
            project="pyforge-doctor",
            status=status,
        )

        rc, payload = _tree_json(root, capsys)

        assert rc == 1
        by_kind = {f["kind"]: f for f in payload["findings"]}
        assert sorted(by_kind) == [
            "flag-key-not-in-tree",
            "flag-retirement-not-owner",
            "flag-test-file-missing",
        ]
        refused = by_kind["flag-retirement-not-owner"]
        assert (refused["path"], refused["key"], refused["station"]) == (
            foreign,
            RETIRED,
            "pyforge-doctor",
        )
        assert "`pyforge-warden`" in refused["message"]
        assert by_kind["flag-key-not-in-tree"]["path"] == landed

        rc, out, _ = _run(root, "--spec", foreign, capsys=capsys)
        assert rc == 1
        assert [f["kind"] for f in json.loads(out)["findings"]] == [
            "flag-retirement-not-owner"
        ]


def test_a_foreign_declaration_retires_nothing_but_its_key_is_still_read_for(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    """The reader check only ever adds a FAIL, so it runs for every declared key gone from the tree, whoever
    declared it. The foreign declaration still lifts nothing: the `done` spec is red not-in-tree. With the owner's
    declaration added, the key is retired and the reader is what reds."""
    root, landed = _retired_root(tmp_path)
    host = _write(root, "src/pkg/host.py", f'read_boolean("{RETIRED}")\n')
    foreign = _spec(
        root,
        RETIRE_BLOCK,
        name="spec-1-2-retire.md",
        project="pyforge-doctor",
        status="done",
    )

    rc, payload = _tree_json(root, capsys)
    assert rc == 1
    assert sorted(_kinds(payload)) == [
        "flag-key-not-in-tree",
        "flag-retired-still-read",
        "flag-retirement-not-owner",
        "flag-test-file-missing",
    ]
    read = next(
        f for f in payload["findings"] if f["kind"] == "flag-retired-still-read"
    )
    assert (read["path"], read["station"]) == (
        host.relative_to(root).as_posix(),
        "pyforge-doctor",
    )
    assert foreign in read["message"]

    owner = _spec(
        root,
        RETIRE_BLOCK,
        name="spec-1-3-retire.md",
        project=OWNER_PROJECT,
        status="backlog",
    )
    rc, payload = _tree_json(root, capsys)
    assert rc == 1
    assert sorted(_kinds(payload)) == [
        "flag-retired-still-read",
        "flag-retirement-not-owner",
    ]
    assert (
        owner
        in next(
            f for f in payload["findings"] if f["kind"] == "flag-retired-still-read"
        )["message"]
    )
    assert landed not in {f.get("path") for f in payload["findings"]}


def test_a_retirement_declared_while_the_key_is_still_in_the_tree_changes_nothing(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    """The owner's declaration on a key the tree still holds: the key, its reader and its `done` spec are judged
    as before. Another station's declaration on the same key still reds as not the owner's."""
    # Doctor Story 83.6: the key belongs to a station the store holds an initiative for.
    owned = "pyforge.warden.landed"
    root = _landed_root(tmp_path, owned)
    rel = _landed_spec(root, _verification("tests/test_absent.py"), key=owned)
    _spec(
        root,
        f"flag-exempt: alpha\nretires-flag: [{owned}]\n",
        name="spec-1-2-retire.md",
        project=OWNER_PROJECT,
    )

    rc, payload = _tree_json(root, capsys)

    assert rc == 1
    assert _kinds(payload) == ["flag-test-file-missing"]
    assert payload["findings"][0]["path"] == rel

    foreign = _spec(
        root,
        f"flag-exempt: alpha\nretires-flag: [{owned}]\n",
        name="spec-1-3-retire.md",
    )
    rc, payload = _tree_json(root, capsys)
    assert rc == 1
    assert sorted(_kinds(payload)) == [
        "flag-retirement-not-owner",
        "flag-test-file-missing",
    ]
    assert (
        next(
            f for f in payload["findings"] if f["kind"] == "flag-retirement-not-owner"
        )["path"]
        == foreign
    )


def test_a_key_with_no_station_segment_is_still_read_for_once_it_leaves_the_tree(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    """The live cutover string flag's shape: no `pyforge.<station>.` prefix, so the tree's (normalised)
    `metadata.owner` names the owner while the tree holds the key. Once the key leaves the tree no owner is known:
    the owner's own declaration is not red, it lifts nothing (no flag block names such a key), and the reader
    check still runs, so a reader left behind reds."""
    solo = "pyforge.solo"
    root = _fixture(tmp_path)
    _patch_tree_flag(root, solo, _boolean_flag_entry(solo, owner=" Pyforge-Warden "))
    _write(root, "src/pkg/reader.py", f'flag("{solo}")\n')
    tree = flag_rule.load_flags(root)
    assert flag_gate_check.owning_station(solo, tree) == "warden"
    assert (
        flag_gate_check.owning_station("pyforge.herald.pages_one_generator", tree)
        == "herald"
    )
    assert flag_gate_check.owning_station("pyforge.gone", tree) == ""
    retire = _spec(
        root,
        f"flag-exempt: alpha\nretires-flag: {solo}\n",
        name="spec-1-1-retire.md",
        project=OWNER_PROJECT,
    )
    foreign = _spec(
        root, f"flag-exempt: alpha\nretires-flag: {solo}\n", name="spec-1-2-retire.md"
    )

    rc, payload = _tree_json(root, capsys)
    assert rc == 1
    assert [(f["kind"], f["path"]) for f in payload["findings"]] == [
        ("flag-retirement-not-owner", foreign)
    ]

    _patch_tree_flag(
        root, "pyforge.test.other", _boolean_flag_entry("pyforge.test.other")
    )
    tree_path = root / "src" / "platform" / "config" / "flags.json"
    document = json.loads(tree_path.read_text(encoding="utf-8"))
    del document["flags"][solo]
    tree_path.write_text(json.dumps(document), encoding="utf-8")
    _write(root, "src/pkg/other.py", 'flag("pyforge.test.other")\n')

    rc, payload = _tree_json(root, capsys)
    assert (
        rc == 1
    )  # no owner is known now, so the foreign declaration is no longer judged; the reader is
    assert [(f["kind"], f["path"]) for f in payload["findings"]] == [
        ("flag-retired-still-read", "src/pkg/reader.py")
    ]

    (root / foreign).unlink()
    rc, payload = _tree_json(root, capsys)
    assert [(f["kind"], f["path"]) for f in payload["findings"]] == [
        ("flag-retired-still-read", "src/pkg/reader.py")
    ]
    assert retire in payload["findings"][0]["message"]

    (root / "src" / "pkg" / "reader.py").unlink()
    rc, payload = _tree_json(root, capsys)
    assert (rc, payload["findings"]) == (0, [])
    rc, out, _ = _run(root, "--spec", retire, capsys=capsys)
    assert (rc, json.loads(out)["verdict"]) == (0, "pass")


def test_a_done_block_naming_a_key_with_no_station_segment_is_refused_at_the_rule(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    """The re-review's B1: a `done` block naming `pyforge.solo` could never be retired green (once the key left the
    tree no owner is known, so nothing lifts `flag-key-not-in-tree`). The rule refuses the block instead."""
    root = _fixture(tmp_path)
    rel = _spec(
        root,
        FLAG_BLOCK.format(key="pyforge.solo"),
        name="spec-1-1-solo.md",
        status="done",
    )

    rc, payload = _tree_json(root, capsys)

    assert rc == 1
    by_kind = {f["kind"]: f for f in payload["findings"]}
    assert sorted(by_kind) == [
        "flag-key-not-in-tree",
        "flag-missing",
    ]  # the key check reads any block, as before
    assert {f["path"] for f in payload["findings"]} == {rel}
    assert "has no `pyforge.<station>.` prefix" in by_kind["flag-missing"]["message"]


def test_retired_by_reads_a_string_or_a_list() -> None:
    assert flag_gate_check.retired_by({"retires-flag": " pyforge.a.b "}) == [
        "pyforge.a.b"
    ]
    assert flag_gate_check.retired_by(
        {"retires-flag": ["pyforge.a.b", "", 3, "pyforge.c.d"]}
    ) == [
        "pyforge.a.b",
        "pyforge.c.d",
    ]
    assert flag_gate_check.retired_by({}) == []
    assert flag_gate_check.retired_by(None) == []


def test_the_same_spec_at_backlog_has_no_finding_and_a_done_spec_with_its_key_in_the_tree_passes(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path, tree_keys=[KEY])
    _write_overlays(
        root,
        {
            "dev": {KEY: "on"},
            "staging": {KEY: "on"},
            "production": {KEY: "off"},
        },
    )
    _spec(
        root,
        FLAG_BLOCK.format(key="pyforge.test.absent"),
        name="spec-1-1-backlog.md",
        status="backlog",
    )
    body = _verification(_write_test(root, KEY, KIT_TEST))
    _spec(
        root,
        FLAG_BLOCK.format(key="pyforge.test.landed"),
        name="spec-1-2-done.md",
        status="done",
        body=body,
    )
    _write(root, "src/pkg/reader.py", 'flag("pyforge.test.landed")\n')

    rc, payload = _tree_json(root, capsys)

    assert rc == 0
    assert payload["findings"] == []


def test_a_done_spec_with_no_usable_key_is_not_a_key_finding(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path)
    _spec(root, "flag-exempt: alpha\n", status="done")

    rc, payload = _tree_json(root, capsys)

    assert rc == 0
    assert payload["findings"] == []


# --- orphan tree key --------------------------------------------------------------------------


def test_a_tree_key_that_no_file_under_src_or_scripts_mentions_is_one_fail_naming_the_key(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path, tree_keys=[ORPHAN_KEY])
    _write(root, "src/pkg/unrelated.py", "x = 1\n")
    _write(root, "scripts/unrelated.py", "y = 2\n")

    rc, payload = _tree_json(root, capsys)

    assert rc == 1
    assert _kinds(payload) == ["flag-key-orphan"]
    finding = payload["findings"][0]
    assert finding["key"] == ORPHAN_KEY
    assert f"`{ORPHAN_KEY}`" in finding["message"]
    assert finding["path"] == "src/platform/config/flags.json"


@pytest.mark.parametrize(
    "reader", ["src/pkg/reader.py", "scripts/reader.py", "src/pkg/reader.toml"]
)
def test_the_same_fixture_with_a_src_or_scripts_file_that_reads_the_key_has_no_finding(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], reader: str
):
    root = _fixture(tmp_path, tree_keys=[ORPHAN_KEY])
    _write(root, reader, f'flag("{ORPHAN_KEY}")\n')

    rc, payload = _tree_json(root, capsys)

    assert rc == 0
    assert payload["findings"] == []


@pytest.mark.parametrize(
    "mention",
    [
        "src/pkg/tests/reader.py",
        "src/pkg/test/reader.py",
        "src/pkg/test_reader.py",
        "src/pkg/conftest.py",
        "src/pkg/docs/reader.py",
        "src/pkg/fixtures/reader.py",
        "src/pkg/NOTES.md",
        "scripts/tests/reader.py",
        "tests/reader.py",
        "docs/reader.md",
    ],
)
def test_a_mention_in_a_test_doc_fixture_or_markdown_file_is_not_a_reader(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], mention: str
):
    root = _fixture(tmp_path, tree_keys=[ORPHAN_KEY])
    _write(root, mention, f'flag("{ORPHAN_KEY}")\n')

    rc, payload = _tree_json(root, capsys)

    assert rc == 1
    assert _kinds(payload) == ["flag-key-orphan"]


def test_the_tree_itself_and_story_specs_never_read_a_key(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path, tree_keys=[ORPHAN_KEY])
    _spec(root, FLAG_BLOCK.format(key=ORPHAN_KEY))

    rc, payload = _tree_json(root, capsys)

    assert rc == 1
    assert "flag-key-orphan" in _kinds(payload)


def test_the_overlay_document_names_every_key_and_reads_none(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    """Story 76.1: `flag-overlays.json` lists a key per environment; it is no more a reader than the tree."""
    root = _fixture(tmp_path, tree_keys=[ORPHAN_KEY])
    _write(
        root,
        "src/platform/config/flag-overlays.json",
        '{"production": {"%s": "off"}}\n' % ORPHAN_KEY,
    )

    rc, payload = _tree_json(root, capsys)

    assert rc == 1
    assert _kinds(payload) == ["flag-key-orphan"]
    assert payload["findings"][0]["key"] == ORPHAN_KEY
    assert (
        flag_gate_check.OVERLAYS_REL.as_posix()
        == "src/platform/config/flag-overlays.json"
    )


def test_only_the_unread_key_is_orphaned(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path, tree_keys=[ORPHAN_KEY, "pyforge.test.read"])
    _write(root, "src/pkg/reader.py", 'flag("pyforge.test.read")\n')

    rc, payload = _tree_json(root, capsys)

    assert rc == 1
    assert [f["key"] for f in payload["findings"]] == [ORPHAN_KEY]


# --- a landed flagged story's test runs both states (Story 34.5, CAP-4's gate clause) -----------


@pytest.mark.parametrize(
    "import_line",
    [
        "from pyforge.testing_kit.flags import flag_states",
        "from pyforge.testing_kit import flag_states",
        "from pyforge.testing_kit import flags",
        "import pyforge.testing_kit.flags",
    ],
)
def test_a_test_that_uses_the_kits_helper_with_the_specs_key_has_no_finding(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], import_line: str
):
    root = _landed_root(tmp_path)
    _write(
        root,
        "tests/test_flagged.py",
        f'{import_line}\n\n@flag_states("{KEY}")\ndef test_it(): ...\n',
    )
    _landed_spec(root, _verification("tests/test_flagged.py"))

    rc, payload = _tree_json(root, capsys)

    assert rc == 0
    assert payload["findings"] == []


@pytest.mark.parametrize(
    "writer",
    [
        '_flagd_tree("on")\n_flagd_tree("off")\n',
        "flagd_tree(tmp_path, {KEY: 'on'})\nflagd_tree(tmp_path, {KEY: 'off'}, name='off.json')\n",
        'write(_flagd_tree(str(tmp_path), "on"))\nwrite(_flagd_tree(str(tmp_path), "off"))\n',
    ],
)
def test_a_test_that_writes_two_flagd_trees_for_the_key_has_no_finding(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], writer: str
):
    root = _landed_root(tmp_path)
    _write(
        root,
        "tests/test_flagged.py",
        f'KEY = "{KEY}"\n\ndef test_it(tmp_path):\n    {writer}',
    )
    _landed_spec(root, _verification("tests/test_flagged.py"))

    rc, payload = _tree_json(root, capsys)

    assert rc == 0
    assert payload["findings"] == []


@pytest.mark.parametrize(
    ("label", "content"),
    [
        (
            "kit helper, another key",
            'from pyforge.testing_kit.flags import flag_states\n@flag_states("pyforge.other.key")\n',
        ),
        (
            "kit helper, no key at all",
            "from pyforge.testing_kit.flags import flag_states\n@flag_states(KEY)\n",
        ),
        (
            "kit helper, a longer key",
            f'from pyforge.testing_kit.flags import flag_states\n@flag_states("{KEY}_v2")\n',
        ),
        (
            "kit helper, a sub-key",
            f'from pyforge.testing_kit.flags import flag_states\n@flag_states("{KEY}.sub")\n',
        ),
        (
            "key, no helper and no tree",
            f'KEY = "{KEY}"\ndef test_it():\n    assert True\n',
        ),
        (
            "key, helper named but never imported",
            f'KEY = "{KEY}"\n@flag_states(KEY)\ndef test_it(): ...\n',
        ),
        ("two trees, no key", '_flagd_tree("on")\n_flagd_tree("off")\n'),
        ("one tree only", f'KEY = "{KEY}"\n_flagd_tree("on")\n'),
        (
            "two trees, both on",
            f'KEY = "{KEY}"\n_flagd_tree("on")\n_flagd_tree("on")\n',
        ),
        ("one call naming both", f'KEY = "{KEY}"\n_flagd_tree("on", "off")\n'),
        (
            "a definition is not a call",
            f'KEY = "{KEY}"\ndef _flagd_tree(v="on"): ...\ndef _flagd_tree(v="off"): ...\n',
        ),
        (
            "kit helper imported and key named, never called",
            f'from pyforge.testing_kit.flags import flag_states\nKEY = "{KEY}"\n',
        ),
        (
            "kit helper, a key that ends in the spec's key after a dot",
            f'from pyforge.testing_kit.flags import flag_states\n@flag_states("other.{KEY}")\n',
        ),
        (
            "kit helper, a key that ends in the spec's key after a hyphen",
            f'from pyforge.testing_kit.flags import flag_states\n@flag_states("x-{KEY}")\n',
        ),
        (
            "kit helper, a key that ends in the spec's key after a word character",
            f'from pyforge.testing_kit.flags import flag_states\n@flag_states("my{KEY}")\n',
        ),
        (
            "an unrelated off after two on trees",
            f'KEY = "{KEY}"\n_flagd_tree("on")\n_flagd_tree("on")\n\ndef test_x():\n    assert mode == "off"\n',
        ),
    ],
)
def test_a_test_that_does_not_run_the_specs_key_in_both_states_is_one_fail_naming_the_spec_and_the_test_file(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], label: str, content: str
):
    root = _landed_root(tmp_path)
    _write(root, "tests/test_flagged.py", content)
    rel = _landed_spec(root, _verification("tests/test_flagged.py"))

    rc, payload = _tree_json(root, capsys)

    assert rc == 1, label
    assert _kinds(payload) == ["flag-test-not-two-state"], label
    finding = payload["findings"][0]
    assert finding["path"] == rel
    assert finding["key"] == KEY
    assert finding["severity"] == "fail"
    assert "tests/test_flagged.py" in finding["message"]
    assert f"`{KEY}`" in finding["message"]


@pytest.mark.parametrize("identifier", ["undef", "typedef"])
def test_a_flagd_tree_call_after_an_identifier_that_ends_in_def_is_still_a_call(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], identifier: str
):
    root = _landed_root(tmp_path)
    content = f'KEY = "{KEY}"\n{identifier}\n_flagd_tree("on")\n{identifier}\n_flagd_tree("off")\n'
    _write(root, "tests/test_flagged.py", content)
    _landed_spec(root, _verification("tests/test_flagged.py"))

    rc, payload = _tree_json(root, capsys)

    assert rc == 0
    assert payload["findings"] == []


def test_the_not_two_state_finding_names_every_named_test_file(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _landed_root(tmp_path)
    _write(root, "tests/test_weak_one.py", "def test_x(): ...\n")
    _write(root, "tests/test_weak_two.py", f'KEY = "{KEY}"\n')
    _landed_spec(
        root, _verification("tests/test_weak_one.py", "tests/test_weak_two.py")
    )

    rc, payload = _tree_json(root, capsys)

    assert rc == 1
    assert _kinds(payload) == ["flag-test-not-two-state"]
    message = payload["findings"][0]["message"]
    assert "tests/test_weak_one.py" in message
    assert "tests/test_weak_two.py" in message


def test_a_verification_that_names_no_test_file_is_one_fail_naming_the_spec(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _landed_root(tmp_path)
    body = "## Verification\n\n**Commands:**\n- `pixi run --frozen -e pyforge-doctor pyforge-doctor-test` -- pass\n"
    rel = _landed_spec(root, body)

    rc, payload = _tree_json(root, capsys)

    assert rc == 1
    assert _kinds(payload) == ["flag-verification-names-no-test"]
    assert payload["findings"][0]["path"] == rel
    assert payload["findings"][0]["key"] == KEY


@pytest.mark.parametrize(
    "body",
    [
        "body\n",  # no Verification section at all
        "## Verification\n\n",  # an empty one
        "## Verification\n\n- `pytest tests/`\n",  # a directory target names no file
        "## Verification\n\n- `pytest --ignore=tests/test_flagged.py tests/`\n",  # an option is not a file run
        "## Verification\n\nRun the tests/test_flagged.py file.\n",  # prose, not a backticked path
        "## Design Notes\n\n`tests/test_flagged.py`\n\n## Verification\n\n- `pytest -q`\n",  # another section
        "## Verification\n\n- `pytest -q`\n\n## Review Triage Log\n\n- `tests/test_flagged.py`\n",  # after it
        "## Verification\n\n- `pytest -q`\n\n## Verification Notes\n\n- `tests/test_flagged.py`\n",  # not the heading
        "## Verification\n\n- `https://example.com/tests/test_flagged.py`\n",  # a URL is not a file the run executes
    ],
)
def test_only_a_test_file_named_in_the_verification_section_counts(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], body: str
):
    root = _landed_root(tmp_path)
    _write_test(
        root, KEY, KIT_TEST
    )  # a good test exists; the Verification just does not name it
    _landed_spec(root, body)

    rc, payload = _tree_json(root, capsys)

    assert rc == 1
    assert _kinds(payload) == ["flag-verification-names-no-test"]


@pytest.mark.parametrize(
    "body",
    [
        "## Verification\n\n```bash\npixi run -e pyforge-guild pytest tests/test_flagged.py -q\n```\n",
        "## Verification\n\n- `pytest tests/test_flagged.py::test_the_thing -q`\n",
        "## Verification\n\n- `tests/test_flagged.py`\n",
        "## Verification\n\n- `./tests/test_flagged.py`\n",
        "## Verification\n\n### Manual\n\n- `pytest 'tests/test_flagged.py'`\n",
    ],
)
def test_backticked_paths_and_pytest_targets_in_every_written_form_are_collected(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], body: str
):
    root = _landed_root(tmp_path)
    _write_test(root, KEY, KIT_TEST)
    _landed_spec(root, body)

    rc, payload = _tree_json(root, capsys)

    assert rc == 0
    assert payload["findings"] == []


def test_a_second_verification_section_after_another_section_is_read_too(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _landed_root(tmp_path)
    _write_test(root, KEY, KIT_TEST)
    body = (
        "## Verification\n\n- `pytest -q`\n\n## Design Notes\n\nprose\n\n"
        "## Verification\n\n- `pytest tests/test_flagged.py`\n"
    )
    _landed_spec(root, body)

    rc, payload = _tree_json(root, capsys)

    assert rc == 0
    assert payload["findings"] == []


@pytest.mark.parametrize(
    "name",
    [
        "tests/test_flagged.py",
        "tests/flagged_test.py",
        "web/flagged.test.ts",
        "e2e/flagged.spec.ts",
    ],
)
def test_a_named_path_counts_as_a_test_file_by_its_name(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], name: str
):
    root = _landed_root(tmp_path)
    _write(root, name, f'@flag_states("{KEY}")\n')
    rel = _landed_spec(root, _verification(name))

    rc, payload = _tree_json(root, capsys)

    assert rc == 1
    assert _kinds(payload) == [
        "flag-test-not-two-state"
    ]  # named and found: only its content is short
    assert name in payload["findings"][0]["message"]
    assert payload["findings"][0]["path"] == rel


def test_one_two_state_test_among_several_named_files_is_enough(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _landed_root(tmp_path)
    _write(root, "tests/test_unrelated.py", "def test_x(): ...\n")
    good = _write_test(root, KEY, KIT_TEST, rel="tests/test_two_state.py")
    _landed_spec(root, _verification("tests/test_unrelated.py", good))

    rc, payload = _tree_json(root, capsys)

    assert rc == 0
    assert payload["findings"] == []


def test_a_named_test_file_that_does_not_exist_is_one_fail_naming_the_missing_path(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _landed_root(tmp_path)
    rel = _landed_spec(root, _verification("tests/test_absent.py"))

    rc, payload = _tree_json(root, capsys)

    assert rc == 1
    assert _kinds(payload) == ["flag-test-file-missing"]
    assert payload["findings"][0]["path"] == rel
    assert "tests/test_absent.py" in payload["findings"][0]["message"]


def test_a_missing_path_is_one_fail_never_two_even_beside_a_present_test_that_is_not_two_state(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _landed_root(tmp_path)
    _write(root, "tests/test_weak.py", "def test_x(): ...\n")
    _landed_spec(
        root,
        _verification(
            "tests/test_weak.py", "tests/test_absent.py", "tests/test_gone.py"
        ),
    )

    rc, payload = _tree_json(root, capsys)

    assert rc == 1
    assert _kinds(payload) == ["flag-test-file-missing"]
    message = payload["findings"][0]["message"]
    assert "tests/test_absent.py" in message
    assert "tests/test_gone.py" in message
    assert "tests/test_weak.py" not in message


@pytest.mark.parametrize("how", ["absolute", "parent-relative"])
def test_a_named_path_outside_the_repo_is_missing_never_read(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], how: str
):
    root = _landed_root(tmp_path / "repo")
    outside = _write(
        tmp_path, "outside/test_flagged.py", KIT_TEST.format(key=KEY)
    )  # a real two-state test
    named = str(outside) if how == "absolute" else "../outside/test_flagged.py"
    _landed_spec(root, f"## Verification\n\n- `pytest {named}`\n")

    rc, payload = _tree_json(root, capsys)

    assert rc == 1
    assert _kinds(payload) == ["flag-test-file-missing"]
    assert "test_flagged.py" in payload["findings"][0]["message"]


def test_a_named_directory_is_not_a_test_file_even_when_it_is_named_like_one(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _landed_root(tmp_path)
    (root / "tests" / "test_dir.py").mkdir(parents=True)
    _landed_spec(root, _verification("tests/test_dir.py"))

    rc, payload = _tree_json(root, capsys)

    assert rc == 1
    assert _kinds(payload) == ["flag-test-file-missing"]


def test_a_test_file_is_read_as_text_never_imported_or_run(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _landed_root(tmp_path)
    _write(
        root,
        "tests/test_flagged.py",
        "import a_module_that_does_not_exist\n"
        "from pyforge.testing_kit.flags import flag_states\n"
        f'raise RuntimeError("the gate must never run this")\n@flag_states("{KEY}")\ndef test_it(): ...\n',
    )
    _landed_spec(root, _verification("tests/test_flagged.py"))

    rc, payload = _tree_json(root, capsys)

    assert rc == 0
    assert payload["findings"] == []


def test_a_test_file_that_is_not_utf8_is_read_not_crashed_on(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _landed_root(tmp_path)
    (root / "tests").mkdir()
    (root / "tests" / "test_flagged.py").write_bytes(
        b'\xff\xfe# not utf-8\nKEY = "' + KEY.encode() + b'"\n'
    )
    _landed_spec(root, _verification("tests/test_flagged.py"))

    rc, payload = _tree_json(root, capsys)

    assert rc == 1
    assert _kinds(payload) == ["flag-test-not-two-state"]


@pytest.mark.parametrize(
    ("label", "frontmatter", "status", "body"),
    [
        ("backlog", FLAG_BLOCK.format(key=KEY), "backlog", "body\n"),
        ("in-progress", FLAG_BLOCK.format(key=KEY), "in-progress", "body\n"),
        (
            "in-review",
            FLAG_BLOCK.format(key=KEY),
            "in-review",
            "## Verification\n\n- `pytest -q`\n",
        ),
        ("exempt and done", "flag-exempt: alpha\n", "done", "body\n"),
        (
            "exempt and backlog",
            "flag-exempt: alpha\n",
            "backlog",
            "## Verification\n\n- `pytest -q`\n",
        ),
    ],
)
def test_a_spec_not_landed_or_exempt_is_never_judged_on_the_two_state_test(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
    label: str,
    frontmatter: str,
    status: str,
    body: str,
):
    root = _landed_root(tmp_path)
    _spec(root, frontmatter, status=status, body=body)

    rc, payload = _tree_json(root, capsys)

    assert rc == 0, label
    assert payload["findings"] == []


def test_a_pre_rule_done_flagged_spec_is_not_judged_on_the_two_state_test(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _landed_root(tmp_path)
    rel = _landed_spec(root, "body\n")
    _fixture(tmp_path, tree_keys=[KEY], baseline=[rel])

    rc, payload = _tree_json(root, capsys)

    assert rc == 0
    assert payload["findings"] == []


def test_a_done_spec_with_an_incomplete_flag_block_reports_only_the_missing_block(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _landed_root(tmp_path)
    _spec(
        root,
        f"flag:\n  key: {KEY}\n  provider: openfeature-file\n",
        status="done",
        body="body\n",
    )

    rc, payload = _tree_json(root, capsys)

    assert rc == 1
    assert _kinds(payload) == ["flag-missing"]


def test_spec_mode_on_the_failing_fixture_carries_the_finding_and_verdict_red(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _landed_root(tmp_path)
    _write(root, "tests/test_flagged.py", "def test_x(): ...\n")
    bad = _landed_spec(
        root, _verification("tests/test_flagged.py"), name="spec-1-1-bad.md"
    )
    good = _landed_spec(
        root,
        _verification(_write_test(root, KEY, KIT_TEST, rel="tests/test_good.py")),
        name="spec-1-2-good.md",
    )
    none = _landed_spec(root, "body\n", name="spec-1-3-none.md")

    rc_bad, out_bad, _ = _run(root, "--spec", bad, capsys=capsys)
    rc_good, out_good, _ = _run(root, "--spec", good, capsys=capsys)
    rc_none, out_none, _ = _run(root, "--spec", none, capsys=capsys)

    payload = json.loads(out_bad)
    assert (rc_bad, rc_good, rc_none) == (1, 0, 1)
    assert payload["verdict"] == "red"
    assert [f["kind"] for f in payload["findings"]] == ["flag-test-not-two-state"]
    assert payload["findings"][0]["path"] == bad
    assert "tests/test_flagged.py" in payload["findings"][0]["message"]
    assert json.loads(out_good)["verdict"] == "pass"
    assert [f["kind"] for f in json.loads(out_none)["findings"]] == [
        "flag-verification-names-no-test"
    ]


def test_the_text_report_names_the_spec_and_the_kind(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _landed_root(tmp_path)
    rel = _landed_spec(root, "body\n")

    rc, out, _ = _run(root, capsys=capsys)

    fails = [
        ln
        for ln in out.splitlines()
        if ln.startswith("[flag-gate] fail -- flag-verification-names-no-test")
    ]
    assert rc == 1
    assert len(fails) == 1
    assert rel in fails[0]


# --- tracked files, not the working tree (a git checkout) -------------------------------------


@pytest.mark.skipif(git is None, reason="git is not installed")
def test_in_a_git_checkout_only_tracked_files_are_judged_and_read(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path, tree_keys=[ORPHAN_KEY])
    tracked = _spec(root, "flag-exempt: alpha\n", name="spec-1-1-tracked.md")
    _write(root, "src/pkg/tracked.py", "x = 1\n")
    subprocess.run(["git", "init", "-q", str(root)], check=True)
    subprocess.run(["git", "-C", str(root), "add", "-A"], check=True)
    # Written after `git add`: untracked, so neither judged as a spec nor counted as a reader.
    _spec(root, name="spec-1-2-untracked.md")
    _write(root, "src/pkg/untracked.py", f'flag("{ORPHAN_KEY}")\n')

    rc, payload = _tree_json(root, capsys)

    assert rc == 1
    assert payload["specs_judged"] == 1
    assert _kinds(payload) == ["flag-key-orphan"]
    assert tracked.endswith("story-spec-1-1-tracked-plan.md")


@pytest.mark.skipif(git is None, reason="git is not installed")
def test_a_tracked_spec_deleted_from_the_working_tree_is_not_judged(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path)
    rel = _spec(root)
    subprocess.run(["git", "init", "-q", str(root)], check=True)
    subprocess.run(["git", "-C", str(root), "add", "-A"], check=True)
    (root / rel).unlink()

    rc, payload = _tree_json(root, capsys)

    assert rc == 0
    assert payload["specs_judged"] == 0


# --- a spec that cannot be read is never silently out of scope --------------------------------


@pytest.mark.parametrize(
    "text",
    [
        "# no fence at all\n",
        "---\ntype: feature\nnever closed\n",
    ],
)
def test_a_spec_with_unreadable_frontmatter_is_neither_a_post_rule_fail_and_a_pre_rule_warn(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], text: str
):
    """Doctor Story 83.6: a plan whose frontmatter cannot be read names no ticket, so it joins no entry; the gate
    still judges it, as ``neither`` and in scope, never silently out of the rule."""
    root = _fixture(tmp_path)
    post = _spec(root, name="spec-1-1-post.md")
    pre = _spec(root, name="spec-1-2-pre.md")
    _write(root, post, text)
    _write(root, pre, text)
    _fixture(tmp_path, baseline=[pre])

    rc, payload = _tree_json(root, capsys)

    assert rc == 1
    assert {(f["kind"], f["path"]) for f in payload["findings"]} == {
        ("flag-missing", post),
        ("flag-pre-rule", pre),
    }


def test_a_plan_whose_frontmatter_does_not_parse_makes_the_store_unreadable_exit_2(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    """Doctor Story 83.6: a ticket the store adapter cannot read leaves the gate unable to say which stories exist:
    unknown, exit 2, never a pass over the rest. The ticket tree joins a plan to its entry by the plan's ``ticket:``
    line, so the broken plan keeps that line: one that lost it joins no entry and is judged as an unjoined file (the
    test above)."""
    root = _fixture(tmp_path)
    rel = _spec(root, name="spec-1-1-post.md")
    _spec(root, "flag-exempt: alpha\n", name="spec-1-2-fine.md")
    _write(root, rel, "---\nticket: 1\nkey: [unclosed\n---\n")

    rc, payload = _tree_json(root, capsys)

    assert rc == 2
    assert payload["verdict"] == "unknown"
    assert "planning store cannot be read" in payload["error"]


# --- --spec: one JSON object -------------------------------------------------------------------


def test_spec_mode_prints_one_json_object_per_verdict_and_exits_1_0_0(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path)
    red = _spec(root, name="spec-1-1-red.md")
    warn = _spec(root, name="spec-1-2-warn.md")
    ok = _spec(root, "flag-exempt: alpha\n", name="spec-1-3-pass.md")
    _fixture(tmp_path, baseline=[warn])

    results = {}
    for label, rel in (("red", red), ("warn", warn), ("pass", ok)):
        rc, out, _ = _run(root, "--spec", rel, capsys=capsys)
        results[label] = (
            rc,
            json.loads(out),
        )  # one object: the whole stdout parses as JSON

    assert results["red"][0] == 1
    assert results["warn"][0] == 0
    assert results["pass"][0] == 0
    for label, (_rc, payload) in results.items():
        assert payload["verdict"] == label
        assert payload["rule_date"] == "2026-09-28"
        assert isinstance(payload["findings"], list)
    assert [f["kind"] for f in results["red"][1]["findings"]] == ["flag-missing"]
    assert [f["kind"] for f in results["warn"][1]["findings"]] == ["flag-pre-rule"]
    assert results["pass"][1]["findings"] == []
    assert results["red"][1]["spec"] == red


def test_spec_mode_reds_an_unknown_exemption_and_a_done_key_absent_from_the_tree(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path, tree_keys=["pyforge.test.read"])
    _write(root, "src/pkg/reader.py", 'flag("pyforge.test.read")\n')
    unknown = _spec(root, "flag-exempt: someday\n", name="spec-1-1-unknown.md")
    body = _verification(_write_test(root, KEY, KIT_TEST))
    landed = _spec(
        root,
        FLAG_BLOCK.format(key="pyforge.test.landed"),
        name="spec-1-2-landed.md",
        status="done",
        body=body,
    )
    backlog = _spec(
        root, FLAG_BLOCK.format(key="pyforge.test.landed"), name="spec-1-3-backlog.md"
    )

    rc_unknown, out_unknown, _ = _run(root, "--spec", unknown, capsys=capsys)
    rc_landed, out_landed, _ = _run(root, "--spec", landed, capsys=capsys)
    rc_backlog, out_backlog, _ = _run(root, "--spec", backlog, capsys=capsys)

    assert (rc_unknown, rc_landed, rc_backlog) == (1, 1, 0)
    assert json.loads(out_unknown)["findings"][0]["kind"] == "flag-exempt-unknown"
    assert json.loads(out_landed)["findings"][0]["kind"] == "flag-key-not-in-tree"
    assert json.loads(out_backlog)["verdict"] == "pass"


def test_spec_mode_judges_only_its_spec_never_the_tree(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(
        tmp_path, tree_keys=[ORPHAN_KEY]
    )  # an orphan key the tree-mode run would red
    _spec(
        root, name="spec-1-1-red.md"
    )  # and a red spec, which --spec on the passing one must not report
    ok = _spec(root, "flag-exempt: alpha\n", name="spec-1-2-pass.md")

    rc, out, _ = _run(root, "--spec", ok, capsys=capsys)

    assert rc == 0
    assert json.loads(out)["findings"] == []


def test_spec_mode_takes_a_cwd_relative_or_an_absolute_path(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
):
    root = _fixture(tmp_path)
    rel = _spec(root)
    monkeypatch.chdir(root / Path(rel).parent)

    rc_cwd, out_cwd, _ = _run(root, "--spec", Path(rel).name, capsys=capsys)
    rc_abs, out_abs, _ = _run(root, "--spec", str(root / rel), capsys=capsys)
    rc_rel, out_rel, _ = _run(root, "--spec", rel, capsys=capsys)

    assert rc_cwd == rc_abs == rc_rel == 1
    assert (
        json.loads(out_cwd)["spec"]
        == json.loads(out_abs)["spec"]
        == json.loads(out_rel)["spec"]
        == rel
    )


@pytest.mark.parametrize(
    "target", ["not-a-spec.md", "docs/governance/guild-roster.json"]
)
def test_spec_mode_on_a_path_that_is_not_a_story_spec_is_unknown_exit_2(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], target: str
):
    root = _fixture(tmp_path)
    _write(root, "not-a-spec.md", "---\ntype: feature\n---\n")

    rc, out, err = _run(root, "--spec", target, capsys=capsys)

    payload = json.loads(out)
    assert rc == 2
    assert payload["verdict"] == "unknown"
    assert "is not a story of the planning store" in payload["error"]
    assert "unknown" in err


def test_spec_mode_on_a_missing_spec_is_unknown_exit_2(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path)

    rc, out, _ = _run(
        root,
        "--spec",
        "_bmad-output/absent-plan.md",
        capsys=capsys,
    )

    payload = json.loads(out)
    assert rc == 2
    assert payload["verdict"] == "unknown"
    assert "no such file" in payload["error"]


# --- unreadable input: exit 2, the input named, never green -------------------------------------


def _break(root: Path, which: str, how: str) -> None:
    path = {
        "roster": root / "docs/governance/guild-roster.json",
        "baseline": root / "docs/governance/flag-rule-baseline.json",
        "tree": root / "src/platform/config/flags.json",
    }[which]
    if how == "missing":
        path.unlink()
    elif how == "not-json":
        path.write_text("{ not json", encoding="utf-8")
    elif how == "wrong-shape":
        path.write_text(json.dumps({"unrelated": True}), encoding="utf-8")
    else:  # pragma: no cover
        raise AssertionError(how)


@pytest.mark.parametrize("which", ["roster", "baseline", "tree"])
@pytest.mark.parametrize("how", ["missing", "not-json", "wrong-shape"])
def test_an_unreadable_roster_baseline_or_tree_exits_2_and_names_what_it_could_not_read(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], which: str, how: str
):
    root = _fixture(tmp_path)
    _spec(
        root
    )  # a red spec is present: an unreadable input must not be reported as exit 1
    _break(root, which, how)
    name = {
        "roster": "guild-roster.json",
        "baseline": "flag-rule-baseline.json",
        "tree": "flags.json",
    }[which]

    rc, out, err = _run(root, capsys=capsys)

    assert rc == 2
    assert name in err
    assert "unknown" in err
    assert "ok --" not in out


@pytest.mark.parametrize("which", ["roster", "baseline", "tree"])
def test_spec_mode_with_an_unreadable_input_is_unknown_exit_2(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], which: str
):
    root = _fixture(tmp_path)
    rel = _spec(root, "flag-exempt: alpha\n")
    _break(root, which, "missing")

    rc, out, _ = _run(root, "--spec", rel, capsys=capsys)

    payload = json.loads(out)
    assert rc == 2
    assert payload["verdict"] == "unknown"
    assert payload["findings"] == []


def test_the_json_report_of_an_unreadable_input_is_unknown_never_pass(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path)
    _break(root, "tree", "missing")

    rc, payload = _tree_json(root, capsys)

    assert rc == 2
    assert payload["verdict"] == "unknown"
    assert "flags.json" in payload["error"]


def test_a_root_that_does_not_exist_is_exit_2(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    rc, out, err = _run(tmp_path / "absent", capsys=capsys)

    assert rc == 2
    assert "guild-roster.json" in err
    assert "ok --" not in out


@pytest.mark.skipif(git is None, reason="git is not installed")
def test_a_git_checkout_whose_tracked_files_cannot_be_listed_is_exit_2(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path)
    (root / ".git").write_text(
        "not a git dir\n", encoding="utf-8"
    )  # `.git` exists but is not a repository

    rc, _out, err = _run(root, capsys=capsys)

    assert rc == 2
    assert "git ls-files" in err


def test_a_crash_is_unknown_exit_2_never_a_false_green_or_red(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
):
    root = _fixture(tmp_path)

    def boom(*_args, **_kwargs):
        raise RuntimeError("boom")

    monkeypatch.setattr(flag_gate_check, "judge_tree", boom)

    rc, out, err = _run(root, capsys=capsys)

    assert rc == 2
    assert "crashed: RuntimeError: boom" in err
    assert out == ""


# --- the CLI, as the registry and the pixi task run it ------------------------------------------


def test_the_script_runs_as_a_program_and_exits_with_the_verdict(tmp_path: Path):
    root = _fixture(tmp_path)
    rel = _spec(root)

    red = subprocess.run(
        [sys.executable, str(GATE), "--root", str(root)],
        capture_output=True,
        text=True,
        check=False,
    )
    _fixture(tmp_path, baseline=[rel])
    warn = subprocess.run(
        [sys.executable, str(GATE), "--root", str(root)],
        capture_output=True,
        text=True,
        check=False,
    )
    (root / "docs/governance/guild-roster.json").unlink()
    unknown = subprocess.run(
        [sys.executable, str(GATE), "--root", str(root)],
        capture_output=True,
        text=True,
        check=False,
    )

    assert (red.returncode, warn.returncode, unknown.returncode) == (1, 0, 2)
    assert red.stdout.splitlines()[-1].startswith("[flag-gate] fail --")
    assert warn.stdout.splitlines()[-1].startswith("[flag-gate] ok --")


def test_the_registry_discovers_the_gate_as_a_repo_detector_with_its_pixi_task():
    found, gaps = detectors.discover()

    row = next((d for d in found if d["name"] == "flag_gate_check"), None)
    assert row is not None, (
        "scripts/flag_gate_check.py is invisible to scripts/detectors.py"
    )
    assert row["scope"] == "repo"
    assert row["task"] == "flag-gate-check"
    assert not [g for g in gaps if "flag_gate_check" in g]


# --- metadata, per-environment defaults, the 90-day clock (Story 34.3) -------------------------


def test_a_flag_on_everywhere_91_days_before_the_run_date_is_one_clock_fail_naming_owner_and_story(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path, tree_keys=[KEY])
    _write(root, "src/pkg/reader.py", f'flag("{KEY}")\n')
    _patch_tree_flag(
        root,
        KEY,
        _boolean_flag_entry(
            KEY, owner="test", story="76-1-overlays", on_everywhere="2026-01-01"
        ),
    )

    rc, payload = _tree_json(root, capsys, "--run-date", "2026-04-02")

    assert rc == 1
    assert _kinds(payload) == ["flag-clock-overdue"]
    clock = [f for f in payload["findings"] if f["kind"] == "flag-clock-overdue"]
    assert len(clock) == 1
    assert clock[0]["key"] == KEY
    assert "owner 'test'" in clock[0]["message"]
    assert "76-1-overlays" in clock[0]["message"]


def test_a_flag_on_everywhere_90_days_before_the_run_date_has_no_clock_finding(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path, tree_keys=[KEY])
    _write(root, "src/pkg/reader.py", f'flag("{KEY}")\n')
    _patch_tree_flag(
        root,
        KEY,
        _boolean_flag_entry(KEY, on_everywhere="2026-01-01"),
    )

    rc, payload = _tree_json(root, capsys, "--run-date", "2026-04-01")

    assert rc == 0
    assert "flag-clock-overdue" not in _kinds(payload)


def test_a_flag_off_in_production_never_gets_a_clock_finding_whatever_its_age(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path, tree_keys=[KEY])
    _write(root, "src/pkg/reader.py", f'flag("{KEY}")\n')
    _patch_tree_flag(
        root,
        KEY,
        _boolean_flag_entry(KEY, default_variant="on", on_everywhere="2020-01-01"),
    )
    _write_overlays(
        root,
        {
            "dev": {KEY: "on"},
            "staging": {KEY: "on"},
            "production": {KEY: "off"},
        },
    )

    rc, payload = _tree_json(root, capsys, "--run-date", "2026-10-01")

    assert "flag-clock-overdue" not in _kinds(payload)


def test_a_tree_flag_with_no_owner_metadata_is_one_fail_naming_the_flag_and_the_field(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path, tree_keys=[KEY])
    _write(root, "src/pkg/reader.py", f'flag("{KEY}")\n')
    entry = _boolean_flag_entry(KEY)
    entry["metadata"]["owner"] = ""
    _patch_tree_flag(root, KEY, entry)

    rc, payload = _tree_json(root, capsys)

    assert rc == 1
    missing = [f for f in payload["findings"] if f["kind"] == "flag-metadata-missing"]
    assert len(missing) == 1
    assert missing[0]["key"] == KEY
    assert "metadata.owner" in missing[0]["message"]


def test_a_metadata_owner_that_disagrees_with_the_key_prefix_is_one_fail_naming_both(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    """Story 34.7: the 90-day clock asks `metadata.owner` to remove the flag, and only the prefix station's story
    can retire it, so the two must agree. The owner is normalised first (`pyforge-test`, ` Test ` read `test`)."""
    root = _fixture(tmp_path, tree_keys=[KEY])
    _write(root, "src/pkg/reader.py", f'flag("{KEY}")\n')
    for agreeing in ("test", "pyforge-test", " Test "):
        _patch_tree_flag(root, KEY, _boolean_flag_entry(KEY, owner=agreeing))
        rc, payload = _tree_json(root, capsys)
        assert (rc, payload["findings"]) == (0, []), agreeing

    _patch_tree_flag(root, KEY, _boolean_flag_entry(KEY, owner="steward"))
    rc, payload = _tree_json(root, capsys)

    assert rc == 1
    assert _kinds(payload) == ["flag-owner-mismatch"]
    finding = payload["findings"][0]
    assert (finding["key"], finding["station"]) == (
        KEY,
        "pyforge-test",
    )  # the project form every spec finding uses
    assert "'steward'" in finding["message"] and "`test`" in finding["message"]


def test_a_key_with_no_station_segment_has_no_owner_to_disagree_with(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path)
    _patch_tree_flag(
        root, "pyforge.solo", _boolean_flag_entry("pyforge.solo", owner="steward")
    )
    _write(root, "src/pkg/reader.py", 'flag("pyforge.solo")\n')

    rc, payload = _tree_json(root, capsys)

    assert (rc, payload["findings"]) == (0, [])


def test_a_done_flagged_spec_whose_production_default_disagrees_with_the_overlay_is_one_fail(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _landed_root(tmp_path)
    _write_overlays(
        root, {"dev": {KEY: "on"}, "staging": {KEY: "on"}, "production": {KEY: "on"}}
    )
    rel = _landed_spec(root, _verification("tests/test_flagged.py"))

    rc, payload = _tree_json(root, capsys)

    assert rc == 1
    env = [f for f in payload["findings"] if f["kind"] == "flag-default-env-mismatch"]
    assert len(env) == 1
    assert env[0]["path"] == rel
    assert env[0]["key"] == KEY
    assert "production" in env[0]["message"]


def test_the_same_spec_at_backlog_has_no_per_environment_finding(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _landed_root(tmp_path)
    _write_overlays(
        root, {"dev": {KEY: "on"}, "staging": {KEY: "on"}, "production": {KEY: "on"}}
    )
    _landed_spec(root, _verification("tests/test_flagged.py"), status="backlog")

    rc, payload = _tree_json(root, capsys)

    assert "flag-default-env-mismatch" not in _kinds(payload)


def test_spec_mode_json_carries_the_per_environment_finding_and_verdict_red(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _landed_root(tmp_path)
    _write_overlays(root, {"production": {KEY: "on"}})
    rel = _landed_spec(root, _verification("tests/test_flagged.py"))
    _write_test(root, KEY, KIT_TEST)

    rc, out, _ = _run(root, "--spec", rel, capsys=capsys)
    payload = json.loads(out)

    assert rc == 1
    assert payload["verdict"] == "red"
    assert "flag-default-env-mismatch" in _kinds(payload)


# --- permanent flag class (Story 96.1, DOCTOR-CAP-124) -------------------------------------------

PERMANENT_SWITCH = flag_rule.PERMANENT_CLASS_FLAG
PERMANENT_CLEANUP = "permanent, no cleanup clock (decision 1 of 2026-12-29)"
PERMANENT_KEY = "pyforge.test.permanent_cap"


def _permanent_flag_block(key: str = PERMANENT_KEY) -> str:
    return f"""flag:
  key: {key}
  provider: openfeature-file
  default: {{production: off, staging: on, dev: on}}
  scope: global
  fallback: "the legacy behaviour"
  cleanup: {PERMANENT_CLEANUP}
"""


def _install_permanent_switch(root: Path, *, on: bool = True) -> None:
    entry = _boolean_flag_entry(PERMANENT_SWITCH, on_everywhere="2026-12-29")
    entry["metadata"]["cleanup_by"] = "permanent"
    if not on:
        entry["defaultVariant"] = "off"
    _patch_tree_flag(root, PERMANENT_SWITCH, entry)
    _write(root, "scripts/read_permanent_switch.py", f'SWITCH = "{PERMANENT_SWITCH}"\n')
    tree = json.loads((root / "src/platform/config/flags.json").read_text(encoding="utf-8"))["flags"]
    variant = "on" if on else "off"
    overlays = {
        env: {key: tree[key].get("defaultVariant", "on") for key in tree}
        for env in ("dev", "staging", "production")
    }
    for env in overlays:
        overlays[env][PERMANENT_SWITCH] = variant
    _write_overlays(root, overlays)


def test_a_permanent_tree_flag_past_its_age_has_no_clock_finding_when_the_switch_is_on(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path, tree_keys=[PERMANENT_KEY])
    _write(root, "src/pkg/reader.py", f'flag("{PERMANENT_KEY}")\n')
    entry = _boolean_flag_entry(PERMANENT_KEY, on_everywhere="2020-01-01")
    entry["metadata"]["cleanup_by"] = "permanent"
    _patch_tree_flag(root, PERMANENT_KEY, entry)
    _install_permanent_switch(root, on=True)

    rc, payload = _tree_json(root, capsys, "--run-date", "2026-10-01")

    assert rc == 0
    assert "flag-clock-overdue" not in _kinds(payload)


def test_the_same_permanent_tree_flag_is_clock_overdue_when_the_switch_is_off(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path, tree_keys=[PERMANENT_KEY])
    _write(root, "src/pkg/reader.py", f'flag("{PERMANENT_KEY}")\n')
    entry = _boolean_flag_entry(PERMANENT_KEY, on_everywhere="2020-01-01")
    entry["metadata"]["cleanup_by"] = "permanent"
    _patch_tree_flag(root, PERMANENT_KEY, entry)
    _install_permanent_switch(root, on=False)

    rc, payload = _tree_json(root, capsys, "--run-date", "2026-10-01")

    assert rc == 1
    assert "flag-clock-overdue" in _kinds(payload)


def test_a_done_spec_with_permanent_cleanup_and_a_live_mismatch_has_no_env_finding_when_the_switch_is_on(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _landed_root(tmp_path, key=PERMANENT_KEY)
    entry = _boolean_flag_entry(PERMANENT_KEY, on_everywhere="2026-12-01")
    entry["metadata"]["cleanup_by"] = "permanent"
    _patch_tree_flag(root, PERMANENT_KEY, entry)
    _install_permanent_switch(root, on=True)
    _write_overlays(
        root,
        {
            "dev": {PERMANENT_KEY: "on", PERMANENT_SWITCH: "on"},
            "staging": {PERMANENT_KEY: "on", PERMANENT_SWITCH: "on"},
            "production": {PERMANENT_KEY: "on", PERMANENT_SWITCH: "on"},
        },
    )
    _spec(
        root,
        _permanent_flag_block(),
        name="spec-1-1-landed.md",
        status="done",
        body=_verification("tests/test_flagged.py"),
    )

    rc, payload = _tree_json(root, capsys)

    assert "flag-default-env-mismatch" not in _kinds(payload)


def test_an_ordinary_tree_flag_with_a_story_permanent_cleanup_still_gets_env_mismatch(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    """DOCTOR-CAP-124 mismatch exempts a permanent tree flag, not a Story cleanup that starts with permanent."""
    root = _landed_root(tmp_path, key=PERMANENT_KEY)
    entry = _boolean_flag_entry(PERMANENT_KEY, on_everywhere="2026-12-01")
    entry["metadata"]["cleanup_by"] = "2027-03-01"
    _patch_tree_flag(root, PERMANENT_KEY, entry)
    _install_permanent_switch(root, on=True)
    _write_overlays(
        root,
        {
            "dev": {PERMANENT_KEY: "on", PERMANENT_SWITCH: "on"},
            "staging": {PERMANENT_KEY: "on", PERMANENT_SWITCH: "on"},
            "production": {PERMANENT_KEY: "on", PERMANENT_SWITCH: "on"},
        },
    )
    rel = _spec(
        root,
        _permanent_flag_block(),
        name="spec-1-1-landed.md",
        status="done",
        body=_verification("tests/test_flagged.py"),
    )

    rc, payload = _tree_json(root, capsys)

    assert rc == 1
    env = [f for f in payload["findings"] if f["kind"] == "flag-default-env-mismatch"]
    assert len(env) == 1
    assert env[0]["path"] == rel
    assert env[0]["key"] == PERMANENT_KEY


def test_an_overdue_ordinary_flag_still_gets_flag_clock_overdue_with_the_switch_on(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path, tree_keys=[KEY])
    _write(root, "src/pkg/reader.py", f'flag("{KEY}")\n')
    _patch_tree_flag(
        root,
        KEY,
        _boolean_flag_entry(KEY, on_everywhere="2020-01-01"),
    )
    _install_permanent_switch(root, on=True)

    rc, payload = _tree_json(root, capsys, "--run-date", "2026-10-01")

    assert rc == 1
    assert "flag-clock-overdue" in _kinds(payload)


# --- shared flag key: latest done declaration judged (Story 34.6) ---------------------------------


SHARED_KEY = "pyforge.test.shared_cap"


def _env_flag_block(
    *, production: str = "off", staging: str = "on", dev: str = "on"
) -> str:
    return f"""flag:
  key: {SHARED_KEY}
  provider: openfeature-file
  default: {{production: {production}, staging: {staging}, dev: {dev}}}
  scope: global
  fallback: "the legacy behaviour"
  cleanup: 90 days after ON in every environment (Q4)
"""


def _shared_key_fixture(tmp_path: Path) -> Path:
    root = _fixture(tmp_path, tree_keys=[SHARED_KEY])
    _write(root, "src/pkg/reader.py", f'flag("{SHARED_KEY}")\n')
    _write_test(root, SHARED_KEY, KIT_TEST, rel="tests/test_shared_key.py")
    return root


_SHARED_LANDED_BODY = _verification("tests/test_shared_key.py")


def test_two_done_specs_sharing_a_key_judge_only_the_latest_when_the_tree_matches_it(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _shared_key_fixture(tmp_path)
    _write_overlays(
        root,
        {
            "dev": {SHARED_KEY: "on"},
            "staging": {SHARED_KEY: "on"},
            "production": {SHARED_KEY: "off"},
        },
    )
    _spec(
        root,
        _env_flag_block(production="off", staging="off", dev="off"),
        name="spec-74-1-first-ship.md",
        project="pyforge-steward",
        status="done",
        body=_SHARED_LANDED_BODY,
    )
    _spec(
        root,
        _env_flag_block(production="off", staging="on", dev="on"),
        name="spec-74-2-second-ship.md",
        project="pyforge-steward",
        status="done",
        body=_SHARED_LANDED_BODY,
    )

    rc, payload = _tree_json(root, capsys)

    assert rc == 0
    assert "flag-default-env-mismatch" not in _kinds(payload)


def test_mismatch_findings_name_the_latest_declaration_not_an_earlier_one(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _shared_key_fixture(tmp_path)
    _write_overlays(
        root,
        {
            "dev": {SHARED_KEY: "off"},
            "staging": {SHARED_KEY: "off"},
            "production": {SHARED_KEY: "off"},
        },
    )
    rel_1 = _spec(
        root,
        _env_flag_block(production="off", staging="off", dev="off"),
        name="spec-74-1-first-ship.md",
        project="pyforge-steward",
        status="done",
        body=_SHARED_LANDED_BODY,
    )
    rel_2 = _spec(
        root,
        _env_flag_block(production="off", staging="on", dev="on"),
        name="spec-74-2-second-ship.md",
        project="pyforge-steward",
        status="done",
        body=_SHARED_LANDED_BODY,
    )

    rc, payload = _tree_json(root, capsys)

    assert rc == 1
    env = [f for f in payload["findings"] if f["kind"] == "flag-default-env-mismatch"]
    assert {f["path"] for f in env} == {rel_2}
    assert {f["path"] for f in env}.isdisjoint({rel_1})
    assert len(env) == 2
    messages = " ".join(f["message"] for f in env)
    assert "dev" in messages and "staging" in messages


def test_spec_mode_skips_env_mismatch_on_the_earlier_declaration_and_matches_tree_on_the_latest(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _shared_key_fixture(tmp_path)
    _write_overlays(
        root,
        {
            "dev": {SHARED_KEY: "off"},
            "staging": {SHARED_KEY: "off"},
            "production": {SHARED_KEY: "off"},
        },
    )
    rel_1 = _spec(
        root,
        _env_flag_block(production="off", staging="off", dev="off"),
        name="spec-74-1-first-ship.md",
        project="pyforge-steward",
        status="done",
        body=_SHARED_LANDED_BODY,
    )
    rel_2 = _spec(
        root,
        _env_flag_block(production="off", staging="on", dev="on"),
        name="spec-74-2-second-ship.md",
        project="pyforge-steward",
        status="done",
        body=_SHARED_LANDED_BODY,
    )

    rc_1, out_1, _ = _run(root, "--spec", rel_1, capsys=capsys)
    payload_1 = json.loads(out_1)
    rc_2, out_2, _ = _run(root, "--spec", rel_2, capsys=capsys)
    payload_2 = json.loads(out_2)
    _rc_tree, payload_tree = _tree_json(root, capsys)

    assert rc_1 == 0
    assert "flag-default-env-mismatch" not in _kinds(payload_1)
    assert rc_2 == 1
    tree_env = [
        f
        for f in payload_tree["findings"]
        if f["path"] == rel_2 and f["kind"] == "flag-default-env-mismatch"
    ]
    spec_env = [
        f for f in payload_2["findings"] if f["kind"] == "flag-default-env-mismatch"
    ]
    assert spec_env == tree_env


def test_story_key_order_is_numeric_so_87_11_beats_87_3(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _shared_key_fixture(tmp_path)
    _write_overlays(
        root,
        {
            "dev": {SHARED_KEY: "on"},
            "staging": {SHARED_KEY: "on"},
            "production": {SHARED_KEY: "off"},
        },
    )
    _spec(
        root,
        _env_flag_block(production="off", staging="off", dev="off"),
        name="spec-87-3-earlier.md",
        project="pyforge-marshal",
        status="done",
        body=_SHARED_LANDED_BODY,
    )
    _spec(
        root,
        _env_flag_block(production="off", staging="on", dev="on"),
        name="spec-87-11-later.md",
        project="pyforge-marshal",
        status="done",
        body=_SHARED_LANDED_BODY,
    )

    rc, payload = _tree_json(root, capsys)

    assert rc == 0
    assert "flag-default-env-mismatch" not in _kinds(payload)


def test_a_single_done_declaration_keeps_todays_mismatch_message(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _shared_key_fixture(tmp_path)
    _write_overlays(
        root,
        {
            "dev": {SHARED_KEY: "on"},
            "staging": {SHARED_KEY: "on"},
            "production": {SHARED_KEY: "on"},
        },
    )
    rel = _spec(
        root,
        _env_flag_block(production="off", staging="on", dev="on"),
        name="spec-74-1-only-declaration.md",
        project="pyforge-steward",
        status="done",
        body=_SHARED_LANDED_BODY,
    )

    rc, payload = _tree_json(root, capsys)

    assert rc == 1
    env = [f for f in payload["findings"] if f["kind"] == "flag-default-env-mismatch"]
    assert len(env) == 1
    assert env[0]["path"] == rel
    assert env[0]["message"] == (
        f"`done` spec declares `production: off` for flag `{SHARED_KEY}` but the tree renders `on`"
    )


def test_cross_station_same_key_still_reports_each_station_that_disagrees(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _shared_key_fixture(tmp_path)
    _write_overlays(
        root,
        {
            "dev": {SHARED_KEY: "off"},
            "staging": {SHARED_KEY: "off"},
            "production": {SHARED_KEY: "off"},
        },
    )
    rel_steward = _spec(
        root,
        _env_flag_block(production="off", staging="on", dev="on"),
        name="spec-10-1-steward.md",
        project="pyforge-steward",
        status="done",
        body=_SHARED_LANDED_BODY,
    )
    rel_herald = _spec(
        root,
        _env_flag_block(production="off", staging="on", dev="on"),
        name="spec-10-1-herald.md",
        project="pyforge-herald",
        status="done",
        body=_SHARED_LANDED_BODY,
    )

    rc, payload = _tree_json(root, capsys)

    assert rc == 1
    env = [f for f in payload["findings"] if f["kind"] == "flag-default-env-mismatch"]
    assert {f["path"] for f in env} == {rel_steward, rel_herald}


def test_a_not_done_later_spec_does_not_supersede_the_done_declaration(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _shared_key_fixture(tmp_path)
    rel_1 = _spec(
        root,
        _env_flag_block(production="off", staging="off", dev="off"),
        name="spec-74-1-done.md",
        project="pyforge-steward",
        status="done",
        body=_SHARED_LANDED_BODY,
    )
    _spec(
        root,
        _env_flag_block(production="off", staging="on", dev="on"),
        name="spec-74-2-backlog.md",
        project="pyforge-steward",
        status="backlog",
        body=_SHARED_LANDED_BODY,
    )
    _write_overlays(
        root,
        {
            "dev": {SHARED_KEY: "on"},
            "staging": {SHARED_KEY: "on"},
            "production": {SHARED_KEY: "off"},
        },
    )

    rc, payload = _tree_json(root, capsys)

    assert rc == 1
    env = [f for f in payload["findings"] if f["kind"] == "flag-default-env-mismatch"]
    assert {f["path"] for f in env} == {rel_1}
    assert len(env) == 2


def test_judging_every_done_spec_for_env_defaults_would_red_the_shared_key_fixture(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    """Mutation guard (Story 34.6): reverting the latest-only rule fails this test."""
    root = _shared_key_fixture(tmp_path)
    _write_overlays(
        root,
        {
            "dev": {SHARED_KEY: "on"},
            "staging": {SHARED_KEY: "on"},
            "production": {SHARED_KEY: "off"},
        },
    )
    rel_1 = _spec(
        root,
        _env_flag_block(production="off", staging="off", dev="off"),
        name="spec-74-1-first-ship.md",
        project="pyforge-steward",
        status="done",
        body=_SHARED_LANDED_BODY,
    )
    _spec(
        root,
        _env_flag_block(production="off", staging="on", dev="on"),
        name="spec-74-2-second-ship.md",
        project="pyforge-steward",
        status="done",
        body=_SHARED_LANDED_BODY,
    )
    inputs = flag_gate_check.load_inputs(root)
    frontmatter, _ = flag_rule.read_frontmatter(rel_1, repo_root=root)
    assert frontmatter is not None
    naive = flag_gate_check.judge_spec_env_defaults(
        rel_1,
        frontmatter,
        inputs.tree,
        inputs.overlays,
        inputs.exemptions,
        env_default_targets=frozenset({rel_1}),
    )
    assert naive


def test_a_malformed_overlay_document_is_exit_2_and_names_the_input(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path)
    _write_overlays(root, {"dev": "not-a-mapping"})

    rc, _out, err = _run(root, capsys=capsys)

    assert rc == 2
    assert "flag-overlays.json" in err


# --- the live tree: what holds whatever stories it carries ---------------------------------------


@pytest.mark.skipif(git is None, reason="git is not installed")
def test_every_key_the_live_tree_holds_is_read_in_src_or_scripts():
    tree = flag_gate_check.load_tree(REPO_ROOT)

    assert flag_gate_check.orphan_keys(REPO_ROOT, tree) == []


@pytest.mark.skipif(git is None, reason="git is not installed")
def test_the_live_tree_has_no_unknown_exemption_no_landed_key_missing_and_no_orphan():
    # Deliberately not "exit 0": a post-rule story that lacks both blocks is a FAIL owned by its Smith,
    # and this suite must not turn red for it a second time; the same holds for a `done` flagged story whose
    # Verification names no two-state test (Story 34.5), which is equally its own Smith's to fix.
    # It pins the honesty of the tree and the roster.
    owned = {
        flag_gate_check.K_MISSING,
        flag_gate_check.K_NO_STORY_FILE,  # the same story, with no file to carry the block (doctor Story 89.2)
        flag_gate_check.K_STORY_TYPE,  # the same story, in a file `tickets.py` does not read as its own
        flag_gate_check.K_NO_TEST,
        flag_gate_check.K_TEST_MISSING,
        flag_gate_check.K_NOT_TWO_STATE,
        flag_gate_check.K_DEFAULT_ENV,
    }
    inputs = flag_gate_check.load_inputs(REPO_ROOT)

    _judged, findings = flag_gate_check.judge_tree(REPO_ROOT, inputs)

    assert {f.kind for f in findings} <= {*owned, flag_gate_check.K_PRE_RULE}
    assert [
        f
        for f in findings
        if f.severity == flag_gate_check.FAIL and f.kind not in owned
    ] == []


# --- one declared source, outside every station --------------------------------------------------


def test_the_gate_holds_no_copy_of_the_exemption_list_and_names_no_live_key():
    source = GATE.read_text(encoding="utf-8")

    assert [v for v in flag_rule.load_exemptions() if v in source] == []
    assert [k for k in flag_gate_check.load_tree(REPO_ROOT) if k in source] == []


#: The calls that load (or locate) a module by its name at run time: each is a dynamic import.
_LOADERS = frozenset(
    {
        "import_module",
        "__import__",
        "find_spec",
        "spec_from_file_location",
        "run_module",
        "run_path",
    }
)


def test_the_gate_names_one_station_module_the_store_adapter_loaded_dynamically_and_imports_no_other():
    """The gate lives outside every station (Charter section 6) and names exactly one station module, Doctor's store
    adapter (``STORE_ADAPTER``, doctor Story 83.6), which it loads at run time and never by an import statement. No
    other station module is imported, statically or dynamically: a loader called with an argument that is not a
    string constant of the module cannot be shown to load the adapter, so it fails too. It never reads the second
    tree."""
    source = GATE.read_text(encoding="utf-8")
    tree = ast.parse(source)
    imported = [
        alias.name if isinstance(node, ast.Import) else (node.module or "")
        for node in ast.walk(tree)
        if isinstance(node, (ast.Import, ast.ImportFrom))
        for alias in (node.names if isinstance(node, ast.Import) else [node])
    ]
    constants = {
        target.id: node.value.value
        for node in tree.body
        if isinstance(node, ast.Assign)
        and isinstance(node.value, ast.Constant)
        and isinstance(node.value.value, str)
        for target in node.targets
        if isinstance(target, ast.Name)
    }

    def _loaded(call: ast.Call) -> str:
        argument = call.args[0] if call.args else None
        if isinstance(argument, ast.Constant) and isinstance(argument.value, str):
            return argument.value
        if isinstance(argument, ast.Name) and argument.id in constants:
            return constants[argument.id]
        return f"<not a string constant: {ast.unparse(call)}>"

    loaded = [
        _loaded(node)
        for node in ast.walk(tree)
        if isinstance(node, ast.Call)
        and (
            node.func.attr
            if isinstance(node.func, ast.Attribute)
            else getattr(node.func, "id", "")
        )
        in _LOADERS
    ]
    stations = [name for name in planning_store.initiatives() if name != "guild"]
    station_module = re.compile(rf"pyforge\.(?:{'|'.join(stations)})(?:\.\w+)*")
    named = {
        node.value
        for node in ast.walk(tree)
        if isinstance(node, ast.Constant)
        and isinstance(node.value, str)
        and station_module.fullmatch(node.value)
    }

    assert flag_gate_check.STORE_ADAPTER == "pyforge.doctor.sources.store"
    assert not [m for m in imported if m == "pyforge" or m.startswith("pyforge.")]
    assert loaded and set(loaded) == {flag_gate_check.STORE_ADAPTER}, loaded
    assert named == {flag_gate_check.STORE_ADAPTER}
    assert (
        ".steward/flags.json" not in source
    )  # steward Story 76.3 folds that second tree into the one tree


KIT_SRC = (
    REPO_ROOT
    / "src"
    / "shared"
    / "packages"
    / "pyforge-testing-kit"
    / "src"
    / "pyforge"
    / "testing_kit"
)


def test_the_gates_kit_helper_is_what_marshal_74_1_landed():
    """A rename in the kit would silently red the first story that uses it; read the kit, never import it."""
    helper = flag_gate_check._KIT_HELPER
    flags = ast.parse((KIT_SRC / "flags.py").read_text(encoding="utf-8"))
    package = ast.parse((KIT_SRC / "__init__.py").read_text(encoding="utf-8"))

    defined = {node.name for node in flags.body if isinstance(node, ast.FunctionDef)}
    reexported = {
        alias.name
        for node in package.body
        if isinstance(node, ast.ImportFrom)
        and node.module == "pyforge.testing_kit.flags"
        for alias in node.names
    }
    assert helper in defined
    assert helper in reexported
    # and the gate's own import pattern accepts the module the kit defines it in
    assert flag_gate_check._KIT_IMPORT.search(
        f"from pyforge.testing_kit.flags import {helper}\n"
    )
    assert flag_gate_check._KIT_CALL.search(f'@{helper}("{KEY}")')


def test_the_gate_declares_itself_a_repo_scope_detector():
    tree = ast.parse(GATE.read_text(encoding="utf-8"))
    declared = [
        ast.literal_eval(node.value)
        for node in tree.body
        if isinstance(node, ast.Assign)
        and any(isinstance(t, ast.Name) and t.id == "DETECTOR" for t in node.targets)
    ]

    assert declared == [{"scope": "repo"}]


# --- doctor Story 83.6: the subjects are the ticket tree's plans and story files ------------------------------------


def test_a_built_plan_is_judged_as_a_done_one_is(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    """v7's `built` (finished by its build, not yet landed) is judged as `done`: its key must be in the tree, and a
    pre-rule one is history, never warned about."""
    root = _fixture(tmp_path)
    verdicts = {}
    for status in ("done", "built"):
        rel = _spec(
            root,
            FLAG_BLOCK.format(key="pyforge.test.gone"),
            name=f"spec-1-{len(verdicts) + 1}-{status}.md",
            status=status,
        )
        verdicts[status] = rel
    pre = _spec(root, name="spec-2-1-pre-built.md", status="built")
    _fixture(tmp_path, baseline=[pre])

    rc, payload = _tree_json(root, capsys)

    assert rc == 1
    not_in_tree = {
        f["path"] for f in payload["findings"] if f["kind"] == "flag-key-not-in-tree"
    }
    assert not_in_tree == set(verdicts.values())
    assert not any(f["path"] == pre for f in payload["findings"])


def test_a_built_plan_is_the_latest_declaration_of_its_key_so_the_done_one_before_it_is_not_judged_on_its_defaults(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    """Within a station only the latest landed declaration of a key is compared to the tree (Story 34.6), and a
    `built` plan is landed as a `done` one is: the `done` plan before it, whose defaults the tree no longer renders,
    is not judged."""
    root = _shared_key_fixture(tmp_path)
    _write_overlays(
        root,
        {
            "dev": {SHARED_KEY: "on"},
            "staging": {SHARED_KEY: "on"},
            "production": {SHARED_KEY: "off"},
        },
    )
    _spec(
        root,
        _env_flag_block(production="off", staging="off", dev="off"),
        name="spec-74-1-first-ship.md",
        project="pyforge-steward",
        status="done",
        body=_SHARED_LANDED_BODY,
    )
    _spec(
        root,
        _env_flag_block(production="off", staging="on", dev="on"),
        name="spec-74-2-second-ship.md",
        project="pyforge-steward",
        status="built",
        body=_SHARED_LANDED_BODY,
    )

    rc, payload = _tree_json(root, capsys)

    assert (rc, payload["findings"], payload["specs_judged"]) == (0, [], 2)


def test_a_built_flagged_plan_whose_production_default_disagrees_with_the_overlay_is_one_fail_as_a_done_one_is(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _landed_root(tmp_path)
    _write_overlays(
        root, {"dev": {KEY: "on"}, "staging": {KEY: "on"}, "production": {KEY: "on"}}
    )
    rel = _landed_spec(root, _verification("tests/test_flagged.py"), status="built")
    _write_test(root, KEY, KIT_TEST)

    rc, payload = _tree_json(root, capsys)

    assert rc == 1
    assert [(f["kind"], f["path"], f["key"]) for f in payload["findings"]] == [
        ("flag-default-env-mismatch", rel, KEY)
    ]
    assert "production" in payload["findings"][0]["message"]


def test_a_built_flagged_plan_whose_verification_names_no_test_is_one_fail_as_a_done_one_is(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _landed_root(tmp_path)
    rel = _landed_spec(root, "body\n", status="built")

    rc, payload = _tree_json(root, capsys)

    assert rc == 1
    assert [(f["kind"], f["path"], f["key"]) for f in payload["findings"]] == [
        ("flag-verification-names-no-test", rel, KEY)
    ]


def test_an_entry_with_no_plan_is_judged_from_its_story_file(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    """An unstarted ticket's story file carries its build type (`v6_type`, as the conversion wrote it) and its flag
    block (ruling (ag)): with neither block nor exemption a feature FAILs, with the block it passes."""
    root = _fixture(tmp_path, tree_keys=["pyforge.test.flagged"])
    _write(root, "src/pkg/reader.py", 'flag("pyforge.test.flagged")\n')
    bare = _story_file(root, name="spec-1-1-bare.md")
    _story_file(
        root, FLAG_BLOCK.format(key="pyforge.test.flagged"), name="spec-1-2-flagged.md"
    )
    _story_file(root, name="spec-1-3-chore.md", fields={"v6_type": "chore"})
    _story_file(
        root, name="spec-1-4-native.md", fields={}
    )  # `type: story`, the ticket's kind: no build type

    rc, payload = _tree_json(root, capsys)

    assert rc == 1
    assert [(f["kind"], f["path"]) for f in payload["findings"]] == [
        ("flag-missing", bare)
    ]
    assert payload["specs_judged"] == 4

    rc, out, _ = _run(root, "--spec", bare, capsys=capsys)
    assert (rc, json.loads(out)["verdict"]) == (1, "red")


def test_a_plan_beside_its_story_file_is_the_one_judged(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path)
    story = _story_file(root, name="spec-1-1-both.md")
    plan = _spec(root, "flag-exempt: alpha\n", name="spec-1-1-both.md")

    rc, payload = _tree_json(root, capsys)

    assert (rc, payload["findings"], payload["specs_judged"]) == (0, [], 1)
    assert flag_gate_check.story_specs(root) == [plan]
    assert story not in flag_gate_check.story_specs(root)


def test_a_plan_or_story_file_no_entry_names_is_judged_on_its_own_as_a_story_of_its_initiative(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    """`subjects` lists every plan and story file of an epic, not only those an entry joins: a plan whose `ticket`
    names no entry, and a story file whose `id` no entry holds, are each judged as a story of the initiative, with
    no entry ids and no v6 key, never left out (a file the gate leaves out is a silent green)."""
    root = _fixture(tmp_path)
    entries = (
        kit.Entry(
            id=1,
            title="Joined",
            v6_key="1-1-joined",
            plan=kit.Plan(frontmatter={"type": "feature", "flag-exempt": "alpha"}),
        ),
        kit.Entry(
            id=2,
            title="Unnamed plan",
            plan=kit.Plan(frontmatter={"type": "feature"}),
            listed=False,
        ),
        kit.Entry(
            id=3, title="Unnamed story", story={"v6_type": "feature"}, listed=False
        ),
    )
    built = kit.build_store(
        root,
        (
            kit.Initiative(
                name="doctor", epics=(kit.Epic(id=1, title="Epic 1", entries=entries),)
            ),
        ),
    )
    joined, plan, story = (
        built.plans["doctor:1.1"].relative_to(root).as_posix(),
        built.plans["doctor:1.2"].relative_to(root).as_posix(),
        built.story_files["doctor:1.3"].relative_to(root).as_posix(),
    )
    assert [
        entry.ref for entry in flag_gate_check._store_adapter().entries(root, "doctor")
    ] == ["1.1"]

    rc, payload = _tree_json(root, capsys)

    assert (rc, payload["specs_judged"]) == (1, 3)
    assert sorted(
        (f["kind"], f["path"], f["station"]) for f in payload["findings"]
    ) == sorted(
        [
            ("flag-missing", plan, "pyforge-doctor"),
            ("flag-missing", story, "pyforge-doctor"),
        ]
    )
    assert {
        s.rel: (s.station, s.order, s.v6_key) for s in flag_gate_check.subjects(root)
    } == {
        joined: ("pyforge-doctor", (1, 1), "1-1-joined"),
        plan: ("pyforge-doctor", (0, 0), ""),
        story: ("pyforge-doctor", (0, 0), ""),
    }


def test_a_tree_with_no_planning_store_is_unknown_exit_2(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    """A gate that reads nothing is a silent green: no `tickets/` folder is exit 2, never a pass over no story."""
    root = _fixture(tmp_path)
    shutil.rmtree(next((root / "_bmad-output").iterdir()) / "tickets")

    rc, payload = _tree_json(root, capsys)
    assert (rc, payload["verdict"]) == (2, "unknown")
    assert "planning store cannot be read" in payload["error"]

    rc, out, err = _run(root, capsys=capsys)
    assert rc == 2
    assert "unknown" in err and "ok --" not in out


def test_an_adapter_doctor_does_not_install_is_loaded_once_more_from_the_checkouts_doctor_source(
    monkeypatch: pytest.MonkeyPatch,
):
    """Doctor is not installed in every environment that runs the scripts suite: a failed import of the store adapter
    is retried once with this checkout's Doctor source on `sys.path`, as the inventory loads Doctor's join."""
    fallback = str(REPO_ROOT / "src" / "shared" / "packages" / "pyforge-doctor" / "src")
    monkeypatch.setattr(sys, "path", [entry for entry in sys.path if entry != fallback])
    real = flag_gate_check.importlib.import_module
    calls: list[tuple[str, bool]] = []

    def _first_fails(name: str):
        calls.append((name, fallback in sys.path))
        if len(calls) == 1:
            raise ImportError("no module named pyforge.doctor")
        return real(name)

    monkeypatch.setattr(flag_gate_check.importlib, "import_module", _first_fails)

    adapter = flag_gate_check._store_adapter()

    assert adapter.__name__ == "pyforge.doctor.sources.store"
    assert calls == [(adapter.__name__, False), (adapter.__name__, True)]
    assert sys.path[-1] == fallback


def test_a_story_whose_adapter_cannot_be_loaded_is_unknown_exit_2(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
):
    root = _fixture(tmp_path)
    _spec(root)

    def _missing(_name: str):
        raise ImportError("no module named pyforge.doctor")

    monkeypatch.setattr(flag_gate_check.importlib, "import_module", _missing)

    rc, payload = _tree_json(root, capsys)
    assert (rc, payload["verdict"]) == (2, "unknown")
    assert "store adapter" in payload["error"]


# --- a Story built under BMAD v7 (doctor Story 89.2, FTFLAG-CAP-1) -----------------------------
#
# A v7 entry carries no ``v6_key``. Its Story file names the ticket's kind (`type: story`, `spike` or `bug`), and a
# build of BMAD v7.3.0 writes a result file that carries a status and no type. ``_v7_store`` builds such a store.

V7_REF = "doctor:89.1"


def _v7_store(root: Path, *entries, files: dict[str, str] | None = None):
    """A store whose doctor Epic 89 holds ``entries``; ``files`` are written into the epic's folder."""
    epic = kit.Epic(id=89, title="Rules", entries=entries, files=files or {})
    return kit.build_store(root, (kit.Initiative(name="doctor", epics=(epic,)),))


def _result(ticket: int, status: str, body: str = "") -> str:
    return f"---\ntitle: a story\nticket: {ticket}\nstatus: {status}\n---\n{body}"


def _set_v7_baseline(root: Path, refs: object) -> None:
    path = root / "docs" / "governance" / "flag-rule-baseline.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    data["v7_stories"] = refs
    path.write_text(json.dumps(data), encoding="utf-8")


def _found(payload: dict) -> list[tuple[str, str]]:
    return [(f["kind"], f["path"]) for f in payload["findings"]]


def test_a_v7_story_with_no_key_is_refused_in_both_modes(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path)
    built = _v7_store(root, kit.Entry(id=1, title="Native", story={}))
    rel = built.story_files[V7_REF].relative_to(root).as_posix()

    rc, payload = _tree_json(root, capsys)
    assert (rc, _found(payload)) == (1, [("flag-missing", rel)])
    message = payload["findings"][0]["message"]
    assert "`type: story`" in message and "BMAD v7" in message
    assert "type: feature" not in message
    assert payload["findings"][0]["station"] == "pyforge-doctor"

    rc, out, _ = _run(root, "--spec", rel, capsys=capsys)
    assert (rc, json.loads(out)["verdict"], _found(json.loads(out))) == (
        1,
        "red",
        [("flag-missing", rel)],
    )


@pytest.mark.parametrize(
    ("story", "kinds"),
    [
        ({"flag-exempt": "alpha"}, []),
        ({"flag-exempt": "gamma"}, ["flag-exempt-unknown"]),
        (
            {
                "flag": {
                    "key": "pyforge.doctor.new",
                    "provider": "openfeature-file",
                    "default": "off",
                    "scope": "global",
                    "fallback": "the legacy behaviour",
                    "cleanup": "90 days after ON",
                }
            },
            [],
        ),
        ({"flag": {"key": "pyforge.doctor.new"}}, ["flag-missing"]),
    ],
    ids=["exempt", "unlisted-exemption", "block", "partial-block"],
)
def test_a_v7_storys_key_is_judged_as_a_feature_specs_is(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], story: dict, kinds: list[str]
):
    root = _fixture(tmp_path)
    _v7_store(root, kit.Entry(id=1, title="Native", story=story))

    rc, payload = _tree_json(root, capsys)

    assert (rc, _kinds(payload)) == (1 if kinds else 0, kinds)


def test_spec_mode_passes_a_standalone_products_story_by_the_repositorys_own_list(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    """Doctor Story 89.8: the list this repository holds has ``standalone-product``, so ``--spec`` passes a v7 Story
    that carries it. A value the list does not hold is still refused."""
    root = _fixture(tmp_path, exemptions=flag_rule.load_exemptions())
    built = _v7_store(
        root,
        kit.Entry(
            id=1, title="Standalone", story={"flag-exempt": "standalone-product"}
        ),
        kit.Entry(id=2, title="Unlisted", story={"flag-exempt": "someday"}),
    )

    results = {}
    for value, ref in (("standalone-product", V7_REF), ("someday", "doctor:89.2")):
        rel = built.story_files[ref].relative_to(root).as_posix()
        rc, out, _ = _run(root, "--spec", rel, capsys=capsys)
        payload = json.loads(out)
        results[value] = (rc, payload["verdict"], _kinds(payload))

    assert results == {
        "standalone-product": (0, "pass", []),
        "someday": (1, "red", ["flag-exempt-unknown"]),
    }


def test_a_spike_a_bug_and_a_story_minted_before_the_rule_reached_v7_stay_out_of_scope(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path)
    built = _v7_store(
        root,
        kit.Entry(id=1, title="Listed", story={}),
        kit.Entry(id=2, title="A spike", type="spike", story={}),
        kit.Entry(id=3, title="A bug", type="bug", story={}),
        kit.Entry(id=4, title="Converted", v6_key="89-4-converted", story={}),
        kit.Entry(id=5, title="A bare spike", type="spike"),
        kit.Entry(id=6, title="Minted today", story={}),
    )
    _set_v7_baseline(root, [V7_REF])

    rc, payload = _tree_json(root, capsys)

    today = built.story_files["doctor:89.6"].relative_to(root).as_posix()
    assert (rc, _found(payload)) == (1, [("flag-missing", today)])


def test_a_story_file_cannot_take_itself_out_of_scope(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    """The entry's ``v6_key`` says a story came from v6, and the baseline says when a v7 one was minted. A date or a
    `v6_type` the Story file states about itself moves nothing."""
    root = _fixture(tmp_path)
    built = _v7_store(
        root,
        kit.Entry(
            id=1, title="Dated", story={"v6_type": "chore", "created": "2026-09-01"}
        ),
    )

    rc, payload = _tree_json(root, capsys)

    rel = built.story_files[V7_REF].relative_to(root).as_posix()
    assert (rc, _found(payload)) == (1, [("flag-missing", rel)])


def test_a_v7_story_with_a_result_file_is_judged_from_its_story_file(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    """A result file carries no type and no key. The first Story's own name ends in ``-result.md``, as doctor Story
    88.1's does, so no file is told from another by its name."""
    root = _fixture(tmp_path)
    entries = (
        kit.Entry(id=1, title="The status sits in a result", story={}),
        kit.Entry(id=2, title="Keyed", story={"flag-exempt": "alpha"}),
    )
    built = _v7_store(
        root,
        *entries,
        files={
            "tickets/story-the-status-sits-in-a-result-result.md": _result(1, "done"),
            "tickets/story-keyed-result.md": _result(2, "in-review"),
        },
    )
    rel = built.story_files[V7_REF].relative_to(root).as_posix()
    assert rel.endswith("/story-the-status-sits-in-a-result.md")

    rc, payload = _tree_json(root, capsys)
    assert (rc, _found(payload), payload["specs_judged"]) == (
        1,
        [("flag-missing", rel)],
        2,
    )

    rc, out, _ = _run(root, "--spec", rel, capsys=capsys)
    assert (rc, json.loads(out)["verdict"]) == (1, "red")


def test_a_v7_story_with_no_file_to_carry_the_key_is_refused_by_name(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    """An entry with a result file and no Story file, and an entry with neither, are Stories in the rule's scope: the
    gate names each one, where it passed both with no word."""
    root = _fixture(tmp_path)
    _v7_store(
        root,
        kit.Entry(id=1, title="Marked only"),
        kit.Entry(id=2, title="Bare entry"),
        kit.Entry(id=3, title="Bare entry of before"),
        files={"tickets/story-marked-only-result.md": _result(1, "draft")},
    )
    _set_v7_baseline(root, ["doctor:89.3"])

    rc, payload = _tree_json(root, capsys)

    assert rc == 1
    assert _kinds(payload) == ["flag-story-file-missing"] * 2
    by_ref = {
        ref: f
        for f in payload["findings"]
        for ref in ("doctor:89.1", "doctor:89.2")
        if ref in f["message"]
    }
    assert by_ref["doctor:89.1"]["path"].endswith("/story-marked-only-result.md")
    assert by_ref["doctor:89.2"]["path"].endswith("/tickets/tickets.toml#2")
    assert all("tickets.py pull" in f["message"] for f in payload["findings"])

    rc, out, _ = _run(root, "--spec", by_ref["doctor:89.1"]["path"], capsys=capsys)
    assert (rc, _kinds(json.loads(out))) == (1, ["flag-story-file-missing"])


def test_a_key_in_a_result_file_does_not_stand_in_for_the_story_files(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path)
    keyed = _result(1, "draft").replace("ticket: 1\n", "ticket: 1\nflag-exempt: alpha\n")
    _v7_store(
        root,
        kit.Entry(id=1, title="Marked only"),
        files={"tickets/story-marked-only-result.md": keyed},
    )

    rc, payload = _tree_json(root, capsys)

    assert (rc, _kinds(payload)) == (1, ["flag-story-file-missing"])


def test_a_v7_story_with_a_build_plan_and_no_story_file_is_read_from_its_plan(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path)
    built = _v7_store(
        root,
        kit.Entry(id=1, title="Bare plan", plan=kit.Plan(frontmatter={"type": "chore"})),
        kit.Entry(
            id=2,
            title="Keyed plan",
            plan=kit.Plan(frontmatter={"type": "chore", "flag-exempt": "alpha"}),
        ),
    )

    rc, payload = _tree_json(root, capsys)

    rel = built.plans[V7_REF].relative_to(root).as_posix()
    assert (rc, _found(payload)) == (1, [("flag-missing", rel)])


def test_a_v7_story_file_that_joins_no_entry_is_in_scope(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path)
    built = _v7_store(
        root,
        kit.Entry(id=1, title="Unlisted", story={}, listed=False),
        kit.Entry(id=2, title="Unlisted bug", type="bug", story={}, listed=False),
    )

    rc, payload = _tree_json(root, capsys)

    rel = built.story_files[V7_REF].relative_to(root).as_posix()
    assert (rc, _found(payload)) == (1, [("flag-missing", rel)])


@pytest.mark.parametrize("status", ["done", "built"])
def test_a_landed_v7_flagged_story_is_judged_by_the_status_and_the_proof_its_result_file_holds(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], status: str
):
    """The Story file holds the block, the result file the status and the `## Verification & AC Proof` section."""
    root = _landed_root(tmp_path)
    block = {
        "key": KEY,
        "provider": "openfeature-file",
        "default": {"production": "off", "staging": "on", "dev": "on"},
        "scope": "global",
        "fallback": "the legacy behaviour",
        "cleanup": "90 days after ON",
    }
    rel = _write_test(root, KEY, KIT_TEST)

    def _judge(result: str) -> list[str]:
        _v7_store(
            root,
            kit.Entry(id=1, title="Flagged", story={"flag": block}),
            files={"tickets/story-flagged-result.md": result},
        )
        return _kinds(_tree_json(root, capsys)[1])

    proof = f"\n## Verification & AC Proof\n\n| 1 | `python -m pytest {rel} -q` | passed |\n"
    assert _judge(_result(1, status, proof)) == []
    assert _judge(_result(1, status)) == ["flag-verification-names-no-test"]
    assert _judge(_result(1, "in-progress")) == []

    (root / "src/platform/config/flags.json").write_text('{"flags": {}}', encoding="utf-8")
    assert _judge(_result(1, status, proof)) == ["flag-key-not-in-tree"]
    assert _judge(_result(1, "in-progress")) == []


@pytest.mark.skipif(git is None, reason="git is not on PATH")
def test_in_a_checkout_a_v7_storys_untracked_file_does_not_carry_its_key(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path)
    built = _v7_store(
        root, kit.Entry(id=1, title="Native", story={"flag-exempt": "alpha"})
    )
    story = built.story_files[V7_REF]
    subprocess.run([git, "init", "-q", str(root)], check=True)
    subprocess.run([git, "-C", str(root), "add", "-A"], check=True)
    assert _tree_json(root, capsys)[0] == 0

    subprocess.run([git, "-C", str(root), "rm", "-q", "--cached", str(story)], check=True)
    rc, payload = _tree_json(root, capsys)
    assert (rc, _kinds(payload)) == (1, ["flag-story-file-missing"])

    breakdown = story.parent / "tickets.toml"
    subprocess.run([git, "-C", str(root), "rm", "-q", "--cached", str(breakdown)], check=True)
    assert _tree_json(root, capsys)[0] == 0  # an epic not yet tracked holds no story to judge


def test_a_baseline_whose_v7_list_is_malformed_is_unknown_exit_2(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path)
    _v7_store(root, kit.Entry(id=1, title="Native", story={}))
    _set_v7_baseline(root, "doctor:89.1")

    rc, payload = _tree_json(root, capsys)

    assert (rc, payload["verdict"]) == (2, "unknown")
    assert "v7_stories" in payload["error"]


def test_a_feature_story_of_v6_keeps_its_scope_when_v7_builds_it(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    """A story minted under v6 and built by BMAD v7.3.0 gains a result file, which has no type: read in the story
    file's place it took a `v6_type: feature` story out of the rule's scope."""
    root = _fixture(tmp_path)
    built = _v7_store(
        root,
        kit.Entry(id=1, title="From v6", v6_key="89-1-from-v6", story={"v6_type": "feature"}),
        kit.Entry(id=2, title="A chore", v6_key="89-2-a-chore", story={"v6_type": "chore"}),
        files={
            "tickets/story-from-v6-result.md": _result(1, "done"),
            "tickets/story-a-chore-result.md": _result(2, "done"),
        },
    )

    rc, payload = _tree_json(root, capsys)

    rel = built.story_files[V7_REF].relative_to(root).as_posix()
    assert (rc, _found(payload)) == (1, [("flag-missing", rel)])
    assert "type: feature" in payload["findings"][0]["message"]


def test_a_v7_storys_key_is_read_from_its_story_file_and_not_from_the_plan_beside_it(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path)
    keyed = {"flag-exempt": "alpha"}
    built = _v7_store(
        root,
        kit.Entry(id=1, title="Key in the plan", story={}, plan=kit.Plan(frontmatter=keyed)),
        kit.Entry(id=2, title="Key in the story file", story=keyed, plan=kit.Plan()),
    )

    rc, payload = _tree_json(root, capsys)

    rel = built.story_files[V7_REF].relative_to(root).as_posix()
    assert (rc, _found(payload)) == (1, [("flag-missing", rel)])


@pytest.mark.parametrize(
    ("line", "named"),
    [("type: Story\n", "`type: Story`"), ("type: task\n", "`type: task`"), ("", "no `type`")],
    ids=["capital", "another-word", "none"],
)
def test_a_story_file_of_a_type_v7_does_not_write_is_refused_in_both_modes(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], line: str, named: str
):
    """The ticket tree reads such a file as no ticket's, so its entry has no Story file: `--spec`, which marshal's launch
    reads, passed the file, and the tree mode said the Story had none. The file holds a listed value, and one finding
    names what is wrong with it."""
    root = _fixture(tmp_path)
    built = _v7_store(
        root,
        kit.Entry(id=1, title="Native", story={"flag-exempt": "alpha"}),
        files={"tickets/story-native-result.md": _result(1, "in-progress")},
    )
    story = built.story_files[V7_REF]
    text = story.read_text(encoding="utf-8")
    assert text.count('type: "story"\n') == 1
    story.write_text(text.replace('type: "story"\n', line), encoding="utf-8")
    rel = story.relative_to(root).as_posix()

    rc, payload = _tree_json(root, capsys)

    assert (rc, _found(payload)) == (1, [("flag-story-type-unknown", rel)])
    message = payload["findings"][0]["message"]
    assert named in message
    assert all(f"`{kind}`" in message for kind in ("story", "spike", "bug"))

    rc, out, _ = _run(root, "--spec", rel, capsys=capsys)
    assert (rc, json.loads(out)["verdict"], _found(json.loads(out))) == (
        1,
        "red",
        [("flag-story-type-unknown", rel)],
    )


def test_a_story_file_of_an_unknown_type_answers_for_its_own_entry_alone(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    """The second Story has no file at all, and keeps its own finding. The third entry is a spike, which needs no key:
    its file is refused for its type."""
    root = _fixture(tmp_path)
    built = _v7_store(
        root,
        kit.Entry(id=1, title="Capital", story={"type": "Story"}),
        kit.Entry(id=2, title="Bare entry"),
        kit.Entry(id=3, title="A spike", type="spike", story={"type": "Spike"}),
    )

    rc, payload = _tree_json(root, capsys)

    capital, spike = (
        built.story_files[f"doctor:89.{n}"].relative_to(root).as_posix() for n in (1, 3)
    )
    breakdown = (Path(capital).parent / "tickets.toml").as_posix()
    assert rc == 1
    assert sorted(_found(payload)) == [
        ("flag-story-file-missing", f"{breakdown}#2"),
        ("flag-story-type-unknown", spike),
        ("flag-story-type-unknown", capital),
    ]


@pytest.mark.skipif(git is None, reason="git is not on PATH")
def test_an_untracked_story_file_of_an_unknown_type_leaves_its_entrys_own_finding(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path)
    built = _v7_store(root, kit.Entry(id=1, title="Capital", story={"type": "Story"}))
    story = built.story_files[V7_REF]
    subprocess.run([git, "init", "-q", str(root)], check=True)
    subprocess.run([git, "-C", str(root), "add", "-A"], check=True)
    assert _kinds(_tree_json(root, capsys)[1]) == ["flag-story-type-unknown"]

    subprocess.run([git, "-C", str(root), "rm", "-q", "--cached", str(story)], check=True)

    assert _kinds(_tree_json(root, capsys)[1]) == ["flag-story-file-missing"]


def test_a_tickets_kind_is_its_story_files_type_where_it_has_one(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    """`tickets.py` reads the kind from the Story file, so an entry left at `type: spike` hides no Story."""
    root = _fixture(tmp_path)
    built = _v7_store(
        root,
        kit.Entry(id=1, title="Became a story", type="spike", story={"type": "story"}),
        kit.Entry(id=2, title="Became a spike", story={"type": "spike"}),
    )

    rc, payload = _tree_json(root, capsys)

    rel = built.story_files[V7_REF].relative_to(root).as_posix()
    assert (rc, _found(payload)) == (1, [("flag-missing", rel)])


@pytest.mark.parametrize("kind", ["Story", "task", ""])
def test_an_entry_of_an_unknown_kind_with_no_story_file_is_judged_as_a_story(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], kind: str
):
    root = _fixture(tmp_path)
    _v7_store(root, kit.Entry(id=1, title="Bare entry", table={"type": kind}))

    rc, payload = _tree_json(root, capsys)

    assert (rc, _kinds(payload)) == (1, ["flag-story-file-missing"])


# --- Story 96.2 (DOCTOR-CAP-124): several keys, retired exemptions --------------------------------

MULTI_KEY_SWITCH = "pyforge.doctor.multi_key_flags"
RETIRED_EXEMPTIONS = (
    "detector-or-gate",
    "no-new-user-surface",
    "docs-only",
    "standalone-product",
)
FIRST_KEY = "pyforge.test.first"
SECOND_KEY = "pyforge.test.second"


def _two_key_block(first: str = FIRST_KEY, second: str = SECOND_KEY) -> str:
    return f"""flag:
  key:
    - {first}
    - {second}
  provider: openfeature-file
  default: {{production: off, staging: on, dev: on}}
  scope: global
  fallback: "the legacy behaviour"
  cleanup: 90 days after ON in every environment (Q4)
"""


def _install_multi_key_switch(root: Path, *, on: bool = True) -> None:
    entry = _boolean_flag_entry(MULTI_KEY_SWITCH, on_everywhere="2026-12-30")
    entry["metadata"]["cleanup_by"] = "permanent"
    if not on:
        entry["defaultVariant"] = "off"
    _patch_tree_flag(root, MULTI_KEY_SWITCH, entry)
    _write(root, "scripts/read_multi_key_switch.py", f'SWITCH = "{MULTI_KEY_SWITCH}"\n')
    tree = json.loads((root / "src/platform/config/flags.json").read_text(encoding="utf-8"))["flags"]
    variant = "on" if on else "off"
    overlays = {
        env: {key: tree[key].get("defaultVariant", "on") for key in tree}
        for env in ("dev", "staging", "production")
    }
    for env in overlays:
        overlays[env][MULTI_KEY_SWITCH] = variant
    _write_overlays(root, overlays)


def _stamp_retired_keepers(root: Path, paths: list[str]) -> None:
    path = root / "docs" / "governance" / "flag-rule-baseline.json"
    document = json.loads(path.read_text(encoding="utf-8"))
    document["flag_exemptions_retired"] = list(RETIRED_EXEMPTIONS)
    document["retired_exemption_stories"] = sorted(paths)
    path.write_text(json.dumps(document), encoding="utf-8")


def test_a_landed_story_whose_second_key_is_missing_from_the_tree_names_that_key(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    """DOCTOR-CAP-124 each: the gate names the second key the tree does not hold."""
    root = _fixture(
        tmp_path,
        exemptions=RETIRED_EXEMPTIONS + ("flag-infrastructure",),
        tree_keys=[FIRST_KEY],
    )
    _write(root, "src/pkg/reader.py", f'flag("{FIRST_KEY}")\n')
    _install_multi_key_switch(root, on=True)
    rel = _spec(root, _two_key_block(), status="done")
    _write(
        root,
        "tests/test_two_keys.py",
        "from pyforge.testing_kit.flags import flag_states\n"
        f'@flag_states("{FIRST_KEY}")\n'
        "def test_first(flag_provider):\n    assert True\n"
        f'@flag_states("{SECOND_KEY}")\n'
        "def test_second(flag_provider):\n    assert True\n",
    )
    path = root / rel
    path.write_text(
        path.read_text(encoding="utf-8")
        + "\n## Verification\n\n- `tests/test_two_keys.py`\n",
        encoding="utf-8",
    )

    rc, payload = _tree_json(root, capsys)

    named = [
        f
        for f in payload["findings"]
        if f["kind"] == "flag-key-not-in-tree" and SECOND_KEY in f["message"]
    ]
    assert rc == 1
    assert named, payload["findings"]
    assert named[0]["key"] == SECOND_KEY


@pytest.mark.parametrize("value", RETIRED_EXEMPTIONS)
def test_a_new_story_with_a_retired_exemption_fails(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], value: str
):
    """DOCTOR-CAP-124 retired: a new Story with each of the four retired exemptions, the gate fails."""
    root = _fixture(tmp_path, exemptions=RETIRED_EXEMPTIONS + ("flag-infrastructure",))
    _install_multi_key_switch(root, on=True)
    rel = _spec(root, f"flag-exempt: {value}\n")
    _stamp_retired_keepers(root, [])

    rc, payload = _tree_json(root, capsys)

    assert rc == 1, value
    retired = [f for f in payload["findings"] if f["kind"] == "flag-exempt-retired"]
    assert retired, payload["findings"]
    assert retired[0]["path"] == rel
    assert value in retired[0]["message"]


@pytest.mark.parametrize("value", RETIRED_EXEMPTIONS)
def test_an_existing_story_with_a_retired_exemption_passes(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], value: str
):
    """DOCTOR-CAP-124 kept: an existing Story with a retired exemption, the gate passes."""
    root = _fixture(tmp_path, exemptions=RETIRED_EXEMPTIONS + ("flag-infrastructure",))
    _install_multi_key_switch(root, on=True)
    rel = _spec(root, f"flag-exempt: {value}\n")
    _stamp_retired_keepers(root, [rel])

    rc, payload = _tree_json(root, capsys)

    assert rc == 0, payload["findings"]
    assert "flag-exempt-retired" not in _kinds(payload)


def test_two_keys_are_refused_when_the_multi_key_switch_is_off(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    root = _fixture(tmp_path, tree_keys=[FIRST_KEY, SECOND_KEY])
    _write(
        root,
        "src/pkg/reader.py",
        f'flag("{FIRST_KEY}")\nflag("{SECOND_KEY}")\n',
    )
    _install_multi_key_switch(root, on=False)
    _spec(root, _two_key_block())

    rc, payload = _tree_json(root, capsys)

    assert rc == 1
    assert any("one flag key" in f["message"] or "several" in f["message"] for f in payload["findings"])
