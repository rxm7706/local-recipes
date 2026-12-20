"""Steward Story 168.1 (STEWRD-CAP-202; operator rulings 2026-12-19 (ek), (es) and (et)): one manifest renders every
harness's MCP configuration.

``scripts/mcp_manifest.py`` reads ``.agents/mcp/servers.toml``, which lists each MCP server once, and renders the file each
harness reads in the fields that harness documents. It writes a file only where steward Story 158.1's rule admits it
(rulings D10, D29 and D40: a configuration is tracked only when every harness that reads it has a live-verified MCP deny
hook), and reports each other target ``held`` with the Story whose live proof would admit it. Claude Code's ``.mcp.json``
is rendered per clone and never tracked (ruling (es)).

Each test runs the script as a subprocess against the live tree or a planted fixture tree: exit 0 clean, 1 drift, 2 could
not run. The exit-2 tests also read the script's own message, because a missing script makes Python itself exit 2.
"""

from __future__ import annotations

import ast
import hashlib
import json
import subprocess
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[2]
SCRIPT = REPO / "scripts" / "mcp_manifest.py"
MANIFEST = ".agents/mcp/servers.toml"
PROFILES = "src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles"
CURSOR = ".cursor/mcp.json"
ANTIGRAVITY = ".agents/mcp_config.json"
MCP_JSON = ".mcp.json"
VSCODE = ".vscode/mcp.json"
GEMINI = ".gemini/settings.json"
SERVER_PATH = ".agents/mcp/conda_forge_server.py"

_RECORD = (
    "hook_live_verified = 2026-12-02\n"
    'hook_live_verified_evidence = "denied conda_forge_server submit_pr (outward-mcp-submission)"\n'
)
_MANIFEST = f"""schema_version = 1

[servers.conda_forge_server]
command = "pixi"
args = ["run", "--frozen", "-e", "cfe", "python", "{SERVER_PATH}"]
harnesses = ["cursor", "antigravity", "claude-code", "vscode", "gemini"]
"""
_GEMINI_SETTINGS = '{"context": {"fileName": ["AGENTS.md", "GEMINI.md"]}}\n'


def _git(root: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True, check=True)


def _run(root: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPT), "--root", str(root), *args], capture_output=True, text=True, check=False
    )


def _tree(
    root: Path, *, manifest: str | None = _MANIFEST, recorded: tuple[str, ...] = ("cursor", "antigravity", "claude")
) -> Path:
    """A git work tree holding the manifest (none when ``manifest`` is None), a harness profile with a live record for
    each of ``recorded``, one profile with none for each other reader, and Gemini's settings."""
    root.mkdir(parents=True)
    _git(root, "init", "-q")
    files = {GEMINI: _GEMINI_SETTINGS}
    if manifest is not None:
        files[MANIFEST] = manifest
    for profile in ("cursor", "antigravity", "claude", "copilot", "devin", "gemini"):
        files[f"{PROFILES}/{profile}.toml"] = f'name = "{profile}"\n' + (_RECORD if profile in recorded else "")
    for rel, text in files.items():
        (root / rel).parent.mkdir(parents=True, exist_ok=True)
        (root / rel).write_text(text, encoding="utf-8")
        _git(root, "add", "-f", rel)
    return root


def _rendered_tree(root: Path, **kwargs: object) -> Path:
    """A tree whose two admitted files are rendered and tracked: the clean state."""
    tree = _tree(root, **kwargs)  # type: ignore[arg-type]
    done = _run(tree, "--write")
    assert done.returncode == 0, done.stdout + done.stderr
    _git(tree, "add", "-f", CURSOR, ANTIGRAVITY)
    return tree


# ---------------------------------------------------------------- the live tree


def test_the_live_tree_is_clean() -> None:
    done = _run(REPO)
    assert done.returncode == 0, f"mcp_manifest.py check exit {done.returncode}:\n{done.stdout}{done.stderr}"


def test_the_live_tree_renders_the_two_tracked_files_naming_the_server_at_its_new_path() -> None:
    """AC2: the check (exit 0) compares each tracked file with a fresh render byte for byte; each names the new path."""
    for rel in (CURSOR, ANTIGRAVITY):
        servers = json.loads((REPO / rel).read_text(encoding="utf-8"))["mcpServers"]
        assert servers["conda_forge_server"]["args"][-1] == SERVER_PATH, rel
    assert (REPO / SERVER_PATH).is_file(), "the config launches a script the checkout does not have"
    assert _run(REPO).returncode == 0


