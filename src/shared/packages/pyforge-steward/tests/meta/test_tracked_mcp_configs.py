"""steward Story 158.1 (STEWRD-CAP-165, amended 2026-11-30; rulings D10, D29 and D40): every tracked MCP
config holds to one rule, from one table.

A tracked MCP config stays off a harness until that harness's MCP deny hook is live-verified (D10). No harness's config
format offers a per-tool filter the hook could trust, and ``conda_forge_server`` has no switch that drops its submission
tools (D29), so a config is tracked only when EVERY harness profile that reads it carries a ``hook_live_verified``
record whose evidence names a denied ``conda_forge_server`` submission call; until then the repository tracks no such
file at all -- never an empty server list or a per-tool filter in its place (D40). A tracked config names no
submission tool, carries no absolute or home path, and uses only the fields its harness documents; the root
``.mcp.json`` lists ``conda_forge_server`` alone, never ``marshal`` (a loop home's ``marshal init`` renders its own).

Each config is read from the index (``git show :<path>``), never the working tree, so a loop home's skip-worktree merge
of its own server entry never reds this test. The table's rows: ``.cursor/mcp.json`` (Cursor; tracked since Story 156.6),
``.agents/mcp_config.json`` (Antigravity; tracked since Story 158.2, after its live MCP denial) and ``.mcp.json`` (Claude
Code, the Copilot CLI and Devin; untracked until Story 158.4). Devin stays on the ``.mcp.json``
row until Story 158.5's capture records whether Devin CLI imports the root ``.mcp.json``; that spec's one answer line is
the only source of the answer, never Devin's documentation (re-review M17). Each rule also runs on a fixture index, one
named test per rule, so no rule is a no-op while ``.mcp.json`` is untracked (re-review M16). This module replaces
``test_cursor_mcp_config.py`` (Story 156.6), whose checks it carries.

Steward Story 168.1 (STEWRD-CAP-202; operator ruling 2026-12-19 (ek), principle P1) adds the second half: a tracked
harness file is a fresh render of the one manifest, ``.agents/mcp/servers.toml``, by ``scripts/mcp_manifest.py``, and
names no server the manifest lacks. The two judges are independent: this module's rows say which files may be tracked
and what each may hold (D10, D29, D40); the manifest says what each tracked file lists. A manifest in the index is
required for the second half only, so the fixture indexes of the first half stay manifest-free.
"""

from __future__ import annotations

import importlib.util
import json
import re
import subprocess
import sys
import tomllib
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import pytest
from pyforge.core import planning_store

# This module reads the live tree outside its package (and builds fixture repositories), so it runs in the station's
# live-tree half.
pytestmark = pytest.mark.live_tree

PROFILES = "src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles"
# Steward Story 165.11: Story 158.5's record is its plan in the steward initiative since the conversion.
DEVIN_SPEC = (
    planning_store.initiative_dir(Path(), "steward")
    / "tickets"
    / "epic-the-session-hook-reaches-every-first-class-harne"
    / "tickets"
    / "story-the-session-hook-covers-devin-and-devin-gets-a-t-plan.md"
).as_posix()
SUBMISSION_TOOLS = ("submit_pr", "prepare_submission_branch", "migrate_to_v1")
SERVER = "conda_forge_server"
#: Story 168.1: the one manifest of MCP servers and the generator that renders every harness's file from it.
MANIFEST = ".agents/mcp/servers.toml"
GENERATOR = "scripts/mcp_manifest.py"
SERVER_SCRIPT = ".agents/mcp/conda_forge_server.py"
#: Fields that would filter a server's tools: never a stand-in for a live-verified deny (D40).
FILTER_FIELDS = frozenset({"tools", "allowedTools", "allowed_tools", "disabledTools", "excludeTools", "includeTools"})
#: Cursor's documented mcp.json server fields (https://cursor.com/docs, the MCP page).
CURSOR_FIELDS = frozenset({"type", "command", "args", "env", "envFile", "url", "headers", "auth"})
#: Claude Code's documented .mcp.json server fields (https://docs.claude.com/en/docs/claude-code/mcp).
CLAUDE_FIELDS = frozenset({"type", "command", "args", "env", "url", "headers"})
#: Antigravity's documented mcp_config.json server fields (agy 1.5.22's bundled agy-customizations/docs/mcp_servers.md:
#: a stdio command with args and env, or a Streamable HTTP url, `serverUrl` its legacy key; steward Story 158.2).
ANTIGRAVITY_FIELDS = frozenset({"command", "args", "env", "url", "serverUrl"})
#: Story 158.5's answer line (its AC5b): `- <date>: Devin CLI <version> imports the root .mcp.json: yes|no, output ...`.
_DEVIN_ANSWER_RE = re.compile(
    r"^- [0-9]{4}-[0-9]{2}-[0-9]{2}: Devin CLI \S+ imports the root \.mcp\.json: ([^,]*), output", re.M
)


