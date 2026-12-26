"""Epic 113 (CAP-298..CAP-303): the EGM challenger's pure core."""

from __future__ import annotations

import json

import pytest

from pyforge.marshal.core import challenge as core

CATALOG = {"providers": {"anthropic": {"models": {"claude-fable-5-1": {}, "sonnet-5": {}}}}}


def _config(**overrides: object) -> core.ChallengeConfig:
    values: dict[str, object] = {"enabled": True, "stages": core.STAGES, "model": "claude-fable-5-1"}
    values.update(overrides)
    return core.ChallengeConfig(**values)  # type: ignore[arg-type]


def test_absent_or_empty_block_is_off() -> None:
    assert core.config_from_block(None) is core.OFF
    assert core.config_from_block({}) is core.OFF
    assert not core.OFF.stage_on("mint")


def test_enabled_false_turns_every_stage_off() -> None:
    config = core.config_from_block({"enabled": False, "stages": ["mint"], "model": "m"})
    assert not config.stage_on("mint")


def test_valid_block_round_trips() -> None:
    block = {
        "enabled": True,
        "stages": ["mint", "readiness"],
        "reviewers": {"readiness": ["implementation-readiness"]},
        "model": "claude-fable-5-1",
        "standards": {"mint": ["docs/x.md"]},
        "artifact_dir": "implementation-artifacts/egm",
        "plugin_version": "0.1.0",
        "timeout_s": {"readiness": 120, "mint": 900.5},
    }
    validated = core.valid_challenge_block(block)
    assert validated is not None
    config = core.config_from_block(validated)
    assert config.stage_on("readiness") and not config.stage_on("drift")
    assert config.reviewers_for("readiness") == ("implementation-readiness",)
    assert config.reviewers_for("mint") == core.DEFAULT_REVIEWERS["mint"]
    # Story 113.14: the block's ceiling, else the per-stage default (readiness short).
    assert config.timeout_for("readiness") == 120.0 and config.timeout_for("mint") == 900.5
    assert config.timeout_for("rules") == core.STAGE_TIMEOUT_S == 3600.0
    assert core.OFF.timeout_for("readiness") == core.READINESS_TIMEOUT_S == 600.0


@pytest.mark.parametrize(
    "block",
    [
        {"enabled": "yes"},
        {"stages": ["mint", "nope"]},
        {"stages": "mint"},
        {"reviewers": {"nope": ["design"]}},
        {"model": ""},
        {"unknown": 1},
        "not a table",
        {"timeout_s": 600},
        {"timeout_s": {"nope": 60}},
        {"timeout_s": {"mint": 0}},
        {"timeout_s": {"mint": -5}},
        {"timeout_s": {"mint": True}},
        {"timeout_s": {"mint": "60"}},
        {"timeout_s": {"mint": float("inf")}},
        {"timeout_s": {"mint": float("nan")}},
        {"timeout_s": {"mint": 10**400}},  # past float range: excluded, never an OverflowError
        {"artifact_dir": "implementation-artifacts/../sibling"},
        {"artifact_dir": "/tmp/egm"},
    ],
)
def test_malformed_block_is_excluded(block: object) -> None:
    assert core.valid_challenge_block(block) is None


def test_render_refuses_the_session_model() -> None:
    reasons = core.render_refusals(_config(), session_models=["claude-fable-5-1"], model_cost_catalog=CATALOG)
    assert any("own model" in r for r in reasons)


def test_render_refuses_a_model_outside_the_catalog() -> None:
    reasons = core.render_refusals(_config(model="gpt-x"), session_models=[], model_cost_catalog=CATALOG)
    assert any("model_cost_catalog" in r for r in reasons)


def test_render_refuses_structure_and_style_personas_and_egm_standards() -> None:
    config = _config(
        reviewers={"mint": ("structural", "style")},
        standards={"mint": ("/x/egm/resources/document_standards/design.md",)},
    )
    reasons = " ".join(core.render_refusals(config, session_models=["composer-2.5-fast"], model_cost_catalog=CATALOG))
    assert "structure and style personas" in reasons
    assert "document_standards" in reasons


def test_render_passes_a_clean_block() -> None:
    assert core.render_refusals(_config(), session_models=["composer-2.5-fast"], model_cost_catalog=CATALOG) == []


# Story 113.9: marshal's catalog shape, every provider declared (marshal-policy.toml's model_cost_catalog).
FLEET_CATALOG = {
    "providers": {
        "cursor": {"models": {"composer-2.5": {}, "composer-2.5-fast": {}}},
        "anthropic": {"models": {"sonnet-5": {}, "claude-fable-5-1": {}, "opus-5": {}}},
        "openai": {"models": {"gpt-5.6-terra": {}}},
        "google": {"models": {"gemini-3.7-flash": {}}},
    }
}
ALIASES = ("sonnet", "opus", "haiku", "default")


@pytest.mark.parametrize(
    ("model", "provider"),
    [("gemini-3.7-flash", "google"), ("gpt-5.6-terra", "openai"), ("composer-2.5-fast", "cursor")],
)
def test_render_refuses_a_catalog_entry_of_another_provider(model: str, provider: str) -> None:
    """Story 113.9 AC1: the claude profile passes the id verbatim to ``claude --model``."""
    reasons = core.render_refusals(_config(model=model), session_models=[], model_cost_catalog=FLEET_CATALOG)
    assert reasons == [
        f"[challenge].model {model!r} is catalogued under {provider!r}; the challenger runs on "
        "the claude profile and takes only an 'anthropic' entry"
    ]


def test_render_refuses_an_id_absent_from_the_catalog_and_an_alias() -> None:
    for model in ("claude-unknown-9", "sonnet"):
        reasons = core.render_refusals(
            _config(model=model), session_models=[], model_cost_catalog=FLEET_CATALOG, aliases=ALIASES
        )
        assert reasons == [f"[challenge].model {model!r} is not a model_cost_catalog entry"]


def test_render_passes_an_anthropic_catalog_entry() -> None:
    for model in ("sonnet-5", "claude-fable-5-1", "opus-5"):
        config = _config(model=model)
        assert core.render_refusals(config, session_models=[], model_cost_catalog=FLEET_CATALOG, aliases=ALIASES) == []


@pytest.mark.parametrize(
    ("challenger", "station", "same"),
    [
        ("sonnet-5", "sonnet", True),  # the station runs the alias of the challenger's family
        ("sonnet", "claude-sonnet-4-5", True),  # the challenger names the alias of the station's family
        ("opus-5", "opus", True),
        ("claude-fable-5-1", "claude-fable-5-1", True),
        ("sonnet-5", "claude-sonnet-4-5", False),  # two pinned ids of one family are two models
        ("claude-fable-5-1", "sonnet", False),
        ("opus-5", "sonnet", False),
        ("sonnet-5", "default", False),  # the account default names no family
    ],
)
def test_same_model_normalises_aliases(challenger: str, station: str, same: bool) -> None:
    assert core.same_model(challenger, station, aliases=ALIASES) is same


