"""The EGM challenger's pure core (MARSHL-CAP-298..MARSHL-CAP-303, Epic 113).

A *challenge* is a fresh-context, read-only review of one chain artifact by the
Elephant-Goldfish Model's reviewer agents (``google/elephant-goldfish-model``,
a Claude Code plugin pinned by the ``[challenge].plugin_version`` policy key,
default ``0.1.0``, and checked against Claude Code's installed-plugins index and
the plugin cache's ``plugin.json``). The reviewers' ``omitClaudeMd`` needs Claude
Code 2.1.271 or later; below that floor the challenger refuses (Story 113.11).
Marshal never makes the model call and never loads a persona: it renders one task
prompt, a harness session spawns the plugin's registered agents, and Marshal reads
the session's JSON report back as data (AD-1).

Everything here is a pure function over values (AD-4): the stage vocabulary and
its default reviewer groups and session ceilings, the ``[challenge]`` policy block's
shape check, the goldfish context rule, the task prompt, the report's shape, the
section selector that cuts a slice out of an initiative ticket, an initiative's
``tickets.toml`` or a Dream (Story 113.14; the ticket tree since marshal Story 139.12),
the capability id map's prefix table read as data, and the resolve bridge's
accept/reject arithmetic. The CLI (``cli/challenge.py``) owns the I/O.
"""

from __future__ import annotations

import json
import math
import re
import tomllib
from collections.abc import Collection, Mapping, Sequence
from dataclasses import dataclass, field
from pathlib import PurePosixPath

from pyforge.core.errors import PyforgeError

from .model_cost import ADAPTER_TO_PROVIDER, provider_declaring_model

STAGES: tuple[str, ...] = ("mint", "decompose", "readiness", "drift", "rules")

# The plugin's registered reviewer agents, by persona name. The agent type a
# harness session spawns is ``egm:egm-<persona>``.
REVIEWER_PERSONAS: frozenset[str] = frozenset(
    {"zoom-out", "design", "comprehension", "implementation-readiness", "codebase-details"}
)
# EGM's document-structure and style personas judge an EGM design doc's shape;
# they would red every SPEC.md for not being one (CAP-299). Never dispatched.
FORBIDDEN_PERSONAS: frozenset[str] = frozenset({"structural", "style"})

DEFAULT_REVIEWERS: Mapping[str, tuple[str, ...]] = {
    "mint": ("zoom-out", "design", "comprehension"),
    "decompose": ("implementation-readiness", "codebase-details"),
    "readiness": ("implementation-readiness",),
    "drift": ("codebase-details", "zoom-out"),
    "rules": ("zoom-out", "design", "comprehension"),
}

EGM_PLUGIN_ID = "egm@egm"
EGM_MARKETPLACE = "egm"
EGM_MARKETPLACE_REPO = "google/elephant-goldfish-model"
EGM_PLUGIN_VERSION = "0.1.0"
DEFAULT_ARTIFACT_DIR = "implementation-artifacts/egm"
# Story 113.14: the folder of a run (or an audit) that holds its slices -- read-only to the challenge session.
SLICES_DIRNAME = "slices"
# Story 113.11 (CAP-298): Claude Code honours an agent's ``omitClaudeMd`` from 2.1.271 on.
CLAUDE_CODE_FLOOR: tuple[int, int, int] = (2, 1, 271)
_CLAUDE_CODE_VERSION = re.compile(r"\b(\d+)\.(\d+)\.(\d+)\b")

# The goldfish context rule (CAP-299): a reviewer never receives the house's
# instruction files, a memlog, a URL or session text.
_FORBIDDEN_CONTEXT_NAMES: frozenset[str] = frozenset({"AGENTS.md", "CLAUDE.md", "GEMINI.md", ".memlog.md", "MEMORY.md"})
# The team-memory index and its entries (``.agents/memory/``) are the house's memory too.
_FORBIDDEN_CONTEXT_SEGMENTS: tuple[tuple[str, str], ...] = ((".agents", "memory"),)

# The plugin's Claude adapter file for each persona (``.claude-plugin/agents/<file>.md``).
ADAPTER_FILES: Mapping[str, str] = {
    "zoom-out": "zoom_out.md",
    "design": "design_critic.md",
    "comprehension": "comprehension.md",
    "implementation-readiness": "implementation_readiness.md",
    "codebase-details": "codebase_details.md",
}
READ_ONLY_TOOLS: frozenset[str] = frozenset({"Read", "Grep", "Glob"})
_EGM_DOCUMENT_STANDARDS_SEGMENT = "document_standards"

SEVERITIES: tuple[str, ...] = ("high", "medium", "low")
# The plugin's personas rate a finding Blocker, Major or Nit (``agents/<file>.md``); the report's severity is one of
# SEVERITIES. The task prompt states this one map, so the orchestrator never guesses it (CAP-298; EGM sample S20).
PERSONA_SEVERITY: Mapping[str, str] = {"Blocker": "high", "Major": "medium", "Nit": "low"}

CHALLENGE_BLOCK_KEYS: frozenset[str] = frozenset(
    {"enabled", "stages", "reviewers", "model", "standards", "artifact_dir", "plugin_version", "timeout_s"}
)

# Story 113.14 (CAP-298, CAP-299; operator ruling 2026-11-01): every challenge session has a ceiling, and the
# ceiling is configuration -- the block's ``timeout_s`` per stage, else these defaults. ``readiness`` is short
# because the dispatch hook waits on it synchronously before the harness launches (CAP-300).
READINESS_TIMEOUT_S = 600.0
STAGE_TIMEOUT_S = 3600.0
DEFAULT_TIMEOUT_S: Mapping[str, float] = {
    "mint": STAGE_TIMEOUT_S,
    "decompose": STAGE_TIMEOUT_S,
    "readiness": READINESS_TIMEOUT_S,
    "drift": STAGE_TIMEOUT_S,
    "rules": STAGE_TIMEOUT_S,
}

# Story 113.9: the challenger runs on the packaged claude profile, so its model is an entry the
# claude adapter's catalog provider declares (``anthropic``).
CHALLENGER_PROVIDER = ADAPTER_TO_PROVIDER["claude"]
_MODEL_TOKEN_SPLIT = re.compile(r"[-._]")


def agent_type(persona: str) -> str:
    """The plugin-registered agent type a session spawns for ``persona``."""
    return f"egm:egm-{persona}"


@dataclass(frozen=True)
class ChallengeConfig:
    """The ``[challenge]`` policy block, composed (CAP-299). ``enabled=False``
    is the whole challenger off: every stage off, every hook a no-op."""

    enabled: bool = False
    stages: tuple[str, ...] = ()
    reviewers: Mapping[str, tuple[str, ...]] = field(default_factory=dict)
    model: str = ""
    standards: Mapping[str, tuple[str, ...]] = field(default_factory=dict)
    artifact_dir: str = DEFAULT_ARTIFACT_DIR
    plugin_version: str = EGM_PLUGIN_VERSION
    timeout_s: Mapping[str, float] = field(default_factory=dict)

    def stage_on(self, stage: str) -> bool:
        return self.enabled and stage in self.stages

    def reviewers_for(self, stage: str) -> tuple[str, ...]:
        return tuple(self.reviewers.get(stage) or DEFAULT_REVIEWERS[stage])

    def timeout_for(self, stage: str) -> float:
        """The stage's session ceiling in seconds: the block's ``timeout_s`` entry, else the
        per-stage default (Story 113.14)."""
        return float(self.timeout_s.get(stage) or DEFAULT_TIMEOUT_S[stage])


OFF = ChallengeConfig()


def _timeout_map(value: object) -> dict[str, float] | None:
    """``timeout_s``: a stage -> positive, finite seconds map; any other shape is malformed."""
    if not isinstance(value, Mapping):
        return None
    result: dict[str, float] = {}
    for stage, seconds in value.items():
        if stage not in STAGES or isinstance(seconds, bool) or not isinstance(seconds, int | float):
            return None
        try:
            as_float = float(seconds)
        except OverflowError:  # an int past float range (10**400): malformed, never a raise (compose never raises)
            return None
        if not math.isfinite(as_float) or as_float <= 0:
            return None
        result[stage] = as_float
    return result


