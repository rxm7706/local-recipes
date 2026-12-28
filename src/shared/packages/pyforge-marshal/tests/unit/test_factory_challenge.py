"""Epic 113 (CAP-298..CAP-303): ``marshal factory challenge``, its six switches, the dispatch hook.

Every switch runs ON and OFF here (``flag_states`` + a flagd tree on ``PYFORGE_FLAGS_PATH``); the harness
session is a fake that writes the report the prompt names, so no model is ever called.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import time
from datetime import UTC, datetime
from pathlib import Path

import pytest
from pyforge.core import planning_store, ticket_tree
from pyforge.core.flags import FlagOff
from pyforge.testing_kit.flags import flag_states, flagd_tree
from pyforge.testing_kit.ticket_store import Entry, Epic, Initiative, Plan, build_store

from pyforge.marshal.adapters import challenge_harness as harness
from pyforge.marshal.cli import challenge as cli
from pyforge.marshal.cli.main import main
from pyforge.marshal.core import challenge as core
from pyforge.marshal.core import policy

# Story 116.3 (MARSHL-CAP-305): a path literal that names a tracked file is joined from its
# segments, so steward's trigger-map derivation does not read it as a file this suite opens -- each is a
# fixture path or a value the code under test names, never a read of the tracked tree.

USAGE = 2
SLUG = "pyforge-marshal"
ALL = (
    cli.EGM_CHALLENGE_FLAG_KEY,
    cli.EGM_POLICY_BLOCK_FLAG_KEY,
    cli.EGM_DISPATCH_READINESS_FLAG_KEY,
    cli.EGM_RETRO_DRIFT_FLAG_KEY,
    cli.EGM_AUDIT_FLAG_KEY,
    cli.EGM_RESOLVE_BRIDGE_FLAG_KEY,
)
BLOCK = {"enabled": True, "stages": list(core.STAGES), "model": "claude-fable-5-1"}
CATALOG = {
    "providers": {"anthropic": {"models": {"claude-fable-5-1": {"input_per_million": 15, "output_per_million": 75}}}}
}
TIERS = {"medium": {"dev": {"harness": "cursor", "model": "composer-2.5-fast"}}}
NOW = datetime(2026, 11, 1, 12, 0, 0, tzinfo=UTC)
CLAUDE_AT_FLOOR = "2.1.271 (Claude Code)\n"  # `claude --version`'s shape; the seam is stubbed, never run

# Story 113.14: each fixture station's Spec, epic breakdown and Dream carry a newest capability slice, the epic
# covering it and the Dream entry it cites, so the audit can cut slices and never reads a whole file. Marshal Story
# 139.12: the store is the ticket tree the testing kit builds -- the Spec an initiative ticket of
# ``- <PREFIX>-CAP-<n>:`` requirement lines, the breakdown its ``tickets.toml`` -- and each capability's provenance
# is the capability id map's, which the fixture writes as JSON (YAML reads it).
MARSHAL_CAPS = (
    "- MARSHL-CAP-2: the second. Success: two\n"
    "- MARSHL-CAP-3: the third. Success: three\n  (amended 2026-10-02 by an operator ruling)\n"
)
MARSHAL_SPEC = (
    "## Requirements\n\n- MARSHL-REQ-1 (FR-1): a functional requirement\n- MARSHL-CAP-1: the first. Success: one\n"
    + MARSHAL_CAPS
    + "- CORE-CAP-1: core's first. Success: c\n- TEST-CAP-2: the charter's second. Success: t\n"
    + "\n## Constraints\n\n- **MARSHL-CAP-3 keeps its shape**\n"
)
MARSHAL_EPIC_7 = "the epic that decomposes MARSHL-CAP-2 and MARSHL-CAP-3"
MARSHAL_ENTRY = "## 2026-10-01 — The second dream (folded from x)\n\n## The second dream\n\ntwo\n"
MARSHAL_DREAM = (
    "# Dream\n\n## 2026-09-01 — First\n\none\n\n" + MARSHAL_ENTRY + "\n## 2026-10-01 — Later that day\n\nlater\n"
)
ATLAS_CAPS = "- ATLAS-CAP-5: atlas's newest. Success: five\n"
ATLAS_SPEC = "## Requirements\n\n- ATLAS-CAP-4: older. Success: four\n" + ATLAS_CAPS
ATLAS_ENTRY = "## 2026-10-18 — Atlas newest\n\nb\n"
ATLAS_DREAM = "# Dream\n\n## 2026-08-01 — Older\n\na\n\n" + ATLAS_ENTRY
CHAIN_STANDARD = "# Chain standard\n"
FIXTURE_SLUGS = ("pyforge-marshal", "pyforge-atlas")
# Each capability's provenance as the fold kept it in the map (the requirement lines carry none).
PROVENANCE = {
    "MARSHL-CAP-1": ("", "Dream entry 2026-09-01"),
    "MARSHL-CAP-2": ("(ready 2026-10-01)", "Dream entry 2026-10-01 (The second dream)"),
    "MARSHL-CAP-3": ("(ready 2026-10-01)", "Dream entry 2026-10-01; operator ruling"),
    "CORE-CAP-1": ("", "Dream entry 2026-07-01"),
    "ATLAS-CAP-4": ("", "Dream entry 2026-08-01"),
    "ATLAS-CAP-5": ("(ready 2026-10-18)", "spec-pyforge-atlas CAP-5"),
}


def _flags(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, **on: bool) -> None:
    states = {key: "off" for key in ALL}
    for name, value in on.items():
        states[f"pyforge.marshal.{name}"] = "on" if value else "off"
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(flagd_tree(tmp_path, states, name="egm-flags.json")))


def _effective(
    block: object = BLOCK, *, catalog: object = CATALOG, tiers: object = TIERS, slug: str = SLUG
) -> policy.EffectivePolicy:
    project: dict[str, object] = {"model_tier_map": tiers}
    if catalog is not None:
        project["model_cost_catalog"] = catalog
    if block is not None:
        project["challenge"] = block
    effective, _ = policy.compose(project_slug=slug, repo_defaults={}, project=project, flags={})
    return effective


def _adapter(persona: str, *, omit: bool = True, tools: str = "[Read, Grep, Glob]") -> str:
    return f"---\nname: egm-{persona}\ntools: {tools}\nmodel: inherit\nomitClaudeMd: {str(omit).lower()}\n---\nbody\n"


def _write(path: Path, text: str = "x\n") -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def _initiative(name: str) -> str:
    return planning_store.initiative_dir(Path("/"), name).name


def _prefix(prefix: str, spec: str, initiative: str, companions: str = ".") -> dict[str, object]:
    return {
        "prefix": prefix,
        "spec": spec,
        "space": "CAP",
        "initiative": _initiative(initiative),
        "companions": companions,
        "cited_by": [f"spec-{spec}", spec],
        "ledger_prefix": spec,
    }


def id_map() -> dict[str, object]:
    """The capability id map's shape, as steward Story 164.4 writes it, for the fixture's Specs."""
    return {
        "schema": "pyforge.capability-id-map/v1",
        "prefixes": [
            _prefix("ATLAS", "pyforge-atlas", "atlas"),
            _prefix("MARSHL", "pyforge-marshal", "marshal", "pyforge-marshal"),
            _prefix("CORE", "pyforge-core", "marshal", "pyforge-core"),
            _prefix("TEST", "pyforge-testing-charter", "marshal", "pyforge-testing-charter"),
            _prefix("SCRIBE", "pyforge-scribe", "scribe"),
            _prefix("CHNSTN", "one-chain-per-station", "guild", "one-chain-per-station"),
        ],
        "capabilities": [
            {"id": cap, "marker": marker, "provenance": provenance} for cap, (marker, provenance) in PROVENANCE.items()
        ],
    }


def _store(root: Path) -> None:
    """The kit-built ticket tree: marshal (epics 7 and 8), atlas (epics 2 and 3), scribe and the guild."""
    seven = Entry(
        1,
        "x",
        story={},
        plan=Plan(status="done", frontmatter={"surface": ["src/pkg/mod.py", "docs/x.md"]}),
        description="**Surface:** `src/pkg/other.py`, `docs/y.md`",
    )
    marshal = Initiative(
        "marshal",
        epics=(
            Epic(7, "A thing", entries=(seven,), covers=("MARSHL-CAP-2", "MARSHL-CAP-3"), body=MARSHAL_EPIC_7),
            Epic(8, "Other", entries=(Entry(1, "y"),), covers=("CHNSTN-CAP-3",), body="the chain's epic"),
        ),
        body=MARSHAL_SPEC,
        files={"pyforge-marshal/glossary.md": "# Glossary\n"},
    )
    atlas = Initiative(
        "atlas",
        epics=(
            Epic(2, "older", covers=("ATLAS-CAP-4",)),
            Epic(3, "Atlas's newest", entries=(Entry(1, "z"),), covers=("ATLAS-CAP-5",)),
        ),
        body=ATLAS_SPEC,
        files={"glossary.md": "# Glossary\n"},
    )
    guild = Initiative("guild", files={"one-chain-per-station/" + cli.CHAIN_STANDARD_NAME: CHAIN_STANDARD})
    build_store(root, (marshal, atlas, Initiative("scribe"), guild))


@pytest.fixture
def repo(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    root = tmp_path / "repo"
    _write(root / ".claude/settings.json", json.dumps({"enabledPlugins": {"egm@egm": True}}))
    plugins = tmp_path / "plugins"
    _write(plugins / "cache/egm/egm/0.1.0/.claude-plugin/plugin.json", json.dumps({"version": "0.1.0"}))
    _write(
        plugins / "installed_plugins.json", json.dumps({"version": 2, "plugins": {"egm@egm": [{"version": "0.1.0"}]}})
    )
    for persona, filename in core.ADAPTER_FILES.items():
        _write(plugins / "cache/egm/egm/0.1.0/.claude-plugin/agents" / filename, _adapter(persona))
    monkeypatch.setenv(cli.PLUGINS_ROOT_ENV, str(plugins))
    monkeypatch.setattr(harness, "claude_version", lambda: CLAUDE_AT_FLOOR)  # Story 113.11: never shell to claude
    _store(root)
    _write(root / cli.CAPABILITY_ID_MAP_RELPATH, json.dumps(id_map(), indent=2))
    for slug, dream in (("pyforge-marshal", MARSHAL_DREAM), ("pyforge-atlas", ATLAS_DREAM)):
        _write(cli.dream_path(root, slug), dream)
    _write(root / cli.INITIATIVE_TEMPLATE_RELPATH)
    _write(root / cli.PLAN_STANDARD_RELPATH)
    _write(root / cli.CHAIN_STANDARD_DREAM_RELPATH)
    _write(root / "AGENTS.md")
    _write(root / "src/pkg/mod.py")
    _write(root / "src/pkg/other.py")
    monkeypatch.setattr(cli, "compose_effective", lambda slug: _effective())
    return root


def _plan(repo: Path, ref: str = "7.1", slug: str = SLUG) -> Path:
    """A ticket's plan in the fixture store, read as the challenge reads it."""
    (row,) = [row for row in ticket_tree.read_statuses(repo, slug) if row.ref == ref]
    assert row.plan is not None
    return row.plan


class FakeRunner:
    """Writes the report the prompt names. By default it lists every agent the prompt dispatched and the
    requested stage (a complete review); ``reviewers``/``stage`` override them, ``fail_on`` fails the
    session (exit 1, no report) whenever the prompt contains that text."""

    def __init__(
        self,
        findings: int = 2,
        returncode: int = 0,
        write: bool = True,
        *,
        reviewers: list[str] | None = None,
        stage: str | None = None,
        fail_on: str | None = None,
    ) -> None:
        self.findings, self.returncode, self.write = findings, returncode, write
        self.reviewers, self.stage, self.fail_on = reviewers, stage, fail_on
        self.prompts: list[str] = []
        self.timeouts: list[float] = []

    def run(
        self, *, prompt: str, model: str | None, root: Path, target: Path | None, log_path: Path, timeout_s: float
    ) -> int:
        self.prompts.append(prompt)
        self.timeouts.append(timeout_s)
        self.model = model
        if self.fail_on is not None and self.fail_on in prompt:
            return 1
        report_path = Path(re.search(r"write ONE JSON file to (\S+report\.json)", prompt).group(1))
        stage = self.stage or re.search(r"stage `(\w+)`", prompt).group(1)
        spawned = re.findall(r"`(egm:egm-[\w-]+)`", prompt.split("Do not use the Skill tool")[0])
        if self.write:
            report_path.write_text(
                json.dumps(
                    {
                        "stage": stage,
                        "target": "t",
                        "reviewers": spawned if self.reviewers is None else self.reviewers,
                        "findings": [
                            {
                                "id": f"F{i}",
                                "reviewer": "egm:egm-zoom-out",
                                "severity": "high" if i == 1 else "low",
                                "claim": "c",
                                "evidence": "e",
                            }
                            for i in range(1, self.findings + 1)
                        ],
                    }
                ),
                encoding="utf-8",
            )
        return self.returncode


def _args(**values: object) -> argparse.Namespace:
    base: dict[str, object] = {
        "project": SLUG,
        "stage": None,
        "target": None,
        "section": None,
        "dream_section": None,
        "epic": None,
        "audit": False,
        "force": False,
        "format": "json",
        "challenge_command": None,
    }
    base.update(values)
    return argparse.Namespace(**base)


def _journal(run_dir: Path) -> list[dict[str, object]]:
    return [json.loads(line) for line in (run_dir / cli.JOURNAL_FILENAME).read_text(encoding="utf-8").splitlines()]


