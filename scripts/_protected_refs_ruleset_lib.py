"""Render and compare GitHub rulesets declared from guild-roster protected_refs.

Shared by ``protected_refs_ruleset_check.py`` and its tests. The tracked
``docs/governance/rulesets/protected-refs.json`` is derived from the roster
alone (marshal:AD-12) — never hand-edited.

Every ruleset declares no bypass actor except where its roster entry names one in
``bypass``; the only actor type the roster may name is ``DeployKey``, and only on the
``refs/heads/gitops/`` entry (steward Story 118.9, STEWRD-CAP-178:
``refs/heads/gitops/**`` is written by ``nic``'s deploy key alone). GitHub's ``DeployKey``
actor admits every deploy key of the repository, so the live check also counts the
repository's write-enabled deploy keys.
"""
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
ROSTER_PATH = ROOT / "docs" / "governance" / "guild-roster.json"
DOCUMENT_PATH = ROOT / "docs" / "governance" / "rulesets" / "protected-refs.json"

TAG_RULES = ("deletion", "update", "non_fast_forward")
BRANCH_RULES_BY_KIND = {
    "operational-branch": ("deletion", "non_fast_forward"),
    "legacy": ("deletion",),
    "preserve-tag": TAG_RULES,
    "archive-tag": TAG_RULES,
    "cutover-tag": TAG_RULES,
}

RULESET_NAMES = {
    "branch_loop": "protected-refs-loop-branches",
    "branch_attempt": "protected-refs-attempt-preserve-branches",
    "tags": "protected-refs-tags",
    "restrict_creation": "protected-refs-restrict-preserve-branch-creation",
    "branch_gitops": "protected-refs-gitops-branches",
}

GITOPS_BRANCH_RULES = ("creation", "update", "deletion", "non_fast_forward")

# The one bypass actor type a roster entry may declare, rendered as GitHub's API spells it
# (``actor_id`` is null for ``DeployKey``).
BYPASS_ACTORS = {
    "DeployKey": {"actor_id": None, "actor_type": "DeployKey", "bypass_mode": "always"},
}
# The one roster entry a bypass actor may sit on: any other ref with a bypass is a finding.
GITOPS_BYPASS_REFNAME = "refs/heads/gitops/"


def _glob_from_prefix(prefix: str) -> str:
    """``refs/heads/loop/`` -> ``refs/heads/loop/**``; an entry with no trailing ``/`` is one exact ref
    (``refs/tags/pre-bmad-v7``, steward Story 165.9) and is named as itself, since its ``/**`` would leave the ref
    unprotected."""
    if prefix.endswith("/"):
        return prefix + "**"
    return prefix


def _rule_objects(types: tuple[str, ...]) -> list[dict[str, str]]:
    return [{"type": t} for t in types]


def load_roster(path: Path = ROSTER_PATH) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def expected_rules_for_entry(entry: dict[str, Any]) -> tuple[str, ...]:
    kind = entry["kind"]
    if "rules" in entry:
        rules = tuple(entry["rules"])
    else:
        rules = BRANCH_RULES_BY_KIND.get(kind, TAG_RULES)
    return rules


def bypass_actors_for_entry(entry: dict[str, Any]) -> list[dict[str, Any]]:
    """The bypass actors a roster entry declares; ``[]`` unless it names ``bypass``."""
    names = entry.get("bypass") or []
    unknown = [name for name in names if name not in BYPASS_ACTORS]
    if unknown:
        raise ValueError(f"{entry.get('refname')!r}: unsupported bypass actor type(s) {unknown!r}")
    if names and entry.get("refname") != GITOPS_BYPASS_REFNAME:
        raise ValueError(
            f"{entry.get('refname')!r}: only {GITOPS_BYPASS_REFNAME!r} may declare a bypass actor (the DeployKey "
            "bypass admits every deploy key, so it is the gitops branch's alone)"
        )
    return [dict(BYPASS_ACTORS[name]) for name in names]


def _ruleset_name_for_branch_rules(rules: tuple[str, ...]) -> str:
    if rules == GITOPS_BRANCH_RULES:
        return RULESET_NAMES["branch_gitops"]
    if rules == ("deletion", "non_fast_forward"):
        return RULESET_NAMES["branch_loop"]
    if rules == ("deletion",):
        return RULESET_NAMES["branch_attempt"]
    slug = "-".join(rules)
    return f"protected-refs-branches-{slug}"