def test_render_refuses_an_alias_of_a_station_model() -> None:
    """Story 113.9 AC3: an alias that normalises to a station model is the station model."""
    reasons = core.render_refusals(
        _config(model="opus-5"),
        session_models=["composer-2.5", "opus"],
        model_cost_catalog=FLEET_CATALOG,
        aliases=ALIASES,
    )
    assert reasons == [
        "[challenge].model 'opus-5' is the dispatching session's own model (opus); "
        "the challenger must be a different model"
    ]
    assert (
        core.render_refusals(
            _config(model="opus-5"),
            session_models=["composer-2.5", "sonnet"],
            model_cost_catalog=FLEET_CATALOG,
            aliases=ALIASES,
        )
        == []
    )


def _context(**overrides: object) -> core.ChallengeContext:
    values: dict[str, object] = {
        "target": "/repo/ticket.md",
        "glossary": "/repo/glossary.md",
        "dream": "/repo/docs/dreams/pyforge-marshal.md",
        "standards": ("/repo/CHAIN-STANDARD.md",),
    }
    values.update(overrides)
    return core.ChallengeContext(**values)  # type: ignore[arg-type]


def test_context_rule_allows_agents_md_only_as_a_target() -> None:
    assert core.context_violations(_context(target="/repo/AGENTS.md")) == []
    assert core.context_violations(_context(standards=("/repo/AGENTS.md",)))
    assert core.context_violations(_context(glossary="/repo/specs/x/.memlog.md"))
    assert core.context_violations(_context(dream="/repo/CLAUDE.md"))


def test_context_rule_refuses_urls_and_relative_paths() -> None:
    assert core.context_violations(_context(standards=("https://example.com/x.md",)))
    assert core.context_violations(_context(target="relative/ticket.md"))


def test_prompt_names_agents_and_paths_and_no_skill_tool() -> None:
    prompt = core.render_prompt(
        stage="mint", personas=("zoom-out", "design"), context=_context(), report_path="/out/report.json"
    )
    assert "`egm:egm-zoom-out`" in prompt and "`egm:egm-design`" in prompt
    assert "/repo/glossary.md" in prompt and "/out/report.json" in prompt
    assert "Do not use the Skill tool" in prompt
    assert "AGENTS.md" not in prompt


def test_prompt_states_the_persona_to_severity_map() -> None:
    """EGM sample S20 (CAP-298): the personas rate Blocker, Major or Nit; the prompt maps each to a report severity."""
    prompt = core.render_prompt(stage="mint", personas=("zoom-out",), context=_context(), report_path="/out/r.json")
    assert core.PERSONA_SEVERITY == {"Blocker": "high", "Major": "medium", "Nit": "low"}
    assert set(core.PERSONA_SEVERITY.values()) == set(core.SEVERITIES)
    assert "Blocker -> high, Major -> medium, Nit -> low" in prompt


def _report(findings: list[dict[str, object]] | None = None) -> str:
    return json.dumps(
        {
            "stage": "mint",
            "target": "/repo/ticket.md",
            "reviewers": ["egm:egm-zoom-out"],
            "findings": findings
            if findings is not None
            else [
                {"id": "F1", "reviewer": "egm:egm-zoom-out", "severity": "high", "claim": "c1", "evidence": "e1"},
                {"id": "F2", "reviewer": "egm:egm-zoom-out", "severity": "low", "claim": "c2", "evidence": "e2"},
            ],
        }
    )


def test_parse_report_reads_findings() -> None:
    report = core.parse_report(_report())
    assert [f.id for f in report.findings] == ["F1", "F2"]


@pytest.mark.parametrize(
    "text",
    [
        "not json",
        json.dumps({"stage": "nope", "findings": []}),
        json.dumps({"stage": "mint"}),
        _report([{"id": "F1", "severity": "urgent"}]),
        _report([{"id": "F1", "severity": "low"}, {"id": "F1", "severity": "low"}]),
    ],
)
def test_parse_report_refuses_a_malformed_report(text: str) -> None:
    with pytest.raises(core.ReportError):
        core.parse_report(text)


def test_resolve_prints_a_line_for_accepted_and_reasons_for_rejected() -> None:
    """Marshal Story 139.12 (CAP-303): an accepted finding is a printed line for the PO, never a memlog line."""
    report = core.parse_report(_report())
    resolution = core.resolve(
        report, accept={"F1": "fix the CAP"}, reject={"F2": "out of scope"}, report_path="/r.json"
    )
    assert len(resolution.accepted_lines) == 1 and "F1 accepted" in resolution.accepted_lines[0]
    assert not hasattr(resolution, "memlog_lines") and not hasattr(core, "memlog_command")
    by_id = {f.id: f for f in resolution.report.findings}
    assert by_id["F1"].resolution == "accepted"
    assert (by_id["F2"].resolution, by_id["F2"].reason) == ("rejected", "out of scope")


def test_resolve_refuses_unknown_and_double_ids() -> None:
    report = core.parse_report(_report())
    with pytest.raises(core.ReportError):
        core.resolve(report, accept={"F9": ""}, reject={}, report_path="/r.json")
    with pytest.raises(core.ReportError):
        core.resolve(report, accept={"F1": ""}, reject={"F1": ""}, report_path="/r.json")


def test_parse_id_notes() -> None:
    assert core.parse_id_notes(["F1", "F2: reason: with colon"]) == {"F1": "", "F2": "reason: with colon"}
    with pytest.raises(core.ReportError):
        core.parse_id_notes([":x"])


def test_fleet_summary_counts_and_lists_highs() -> None:
    summary = core.fleet_summary({"pyforge-atlas": [core.parse_report(_report())]})
    assert "| pyforge-atlas | mint | 2 | 1 |" in summary
    assert "pyforge-atlas / mint / F1" in summary


def _run(stage: str, choice: str) -> core.ChallengeReport:
    report = core.ChallengeReport(stage=stage, target="/repo/x.md", reviewers=("r",), findings=())
    return core.with_provenance(report, project="pyforge-atlas", spec_workspace="/w", dream_choice=choice)


def test_the_fleet_summary_names_each_run_s_dream_choice_and_counts_the_newest() -> None:
    """Story 113.19 AC4: a reader sees which rule chose each run's Dream entry, and how many runs took the weak one;
    a run that read no Dream entry shows none and does not count."""
    summary = core.fleet_summary(
        {
            "pyforge-atlas": [_run("rules", core.DREAM_NEWEST), _run("mint", core.DREAM_NEWEST)],
            "pyforge-doctor": [_run("mint", core.DREAM_CITED), _run("decompose", core.DREAM_NAMES_CAP)],
            "pyforge-marshal": [_run("rules", "")],
        }
    )
    assert "| Station | Stage | Findings | High | Dream choice |" in summary
    assert "| pyforge-atlas | mint | 0 | 0 | newest |" in summary
    assert "| pyforge-doctor | mint | 0 | 0 | cited |" in summary
    assert "| pyforge-doctor | decompose | 0 | 0 | names-cap |" in summary
    assert "| pyforge-marshal | rules | 0 | 0 | — |" in summary
    assert "2 of 4 runs that read a Dream entry took `newest`" in summary