# --- 113.1: the verb (pyforge.marshal.egm_challenge) ------------------------------------------------


@flag_states("pyforge.marshal.egm_challenge")
def test_pyforge_marshal_egm_challenge(flag_provider, repo: Path, tmp_path: Path, monkeypatch, capsys) -> None:
    on = flag_provider["pyforge.marshal.egm_challenge"]
    _flags(tmp_path, monkeypatch, egm_challenge=on, egm_policy_block=True)
    runner = FakeRunner()
    args = _args(stage="mint", target=str(cli.spec_path(repo, SLUG)))
    if not on:
        with pytest.raises(FlagOff):
            cli.run_challenge(args, runner=runner, root=repo, now=lambda: NOW)
        assert runner.prompts == []
        assert not (repo / "_bmad-output/projects" / SLUG / "implementation-artifacts").exists()
        return
    assert cli.run_challenge(args, runner=runner, root=repo, now=lambda: NOW) == 0
    out = json.loads(capsys.readouterr().out)
    assert out["findings"] == 2 and out["error"] == ""
    run_dir = Path(out["report"]).parent
    assert run_dir.parent == repo / "_bmad-output/projects" / SLUG / "implementation-artifacts/egm"
    entries = _journal(run_dir)
    assert [e["phase"] for e in entries] == ["intent", "outcome"]
    assert entries[1]["payload"]["findings"] == 2
    report = json.loads(Path(out["report"]).read_text(encoding="utf-8"))
    assert report["project"] == SLUG and report["spec_workspace"] == str(cli.initiative_folder(repo, SLUG))
    assert runner.model == "claude-fable-5-1"
    assert "egm:egm-zoom-out" in runner.prompts[0] and "AGENTS.md" not in runner.prompts[0]


def test_flag_off_verb_refuses_with_the_usage_code_through_main(tmp_path: Path, monkeypatch) -> None:
    _flags(tmp_path, monkeypatch)
    assert main(["factory", "challenge", "--project", SLUG, "--stage", "mint", "--target", "x"]) == USAGE


def test_a_failed_session_is_unevaluable_never_a_finding(repo: Path, tmp_path: Path, monkeypatch) -> None:
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_policy_block=True)
    args = _args(stage="mint", target=str(cli.spec_path(repo, SLUG)))
    assert cli.run_challenge(args, runner=FakeRunner(write=False), root=repo, now=lambda: NOW) == 1
    assert cli.run_challenge(args, runner=FakeRunner(returncode=3), root=repo, now=lambda: NOW) == 1


# Story 113.8 (CAP-298, EGM audit MAR-M-D1): a report that did not fully run never reads as clean.
@pytest.mark.parametrize(
    ("runner", "needle"),
    [
        (FakeRunner(findings=0, reviewers=["egm:egm-zoom-out", "egm:egm-design"]), "egm:egm-comprehension"),
        (FakeRunner(findings=0, reviewers=[]), "no reviewers"),
        (FakeRunner(findings=1, stage="decompose"), "not the requested 'mint'"),
    ],
    ids=["omits-a-reviewer", "no-reviewers", "another-stage"],
)
def test_an_incomplete_report_is_unevaluable(
    runner: FakeRunner, needle: str, repo: Path, tmp_path: Path, monkeypatch, capsys
) -> None:
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_policy_block=True)
    args = _args(stage="mint", target=str(cli.spec_path(repo, SLUG)))
    assert cli.run_challenge(args, runner=runner, root=repo, now=lambda: NOW) == 1
    out = json.loads(capsys.readouterr().out)
    assert "unevaluable" in out["error"] and needle in out["error"] and out["findings"] == 0
    (run_dir,) = _egm_runs(repo)
    outcome = _journal(run_dir)[1]["payload"]
    assert outcome["status"] == "error" and needle in outcome["error"] and outcome["findings"] == 0


@pytest.mark.parametrize("findings", [0, 2])
def test_a_complete_report_exits_0_whatever_its_findings(
    findings: int, repo: Path, tmp_path: Path, monkeypatch, capsys
) -> None:
    """AC2: findings never change the exit code."""
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_policy_block=True)
    args = _args(stage="mint", target=str(cli.spec_path(repo, SLUG)))
    assert cli.run_challenge(args, runner=FakeRunner(findings=findings), root=repo, now=lambda: NOW) == 0
    out = json.loads(capsys.readouterr().out)
    assert out["error"] == "" and out["findings"] == findings
    report = json.loads(Path(out["report"]).read_text(encoding="utf-8"))
    assert report["reviewers"] == [core.agent_type(p) for p in core.DEFAULT_REVIEWERS["mint"]]


def test_plugin_absent_or_unpinned_refuses_before_any_spawn(repo: Path, tmp_path: Path, monkeypatch) -> None:
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_policy_block=True)
    runner = FakeRunner()
    args = _args(stage="mint", target=str(cli.spec_path(repo, SLUG)))
    monkeypatch.setenv(cli.PLUGINS_ROOT_ENV, str(tmp_path / "empty"))
    assert cli.run_challenge(args, runner=runner, root=repo, now=lambda: NOW) == USAGE
    _write(repo / ".claude/settings.json", json.dumps({"enabledPlugins": {}}))
    assert cli.run_challenge(args, runner=runner, root=repo, now=lambda: NOW) == USAGE
    assert runner.prompts == []


def test_a_refusal_is_journaled(repo: Path, tmp_path: Path, monkeypatch) -> None:
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_policy_block=True)
    monkeypatch.setenv(cli.PLUGINS_ROOT_ENV, str(tmp_path / "empty"))
    assert (
        cli.run_challenge(
            _args(stage="mint", target=str(cli.spec_path(repo, SLUG))), runner=FakeRunner(), root=repo, now=lambda: NOW
        )
        == USAGE
    )
    (run_dir,) = _egm_runs(repo)
    (entry,) = _journal(run_dir)
    assert entry["kind"] == cli.KIND_CHALLENGE_REFUSED and "installed plugins" in entry["payload"]["reason"]


@pytest.mark.parametrize(
    ("persona", "text", "needle"),
    [
        ("zoom-out", _adapter("zoom-out", omit=False), "omitClaudeMd"),
        ("design", _adapter("design", tools="[Read, Grep, Glob, Bash]"), "read-only"),
    ],
)
def test_an_adapter_that_loses_its_isolation_is_refused(
    persona: str, text: str, needle: str, repo: Path, tmp_path: Path, monkeypatch, capsys
) -> None:
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_policy_block=True)
    _write(tmp_path / "plugins/cache/egm/egm/0.1.0/.claude-plugin/agents" / core.ADAPTER_FILES[persona], text)
    runner = FakeRunner()
    assert (
        cli.run_challenge(
            _args(stage="mint", target=str(cli.spec_path(repo, SLUG))), runner=runner, root=repo, now=lambda: NOW
        )
        == USAGE
    )
    assert needle in capsys.readouterr().err and runner.prompts == []


def test_an_installed_version_other_than_the_pin_is_refused(repo: Path, tmp_path: Path, monkeypatch) -> None:
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_policy_block=True)
    _write(tmp_path / "plugins/installed_plugins.json", json.dumps({"plugins": {"egm@egm": [{"version": "0.2.0"}]}}))
    assert (
        cli.run_challenge(
            _args(stage="mint", target=str(cli.spec_path(repo, SLUG))), runner=FakeRunner(), root=repo, now=lambda: NOW
        )
        == USAGE
    )


# Story 113.11 (CAP-298, EGM audit MAR-M-Z6): the reviewers' omitClaudeMd needs Claude Code >= 2.1.271.
@pytest.mark.parametrize(
    ("output", "expected", "needle"),
    [
        ("2.1.270 (Claude Code)\n", USAGE, "Claude Code 2.1.270 is below 2.1.271"),
        ("claude: command output changed\n", USAGE, "cannot read Claude Code's version"),
        (None, USAGE, "cannot read Claude Code's version"),
        (CLAUDE_AT_FLOOR, 0, ""),
        ("10.0.1 (Claude Code)\n", 0, ""),
    ],
    ids=["below-the-floor", "unreadable", "did-not-run", "at-the-floor", "above-the-floor"],
)
def test_claude_code_below_the_floor_or_unreadable_refuses_before_any_spawn(
    output: str | None, expected: int, needle: str, repo: Path, tmp_path: Path, monkeypatch, capsys
) -> None:
    """Story 113.11 AC1: ``claude --version`` is read through the stubbed seam; below the floor, or unreadable,
    the verb refuses with the usage code before any spawn and journals the refusal; at or above it, it runs."""
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_policy_block=True)
    monkeypatch.setattr(harness, "claude_version", lambda: output)
    runner = FakeRunner()
    args = _args(stage="mint", target=str(cli.spec_path(repo, SLUG)))
    assert cli.run_challenge(args, runner=runner, root=repo, now=lambda: NOW) == expected
    if expected == USAGE:
        assert runner.prompts == [] and needle in capsys.readouterr().err
        (run_dir,) = _egm_runs(repo)
        (entry,) = _journal(run_dir)
        assert entry["kind"] == cli.KIND_CHALLENGE_REFUSED and needle in entry["payload"]["reason"]
    else:
        assert len(runner.prompts) == 1


def test_dispatch_hook_below_the_claude_code_floor_warns_and_spawns_nothing(
    repo: Path, tmp_path: Path, monkeypatch
) -> None:
    """Story 113.11 (CAP-300): the floor refuses the readiness hook like an absent plugin -- an MRS-DISP-067 WARN,
    no spawn, and the dispatch proceeds."""
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_policy_block=True, egm_dispatch_readiness=True)
    monkeypatch.setattr(harness, "claude_version", lambda: "2.1.270 (Claude Code)\n")
    runner = FakeRunner()
    payload, findings = _hook(repo, runner)
    assert runner.prompts == [] and [f.code for f in findings] == ["MRS-DISP-067"]
    assert "refused" in payload["error"] and "below 2.1.271" in payload["error"]


def test_a_station_without_a_glossary_still_runs(repo: Path, tmp_path: Path, monkeypatch) -> None:
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_policy_block=True)
    cli.glossary_path(repo, SLUG).unlink()
    runner = FakeRunner()
    args = _args(stage="mint", target=str(cli.spec_path(repo, SLUG)))
    assert cli.run_challenge(args, runner=runner, root=repo, now=lambda: NOW) == 0
    assert "glossary:" not in runner.prompts[0]


def test_a_session_that_changes_the_tree_is_untrusted(repo: Path, tmp_path: Path, monkeypatch) -> None:
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_policy_block=True)
    states = iter(["", " M SPEC.md\n"])
    monkeypatch.setattr(cli, "tree_snapshot", lambda root: next(states))
    args = _args(stage="mint", target=str(cli.spec_path(repo, SLUG)))
    assert cli.run_challenge(args, runner=FakeRunner(), root=repo, now=lambda: NOW) == 1
    (run_dir,) = _egm_runs(repo)
    assert _journal(run_dir)[1]["payload"]["tree_changed"] is True


# --- 113.2: the policy block (pyforge.marshal.egm_policy_block) ---------------------------------------


@flag_states("pyforge.marshal.egm_policy_block")
def test_pyforge_marshal_egm_policy_block(flag_provider, tmp_path: Path, monkeypatch) -> None:
    on = flag_provider["pyforge.marshal.egm_policy_block"]
    _flags(tmp_path, monkeypatch, egm_policy_block=on)
    config = cli.challenge_config(_effective())
    assert config.enabled is on
    if not on:
        assert config is core.OFF


def test_policy_block_off_makes_the_verb_refuse(repo: Path, tmp_path: Path, monkeypatch) -> None:
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_policy_block=False)
    with pytest.raises(FlagOff):
        cli.run_challenge(
            _args(stage="mint", target=str(cli.spec_path(repo, SLUG))), runner=FakeRunner(), root=repo, now=lambda: NOW
        )


def test_absent_block_means_off(repo: Path, tmp_path: Path, monkeypatch) -> None:
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_policy_block=True)
    monkeypatch.setattr(cli, "compose_effective", lambda slug: _effective(block=None))
    assert cli.challenge_config(_effective(block=None)) is core.OFF
    assert (
        cli.run_challenge(
            _args(stage="mint", target=str(cli.spec_path(repo, SLUG))), runner=FakeRunner(), root=repo, now=lambda: NOW
        )
        == USAGE
    )


def test_same_model_as_the_station_is_refused_at_render(repo: Path, tmp_path: Path, monkeypatch) -> None:
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_policy_block=True)
    block = {**BLOCK, "model": "composer-2.5-fast"}
    monkeypatch.setattr(cli, "compose_effective", lambda slug: _effective(block=block))
    runner = FakeRunner()
    assert (
        cli.run_challenge(
            _args(stage="mint", target=str(cli.spec_path(repo, SLUG))), runner=runner, root=repo, now=lambda: NOW
        )
        == USAGE
    )
    assert runner.prompts == []


def test_compose_carries_the_block_and_drops_a_malformed_one() -> None:
    assert dict(_effective().challenge.value)["enabled"] is True
    effective, findings = policy.compose(
        project_slug=SLUG, repo_defaults={}, project={"challenge": {"enabled": "yes"}}, flags={}
    )
    assert effective.challenge.value == {} and any(f.code == "MRS-POLICY-002" for f in findings)


