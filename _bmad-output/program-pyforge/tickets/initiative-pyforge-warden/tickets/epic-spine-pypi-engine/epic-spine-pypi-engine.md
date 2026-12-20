---
type: epic
title: "Spine + PyPI engine (walking skeleton)"
parent: initiative-pyforge-warden
covers: [WARDEN-REQ-1, WARDEN-REQ-2, WARDEN-REQ-4, WARDEN-REQ-8, WARDEN-REQ-9, WARDEN-REQ-10, WARDEN-REQ-14, WARDEN-REQ-17, WARDEN-REQ-18, WARDEN-REQ-20, WARDEN-REQ-21, WARDEN-REQ-22, WARDEN-REQ-28, WARDEN-REQ-29, WARDEN-REQ-31, WARDEN-CAP-1, WARDEN-CAP-7, WARDEN-CAP-4]
sources: []
companions: []
after: []
status: done
risk: low
---

# Spine + PyPI engine (walking skeleton)

## Description

Establish the contract-first spine and gate a PyPI project end-to-end. Cluster-1 (1.1 model+lattice → 1.2 interfaces + C0a/C0c vs a null engine) must be green before cluster-2 (real engines). Every story ends in something runnable; the record + `ComplianceReport` schema + 7-rung lattice are frozen **whole** in 1.1.

## Outcome

Establish the contract-first spine and gate a PyPI project end-to-end.

## Requirements

- WARDEN-REQ-1 (FR-1): ← WARDEN-CAP-2: Given a target path, the tool can discover and classify candidate manifests (`recipe.yaml` / `meta.yaml` / `environment.yml` / `pixi.toml` / `pyproject.toml`), apply a deterministic selection/precedence policy across coexisting manifests, and report the resolved scan set (the coverage denominator).
- WARDEN-REQ-2 (FR-2): ← WARDEN-CAP-2: The tool can classify each dependency source section (e.g. `pixi.toml` `[dependencies]` vs `[pypi-dependencies]`; `environment.yml` conda deps vs a `- pip:` block) as conda-ecosystem or PyPI-ecosystem and dispatch it to the correct extraction path.
- WARDEN-REQ-4 (FR-4): ← WARDEN-CAP-2: The tool can delegate to each engine's native parser for PyPI-world inputs (`pyproject.toml` PEP621/Poetry/PDM/uv/setuptools, `requirements.txt`, osv-supported lockfiles) rather than re-implementing that parsing.
- WARDEN-REQ-8 (FR-8): ← WARDEN-CAP-4: A user can obtain dependency-hygiene findings (unused / missing / transitive / misplaced) for a project sourced from PyPI or conda-forge.
- WARDEN-REQ-9 (FR-9): ← WARDEN-CAP-4: The tool can honor a project's existing hygiene-ignore configuration (`[tool.deptry]`).
- WARDEN-REQ-10 (FR-10): ← WARDEN-CAP-4: A user can obtain known-vulnerability findings — advisory ID, affected/fixed version, severity — that are individually actionable.
- WARDEN-REQ-14 (FR-14): ← WARDEN-CAP-7: The tool can produce a schema-validated compliance report carrying explicit status, severity, schema version, per-manifest coverage, and typed error kind.
- WARDEN-REQ-17 (FR-17): ← WARDEN-CAP-7: A user can obtain a human-readable summary and, on request, a machine-readable report, in which every blocking finding is individually actionable (package + manifest location + severity-that-tripped + remediation pointer).
- WARDEN-REQ-18 (FR-18): ← WARDEN-CAP-5: A user can gate a build on report content + severity, choosing the failing threshold. The vuln axis defaults to block on critical CVEs and any CISA-KEV-listed advisory on a pinned version (FR36; 2026-07-15); the hygiene axis is separate — DEP001 (missing dependency) blocks by default (gated on conda↔pypi name-mapping confidence: high-confidence → block, ambiguous → `warn`), DEP002–005 → `warn`. Both policy tables (hygiene→status + CVSS thresholds) live in the FR-30 `ConfigLoader`.
- WARDEN-REQ-20 (FR-20): ← WARDEN-CAP-1: The tool can compose many per-finding outcomes into one status + one exit code by a defined precedence in which an error dominates, a waiver suppresses a finding unless expired or error-dominated, and an `indeterminate` outcome (withheld/skipped/unresolved) can never be masked by a clean sibling axis, ingesting coverage-floor, engine-unavailable, and discovery-found-nothing as inputs. *(Precedence lattice `error > policy-violation > indeterminate > warn > bypassed > clean > not-applicable` + the separately-derived exit — any error→2, else un-waived policy-violation→1, else `indeterminate`→exit 1 (pinned 2026-07-12; never a silent 0 — exit 2 stays reserved for operational error), else 0 — defined in Journey 9 / architecture.)*
- WARDEN-REQ-21 (FR-21): ← WARDEN-CAP-8: The tool can detect required-engine presence + version-compatibility and distinguish, via typed error kinds routed to an owner, the failure classes (unparsable-manifest, engine-unavailable/incompatible, engine-output-unrecognized/-unparseable, engine-execution-failed, engine-timeout, config-parse, config-validation, internal-error) — a missing/incompatible engine never yields a silent PASS.
- WARDEN-REQ-22 (FR-22): ← WARDEN-CAP-8: The tool can treat any run that did not meaningfully scan (empty extraction, expected-but-missing manifest, crashed engine, or skipped coverage) as never `clean` in the status channel, with a non-zero default exit; only the sanctioned downgrades (`--allow-empty` for the empty-extraction monorepo sweep, `--warn-only` for adoption) may downgrade the exit code — the status stays honest.
- WARDEN-REQ-28 (FR-28): ← WARDEN-CAP-1: The tool can provide a stable exit-code contract (the single, consolidated exit-code semantics for the whole tool).
- WARDEN-REQ-29 (FR-29): ← WARDEN-CAP-1: A user can run the entire multi-axis check as one non-interactive command producing one exit code. `scan --self-check` (D8, v1) is a flag-mode environment self-check on the same verb — re-exposes FR21's engine/DB/feed detection; exit 0 = healthy, exit 2 + typed `error_kind` = problem found, never exit 1 (doctor reports operability, not policy); no prompts.
- WARDEN-REQ-31 (FR-31): ← WARDEN-CAP-1: A user can discover the tool's version and usage as part of a stable contract.
- WARDEN-CAP-1: The tool shall let a pipeline or a developer run the whole multi-axis check as one non-interactive command that gates on one exit code.
- WARDEN-CAP-7: The tool shall let a pipeline or a downstream estate consume the run as data, not prose.
- WARDEN-CAP-4: The tool shall assess every resolved component on each registered axis of trust, with a verdict that says which axis spoke.

## Done when

- Every story of this epic is done and requirements WARDEN-REQ-1, WARDEN-REQ-2, WARDEN-REQ-4, WARDEN-REQ-8, WARDEN-REQ-9, WARDEN-REQ-10, WARDEN-REQ-14, WARDEN-REQ-17, WARDEN-REQ-18, WARDEN-REQ-20, WARDEN-REQ-21, WARDEN-REQ-22, WARDEN-REQ-28, WARDEN-REQ-29, WARDEN-REQ-31 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md, section Requirements

## Notes

- Converted from v6 `## Epic 1` (ledger key `epic-1`: done).
- Retrospective: epic-spine-pypi-engine-retrospective.md