@dataclass(frozen=True)
class Row:
    path: str
    profiles: tuple[str, ...]
    fields: frozenset[str]


def _show(root: Path, path: str) -> str | None:
    """``path`` as the index holds it under ``root``, or None when it is not tracked."""
    done = subprocess.run(["git", "show", f":{path}"], cwd=root, capture_output=True, text=True, check=False)
    return done.stdout if done.returncode == 0 else None


def mcp_json_profiles(root: Path) -> tuple[tuple[str, ...], list[str]]:
    """The profiles that read the root ``.mcp.json``, from Story 158.5's recorded Devin answer, with what is wrong with
    that answer: no answer line, ``claude``, ``copilot`` and ``devin``; ``yes``, the same; ``no``, ``devin`` drops."""
    text = _show(root, DEVIN_SPEC) or ""
    answers = [a.strip() for a in _DEVIN_ANSWER_RE.findall(text)]
    if len(answers) > 1:
        return ("claude", "copilot", "devin"), [f"{DEVIN_SPEC} records {len(answers)} Devin answer lines, not one"]
    if answers and answers[0] not in ("yes", "no"):
        return ("claude", "copilot", "devin"), [f"{DEVIN_SPEC}'s Devin answer {answers[0]!r} is neither yes nor no"]
    if answers == ["no"]:
        return ("claude", "copilot"), []
    return ("claude", "copilot", "devin"), []


def rows(root: Path) -> tuple[list[Row], list[str]]:
    mcp_json, problems = mcp_json_profiles(root)
    return [
        Row(".cursor/mcp.json", ("cursor",), CURSOR_FIELDS),
        Row(".agents/mcp_config.json", ("antigravity",), ANTIGRAVITY_FIELDS),
        Row(".mcp.json", mcp_json, CLAUDE_FIELDS),
    ], problems


def _strings(value: Any) -> list[str]:
    if isinstance(value, str):
        return [value]
    if isinstance(value, dict):
        return [s for item in value.values() for s in _strings(item)]
    if isinstance(value, list):
        return [s for item in value for s in _strings(item)]
    return []


def record_findings(profile: str, profile_text: str | None) -> list[str]:
    """What keeps ``profile`` from being a recorded reader: a live-verified MCP denial of conda_forge_server."""
    if profile_text is None:
        return [f"the {profile} profile is not tracked, so it has no hook_live_verified record"]
    data = tomllib.loads(profile_text)
    evidence = str(data.get("hook_live_verified_evidence") or "")
    if not data.get("hook_live_verified"):
        return [f"the {profile} profile has no hook_live_verified"]
    if SERVER not in evidence or "outward-mcp-submission" not in evidence:
        return [f"the {profile} profile's hook_live_verified_evidence names no denied {SERVER} submission call"]
    return []