def test_a_repo_default_challenge_block_composes_at_its_own_layer() -> None:
    """Story 113.11 AC3 (EGM audit MAR-D-R6): a ``[challenge]`` block at the repo-default layer
    (``_bmad-output/policy-defaults.toml``) composes with ``REPO_DEFAULTS`` provenance. The layer is passed as a
    value, so no file is read; a project block still wins over it."""
    effective, findings = policy.compose(project_slug=SLUG, repo_defaults={"challenge": BLOCK}, project={}, flags={})
    assert effective.challenge.layer is policy.PolicyLayer.REPO_DEFAULTS
    assert not [f for f in findings if f.code == "MRS-POLICY-002"]
    config = core.config_from_block(effective.challenge.value)
    assert config.enabled and config.stages == core.STAGES and config.model == BLOCK["model"]
    effective, _ = policy.compose(
        project_slug=SLUG, repo_defaults={"challenge": BLOCK}, project={"challenge": {"enabled": False}}, flags={}
    )
    assert effective.challenge.layer is policy.PolicyLayer.PROJECT
    assert core.config_from_block(effective.challenge.value).enabled is False


# --- 113.12: each stage names its standard; decompose reads its Spec (CAP-299) ---------------------------


def _chain(repo: Path) -> Path:
    return planning_store.initiative_dir(repo, "guild") / "one-chain-per-station" / cli.CHAIN_STANDARD_NAME


def test_each_stage_names_its_own_default_standard(repo: Path) -> None:
    """Story 113.12 AC1-AC3 (EGM audit MAR-E2, MAR-D-R1): decompose reads the station Spec whose capability
    range its stories claim; drift and rules are unchanged. Marshal Story 139.9 (MARSHL-CAP-310): v7's
    build skill has no story-spec template and v7 retires bmad-spec, so readiness reads its standard from the
    build skill's real folder. Marshal Story 139.12: the Spec is the station's initiative ticket, the chain standard is
    found in the guild initiative through the id map's prefix table, and mint reads the initiative template the PO
    skill ships, each under ``.agents/skills/``."""
    chain, template = _chain(repo), repo / cli.PLAN_STANDARD_RELPATH
    initiative = repo / cli.INITIATIVE_TEMPLATE_RELPATH
    # Marshal Story 141.1 (MARSHL-CAP-313): `bmad-agent-dev` ships no plan template; what a ready plan holds is in
    # its factory contract, so readiness reads that file of the skill BMAD v7.3.0 builds with.
    assert template == repo / ".agents/skills/bmad-agent-dev/references/factory-contract.md"
    assert initiative == repo / ".agents/skills/bmad-agent-po/assets/initiative-template.md"
    ticket = cli.initiative_folder(repo, SLUG) / f"{cli.initiative_folder(repo, SLUG).name}.md"
    assert cli.spec_path(repo, SLUG) == ticket and cli.chain_standard_path(repo) == chain
    assert {stage: cli.default_standards(repo, SLUG, stage) for stage in core.STAGES} == {
        "mint": (initiative, chain),
        "decompose": (chain, ticket),
        "readiness": (template,),
        "drift": (ticket,),
        "rules": (chain,),
    }
    assert all(path.is_file() for stage in core.STAGES for path in cli.default_standards(repo, SLUG, stage))
    assert not hasattr(cli, "SPEC_TEMPLATE_RELPATH") and not hasattr(cli, "STORY_SPEC_TEMPLATE_RELPATH")
    assert not hasattr(cli, "CHAIN_STANDARD_RELPATH") and not hasattr(cli, "RULES_OWNER_OVERRIDES")


def test_each_station_path_comes_from_the_store_and_the_id_map(repo: Path) -> None:
    """Marshal Story 139.12: the glossary sits in the companions folder the station's own prefix row names (marshal's
    ``pyforge-marshal/``, atlas's beside its ticket); the breakdown is the initiative's ``tickets.toml``; a station
    skill is read under ``.agents/skills/`` only; a name that is no station refuses."""
    marshal, atlas = cli.initiative_folder(repo, SLUG), cli.initiative_folder(repo, "pyforge-atlas")
    assert cli.glossary_path(repo, SLUG) == marshal / "pyforge-marshal" / "glossary.md"
    assert cli.glossary_path(repo, "pyforge-atlas") == atlas / "glossary.md"
    assert cli.epics_path(repo, SLUG) == marshal / "tickets" / "tickets.toml"
    assert all(p.is_file() for p in (cli.glossary_path(repo, SLUG), cli.epics_path(repo, SLUG)))
    _write(repo / ".claude/skills/pyforge-atlas/SKILL.md")
    assert cli.station_skill_path(repo, "atlas") is None  # the v6 tree is never read
    skill = _write(repo / cli.SKILLS_ROOT_RELPATH / "pyforge-atlas/active/pyforge-atlas/SKILL.md")
    assert cli.station_skill_path(repo, "atlas") == skill
    with pytest.raises(cli.ChallengeRefused):
        cli.initiative_folder(repo, "guild")  # the guild runs nothing: no station
    (repo / cli.CAPABILITY_ID_MAP_RELPATH).write_text("prefixes: nope\n", encoding="utf-8")
    with pytest.raises(cli.ChallengeRefused, match="capability id map"):
        cli.chain_standard_path(repo)


def test_a_decompose_run_reads_the_station_spec_and_never_the_mint_template(
    repo: Path, tmp_path: Path, monkeypatch
) -> None:
    """Story 113.12 AC1/AC2: the Spec reaches a decompose reviewer as a standard and a mint reviewer reads the
    initiative template and the chain standard; marshal Story 139.9: no reviewer is handed a template v7 does not
    install."""
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_policy_block=True)
    runner = FakeRunner()
    decompose = _args(stage="decompose", target=str(cli.epics_path(repo, SLUG)))
    assert cli.run_challenge(decompose, runner=runner, root=repo, now=lambda: NOW) == 0
    standards = runner.prompts[0].split("standard(s):\n", 1)[1].split("\n\n", 1)[0]
    assert str(cli.spec_path(repo, SLUG)) in standards and "spec-template" not in runner.prompts[0]
    mint = _args(stage="mint", target=str(cli.spec_path(repo, SLUG)))
    assert cli.run_challenge(mint, runner=runner, root=repo, now=lambda: NOW) == 0
    mint_standards = runner.prompts[1].split("standard(s):\n", 1)[1].split("\n\n", 1)[0]
    assert str(_chain(repo)) in mint_standards and str(repo / cli.INITIATIVE_TEMPLATE_RELPATH) in mint_standards
    assert "spec-template" not in runner.prompts[1]


@pytest.mark.parametrize("stage", ["mint", "decompose", "readiness"])
@pytest.mark.parametrize(
    "where",
    ["atlas-ticket", "a-docs-file", "dot-dot-escape"],
)
def test_a_target_outside_the_station_s_initiative_refuses_before_any_spawn(
    stage: str, where: str, repo: Path, tmp_path: Path, monkeypatch, capsys
) -> None:
    """Marshal Story 139.12 Then: mint, decompose and readiness build their context from the --project station's
    initiative folder and refuse a target outside it with the usage code, before any spawn or write."""
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_policy_block=True)
    target = {
        "atlas-ticket": cli.spec_path(repo, "pyforge-atlas"),
        "a-docs-file": _write(repo / "docs/notes.md"),
        "dot-dot-escape": cli.initiative_folder(repo, SLUG) / ".." / cli.initiative_folder(repo, "pyforge-atlas").name,
    }[where]
    runner = FakeRunner()
    assert cli.run_challenge(_args(stage=stage, target=str(target)), runner=runner, root=repo, now=lambda: NOW) == USAGE
    assert runner.prompts == [] and _egm_runs(repo) == []
    assert "is outside it" in capsys.readouterr().err


def test_a_target_inside_the_initiative_runs_each_stage(repo: Path, tmp_path: Path, monkeypatch) -> None:
    """Marshal Story 139.12 When: mint reads the initiative ticket, decompose its ``tickets.toml``, readiness one
    story ticket's plan; rules reads a rules file outside any initiative as before."""
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_policy_block=True)
    runner = FakeRunner()
    for stage, target in (
        ("mint", cli.spec_path(repo, SLUG)),
        ("decompose", cli.epics_path(repo, SLUG)),
        ("readiness", _plan(repo)),
        ("rules", repo / "AGENTS.md"),
    ):
        assert cli.run_challenge(_args(stage=stage, target=str(target)), runner=runner, root=repo, now=lambda: NOW) == 0
        assert f"target:\n{target}" in runner.prompts[-1] or str(target) in runner.prompts[-1]
    assert len(runner.prompts) == 4


def test_a_challenge_block_standard_overrides_the_default(repo: Path) -> None:
    """Story 113.12 Boundary: ``default_standards`` stays a fallback a ``[challenge]`` block overrides."""
    config = core.config_from_block({**BLOCK, "standards": {"decompose": ["docs/other.md"]}})
    context = cli.build_context(repo, SLUG, "decompose", cli.epics_path(repo, SLUG), config)
    assert context.standards == (str(repo / "docs/other.md"),)
    context = cli.build_context(repo, SLUG, "mint", cli.spec_path(repo, SLUG), config)
    assert context.standards == tuple(str(p) for p in cli.default_standards(repo, SLUG, "mint"))


# --- 113.9: the challenger model is a Claude entry of marshal's own catalog -----------------------------

# marshal-policy.toml's catalog shape: every provider declared (compose drops an entry without its prices).
_PRICE = {"input_per_million": 1, "output_per_million": 2}
FLEET_CATALOG = {
    "providers": {
        "cursor": {"models": {"composer-2.5": _PRICE, "composer-2.5-fast": _PRICE}},
        "anthropic": {"models": {"claude-fable-5-1": _PRICE, "claude-sonnet-5-5": _PRICE, "opus-5": _PRICE}},
        "openai": {"models": {"gpt-5.6-terra": _PRICE}},
        "google": {"models": {"gemini-3.7-flash": _PRICE}},
    }
}
FRONTIER_TIERS = {
    **TIERS,
    "frontier": {
        "dev": {"harness": "claude", "model": "claude-fable-5-1"},
        "review": {"harness": "claude", "model": "claude-fable-5-1"},
    },
}


def test_session_models_carry_the_tier_models_the_live_baselines_and_the_launch_model() -> None:
    """Story 113.9, narrowed by Story 113.16: 'session model' is the tier map's models, the [adapter] and
    [adapter.review] baselines a tier can still fall to, and a dispatch's launch model. Every fixture tier sets
    ``dev``, so ``sonnet`` is none; ``medium`` leaves ``review`` unset, so ``opus`` is one."""
    effective = _effective(tiers=FRONTIER_TIERS)
    assert cli.adapter_models(effective) == ["opus"]
    assert cli.session_models(effective) == [
        "composer-2.5-fast",
        "claude-fable-5-1",
        "claude-fable-5-1",
        "opus",
    ]
    assert cli.session_models(effective, launch_model="composer-2.5")[-1] == "composer-2.5"
    assert cli.challenger_aliases() == ("sonnet", "opus", "haiku", "default")


@pytest.mark.parametrize(
    ("model", "reason"),
    [
        ("gemini-3.7-flash", "is catalogued under 'google'"),
        ("gpt-5.6-terra", "is catalogued under 'openai'"),
        ("composer-2.5", "is catalogued under 'cursor'"),
        ("claude-unknown-9", "is not a model_cost_catalog entry"),
    ],
)
def test_a_model_that_is_no_anthropic_catalog_entry_refuses_at_render(
    model: str, reason: str, repo: Path, tmp_path: Path, monkeypatch, capsys
) -> None:
    """Story 113.9 AC1: the challenger runs on the claude profile, so a Gemini, OpenAI or Cursor entry -- or an id
    absent from the catalog -- refuses with the usage code before any spawn."""
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_policy_block=True)
    block = {**BLOCK, "model": model}
    monkeypatch.setattr(cli, "compose_effective", lambda slug: _effective(block, catalog=FLEET_CATALOG))
    assert cli.compose_effective(SLUG).model_cost_catalog.value  # the catalog composed whole
    runner = FakeRunner()
    assert (
        cli.run_challenge(
            _args(stage="mint", target=str(cli.spec_path(repo, SLUG))), runner=runner, root=repo, now=lambda: NOW
        )
        == USAGE
    )
    assert runner.prompts == []
    assert f"[challenge].model {model!r} {reason}" in capsys.readouterr().err


_STAGE = {"harness": "cursor", "model": "composer-2.5-fast"}


@pytest.mark.parametrize(
    ("tiers", "baselines"),
    [
        ({}, ["sonnet", "opus"]),  # no tier map: every session runs on the baselines
        ({"medium": {"review": _STAGE}}, ["sonnet"]),  # a tier leaves dev unset
        ({"medium": {"dev": _STAGE}}, ["opus"]),  # a tier leaves review unset
        ({"medium": {"dev": _STAGE, "review": _STAGE}}, []),  # every stage set: no session falls to a baseline
        ({"heavy": {"dev": _STAGE, "review": _STAGE}, "easy": {"dev": _STAGE}}, ["opus"]),  # one tier is enough
    ],
)
def test_a_baseline_counts_only_while_a_tier_can_fall_to_it(tiers: dict[str, object], baselines: list[str]) -> None:
    """Story 113.16 AC2: an [adapter] or [adapter.review] baseline is a session model only while a stage can run on
    it, so a station whose tiers all set a stage never authors on that stage's baseline."""
    assert cli.adapter_models(_effective(tiers=tiers)) == baselines


def test_a_dispatch_launch_model_still_refuses_a_sonnet_challenger() -> None:
    """Story 113.16 AC3: a Sonnet renders while no session runs on one; a ``sonnet`` launch is the author's model."""
    effective = _effective(catalog=FLEET_CATALOG, tiers=FRONTIER_TIERS)
    config = core.ChallengeConfig(enabled=True, stages=("readiness",), model="claude-sonnet-5-5")
    assert cli.model_refusals(config, slug=SLUG, effective=effective) == []
    assert "own model" in " ".join(cli.model_refusals(config, slug=SLUG, effective=effective, launch_model="sonnet"))


