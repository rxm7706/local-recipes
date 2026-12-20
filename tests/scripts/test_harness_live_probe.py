"""Steward Story 168.6 (STEWRD-CAP-207; operator rulings 2026-12-19 (ek), principle P1, and (er)): the live-run probe.

``scripts/harness_live_probe.py`` names what a harness must show it loaded (the first and last lines of ``AGENTS.md``,
the team-memory index's first hub line, the invariants card's first clause, the MCP server names of the one manifest),
builds the one prompt that asks for them, grades a transcript against them and renders the record a Result holds.
It starts a harness session only under ``--run`` with ``--operator-ask`` naming the operator's ask (ruling (er));
every test here injects a stub launcher, so no test starts a harness.
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path
from types import ModuleType

import pytest

REPO = Path(__file__).resolve().parents[2]
SCRIPT = REPO / "scripts" / "harness_live_probe.py"

_AGENTS = "# AGENTS.md - the fixture contract\n\nBody line.\n\nLast fixture line of AGENTS.md\n"
_MEMORY = "# Index\n\nintro\n\n## Feedback\n\n- [Spec-surface stamps](hubs/spec-surface.md) - before a stamp\n- [Other](hubs/o.md) - x\n"
_CARD = (
    "---\ntrigger: always_on\n---\n\n# Invariants card\n\n"
    "1. No code without a Dream entry, its Spec and a numbered Story.\n2. Work in your own worktree.\n"
)
_MANIFEST = 'schema_version = 1\n\n[servers.conda_forge_server]\ncommand = "pixi"\nharnesses = ["cursor"]\n'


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


class Launches:
    """A stub launcher: records each call, returns a canned transcript, never starts anything."""

    def __init__(self, transcript: str = "", version: str = "9.9.9") -> None:
        self.transcript = transcript
        self.version = version
        self.calls: list[list[str]] = []

    def __call__(self, argv: list[str], cwd: Path, timeout: int) -> tuple[int, str]:
        self.calls.append(argv)
        return (0, self.version if argv[-1] == "--version" else self.transcript)


def _which(*present: str):
    return lambda binary: f"/stub/{binary}" if binary in present else None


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
    assert expected["mcp_servers"] == ["conda_forge_server"]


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


def test_grade_marks_each_surface_shown_or_not(probe: ModuleType, tree: Path) -> None:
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
        "Index: Spec-surface stamps (hubs/spec-surface.md)\nCard: 'No code without a Dream entry, its Spec and a "
        "numbered Story.'\nMCP: conda_forge_server"
    )
    assert probe.grade(decorated, expected)["agents_md"] is True
    assert probe.grade(decorated, expected)["invariants_card"] is True
    paraphrase = "The card says never code before there is a dream."
    assert probe.grade(paraphrase, expected)["invariants_card"] is False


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


def test_run_without_the_operators_ask_is_refused(
    probe: ModuleType, tree: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    launcher = Launches()
    code = probe.main(
        ["--root", str(tree), "--run", "claude"],
        launcher=launcher,
        which=_which("claude"),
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
    )
    assert code == 2
    assert launcher.calls == []
    assert "--grade" in capsys.readouterr().err


def test_run_records_version_date_ask_and_each_quote(
    probe: ModuleType, tree: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    launcher = Launches(
        _quoting_transcript(probe, tree), version="2.1.400 (Claude Code)"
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
    ):
        assert needle in out
    assert out.count("shown") >= 4 and "not shown" not in out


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
    )
    out = capsys.readouterr().out
    assert code == 1
    assert "mcp_servers" in out and "not shown" in out
    assert "stays unverified" in out


def test_grade_reads_a_transcript_an_operator_captured(
    probe: ModuleType, tree: Path, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    transcript = tmp_path / "t.txt"
    transcript.write_text(_quoting_transcript(probe, tree), encoding="utf-8")
    code = probe.main(
        [
            "--root",
            str(tree),
            "--grade",
            "codex",
            "--transcript",
            str(transcript),
            "--binary-version",
            "codex-cli 0.9",
            "--operator-ask",
            "operator ran it by hand",
            "--date",
            "2026-12-19",
        ],
        launcher=Launches(),
        which=_which(),
    )
    out = capsys.readouterr().out
    assert code == 0
    assert "codex-cli 0.9" in out and "operator ran it by hand" in out


def test_the_script_names_no_outside_model_server(probe: ModuleType) -> None:
    assert "gemini_server" not in SCRIPT.read_text(encoding="utf-8")