def _str_tuple(value: object) -> tuple[str, ...] | None:
    if isinstance(value, str) or not isinstance(value, Sequence):
        return None
    if not all(isinstance(item, str) and item for item in value):
        return None
    return tuple(value)


def _stage_map(value: object) -> dict[str, tuple[str, ...]] | None:
    if not isinstance(value, Mapping):
        return None
    result: dict[str, tuple[str, ...]] = {}
    for stage, entries in value.items():
        if stage not in STAGES:
            return None
        items = _str_tuple(entries)
        if items is None:
            return None
        result[stage] = items
    return result


def valid_challenge_block(value: object) -> dict[str, object] | None:
    """Shape check for the policy layer (``core/policy.py``'s validator
    convention: ``None`` excludes the whole layer). Semantic refusals that need
    the dispatching session's model are ``render_refusals``'s, not this one's."""
    if not isinstance(value, Mapping):
        return None
    if not set(value.keys()) <= CHALLENGE_BLOCK_KEYS:
        return None
    result: dict[str, object] = {}
    if "enabled" in value:
        if not isinstance(value["enabled"], bool):
            return None
        result["enabled"] = value["enabled"]
    if "stages" in value:
        stages = _str_tuple(value["stages"])
        if stages is None or not set(stages) <= set(STAGES):
            return None
        result["stages"] = list(stages)
    for key in ("reviewers", "standards"):
        if key in value:
            mapped = _stage_map(value[key])
            if mapped is None:
                return None
            result[key] = {stage: list(items) for stage, items in mapped.items()}
    for key in ("model", "artifact_dir", "plugin_version"):
        if key in value:
            if not isinstance(value[key], str) or not value[key].strip():
                return None
            result[key] = value[key]
    # Story 113.14: reports and slices stay under the project's folder -- no absolute or ``..`` artifact_dir.
    if "artifact_dir" in result:
        artifact = PurePosixPath(str(result["artifact_dir"]))
        if artifact.is_absolute() or ".." in artifact.parts:
            return None
    if "timeout_s" in value:
        timeouts = _timeout_map(value["timeout_s"])
        if timeouts is None:
            return None
        result["timeout_s"] = timeouts
    return result


def config_from_block(block: Mapping[str, object] | None) -> ChallengeConfig:
    """Compose a validated block into a ``ChallengeConfig``. An empty or absent
    block is ``OFF`` (absent means off, exactly as ``[context]`` behaves)."""
    if not block:
        return OFF
    return ChallengeConfig(
        enabled=bool(block.get("enabled", False)),
        stages=tuple(block.get("stages") or ()),  # type: ignore[arg-type]
        reviewers={k: tuple(v) for k, v in dict(block.get("reviewers") or {}).items()},  # type: ignore[call-overload]
        model=str(block.get("model") or ""),
        standards={k: tuple(v) for k, v in dict(block.get("standards") or {}).items()},  # type: ignore[call-overload]
        artifact_dir=str(block.get("artifact_dir") or DEFAULT_ARTIFACT_DIR),
        plugin_version=str(block.get("plugin_version") or EGM_PLUGIN_VERSION),
        timeout_s={k: float(v) for k, v in dict(block.get("timeout_s") or {}).items()},  # type: ignore[call-overload]
    )


def alias_of(model: str, aliases: Collection[str]) -> str | None:
    """The harness alias whose family ``model`` belongs to (Story 113.9), else ``None``.

    An alias such as ``sonnet`` names its family's current model, so a model id normalises to the
    alias that is one of its ``-``/``.``/``_``-separated tokens (``claude-sonnet-5-5`` and
    ``claude-sonnet-4-5`` are ``sonnet``). An alias is its own family; ``default`` (the account's
    default) is a token of no id, so it matches only itself."""
    by_name = {alias.lower(): alias for alias in aliases if alias}
    lowered = model.lower()
    if lowered in by_name:
        return by_name[lowered]
    tokens = set(_MODEL_TOKEN_SPLIT.split(lowered))
    for name, alias in by_name.items():
        if name in tokens:
            return alias
    return None


def same_model(challenger: str, station_model: str, *, aliases: Collection[str]) -> bool:
    """CAP-299's same-model check, aliases normalised first (Story 113.9): equal ids are one model,
    and so are an alias and any id of its family -- whichever side carries the alias."""
    if challenger == station_model:
        return True
    challenger_alias = alias_of(challenger, aliases)
    station_alias = alias_of(station_model, aliases)
    return challenger_alias is not None and (station_model == challenger_alias or challenger == station_alias)


def render_refusals(
    config: ChallengeConfig,
    *,
    session_models: Sequence[str],
    model_cost_catalog: Mapping[str, object],
    aliases: Collection[str] = (),
) -> list[str]:
    """Refusals at policy render (CAP-299, Story 113.9): the challenger model must be an
    ``anthropic`` entry of ``model_cost_catalog`` (marshal's own, read for every ``--project``:
    the challenger runs on the packaged claude profile, which passes the id verbatim to
    ``claude --model``) and never one of the station's ``session_models``, an alias of either
    normalised first (``aliases``: the claude profile's ``[model_list]`` aliases). A
    structure/style persona or an EGM ``document_standards`` path is refused too."""
    reasons: list[str] = []
    if not config.enabled:
        return reasons
    if not config.model:
        reasons.append("[challenge].model is required when the block is enabled")
    else:
        provider = provider_declaring_model(model_cost_catalog, config.model)
        if provider is None:
            reasons.append(f"[challenge].model {config.model!r} is not a model_cost_catalog entry")
        elif provider != CHALLENGER_PROVIDER:
            reasons.append(
                f"[challenge].model {config.model!r} is catalogued under {provider!r}; the challenger runs on "
                f"the claude profile and takes only an {CHALLENGER_PROVIDER!r} entry"
            )
        clashes = sorted({m for m in session_models if m and same_model(config.model, m, aliases=aliases)})
        if clashes:
            reasons.append(
                f"[challenge].model {config.model!r} is the dispatching session's own model "
                f"({', '.join(clashes)}); the challenger must be a different model"
            )
    for stage, personas in config.reviewers.items():
        bad = sorted(set(personas) & FORBIDDEN_PERSONAS)
        if bad:
            reasons.append(
                f"[challenge].reviewers.{stage} names {bad}: EGM's structure and style personas are never dispatched"
            )
        unknown = sorted(set(personas) - REVIEWER_PERSONAS - FORBIDDEN_PERSONAS)
        if unknown:
            reasons.append(f"[challenge].reviewers.{stage} names unknown personas {unknown}")
    for stage, paths in config.standards.items():
        for path in paths:
            if _EGM_DOCUMENT_STANDARDS_SEGMENT in PurePosixPath(path).parts:
                reasons.append(
                    f"[challenge].standards.{stage} names EGM's own {path!r}; judge against the repo's standards"
                )
    return reasons


@dataclass(frozen=True)
class ChallengeContext:
    """Everything a reviewer receives (CAP-299), as absolute paths."""

    target: str
    glossary: str
    dream: str
    standards: tuple[str, ...]

    def context_paths(self) -> tuple[str, ...]:
        """The context a reviewer reads; a station with no glossary yet gets none (empty)."""
        return tuple(p for p in (self.glossary, self.dream, *self.standards) if p)


def context_violations(context: ChallengeContext) -> list[str]:
    """The goldfish context rule. The *target* may be a rules file such as
    ``AGENTS.md`` (the ``rules`` stage reads it cold); the *context* never is."""
    reasons: list[str] = []
    for path in (context.target, *context.context_paths()):
        if "://" in path:
            reasons.append(f"{path!r} is a URL; reviewers cannot open URLs")
        elif not PurePosixPath(path).is_absolute():
            reasons.append(f"{path!r} is not absolute")
    for path in context.context_paths():
        parts = PurePosixPath(path).parts
        in_memory = any(
            parts[i : i + len(seg)] == seg for seg in _FORBIDDEN_CONTEXT_SEGMENTS for i in range(len(parts))
        )
        if PurePosixPath(path).name in _FORBIDDEN_CONTEXT_NAMES or in_memory:
            reasons.append(f"{path!r} may not be goldfish context (instruction files, memory and memlogs stay out)")
    return reasons