def test_the_live_tree_holds_back_every_file_the_rule_does_not_admit() -> None:
    """AC3: ``.mcp.json``, ``.vscode/mcp.json`` and the Gemini entry are held, each with the Story that would admit it."""
    done = _run(REPO)
    held = {line.split(": ", 1)[1].split(" held", 1)[0]: line for line in done.stdout.splitlines() if " held" in line}
    assert set(held) == {MCP_JSON, VSCODE, f"{GEMINI} (mcpServers)"}, done.stdout
    assert "Story 158.4" in held[MCP_JSON] and "Story 158.5" in held[MCP_JSON], held[MCP_JSON]
    assert "Story 158.4" in held[VSCODE], held[VSCODE]
    assert "no Story yet" in held[f"{GEMINI} (mcpServers)"], held
    tracked = subprocess.run(
        ["git", "-C", str(REPO), "ls-files", MCP_JSON, VSCODE], capture_output=True, text=True, check=True
    )
    assert tracked.stdout == ""
    assert "mcpServers" not in json.loads((REPO / GEMINI).read_text(encoding="utf-8"))


def test_no_generated_file_names_the_gemini_server_or_a_home_path() -> None:
    """Ruling (et): the Gemini server retires and no generated configuration names it; D40: nothing is absolute."""
    for rel in (CURSOR, ANTIGRAVITY):
        text = (REPO / rel).read_text(encoding="utf-8")
        assert "gemini_server" not in text, rel
        assert "/home/" not in text and "~" not in text, rel


# ---------------------------------------------------------------- exit codes on planted trees


def test_a_rendered_file_changed_by_hand_exits_1_naming_the_file(tmp_path: Path) -> None:
    root = _rendered_tree(tmp_path / "t")
    assert _run(root).returncode == 0
    (root / CURSOR).write_text('{"mcpServers": {}}\n', encoding="utf-8")

    done = _run(root)

    assert done.returncode == 1, done.stdout + done.stderr
    assert f"{CURSOR}: differs from the render" in done.stdout, done.stdout
    assert f"{ANTIGRAVITY}: differs" not in done.stdout, done.stdout


def test_a_missing_rendered_file_exits_1_and_write_renders_it(tmp_path: Path) -> None:
    root = _rendered_tree(tmp_path / "t")
    (root / ANTIGRAVITY).unlink()

    done = _run(root)

    assert done.returncode == 1 and f"{ANTIGRAVITY}: missing" in done.stdout, done.stdout
    assert _run(root, "--write").returncode == 0
    assert _run(root).returncode == 0


def test_a_missing_manifest_exits_2(tmp_path: Path) -> None:
    root = _tree(tmp_path / "t", manifest=None)

    for args in ((), ("--write",)):
        done = _run(root, *args)
        assert done.returncode == 2, done.stdout + done.stderr
        assert "could not run" in done.stderr and "servers.toml" in done.stderr, done.stderr
    assert not (root / CURSOR).exists()


@pytest.mark.parametrize(
    ("manifest", "expected"),
    [
        ("this is not toml = = =\n", "not valid TOML"),
        ("schema_version = 1\n", "lists no server"),
        ("schema_version = 2\n[servers.a]\ncommand = 'x'\nargs = []\nharnesses = ['cursor']\n", "schema_version"),
        (
            "schema_version = 1\n[servers.a]\ncommand = 'x'\nargs = []\nharnesses = ['no-such-harness']\n",
            "no-such-harness",
        ),
        (
            "schema_version = 1\n[servers.a]\ncommand = 'x'\nargs = []\nharnesses = ['cursor']\ntools = ['x']\n",
            "tools",
        ),
        (
            "schema_version = 1\n[servers.a]\ncommand = '/home/u/.pixi/bin/pixi'\nargs = []\nharnesses = ['cursor']\n",
            "not repo-relative",
        ),
        (
            "schema_version = 1\n[servers.a]\ncommand = 'pixi'\nargs = ['python', '~/x.py']\nharnesses = ['cursor']\n",
            "not repo-relative",
        ),
        (
            "schema_version = 1\n[servers.gemini_server]\ncommand = 'python'\nargs = []\nharnesses = ['cursor']\n",
            "gemini_server",
        ),
        ("schema_version = 1\n[servers.a]\ncommand = 'x'\nargs = []\nharnesses = []\n", "harnesses"),
    ],
    ids=[
        "not-toml",
        "no-server",
        "schema",
        "unknown-harness",
        "per-tool-filter",
        "absolute-command",
        "home-arg",
        "gemini-server",
        "no-harness",
    ],
)
def test_a_manifest_that_cannot_render_a_legal_file_exits_2(tmp_path: Path, manifest: str, expected: str) -> None:
    root = _tree(tmp_path / "t", manifest=manifest)

    done = _run(root)

    assert done.returncode == 2, done.stdout + done.stderr
    assert "could not run" in done.stderr and expected in done.stderr, done.stderr