def config_findings(row: Row, text: str) -> list[str]:
    """What breaks D10 or D40 in a tracked config's text."""
    findings = [f"{row.path} names the submission tool {tool}" for tool in SUBMISSION_TOOLS if tool in text]
    try:
        servers = json.loads(text).get("mcpServers")
    except ValueError, AttributeError:
        return [*findings, f"{row.path} is not a JSON object"]
    if not isinstance(servers, dict) or not servers:
        return [*findings, f"{row.path} is an empty stand-in: no mcpServers table, or an empty one (D40)"]
    for name, server in servers.items():
        if not isinstance(server, dict):
            findings.append(f"{row.path}: {name} is not a server table")
            continue
        filters = sorted(set(server) & FILTER_FIELDS)
        if filters:
            findings.append(f"{row.path}: {name} is a filtered stand-in, a per-tool filter {filters} (D40)")
        unknown = sorted(set(server) - row.fields - FILTER_FIELDS)
        if unknown:
            findings.append(f"{row.path}: {name} uses fields its harness does not document: {unknown}")
        for value in _strings(server):
            if (
                value.startswith(("/", "~"))
                or "/home/" in value
                or "/Users/" in value
                or "$HOME" in value
                or "${HOME}" in value
            ):
                findings.append(f"{row.path}: {name}: {value!r} is not repo-relative")
    if row.path == ".mcp.json" and set(servers) != {SERVER}:
        findings.append(f".mcp.json lists {sorted(servers)}: it lists {SERVER} alone, never marshal")
    return findings


def _generator() -> Any:
    """``scripts/mcp_manifest.py`` of the checkout this test runs from, loaded by path (``scripts/`` is no package)."""
    path = _root() / GENERATOR
    spec = importlib.util.spec_from_file_location("mcp_manifest_generator", path)
    assert spec is not None and spec.loader is not None, path
    module = sys.modules.get("mcp_manifest_generator")
    if module is None:
        module = importlib.util.module_from_spec(spec)
        sys.modules["mcp_manifest_generator"] = module  # a dataclass resolves its own module through sys.modules
        spec.loader.exec_module(module)
    return module


def manifest_findings(root: Path) -> list[str]:
    """What breaks Story 168.1's parity (STEWRD-CAP-202): a tracked harness file that is not a fresh render of the
    manifest, or that names a server the manifest lacks for that harness. Nothing is judged without a manifest in the
    index."""
    text = _show(root, MANIFEST)
    if text is None:
        return []
    generator = _generator()
    try:
        manifest = generator.parse_manifest(text)
    except generator.ManifestError as exc:
        return [f"{MANIFEST}: {exc}"]
    findings: list[str] = []
    for target in generator.TARGETS:
        if not target.tracked:
            continue
        shown = _show(root, target.path)
        if shown is None:
            continue
        wanted = {name for name, server in manifest.servers.items() if target.harness in server.harnesses}
        try:
            named = set((json.loads(shown) or {}).get(target.servers_key) or {})
        except ValueError, AttributeError:
            continue  # config_findings names a file that is not a JSON object
        findings.extend(
            f"{target.path} names the server {name}, which the manifest lacks for {target.harness}"
            for name in sorted(named - wanted)
        )
        try:
            fresh = generator.render(manifest, target)
        except generator.ManifestError as exc:
            findings.append(f"{target.path}: the manifest cannot render it: {exc}")
            continue
        if shown != fresh:
            findings.append(
                f"{target.path} differs from a fresh render of {MANIFEST}: run scripts/mcp_manifest.py --write"
            )
    return findings


def check(root: Path) -> list[str]:
    """Every finding for the repository at ``root``, read from its index."""
    table, findings = rows(root)
    findings = [*findings, *manifest_findings(root)]
    for row in table:
        text = _show(root, row.path)
        if text is None:
            continue
        for profile in row.profiles:
            missing = record_findings(profile, _show(root, f"{PROFILES}/{profile}.toml"))
            findings.extend(f"{row.path} is tracked before every reader is recorded: {m}" for m in missing)
        findings.extend(config_findings(row, text))
    return findings