@pytest.mark.parametrize("model", ["claude-fable-5-1", "opus-5"])
def test_a_station_model_or_an_alias_of_one_refuses_at_render(
    model: str, repo: Path, tmp_path: Path, monkeypatch, capsys
) -> None:
    """Story 113.9 AC3: the frontier model, and through its alias the [adapter.review] baseline (``opus``) a tier can
    still fall to, are each the station's own model; ``claude-sonnet-5-5`` renders, since every tier sets ``dev`` and
    no session runs on the [adapter] baseline (Story 113.16)."""
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_policy_block=True)
    for candidate, expected in ((model, USAGE), ("claude-sonnet-5-5", 0)):
        block = {**BLOCK, "model": candidate}
        monkeypatch.setattr(
            cli, "compose_effective", lambda slug, b=block: _effective(b, catalog=FLEET_CATALOG, tiers=FRONTIER_TIERS)
        )
        runner = FakeRunner()
        args = _args(stage="mint", target=str(cli.spec_path(repo, SLUG)))
        assert cli.run_challenge(args, runner=runner, root=repo, now=lambda: NOW) == expected
        if expected == USAGE:
            assert runner.prompts == [] and "own model" in capsys.readouterr().err
        else:
            assert runner.model == "claude-sonnet-5-5"


def test_another_station_reads_marshal_s_catalog(repo: Path, tmp_path: Path, monkeypatch) -> None:
    """Story 113.9 AC2: atlas's own policy declares no catalog; its challenger renders with an Anthropic entry of
    marshal's catalog (operator ruling 2026-11-01)."""
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_policy_block=True)
    composed: list[str] = []

    def compose(slug: str) -> policy.EffectivePolicy:
        composed.append(slug)
        return _effective(slug=slug) if slug == SLUG else _effective(catalog=None, slug=slug)

    monkeypatch.setattr(cli, "compose_effective", compose)
    atlas = "pyforge-atlas"
    assert cli.compose_effective(atlas).model_cost_catalog.value == {}
    runner = FakeRunner()
    args = _args(project=atlas, stage="mint", target=str(cli.spec_path(repo, atlas)))
    assert cli.run_challenge(args, runner=runner, root=repo, now=lambda: NOW) == 0
    assert runner.model == "claude-fable-5-1" and SLUG in composed


def test_dispatch_hook_refuses_the_run_s_launch_model(repo: Path, tmp_path: Path, monkeypatch) -> None:
    """Story 113.9 AC3: in a dispatch, the challenger is never the run's resolved launch model."""
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_policy_block=True, egm_dispatch_readiness=True)
    runner = FakeRunner(findings=0)
    payload, findings = _hook(repo, runner, launch_model="claude-fable-5-1")
    assert runner.prompts == [] and [f.code for f in findings] == ["MRS-DISP-067"]
    assert "refused" in payload["error"] and "own model" in payload["error"]
    payload, findings = _hook(repo, FakeRunner(findings=0), launch_model="composer-2.5")
    assert findings == [] and payload["error"] == ""


# --- 113.3: the dispatch hook (pyforge.marshal.egm_dispatch_readiness) ---------------------------------


def _hook(
    repo: Path,
    runner: FakeRunner,
    effective: policy.EffectivePolicy | None = None,
    *,
    launch_model: str | None = "composer-2.5-fast",
    plan: Path | None = None,
) -> tuple[object, list]:
    from pyforge.marshal.cli.dispatch import _readiness_challenge_before_launch

    findings: list = []
    payload = _readiness_challenge_before_launch(
        repo_root=repo,
        slug=SLUG,
        spec_path=plan or _plan(repo),
        effective_policy=effective or _effective(),
        findings=findings,
        runner=runner,
        launch_model=launch_model,
    )
    return payload, findings


def _egm_runs(repo: Path) -> list[Path]:
    base = repo / "_bmad-output/projects" / SLUG / "implementation-artifacts/egm"
    return sorted(p for p in base.glob("pyforge-marshal-*") if p.is_dir()) if base.is_dir() else []


@flag_states("pyforge.marshal.egm_dispatch_readiness")
def test_pyforge_marshal_egm_dispatch_readiness(flag_provider, repo: Path, tmp_path: Path, monkeypatch) -> None:
    on = flag_provider["pyforge.marshal.egm_dispatch_readiness"]
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_policy_block=True, egm_dispatch_readiness=on)
    spec = _plan(repo)
    before = spec.read_text(encoding="utf-8")
    runner = FakeRunner(findings=1)
    payload, findings = _hook(repo, runner)
    if not on:
        assert payload is None and findings == [] and runner.prompts == [] and _egm_runs(repo) == []
        return
    assert [f.code for f in findings] == ["MRS-DISP-067"]
    assert payload["findings"] == 1 and payload["report"].endswith("report.json")
    (run_dir,) = _egm_runs(repo)
    assert [e["phase"] for e in _journal(run_dir)] == ["intent", "outcome"]
    assert "implementation-readiness" in runner.prompts[0] and "zoom-out" not in runner.prompts[0]
    assert spec.read_text(encoding="utf-8") == before  # report only: no status move


def test_dispatch_hook_refuses_a_plan_outside_the_station_s_initiative(repo: Path, tmp_path: Path, monkeypatch) -> None:
    """Marshal Story 139.12: the readiness hook reads one story ticket's plan in the station's own initiative; another
    station's plan is refused before any spawn, reported as every refusal is (an MRS-DISP-067 WARN)."""
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_policy_block=True, egm_dispatch_readiness=True)
    runner = FakeRunner(findings=0)
    other = _write(cli.initiative_folder(repo, "pyforge-atlas") / "tickets" / "story-z-plan.md", "---\n---\n")
    payload, findings = _hook(repo, runner, plan=other)
    assert runner.prompts == [] and [f.code for f in findings] == ["MRS-DISP-067"]
    assert "is outside it" in payload["error"]


def test_dispatch_hook_writes_nothing_without_a_readiness_stage(repo: Path, tmp_path: Path, monkeypatch) -> None:
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_policy_block=True, egm_dispatch_readiness=True)
    runner = FakeRunner()
    payload, findings = _hook(repo, runner, _effective(block={**BLOCK, "stages": ["mint"]}))
    assert payload is None and findings == [] and runner.prompts == [] and _egm_runs(repo) == []
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_policy_block=False, egm_dispatch_readiness=True)
    assert _hook(repo, runner) == (None, [])


def test_dispatch_hook_is_silent_on_a_clean_review_and_survives_a_refusal(
    repo: Path, tmp_path: Path, monkeypatch
) -> None:
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_policy_block=True, egm_dispatch_readiness=True)
    payload, findings = _hook(repo, FakeRunner(findings=0))
    assert findings == [] and payload["findings"] == 0
    monkeypatch.setenv(cli.PLUGINS_ROOT_ENV, str(tmp_path / "none"))
    payload, findings = _hook(repo, FakeRunner())
    assert [f.code for f in findings] == ["MRS-DISP-067"] and "refused" in payload["error"]


def test_dispatch_hook_reports_an_incomplete_report_as_red(repo: Path, tmp_path: Path, monkeypatch) -> None:
    """Story 113.8: a readiness report that lists no reviewer is unevaluable -- MRS-DISP-067, never clean."""
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_policy_block=True, egm_dispatch_readiness=True)
    payload, findings = _hook(repo, FakeRunner(findings=0, reviewers=[]))
    assert [f.code for f in findings] == ["MRS-DISP-067"]
    assert "unevaluable" in payload["error"] and payload["report"].endswith("report.json")
    assert core.readiness_view(payload)["red"] is True


def test_the_status_view_reads_red_exactly_when_the_hook_raises_mrs_disp_067(
    repo: Path, tmp_path: Path, monkeypatch
) -> None:
    """Story 113.8 (CAP-300): ``marshal status``/``marshal watch`` and the launch hook share one red rule."""
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_policy_block=True, egm_dispatch_readiness=True)
    for runner in (FakeRunner(findings=0), FakeRunner(findings=1), FakeRunner(findings=0, reviewers=[])):
        payload, findings = _hook(repo, runner)
        view = core.readiness_view(payload)
        assert view["red"] is bool(findings)
        assert view.get("code") == (findings[0].code if findings else None)


def test_dispatch_hook_never_raises(repo: Path, tmp_path: Path, monkeypatch) -> None:
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_policy_block=True, egm_dispatch_readiness=True)

    def boom(**_kwargs):
        raise RuntimeError("boom")

    monkeypatch.setattr(cli, "readiness_for_dispatch", boom)
    payload, findings = _hook(repo, FakeRunner())
    assert "boom" in payload["error"] and [f.code for f in findings] == ["MRS-DISP-067"]


# --- 113.4: drift (pyforge.marshal.egm_retro_drift) -------------------------------------------------------


def test_surface_sources_reads_a_plan_s_surface_and_an_entry_s_surface_line() -> None:
    """Marshal Story 139.12: drift reads the ``src/`` paths a plan's ``surface:`` flow list and a converted entry's
    ``**Surface:**`` line name, each once; a path outside ``src/`` is no code to judge."""
    plan = '---\nstatus: done\nsurface: ["src/a.py", "docs/x.md", \'src/b.py\']\n---\n\n# Plan\n'
    entry = "Body.\n\n**Surface:** `src/b.py`, `src/c.py`, `docs/y.md`\n"
    assert core.surface_sources(plan) == ["src/a.py", "src/b.py"]
    assert core.surface_sources(entry) == ["src/b.py", "src/c.py"]
    assert core.surface_sources(plan + entry) == ["src/a.py", "src/b.py", "src/c.py"]
    assert not hasattr(cli, "epic_drift_paths")


@flag_states("pyforge.marshal.egm_retro_drift")
def test_pyforge_marshal_egm_retro_drift(flag_provider, repo: Path, tmp_path: Path, monkeypatch) -> None:
    on = flag_provider["pyforge.marshal.egm_retro_drift"]
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_policy_block=True, egm_retro_drift=on)
    runner = FakeRunner()
    args = _args(stage="drift", epic="7")
    if not on:
        with pytest.raises(FlagOff):
            cli.run_challenge(args, runner=runner, root=repo, now=lambda: NOW)
        return
    assert cli.run_challenge(args, runner=runner, root=repo, now=lambda: NOW) == 0
    target = repo / "_bmad-output/projects" / SLUG / "implementation-artifacts/egm/drift/drift-epic-7.md"
    text = target.read_text(encoding="utf-8")
    # Story 139.12: the epic's tickets from the ticket tree (the plan of 7.1), its entries file, and the src/ paths
    # the plan's surface and the entry's **Surface:** line name
    assert f"- 7.1: {_plan(repo)}" in text and str(cli.epics_path(repo, SLUG).parent) in text
    assert str(repo / "src/pkg/mod.py") in text and str(repo / "src/pkg/other.py") in text and "docs/x.md" not in text
    assert "egm:egm-codebase-details" in runner.prompts[0] and str(cli.spec_path(repo, SLUG)) in runner.prompts[0]


@pytest.mark.parametrize(("epic", "needle"), [("9", "no [[epic]] with id 9"), ("8", "no plan or story file")])
def test_a_drift_epic_the_tree_cannot_read_refuses_before_any_spawn(
    epic: str, needle: str, repo: Path, tmp_path: Path, monkeypatch, capsys
) -> None:
    """Marshal Story 139.12: an epic the initiative's ``tickets.toml`` does not list, or one whose tickets have no
    plan or story file yet, refuses with the usage code."""
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_policy_block=True, egm_retro_drift=True)
    runner = FakeRunner()
    assert cli.run_challenge(_args(stage="drift", epic=epic), runner=runner, root=repo, now=lambda: NOW) == USAGE
    assert runner.prompts == [] and needle in capsys.readouterr().err


# --- 113.5: audit (pyforge.marshal.egm_audit) -----------------------------------------------------------


@flag_states("pyforge.marshal.egm_audit")
def test_pyforge_marshal_egm_audit(flag_provider, repo: Path, tmp_path: Path, monkeypatch, capsys) -> None:
    on = flag_provider["pyforge.marshal.egm_audit"]
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_policy_block=True, egm_audit=on)
    monkeypatch.setattr(cli, "STATIONS", ("marshal", "atlas"))
    runner = FakeRunner(findings=1)
    args = _args(audit=True)
    if not on:
        with pytest.raises(FlagOff):
            cli.run_challenge(args, runner=runner, root=repo, now=lambda: NOW)
        return
    assert cli.run_challenge(args, runner=runner, root=repo, now=lambda: NOW) == 0
    out = json.loads(capsys.readouterr().out)
    audit_dir = Path(out["audit_dir"])
    assert audit_dir.name == "audit-2026-11-01" and out["stations"] == 2
    # 2 repo rules + (mint + decompose) x 2 stations; the stations have no SKILL.md in the fixture
    assert len(runner.prompts) == 6 and out["findings"] == 6
    assert "pyforge-atlas" in (audit_dir / "fleet.md").read_text(encoding="utf-8")
    assert (audit_dir / "pyforge-atlas.md").is_file() and (audit_dir / "pyforge-marshal.md").is_file()
    # resumable: a second sweep re-runs nothing
    assert cli.run_challenge(args, runner=runner, root=repo, now=lambda: NOW) == 0
    assert len(runner.prompts) == 6
    skips = [json.loads(line) for line in (audit_dir / cli.JOURNAL_FILENAME).read_text(encoding="utf-8").splitlines()]
    assert len(skips) == 6 and {e["kind"] for e in skips} == {cli.KIND_AUDIT_SKIP}
    # a corrupt marker is re-run, never a crash
    next(audit_dir.glob("pyforge-atlas.mint.*.json")).write_text("{broken", encoding="utf-8")
    assert cli.run_challenge(args, runner=runner, root=repo, now=lambda: NOW) == 0
    assert len(runner.prompts) == 7
    assert not list((repo / "_bmad-output").rglob("research/*"))  # nothing under planning-artifacts