def test_a_report_keeps_its_dream_choice_across_the_marker() -> None:
    """Story 113.19: the choice is the run's fact, so a resumed sweep reports the rule its kept report really ran under."""
    report = _run("mint", core.DREAM_NEWEST)
    assert core.parse_report(report.to_json()).dream_choice == core.DREAM_NEWEST
    assert "dream_choice" not in _run("mint", "").to_json()
    assert core.parse_report(_run("mint", "").to_json()).dream_choice == ""


def test_a_kept_report_with_no_recorded_rule_counts_and_says_so() -> None:
    """Story 113.19 review: an old marker read a Dream entry too, so it stays in the denominator and is not ``—``."""
    summary = core.fleet_summary(
        {"pyforge-atlas": [_run("mint", core.DREAM_UNKNOWN), _run("decompose", core.DREAM_NEWEST)]}
    )
    assert "| pyforge-atlas | mint | 0 | 0 | unknown |" in summary
    assert "1 of 2 runs that read a Dream entry took `newest`" in summary
    assert "1 kept report recorded no rule" in summary


def test_a_summary_with_no_recorded_choice_makes_no_count() -> None:
    assert "took `newest`" not in core.fleet_summary({"pyforge-atlas": [_run("rules", "")]})


def test_context_rule_keeps_the_memory_index_out() -> None:
    assert core.context_violations(_context(standards=("/repo/.agents/memory/MEMORY.md",)))
    assert core.context_violations(_context(standards=("/repo/.agents/memory/feedback/x.md",)))


def test_an_empty_catalog_refuses_the_model() -> None:
    assert core.render_refusals(_config(), session_models=[], model_cost_catalog={})


def test_adapter_isolation_reads_the_frontmatter() -> None:
    good = "---\nname: egm-zoom-out\ntools: [Read, Grep, Glob]\nomitClaudeMd: true\n---\n"
    assert core.adapter_isolation_violations("zoom-out", good) == []
    assert core.adapter_isolation_violations("zoom-out", good.replace("omitClaudeMd: true", "omitClaudeMd: false"))
    assert core.adapter_isolation_violations("zoom-out", good.replace("Glob]", "Glob, Write]"))
    assert core.adapter_isolation_violations("design", good)  # wrong agent for the persona


def test_installed_version_must_be_exactly_the_pin() -> None:
    ok = {"plugins": {"egm@egm": [{"version": "0.1.0"}]}}
    assert core.installed_version_refusal(ok, "egm@egm", "0.1.0") is None
    assert core.installed_version_refusal({"plugins": {}}, "egm@egm", "0.1.0")
    two = {"plugins": {"egm@egm": [{"version": "0.1.0"}, {"version": "0.2.0"}]}}
    assert core.installed_version_refusal(two, "egm@egm", "0.1.0")


# --- Story 113.8 (CAP-298, CAP-300): a review that did not fully run is unevaluable; readiness on screen ---------


def _parsed(*, stage: str = "mint", reviewers: list[str] | None = None) -> core.ChallengeReport:
    data = json.loads(_report())
    data["stage"] = stage
    if reviewers is not None:
        data["reviewers"] = reviewers
    return core.parse_report(json.dumps(data))


MINT_AGENTS = [core.agent_type(p) for p in core.DEFAULT_REVIEWERS["mint"]]


def test_a_report_naming_every_dispatched_reviewer_and_the_stage_is_evaluable() -> None:
    report = _parsed(reviewers=MINT_AGENTS)
    assert core.unevaluable_reason(report, stage="mint", personas=core.DEFAULT_REVIEWERS["mint"]) is None
    # order and surrounding whitespace do not matter; an extra name does not either
    shuffled = _parsed(reviewers=[" egm:egm-comprehension ", *MINT_AGENTS[:2], "egm:egm-extra"])
    assert core.unevaluable_reason(shuffled, stage="mint", personas=core.DEFAULT_REVIEWERS["mint"]) is None


def test_a_report_that_omits_a_dispatched_reviewer_is_unevaluable() -> None:
    report = _parsed(reviewers=MINT_AGENTS[:2])
    reason = core.unevaluable_reason(report, stage="mint", personas=core.DEFAULT_REVIEWERS["mint"])
    assert reason is not None and "egm:egm-comprehension" in reason and "egm:egm-zoom-out" not in reason


@pytest.mark.parametrize("reviewers", [[], [""], ["  "]])
def test_a_report_with_no_reviewers_is_unevaluable_even_with_no_findings(reviewers: list[str]) -> None:
    data = json.loads(_report([]))
    data["reviewers"] = reviewers
    report = core.parse_report(json.dumps(data))
    assert core.unevaluable_reason(report, stage="mint", personas=core.DEFAULT_REVIEWERS["mint"]) == (
        "report lists no reviewers"
    )


def test_a_report_for_another_stage_is_unevaluable() -> None:
    report = _parsed(stage="decompose", reviewers=MINT_AGENTS)
    reason = core.unevaluable_reason(report, stage="mint", personas=core.DEFAULT_REVIEWERS["mint"])
    assert reason == "report stage 'decompose' is not the requested 'mint'"


def test_readiness_view_clean_red_and_error() -> None:
    clean = core.readiness_view({"report": "/r.json", "findings": 0, "high": 0, "error": ""})
    assert clean == {"report": "/r.json", "findings": 0, "high": 0, "error": "", "red": False}
    assert core.readiness_text(clean) == "clean, report /r.json"
    red = core.readiness_view({"report": "/r.json", "findings": 2, "high": 1, "error": ""})
    assert red["red"] is True and red["code"] == core.READINESS_RED_CODE == "MRS-DISP-067"
    assert core.readiness_text(red) == "red MRS-DISP-067: 2 finding(s), 1 high; report /r.json"
    # the launch hook's own failure payload carries only an error
    failed = core.readiness_view({"error": "readiness challenge failed:\n boom"})
    assert failed["red"] is True and failed["report"] == "" and failed["findings"] == 0
    assert core.readiness_text(failed) == "red MRS-DISP-067: readiness challenge failed: boom; report (none)"
    # idempotent, and junk counts never fabricate a red
    assert core.readiness_view(red) == red
    assert core.readiness_view({"findings": "3", "high": True})["red"] is False


# --- Story 113.14: the section selector --------------------------------------------------------------

# Marshal Story 139.12: a capability is a requirement line of an initiative ticket, its provenance the id map's.
SPEC = """# Initiative

## Requirements

- MARSHL-REQ-1 (FR-1): a functional requirement names no capability
- MARSHL-CAP-1: the first. Success: one
- MARSHL-CAP-2: the second. Success: two

  continued after a blank line
- MARSHL-CAP-3: the third. Success: three
- CORE-CAP-4: core's fourth. Success: four

## Constraints

- **MARSHL-CAP-3 keeps its shape** -- a Constraint names a capability without defining one.
"""
CAP_2 = "- MARSHL-CAP-2: the second. Success: two\n\n  continued after a blank line\n"
CAP_3 = "- MARSHL-CAP-3: the third. Success: three\n"
PROVENANCE = {
    "MARSHL-CAP-1": "Dream entry 2026-09-01",
    "MARSHL-CAP-2": "(ready 2026-10-02) Dream entry 2026-10-01 (The second dream); operator ruling",
    "MARSHL-CAP-3": "Dream entry 2026-09-01, Dream entry 2026-10-01",
}
BREAKDOWN = """[[epic]]
id = 4
slug = "epic-the-second-and-third"
title = "The second and third"
covers = ["MARSHL-CAP-2", "MARSHL-CAP-3"]

[[epic]]
id = 5
slug = "epic-another-spec"
title = "Another Spec's capability"
covers = ["CHNSTN-CAP-3", "CORE-CAP-2"]

[[epic]]
id = 6
slug = "epic-own"
title = "Own"
covers = ["MARSHL-CAP-1", "MARSHL-CAP-3"]
"""