def test_a_server_no_admitted_harness_reads_exits_2_never_an_empty_stand_in(tmp_path: Path) -> None:
    """D40: no tracked file is an empty server list. A manifest whose servers reach no admitted harness cannot render one."""
    only_held = "schema_version = 1\n[servers.a]\ncommand = 'pixi'\nargs = ['run']\nharnesses = ['vscode']\n"
    root = _tree(tmp_path / "t", manifest=only_held)

    done = _run(root, "--write")

    assert done.returncode == 2, done.stdout + done.stderr
    assert "empty stand-in" in done.stderr, done.stderr
    assert not (root / CURSOR).exists() and not (root / ANTIGRAVITY).exists()


# ---------------------------------------------------------------- what the 158.1 rule admits


def test_a_harness_without_a_live_record_is_held_not_written(tmp_path: Path) -> None:
    root = _tree(tmp_path / "t", recorded=("antigravity",))

    done = _run(root, "--write")

    assert done.returncode == 0, done.stdout + done.stderr
    assert not (root / CURSOR).exists(), "Cursor has no recorded MCP deny hook, so its file must not be written"
    assert (root / ANTIGRAVITY).is_file()
    assert f"{CURSOR} held" in done.stdout and "Story" in done.stdout.split(f"{CURSOR} held", 1)[1].splitlines()[0]


def test_a_tracked_file_whose_readers_are_not_recorded_exits_1(tmp_path: Path) -> None:
    root = _rendered_tree(tmp_path / "t")
    profile = root / PROFILES / "cursor.toml"
    profile.write_text('name = "cursor"\n', encoding="utf-8")
    _git(root, "add", "-f", str(profile.relative_to(root)))

    done = _run(root)

    assert done.returncode == 1, done.stdout + done.stderr
    assert f"{CURSOR}: tracked before every reader is recorded" in done.stdout, done.stdout


def test_a_tracked_mcp_json_or_vscode_file_exits_1(tmp_path: Path) -> None:
    root = _rendered_tree(tmp_path / "t")
    for rel in (MCP_JSON, VSCODE):
        (root / rel).parent.mkdir(parents=True, exist_ok=True)
        (root / rel).write_text('{"mcpServers": {}}\n', encoding="utf-8")
        _git(root, "add", "-f", rel)

    done = _run(root)

    assert done.returncode == 1, done.stdout + done.stderr
    assert f"{MCP_JSON}: tracked while held" in done.stdout and f"{VSCODE}: tracked while held" in done.stdout, (
        done.stdout
    )


def test_a_gemini_settings_file_holding_mcp_servers_exits_1(tmp_path: Path) -> None:
    root = _rendered_tree(tmp_path / "t")
    (root / GEMINI).write_text('{"mcpServers": {"x": {"command": "y"}}}\n', encoding="utf-8")

    done = _run(root)

    assert done.returncode == 1, done.stdout + done.stderr
    assert f"{GEMINI}: holds an mcpServers entry while held" in done.stdout, done.stdout


# ---------------------------------------------------------------- the rendering


