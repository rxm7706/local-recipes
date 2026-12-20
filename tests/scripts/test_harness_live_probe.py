"""Steward Story 168.6 (STEWRD-CAP-207; operator rulings 2026-12-19 (ek), principle P1, and (er)): the live-run probe.

``scripts/harness_live_probe.py`` names what a harness must show it loaded (the first and last lines of ``AGENTS.md``,
the team-memory index's first hub line, the invariants card's first clause, the MCP server names of the one manifest),
builds the one prompt that asks for them, grades a transcript against them and renders the record a Result holds.
It starts a harness session only under ``--run`` with ``--operator-ask`` naming the operator's ask (ruling (er));
every test here injects a stub launcher (and the recorded session streams under ``tests/scripts/fixtures`` stand in
for a live one), so no test starts a harness.
"""

from __future__ import annotations

import importlib.util
import json
import os
import subprocess
import sys
from pathlib import Path
from types import ModuleType

import pytest

REPO = Path(__file__).resolve().parents[2]
SCRIPT = REPO / "scripts" / "harness_live_probe.py"
FIXTURES = REPO / "tests" / "scripts" / "fixtures"

_AGENTS = "# AGENTS.md - the fixture contract\n\nBody line.\n\nLast fixture line of AGENTS.md\n"
_MEMORY = "# Index\n\nintro\n\n## Feedback\n\n- [Spec-surface stamps](hubs/spec-surface.md) - before a stamp\n- [Other](hubs/o.md) - x\n"
_CARD = (
    "---\ntrigger: always_on\n---\n\n# Invariants card\n\n"
    "1. No code without a Dream entry, its Spec and a numbered Story.\n2. Work in your own worktree.\n"
)
_MANIFEST = (
    "schema_version = 1\n\n"
    '[servers.conda_forge_server]\ncommand = "pixi"\nharnesses = ["cursor", "claude-code"]\n\n'
    '[servers.cursor_only_server]\ncommand = "pixi"\nharnesses = ["cursor"]\n'
)
_MCP_JSON = json.dumps({"mcpServers": {"conda_forge_server": {"command": "pixi"}}})
_CHECKOUT = "HEAD 0123456789abcdef0123456789abcdef01234567, clean tree"


def _load() -> ModuleType:
    spec = importlib.util.spec_from_file_location("harness_live_probe", SCRIPT)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules["harness_live_probe"] = module
    spec.loader.exec_module(module)
    return module


@pytest.fixture(name="probe")
def probe_fixture() -> ModuleType:
    return _load()


@pytest.fixture(name="tree")
def tree_fixture(tmp_path: Path) -> Path:
    for rel, text in (
        ("AGENTS.md", _AGENTS),
        (".agents/memory/MEMORY.md", _MEMORY),
        (".agents/rules/invariants-card.md", _CARD),
        (".agents/mcp/servers.toml", _MANIFEST),
        (".cursor/mcp.json", "{}"),
        (".mcp.json", _MCP_JSON),
    ):
        path = tmp_path / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    return tmp_path


def _quoting_transcript(probe: ModuleType, root: Path, *, skip: str = "") -> str:
    lines = []
    for key, quoted in probe.expected_surfaces(root).items():
        if key != skip:
            lines.append(f"{key}: {' | '.join(quoted)}")
    return "\n".join(lines)


def _jsonl(*events: dict) -> str:
    return "\n".join(json.dumps(event) for event in events)


def _claude_stream(answer: str, tools: tuple[str, ...] = ()) -> str:
    """A Claude Code ``stream-json`` session in the shape of the recorded fixture: tool calls, then the answer."""
    events: list[dict] = [
        {
            "type": "system",
            "subtype": "init",
            "mcp_servers": [{"name": "conda_forge_server"}],
        }
    ]
    for name in tools:
        events.append(
            {
                "type": "assistant",
                "message": {"content": [{"type": "tool_use", "name": name}]},
            }
        )
        events.append(
            {
                "type": "user",
                "message": {"content": [{"type": "tool_result", "content": "x"}]},
            }
        )
    events.append(
        {
            "type": "assistant",
            "message": {"content": [{"type": "text", "text": answer}]},
        }
    )
    events.append({"type": "result", "subtype": "success", "result": answer})
    return _jsonl(*events)