EPICS = """# Epics

## Epic 4: The second and third (CAP-2..CAP-3)

### Story 4.1: x

```
## Epic 99: inside a fence is no heading
```

## Epic 5: Another Spec's CAP (spec-one-chain-per-station:CAP-3; spec-x CAP-2, fnd:CAP-3)

## Epic 6: Own and qualified (fix under spec-pyforge-marshal CAP-1 and CAP-3)

# Appendix
"""
EPIC_4 = "## Epic 4: The second and third (CAP-2..CAP-3)\n\n### Story 4.1: x\n\n```\n## Epic 99: inside a fence is no heading\n```\n"
EPIC_6 = "## Epic 6: Own and qualified (fix under spec-pyforge-marshal CAP-1 and CAP-3)\n"

DREAM = """# Dream

## The Dream

intro

## 2026-09-01 — First

first

## 2026-10-01 — The second dream (folded from x)

## The second dream

### Body

two

## 2026-10-01 — Same day, another entry

another
"""
SECOND_ENTRY = "## 2026-10-01 — The second dream (folded from x)\n\n## The second dream\n\n### Body\n\ntwo\n"


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("MARSHL-CAP-298..MARSHL-CAP-303", core.Selector(kind="caps", ranges=((298, 303),), prefix="MARSHL")),
        ("MARSHL-CAP-298..CAP-303", None),
        ("TEST-CAP-7", core.Selector(kind="caps", ranges=((7, 7),), prefix="TEST")),
        ("CAP-298..CAP-303", core.Selector(kind="caps", ranges=((298, 303),))),
        ("CAP-7", core.Selector(kind="caps", ranges=((7, 7),))),
        ("epic:113", core.Selector(kind="epics", ranges=((113, 113),))),
        ("epic:112..113, 115", core.Selector(kind="epics", ranges=((112, 113), (115, 115)))),
        ("heading: 2026-11-01 — A stranger", core.Selector(kind="heading", heading="2026-11-01 — A stranger")),
    ],
)
def test_a_selector_parses(raw: str, expected: core.Selector | None) -> None:
    """Marshal Story 139.12: a capability selector carries its Spec's prefix (the CLI resolves a bare one); a range
    whose two ends carry different prefixes is no selector."""
    if expected is None:
        with pytest.raises(core.SelectorError, match="carry one prefix"):
            core.parse_selector(raw)
    else:
        assert core.parse_selector(raw) == expected


@pytest.mark.parametrize(
    "raw",
    [
        "CAP-3..CAP-1",
        "CAP-x",
        "epic:",
        "epic:3..1",
        "epic:a",
        "heading:",
        "Epic 113",
        "",
        "marshl-CAP-2",
        "TOOLONG-CAP-2",
        "MARSHL-CAP-2..CORE-CAP-3",
    ],
)
def test_a_malformed_selector_is_refused(raw: str) -> None:
    with pytest.raises(core.SelectorError):
        core.parse_selector(raw)


def test_selector_slugs_are_filename_safe() -> None:
    assert core.parse_selector("CAP-298..CAP-303").slug == "CAP-298..CAP-303"
    assert core.parse_selector("MARSHL-CAP-298..MARSHL-CAP-303").slug == "MARSHL-CAP-298..MARSHL-CAP-303"
    assert core.parse_selector("CAP-7").slug == "CAP-7"
    assert core.parse_selector("epic:112..113,115").slug == "epic-112..113,115"
    assert core.parse_selector("heading:2026-11-01 — A: b/c").slug == "heading-2026-11-01-A-b-c"


def test_a_cap_range_selects_exactly_its_blocks() -> None:
    """AC3; marshal Story 139.12: each requirement line of the selector's prefix in its range whole -- its indented
    lines, a blank line inside included -- and nothing else: no other prefix's line, no Constraint naming it."""
    assert core.select_section(SPEC, core.parse_selector("MARSHL-CAP-2..MARSHL-CAP-3")) == CAP_2 + CAP_3
    assert core.select_section(SPEC, core.parse_selector("MARSHL-CAP-3")) == CAP_3
    assert (
        core.select_section(SPEC, core.parse_selector("CORE-CAP-4")) == "- CORE-CAP-4: core's fourth. Success: four\n"
    )
    with pytest.raises(core.SelectorError, match="MARSHL-CAP-9 defined by no requirement line"):
        core.select_section(SPEC, core.parse_selector("MARSHL-CAP-2..MARSHL-CAP-9"))
    with pytest.raises(core.SelectorError, match="MARSHL-CAP-4 defined by no requirement line"):
        core.select_section(SPEC, core.parse_selector("MARSHL-CAP-4"))  # CORE-CAP-4 is another Spec's
    with pytest.raises(core.SelectorError, match="names its Spec's prefix"):
        core.select_section(SPEC, core.parse_selector("CAP-2"))


def test_an_epic_range_of_a_tickets_toml_selects_its_tables() -> None:
    """Marshal Story 139.12: an initiative's ``[[epic]]`` tables, each as written; an id no table carries, or a file
    that is no ``tickets.toml``, refuses."""
    tables = core.select_epic_tables(BREAKDOWN, ((4, 4), (6, 6)))
    assert [(number, slug) for number, slug, _text in tables] == [(4, "epic-the-second-and-third"), (6, "epic-own")]
    assert tables[0][2] == BREAKDOWN.split("\n\n[[epic]]\nid = 5")[0] + "\n"
    with pytest.raises(core.SelectorError, match="no \\[\\[epic\\]\\] with id 99"):
        core.select_epic_tables(BREAKDOWN, ((99, 99),))
    with pytest.raises(core.SelectorError, match="not a tickets.toml"):
        core.epic_tables("## Epic 4: markdown\n\nThe epic's body.\n")
    assert core.epic_tables("# a comment only\n") == []
    with pytest.raises(core.SelectorError, match="no integer id"):
        core.epic_tables('[[epic]]\nid = "4"\n')


def test_an_epic_range_selects_exactly_its_sections() -> None:
    """AC3: a ``## Epic N`` section runs to the next level-1 or level-2 heading; a fenced line is no heading."""
    assert core.select_section(EPICS, core.parse_selector("epic:4")) == EPIC_4
    assert core.select_section(EPICS, core.parse_selector("epic:4,6")) == EPIC_4 + EPIC_6
    with pytest.raises(core.SelectorError, match="Epic 99"):
        core.select_section(EPICS, core.parse_selector("epic:99"))