def test_each_harness_gets_the_fields_it_documents(tmp_path: Path) -> None:
    root = _tree(tmp_path / "t")
    done = _run(root, "--write", "--write-local")
    assert done.returncode == 0, done.stdout + done.stderr
    entry = {"command": "pixi", "args": ["run", "--frozen", "-e", "cfe", "python", SERVER_PATH]}

    assert json.loads((root / CURSOR).read_text(encoding="utf-8")) == {
        "mcpServers": {"conda_forge_server": {"type": "stdio", **entry}}
    }
    assert json.loads((root / ANTIGRAVITY).read_text(encoding="utf-8")) == {"mcpServers": {"conda_forge_server": entry}}
    assert json.loads((root / MCP_JSON).read_text(encoding="utf-8")) == {
        "mcpServers": {"conda_forge_server": {"type": "stdio", **entry}}
    }
    for rel in (CURSOR, ANTIGRAVITY, MCP_JSON):
        assert (root / rel).read_text(encoding="utf-8").endswith("}\n"), rel
    assert not (root / VSCODE).exists(), "a held file is never written"


def test_a_server_lists_only_the_harnesses_it_names(tmp_path: Path) -> None:
    two = (
        _MANIFEST
        + '\n[servers.other]\ncommand = "pixi"\nargs = ["run", "x"]\nenv = {KEY = "value"}\nharnesses = ["cursor"]\n'
    )
    root = _tree(tmp_path / "t", manifest=two)

    assert _run(root, "--write").returncode == 0

    cursor = json.loads((root / CURSOR).read_text(encoding="utf-8"))["mcpServers"]
    assert set(cursor) == {"conda_forge_server", "other"}
    assert cursor["other"]["env"] == {"KEY": "value"}
    assert set(json.loads((root / ANTIGRAVITY).read_text(encoding="utf-8"))["mcpServers"]) == {"conda_forge_server"}


def test_write_is_idempotent_and_reports_what_it_changed(tmp_path: Path) -> None:
    root = _tree(tmp_path / "t")

    first = _run(root, "--write")
    second = _run(root, "--write")

    assert first.returncode == 0, first.stdout + first.stderr
    assert [line for line in first.stdout.splitlines() if line.startswith("wrote: ")] == [
        f"wrote: {CURSOR}",
        f"wrote: {ANTIGRAVITY}",
    ]
    assert f"next: git add -f {CURSOR} {ANTIGRAVITY}" in first.stdout, first.stdout
    assert not [line for line in second.stdout.splitlines() if line.startswith("wrote: ")], second.stdout
    untracked = _run(root)
    assert untracked.returncode == 1 and f"{CURSOR}: not tracked as a file" in untracked.stdout, untracked.stdout


def test_a_link_where_a_rendered_file_belongs_exits_2(tmp_path: Path) -> None:
    root = _tree(tmp_path / "t")
    (root / ".cursor").mkdir()
    (root / ".cursor" / "mcp.json").symlink_to("../elsewhere.json")

    for args in ((), ("--write",)):
        done = _run(root, *args)
        assert done.returncode == 2, done.stdout + done.stderr
        assert "a link or directory sits where" in done.stderr, done.stderr


# ---------------------------------------------------------------- Claude Code's file (ruling (es))


def test_write_local_renders_the_untracked_mcp_json_once(tmp_path: Path) -> None:
    root = _rendered_tree(tmp_path / "t")

    first = _run(root, "--write-local")
    assert first.returncode == 0, first.stdout + first.stderr
    assert f"wrote: {MCP_JSON}" in first.stdout
    assert (root / MCP_JSON).is_file()
    assert _git(root, "ls-files", MCP_JSON).stdout == "", "the rendered .mcp.json must stay untracked"

    again = _run(root, "--write-local")
    assert again.returncode == 0 and "wrote:" not in again.stdout, again.stdout


def test_write_local_keeps_a_file_it_did_not_render_unless_forced(tmp_path: Path) -> None:
    root = _rendered_tree(tmp_path / "t")
    own = '{"mcpServers": {"marshal": {"command": "marshal"}}}\n'
    (root / MCP_JSON).write_text(own, encoding="utf-8")

    kept = _run(root, "--write-local")

    assert kept.returncode == 0, kept.stdout + kept.stderr
    assert f"kept: {MCP_JSON}" in kept.stdout, kept.stdout
    assert (root / MCP_JSON).read_text(encoding="utf-8") == own
    forced = _run(root, "--write-local", "--force")
    assert forced.returncode == 0 and f"wrote: {MCP_JSON}" in forced.stdout, forced.stdout
    assert "conda_forge_server" in (root / MCP_JSON).read_text(encoding="utf-8")


def test_force_needs_write_local(tmp_path: Path) -> None:
    root = _rendered_tree(tmp_path / "t")

    done = _run(root, "--force")

    assert done.returncode == 2 and "--force" in done.stderr, done.stderr