def test_the_audit_reports_name_every_run_s_dream_choice(repo: Path, tmp_path: Path, monkeypatch, capsys) -> None:
    """Story 113.19 AC4: fleet.md and each station report name the rule that chose each run's Dream entry, fleet.md
    counts the newest runs, and a resumed sweep reports the choice its kept reports ran under."""
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_policy_block=True, egm_audit=True)
    monkeypatch.setattr(cli, "STATIONS", ("marshal", "atlas"))
    runner = FakeRunner(findings=1)
    args = _args(audit=True)
    assert cli.run_challenge(args, runner=runner, root=repo, now=lambda: NOW) == 0
    audit_dir = Path(json.loads(capsys.readouterr().out)["audit_dir"])
    assert cli.run_challenge(args, runner=runner, root=repo, now=lambda: NOW) == 0  # resumed from the markers
    fleet = (audit_dir / "fleet.md").read_text(encoding="utf-8")
    assert "| pyforge-marshal | mint | 1 | 1 | cited |" in fleet
    assert "| pyforge-atlas | decompose | 1 | 1 | newest |" in fleet
    assert "| pyforge-marshal | rules | 1 | 1 | — |" in fleet  # a repo-rules run reads no Dream entry
    assert "2 of 4 runs that read a Dream entry took `newest`" in fleet
    assert "| pyforge-atlas | mint | 1 | 1 | newest |" in (audit_dir / "pyforge-atlas.md").read_text(encoding="utf-8")


def test_a_resumed_sweep_reads_an_old_marker_as_unknown(repo: Path, tmp_path: Path, monkeypatch, capsys) -> None:
    """Story 113.19 review: a marker from before the field read a Dream entry its plan row still names, so the summary
    says ``unknown`` rather than the ``—`` of a run that read none."""
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_policy_block=True, egm_audit=True)
    monkeypatch.setattr(cli, "STATIONS", ("marshal", "atlas"))
    runner = FakeRunner(findings=1)
    args = _args(audit=True)
    assert cli.run_challenge(args, runner=runner, root=repo, now=lambda: NOW) == 0
    audit_dir = Path(json.loads(capsys.readouterr().out)["audit_dir"])
    for marker in audit_dir.glob("*.json"):
        data = json.loads(marker.read_text(encoding="utf-8"))
        data.pop("dream_choice", None)
        marker.write_text(json.dumps(data), encoding="utf-8")
    assert cli.run_challenge(args, runner=runner, root=repo, now=lambda: NOW) == 0
    fleet = (audit_dir / "fleet.md").read_text(encoding="utf-8")
    assert "| pyforge-atlas | mint | 1 | 1 | unknown |" in fleet
    assert "| pyforge-marshal | rules | 1 | 1 | — |" in fleet
    assert "0 of 4 runs that read a Dream entry took `newest`" in fleet


def test_a_partly_errored_audit_is_unevaluable(repo: Path, tmp_path: Path, monkeypatch, capsys) -> None:
    """Story 113.8 (CAP-302): one station's session fails, the rest report -- the sweep exits 1."""
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_policy_block=True, egm_audit=True)
    monkeypatch.setattr(cli, "STATIONS", ("marshal", "atlas"))
    args = _args(audit=True)
    # atlas's epic-range slice is the target of its decompose run alone (Story 113.14)
    failing = FakeRunner(findings=1, fail_on="slices/pyforge-atlas/tickets--")
    assert cli.run_challenge(args, runner=failing, root=repo, now=lambda: NOW) == 1
    out = json.loads(capsys.readouterr().out)
    assert out["stations"] == 2 and len(out["errors"]) == 1 and "pyforge-atlas decompose" in out["errors"][0]
    # the failed station alone re-runs; once it reports, the sweep exits 0
    assert cli.run_challenge(args, runner=FakeRunner(findings=1), root=repo, now=lambda: NOW) == 0
    assert json.loads(capsys.readouterr().out)["errors"] == []


def test_an_incomplete_audit_marker_is_re_run(repo: Path, tmp_path: Path, monkeypatch, capsys) -> None:
    """Story 113.8: a marker that omits a dispatched reviewer (written before the check) never reads as done."""
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_policy_block=True, egm_audit=True)
    monkeypatch.setattr(cli, "STATIONS", ("marshal",))
    runner = FakeRunner(findings=0)
    assert cli.run_challenge(_args(audit=True), runner=runner, root=repo, now=lambda: NOW) == 0
    audit_dir = Path(json.loads(capsys.readouterr().out)["audit_dir"])
    marker = next(audit_dir.glob("pyforge-marshal.mint.*.json"))
    data = json.loads(marker.read_text(encoding="utf-8"))
    marker.write_text(json.dumps({**data, "reviewers": data["reviewers"][:1]}), encoding="utf-8")
    ran = len(runner.prompts)
    assert cli.run_challenge(_args(audit=True), runner=runner, root=repo, now=lambda: NOW) == 0
    assert len(runner.prompts) == ran + 1


# --- 113.6: resolve (pyforge.marshal.egm_resolve_bridge) --------------------------------------------------


def _tree(*roots: Path) -> dict[Path, bytes]:
    """Every file under ``roots`` and its bytes: what resolve may and may not have written."""
    return {path: path.read_bytes() for root in roots for path in sorted(root.rglob("*")) if path.is_file()}


@flag_states("pyforge.marshal.egm_resolve_bridge")
def test_pyforge_marshal_egm_resolve_bridge(flag_provider, repo: Path, tmp_path: Path, monkeypatch, capsys) -> None:
    on = flag_provider["pyforge.marshal.egm_resolve_bridge"]
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_policy_block=True, egm_resolve_bridge=on)
    report = core.ChallengeReport(
        stage="mint",
        target="t",
        reviewers=(),
        project=SLUG,
        spec_workspace=str(cli.initiative_folder(repo, SLUG)),
        findings=(
            core.ReportFinding(id="F1", reviewer="r", severity="high", claim="c1", evidence="e1"),
            core.ReportFinding(id="F2", reviewer="r", severity="low", claim="c2", evidence="e2"),
        ),
    )
    path = _write(tmp_path / "report.json", report.to_json())
    args = _args(challenge_command="resolve", format="text", report=str(path), accept=["F1:yes"], reject=["F2:no"])
    before = _tree(repo)
    if not on:
        with pytest.raises(FlagOff):
            cli.run_challenge(args, root=repo)
        assert _tree(repo) == before and path.read_text(encoding="utf-8") == report.to_json()
        return
    assert cli.run_challenge(args, root=repo) == 0
    written = json.loads(path.read_text(encoding="utf-8"))
    assert {f["id"]: f.get("resolution") for f in written["findings"]} == {"F1": "accepted", "F2": "rejected"}
    assert _tree(repo) == before  # the report is the one file written
    assert "F1 accepted" in capsys.readouterr().out


def test_resolve_writes_the_report_and_no_other_file_and_hands_off_to_the_po(
    repo: Path, tmp_path: Path, monkeypatch, capsys
) -> None:
    """Marshal Story 139.12 Then (CAP-303, operator ruling 2026-12-07 (ap)): an acceptance and a rejection are
    recorded in the report; each accepted finding is printed with the hand-off to ``bmad-agent-po``; no other file
    changes, no memlog is appended and no ``memlog.py`` command is printed."""
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_resolve_bridge=True)
    path = _report_file(tmp_path, spec_workspace=str(cli.initiative_folder(repo, SLUG)))
    expected = core.resolve(
        _report(tmp_path), accept=core.parse_id_notes(["F1:fix it", "F2"]), reject={}, report_path=str(path)
    ).accepted_lines
    before = _tree(repo, tmp_path)
    args = _args(
        challenge_command="resolve",
        format="text",
        report=str(path),
        accept=["F1:fix it", "F2"],
        reject=["F3:out of scope"],
    )
    assert cli.run_challenge(args, root=repo) == 0
    after = _tree(repo, tmp_path)
    assert {p for p in after if after[p] != before.get(p)} == {path} and set(after) == set(before)
    written = json.loads(path.read_text(encoding="utf-8"))
    assert {f["id"]: (f.get("resolution"), f.get("reason")) for f in written["findings"]} == {
        "F1": ("accepted", "fix it"),
        "F2": ("accepted", None),
        "F3": ("rejected", "out of scope"),
    }
    out = capsys.readouterr().out
    assert len(expected) == 2 and all(line in out.splitlines() for line in expected)
    assert f"to {cli.PO_SKILL}" in out and cli.initiative_folder(repo, SLUG).relative_to(repo).as_posix() in out
    assert "memlog" not in out and not list(repo.rglob(".memlog.md"))
    assert not hasattr(cli, "append_memlog") and not hasattr(core, "memlog_command")


def test_resolve_refuses_an_already_resolved_id(repo: Path, tmp_path: Path, monkeypatch) -> None:
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_resolve_bridge=True)
    report = core.ChallengeReport(
        stage="mint",
        target="t",
        reviewers=(),
        spec_workspace=str(cli.initiative_folder(repo, SLUG)),
        findings=(
            core.ReportFinding(id="F1", reviewer="r", severity="low", claim="c", evidence="e", resolution="accepted"),
        ),
    )
    path = _write(tmp_path / "report.json", report.to_json())
    before = path.read_bytes()
    args = _args(challenge_command="resolve", format="text", report=str(path), accept=["F1"], reject=[])
    assert cli.run_challenge(args, root=repo) == USAGE and path.read_bytes() == before


def test_resolve_refuses_an_unknown_id(repo: Path, tmp_path: Path, monkeypatch) -> None:
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_resolve_bridge=True)
    report = core.ChallengeReport(
        stage="mint", target="t", reviewers=(), spec_workspace=str(cli.initiative_folder(repo, SLUG)), findings=()
    )
    path = _write(tmp_path / "report.json", report.to_json())
    args = _args(challenge_command="resolve", format="text", report=str(path), accept=["F9"], reject=[])
    assert cli.run_challenge(args, root=repo) == USAGE


# --- 113.13: resolve acts on the initiative --project names, or a rules report's governor -----------------


def _finding(fid: str, claim: str = "c") -> core.ReportFinding:
    return core.ReportFinding(id=fid, reviewer="egm:egm-zoom-out", severity="high", claim=claim, evidence="e")


def _report(tmp_path: Path) -> core.ChallengeReport:
    return core.parse_report((tmp_path / "report.json").read_text(encoding="utf-8"))


def _report_file(tmp_path: Path, *, stage: str = "mint", spec_workspace: str, owner_override: str = "") -> Path:
    report = core.ChallengeReport(
        stage=stage,
        target="t",
        reviewers=("egm:egm-zoom-out",),
        project=SLUG,
        spec_workspace=spec_workspace,
        owner_override=owner_override,
        findings=(
            _finding("F1", "the CAP's success line is untested"),
            _finding("F2", "it's 'quoted' $HOME"),
            _finding("F3"),
        ),
    )
    return _write(tmp_path / "report.json", report.to_json())


def test_resolve_refuses_a_report_another_project_owns_and_writes_nothing(
    repo: Path, tmp_path: Path, monkeypatch, capsys
) -> None:
    """Story 113.13 AC1: the report never names its own write target."""
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_resolve_bridge=True)
    path = _report_file(tmp_path, spec_workspace=str(cli.initiative_folder(repo, "pyforge-atlas")))
    before = path.read_bytes()
    args = _args(challenge_command="resolve", format="text", report=str(path), accept=["F1"], reject=["F2:no"])
    assert cli.run_challenge(args, root=repo) == USAGE
    captured = capsys.readouterr()
    assert path.read_bytes() == before and captured.out == ""
    assert _initiative("atlas") in captured.err and "nothing was written" in captured.err
    # no --project at all: refused the same way
    no_project = argparse.Namespace(**{k: v for k, v in vars(args).items() if k != "project"})
    assert cli.run_challenge(no_project, root=repo) == USAGE and path.read_bytes() == before


def test_resolve_takes_a_report_written_in_another_checkout(repo: Path, tmp_path: Path, monkeypatch) -> None:
    """Story 113.13 AC2: a report written in another checkout of the repo still names the initiative, by its
    repo-relative parts."""
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_resolve_bridge=True)
    relative = cli.initiative_folder(repo, SLUG).relative_to(repo).as_posix()
    path = _report_file(tmp_path, spec_workspace=f"/elsewhere/checkout/{relative}")
    args = _args(challenge_command="resolve", format="text", report=str(path), accept=["F1:yes"], reject=[])
    assert cli.run_challenge(args, root=repo) == 0
    assert json.loads(path.read_text(encoding="utf-8"))["findings"][0]["resolution"] == "accepted"