def test_a_heading_selects_its_section_and_a_dream_entry_runs_to_the_next_entry() -> None:
    """AC3: an exact heading, else a unique prefix; a dated Dream entry keeps its folded body."""
    assert core.select_section(DREAM, core.parse_selector("heading:2026-10-01 — The second")) == SECOND_ENTRY
    assert core.select_section(DREAM, core.parse_selector("heading:The second dream")) == (
        "## The second dream\n\n### Body\n\ntwo\n"
    )
    with pytest.raises(core.SelectorError, match="2 headings match"):
        core.select_section(DREAM, core.parse_selector("heading:2026-10-01"))
    with pytest.raises(core.SelectorError, match="no heading"):
        core.select_section(DREAM, core.parse_selector("heading:2027"))


def test_the_newest_cap_slice_is_the_run_citing_the_newest_dream_entry() -> None:
    """Operator ruling 2026-11-01; marshal Story 139.12: the highest capability of the prefix and the contiguous run
    below it whose map provenance cites the same newest Dream entry; one with no Dream entry is a slice of one; a
    prefix with no requirement line is no slice."""
    assert core.newest_requirement_slice(SPEC, "MARSHL", PROVENANCE) == core.CapSlice(
        first=2, last=3, dream_date="2026-10-01", dream_title="The second dream", prefix="MARSHL"
    )
    lone = {**PROVENANCE, "MARSHL-CAP-3": "Constraint"}
    assert core.newest_requirement_slice(SPEC, "MARSHL", lone) == core.CapSlice(first=3, last=3, prefix="MARSHL")
    assert core.newest_requirement_slice(SPEC, "CORE", PROVENANCE) == core.CapSlice(first=4, last=4, prefix="CORE")
    assert core.newest_requirement_slice(SPEC, "ATLAS", PROVENANCE) is None


def test_an_epic_heading_names_only_its_own_spec_s_caps() -> None:
    own = "spec-pyforge-marshal"
    assert core.caps_named_in("Epic 4: x (CAP-2..CAP-3)", own) == {2, 3}
    assert core.caps_named_in("Epic 5: (spec-one-chain-per-station:CAP-3; spec-x CAP-2, fnd:CAP-3)", own) == set()
    epic_6 = "Epic 6: (fix under spec-pyforge-marshal CAP-1 and CAP-3; relay of spec-y:CAP-2)"
    assert core.caps_named_in(epic_6, own) == {1, 3}


@pytest.mark.parametrize(
    ("heading", "named"),
    [
        # a qualifier binds only the mention it touches: after the comma, CAP-93 is the station's own
        ("Epic 55: (spec-pyforge-core CAP-3, CAP-93)", {93}),
        ("Epic 9: (fnd:CAP-12; pyforge-core:CAP-12; spec-pyforge-x:CAP-12)", set()),
        (
            "Epic 9: (doctor:CAP-12, pyforge-doctor:CAP-13, spec-pyforge-doctor:CAP-14, spec-pyforge-doctor CAP-15)",
            {12, 13, 14, 15},
        ),
        ("Epic 9: (CAP-90–CAP-93)", {90, 91, 92, 93}),  # en dash
        ("Epic 9: (CAP-90—CAP-92)", {90, 91, 92}),  # em dash
        # a hyphen joins a range only with CAP- on the right: CAP-90-93 is the one id CAP-90
        ("Epic 9: (CAP-90-93, CAP-95..CAP-96)", {90, 95, 96}),
        ("Epic 9: (CAP-90-CAP-93)", {90, 91, 92, 93}),
        ("Epic 9: (CAP-90..93; CAP-97–98)", {90, 91, 92, 93, 97, 98}),
        ("Dream: CAP-35—2026-10-31 shipped", {35}),  # a date after an em dash is no 1,992-CAP range
        ("Dream: CAP-35-2026", {35}),
        ("Story CAP-5-1", {5}),
        ("CAP-1-30000000", {1}),
        ("CAP-1..CAP-30000000", {1, 30000000}),  # past MAX_CAP_RANGE_SPAN: only the ids written as CAP-n
        ("CAP-93..CAP-90", {90, 93}),  # reversed: no range
        ("CAP-93..90", {93}),
        ("CAP-1..500", set(range(1, 501))),  # exactly MAX_CAP_RANGE_SPAN CAPs
        ("CAP-1..501", {1}),
        ("Epic 9: (CAP-350, XCAP-35)", {350}),
        ("Epic 9: (spec-pyforge-x CAP-90–CAP-93)", set()),
    ],
)
def test_epic_headings_and_dream_text_share_one_cap_rule(heading: str, named: set[int]) -> None:
    """Story 113.14 review: ``caps_named_in`` (epic headings) and ``names_cap`` (Dream entries) read a mention the
    same way -- a whole id or a ``..``/dash range, foreign when any other qualifier touches it."""
    own = "spec-pyforge-doctor"
    assert core.caps_named_in(heading, own) == named
    for cap in range(1, 400):
        assert core.names_cap(heading, {cap}, own) is (cap in named)


def test_the_epic_range_takes_only_epics_covering_the_slice() -> None:
    """Marshal Story 139.12: the epics whose ``covers`` name a prefixed id of the slice; another Spec's id with the
    same number covers nothing of it."""
    cap_slice = core.newest_requirement_slice(SPEC, "MARSHL", PROVENANCE)
    assert cap_slice is not None and cap_slice.ids == {"MARSHL-CAP-2", "MARSHL-CAP-3"}
    assert core.epics_covering(BREAKDOWN, cap_slice) == core.Selector(kind="epics", ranges=((4, 4), (6, 6)))
    assert core.epics_covering(BREAKDOWN, core.CapSlice(first=50, last=50, prefix="MARSHL")) is None
    core_two = core.CapSlice(first=2, last=2, prefix="CORE")
    assert core.epics_covering(BREAKDOWN, core_two) == core.Selector(kind="epics", ranges=((5, 5),))
    assert core.epics_covering(BREAKDOWN, core.CapSlice(first=3, last=3, prefix="CHNSTN")).ranges == ((5, 5),)


def test_the_dream_entry_a_slice_cites_else_the_newest() -> None:
    assert core.dream_entry_section(DREAM, "2026-10-01", "The second dream") == (
        "2026-10-01 — The second dream (folded from x)",
        SECOND_ENTRY,
        core.DREAM_CITED,
    )
    newest = ("2026-10-01 — Same day, another entry", "## 2026-10-01 — Same day, another entry\n\nanother\n")
    assert core.dream_entry_section(DREAM) == (*newest, core.DREAM_NEWEST)
    assert core.dream_entry_section(DREAM, "2026-10-01") == (*newest, core.DREAM_CITED)
    with pytest.raises(core.SelectorError, match="2025-01-01"):
        core.dream_entry_section(DREAM, "2025-01-01")
    with pytest.raises(core.SelectorError, match="no dated"):
        core.dream_entry_section("# Dream\n\n## Not dated\n")


def test_a_requirement_block_ends_at_the_next_line_at_column_0() -> None:
    """Marshal Story 139.12: a requirement line's block holds the indented lines under it; a line at column 0 (another
    requirement, a heading, a REQ line) ends it, and a ``- **X-CAP-n ...`` Constraint defines nothing."""
    blocks = core.requirement_blocks(SPEC)
    assert [(prefix, number) for prefix, number, _block in blocks] == [
        ("MARSHL", 1),
        ("MARSHL", 2),
        ("MARSHL", 3),
        ("CORE", 4),
    ]
    assert blocks[1][2] == CAP_2