# ---------------------------------------------------------------- the script itself


def test_the_script_imports_nothing_from_pyforge() -> None:
    """The generator is a repository script: stdlib only, so ``pyforge-ci`` runs it and no station depends on it."""
    tree = ast.parse(SCRIPT.read_text(encoding="utf-8"))
    imported = {
        alias.name.split(".")[0] for node in ast.walk(tree) if isinstance(node, ast.Import) for alias in node.names
    } | {node.module.split(".")[0] for node in ast.walk(tree) if isinstance(node, ast.ImportFrom) and node.module}
    assert "pyforge" not in imported, imported
    assert imported <= set(sys.stdlib_module_names) | {"__future__"}, sorted(imported - set(sys.stdlib_module_names))


# --- review of Story 168.1, L5: a file the generator cannot read is a finding, never a traceback -----------------------


@pytest.mark.parametrize("args", [(), ("--write",), ("--write-local",)], ids=["check", "write", "write-local"])
def test_a_rendered_file_that_is_not_text_exits_2_naming_it_and_prints_no_traceback(
    tmp_path: Path, args: tuple[str, ...]
) -> None:
    """Python's own exit for an uncaught exception is 1, which the contract reads as drift."""
    root = _rendered_tree(tmp_path / "t")
    (root / CURSOR).write_bytes(b"\xff\xfe\x00 not utf-8")

    done = _run(root, *args)

    assert done.returncode == 2, done.stdout + done.stderr
    assert "Traceback" not in done.stderr, done.stderr
    assert "could not run" in done.stderr and CURSOR in done.stderr, done.stderr


def test_a_local_file_that_is_not_text_is_kept_not_a_crash(tmp_path: Path) -> None:
    root = _rendered_tree(tmp_path / "t")
    (root / MCP_JSON).write_bytes(b"\xff\xfe\x00 not utf-8")

    done = _run(root, "--write-local")

    assert done.returncode == 0, done.stdout + done.stderr
    assert f"kept: {MCP_JSON}" in done.stdout and "Traceback" not in done.stderr


# --- review of Story 168.1, L6: a hand-made link where .mcp.json belongs is kept like any file the script did not render --


@pytest.mark.parametrize("dangling", [False, True], ids=["to-a-file", "dangling"])
def test_a_hand_made_mcp_json_link_is_kept_unless_forced(tmp_path: Path, dangling: bool) -> None:
    root = _rendered_tree(tmp_path / "t")
    elsewhere = root / "shared-mcp.json"
    own = '{"mcpServers": {"marshal": {"command": "marshal"}}}\n'
    if not dangling:
        elsewhere.write_text(own, encoding="utf-8")
    (root / MCP_JSON).symlink_to("shared-mcp.json")

    kept = _run(root, "--write-local")

    assert kept.returncode == 0, kept.stdout + kept.stderr
    assert f"kept: {MCP_JSON}" in kept.stdout, kept.stdout
    assert (root / MCP_JSON).is_symlink()
    assert not dangling or not elsewhere.exists()
    if not dangling:
        assert elsewhere.read_text(encoding="utf-8") == own

    forced = _run(root, "--write-local", "--force")

    assert forced.returncode == 0 and f"wrote: {MCP_JSON}" in forced.stdout, forced.stdout + forced.stderr
    assert not (root / MCP_JSON).is_symlink() and "conda_forge_server" in (root / MCP_JSON).read_text(encoding="utf-8")
    assert not dangling or not elsewhere.exists(), "forcing replaces the link, never what it pointed at"
    if not dangling:
        assert elsewhere.read_text(encoding="utf-8") == own


def test_a_directory_where_mcp_json_belongs_still_cannot_run(tmp_path: Path) -> None:
    root = _rendered_tree(tmp_path / "t")
    (root / MCP_JSON).mkdir()

    done = _run(root, "--write-local")

    assert done.returncode == 2 and "a link or directory sits where" in done.stderr, done.stdout + done.stderr


# --- review of Story 168.1, L7: the outside-model refusal reads the name as the hook reads one --------------------------