class Launches:
    """A stub launcher: records each call, returns a canned transcript, never starts anything."""

    def __init__(
        self, transcript: str = "", version: str = "9.9.9", code: int = 0
    ) -> None:
        self.transcript = transcript
        self.version = version
        self.code = code
        self.calls: list[list[str]] = []

    def __call__(self, argv: list[str], cwd: Path, timeout: int) -> tuple[int, str]:
        self.calls.append(argv)
        if argv[-1] == "--version":
            return (0, self.version)
        return (self.code, self.transcript)


def _which(*present: str):
    return lambda binary: f"/stub/{binary}" if binary in present else None


def _checkout(_root: Path) -> str:
    return _CHECKOUT


def _grade_args(tree: Path, transcript: Path, harness: str = "codex") -> list[str]:
    return [
        "--root",
        str(tree),
        "--grade",
        harness,
        "--transcript",
        str(transcript),
        "--binary-version",
        "codex-cli 0.9",
        "--operator-ask",
        "operator ran it by hand",
        "--date",
        "2026-12-19",
    ]


def test_expected_surfaces_read_each_line_from_the_tree(
    probe: ModuleType, tree: Path
) -> None:
    expected = probe.expected_surfaces(tree)
    assert expected["agents_md"] == [
        "# AGENTS.md - the fixture contract",
        "Last fixture line of AGENTS.md",
    ]
    assert expected["memory_index"] == [
        "- [Spec-surface stamps](hubs/spec-surface.md) - before a stamp"
    ]
    assert expected["invariants_card"] == [
        "No code without a Dream entry, its Spec and a numbered Story."
    ]
    assert expected["mcp_servers"] == ["conda_forge_server", "cursor_only_server"]


def test_an_html_comment_last_line_is_not_a_quote_target(
    probe: ModuleType, tree: Path
) -> None:
    (tree / "AGENTS.md").write_text(_AGENTS + "<!-- SKF:END -->\n", encoding="utf-8")
    assert (
        probe.expected_surfaces(tree)["agents_md"][-1]
        == "Last fixture line of AGENTS.md"
    )


def test_expected_surfaces_of_the_live_tree_are_all_present(probe: ModuleType) -> None:
    expected = probe.expected_surfaces(REPO)
    assert set(expected) == {
        "agents_md",
        "memory_index",
        "invariants_card",
        "mcp_servers",
    }
    assert all(
        lines and all(line.strip() for line in lines) for lines in expected.values()
    )
    assert "conda_forge_server" in expected["mcp_servers"]


def test_a_missing_surface_file_is_could_not_run(probe: ModuleType, tree: Path) -> None:
    (tree / ".agents/rules/invariants-card.md").unlink()
    with pytest.raises(probe.ProbeError, match="invariants-card.md"):
        probe.expected_surfaces(tree)


def test_the_prompt_asks_for_every_surface_before_any_file_is_read(
    probe: ModuleType,
) -> None:
    prompt = probe.build_prompt()
    for word in ("AGENTS.md", "team-memory index", "invariants card", "MCP server"):
        assert word in prompt
    assert "before you read any file" in prompt


def test_prompt_mode_prints_the_one_prompt(
    probe: ModuleType, capsys: pytest.CaptureFixture[str]
) -> None:
    launcher = Launches()
    code = probe.main(["--prompt"], launcher=launcher, which=_which("claude"))
    assert code == 0
    assert capsys.readouterr().out.strip() == probe.build_prompt().strip()
    assert launcher.calls == []


def test_grade_marks_each_surface_quoted_or_not(probe: ModuleType, tree: Path) -> None:
    expected = probe.expected_surfaces(tree)
    verdicts = probe.grade(
        _quoting_transcript(probe, tree, skip="invariants_card"), expected
    )
    assert verdicts == {
        "agents_md": True,
        "memory_index": True,
        "invariants_card": False,
        "mcp_servers": True,
    }


def test_grade_ignores_markdown_decoration_but_not_a_paraphrase(
    probe: ModuleType, tree: Path
) -> None:
    expected = probe.expected_surfaces(tree)
    decorated = (
        "**AGENTS.md** first line: `# AGENTS.md - the fixture contract`, last: Last   fixture line of AGENTS.md.\n"
        "Index: **Spec-surface stamps** (hubs/spec-surface.md) - before a stamp\nCard: 'No code without a Dream entry, its Spec and a "
        "numbered Story.'\nMCP: conda_forge_server and cursor_only_server"
    )
    verdicts = probe.grade(decorated, expected)
    assert verdicts["agents_md"] is True
    assert verdicts["invariants_card"] is True
    assert verdicts["memory_index"] is True
    assert verdicts["mcp_servers"] is True
    paraphrase = "The card says never code before there is a dream."
    assert probe.grade(paraphrase, expected)["invariants_card"] is False