def _frontmatter(text: str) -> dict[str, str]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    fields: dict[str, str] = {}
    for line in lines[1:]:
        if line.strip() == "---":
            break
        key, sep, value = line.partition(":")
        if sep:
            fields[key.strip()] = value.strip()
    return fields


def adapter_isolation_violations(persona: str, text: str) -> list[str]:
    """CAP-299: a spawned reviewer must be the plugin adapter that omits the
    instruction files and holds read-only tools. ``text`` is the adapter file."""
    fields = _frontmatter(text)
    reasons: list[str] = []
    if fields.get("name") != f"egm-{persona}":
        reasons.append(f"adapter for {persona!r} names {fields.get('name')!r}, not 'egm-{persona}'")
    if fields.get("omitClaudeMd", "").lower() != "true":
        reasons.append(f"adapter egm-{persona} does not declare omitClaudeMd: true")
    tools = {t.strip() for t in fields.get("tools", "").strip("[]").split(",") if t.strip()}
    if not tools or not tools <= READ_ONLY_TOOLS:
        reasons.append(f"adapter egm-{persona} tools {sorted(tools)} are not read-only {sorted(READ_ONLY_TOOLS)}")
    return reasons


def installed_version_refusal(installed: Mapping[str, object], plugin_id: str, pinned: str) -> str | None:
    """S4: the version Claude Code actually has active (``installed_plugins.json``)
    must be the pinned one; a stale cache folder alone proves nothing."""
    plugins = installed.get("plugins") if isinstance(installed, Mapping) else None
    entries = plugins.get(plugin_id) if isinstance(plugins, Mapping) else None
    if not isinstance(entries, list) or not entries:
        return f"{plugin_id} is not in Claude Code's installed plugins"
    versions = sorted({str(e.get("version")) for e in entries if isinstance(e, Mapping)})
    if versions != [pinned]:
        return f"{plugin_id} is installed at {versions}, not the pinned {pinned!r}"
    return None


def claude_code_version_refusal(output: str | None) -> str | None:
    """Story 113.11 (CAP-298): ``None`` when ``claude --version``'s ``output`` names a version
    at or above ``CLAUDE_CODE_FLOOR``; otherwise the reason. No output, or output with no
    ``X.Y.Z`` in it, refuses too: a version that cannot be read cannot prove the floor."""
    floor = ".".join(str(part) for part in CLAUDE_CODE_FLOOR)
    match = _CLAUDE_CODE_VERSION.search(output or "")
    if match is None:
        shown = (output or "").strip()[:80]
        return f"cannot read Claude Code's version from `claude --version` ({shown!r}); the challenger needs >= {floor}"
    found = (int(match.group(1)), int(match.group(2)), int(match.group(3)))
    if found < CLAUDE_CODE_FLOOR:
        return f"Claude Code {match.group(0)} is below {floor}, the floor for the reviewers' omitClaudeMd"
    return None


_REPORT_SCHEMA_HINT = (
    '{"stage": "<stage>", "target": "<absolute path>", "reviewers": ["<agent type>", ...], '
    '"findings": [{"id": "F1", "reviewer": "<agent type>", "severity": "high|medium|low", '
    '"claim": "<one sentence>", "evidence": "<path or quote>"}]}'
)


def render_prompt(*, stage: str, personas: Sequence[str], context: ChallengeContext, report_path: str) -> str:
    """The one task prompt a harness session receives. It names the reviewer
    agents, hands each the target and its context paths and nothing else, and asks for
    one JSON report at ``report_path``, its severities written with ``PERSONA_SEVERITY``."""
    agents = ", ".join(f"`{agent_type(p)}`" for p in personas)
    standards = "\n".join(f"  - {path}" for path in context.standards)
    glossary = f"  - glossary: {context.glossary}\n" if context.glossary else ""
    dream = f"  - Dream (read the dated entry the target cites): {context.dream}\n" if context.dream else ""
    severity_map = ", ".join(f"{persona} -> {severity}" for persona, severity in PERSONA_SEVERITY.items())
    return (
        f"EGM challenge, stage `{stage}`. You are the orchestrator; you do not review.\n\n"
        f"Spawn one fresh agent per reviewer, in parallel, with the Agent tool: {agents}. "
        "Do not use the Skill tool. Do not fork this conversation or resume a reviewer.\n\n"
        "Give every reviewer exactly these absolute paths and nothing else - no instruction "
        "files, no memory, no memlog, no URL, none of this prompt's other text:\n"
        f"  - target: {context.target}\n"
        f"{glossary}"
        f"{dream}"
        f"  - standard(s):\n{standards}\n\n"
        "Ask each reviewer for what does not make sense, what is assumed but never written, and "
        "what is promised but never tested in the target, judged against the standard(s).\n\n"
        f"When every reviewer has answered, write ONE JSON file to {report_path} with this shape "
        f"and nothing else in it:\n{_REPORT_SCHEMA_HINT}\n"
        f"Write each reviewer's severity with this map and no other: {severity_map}.\n"
        "Number findings F1, F2, ... across all reviewers; drop exact duplicates. Write no other "
        "file and edit nothing in the repository."
    )


@dataclass(frozen=True)
class ReportFinding:
    id: str
    reviewer: str
    severity: str
    claim: str
    evidence: str
    resolution: str = ""
    reason: str = ""


@dataclass(frozen=True)
class ChallengeReport:
    stage: str
    target: str
    reviewers: tuple[str, ...]
    findings: tuple[ReportFinding, ...]
    project: str = ""
    spec_workspace: str = ""
    # Story 113.13: the Spec folder that governs a rules target outside its run's station, when one does.
    owner_override: str = ""
    # Story 113.19: the rule that chose the run's Dream entry, kept here so a resumed sweep reports what really ran.
    dream_choice: str = ""

    def to_json(self) -> str:
        return json.dumps(
            {
                "stage": self.stage,
                "target": self.target,
                "project": self.project,
                "spec_workspace": self.spec_workspace,
                **({"owner_override": self.owner_override} if self.owner_override else {}),
                **({"dream_choice": self.dream_choice} if self.dream_choice else {}),
                "reviewers": list(self.reviewers),
                "findings": [
                    {
                        "id": f.id,
                        "reviewer": f.reviewer,
                        "severity": f.severity,
                        "claim": f.claim,
                        "evidence": f.evidence,
                        **({"resolution": f.resolution} if f.resolution else {}),
                        **({"reason": f.reason} if f.reason else {}),
                    }
                    for f in self.findings
                ],
            },
            indent=2,
            sort_keys=False,
        )


class ReportError(PyforgeError, ValueError):
    """The session's report is missing a field or malformed."""


def parse_report(text: str) -> ChallengeReport:
    try:
        data = json.loads(text)
    except json.JSONDecodeError as exc:
        raise ReportError(f"report is not JSON: {exc}") from exc
    if not isinstance(data, Mapping):
        raise ReportError("report is not a JSON object")
    stage = data.get("stage")
    if stage not in STAGES:
        raise ReportError(f"report stage {stage!r} is not one of {STAGES}")
    raw_findings = data.get("findings")
    if not isinstance(raw_findings, list):
        raise ReportError("report has no findings list")
    findings: list[ReportFinding] = []
    seen: set[str] = set()
    for item in raw_findings:
        if not isinstance(item, Mapping):
            raise ReportError("a finding is not an object")
        fid = str(item.get("id") or "").strip()
        if not fid or fid in seen:
            raise ReportError(f"finding id {fid!r} is empty or repeated")
        seen.add(fid)
        severity = str(item.get("severity") or "").lower()
        if severity not in SEVERITIES:
            raise ReportError(f"finding {fid} severity {severity!r} is not one of {SEVERITIES}")
        findings.append(
            ReportFinding(
                id=fid,
                reviewer=str(item.get("reviewer") or ""),
                severity=severity,
                claim=str(item.get("claim") or ""),
                evidence=str(item.get("evidence") or ""),
                resolution=str(item.get("resolution") or ""),
                reason=str(item.get("reason") or ""),
            )
        )
    reviewers = data.get("reviewers") or []
    return ChallengeReport(
        stage=str(stage),
        target=str(data.get("target") or ""),
        reviewers=tuple(str(r) for r in reviewers) if isinstance(reviewers, list) else (),
        findings=tuple(findings),
        project=str(data.get("project") or ""),
        spec_workspace=str(data.get("spec_workspace") or ""),
        owner_override=str(data.get("owner_override") or ""),
        dream_choice=str(data.get("dream_choice") or ""),
    )