def render_document(roster: dict[str, Any] | None = None) -> dict[str, Any]:
    roster = roster if roster is not None else load_roster()
    entries = roster["protected_refs"]
    branch_groups: dict[tuple[str, ...], list[str]] = {}
    branch_bypass: dict[tuple[str, ...], list[dict[str, Any]]] = {}
    tag_patterns: list[str] = []
    for entry in entries:
        refname = entry["refname"]
        rules = expected_rules_for_entry(entry)
        bypass = bypass_actors_for_entry(entry)
        if refname.startswith("refs/heads/"):
            if rules in branch_bypass and branch_bypass[rules] != bypass:
                raise ValueError(f"{refname!r}: entries sharing rules {rules!r} declare different bypass actors")
            branch_bypass[rules] = bypass
            branch_groups.setdefault(rules, []).append(_glob_from_prefix(refname))
        elif refname.startswith("refs/tags/"):
            tag_patterns.append(_glob_from_prefix(refname))
        else:
            raise ValueError(f"unsupported protected ref prefix: {refname!r}")

    rulesets: list[dict[str, Any]] = []
    for rules, patterns in sorted(branch_groups.items(), key=lambda kv: kv[0]):
        rulesets.append(
            {
                "name": _ruleset_name_for_branch_rules(rules),
                "target": "branch",
                "enforcement": "active",
                "conditions": {
                    "ref_name": {"include": sorted(patterns), "exclude": []}
                },
                "rules": _rule_objects(rules),
                "bypass_actors": branch_bypass[rules],
            }
        )
    if tag_patterns:
        rulesets.append(
            {
                "name": RULESET_NAMES["tags"],
                "target": "tag",
                "enforcement": "active",
                "conditions": {
                    "ref_name": {"include": sorted(tag_patterns), "exclude": []}
                },
                "rules": _rule_objects(TAG_RULES),
                "bypass_actors": [],
            }
        )
    rulesets.append(
        {
            "name": RULESET_NAMES["restrict_creation"],
            "target": "branch",
            "enforcement": "active",
            "conditions": {
                "ref_name": {
                    "include": [
                        "refs/heads/preserve/**",
                        "refs/heads/archive/**",
                    ],
                    "exclude": [],
                }
            },
            "rules": _rule_objects(("creation",)),
            "bypass_actors": [],
        }
    )
    return {
        "schema_version": 1,
        "source": "docs/governance/guild-roster.json",
        "rulesets": rulesets,
    }


def serialize_document(doc: dict[str, Any]) -> str:
    return json.dumps(doc, indent=2, sort_keys=True) + "\n"


def normalize_ruleset(raw: dict[str, Any]) -> dict[str, Any]:
    """Strip live-only fields for comparison."""
    conditions = raw.get("conditions") or {}
    ref_name = conditions.get("ref_name") or {}
    include = sorted(ref_name.get("include") or [])
    exclude = sorted(ref_name.get("exclude") or [])
    rules = raw.get("rules") or []
    rule_types = sorted(r.get("type") for r in rules if isinstance(r, dict))
    bypass = sorted(
        (
            {
                "actor_id": actor.get("actor_id"),
                "actor_type": actor.get("actor_type"),
                "bypass_mode": actor.get("bypass_mode", "always"),
            }
            for actor in raw.get("bypass_actors") or []
            if isinstance(actor, dict)
        ),
        key=lambda actor: (str(actor["actor_type"]), str(actor["actor_id"]), str(actor["bypass_mode"])),
    )
    return {
        "name": raw.get("name"),
        "target": raw.get("target"),
        "enforcement": raw.get("enforcement", "active"),
        "conditions": {"ref_name": {"include": include, "exclude": exclude}},
        "rules": rule_types,
        "bypass_actors": bypass,
    }


def rulesets_by_name(doc: dict[str, Any]) -> dict[str, dict[str, Any]]:
    out: dict[str, dict[str, Any]] = {}
    for rs in doc.get("rulesets", []):
        name = rs.get("name")
        if not name:
            continue
        out[name] = normalize_ruleset(rs)
    return out