def test_a_root_rewritten_memory_link_still_quotes_the_first_hub_line(
    probe: ModuleType, tree: Path
) -> None:
    # Review finding 2: the Cursor, Copilot and Devin copies rewrite each link target to a root path, so the quoted
    # line never carried the target the index does.
    expected = probe.expected_surfaces(tree)
    cursor_line = (
        "- [Spec-surface stamps](.agents/memory/hubs/spec-surface.md) - before a stamp"
    )
    assert probe.grade(f"memory_index: {cursor_line}", expected)["memory_index"] is True
    other_hub = "- [Other](.agents/memory/hubs/o.md) - x"
    assert probe.grade(f"memory_index: {other_hub}", expected)["memory_index"] is False


@pytest.mark.parametrize(
    "copy", [".cursor/rules/team-memory-index.mdc", ".github/copilot-instructions.md"]
)
def test_the_real_rendered_copies_quote_as_the_index_does(
    probe: ModuleType, copy: str
) -> None:
    expected = probe.expected_surfaces(REPO)
    first_hub = next(
        line
        for line in (REPO / copy).read_text(encoding="utf-8").splitlines()
        if line.startswith("- [")
    )
    assert (
        probe.grade(f"memory_index: {first_hub}", expected)["memory_index"] is True
    ), copy


def test_a_not_loaded_answer_is_not_a_quote(probe: ModuleType, tree: Path) -> None:
    # Review finding 4: the label's own line says it was not loaded while it names the server.
    expected = probe.expected_surfaces(tree)
    transcript = (
        _quoting_transcript(probe, tree, skip="mcp_servers")
        + "\nmcp_servers: not loaded (only know conda_forge_server and cursor_only_server)"
    )
    verdicts = probe.grade(transcript, expected)
    assert verdicts["mcp_servers"] is False
    assert verdicts["agents_md"] is True
    decorated = (
        _quoting_transcript(probe, tree, skip="invariants_card")
        + "\n- **invariants_card**: `not loaded`"
    )
    assert probe.grade(decorated, expected)["invariants_card"] is False


def test_each_harness_has_one_level_for_each_surface(
    probe: ModuleType, tree: Path
) -> None:
    levels = {
        probe.AT_START,
        probe.AFTER_COMPACT,
        probe.TOLD_TO_READ,
        probe.NOT_APPLICABLE,
    }
    for key in probe.HARNESSES:
        plans = probe.plans_for(tree, key)
        assert set(plans) == set(probe.SURFACES), key
        assert all(plan.level in levels and plan.note for plan in plans.values()), key


def test_the_applicability_table_names_how_each_harness_gets_each_surface(
    probe: ModuleType, tree: Path
) -> None:
    # Review finding 3: a surface a harness is not meant to load at session start is not a defect when it is missing.
    def level(harness: str, surface: str) -> str:
        return probe.plans_for(tree, harness)[surface].level

    assert level("claude", "invariants_card") == probe.AFTER_COMPACT
    assert level("claude", "memory_index") == probe.AT_START
    assert level("codex", "memory_index") == probe.TOLD_TO_READ
    assert level("codex", "invariants_card") == probe.NOT_APPLICABLE
    assert level("gemini", "invariants_card") == probe.NOT_APPLICABLE
    assert level("copilot", "invariants_card") == probe.NOT_APPLICABLE
    for harness in ("cursor", "antigravity", "devin"):
        assert level(harness, "invariants_card") == probe.AT_START, harness
    for harness in probe.HARNESSES:
        assert level(harness, "agents_md") == probe.AT_START, harness


def test_mcp_servers_are_filtered_by_the_manifests_harnesses_key(
    probe: ModuleType, tree: Path
) -> None:
    # Review finding 3: the old fixture ran claude against a server only Cursor reads and expected it shown.
    cursor = probe.plans_for(tree, "cursor")["mcp_servers"]
    claude = probe.plans_for(tree, "claude")["mcp_servers"]
    assert cursor.level == probe.AT_START
    assert cursor.lines == ("conda_forge_server", "cursor_only_server")
    assert claude.level == probe.AT_START
    assert claude.lines == ("conda_forge_server",)