def unevaluable_reason(report: ChallengeReport, *, stage: str, personas: Sequence[str]) -> str | None:
    """Why a parsed report cannot be read as the requested review (CAP-298), else ``None``.

    The orchestrator writes the report's ``reviewers`` list itself, so a report that omits a
    dispatched reviewer, lists none, or names another stage did not fully run: unevaluable,
    never clean -- whatever its finding count."""
    if report.stage != stage:
        return f"report stage {report.stage!r} is not the requested {stage!r}"
    listed = {reviewer.strip() for reviewer in report.reviewers}
    if not listed - {""}:
        return "report lists no reviewers"
    missing = [agent_type(p) for p in personas if agent_type(p) not in listed]
    if missing:
        return f"report omits dispatched reviewer(s) {', '.join(missing)}"
    return None


# The finding code a red readiness review carries (CAP-300; ``cli/dispatch.py``'s launch hook, WARN).
READINESS_RED_CODE = "MRS-DISP-067"


def _count(value: object) -> int:
    return value if isinstance(value, int) and not isinstance(value, bool) and value >= 0 else 0


def readiness_view(payload: Mapping[str, object]) -> dict[str, object]:
    """The launch intent's ``readiness_challenge`` payload as ``marshal status`` and ``marshal
    watch`` show it (CAP-300): the report path, the counts, and ``red`` -- the review reported a
    finding or could not run, the same rule that raises ``MRS-DISP-067`` at launch -- with the
    code when red. Idempotent: a view reads back as itself."""
    error = str(payload.get("error") or "")
    findings = _count(payload.get("findings"))
    view: dict[str, object] = {
        "report": str(payload.get("report") or ""),
        "findings": findings,
        "high": _count(payload.get("high")),
        "error": error,
        "red": bool(error) or findings > 0,
    }
    if view["red"]:
        view["code"] = READINESS_RED_CODE
    return view


def readiness_text(view: Mapping[str, object]) -> str:
    """One line for a text renderer: ``clean`` or ``red MRS-DISP-067``, the detail, the report."""
    report = str(view.get("report") or "") or "(none)"
    if not view.get("red"):
        return f"clean, report {report}"
    detail = " ".join(str(view.get("error") or "").split()) or (
        f"{view.get('findings')} finding(s), {view.get('high')} high"
    )
    return f"red {view.get('code') or READINESS_RED_CODE}: {detail}; report {report}"


def with_provenance(
    report: ChallengeReport, *, project: str, spec_workspace: str, owner_override: str = "", dream_choice: str = ""
) -> ChallengeReport:
    """Stamp the run's project and the owning Spec folder; ``owner_override`` records a rules
    target's governor when it is not the project's own Spec (Story 113.13), and ``dream_choice`` the rule that chose
    the run's Dream entry (Story 113.19). ``resolve`` checks ``spec_workspace`` and ``owner_override`` against
    ``--project`` and never takes its write target from them (CAP-303)."""
    return ChallengeReport(
        stage=report.stage,
        target=report.target,
        reviewers=report.reviewers,
        findings=report.findings,
        project=project,
        spec_workspace=spec_workspace,
        owner_override=owner_override,
        dream_choice=dream_choice,
    )


@dataclass(frozen=True)
class Resolution:
    report: ChallengeReport
    # Marshal Story 139.12 (CAP-303, operator ruling 2026-12-07 (ap)): one printed line per accepted finding, the text
    # ``bmad-agent-po`` is handed; it is written nowhere.
    accepted_lines: tuple[str, ...]


def resolve(
    report: ChallengeReport,
    *,
    accept: Mapping[str, str],
    reject: Mapping[str, str],
    report_path: str,
) -> Resolution:
    """The resolve bridge's arithmetic (CAP-303): one printed line per accepted finding (marshal Story 139.12: the
    hand-off to ``bmad-agent-po``, never a memlog line); accepted and rejected ids, with the operator's note or
    reason, written back into the report. An id the report does not carry, or one both accepted and rejected, is
    refused."""
    known = {f.id for f in report.findings}
    unknown = sorted((set(accept) | set(reject)) - known)
    if unknown:
        raise ReportError(f"finding id(s) not in the report: {', '.join(unknown)}")
    both = sorted(set(accept) & set(reject))
    if both:
        raise ReportError(f"finding id(s) both accepted and rejected: {', '.join(both)}")
    done = sorted(f.id for f in report.findings if f.resolution and (f.id in accept or f.id in reject))
    if done:
        raise ReportError(f"finding id(s) already resolved: {', '.join(done)}")
    findings: list[ReportFinding] = []
    lines: list[str] = []
    for f in report.findings:
        if f.id in accept:
            note = accept[f.id].strip()
            lines.append(
                f"EGM challenge finding {f.id} accepted ({report.stage} stage, {f.severity}, {f.reviewer}): "
                f"{f.claim}{' Operator: ' + note if note else ''} Evidence: {f.evidence}. Report: {report_path}."
            )
            findings.append(_resolved(f, "accepted", note))
        elif f.id in reject:
            findings.append(_resolved(f, "rejected", reject[f.id].strip()))
        else:
            findings.append(f)
    resolved = ChallengeReport(
        stage=report.stage,
        target=report.target,
        reviewers=report.reviewers,
        findings=tuple(findings),
        project=report.project,
        spec_workspace=report.spec_workspace,
        owner_override=report.owner_override,
    )
    return Resolution(report=resolved, accepted_lines=tuple(lines))


def _resolved(f: ReportFinding, resolution: str, reason: str) -> ReportFinding:
    return ReportFinding(
        id=f.id,
        reviewer=f.reviewer,
        severity=f.severity,
        claim=f.claim,
        evidence=f.evidence,
        resolution=resolution,
        reason=reason,
    )


def parse_id_notes(entries: Sequence[str]) -> dict[str, str]:
    """``F3`` or ``F3:the operator's reason`` -> ``{"F3": "the operator's reason"}``."""
    result: dict[str, str] = {}
    for entry in entries:
        fid, _sep, note = entry.partition(":")
        fid = fid.strip()
        if not fid:
            raise ReportError(f"empty finding id in {entry!r}")
        result[fid] = note.strip()
    return result


def fleet_summary(station_reports: Mapping[str, Sequence[ChallengeReport]]) -> str:
    """The audit's fleet summary (CAP-302): counts per station and stage with the rule that chose each run's Dream
    entry, how many runs took the weak ``newest`` rule, then every high-severity finding, as Markdown."""
    lines = [
        "# EGM audit — fleet summary",
        "",
        "| Station | Stage | Findings | High | Dream choice |",
        "|---|---|---:|---:|---|",
    ]
    highs: list[str] = []
    choices: list[str] = []
    for station in sorted(station_reports):
        for report in station_reports[station]:
            high = [f for f in report.findings if f.severity == "high"]
            choice = report.dream_choice or "—"
            lines.append(f"| {station} | {report.stage} | {len(report.findings)} | {len(high)} | {choice} |")
            highs.extend(f"- **{station} / {report.stage} / {f.id}** — {f.claim} ({f.evidence})" for f in high)
            choices += [report.dream_choice] if report.dream_choice else []
    if choices:
        unknown = choices.count(DREAM_UNKNOWN)
        kept = f" {unknown} kept report{'' if unknown == 1 else 's'} recorded no rule." if unknown else ""
        lines += [
            "",
            f"**Dream context:** {choices.count(DREAM_NEWEST)} of {len(choices)} runs that read a Dream entry took "
            "`newest`, an entry their slice neither cites nor is named by, so treat a broken-link finding from those "
            f"runs as unverified.{kept}",
        ]
    lines += ["", "## High-severity findings", "", *(highs or ["_None._"])]
    return "\n".join(lines) + "\n"