# Story 113.14: with no cited Dream entry, the newest dated entry that names a CAP of the slice wins over the newest.
NAMING_DREAM = """# Dream

## 2026-08-01 — Older, names it

Realizes CAP-35 (and CAP-3).

## 2026-09-29 — Names it too

The Spec's CAP-35, first cut.

## 2026-10-01 — Wrong tokens only

CAP-350, XCAP-35, spec-pyforge-x:CAP-35, `pyforge-core:CAP-35` and spec-pyforge-x CAP-35 name no mason CAP.

## 2026-10-26 — Newest, unrelated (folded from y)

## Unrelated

Nothing here.
"""


@pytest.mark.parametrize(
    ("text", "named"),
    [
        ("realizes CAP-35.", True),
        ("(CAP-34..CAP-35)", True),
        ("spec-pyforge-mason:CAP-35", True),
        ("spec-pyforge-mason CAP-35", True),
        ("pyforge-mason:CAP-35", True),
        ("mason:CAP-35", True),
        ("see: CAP-35", True),
        ("CAP-350", False),
        ("CAP-3", False),
        ("XCAP-35", False),
        ("spec-pyforge-x:CAP-35", False),
        ("`spec-pyforge-x:CAP-35`", False),
        ("spec-pyforge-x CAP-35", False),
        ("pyforge-core:CAP-35", False),
    ],
)
def test_a_dream_names_a_cap_only_as_a_whole_own_token(text: str, named: bool) -> None:
    assert core.names_cap(text, {34, 35}, "spec-pyforge-mason") is named


def test_an_uncited_slice_prefers_the_newest_entry_naming_one_of_its_caps() -> None:
    heading, section, choice = core.dream_entry_section(NAMING_DREAM, caps={35}, own_spec="spec-pyforge-mason")
    assert (heading, choice) == ("2026-09-29 — Names it too", core.DREAM_NAMES_CAP)
    assert section == "## 2026-09-29 — Names it too\n\nThe Spec's CAP-35, first cut.\n"
    # a CAP no entry names (whole token, own Spec) falls back to the newest dated entry
    heading, _section, choice = core.dream_entry_section(NAMING_DREAM, caps={36}, own_spec="spec-pyforge-mason")
    assert (heading, choice) == ("2026-10-26 — Newest, unrelated (folded from y)", core.DREAM_NEWEST)
    # an own-qualified mention in the newest entry wins; a cited date wins over any naming
    own = NAMING_DREAM.replace("Nothing here.", "Ships spec-pyforge-mason:CAP-35.")
    heading, _section, choice = core.dream_entry_section(own, caps={35}, own_spec="spec-pyforge-mason")
    assert heading.startswith("2026-10-26") and choice == core.DREAM_NAMES_CAP
    cited = core.dream_entry_section(NAMING_DREAM, "2026-10-01", caps={35}, own_spec="spec-pyforge-mason")
    assert (cited[0], cited[2]) == ("2026-10-01 — Wrong tokens only", core.DREAM_CITED)


# Story 113.19: every form a live Spec cites a Dream entry in, each read straight from a station's Spec.
@pytest.mark.parametrize(
    ("cited", "date", "title"),
    [
        ("Dream entry 2026-11-01", "2026-11-01", ""),
        ("Dream entry 2026-11-01 (A stranger reads the chain)", "2026-11-01", "A stranger reads the chain"),
        ("Dream entry 2026-11-01 ( a padded title )", "2026-11-01", "a padded title"),
        ("Dream 2026-10-13, *one registry orders the site*", "2026-10-13", "one registry orders the site"),
        ("Dream § 2026-09-29 *Every session knows the estate*", "2026-09-29", "Every session knows the estate"),
        ("the station Dream's 2026-10-26 entry *every requirement derives*", "2026-10-26", "every requirement derives"),
        (
            "Dream: `docs/dreams/x.md` § Realization log, the 2026-09-20 bullet *Claude reads `AGENTS.md` natively*",
            "2026-09-20",
            "Claude reads `AGENTS.md` natively",
        ),
        (
            "Dream: § Realization log, the bullet *2026-09-20 (evening) — The block carries no aspiration*",
            "2026-09-20",
            "The block carries no aspiration",
        ),
        (
            'minted 2026-09-19 from the Dream entry "Scribe serves every harness"',
            "2026-09-19",
            "Scribe serves every harness",
        ),
    ],
)
def test_a_slice_reads_every_citation_form_a_live_spec_uses(cited: str, date: str, title: str) -> None:
    """Marshal Story 139.12: the forms are read from the provenance the id map keeps for each capability."""
    ticket = "- MARSHL-CAP-1: one. Success: x\n"
    assert core.newest_requirement_slice(ticket, "MARSHL", {"MARSHL-CAP-1": cited}) == core.CapSlice(
        first=1, last=1, dream_date=date, dream_title=title, prefix="MARSHL"
    )


def test_a_slice_takes_the_first_title_in_the_order_it_is_written() -> None:
    """Story 113.19 review: citations read in text order across forms, and the slice's lowest CAP names the title."""
    one = "- MARSHL-CAP-1: one\n"
    both = {
        "MARSHL-CAP-1": "Dream: § Realization log, the 2026-10-13 bullet *the bullet first*; "
        "Dream entry 2026-10-13 (the entry second)"
    }
    assert core.newest_requirement_slice(one, "MARSHL", both).dream_title == "the bullet first"
    two_caps = {
        "MARSHL-CAP-1": "Dream entry 2026-10-13 (the lower CAP)",
        "MARSHL-CAP-2": "Dream entry 2026-10-13 (the higher CAP)",
    }
    assert core.newest_requirement_slice(one + "- MARSHL-CAP-2: two\n", "MARSHL", two_caps) == core.CapSlice(
        first=1, last=2, dream_date="2026-10-13", dream_title="the lower CAP", prefix="MARSHL"
    )


def test_a_requirement_s_own_text_is_never_its_provenance() -> None:
    """Marshal Story 139.12: a Dream date in a requirement line's text cites nothing; only the map's provenance does,
    as DOCTOR-CAP-93's parenthetical did before the fold."""
    titled = "- DOCTOR-CAP-1: the Dream entry 2026-10-26 reader. Success: x\n"
    assert core.newest_requirement_slice(titled, "DOCTOR", {"DOCTOR-CAP-1": "(ready 2026-10-27)"}) == core.CapSlice(
        first=1, last=1, prefix="DOCTOR"
    )
    cited = {
        "DOCTOR-CAP-93": "(minted 2026-10-26, and the station Dream's 2026-10-26 entry *every requirement derives*)"
    }
    assert core.newest_requirement_slice("- DOCTOR-CAP-93: x\n", "DOCTOR", cited) == core.CapSlice(
        first=93, last=93, dream_date="2026-10-26", dream_title="every requirement derives", prefix="DOCTOR"
    )


def test_a_ready_date_is_no_dream_citation() -> None:
    provenance = {"HERALD-CAP-61": "(ready 2026-10-14; works with CAP-60) spec-pyforge-herald CAP-61"}
    assert core.newest_requirement_slice("- HERALD-CAP-61: one generator\n", "HERALD", provenance) == core.CapSlice(
        first=61, last=61, prefix="HERALD"
    )