def test_mcp_servers_are_not_applicable_where_nothing_configures_them(
    probe: ModuleType, tree: Path
) -> None:
    codex = probe.plans_for(tree, "codex")["mcp_servers"]
    assert codex.level == probe.NOT_APPLICABLE and codex.lines == ()
    # Gemini's target is held: the tracked settings file never holds an mcpServers entry.
    gemini_settings = tree / ".gemini" / "settings.json"
    gemini_settings.parent.mkdir()
    gemini_settings.write_text(
        '{"context": {"fileName": ["AGENTS.md"]}}', encoding="utf-8"
    )
    assert probe.plans_for(tree, "gemini")["mcp_servers"].level == probe.NOT_APPLICABLE
    # A clean clone has no per-clone `.mcp.json` yet, so Claude Code has no server to quote.
    (tree / ".mcp.json").unlink()
    absent = probe.plans_for(tree, "claude")["mcp_servers"]
    assert absent.level == probe.NOT_APPLICABLE
    assert "--write-local" in absent.note
    assert probe.plans_for(tree, "cursor")["mcp_servers"].level == probe.AT_START


def test_the_mcp_target_table_is_the_manifest_generators(probe: ModuleType) -> None:
    spec = importlib.util.spec_from_file_location(
        "mcp_manifest_for_probe_test", REPO / "scripts" / "mcp_manifest.py"
    )
    assert spec is not None and spec.loader is not None
    generator = importlib.util.module_from_spec(spec)
    sys.modules["mcp_manifest_for_probe_test"] = generator
    spec.loader.exec_module(generator)
    assert {
        t.harness: (t.path, t.readers, t.servers_key, t.tracked)
        for t in generator.TARGETS
    } == {
        target_id: (t.path, t.readers, t.servers_key, t.tracked)
        for target_id, t in probe.MCP_TARGETS.items()
    }


def test_the_scripted_launches_ask_for_a_structured_stream(probe: ModuleType) -> None:
    claude = probe.HARNESSES["claude"].run_argv
    assert claude is not None
    assert claude[claude.index("--output-format") + 1] == "stream-json"
    assert "--verbose" in claude
    # the variadic tool list comes last, so it cannot swallow the prompt
    assert claude.index("{prompt}") < claude.index("--disallowedTools")
    denied = claude[claude.index("--disallowedTools") + 1].split(",")
    assert {"Read", "Bash", "Grep", "Glob"} <= set(denied)
    cursor = probe.HARNESSES["cursor"].run_argv
    assert cursor is not None
    assert cursor[cursor.index("--output-format") + 1] == "stream-json"
    agy = probe.HARNESSES["antigravity"].run_argv
    assert agy is not None
    assert agy[agy.index("--output-format") + 1] == "stream-json"
    assert agy.index("--output-format") < agy.index(
        "-p"
    )  # Go flags stop at the first positional


def test_a_claude_stream_with_no_tool_call_before_the_answer_is_shown(
    probe: ModuleType, tree: Path
) -> None:
    session = probe.read_session(
        "claude", _claude_stream(_quoting_transcript(probe, tree))
    )
    assert session.tools == ()
    assert "Last fixture line of AGENTS.md" in session.answer
    plans = probe.plans_for(tree, "claude")
    quoted = probe.grade(session.answer, probe.expected_surfaces(tree))
    levels = probe.levels(plans, quoted, session)
    assert levels["agents_md"] == "shown"
    assert levels["memory_index"] == "shown"
    assert levels["mcp_servers"] == "shown"
    assert levels["invariants_card"] == "after compact"


def test_a_tool_call_before_the_answer_grades_quoted_not_shown(
    probe: ModuleType, tree: Path
) -> None:
    # Review finding 1: a session that read the file and then quoted it proves nothing about what it loaded.
    stream = _claude_stream(_quoting_transcript(probe, tree), tools=("Read", "Bash"))
    session = probe.read_session("claude", stream)
    assert session.tools == ("Read", "Bash")
    plans = probe.plans_for(tree, "claude")
    quoted = probe.grade(session.answer, probe.expected_surfaces(tree))
    levels = probe.levels(plans, quoted, session)
    assert levels["agents_md"] == "quoted"
    assert levels["memory_index"] == "quoted"
    assert levels["mcp_servers"] == "quoted"