# --- the section selector (Story 113.14, CAP-302) -------------------------------------------------------
#
# A whole SPEC.md, epics.md or Dream outgrows one reviewer's context (marshal's epics.md is over 1 MB), so a
# review takes a slice: a CAP range of a Spec, an epic range of an epics.md, or one heading's section. Each
# selection returns exactly that text; the CLI writes it into a Tier-3 file and hands the reviewer its path.
# Marshal Story 139.12: after the move to v7 a capability is a requirement line of an initiative ticket,
# ``- <PREFIX>-CAP-<n>: <text>``, and a selector names its Spec's prefix; an epic is an ``[[epic]]`` table of an
# initiative's ``tickets.toml``.


class SelectorError(PyforgeError, ValueError):
    """A section selector that does not parse, or names no section of its source."""


# A Spec's prefix as the capability id map writes it: uppercase, a letter first, at most six characters.
_PREFIX = r"[A-Z][A-Z0-9]{0,5}"
_CAP_SELECTOR = re.compile(rf"(?:(?P<p1>{_PREFIX})-)?CAP-(?P<a>\d+)(?:\.\.(?:(?P<p2>{_PREFIX})-)?CAP-(?P<b>\d+))?")
_EPIC_ITEM = re.compile(r"(\d+)(?:\.\.(\d+))?")
_HEADING_PREFIX = "heading:"
# ``heading:<text>#N`` picks the Nth (1-based) heading that matches; a ``#`` after whitespace is heading text.
_HEADING_OCCURRENCE = re.compile(r"(?P<text>.*\S)#(?P<n>\d+)")
_EPIC_PREFIX = "epic:"
# A capability is defined by a requirement line of an initiative ticket (the fold's form, steward Story 164.4). A
# Constraint bullet that starts ``- **MARSHL-CAP-3 keeps ...`` names one without defining it: the colon after the id
# is load-bearing.
_REQUIREMENT = re.compile(rf"^- (?P<prefix>{_PREFIX})-CAP-(?P<n>\d+): ")
_EPIC_SECTION = re.compile(r"^## Epic (\d+)\b")
_MD_HEADING = re.compile(r"^(#{1,6}) (.+?)\s*$")
_FENCE = re.compile(r"^ {0,3}(```|~~~)")
_DATE = r"\d{4}-\d{2}-\d{2}"
_CITED_TITLE = r"(?: \((?P<paren>[^()]*)\)| \*(?P<star>[^*]+)\*)?"
# Every form a live Spec cites a Dream entry in (Story 113.19). The groups other than ``date`` hold its title.
_DREAM_CITATIONS = (
    # Dream entry <date> (<title>), Dream <date>, *<title>*, Dream § <date> *<title>*, Dream's <date> entry *<title>*
    re.compile(rf"Dream(?:'s)?(?: entry| §)? (?P<date>{_DATE})(?: entry)?,?{_CITED_TITLE}"),
    # § Realization log, the <date> bullet *<title>*
    re.compile(rf"Realization log, the (?P<date>{_DATE}) bullet{_CITED_TITLE}"),
    # § Realization log, the bullet *<date> (<note>) — <title>*
    re.compile(rf"Realization log, the bullet \*(?P<date>{_DATE})[^*—]*(?:— (?P<star>[^*]+))?\*"),
    # minted <date> from the Dream entry "<title>"
    re.compile(rf'minted (?P<date>{_DATE}) from the Dream entry "(?P<quote>[^"]+)"'),
)
_DATED_HEADING = re.compile(rf"^({_DATE})\b")
_DATED_BULLET = re.compile(rf"^- \*\*({_DATE})\b")
# A Dream bullet's link to what it minted: an arrow straight at a capability (``→ CAP-60 / CAP-61``, ``→ spec-pyforge-x
# CAP-24 / Epic 14``), to the end of that sentence. An arrow at anything else is prose (``6.11.0 → 6.12.0``).
_MINT_ARROW = re.compile(r"→ ((?:spec-[a-z0-9-]+ )?CAP-\d.*?)(?:\.(?:\s|$)|$)")
# A CAP mention in prose or an epic heading: one id, or a range. ``..``, an en dash or an em dash may take a bare
# number on the right (``CAP-90..93``); a hyphen joins a range only with ``CAP-`` on the right (``CAP-90-CAP-93``),
# so ``CAP-5-1`` or ``CAP-35-2026`` is the one id CAP-5 or CAP-35.
_CAP_MENTION = re.compile(r"(?<![\w-])CAP-(?P<first>\d+)(?:(?:\.\.|[–—])(?P<last>(?:CAP-)?\d+)|-(?P<capped>CAP-\d+))?")
# A range spans at most this many CAPs; a longer or reversed one is no range (``CAP-35—2026-10-31`` is not 1,992
# CAPs): only the ids written as ``CAP-n`` count.
MAX_CAP_RANGE_SPAN = 500
# The qualifier written straight before a mention: ``<word>:CAP-n`` or ``spec-<slug> CAP-n``.
_COLON_QUALIFIER = re.compile(r"([A-Za-z][\w-]*):$")
_SPACE_QUALIFIER = re.compile(r"\b(spec-[a-z0-9](?:[a-z0-9-]*[a-z0-9])?) $")
_SLUG_UNSAFE = re.compile(r"[^A-Za-z0-9._-]+")


@dataclass(frozen=True)
class Selector:
    """A parsed ``--section`` / ``--dream-section`` value: ``<PREFIX>-CAP-a..<PREFIX>-CAP-b`` (or a bare ``CAP-a``,
    which the CLI resolves or refuses), ``epic:N[..M][,...]`` or ``heading:<text>[#N]``. ``ranges`` holds inclusive
    ``(first, last)`` number pairs for the two range kinds; ``prefix`` is a capability selector's Spec prefix, empty
    when it was written bare."""

    kind: str
    ranges: tuple[tuple[int, int], ...] = ()
    heading: str = ""
    occurrence: int = 0  # heading:<text>#N -- the Nth matching heading (1-based); 0 means the match must be unique
    prefix: str = ""

    @property
    def slug(self) -> str:
        """A filename-safe name for the slice this selector cuts."""
        if self.kind == "caps":
            ((first, last),) = self.ranges
            cap = f"{self.prefix}-CAP-" if self.prefix else "CAP-"
            return f"{cap}{first}" if first == last else f"{cap}{first}..{cap}{last}"
        if self.kind == "epics":
            return "epic-" + ",".join(str(a) if a == b else f"{a}..{b}" for a, b in self.ranges)
        name = "heading-" + (_SLUG_UNSAFE.sub("-", self.heading).strip("-")[:80] or "section")
        return f"{name}--{self.occurrence}" if self.occurrence else name


def _ordered(first: int, last: int, raw: str) -> tuple[int, int]:
    if first > last:
        raise SelectorError(f"selector {raw!r}: {first} comes after {last}")
    return first, last