@pytest.mark.parametrize(
    ("project", "stage", "owner", "override"),
    [("pyforge-atlas", "mint", "atlas", False), (SLUG, "rules", "scribe", True), (SLUG, "rules", "guild", True)],
)
def test_resolve_on_another_initiative_writes_only_the_report(
    repo: Path, tmp_path: Path, monkeypatch, capsys, project: str, stage: str, owner: str, override: bool
) -> None:
    """Story 113.13 AC3 + AC5, the ticket tree since Story 139.12: another station's initiative, or a rules
    finding's governor (scribe's for AGENTS.md, the guild's for the chain standard), is resolved in the report and
    handed to the PO; no command is printed for any file."""
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_resolve_bridge=True)
    workspace = str(planning_store.initiative_dir(repo, owner))
    path = _report_file(tmp_path, stage=stage, spec_workspace=workspace, owner_override=workspace if override else "")
    before = _tree(repo)
    args = _args(
        challenge_command="resolve",
        format="text",
        project=project,
        report=str(path),
        accept=["F1:fix it"],
        reject=["F3"],
    )
    assert cli.run_challenge(args, root=repo) == 0
    out = capsys.readouterr().out
    assert _tree(repo) == before and "memlog" not in out and "uv run" not in out
    assert f"next: hand the 1 accepted finding(s) above to {cli.PO_SKILL}" in out and _initiative(owner) in out
    written = json.loads(path.read_text(encoding="utf-8"))
    assert written.get("owner_override", "") == (workspace if override else "")


@pytest.mark.parametrize("override", ["", "atlas"])
def test_a_rules_report_names_only_a_governor_the_code_lists(
    repo: Path, tmp_path: Path, monkeypatch, override: str
) -> None:
    """Story 113.13: a rules report's spec_workspace that is neither --project's initiative nor a recorded override
    the code lists (scribe's, the guild's) is refused, whatever the report claims."""
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_resolve_bridge=True)
    claimed = str(planning_store.initiative_dir(repo, override or "scribe"))
    path = _report_file(tmp_path, stage="rules", spec_workspace=claimed, owner_override=claimed if override else "")
    before = path.read_bytes()
    args = _args(challenge_command="resolve", format="text", report=str(path), accept=["F1"], reject=[])
    assert cli.run_challenge(args, root=repo) == USAGE and path.read_bytes() == before


def test_resolve_takes_project_before_or_after_the_subverb() -> None:
    parser = argparse.ArgumentParser()
    cli.add_factory_challenge_subparser(parser.add_subparsers())
    after = parser.parse_args(["challenge", "resolve", "--project", "pyforge-atlas", "--report", "r.json"])
    before = parser.parse_args(["challenge", "--project", "pyforge-atlas", "resolve", "--report", "r.json"])
    assert after.project == before.project == "pyforge-atlas"


def _audit_slices(repo: Path) -> Path:
    return repo / "_bmad-output/projects" / SLUG / "implementation-artifacts/egm/audit-2026-11-01/slices"


def test_audit_plan_gives_each_rules_file_its_governor(repo: Path, monkeypatch) -> None:
    """Story 113.13 AC4, the ticket tree since Story 139.12: AGENTS.md is scribe's initiative, CHAIN-STANDARD.md
    (found in the guild initiative) the guild's; a station skill and every mint and decompose target keep their
    station's initiative."""
    monkeypatch.setattr(cli, "STATIONS", ("marshal", "atlas"))
    _write(repo / cli.SKILLS_ROOT_RELPATH / "pyforge-atlas/SKILL.md")
    plan, gaps = cli.audit_plan(repo, _audit_slices(repo))
    assert gaps == []
    owners = {(run.slug, run.stage, run.target): run.owner for run in plan}
    assert owners[(SLUG, "rules", repo / "AGENTS.md")] == planning_store.initiative_dir(repo, "scribe")
    chain = planning_store.initiative_dir(repo, "guild") / "one-chain-per-station" / cli.CHAIN_STANDARD_NAME
    assert owners[(SLUG, "rules", chain)] == planning_store.initiative_dir(repo, "guild")
    station = {key: owner for key, owner in owners.items() if key[2].name not in ("AGENTS.md", "CHAIN-STANDARD.md")}
    assert len(station) == 5  # atlas's skill + (mint + decompose) x 2
    assert all(owner == cli.initiative_folder(repo, slug) for (slug, _s, _t), owner in station.items())


def test_an_audit_rules_report_records_its_governor(repo: Path, tmp_path: Path, monkeypatch, capsys) -> None:
    """Story 113.13 AC4: the override is recorded on the report; a station's own report carries none."""
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_policy_block=True, egm_audit=True)
    monkeypatch.setattr(cli, "STATIONS", ("marshal",))
    assert cli.run_challenge(_args(audit=True), runner=FakeRunner(findings=1), root=repo, now=lambda: NOW) == 0
    audit_dir = Path(json.loads(capsys.readouterr().out)["audit_dir"])
    agents = json.loads(next(audit_dir.glob(f"{SLUG}.rules.AGENTS.md.json")).read_text(encoding="utf-8"))
    assert agents["spec_workspace"] == agents["owner_override"] == str(planning_store.initiative_dir(repo, "scribe"))
    chain = json.loads(next(audit_dir.glob(f"{SLUG}.rules.CHAIN-STANDARD.md.json")).read_text(encoding="utf-8"))
    assert chain["spec_workspace"] == chain["owner_override"] == str(planning_store.initiative_dir(repo, "guild"))
    mint = json.loads(next(audit_dir.glob(f"{SLUG}.mint.*.json")).read_text(encoding="utf-8"))
    assert mint["spec_workspace"] == str(cli.initiative_folder(repo, SLUG)) and "owner_override" not in mint


# --- 113.14: a challenge run has a ceiling, and --audit a section selector --------------------------------


def _sleeping_claude(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """A ``claude`` that would run for 30 s; the real runner launches it. Returns the file its pid lands in."""
    pidfile = tmp_path / "claude.pid"
    binary = _write(tmp_path / "bin/claude", f"#!/bin/sh\necho $$ > {pidfile}\nexec sleep 30\n")
    binary.chmod(0o755)
    monkeypatch.setattr(harness, "_resolve_binary", lambda profile: str(binary))
    return pidfile


def test_a_timeout_s_block_validates_and_composes() -> None:
    """AC1: ``timeout_s`` is a stage -> seconds map that composes like the block's other keys; a malformed one
    excludes the layer (MRS-POLICY-002)."""
    block = {**BLOCK, "timeout_s": {"readiness": 120, "mint": 900}}
    effective, findings = policy.compose(project_slug=SLUG, repo_defaults={}, project={"challenge": block}, flags={})
    assert not [f for f in findings if f.code == "MRS-POLICY-002"]
    assert dict(effective.challenge.value)["timeout_s"] == {"readiness": 120.0, "mint": 900.0}
    config = core.config_from_block(effective.challenge.value)
    assert (config.timeout_for("readiness"), config.timeout_for("mint"), config.timeout_for("drift")) == (
        120.0,
        900.0,
        3600.0,
    )
    effective, findings = policy.compose(project_slug=SLUG, repo_defaults={"challenge": block}, project={}, flags={})
    assert effective.challenge.layer is policy.PolicyLayer.REPO_DEFAULTS
    assert core.config_from_block(effective.challenge.value).timeout_for("readiness") == 120.0
    effective, findings = policy.compose(
        project_slug=SLUG, repo_defaults={}, project={"challenge": {**BLOCK, "timeout_s": {"mint": 0}}}, flags={}
    )
    assert effective.challenge.value == {} and any(f.code == "MRS-POLICY-002" for f in findings)


@pytest.mark.parametrize(
    ("timeouts", "mint", "readiness"),
    [(None, 3600.0, 600.0), ({"mint": 42, "readiness": 7}, 42.0, 7.0)],
    ids=["the-stage-defaults", "the-block-values"],
)
def test_the_session_ceiling_is_the_block_value_else_the_stage_default(
    timeouts: dict | None, mint: float, readiness: float, repo: Path, tmp_path: Path, monkeypatch
) -> None:
    """AC1: the ad hoc verb and the dispatch hook hand the runner the stage's ceiling."""
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_policy_block=True, egm_dispatch_readiness=True)
    block = {**BLOCK, **({"timeout_s": timeouts} if timeouts else {})}
    monkeypatch.setattr(cli, "compose_effective", lambda slug: _effective(block))
    runner = FakeRunner()
    assert cli.run_challenge(_args(stage="mint", target=str(cli.spec_path(repo, SLUG))), runner=runner, root=repo) == 0
    _hook(repo, runner, _effective(block))
    assert runner.timeouts == [mint, readiness]


def test_a_session_past_its_ceiling_exits_1_with_outcome_error(repo: Path, tmp_path: Path, monkeypatch, capsys) -> None:
    """AC2: the real runner kills a session that outlives its ``timeout_s``; the run is unevaluable, never a hang."""
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_policy_block=True)
    pidfile = _sleeping_claude(tmp_path, monkeypatch)
    monkeypatch.setattr(cli, "compose_effective", lambda slug: _effective({**BLOCK, "timeout_s": {"mint": 1.5}}))
    args = _args(stage="mint", target=str(cli.spec_path(repo, SLUG)))
    started = time.monotonic()
    assert cli.run_challenge(args, root=repo, now=lambda: NOW) == 1
    assert time.monotonic() - started < 20
    out = json.loads(capsys.readouterr().out)
    assert "outlived its 1.5 s ceiling" in out["error"] and out["findings"] == 0
    (run_dir,) = _egm_runs(repo)
    intent, outcome = (entry["payload"] for entry in _journal(run_dir))
    assert intent["timeout_s"] == 1.5
    assert outcome["status"] == "error" and "ceiling" in outcome["error"]
    _assert_killed(pidfile)


def _assert_killed(pidfile: Path, *, grace_s: float = 2.0) -> None:
    """Story 119.1: the fake session writes its pid as its first line, and on a loaded machine the ceiling can kill
    it before that line runs. Wait a bounded time for the file: a session that wrote it must be dead, and one that
    never wrote it was killed before its first line (a survivor would still write it inside the grace)."""
    deadline = time.monotonic() + grace_s
    while time.monotonic() < deadline:
        text = pidfile.read_text(encoding="utf-8").strip() if pidfile.exists() else ""
        if text:
            with pytest.raises(ProcessLookupError):
                os.kill(int(text), 0)
            return
        time.sleep(0.05)


def test_dispatch_hook_reports_a_timed_out_readiness_review_and_proceeds(
    repo: Path, tmp_path: Path, monkeypatch
) -> None:
    """AC2: a readiness session past its ceiling is MRS-DISP-067 on the dispatch, and the hook returns (the
    launch proceeds; ``test_dispatch.py`` pins the launch itself)."""
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_policy_block=True, egm_dispatch_readiness=True)
    _sleeping_claude(tmp_path, monkeypatch)
    effective = _effective({**BLOCK, "timeout_s": {"readiness": 1.5}})
    payload, findings = _hook(repo, harness.ClaudeChallengeRunner(plugins_root=tmp_path / "plugins"), effective)
    assert [f.code for f in findings] == ["MRS-DISP-067"]
    assert "outlived its 1.5 s ceiling" in payload["error"] and payload["report"].endswith("report.json")
    assert core.readiness_view(payload)["red"] is True


def _prompt_path(prompt: str, label: str) -> Path:
    return Path(re.search(rf"{label}: (\S+)", prompt).group(1))


def _epic_files(repo: Path, slug: str, number: int) -> tuple[str, str]:
    """An epic's own file and its entries' ``tickets.toml``, as the kit wrote them."""
    import tomllib

    breakdown = cli.epics_path(repo, slug)
    (table,) = [e for e in tomllib.loads(breakdown.read_text(encoding="utf-8"))["epic"] if e["id"] == number]
    folder = breakdown.parent / table["slug"]
    epic_file = folder / f"{table['slug']}.md"
    entries = folder / "tickets" / "tickets.toml"
    return epic_file.read_text(encoding="utf-8"), entries.read_text(encoding="utf-8") if entries.is_file() else ""


def _assert_epic_slice(repo: Path, slug: str, text: str, number: int, *, absent: tuple[int, ...]) -> None:
    """Marshal Story 139.12: an epic range of a ``tickets.toml`` carries each ``[[epic]]`` table with the epic's file
    and its entries, and no other epic's table."""
    epic_file, entries = _epic_files(repo, slug, number)
    assert f"[[epic]]\nid = {number}\n" in text and epic_file.rstrip("\n") in text and entries.rstrip("\n") in text
    assert not [n for n in absent if f"[[epic]]\nid = {n}\n" in text]


@pytest.mark.parametrize(
    ("stage", "source", "selector", "expected"),
    [
        ("mint", "spec", "MARSHL-CAP-2..MARSHL-CAP-3", MARSHAL_CAPS),
        ("decompose", "epics", "epic:7", None),
        ("mint", "spec", "heading:Constraints", "## Constraints\n\n- **MARSHL-CAP-3 keeps its shape**\n"),
        ("rules", "dream", "heading:2026-10-01 — The second", MARSHAL_ENTRY),
    ],
    ids=["cap-range", "epic-range", "ticket-heading", "dream-heading"],
)
def test_section_slices_the_target_into_a_tier_3_file(
    stage: str, source: str, selector: str, expected: str | None, repo: Path, tmp_path: Path, monkeypatch
) -> None:
    """AC3: ``--section`` cuts exactly the named section of ``--target`` into a Tier-3 file the reviewer receives
    by absolute path. Marshal Story 139.12 Then: a selector written with marshal's prefix (``MARSHL``) cuts the
    requirement lines in its range, and an epic range of the initiative's ``tickets.toml`` the epic with its files."""
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_policy_block=True)
    whole = {"spec": cli.spec_path, "epics": cli.epics_path, "dream": cli.dream_path}[source](repo, SLUG)
    runner = FakeRunner()
    args = _args(stage=stage, target=str(whole), section=selector)
    assert cli.run_challenge(args, runner=runner, root=repo, now=lambda: NOW) == 0
    target = _prompt_path(runner.prompts[0], "target")
    (run_dir,) = _egm_runs(repo)  # the slice lives in the run's own directory, so concurrent runs never collide
    assert target.is_absolute() and target.parent == run_dir / cli.SLICES_DIRNAME and target != whole
    text = target.read_text(encoding="utf-8")
    if expected is None:
        _assert_epic_slice(repo, SLUG, text, 7, absent=(8,))
    else:
        assert text == expected
    assert target.name == f"{whole.stem}--{core.parse_selector(selector).slug}.md"
    if source != "dream":  # a Dream target keeps the whole Dream as its context unless --dream-section cuts it
        assert f"target:\n  - {whole}" not in runner.prompts[0] and f"- target: {whole}\n" not in runner.prompts[0]