def compare_ruleset_maps(
    declared: dict[str, dict[str, Any]],
    live: dict[str, dict[str, Any]],
) -> list[str]:
    diffs: list[str] = []
    declared_names = set(declared)
    live_names = set(live)
    for missing in sorted(declared_names - live_names):
        diffs.append(f"missing live ruleset named {missing!r}")
    for extra in sorted(live_names - declared_names):
        if extra.startswith("protected-refs-"):
            diffs.append(f"extra live ruleset named {extra!r}")
    for name in sorted(declared_names & live_names):
        want = declared[name]
        got = live[name]
        if want["target"] != got["target"]:
            diffs.append(
                f"{name}: target {got['target']!r} != declared {want['target']!r}"
            )
        want_inc = want["conditions"]["ref_name"]["include"]
        got_inc = got["conditions"]["ref_name"]["include"]
        if want_inc != got_inc:
            diffs.append(
                f"{name}: ref_name include {got_inc!r} != declared {want_inc!r}"
            )
        want_exc = want["conditions"]["ref_name"]["exclude"]
        got_exc = got["conditions"]["ref_name"]["exclude"]
        if want_exc != got_exc:
            diffs.append(
                f"{name}: ref_name exclude {got_exc!r} != declared {want_exc!r}"
            )
        if want.get("enforcement") != got.get("enforcement"):
            diffs.append(
                f"{name}: enforcement {got.get('enforcement')!r} != declared {want.get('enforcement')!r}"
            )
        if want["rules"] != got["rules"]:
            diffs.append(
                f"{name}: rules {got['rules']!r} != declared {want['rules']!r}"
            )
        if not want["bypass_actors"] and got["bypass_actors"]:
            diffs.append(f"{name}: bypass_actors must be empty, got {got['bypass_actors']!r}")
        elif want["bypass_actors"] != got["bypass_actors"]:
            diffs.append(f"{name}: bypass_actors {got['bypass_actors']!r} != declared {want['bypass_actors']!r}")
        for rule in ("deletion", "update", "non_fast_forward", "creation"):
            if rule in want["rules"] and rule not in got["rules"]:
                diffs.append(f"{name}: missing rule {rule!r}")
    return diffs


def roster_branch_refnames(roster: dict[str, Any]) -> set[str]:
    out: set[str] = set()
    for entry in roster.get("protected_refs", []):
        ref = entry["refname"]
        if ref.startswith("refs/heads/"):
            out.add(ref)
    return out


def roster_all_refnames(roster: dict[str, Any]) -> set[str]:
    return {entry["refname"] for entry in roster.get("protected_refs", [])}


def declares_deploy_key_bypass(declared: dict[str, dict[str, Any]]) -> bool:
    return any(
        actor.get("actor_type") == "DeployKey" for rs in declared.values() for actor in rs.get("bypass_actors") or []
    )


# The title the operator gives nic's deploy key on the repository (Story 118.9 AC1, 118.3 AC1).
GITOPS_DEPLOY_KEY_TITLE = "GITOPS_DEPLOY_KEY"


def deploy_key_findings(keys: list[dict[str, Any]]) -> list[str]:
    """A ``DeployKey`` bypass admits every deploy key, so at most one may write, ``GITOPS_DEPLOY_KEY`` (Story 118.9).

    A key counts as write-enabled unless GitHub reports ``read_only: true``: a missing or
    unexpected value fails closed.
    """
    writers = sorted(str(key.get("title", key.get("id"))) for key in keys if key.get("read_only") is not True)
    if len(writers) > 1:
        return [
            (
                f"{len(writers)} write-enabled deploy keys ({', '.join(writers)}); the DeployKey bypass admits each, "
                f"so {GITOPS_DEPLOY_KEY_TITLE} must be the only one"
            )
        ]
    if writers and writers[0] != GITOPS_DEPLOY_KEY_TITLE:
        return [
            (
                f"the one write-enabled deploy key is titled {writers[0]!r}, not {GITOPS_DEPLOY_KEY_TITLE!r}; the "
                "DeployKey bypass admits it, so it must be nic's deploy key, titled so"
            )
        ]
    return []


# --- steward Story 155.5 (STEWRD-CAP-165, amended 2026-11-29; ruling D20): required checks on main ----
#
# A blocking step blocks a merge only when a ruleset requires its check. ``required-checks.json`` names those checks
# on ``refs/heads/main`` with a bypass for the operator's repository role (admin, id 5), which marshal finalize's
# direct promote pushes use. This module validates the document and never applies it: the operator does, on GitHub.
# The workflows are read without PyYAML (this check runs in the stdlib-only ``pyforge-ci``): job ids and ``name:``
# values, and whether ``on.pull_request`` is there and filtered by ``paths`` or ``paths-ignore``.

REQUIRED_CHECKS_PATH = ROOT / "docs" / "governance" / "rulesets" / "required-checks.json"
WORKFLOWS_DIR = ROOT / ".github" / "workflows"
REQUIRED_CHECKS_REF = "refs/heads/main"
#: The operator's bypass: GitHub's repository role ``admin``.
OPERATOR_BYPASS = {"actor_id": 5, "actor_type": "RepositoryRole", "bypass_mode": "always"}

_TOP_KEY = re.compile(r"^([A-Za-z_\"'][^:#]*?)\s*:(.*)$")


def _unquote(text: str) -> str:
    text = text.split(" #", 1)[0].strip()
    return text[1:-1] if len(text) >= 2 and text[0] == text[-1] and text[0] in "'\"" else text