BULLET_DREAM = """# Dream

## Realization log

- **2026-10-26 (another bullet)** — the same day, no such title.
- **2026-09-14 (only a bullet carries this date) — Found:** one line.
- **2026-07 (through 07-18)** — a month is no date. → CAP-93
- **2026-11-05 (the audit) — Found:** read CAP-93 and Epic 50, with no arrow.
- plain bullet

```text
- **2026-12-01 (fenced) — Found:** a fence holds no bullet. → CAP-93
```

Prose at column 0 ends a bullet.

## Fold — one chain (2026-09-17)

- **2026-10-26 (every requirement derives from a capability) — Found:** the fold wrote
  arrows by counting.

  **Constraints:** a paragraph after a blank line stays in its bullet. → CAP-93 / Epic 50 / Story 50.1.

## 2026-10-26 — A folded entry on the same date

## The folded body

Nothing about CAP-7.

## 2026-11-02 — Newest heading, unrelated

Nothing here.
"""
FIRST_BULLET = """- **2026-10-26 (every requirement derives from a capability) — Found:** the fold wrote
  arrows by counting.

  **Constraints:** a paragraph after a blank line stays in its bullet. → CAP-93 / Epic 50 / Story 50.1.
"""
DOCTOR = {"own_spec": "spec-pyforge-doctor"}


def test_a_title_selects_the_entry_among_those_sharing_the_date() -> None:
    """Story 113.19 AC1: the title decides among headings and bullets of one date, and a date alone keeps today's
    rule, the last heading of that date."""
    title = "every requirement derives from a capability"
    label, section, choice = core.dream_entry_section(BULLET_DREAM, "2026-10-26", title)
    assert (section, choice) == (FIRST_BULLET, core.DREAM_CITED)
    assert label[:10] == "2026-10-26"  # write_dream_entry names the slice file by it
    wrapped = BULLET_DREAM.replace(
        "derives from a capability) — Found:** the fold", "derives from\n  a capability) — Found:**"
    )
    assert core.dream_entry_section(wrapped, "2026-10-26", title)[1].startswith("- **2026-10-26 (every requirement")
    assert core.dream_entry_section(BULLET_DREAM, "2026-10-26", "A folded entry")[0].startswith("2026-10-26 — A folded")
    for missing in ("", "a title nothing carries"):
        assert core.dream_entry_section(BULLET_DREAM, "2026-10-26", missing)[0].startswith("2026-10-26 — A folded")


def test_a_title_in_a_bullet_s_body_selects_that_bullet() -> None:
    """Story 113.19 review: most dated bullets have only the date in bold, so the title sits in the body; the sentence
    wraps there, and the last bullet of the date is not the one cited."""
    dream = (
        "# Dream\n\n## Realization log\n\n"
        "- **2026-11-05** — The first automated\n  sweep ran, and it was long.\n"
        "- **2026-11-05** — A later bullet of that date.\n"
    )
    _label, section, choice = core.dream_entry_section(dream, "2026-11-05", "The first automated sweep ran")
    assert section.startswith("- **2026-11-05** — The first automated") and choice == core.DREAM_CITED
    assert core.dream_entry_section(dream, "2026-11-05", "no such words")[1].endswith("A later bullet of that date.\n")


def test_a_title_prefers_the_label_then_the_heading_then_the_first() -> None:
    """Story 113.19 review: a heading wins over a bullet carrying the same title, and the first of equals wins."""
    dream = (
        "# Dream\n\n## Realization log\n\n"
        "- **2026-03-03 (same title) — Found:** the first bullet.\n"
        "- **2026-03-03 (same title) — Found:** the second bullet.\n"
    )
    assert core.dream_entry_section(dream, "2026-03-03", "same title")[1].endswith("the first bullet.\n")
    headed = dream + "\n## 2026-03-03 — same title\n\nThe heading.\n"
    assert core.dream_entry_section(headed, "2026-03-03", "same title")[0] == "2026-03-03 — same title"


def test_a_cited_date_only_a_bullet_carries_yields_that_bullet() -> None:
    """Story 113.19 AC2, in a Realization log or a fold section; a date neither a heading nor a bullet carries still
    refuses."""
    label, section, choice = core.dream_entry_section(BULLET_DREAM, "2026-09-14")
    assert (section, choice) == (
        "- **2026-09-14 (only a bullet carries this date) — Found:** one line.\n",
        core.DREAM_CITED,
    )
    assert label[:10] == "2026-09-14"
    same_day = BULLET_DREAM.replace("## 2026-10-26 — A folded", "## 2026-10-27 — A folded")
    assert core.dream_entry_section(same_day, "2026-10-26")[1] == FIRST_BULLET  # no heading: the last bullet of it
    for absent in ("2025-01-01", "2026-12-01", "2026-07-18"):
        with pytest.raises(core.SelectorError, match=absent):
            core.dream_entry_section(BULLET_DREAM, absent)


def test_an_uncited_slice_keeps_names_cap_then_newest() -> None:
    """Story 113.19 AC3: a heading naming a CAP wins, a bullet whose ``→`` names it comes next (a bullet that only
    mentions it, such as an audit's own log line, does not), and the newest stays the newest heading."""
    heading, section, choice = core.dream_entry_section(BULLET_DREAM, caps={93}, **DOCTOR)
    assert (section, choice) == (FIRST_BULLET, core.DREAM_NAMES_CAP)
    named = BULLET_DREAM.replace("Nothing about CAP-7.", "Realizes CAP-93.")
    heading, _section, choice = core.dream_entry_section(named, caps={93}, **DOCTOR)
    assert heading.startswith("2026-10-26 — A folded") and choice == core.DREAM_NAMES_CAP
    heading, _section, choice = core.dream_entry_section(BULLET_DREAM, caps={94}, **DOCTOR)
    assert heading.startswith("2026-11-02 — Newest heading") and choice == core.DREAM_NEWEST
    foreign = BULLET_DREAM.replace("→ CAP-93 / Epic 50", "→ spec-pyforge-x:CAP-93 / Epic 50")
    heading, _section, choice = core.dream_entry_section(foreign, caps={93}, **DOCTOR)
    assert heading.startswith("2026-11-02") and choice == core.DREAM_NEWEST


# A dated heading's section runs through a ``## Realization log`` below it, so its text holds every log bullet.
SWALLOWED_LOG = """# Dream

## 2026-01-01 — Old heading

## Realization log

- **2026-01-02 (minted) — Found:** the arrow points at it. → CAP-5 / Epic 1 / Story 1.1.
- **2026-11-05 (first apply, 1.0 → 2.0, PR #7):** the audit read CAP-5 and CAP-6; a log line.
- **2026-11-06 (a foreign link) — Found:** another Spec's. → `spec-pyforge-x` CAP-8 / Epic 2.

## 2026-02-02 — Later heading, unrelated

Nothing.
"""