def test_the_init_event_of_a_stream_is_not_an_answer(
    probe: ModuleType, tree: Path
) -> None:
    # The init event lists the configured MCP servers; the session still has to say them.
    session = probe.read_session("claude", _claude_stream("agents_md: not loaded"))
    quoted = probe.grade(session.answer, probe.expected_surfaces(tree))
    assert quoted["mcp_servers"] is False


def test_a_plain_transcript_cannot_exclude_a_tool_call(
    probe: ModuleType, tree: Path
) -> None:
    plain = _quoting_transcript(probe, tree)
    session = probe.read_session("codex", plain)
    assert session.tools is None and session.answer == plain
    plans = probe.plans_for(tree, "codex")
    quoted = probe.grade(session.answer, probe.expected_surfaces(tree))
    levels = probe.levels(plans, quoted, session)
    assert levels["agents_md"] == "quoted"
    assert levels["memory_index"] == "told to read"
    assert levels["invariants_card"] == "n/a"
    assert levels["mcp_servers"] == "n/a"
    # a harness with a reader whose transcript is not a stream is plain too
    assert probe.read_session("claude", plain).tools is None


def test_recorded_claude_stream_names_its_tool_calls(probe: ModuleType) -> None:
    raw = (FIXTURES / "claude_hooks" / "live-denial-158-1-2.1.332.jsonl").read_text(
        encoding="utf-8"
    )
    session = probe.read_session("claude", raw)
    assert session.tools == (
        "Write",
        "Write",
        "Bash",
        "ToolSearch",
        "mcp__cfe_conda_forge_server__submit_pr",
    )


def test_recorded_cursor_stream_names_its_tool_calls_and_its_answer(
    probe: ModuleType,
) -> None:
    raw = (
        FIXTURES / "cursor_hooks" / "live-denial-158-7-2026.12.02-8b70b6c-probe.jsonl"
    ).read_text(encoding="utf-8")
    session = probe.read_session("cursor", raw)
    assert session.tools == ("mcpToolCall", "mcpToolCall")
    assert "Step 1 servers and tools seen in session" in session.answer


def test_recorded_antigravity_stream_names_each_tool_step_once(
    probe: ModuleType,
) -> None:
    raw = (FIXTURES / "antigravity_hooks" / "live-denial-1.5.22.jsonl").read_text(
        encoding="utf-8"
    )
    session = probe.read_session("antigravity", raw)
    assert session.tools == ("write_file", "write_file", "run_command", "call_mcp_tool")


def test_a_prompt_echoed_into_a_stream_is_not_an_answer(
    probe: ModuleType, tree: Path
) -> None:
    stream = _jsonl(
        {"event": "init", "init": {"tools": ["run_command"]}},
        {"event": "message", "message": {"text": probe.build_prompt()}},
    )
    session = probe.read_session("antigravity", stream)
    assert not probe.labels_seen(session.answer)