def _root() -> Path:
    return Path(__file__).resolve().parents[6]


# --- fixture indexes: one named test per rule (re-review M16) -------------------------------------------------------

_RECORD = 'hook_live_verified = 2026-12-02\nhook_live_verified_evidence = "denied conda_forge_server submit_pr (outward-mcp-submission)"\n'
_GOOD = json.dumps({"mcpServers": {SERVER: {"type": "stdio", "command": "pixi", "args": ["run", "-e", "cfe"]}}})


def _git(repo: Path, *args: str) -> None:
    subprocess.run(["git", *args], cwd=repo, check=True, capture_output=True, text=True)


def _index(tmp_path: Path, files: dict[str, str], *, recorded: tuple[str, ...] = ()) -> Path:
    """A scratch repository whose index holds ``files`` and a profile for each of ``recorded`` with a live record."""
    repo = tmp_path / "repo"
    repo.mkdir(parents=True)
    _git(repo, "init", "-q")
    for profile in recorded:
        files = {f"{PROFILES}/{profile}.toml": f'name = "{profile}"\n{_RECORD}', **files}
    for path, text in files.items():
        (repo / path).parent.mkdir(parents=True, exist_ok=True)
        (repo / path).write_text(text, encoding="utf-8")
        _git(repo, "add", "-f", path)
    return repo


def test_a_config_tracked_before_every_reader_is_recorded_reds(tmp_path: Path) -> None:
    repo = _index(tmp_path, {".mcp.json": _GOOD}, recorded=("claude", "copilot"))

    found = check(repo)

    assert any("tracked before every reader is recorded" in f and "devin" in f for f in found), found
    assert not any("claude" in f or "copilot" in f for f in found if "reader" in f), found


def test_an_empty_or_filtered_stand_in_reds(tmp_path: Path) -> None:
    for text in (
        '{"mcpServers": {}}',
        "{}",
        json.dumps({"mcpServers": {SERVER: {"command": "pixi", "allowedTools": []}}}),
    ):
        repo = _index(tmp_path / str(abs(hash(text))), {".cursor/mcp.json": text}, recorded=("cursor",))
        found = check(repo)
        assert any("stand-in" in f for f in found), (text, found)


def test_a_tracked_config_naming_a_submission_tool_reds(tmp_path: Path) -> None:
    text = json.dumps({"mcpServers": {SERVER: {"command": "pixi", "args": ["--allow", "submit_pr"]}}})
    repo = _index(tmp_path, {".cursor/mcp.json": text}, recorded=("cursor",))

    assert any("names the submission tool submit_pr" in f for f in check(repo))


def test_a_tracked_config_with_an_absolute_or_home_path_reds(tmp_path: Path) -> None:
    for value in ("/home/u/.pixi/bin/pixi", "~/x.py", "$HOME/x.py", "/Users/u/x.py"):
        text = json.dumps({"mcpServers": {SERVER: {"command": "pixi", "args": [value]}}})
        repo = _index(tmp_path / str(abs(hash(value))), {".cursor/mcp.json": text}, recorded=("cursor",))
        assert any("not repo-relative" in f for f in check(repo)), value


def test_a_tracked_config_with_a_field_its_harness_does_not_document_reds(tmp_path: Path) -> None:
    cursor = json.dumps({"mcpServers": {SERVER: {"command": "pixi", "cwd": "."}}})
    claude = json.dumps({"mcpServers": {SERVER: {"command": "pixi", "envFile": ".env"}}})
    found = check(_index(tmp_path / "c", {".cursor/mcp.json": cursor}, recorded=("cursor",)))
    assert any("does not document" in f and "cwd" in f for f in found), found
    found = check(_index(tmp_path / "m", {".mcp.json": claude}, recorded=("claude", "copilot", "devin")))
    assert any("does not document" in f and "envFile" in f for f in found), found