def workflow_facts(text: str) -> dict[str, Any]:
    """``{"checks": set of job ids and job names, "pull_request": bool, "pr_path_filter": bool}`` of a workflow's
    YAML, read by indentation: the top-level ``on:`` and ``jobs:`` blocks in the shape this repository writes them."""
    lines = text.splitlines()
    checks: set[str] = set()
    pull_request = False
    path_filter = False
    section = None
    job_indent = None
    in_job = False
    pr_indent = None
    for raw in lines:
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        indent = len(raw) - len(raw.lstrip())
        stripped = raw.strip()
        if indent == 0:
            match = _TOP_KEY.match(stripped)
            key = _unquote(match.group(1)) if match else ""
            value = match.group(2).strip() if match else ""
            section = key if key in ("on", "jobs") else None
            if section == "on" and value:
                names = [_unquote(v) for v in value.strip("[]").split(",")]
                pull_request = pull_request or "pull_request" in names
            job_indent = None
            pr_indent = None
            continue
        if section == "on":
            key = _unquote(stripped.split(":", 1)[0]) if ":" in stripped else _unquote(stripped.lstrip("- "))
            if pr_indent is not None and indent > pr_indent:
                if key in ("paths", "paths-ignore"):
                    path_filter = True
                continue
            pr_indent = None
            if key == "pull_request":
                pull_request = True
                pr_indent = indent
        elif section == "jobs":
            if job_indent is None:
                job_indent = indent
            if indent == job_indent and stripped.endswith(":"):
                checks.add(_unquote(stripped[:-1]))
                in_job = True
            elif in_job and indent == job_indent + 2 and stripped.startswith("name:"):
                checks.add(_unquote(stripped.split(":", 1)[1]))
    return {"checks": checks, "pull_request": pull_request, "pr_path_filter": path_filter}


def required_checks_findings(doc: Any, workflows_dir: Path = WORKFLOWS_DIR) -> list[str]:
    """Every way ``doc`` (``required-checks.json``) is not a ruleset GitHub can apply and keep green: its shape, the
    operator's bypass, and each required check being a job of a tracked workflow that reports on every pull request."""
    where = "docs/governance/rulesets/required-checks.json"
    if not isinstance(doc, dict) or not isinstance(doc.get("rulesets"), list) or not doc["rulesets"]:
        return [f"{where}: no `rulesets` list"]
    facts = {
        path.name: workflow_facts(path.read_text(encoding="utf-8"))
        for path in sorted(workflows_dir.glob("*.yml")) + sorted(workflows_dir.glob("*.yaml"))
    }
    findings: list[str] = []
    for ruleset in doc["rulesets"]:
        name = ruleset.get("name") if isinstance(ruleset, dict) else None
        label = f"{where}: ruleset {name!r}"
        if not isinstance(ruleset, dict) or not name:
            findings.append(f"{where}: a ruleset has no name")
            continue
        if ruleset.get("target") != "branch" or ruleset.get("enforcement") != "active":
            findings.append(f"{label} is not an active branch ruleset")
        include = (((ruleset.get("conditions") or {}).get("ref_name") or {}).get("include")) or []
        if include != [REQUIRED_CHECKS_REF]:
            findings.append(f"{label} targets {include!r}, not [{REQUIRED_CHECKS_REF!r}]")
        if OPERATOR_BYPASS not in (ruleset.get("bypass_actors") or []):
            findings.append(
                f"{label} has no bypass for the operator role ({OPERATOR_BYPASS}): marshal finalize's direct "
                "promote pushes to main would be refused"
            )
        rules = [r for r in ruleset.get("rules") or [] if isinstance(r, dict) and r.get("type") == "required_status_checks"]
        contexts = [
            str(c.get("context"))
            for r in rules
            for c in ((r.get("parameters") or {}).get("required_status_checks") or [])
            if isinstance(c, dict) and c.get("context")
        ]
        if not contexts:
            findings.append(f"{label} requires no status check")
        for context in contexts:
            owners = [wf for wf, fact in facts.items() if context in fact["checks"]]
            if not owners:
                findings.append(f"{label} requires {context!r}, a check no tracked workflow's job reports")
                continue
            for wf in owners:
                fact = facts[wf]
                if not fact["pull_request"]:
                    findings.append(f"{label} requires {context!r}, but .github/workflows/{wf} does not run on pull_request")
                elif fact["pr_path_filter"]:
                    findings.append(
                        f"{label} requires {context!r}, but .github/workflows/{wf} filters pull_request by paths: "
                        "a pull request its filter skips reports no check and waits for good"
                    )
    return findings