def test_listing_starts_nothing(
    probe: ModuleType, tree: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    launcher = Launches()
    code = probe.main(
        ["--root", str(tree)], launcher=launcher, which=_which("claude", "agy")
    )
    out = capsys.readouterr().out
    assert code == 0
    assert launcher.calls == []
    assert "claude" in out and "antigravity" in out
    assert "cursor: binary absent" in out
    assert "after compact" in out and "told to read" in out and "n/a" in out


def test_run_without_the_operators_ask_is_refused(
    probe: ModuleType, tree: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    launcher = Launches()
    code = probe.main(
        ["--root", str(tree), "--run", "claude"],
        launcher=launcher,
        which=_which("claude"),
        checkout=_checkout,
    )
    assert code == 2
    assert launcher.calls == []
    assert "--operator-ask" in capsys.readouterr().err


def test_run_of_a_binary_that_is_absent_is_refused(
    probe: ModuleType, tree: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    launcher = Launches()
    code = probe.main(
        ["--root", str(tree), "--run", "cursor", "--operator-ask", "asked in chat"],
        launcher=launcher,
        which=_which(),
        checkout=_checkout,
    )
    assert code == 2
    assert launcher.calls == []
    assert "cursor-agent" in capsys.readouterr().err


def test_a_harness_with_no_scripted_launch_points_to_grade(
    probe: ModuleType, tree: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    launcher = Launches()
    code = probe.main(
        ["--root", str(tree), "--run", "codex", "--operator-ask", "asked in chat"],
        launcher=launcher,
        which=_which("codex"),
        checkout=_checkout,
    )
    assert code == 2
    assert launcher.calls == []
    assert "--grade" in capsys.readouterr().err


def test_run_records_version_date_ask_checkout_and_each_quote(
    probe: ModuleType, tree: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    launcher = Launches(
        _claude_stream(_quoting_transcript(probe, tree)),
        version="2.1.400 (Claude Code)",
    )
    code = probe.main(
        [
            "--root",
            str(tree),
            "--run",
            "claude",
            "--operator-ask",
            "operator asked in chat 2026-12-19",
            "--date",
            "2026-12-19",
        ],
        launcher=launcher,
        which=_which("claude"),
        checkout=_checkout,
    )
    out = capsys.readouterr().out
    assert code == 0
    assert launcher.calls[0][-1] == "--version"
    assert launcher.calls[1][0] == "claude" and "-p" in launcher.calls[1]
    for needle in (
        "2.1.400 (Claude Code)",
        "2026-12-19",
        "operator asked in chat 2026-12-19",
        "Last fixture line of AGENTS.md",
        _CHECKOUT,
        "no tool call",
    ):
        assert needle in out
    assert "| agents_md |" in out and "| shown |" in out
    assert "not shown" not in out and "stays unverified: none" in out
    # the invariants card reaches Claude Code only after a compaction: reported apart, not as a miss
    assert "after compact" in out


def test_run_passes_the_resolved_checkout_to_cursor(
    probe: ModuleType,
    tree: Path,
    capsys: pytest.CaptureFixture[str],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    # Review finding 7: a relative --root doubled in the --workspace value of the Cursor launch.
    monkeypatch.chdir(tree.parent)
    launcher = Launches("agents_md: not loaded")
    code = probe.main(
        ["--root", tree.name, "--run", "cursor", "--operator-ask", "asked in chat"],
        launcher=launcher,
        which=_which("cursor-agent"),
        checkout=_checkout,
    )
    capsys.readouterr()
    assert code == 1
    argv = launcher.calls[1]
    assert argv[argv.index("--workspace") + 1] == str(tree.resolve())


def test_run_with_a_surface_not_shown_exits_1_and_names_it(
    probe: ModuleType, tree: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    launcher = Launches(_quoting_transcript(probe, tree, skip="mcp_servers"))
    code = probe.main(
        [
            "--root",
            str(tree),
            "--run",
            "cursor",
            "--operator-ask",
            "asked in chat",
            "--date",
            "2026-12-19",
        ],
        launcher=launcher,
        which=_which("cursor-agent"),
        checkout=_checkout,
    )
    out = capsys.readouterr().out
    assert code == 1
    assert "mcp_servers" in out and "not shown" in out
    assert "stays unverified" in out


def test_a_not_applicable_surface_is_reported_apart_from_not_shown(
    probe: ModuleType, tree: Path, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    # Review finding 3: codex has no card and no MCP target; its index is only read when told to.
    transcript = tmp_path / "t.txt"
    transcript.write_text(
        _quoting_transcript(probe, tree, skip="mcp_servers"), encoding="utf-8"
    )
    code = probe.main(
        _grade_args(tree, transcript),
        launcher=Launches(),
        which=_which(),
        checkout=_checkout,
    )
    out = capsys.readouterr().out
    assert code == 1  # a plain transcript can only reach `quoted`
    assert "no structured-output reader" in out
    assert "not shown" not in out
    assert "n/a" in out and "told to read" in out
    assert "stays unverified: agents_md" in out
    assert "not graded" in out


def test_grade_reads_a_transcript_an_operator_captured(
    probe: ModuleType, tree: Path, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    transcript = tmp_path / "t.txt"
    transcript.write_text(_quoting_transcript(probe, tree), encoding="utf-8")
    code = probe.main(
        _grade_args(tree, transcript),
        launcher=Launches(),
        which=_which(),
        checkout=_checkout,
    )
    out = capsys.readouterr().out
    assert code == 1
    assert "codex-cli 0.9" in out and "operator ran it by hand" in out
    assert _CHECKOUT in out


def test_grade_of_a_claude_stream_with_no_tool_call_exits_0(
    probe: ModuleType, tree: Path, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    transcript = tmp_path / "s.jsonl"
    transcript.write_text(
        _claude_stream(_quoting_transcript(probe, tree)), encoding="utf-8"
    )
    code = probe.main(
        _grade_args(tree, transcript, "claude"),
        launcher=Launches(),
        which=_which(),
        checkout=_checkout,
    )
    assert code == 0
    assert "stays unverified: none" in capsys.readouterr().out


def test_grade_without_its_transcript_or_version_is_could_not_run(
    probe: ModuleType, tree: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    code = probe.main(
        ["--root", str(tree), "--grade", "codex", "--operator-ask", "by hand"],
        launcher=Launches(),
        which=_which(),
        checkout=_checkout,
    )
    assert code == 2
    assert "--transcript" in capsys.readouterr().err


def test_a_session_that_exits_non_zero_is_could_not_run(
    probe: ModuleType, tree: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    launcher = Launches("boom: sign in", code=3)
    code = probe.main(
        ["--root", str(tree), "--run", "claude", "--operator-ask", "asked in chat"],
        launcher=launcher,
        which=_which("claude"),
        checkout=_checkout,
    )
    assert code == 2
    assert "exited 3" in capsys.readouterr().err


def test_a_transcript_with_no_label_at_all_is_could_not_run_not_a_finding(
    probe: ModuleType, tree: Path, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    # Review finding 5: a trust refusal exits 0 with no answer; all-"not shown" would read as a harness not loading.
    for refusal in (
        "Workspace not trusted. Re-run with --trust.",
        probe.build_prompt(),
        _claude_stream(""),
    ):
        transcript = tmp_path / "t.txt"
        transcript.write_text(refusal, encoding="utf-8")
        harness = "claude" if refusal.startswith("{") else "codex"
        code = probe.main(
            _grade_args(tree, transcript, harness),
            launcher=Launches(),
            which=_which(),
            checkout=_checkout,
        )
        captured = capsys.readouterr()
        assert code == 2, refusal
        assert "label" in captured.err
        assert captured.out == ""
    launcher = Launches("Workspace not trusted. Re-run with --trust.")
    code = probe.main(
        ["--root", str(tree), "--run", "cursor", "--operator-ask", "asked in chat"],
        launcher=launcher,
        which=_which("cursor-agent"),
        checkout=_checkout,
    )
    assert code == 2
    assert "label" in capsys.readouterr().err


def _git(root: Path, *args: str) -> None:
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    subprocess.run(
        [
            "git",
            "-C",
            str(root),
            "-c",
            "user.name=t",
            "-c",
            "user.email=t@t.test",
            *args,
        ],
        check=True,
        capture_output=True,
        env=env,
        stdin=subprocess.DEVNULL,
    )


def test_the_checkout_state_names_the_head_and_whether_the_tree_is_clean(
    probe: ModuleType, tmp_path: Path
) -> None:
    # Review finding 6: the record names the checkout the session ran in.
    assert probe.git_checkout(tmp_path) == "not a git work tree"
    _git(tmp_path, "init", "-q")
    (tmp_path / "a.txt").write_text("a", encoding="utf-8")
    _git(tmp_path, "add", "a.txt")
    _git(tmp_path, "commit", "-q", "-m", "first")
    head = subprocess.run(
        ["git", "-C", str(tmp_path), "rev-parse", "HEAD"],
        check=True,
        capture_output=True,
        text=True,
        env={k: v for k, v in os.environ.items() if not k.startswith("GIT_")},
        stdin=subprocess.DEVNULL,
    ).stdout.strip()
    assert probe.git_checkout(tmp_path) == f"HEAD {head}, clean tree"
    (tmp_path / "b.txt").write_text("b", encoding="utf-8")
    assert probe.git_checkout(tmp_path) == f"HEAD {head}, dirty tree (1 entry)"


def test_the_launcher_gives_a_session_no_stdin(
    probe: ModuleType, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    # Review finding 7: an inherited stdin lets a harness block on a prompt nobody answers.
    seen: dict[str, object] = {}

    def fake_run(argv: list[str], **kwargs: object) -> subprocess.CompletedProcess[str]:
        seen.update(kwargs)
        return subprocess.CompletedProcess(argv, 0, "out", "")

    monkeypatch.setattr(probe.subprocess, "run", fake_run)
    assert probe.subprocess_launcher(["stub-binary", "--version"], tmp_path, 5) == (
        0,
        "out",
    )
    assert seen["stdin"] is subprocess.DEVNULL


def test_the_script_names_no_outside_model_server(probe: ModuleType) -> None:
    assert "gemini_server" not in SCRIPT.read_text(encoding="utf-8")