def test_a_tracked_mcp_json_listing_marshal_or_another_server_reds(tmp_path: Path) -> None:
    for extra in ("marshal", "linear"):
        text = json.dumps({"mcpServers": {SERVER: {"command": "pixi"}, extra: {"command": "pixi"}}})
        repo = _index(tmp_path / extra, {".mcp.json": text}, recorded=("claude", "copilot", "devin"))
        assert any("alone, never marshal" in f for f in check(repo)), extra


_MANIFEST_TEXT = f"""schema_version = 1

[servers.{SERVER}]
command = "pixi"
args = ["run", "--frozen", "-e", "cfe", "python", "{SERVER_SCRIPT}"]
harnesses = ["cursor", "antigravity", "claude-code", "vscode", "gemini"]
"""


def _fresh_render(harness: str) -> str:
    """The manifest's render for ``harness`` by the generator under test."""
    generator = _generator()
    target = next(t for t in generator.TARGETS if t.harness == harness)
    return str(generator.render(generator.parse_manifest(_MANIFEST_TEXT), target))


def test_a_tracked_config_that_is_a_fresh_render_of_the_manifest_holds(tmp_path: Path) -> None:
    """The positive control of the two cases below: the manifest's own render, tracked beside it, raises nothing."""
    repo = _index(
        tmp_path, {MANIFEST: _MANIFEST_TEXT, ".cursor/mcp.json": _fresh_render("cursor")}, recorded=("cursor",)
    )

    assert check(repo) == []


def test_a_tracked_config_differing_from_a_fresh_render_reds(tmp_path: Path) -> None:
    """Story 168.1: a hand edit of a rendered file (here a second argument value) is drift from the manifest."""
    edited = json.loads(_fresh_render("cursor"))
    edited["mcpServers"][SERVER]["args"].append("--extra")
    repo = _index(
        tmp_path,
        {MANIFEST: _MANIFEST_TEXT, ".cursor/mcp.json": json.dumps(edited, indent=2) + "\n"},
        recorded=("cursor",),
    )

    found = check(repo)

    assert any(".cursor/mcp.json differs from a fresh render" in f for f in found), found


def test_a_tracked_config_naming_a_server_the_manifest_lacks_reds(tmp_path: Path) -> None:
    """Story 168.1: a harness file that lists a server the manifest does not list for that harness is named for it."""
    extra = json.loads(_fresh_render("cursor"))
    extra["mcpServers"]["linear"] = {"type": "stdio", "command": "pixi", "args": ["run", "linear"]}
    repo = _index(
        tmp_path,
        {MANIFEST: _MANIFEST_TEXT, ".cursor/mcp.json": json.dumps(extra, indent=2) + "\n"},
        recorded=("cursor",),
    )

    found = check(repo)

    assert any("names the server linear, which the manifest lacks for cursor" in f for f in found), found


def test_a_manifest_that_does_not_parse_reds(tmp_path: Path) -> None:
    repo = _index(
        tmp_path, {MANIFEST: "schema_version = 7\n", ".cursor/mcp.json": _fresh_render("cursor")}, recorded=("cursor",)
    )

    assert any(f.startswith(f"{MANIFEST}:") for f in check(repo)), check(repo)


def test_the_config_is_read_from_the_index_not_the_working_tree(tmp_path: Path) -> None:
    repo = _index(tmp_path / "good", {".cursor/mcp.json": _GOOD}, recorded=("cursor",))
    # A loop home's skip-worktree merge of its own entry: the working tree moves, the index does not.
    (repo / ".cursor" / "mcp.json").write_text(json.dumps({"mcpServers": {"marshal": {"command": "/home/u/x"}}}))
    # And an untracked config in the working tree is not tracked.
    (repo / ".mcp.json").write_text('{"mcpServers": {}}', encoding="utf-8")
    assert check(repo) == []
    # The converse: what the index holds is judged, whatever the working tree shows.
    staged = json.dumps({"mcpServers": {SERVER: {"command": "/home/u/.pixi/bin/pixi"}}})
    repo = _index(tmp_path / "bad", {".cursor/mcp.json": staged}, recorded=("cursor",))
    (repo / ".cursor" / "mcp.json").write_text(_GOOD, encoding="utf-8")
    assert any("not repo-relative" in f for f in check(repo))