def test_a_bare_cap_selector_takes_the_one_prefix_its_initiative_holds(repo: Path, tmp_path: Path, monkeypatch) -> None:
    """Marshal Story 139.12 (operator rulings 2026-12-07 (aj), (be)): atlas's initiative holds one Spec, so a bare
    ``CAP-5`` on its ticket is ``ATLAS-CAP-5``, read from the id map's prefix table."""
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_policy_block=True)
    atlas = "pyforge-atlas"
    runner = FakeRunner()
    args = _args(project=atlas, stage="mint", target=str(cli.spec_path(repo, atlas)), section="CAP-5")
    assert cli.run_challenge(args, runner=runner, root=repo, now=lambda: NOW) == 0
    target = _prompt_path(runner.prompts[0], "target")
    assert target.read_text(encoding="utf-8") == ATLAS_CAPS and target.name.endswith("--ATLAS-CAP-5.md")


def test_dream_section_slices_the_dream_context(repo: Path, tmp_path: Path, monkeypatch) -> None:
    """AC3: ``--dream-section`` hands the reviewers one Dream entry, never the whole Dream."""
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_policy_block=True)
    runner = FakeRunner()
    args = _args(
        stage="mint",
        target=str(cli.spec_path(repo, SLUG)),
        section="MARSHL-CAP-2..MARSHL-CAP-3",
        dream_section="heading:2026-10-01 — The second dream",
    )
    assert cli.run_challenge(args, runner=runner, root=repo, now=lambda: NOW) == 0
    dream = _prompt_path(runner.prompts[0], r"Dream \(read the dated entry the target cites\)")
    (run_dir,) = _egm_runs(repo)
    assert dream.is_absolute() and dream.parent == run_dir / cli.SLICES_DIRNAME
    assert _prompt_path(runner.prompts[0], "target").parent == run_dir / cli.SLICES_DIRNAME
    assert dream.read_text(encoding="utf-8") == MARSHAL_ENTRY
    assert str(cli.dream_path(repo, SLUG)) not in runner.prompts[0]


@pytest.mark.parametrize(
    ("values", "needle"),
    [
        ({"stage": "mint", "target": "SPEC", "section": "MARSHL-CAP-9"}, "MARSHL-CAP-9 defined by no requirement"),
        ({"stage": "mint", "target": "SPEC", "section": "caps 2 to 3"}, "is none of"),
        ({"stage": "mint", "target": "SPEC", "dream_section": "heading:2027"}, "no heading"),
        ({"stage": "mint", "section": "CAP-2"}, "--section slices --target"),
        ({"audit": True, "section": "CAP-2"}, "--audit cuts its own slices"),
        ({"stage": "mint", "target": "SPEC", "section": "CAP-2..CAP-3"}, "which holds MARSHL, CORE, TEST"),
        ({"stage": "mint", "target": "SPEC", "section": "ATLAS-CAP-4"}, "which holds MARSHL, CORE, TEST"),
        ({"stage": "mint", "target": "SPEC", "section": "NOPE-CAP-2"}, "gives no Spec the prefix NOPE"),
        ({"stage": "mint", "target": "SPEC", "section": "MARSHL-CAP-2..CORE-CAP-3"}, "carry one prefix"),
        ({"stage": "decompose", "target": "EPICS", "section": "epic:9"}, "no [[epic]] with id 9"),
    ],
    ids=[
        "names-no-section",
        "malformed",
        "dream-names-no-heading",
        "no-target",
        "with-audit",
        "bare-where-the-initiative-holds-three",
        "another-initiative-s-prefix",
        "a-prefix-the-table-lacks",
        "two-prefixes",
        "an-epic-the-breakdown-lacks",
    ],
)
def test_a_selector_that_cuts_nothing_refuses_before_any_spawn(
    values: dict, needle: str, repo: Path, tmp_path: Path, monkeypatch, capsys
) -> None:
    """Story 113.14; marshal Story 139.12 Then: a capability selector names its Spec's prefix; the bare form refuses,
    naming the prefixes the initiative holds, where it holds more than one; a prefix the table lacks, or another
    initiative's, refuses. Each refusal comes with the usage code, before any spawn and any write."""
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_policy_block=True, egm_audit=True)
    paths = {"SPEC": cli.spec_path(repo, SLUG), "EPICS": cli.epics_path(repo, SLUG)}
    if values.get("target") in paths:
        values = {**values, "target": str(paths[values["target"]])}
    runner = FakeRunner()
    assert cli.run_challenge(_args(**values), runner=runner, root=repo, now=lambda: NOW) == USAGE
    assert runner.prompts == [] and _egm_runs(repo) == [] and needle in capsys.readouterr().err


def test_the_parser_takes_the_two_selectors() -> None:
    parser = argparse.ArgumentParser()
    cli.add_factory_challenge_subparser(parser.add_subparsers())
    args = parser.parse_args(
        ["challenge", "--section", "MARSHL-CAP-298..MARSHL-CAP-303", "--dream-section", "heading:2026-11-01"]
    )
    assert (args.section, args.dream_section) == ("MARSHL-CAP-298..MARSHL-CAP-303", "heading:2026-11-01")


def test_a_slice_is_written_only_under_tier_3(repo: Path) -> None:
    """Story 113.14 Always: a slice outside a station's Tier-3 folder (``planning_store.execution_dir``) is refused."""
    selector = core.parse_selector("MARSHL-CAP-2")
    ticket = cli.spec_path(repo, SLUG)
    with pytest.raises(cli.ChallengeRefused, match="Tier-3"):
        cli.write_slice(repo, ticket, selector, cli.initiative_folder(repo, SLUG) / "slices")
    escape = planning_store.execution_dir(repo, SLUG) / ".." / "elsewhere" / "slices"
    with pytest.raises(cli.ChallengeRefused, match="Tier-3"):  # judged as written: a '..' part never passes
        cli.write_slice(repo, ticket, selector, escape)
    assert not (cli.initiative_folder(repo, SLUG) / "slices").exists()
    tier3 = planning_store.execution_dir(repo, SLUG) / "egm" / "slices"
    assert cli.artifact_dir(repo, SLUG, core.config_from_block(BLOCK)) == tier3.parent
    assert cli.write_slice(repo, ticket, selector, tier3) == tier3 / f"{ticket.stem}--MARSHL-CAP-2.md"


def test_an_artifact_dir_that_leaves_tier_3_is_no_block() -> None:
    """Story 113.14 review: a ``..`` or absolute ``artifact_dir`` excludes the block, so nothing is written there."""
    for artifact_dir in ("implementation-artifacts/../planning-artifacts", "/tmp/egm"):
        effective, findings = policy.compose(
            project_slug=SLUG,
            repo_defaults={},
            project={"challenge": {**BLOCK, "artifact_dir": artifact_dir}},
            flags={},
        )
        assert effective.challenge.value == {} and any(f.code == "MRS-POLICY-002" for f in findings)
    effective, findings = policy.compose(
        project_slug=SLUG, repo_defaults={}, project={"challenge": {**BLOCK, "timeout_s": {"mint": 10**400}}}, flags={}
    )
    assert effective.challenge.value == {} and any(f.code == "MRS-POLICY-002" for f in findings)


def test_an_undecodable_source_is_a_refusal_or_a_gap_never_a_crash(
    repo: Path, tmp_path: Path, monkeypatch, capsys
) -> None:
    """Story 113.14 review: an ad hoc --section on a file that is not UTF-8 refuses with the usage code; in the sweep
    the station gaps (exit 1) and every other station still reviews."""
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_policy_block=True, egm_audit=True)
    bad = cli.initiative_folder(repo, SLUG) / "bad.md"
    bad.write_bytes(b"\xff\xfe not utf-8 \x80\n")
    runner = FakeRunner()
    args = _args(stage="mint", target=str(bad), section="heading:x")
    assert cli.run_challenge(args, runner=runner, root=repo, now=lambda: NOW) == USAGE
    assert runner.prompts == [] and "cannot read" in capsys.readouterr().err
    monkeypatch.setattr(cli, "STATIONS", ("marshal", "atlas"))
    cli.spec_path(repo, "pyforge-atlas").write_bytes(b"\xff\xfe\x80")
    assert cli.run_challenge(_args(audit=True), runner=runner, root=repo, now=lambda: NOW) == 1
    (error,) = json.loads(capsys.readouterr().out)["errors"]
    assert error.startswith(
        f"pyforge-atlas mint and decompose: no slice: cannot read {cli.spec_path(repo, 'pyforge-atlas')}"
    )
    assert len(runner.prompts) == 4  # 2 repo rules + marshal's mint and decompose


def test_the_audit_plan_targets_each_station_s_newest_cap_slice_and_its_epic_range(repo: Path, monkeypatch) -> None:
    """AC4; marshal Story 139.12 Then: per station, mint reviews the newest capability slice of the station's own
    prefix (its provenance read from the id map) and decompose the epic range whose ``covers`` name it (the slice its
    standard), each with the Dream entry the slice cites -- never a whole initiative ticket, ``tickets.toml`` or
    Dream, and no plan."""
    monkeypatch.setattr(cli, "STATIONS", ("marshal", "atlas"))
    slices = _audit_slices(repo)
    plan, gaps = cli.audit_plan(repo, slices)
    assert gaps == []
    station = {(run.slug, run.stage): run for run in plan if run.stage != "rules"}
    assert set(station) == {(s, stage) for s in FIXTURE_SLUGS for stage in ("mint", "decompose")}
    whole = {f(repo, s) for s in FIXTURE_SLUGS for f in (cli.spec_path, cli.epics_path, cli.dream_path)}
    for (slug, stage), run in station.items():
        for path in (run.target, run.dream, *run.standards):
            assert path is not None and path.is_absolute() and path not in whole
        assert run.target.parent == slices / slug and run.dream.parent == slices / slug
    expected = {
        "pyforge-marshal": (MARSHAL_CAPS, 7, (8,), MARSHAL_ENTRY),
        "pyforge-atlas": (ATLAS_CAPS, 3, (2,), ATLAS_ENTRY),
    }
    for slug, (caps, epic, absent, entry) in expected.items():
        mint, decompose = station[(slug, "mint")], station[(slug, "decompose")]
        assert mint.target.read_text(encoding="utf-8") == caps
        _assert_epic_slice(repo, slug, decompose.target.read_text(encoding="utf-8"), epic, absent=absent)
        assert mint.dream == decompose.dream and mint.dream.read_text(encoding="utf-8") == entry
        assert decompose.standards == (_chain(repo), mint.target)
    # marshal's slice cites its Dream entry; atlas's cites none and no entry names CAP-5: the newest, recorded as such
    assert {(slug, run.dream_choice) for (slug, _stage), run in station.items()} == {
        ("pyforge-marshal", core.DREAM_CITED),
        ("pyforge-atlas", core.DREAM_NEWEST),
    }
    assert {run.dream_choice for run in plan if run.stage == "rules"} == {""}
    every_path = [p for run in plan for p in (run.target, run.dream, *run.standards) if p is not None]
    assert not [p for p in every_path if p.name.endswith("-plan.md")]  # no plan


def test_the_newest_slice_reads_the_station_s_own_prefix_only(repo: Path, monkeypatch) -> None:
    """Marshal Story 139.12: marshal's initiative also holds CORE and TEST capabilities; the audit's slice is cut from
    MARSHL's lines alone, and a Spec the id map gives no prefix row is a gap, never a guess."""
    monkeypatch.setattr(cli, "STATIONS", ("marshal",))
    plan, gaps = cli.audit_plan(repo, _audit_slices(repo))
    (mint,) = [run for run in plan if run.stage == "mint"]
    assert gaps == [] and "CORE-CAP" not in mint.target.read_text(encoding="utf-8")
    data = id_map()
    data["prefixes"] = [row for row in data["prefixes"] if row["prefix"] != "MARSHL"]
    (repo / cli.CAPABILITY_ID_MAP_RELPATH).write_text(json.dumps(data), encoding="utf-8")
    _plan_runs, gaps = cli.audit_plan(repo, _audit_slices(repo))
    assert gaps == [
        "pyforge-marshal mint and decompose: no slice: the capability id map gives pyforge-marshal no prefix"
    ]


def _station_skill(repo: Path, slug: str) -> Path:
    return _write(repo / cli.SKILLS_ROOT_RELPATH / slug / "active" / slug / "SKILL.md", f"# {slug}\n")