def parse_selector(raw: str) -> Selector:
    """Parse one selector; anything that is not one of the three forms is a ``SelectorError``, and so is a
    capability range whose two ends carry different prefixes."""
    text = raw.strip()
    cap = _CAP_SELECTOR.fullmatch(text)
    if cap:
        first = int(cap["a"])
        if cap["b"] is not None and cap["p1"] != cap["p2"]:
            raise SelectorError(f"selector {raw!r}: both ends of a capability range carry one prefix")
        return Selector(kind="caps", ranges=(_ordered(first, int(cap["b"] or first), raw),), prefix=cap["p1"] or "")
    if text.startswith(_EPIC_PREFIX):
        ranges: list[tuple[int, int]] = []
        for item in text[len(_EPIC_PREFIX) :].split(","):
            match = _EPIC_ITEM.fullmatch(item.strip())
            if match is None:
                raise SelectorError(f"selector {raw!r}: {item.strip()!r} is not an epic number or N..M range")
            first = int(match.group(1))
            ranges.append(_ordered(first, int(match.group(2) or first), raw))
        return Selector(kind="epics", ranges=tuple(ranges))
    heading = text[len(_HEADING_PREFIX) :].strip() if text.startswith(_HEADING_PREFIX) else ""
    if heading:
        occurrence = _HEADING_OCCURRENCE.fullmatch(heading)
        if occurrence is None:
            return Selector(kind="heading", heading=heading)
        if int(occurrence.group("n")) < 1:
            raise SelectorError(f"selector {raw!r}: #{occurrence.group('n')} -- occurrences count from 1")
        return Selector(kind="heading", heading=occurrence.group("text"), occurrence=int(occurrence.group("n")))
    raise SelectorError(
        f"selector {raw!r} is none of <PREFIX>-CAP-<a>..<PREFIX>-CAP-<b>, epic:<n>[..<m>][,...] or heading:<text>[#<n>]"
    )


def _trimmed(lines: Sequence[str], start: int, end: int) -> str:
    while end > start and not lines[end - 1].strip():
        end -= 1
    return "\n".join(lines[start:end]) + "\n"


def _fenced(lines: Sequence[str]) -> list[bool]:
    """Per line, whether it is a fence line or inside a fenced code block (where nothing is a heading or a CAP)."""
    flags: list[bool] = []
    inside = False
    for line in lines:
        fence = _FENCE.match(line) is not None
        flags.append(inside or fence)
        inside = inside != fence
    return flags


def _headings(lines: Sequence[str]) -> list[tuple[int, int, str]]:
    """``(line index, level, text)`` of every Markdown heading outside a fenced code block."""
    found: list[tuple[int, int, str]] = []
    for index, (line, fenced) in enumerate(zip(lines, _fenced(lines), strict=True)):
        match = None if fenced else _MD_HEADING.match(line)
        if match:
            found.append((index, len(match.group(1)), match.group(2)))
    return found


def _is_dream_entry(heading: tuple[int, int, str]) -> bool:
    return heading[1] == 2 and _DATED_HEADING.match(heading[2]) is not None


def _section_end(lines: Sequence[str], headings: Sequence[tuple[int, int, str]], at: int) -> int:
    """The line after heading ``at``'s section: the next heading of the same or a higher level, else the end. A
    dated ``## <YYYY-MM-DD> ...`` Dream entry runs to the next dated entry, so a folded entry keeps the body under
    its own ``## <title>`` heading."""
    level = headings[at][1]
    entry = _is_dream_entry(headings[at])
    for later in headings[at + 1 :]:
        if entry and later[1] == 2 and not _is_dream_entry(later):
            continue
        if later[1] <= level:
            return later[0]
    return len(lines)


def requirement_blocks(text: str) -> list[tuple[str, int, str]]:
    """Each capability an initiative ticket defines, in file order: ``(prefix, number, block)``. A block is the
    ``- <PREFIX>-CAP-<n>: `` line and the indented lines under it, up to the next line that starts at column 0
    (marshal Story 139.12). Inside a fenced code block no line defines one."""
    lines = text.splitlines()
    found: list[tuple[str, int, str]] = []
    for index, (line, fenced) in enumerate(zip(lines, _fenced(lines), strict=True)):
        match = None if fenced else _REQUIREMENT.match(line)
        if not match:
            continue
        end = index + 1
        while end < len(lines) and (not lines[end].strip() or lines[end][0].isspace()):
            end += 1
        found.append((match["prefix"], int(match["n"]), _trimmed(lines, index, end)))
    return found


def _select_caps(text: str, selector: Selector) -> str:
    if not selector.prefix:
        raise SelectorError("a capability selector names its Spec's prefix: <PREFIX>-CAP-<n>")
    ((first, last),) = selector.ranges
    blocks = [(number, block) for prefix, number, block in requirement_blocks(text) if prefix == selector.prefix]
    defined = {number for number, _block in blocks}
    missing = [f"{selector.prefix}-CAP-{n}" for n in dict.fromkeys((first, last)) if n not in defined]
    if missing:
        raise SelectorError(f"{' and '.join(missing)} defined by no requirement line here")
    return "".join(block for number, block in blocks if first <= number <= last)


def _select_epics(text: str, ranges: Sequence[tuple[int, int]]) -> str:
    lines = text.splitlines()
    headings = _headings(lines)
    sections: list[tuple[int, str]] = []
    for at, (index, level, _heading) in enumerate(headings):
        match = _EPIC_SECTION.match(lines[index])
        if level == 2 and match:
            sections.append((int(match.group(1)), _trimmed(lines, index, _section_end(lines, headings, at))))
    for first, last in ranges:
        if not any(first <= number <= last for number, _section in sections):
            shown = str(first) if first == last else f"{first}..{last}"
            raise SelectorError(f"no '## Epic {shown}' heading in this epics file")
    return "".join(section for number, section in sections if any(a <= number <= b for a, b in ranges))


def _select_heading(text: str, wanted: str, occurrence: int = 0) -> str:
    lines = text.splitlines()
    headings = _headings(lines)
    exact = [at for at, (_i, _l, heading) in enumerate(headings) if heading == wanted]
    chosen = exact or [at for at, (_i, _l, heading) in enumerate(headings) if heading.startswith(wanted)]
    if not chosen:
        raise SelectorError(f"no heading is, or starts with, {wanted!r}")
    if occurrence:
        if occurrence > len(chosen):
            raise SelectorError(f"heading:{wanted}#{occurrence}: only {len(chosen)} heading(s) match {wanted!r}")
        at = chosen[occurrence - 1]
    elif len(chosen) > 1:
        shown = "; ".join(repr(headings[at][2]) for at in chosen[:5])
        raise SelectorError(
            f"{len(chosen)} headings match {wanted!r} ({shown}); give more of the heading, or pick the Nth in file "
            f"order with heading:{wanted}#N (1-based)"
        )
    else:
        (at,) = chosen
    return _trimmed(lines, headings[at][0], _section_end(lines, headings, at))


def select_section(text: str, selector: Selector) -> str:
    """Exactly the section ``selector`` names: every requirement line of its prefix in its range (an initiative
    ticket), every ``## Epic N`` section in its ranges (a Markdown epics file; an initiative's ``tickets.toml`` is cut
    by ``select_epic_tables``) or the one heading's section through its end (any Markdown)."""
    if selector.kind == "caps":
        return _select_caps(text, selector)
    if selector.kind == "epics":
        return _select_epics(text, selector.ranges)
    return _select_heading(text, selector.heading, selector.occurrence)


@dataclass(frozen=True)
class CapSlice:
    """A station's newest capability slice (operator ruling 2026-11-01): ``<prefix>-CAP-first..last`` and the Dream
    entry it cites."""

    first: int
    last: int
    dream_date: str = ""
    dream_title: str = ""
    prefix: str = ""

    @property
    def selector(self) -> Selector:
        return Selector(kind="caps", ranges=((self.first, self.last),), prefix=self.prefix)

    @property
    def ids(self) -> frozenset[str]:
        return frozenset(f"{self.prefix}-CAP-{n}" for n in range(self.first, self.last + 1))


def _dream_citations(text: str) -> list[tuple[str, str]]:
    """``(date, title)`` of every Dream entry ``text`` cites, in the order it cites them, the title ``""`` when it
    names none."""
    matches = sorted(
        (match for pattern in _DREAM_CITATIONS for match in pattern.finditer(text)), key=lambda match: match.start()
    )
    return [
        (match["date"], next((v.strip() for k, v in match.groupdict().items() if k != "date" and v), ""))
        for match in matches
    ]