@pytest.mark.parametrize(
    "where",
    ["name", "command", "arg", "env"],
)
@pytest.mark.parametrize(
    "spelling",
    [
        "gemini_server",
        "gemini-server",
        "Gemini_Server",
        "GEMINI-SERVER",
        "geminiserver",
        "gemini server",
        "gemini__server",
    ],
)
def test_the_gemini_refusal_ignores_case_and_separators(tmp_path: Path, where: str, spelling: str) -> None:
    name = spelling if where == "name" else "a"
    command = spelling if where == "command" else "pixi"
    args = f"['run', '.agents/mcp/{spelling}.py']" if where == "arg" else "['run']"
    env = f"{{KEY = '{spelling}'}}" if where == "env" else "{}"
    manifest = (
        "schema_version = 1\n"
        f'[servers."{name}"]\ncommand = "{command}"\nargs = {args}\nenv = {env}\nharnesses = ["cursor"]\n'
    )
    root = _tree(tmp_path / "t", manifest=manifest)

    done = _run(root)

    assert done.returncode == 2, done.stdout + done.stderr
    assert "could not run" in done.stderr and "rulings (er) and (et)" in done.stderr, done.stderr


def test_a_name_that_only_contains_gemini_is_not_refused(tmp_path: Path) -> None:
    ok = _MANIFEST.replace("conda_forge_server", "gemini_cli_notes")
    root = _tree(tmp_path / "t", manifest=ok)

    done = _run(root)

    assert "rulings (er) and (et)" not in done.stderr, done.stderr


# --- re-review of Story 168.1, L2: a render the generator wrote is refreshed when the manifest moves; a hand-written file is not --

SIGNATURE = ".mcp.json.sha256"
MOVED = ".agents/mcp/moved_server.py"