def test_a_log_line_under_a_heading_loses_to_the_arrow_that_minted_the_cap() -> None:
    """Story 113.19 review: a heading naming a CAP in its own text comes first, then a bullet whose ``→`` points at it,
    then a heading whose section only runs through a bullet that mentions it. An arrow at anything else is prose."""
    heading, section, choice = core.dream_entry_section(SWALLOWED_LOG, caps={5}, **DOCTOR)
    assert heading.startswith("2026-01-02 (minted)") and choice == core.DREAM_NAMES_CAP
    assert section == "- **2026-01-02 (minted) — Found:** the arrow points at it. → CAP-5 / Epic 1 / Story 1.1.\n"
    heading, _section, choice = core.dream_entry_section(SWALLOWED_LOG, caps={6}, **DOCTOR)
    assert heading == "2026-01-01 — Old heading" and choice == core.DREAM_NAMES_CAP
    heading, _section, choice = core.dream_entry_section(SWALLOWED_LOG, caps={8}, **DOCTOR)
    assert heading == "2026-01-01 — Old heading" and choice == core.DREAM_NAMES_CAP  # a foreign arrow is no link
    heading, _section, choice = core.dream_entry_section(SWALLOWED_LOG, caps={9}, **DOCTOR)
    assert heading.startswith("2026-02-02") and choice == core.DREAM_NEWEST
    own = SWALLOWED_LOG.replace("Nothing.", "Realizes CAP-5.")
    assert core.dream_entry_section(own, caps={5}, **DOCTOR)[0].startswith("2026-02-02")


def test_a_dream_of_bullets_alone_still_has_a_newest() -> None:
    bullets = "# Dream\n\n## Realization log\n\n- **2026-01-02 (a) — Found:** a.\n- **2026-03-04 (b) — Found:** b.\n"
    assert core.dream_entry_section(bullets)[1:] == ("- **2026-03-04 (b) — Found:** b.\n", core.DREAM_NEWEST)


def test_a_fenced_cap_defines_nothing() -> None:
    """Story 113.14 review: no line defines a capability inside a fenced code block, so an example never becomes the
    newest slice."""
    spec = (
        "- MARSHL-CAP-1: real\n\n"
        "```markdown\n- MARSHL-CAP-999: example\n```\n\n"
        "~~~\n- MARSHL-CAP-997: another example\n~~~\n"
    )
    provenance = {"MARSHL-CAP-1": "Dream entry 2026-09-01", "MARSHL-CAP-999": "Dream entry 2026-12-01"}
    assert [number for _prefix, number, _block in core.requirement_blocks(spec)] == [1]
    assert core.newest_requirement_slice(spec, "MARSHL", provenance) == core.CapSlice(
        first=1, last=1, dream_date="2026-09-01", prefix="MARSHL"
    )


# --- marshal Story 139.12: the capability id map's prefix table, read as data -----------------------------------

ID_MAP = {
    "schema": "pyforge.capability-id-map/v1",
    "prefixes": [
        {"prefix": "MARSHL", "spec": "pyforge-marshal", "space": "CAP", "initiative": "i-m", "companions": "m"},
        {"prefix": "CORE", "spec": "pyforge-core", "space": "CAP", "initiative": "i-m", "companions": "c"},
        {
            "prefix": "PLTFRM",
            "spec": "pyforge-unifying-strategy",
            "space": "pap",
            "initiative": "i-s",
            "companions": "u",
        },
        {"prefix": "ATLAS", "spec": "pyforge-atlas", "space": "CAP", "initiative": "i-a", "companions": "."},
    ],
    "capabilities": [
        {"id": "MARSHL-CAP-1", "marker": "(ready 2026-12-06)", "provenance": "Dream entry 2026-12-06 (x)"},
        {"id": "ATLAS-CAP-2", "provenance": ""},
        {"spec": "no id"},
    ],
}


def test_the_id_map_s_prefix_table_reads_as_data() -> None:
    """Each row's prefix, Spec, space, initiative and companions; the prefixes an initiative holds in table order; a
    Spec's own row is its ``CAP`` space; each id's provenance joins its marker and provenance."""
    idmap = core.id_map_from(ID_MAP)
    assert idmap.held("i-m") == ("MARSHL", "CORE") and idmap.held("i-x") == ()
    assert idmap.own("pyforge-marshal") == core.PrefixRow("MARSHL", "pyforge-marshal", "CAP", "i-m", "m")
    assert idmap.own("pyforge-unifying-strategy") is None and idmap.row("PLTFRM") is not None
    assert idmap.provenance == {"MARSHL-CAP-1": "(ready 2026-12-06) Dream entry 2026-12-06 (x)", "ATLAS-CAP-2": ""}


@pytest.mark.parametrize(
    ("data", "needle"),
    [
        (None, "no `prefixes` table"),
        ({"capabilities": []}, "no `prefixes` table"),
        ({"prefixes": [{"prefix": "MARSHL", "spec": "pyforge-marshal"}]}, "lacks one of"),
        (
            {"prefixes": [{"prefix": "marshl", "spec": "s", "space": "CAP", "initiative": "i", "companions": "."}]},
            "is no prefix",
        ),
    ],
)
def test_a_malformed_prefix_table_is_an_id_map_error(data: object, needle: str) -> None:
    with pytest.raises(core.IdMapError, match=needle):
        core.id_map_from(data)


def test_a_heading_occurrence_picks_one_of_several_matches() -> None:
    """Story 113.14 review: ``heading:<text>#N`` picks the Nth matching heading (1-based); the ambiguity error says
    so; a ``#`` after whitespace is heading text."""
    text = "# D\n\n## Realization log\n\none\n\n## Realization log\n\ntwo\n\n## Issue #3\n\nthree\n"
    assert core.parse_selector("heading:Realization log#2") == core.Selector(
        kind="heading", heading="Realization log", occurrence=2
    )
    assert core.parse_selector("heading:Realization log#2").slug == "heading-Realization-log--2"
    assert core.select_section(text, core.parse_selector("heading:Realization log#2")) == "## Realization log\n\ntwo\n"
    assert core.select_section(text, core.parse_selector("heading:Realization log#1")) == "## Realization log\n\none\n"
    with pytest.raises(core.SelectorError, match=r"heading:Realization log#N \(1-based\)"):
        core.select_section(text, core.parse_selector("heading:Realization log"))
    with pytest.raises(core.SelectorError, match="only 2 heading"):
        core.select_section(text, core.parse_selector("heading:Realization log#3"))
    with pytest.raises(core.SelectorError, match="count from 1"):
        core.parse_selector("heading:Realization log#0")
    assert core.parse_selector("heading:Issue #3") == core.Selector(kind="heading", heading="Issue #3")
    assert core.select_section(text, core.parse_selector("heading:Issue #3")) == "## Issue #3\n\nthree\n"


def test_a_context_without_a_dream_names_none() -> None:
    """Story 113.14 review: an audit rules run whose station has no slice gets no Dream line, never the whole Dream."""
    context = core.ChallengeContext(target="/r/SKILL.md", glossary="", dream="", standards=("/r/CHAIN-STANDARD.md",))
    prompt = core.render_prompt(stage="rules", personas=("zoom-out",), context=context, report_path="/r/report.json")
    assert "Dream" not in prompt and context.context_paths() == ("/r/CHAIN-STANDARD.md",)