def newest_requirement_slice(ticket_text: str, prefix: str, provenance: Mapping[str, str]) -> CapSlice | None:
    """A station's newest capability slice from its initiative ticket (marshal Story 139.12): the highest-numbered
    ``<prefix>-CAP-n`` requirement line and the contiguous run immediately below it whose provenance cites the same
    newest dated Dream entry, in any ``_DREAM_CITATIONS`` form (a capability that cites none is a slice of one).
    ``provenance`` maps a prefixed id to what the capability id map keeps of where it came from (the folded lines
    carry none). ``None`` when the ticket defines no capability of ``prefix``."""
    numbers = sorted({number for found, number, _block in requirement_blocks(ticket_text) if found == prefix})
    if not numbers:
        return None
    cited = {number: _dream_citations(provenance.get(f"{prefix}-CAP-{number}", "")) for number in numbers}
    newest = numbers[-1]
    dates = {date for date, _title in cited[newest]}
    if not dates:
        return CapSlice(first=newest, last=newest, prefix=prefix)
    date = max(dates)
    first = newest
    while first - 1 in cited and any(entry == date for entry, _title in cited[first - 1]):
        first -= 1
    titles = [title for number in range(first, newest + 1) for entry, title in cited[number] if entry == date and title]
    return CapSlice(first=first, last=newest, dream_date=date, dream_title=titles[0] if titles else "", prefix=prefix)


def caps_named_in(text: str, own_spec: str) -> set[int]:
    """The CAP numbers ``text`` (an epic heading, a Dream entry) names on ``own_spec`` (``spec-pyforge-<station>``).
    A mention is one whole id (``CAP-35``, never ``CAP-350``) or a range (``CAP-90..CAP-93``, ``CAP-90–93``,
    ``CAP-90-CAP-93``; ``_CAP_MENTION``, at most ``MAX_CAP_RANGE_SPAN`` CAPs, never reversed -- otherwise only the
    ids written as ``CAP-n`` count), and it is the station's own when bare or qualified straight before it by the
    station's own Spec,
    long name or short name (``spec-pyforge-mason:CAP-35``, ``spec-pyforge-mason CAP-35``, ``mason:CAP-35``). Any
    other qualifier makes it foreign (``spec-pyforge-x CAP-35``, ``pyforge-core:CAP-35``, ``fnd:CAP-12``); a
    qualifier binds only the mention it touches, so in ``spec-pyforge-x CAP-3, CAP-93`` CAP-93 is the station's."""
    slug = own_spec.removeprefix("spec-")
    own = {own_spec, slug, slug.removeprefix("pyforge-")}
    named: set[int] = set()
    for match in _CAP_MENTION.finditer(text):
        before = text[max(0, match.start() - 80) : match.start()]
        qualifier = _COLON_QUALIFIER.search(before) or _SPACE_QUALIFIER.search(before)
        if qualifier is not None and qualifier.group(1) not in own:
            continue
        named.update(_mentioned(match))
    return named


def _mentioned(match: re.Match[str]) -> set[int]:
    """The CAP numbers one ``_CAP_MENTION`` names: its range when forward and at most ``MAX_CAP_RANGE_SPAN`` long,
    else only the ids written as ``CAP-n`` (the left one, and the right one when it carries ``CAP-``)."""
    first = int(match.group("first"))
    right = match.group("last") or match.group("capped")
    if right is None:
        return {first}
    last = int(right.removeprefix("CAP-"))
    if first <= last and last - first < MAX_CAP_RANGE_SPAN:
        return set(range(first, last + 1))
    return {first, last} if right.startswith("CAP-") else {first}


def _epics(text: str) -> list[Mapping[str, object]]:
    try:
        data = tomllib.loads(text)
    except tomllib.TOMLDecodeError as exc:
        raise SelectorError(f"not a tickets.toml: {exc}") from exc
    tables = data.get("epic", [])
    if not isinstance(tables, list) or not all(isinstance(table, Mapping) for table in tables):
        raise SelectorError("its `epic` key is not an array of [[epic]] tables")
    for table in tables:
        if not isinstance(table.get("id"), int) or isinstance(table.get("id"), bool):
            raise SelectorError(f"an [[epic]] table has no integer id: {dict(table)!r}")
    return tables


def epic_tables(text: str) -> list[tuple[int, str, str]]:
    """Each ``[[epic]]`` table of an initiative's ``tickets.toml`` (marshal Story 139.12): ``(id, slug, its text as
    written)``. A file that does not parse, or a table with no integer id, is a ``SelectorError``."""
    tables = _epics(text)
    lines = text.splitlines()
    starts = [index for index, line in enumerate(lines) if line.strip() == "[[epic]]"]
    if len(starts) != len(tables):
        raise SelectorError("its [[epic]] tables are not each opened by a `[[epic]]` line")
    ends = [*starts[1:], len(lines)] if starts else []
    return [
        (int(str(table["id"])), str(table.get("slug", "")), _trimmed(lines, start, end))
        for table, start, end in zip(tables, starts, ends, strict=True)
    ]


def select_epic_tables(text: str, ranges: Sequence[tuple[int, int]]) -> list[tuple[int, str, str]]:
    """The ``[[epic]]`` tables whose ids fall in ``ranges``; a range that names no table is a ``SelectorError``."""
    tables = epic_tables(text)
    for first, last in ranges:
        if not any(first <= number <= last for number, _slug, _text in tables):
            shown = str(first) if first == last else f"{first}..{last}"
            raise SelectorError(f"no [[epic]] with id {shown} in this tickets.toml")
    return [table for table in tables if any(a <= table[0] <= b for a, b in ranges)]


def epics_covering(breakdown_text: str, cap_slice: CapSlice) -> Selector | None:
    """The epic range that decomposes ``cap_slice``: each ``[[epic]]`` of an initiative's ``tickets.toml`` whose
    ``covers`` names one of its prefixed ids (marshal Story 139.12); ``None`` when none does."""
    wanted = cap_slice.ids
    numbers: set[int] = set()
    for table in _epics(breakdown_text):
        covers = table.get("covers")
        if isinstance(covers, list) and wanted & {str(cap) for cap in covers}:
            numbers.add(int(str(table["id"])))
    return Selector(kind="epics", ranges=tuple((n, n) for n in sorted(numbers))) if numbers else None


# A plan's or story file's ``surface:`` flow list, and a converted entry's ``**Surface:**`` line (marshal Story
# 139.12): the drift stage reads the ``src/`` paths they name.
_SURFACE_FLOW = re.compile(r"^surface:[ \t]*\[(?P<items>[^\]\n]*)\]", re.M)
_SRC_TICKED = re.compile(r"`(?P<path>src/[^`\s]+)`")


def surface_sources(text: str) -> list[str]:
    """The ``src/`` paths ``text`` names as a surface, in the order written, each once: the items of a ``surface:``
    flow list and the backticked paths of a ``**Surface:**`` line."""
    found: list[str] = []
    for match in _SURFACE_FLOW.finditer(text):
        items = (item.strip().strip("\"'") for item in match["items"].split(","))
        found.extend(item for item in items if item.startswith("src/"))
    for line in text.splitlines():
        if line.lstrip().startswith("**Surface:**"):
            found.extend(match["path"] for match in _SRC_TICKED.finditer(line))
    return list(dict.fromkeys(found))


# Story 113.14: which rule chose a slice's Dream entry, recorded on the run so a reader can tell a weak fallback.
DREAM_CITED = "cited"  # the slice cites a Dream entry, in any ``_DREAM_CITATIONS`` form
DREAM_NAMES_CAP = "names-cap"  # it cites none; a dated entry names one of its CAPs (``dream_entry_section``'s tiers)
DREAM_NEWEST = "newest"  # it cites none and nothing names one: the newest dated entry
DREAM_UNKNOWN = "unknown"  # a kept report from before Story 113.19, whose run read a Dream entry by an unrecorded rule


def names_cap(text: str, caps: Collection[int], own_spec: str) -> bool:
    """Whether ``text`` names one of ``caps`` on ``own_spec``, by ``caps_named_in``'s rule."""
    return not caps_named_in(text, own_spec).isdisjoint(caps)


@dataclass(frozen=True)
class _DreamEntry:
    """A dated place in a Dream that can serve as a slice's Dream context: a ``## <date> ...`` heading's section or a
    dated bullet (Story 113.19). ``label`` is the heading, or the bullet's bold lead on one line; it starts with the
    date. ``own`` is the text without the dated bullets a heading's section runs through."""

    date: str
    label: str
    text: str
    own: str