def test_the_mcp_json_row_follows_devins_recorded_answer(tmp_path: Path) -> None:
    line = "- 2026-12-09: Devin CLI 1.2.3 imports the root .mcp.json: {answer}, output tests/x.txt sha256 " + "0" * 64
    cases = {
        "none": ("no answer line here\n", ("claude", "copilot", "devin"), False),
        "yes": (line.format(answer="yes") + "\n", ("claude", "copilot", "devin"), False),
        "no": (line.format(answer="no") + "\n", ("claude", "copilot"), False),
        "two": (
            line.format(answer="no") + "\n" + line.format(answer="yes") + "\n",
            ("claude", "copilot", "devin"),
            True,
        ),
        "neither": (line.format(answer="maybe") + "\n", ("claude", "copilot", "devin"), True),
    }
    for case, (spec, profiles, reds) in cases.items():
        repo = _index(tmp_path / case, {DEVIN_SPEC: spec})
        got, problems = mcp_json_profiles(repo)
        assert got == profiles, case
        assert bool(problems) is reds, (case, problems)
        assert bool(check(repo)) is reds, case
    # A "no" drops devin: a .mcp.json recorded for claude and copilot alone then holds.
    repo = _index(
        tmp_path / "tracked-no", {DEVIN_SPEC: cases["no"][0], ".mcp.json": _GOOD}, recorded=("claude", "copilot")
    )
    assert check(repo) == []


def test_live_tree_every_mcp_config_holds() -> None:
    root = _root()

    assert check(root) == []
    assert _show(root, ".mcp.json") is None, ".mcp.json is tracked before Story 158.4 (D40)"
    assert _show(root, ".vscode/mcp.json") is None, ".vscode/mcp.json is tracked before Story 158.4 (D40)"
    assert "mcpServers" not in json.loads(_show(root, ".gemini/settings.json") or "{}"), "Gemini's entry is held (D40)"
    cursor = json.loads(_show(root, ".cursor/mcp.json") or "{}")["mcpServers"][SERVER]
    assert cursor["command"] == "pixi"
    assert cursor["args"] == ["run", "--frozen", "-e", "cfe", "python", SERVER_SCRIPT]
    assert (root / cursor["args"][-1]).is_file(), "the config launches a script the checkout does not have"
    # Story 158.2: Antigravity's config launches the server as Cursor's does; agy ran it so in the live session.
    agents = json.loads(_show(root, ".agents/mcp_config.json") or "{}")["mcpServers"][SERVER]
    assert agents == {"command": cursor["command"], "args": cursor["args"]}


def test_live_tree_the_manifest_is_tracked_and_the_gemini_server_is_named_by_no_config() -> None:
    """Story 168.1 (ruling (et)): the one manifest is tracked, its server's file moved to the neutral folder, and no
    tracked MCP file names ``gemini_server``, whose tools send a prompt to another vendor's model."""
    root = _root()

    manifest = _show(root, MANIFEST)
    assert manifest is not None, f"{MANIFEST} is not tracked"
    assert tomllib.loads(manifest)["servers"][SERVER]["args"][-1] == SERVER_SCRIPT
    for rel in (MANIFEST, ".cursor/mcp.json", ".agents/mcp_config.json"):
        assert "gemini_server" not in (_show(root, rel) or ""), rel


def test_the_devin_record_is_story_158_5s_plan_in_the_store() -> None:
    """Steward Story 165.11 (STEWRD-CAP-197): Devin's recorded answer is read from Story 158.5's plan in the steward
    initiative, a tracked file, never from the v6 story spec the conversion moved."""
    root = Path(__file__).resolve().parents[6]
    assert (root / DEVIN_SPEC).is_file()
    assert _show(root, DEVIN_SPEC) is not None