def _digest(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _move_the_server(root: Path) -> None:
    """The manifest changes: its one server now launches another script. Every file rendered from the old one is stale."""
    (root / MANIFEST).write_text(_MANIFEST.replace(SERVER_PATH, MOVED), encoding="utf-8")


def _no_crash(done: subprocess.CompletedProcess[str]) -> None:
    last = (done.stderr.strip().splitlines() or [""])[-1]
    assert "Traceback" not in done.stderr, f"crash: {last}"


def test_a_stale_render_is_refreshed_after_the_manifest_changes(tmp_path: Path) -> None:
    root = _rendered_tree(tmp_path / "t")
    assert _run(root, "--write-local").returncode == 0
    old = (root / MCP_JSON).read_text(encoding="utf-8")
    _move_the_server(root)

    done = _run(root, "--write", "--write-local")

    _no_crash(done)
    assert done.returncode == 0, done.stdout + done.stderr
    assert f"wrote: {MCP_JSON}" in done.stdout and f"kept: {MCP_JSON}" not in done.stdout, done.stdout
    fresh = (root / MCP_JSON).read_text(encoding="utf-8")
    assert fresh != old and MOVED in fresh and SERVER_PATH not in fresh
    assert (root / SIGNATURE).read_text(encoding="utf-8").strip() == _digest(fresh)
    assert _run(root, "--write-local").returncode == 0, "a second run is a no-op"
    assert (root / MCP_JSON).read_text(encoding="utf-8") == fresh


def test_a_hand_edited_render_is_kept_after_the_manifest_changes(tmp_path: Path) -> None:
    root = _rendered_tree(tmp_path / "t")
    assert _run(root, "--write-local").returncode == 0
    edited = json.loads((root / MCP_JSON).read_text(encoding="utf-8"))
    edited["mcpServers"]["conda_forge_server"]["env"] = {"KEY": "mine"}
    (root / MCP_JSON).write_text(json.dumps(edited, indent=2) + "\n", encoding="utf-8")
    _move_the_server(root)

    done = _run(root, "--write", "--write-local")

    _no_crash(done)
    assert done.returncode == 0, done.stdout + done.stderr
    assert f"kept: {MCP_JSON}" in done.stdout, done.stdout
    assert json.loads((root / MCP_JSON).read_text(encoding="utf-8")) == edited


def test_a_file_with_no_signature_is_a_hand_written_one_and_is_kept(tmp_path: Path) -> None:
    """A file this script has no record of rendering, however much it looks like a render, is not refreshed."""
    root = _rendered_tree(tmp_path / "t")
    assert _run(root, "--write-local").returncode == 0
    (root / SIGNATURE).unlink(missing_ok=True)
    _move_the_server(root)

    done = _run(root, "--write", "--write-local")

    _no_crash(done)
    assert f"kept: {MCP_JSON}" in done.stdout and SERVER_PATH in (root / MCP_JSON).read_text(encoding="utf-8")


def test_a_current_file_records_its_signature_without_a_write(tmp_path: Path) -> None:
    root = _rendered_tree(tmp_path / "t")
    assert _run(root, "--write-local").returncode == 0
    render = (root / MCP_JSON).read_text(encoding="utf-8")
    (root / SIGNATURE).unlink(missing_ok=True)

    done = _run(root, "--write-local")

    _no_crash(done)
    assert done.returncode == 0 and "wrote:" not in done.stdout, done.stdout
    assert (root / SIGNATURE).read_text(encoding="utf-8").strip() == _digest(render)
    _move_the_server(root)
    assert f"wrote: {MCP_JSON}" in _run(root, "--write", "--write-local").stdout, (
        "the recorded signature makes it refreshable"
    )


def test_force_replaces_a_file_and_records_the_new_signature(tmp_path: Path) -> None:
    root = _rendered_tree(tmp_path / "t")
    (root / MCP_JSON).write_text('{"mcpServers": {"marshal": {"command": "marshal"}}}\n', encoding="utf-8")

    done = _run(root, "--write-local", "--force")

    _no_crash(done)
    assert f"wrote: {MCP_JSON}" in done.stdout
    assert (root / SIGNATURE).read_text(encoding="utf-8").strip() == _digest(
        (root / MCP_JSON).read_text(encoding="utf-8")
    )
    assert _git(root, "ls-files", SIGNATURE).stdout == ""


def test_the_signature_file_is_ignored_like_the_file_it_belongs_to() -> None:
    for rel in (MCP_JSON, SIGNATURE):
        done = subprocess.run(["git", "-C", str(REPO), "check-ignore", "-q", rel], check=False)
        assert done.returncode == 0, f"{rel} would show as untracked in every clone that rendered one"


def test_force_over_a_hand_made_link_records_the_signature_of_the_file_it_writes(tmp_path: Path) -> None:
    """Forcing replaces the link with a render, and that render is then the script's own: recorded, so refreshable."""
    root = _rendered_tree(tmp_path / "t")
    (root / "shared-mcp.json").write_text('{"mcpServers": {}}\n', encoding="utf-8")
    (root / MCP_JSON).symlink_to("shared-mcp.json")

    done = _run(root, "--write-local", "--force")

    _no_crash(done)
    assert f"wrote: {MCP_JSON}" in done.stdout, done.stdout
    assert not (root / MCP_JSON).is_symlink()
    assert (root / SIGNATURE).read_text(encoding="utf-8").strip() == _digest(
        (root / MCP_JSON).read_text(encoding="utf-8")
    )
    _move_the_server(root)
    assert f"wrote: {MCP_JSON}" in _run(root, "--write", "--write-local").stdout, "the forced render is refreshable"


def test_the_write_local_help_says_what_it_refreshes_and_what_it_keeps(tmp_path: Path) -> None:
    done = _run(tmp_path, "--help")

    _no_crash(done)
    assert done.returncode == 0, done.stdout + done.stderr
    flat = " ".join(done.stdout.split())
    assert "refreshes a render this script wrote and nobody edited" in flat, flat
    assert "keeps any other file" in flat, flat


# --- re-review of Story 168.1, N5: a run that cannot run writes nothing and prints nothing as written ----------------------


@pytest.mark.parametrize("flag", ["--write", "--write-local"])
def test_a_run_that_exits_2_for_an_unreadable_tracked_file_writes_and_reports_nothing(
    tmp_path: Path, flag: str
) -> None:
    root = _rendered_tree(tmp_path / "t")
    (root / CURSOR).write_bytes(b"\xff\xfe\x00 not utf-8")
    (root / ANTIGRAVITY).unlink()
    before = (root / CURSOR).read_bytes()

    done = _run(root, flag)

    _no_crash(done)
    assert done.returncode == 2, done.stdout + done.stderr
    assert "wrote:" not in done.stdout and "kept:" not in done.stdout and "changed" not in done.stdout, done.stdout
    assert not (root / MCP_JSON).exists() and not (root / SIGNATURE).exists()
    assert not (root / ANTIGRAVITY).exists(), "nothing was rendered, so the missing file is still missing"
    assert (root / CURSOR).read_bytes() == before