def _bullet_spans(lines: Sequence[str]) -> list[tuple[int, int, str]]:
    """``(first line, line after, date)`` of every dated bullet of a Dream, wherever it sits (a Realization log or a
    fold section; a station's Spec cites both): a ``- **<YYYY-MM-DD> ...`` line outside a fenced code block and the
    lines under it, blank ones included, up to the next line at column 0."""
    fenced = _fenced(lines)
    spans: list[tuple[int, int, str]] = []
    for start, line in enumerate(lines):
        match = None if fenced[start] else _DATED_BULLET.match(line)
        if match is not None:
            rest = range(start + 1, len(lines))
            stop = next((n for n in rest if lines[n].strip() and not lines[n][0].isspace()), len(lines))
            spans.append((start, stop, match.group(1)))
    return spans


def _heading_entries(
    lines: Sequence[str], headings: Sequence[tuple[int, int, str]], spans: Sequence[tuple[int, int, str]]
) -> list[_DreamEntry]:
    in_bullet = {line for start, stop, _date in spans for line in range(start, stop)}
    entries: list[_DreamEntry] = []
    for at, (index, level, heading) in enumerate(headings):
        match = _DATED_HEADING.match(heading) if level == 2 else None
        if match is not None:
            end = _section_end(lines, headings, at)
            own = "\n".join(lines[line] for line in range(index, end) if line not in in_bullet)
            entries.append(_DreamEntry(match.group(1), heading, _trimmed(lines, index, end), own))
    return entries


def _bullet_entries(lines: Sequence[str], spans: Sequence[tuple[int, int, str]]) -> list[_DreamEntry]:
    entries: list[_DreamEntry] = []
    for start, stop, date in spans:
        text = _trimmed(lines, start, stop)
        entries.append(_DreamEntry(date, " ".join(text.split()).split("**")[1], text, text))
    return entries


def _minted(bullet: str) -> str:
    """What ``bullet``'s arrows point at (``_MINT_ARROW``), one sentence each; backticks go, so a qualifier binds."""
    return " ".join(_MINT_ARROW.findall(" ".join(bullet.split()).replace("`", "")))


def _newest_entry(entries: Sequence[_DreamEntry]) -> _DreamEntry:
    """The newest of ``entries``; of those sharing a date, the last."""
    return max(enumerate(entries), key=lambda item: (item[1].date, item[0]))[1]


def dream_entry_section(
    dream_text: str,
    date: str = "",
    title: str = "",
    *,
    caps: Collection[int] = (),
    own_spec: str = "",
) -> tuple[str, str, str]:
    """``(label, section, choice)`` of the Dream entry a CAP slice takes (CAP-302). With a cited ``date`` (``cited``):
    of that date's headings and dated bullets, the first whose label carries ``title``, else the first bullet then
    heading whose body does, else the last heading of that date, else its last bullet. With none (``names-cap``): the
    newest dated heading whose own text names one of ``caps`` on ``own_spec``, else the newest dated bullet whose
    ``→`` points at one (the Dream's link to what it minted; ``_MINT_ARROW``), else the newest dated heading whose
    section names one only through a bullet it runs through, which may be an audit's log line. Else (``newest``): the
    newest dated heading, or bullet in a Dream with no dated heading. Of entries sharing a date, the last."""
    lines = dream_text.splitlines()
    headings = _headings(lines)
    spans = _bullet_spans(lines)
    entries, bullets = _heading_entries(lines, headings, spans), _bullet_entries(lines, spans)
    if not entries and not bullets:
        raise SelectorError("the Dream has no dated '## <YYYY-MM-DD> ...' entry and no dated bullet")
    if date:
        dated = [entry for entry in entries if entry.date == date]
        dated_bullets = [bullet for bullet in bullets if bullet.date == date]
        if not dated and not dated_bullets:
            raise SelectorError(f"no Dream entry heading or bullet is dated {date}")
        wanted = " ".join(title.split())
        titled = [entry for entry in (*dated, *dated_bullets) if wanted and wanted in entry.label] or [
            entry for entry in (*dated_bullets, *dated) if wanted and wanted in " ".join(entry.text.split())
        ]
        chosen, choice = (titled[0] if titled else (dated or dated_bullets)[-1]), DREAM_CITED
    else:

        def named(text: str) -> bool:
            return bool(caps) and names_cap(text, caps, own_spec)

        tiers = (
            [entry for entry in entries if named(entry.own)],
            [bullet for bullet in bullets if named(_minted(bullet.text))],
            [entry for entry in entries if named(entry.text)],
        )
        naming = next((tier for tier in tiers if tier), None)
        if naming:
            chosen, choice = _newest_entry(naming), DREAM_NAMES_CAP
        else:
            chosen, choice = _newest_entry(entries or bullets), DREAM_NEWEST
    return chosen.label, chosen.text, choice


# --- the capability id map (marshal Story 139.12) -----------------------------------------------------------------
#
# Steward Story 164.4 gives every Spec a prefix in ``docs/foundry/capability-id-map.yaml`` and keeps there what the
# fold carried of each capability. Marshal keeps no copy: the CLI reads the file whole and this reads its data.


class IdMapError(PyforgeError, ValueError):
    """The capability id map is missing its prefix table, or a row of it is malformed."""


@dataclass(frozen=True)
class PrefixRow:
    """One row of the map's ``prefixes`` table: the Spec a prefix is given to, its id space, the initiative folder the
    Spec folds into and the folder of its companions relative to that initiative (``.`` beside the ticket)."""

    prefix: str
    spec: str
    space: str
    initiative: str
    companions: str


@dataclass(frozen=True)
class IdMap:
    """The prefix table and, for each prefixed id the fold carried, its dated marker and provenance as one text."""

    prefixes: tuple[PrefixRow, ...]
    provenance: Mapping[str, str] = field(default_factory=dict)

    def row(self, prefix: str) -> PrefixRow | None:
        return next((row for row in self.prefixes if row.prefix == prefix), None)

    def own(self, spec: str) -> PrefixRow | None:
        """The row of ``spec``'s own capability numbers (space ``CAP``), the Spec given by its slug."""
        return next((row for row in self.prefixes if row.spec == spec and row.space == "CAP"), None)

    def held(self, initiative: str) -> tuple[str, ...]:
        """The prefixes whose Specs fold into the initiative folder named ``initiative``, in table order."""
        return tuple(row.prefix for row in self.prefixes if row.initiative == initiative)


_PREFIX_FIELDS = ("prefix", "spec", "space", "initiative", "companions")


def id_map_from(data: object) -> IdMap:
    """The map's data as ``yaml.safe_load`` returns it; a missing or malformed prefix table is an ``IdMapError``.
    A ``capabilities`` row that names no id is skipped: only provenance is read from that table."""
    if not isinstance(data, Mapping) or not isinstance(data.get("prefixes"), list):
        raise IdMapError("the capability id map has no `prefixes` table")
    rows: list[PrefixRow] = []
    for raw in data["prefixes"]:
        if not isinstance(raw, Mapping) or not all(
            isinstance(raw.get(key), str) and raw[key] for key in _PREFIX_FIELDS
        ):
            raise IdMapError(f"a `prefixes` row lacks one of {', '.join(_PREFIX_FIELDS)}: {raw!r}")
        if not re.fullmatch(_PREFIX, raw["prefix"]):
            raise IdMapError(f"{raw['prefix']!r} is no prefix: uppercase, a letter first, at most six characters")
        rows.append(PrefixRow(**{key: str(raw[key]) for key in _PREFIX_FIELDS}))
    provenance: dict[str, str] = {}
    capabilities = data.get("capabilities")
    for raw in capabilities if isinstance(capabilities, list) else []:
        if isinstance(raw, Mapping) and isinstance(raw.get("id"), str):
            text = " ".join(str(raw.get(key) or "") for key in ("marker", "provenance")).strip()
            provenance[raw["id"]] = text
    return IdMap(prefixes=tuple(rows), provenance=provenance)