def test_the_audit_prompts_never_name_a_whole_station_file(repo: Path, tmp_path: Path, monkeypatch, capsys) -> None:
    """AC4: what the reviewers receive -- target, Dream and standards -- carries no whole initiative ticket,
    ``tickets.toml`` or Dream of a station; a station skill's rules run (the skill read under ``.agents/skills/``)
    reads the Dream entry its station's mint run takes."""
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_policy_block=True, egm_audit=True)
    monkeypatch.setattr(cli, "STATIONS", ("marshal", "atlas"))
    skills = {slug: _station_skill(repo, slug) for slug in FIXTURE_SLUGS}
    runner = FakeRunner(findings=0)
    assert cli.run_challenge(_args(audit=True), runner=runner, root=repo, now=lambda: NOW) == 0
    assert len(runner.prompts) == 8  # 2 repo rules + (skill rules + mint + decompose) x 2
    whole = [str(f(repo, s)) for s in FIXTURE_SLUGS for f in (cli.spec_path, cli.epics_path, cli.dream_path)]
    assert not [path for path in whole for prompt in runner.prompts if f"{path}\n" in prompt]
    dream_label = r"Dream \(read the dated entry the target cites\)"
    for slug, skill in skills.items():
        (skill_prompt,) = [prompt for prompt in runner.prompts if f"  - target: {skill}\n" in prompt]
        ticket = cli.spec_path(repo, slug).stem
        (mint_prompt,) = [p for p in runner.prompts if f"slices/{slug}/{ticket}--" in str(_prompt_path(p, "target"))]
        assert _prompt_path(skill_prompt, dream_label) == _prompt_path(mint_prompt, dream_label)


def test_a_station_skill_whose_station_has_no_slice_reads_no_dream(repo: Path, monkeypatch) -> None:
    """Story 113.14 review: with no mint slice to borrow, the skill's rules run takes no Dream, never the whole one."""
    monkeypatch.setattr(cli, "STATIONS", ("atlas",))
    _station_skill(repo, "pyforge-atlas")
    _write(cli.spec_path(repo, "pyforge-atlas"), "# Spec without a CAP\n")
    plan, gaps = cli.audit_plan(repo, _audit_slices(repo))
    (rules,) = [run for run in plan if run.slug == "pyforge-atlas"]
    assert rules.stage == "rules" and rules.dream is None and rules.dream_choice == ""
    assert gaps == [
        f"pyforge-atlas mint and decompose: no slice: {cli.spec_path(repo, 'pyforge-atlas')} defines no ATLAS-CAP "
        "requirement line"
    ]
    runner = FakeRunner(findings=0)
    config = core.config_from_block(BLOCK)
    out = repo / "_bmad-output/projects" / SLUG / "implementation-artifacts/egm/runs"
    cli.run_one(
        root=repo,
        slug=rules.slug,
        stage="rules",
        target=rules.target,
        config=config,
        runner=runner,
        out_dir=out,
        dream=rules.dream,
        owner=rules.owner,
        omit_dream=True,
    )
    assert "Dream" not in runner.prompts[0] and str(cli.dream_path(repo, "pyforge-atlas")) not in runner.prompts[0]


def test_a_station_the_audit_cannot_slice_is_unevaluable(repo: Path, tmp_path: Path, monkeypatch, capsys) -> None:
    """A station whose epics cover no capability of its newest slice has no decompose review: the sweep says so and
    exits 1, never false-green; its mint review still runs."""
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_policy_block=True, egm_audit=True)
    monkeypatch.setattr(cli, "STATIONS", ("marshal", "atlas"))
    older = '[[epic]]\nid = 2\nslug = "epic-older"\ntitle = "older"\ncovers = ["ATLAS-CAP-4"]\n'
    _write(cli.epics_path(repo, "pyforge-atlas"), older)
    runner = FakeRunner(findings=0)
    assert cli.run_challenge(_args(audit=True), runner=runner, root=repo, now=lambda: NOW) == 1
    (error,) = json.loads(capsys.readouterr().out)["errors"]
    assert error.startswith("pyforge-atlas decompose: no slice") and "ATLAS-CAP-5" in error
    assert len(runner.prompts) == 5


def test_an_uncited_slice_takes_the_entry_naming_its_cap_and_journals_the_choice(
    repo: Path, tmp_path: Path, monkeypatch, capsys
) -> None:
    """Story 113.14: ATLAS-CAP-5 cites no Dream entry; the older entry that names ATLAS-CAP-5 beats the newest one, and
    the run's intent records ``dream_choice`` so a reader can tell it from a weak fallback."""
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_policy_block=True, egm_audit=True)
    monkeypatch.setattr(cli, "STATIONS", ("atlas",))
    named = "## 2026-08-01 — Older\n\nThis entry becomes spec-pyforge-atlas:CAP-5.\n"
    _write(cli.dream_path(repo, "pyforge-atlas"), "# Dream\n\n" + named + "\n" + ATLAS_ENTRY)
    plan, gaps = cli.audit_plan(repo, _audit_slices(repo))
    assert gaps == []
    (mint,) = [run for run in plan if run.stage == "mint"]
    assert mint.dream_choice == core.DREAM_NAMES_CAP and mint.dream.read_text(encoding="utf-8") == named
    assert cli.run_challenge(_args(audit=True), runner=FakeRunner(findings=0), root=repo, now=lambda: NOW) == 0
    audit_dir = Path(json.loads(capsys.readouterr().out)["audit_dir"])
    intents = {
        entry["payload"]["stage"]: entry["payload"]
        for run_dir in (audit_dir / "runs").iterdir()
        for entry in _journal(run_dir)
        if entry["phase"] == "intent"
    }
    assert intents["mint"]["dream_choice"] == intents["decompose"]["dream_choice"] == core.DREAM_NAMES_CAP
    assert intents["mint"]["dream"] == str(mint.dream)
    assert "dream_choice" not in intents["rules"]


def test_a_refused_ad_hoc_run_leaves_no_orphan_slices(repo: Path, tmp_path: Path, monkeypatch, capsys) -> None:
    """Story 113.14 review nit: the slices are written into a run folder made before ``run_one``; when ``run_one``
    then refuses (here: the block names a standard that does not exist), that folder is removed."""
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_policy_block=True)
    block = {**BLOCK, "standards": {"mint": ["docs/missing-standard.md"]}}
    monkeypatch.setattr(cli, "compose_effective", lambda slug: _effective(block))
    runner = FakeRunner()
    args = _args(stage="mint", target=str(cli.spec_path(repo, SLUG)), section="MARSHL-CAP-2..MARSHL-CAP-3")
    assert cli.run_challenge(args, runner=runner, root=repo, now=lambda: NOW) == USAGE
    assert runner.prompts == [] and "missing-standard.md does not exist" in capsys.readouterr().err
    assert _egm_runs(repo) == []


def test_a_fallthrough_list_s_models_are_session_models() -> None:
    """Story 113.16 review: a tier stage may be a list of candidates (``core/tier_routing.py``); every one can run."""
    composer = {"harness": "cursor", "model": "composer-2.5-fast"}
    tiers = {"medium": {"dev": [composer, {"harness": "claude", "model": "claude-fable-5-1"}], "review": composer}}
    assert cli.session_models(_effective(tiers=tiers)) == ["composer-2.5-fast", "claude-fable-5-1", "composer-2.5-fast"]


def test_a_dropped_launch_model_refuses_the_readiness_review(repo: Path, tmp_path: Path, monkeypatch) -> None:
    """Story 113.16 review: with a tier map, no launch model means ``MRS-DISP-043`` dropped the run's override, so the
    session runs on the harness's own default and the challenger cannot be shown to differ; the dispatch proceeds."""
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_policy_block=True, egm_dispatch_readiness=True)
    runner = FakeRunner(findings=0)
    payload, findings = _hook(repo, runner, launch_model=None)
    assert runner.prompts == []
    assert "harness's own default" in str(payload["error"])
    assert [finding.code for finding in findings] == ["MRS-DISP-067"]


def test_loop_models_are_what_loop_renders() -> None:
    """Story 113.17: bmad-loop has no Cursor adapter, so loop drops a Cursor tier's model and runs on the [adapter]
    baselines whatever the tier map says; a Claude tier's model renders; a run with no declared difficulty is the
    baselines. ``triage`` authors nothing the challenger reads."""
    effective = _effective(catalog=FLEET_CATALOG, tiers=FRONTIER_TIERS)
    assert sorted(cli.loop_models(effective)) == ["claude-fable-5-1", "opus", "sonnet"]
    assert sorted(cli.loop_models(_effective(catalog=None, tiers=FRONTIER_TIERS))) == [
        "claude-fable-5-1",
        "opus",
        "sonnet",
    ]
    assert sorted(cli.loop_models(_effective(catalog=FLEET_CATALOG, tiers={}))) == ["opus", "sonnet"]


def test_drift_refuses_a_model_a_loop_session_can_run_on(repo: Path, tmp_path: Path, monkeypatch, capsys) -> None:
    """Story 113.17: drift reads an epic's code, which a loop session may have written on the [adapter] baseline, so a
    Sonnet refuses there before any spawn. Every other stage reads what no loop session authors, so it renders."""
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_policy_block=True, egm_retro_drift=True)
    block = {**BLOCK, "model": "claude-sonnet-5-5"}
    monkeypatch.setattr(
        cli, "compose_effective", lambda slug: _effective(block, catalog=FLEET_CATALOG, tiers=FRONTIER_TIERS)
    )
    runner = FakeRunner()
    assert cli.run_challenge(_args(stage="drift", epic="7"), runner=runner, root=repo, now=lambda: NOW) == USAGE
    assert runner.prompts == []
    assert "a marshal factory loop session on sonnet" in capsys.readouterr().err
    args = _args(stage="mint", target=str(cli.spec_path(repo, SLUG)))
    assert cli.run_challenge(args, runner=runner, root=repo, now=lambda: NOW) == 0
    assert runner.model == "claude-sonnet-5-5"


def test_a_loop_policy_that_cannot_render_refuses_drift(monkeypatch) -> None:
    """Story 113.17 review: loop can still run on the policy file on disk after a render fails, so a failed render
    refuses ``drift`` and is never read as no model."""
    effective = _effective(catalog=FLEET_CATALOG, tiers=FRONTIER_TIERS)
    config = core.ChallengeConfig(enabled=True, stages=("drift",), model="claude-opus-9")

    def broken(*_args: object, **_kwargs: object) -> str:
        raise ValueError("max_dev_attempts is 0")

    monkeypatch.setattr(cli, "render_policy_toml", broken)
    reasons = cli.model_refusals(config, slug=SLUG, effective=effective, stage="drift")
    assert any("cannot read what marshal factory loop renders" in reason for reason in reasons)


def test_resolve_in_json_prints_one_object_of_what_its_text_prints(
    repo: Path, tmp_path: Path, monkeypatch, capsys
) -> None:
    """steward Story 22.6: ``resolve --format json`` prints the accepted lines, the counts, the report written and the
    workspace handed to the PO as one object; the report is written exactly as in text."""
    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_resolve_bridge=True)
    path = _report_file(tmp_path, spec_workspace=str(cli.initiative_folder(repo, SLUG)))
    expected = core.resolve(
        _report(tmp_path), accept=core.parse_id_notes(["F1:fix it"]), reject={}, report_path=str(path)
    ).accepted_lines
    args = _args(challenge_command="resolve", report=str(path), accept=["F1:fix it"], reject=["F3:out of scope"])
    assert cli.run_challenge(args, root=repo) == 0
    payload = json.loads(capsys.readouterr().out)
    written = json.loads(path.read_text(encoding="utf-8"))
    assert {f["id"]: f.get("resolution") for f in written["findings"]}["F1"] == "accepted"
    assert {f["id"]: f.get("resolution") for f in written["findings"]}["F3"] == "rejected"
    assert payload == {
        "accepted": list(expected),
        "accepted_count": 1,
        "rejected_count": 1,
        "report": str(path),
        "handoff": {"skill": cli.PO_SKILL, "workspace": cli.initiative_folder(repo, SLUG).relative_to(repo).as_posix()},
    }


@pytest.mark.parametrize("spelling", [["--format", "json"], ["--json"]])
def test_resolve_takes_both_json_spellings_before_or_after_the_subverb(spelling: list[str]) -> None:
    from pyforge.core.cli_output import align_json_options

    parser = argparse.ArgumentParser()
    cli.add_factory_challenge_subparser(parser.add_subparsers())
    align_json_options(parser)
    after = parser.parse_args(["challenge", "resolve", "--report", "r.json", *spelling])
    before = parser.parse_args(["challenge", *spelling, "resolve", "--report", "r.json"])
    plain = parser.parse_args(["challenge", "resolve", "--report", "r.json"])
    assert after.format == before.format == "json"
    assert plain.format == "text"


def test_resolve_with_neither_flag_prints_its_text_exactly(repo: Path, tmp_path: Path, monkeypatch, capsys) -> None:
    """steward Story 22.6: through the real parser, resolve's default output is the text it printed before."""
    from pyforge.core.cli_output import align_json_options

    _flags(tmp_path, monkeypatch, egm_challenge=True, egm_resolve_bridge=True)
    path = _report_file(tmp_path, spec_workspace=str(cli.initiative_folder(repo, SLUG)))
    expected = core.resolve(
        _report(tmp_path), accept=core.parse_id_notes(["F1:fix it"]), reject={}, report_path=str(path)
    ).accepted_lines
    parser = argparse.ArgumentParser()
    cli.add_factory_challenge_subparser(parser.add_subparsers())
    align_json_options(parser)
    args = parser.parse_args(
        ["challenge", "resolve", "--project", SLUG, "--report", str(path), "--accept", "F1:fix it", "--reject", "F3:no"]
    )
    assert cli.run_challenge(args, root=repo) == 0
    workspace = cli.initiative_folder(repo, SLUG).relative_to(repo).as_posix()
    assert capsys.readouterr().out == "".join(f"{line}\n" for line in expected) + (
        "resolved: 1 accepted, 1 rejected; the report is the one file written\n"
        f"next: hand the 1 accepted finding(s) above to {cli.PO_SKILL}, which changes the tickets of {workspace}\n"
    )
