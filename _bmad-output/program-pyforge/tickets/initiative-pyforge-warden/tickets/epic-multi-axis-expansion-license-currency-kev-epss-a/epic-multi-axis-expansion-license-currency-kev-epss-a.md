---
type: epic
title: "Multi-axis expansion — license, currency, KEV/EPSS & adoption (added 2026-07-15; re-baselined 2026-07-16, D12)"
parent: initiative-pyforge-warden
covers: [WARDEN-REQ-32, WARDEN-REQ-33, WARDEN-REQ-34, WARDEN-REQ-35, WARDEN-REQ-36, WARDEN-REQ-37, WARDEN-REQ-38, WARDEN-REQ-39, WARDEN-REQ-40, WARDEN-CAP-7, WARDEN-CAP-4, WARDEN-CAP-11, WARDEN-CAP-9]
sources: []
companions: []
after: []
status: done
risk: low
---

# Multi-axis expansion — license, currency, KEV/EPSS & adoption (added 2026-07-15; re-baselined 2026-07-16, D12)

## Description

The spec's four-axis v1 **with its gates**, delivered after E4 and before E5. One sanctioned schema amendment (6.1) unlocks the two new axis producers **with their flag-activated gates** (6.2/6.3, registered behind E1's existing `Engine` seam — the axis is an open string, no new interface work per OD7), the KEV feed + gate (6.4), the two-mode policy wiring (6.5), the engine version-range distribution gate (6.6), the EPSS feed + `--min-epss` gate (6.7), baseline & grandfathering (6.8), and the opt-in fix-PR actuator (6.9). Every story carries the standing cross-cutting gates (C0, C0c socket-deny, verdict.py sole-ownership, NFR-S*, NFR-R3.2). Contract source: `docs/specs/pyforge-warden.md` §§ Reconciliation (D12), FR-K1/FR-L*/FR-C*/FR-B1/FR-A1 (canonical FR32–FR40), Release map.

## Outcome

The spec's four-axis v1 with its gates, delivered after E4 and before E5.

## Requirements

- WARDEN-REQ-32 (FR-32): ← WARDEN-CAP-4: For every resolved component the tool can determine a license, normalized to an SPDX expression via `license-expression`, from (a) the conda recipe `about: license:` (+ `license_family`) — resolving pre-build — and (b) installed-distribution metadata via stdlib `importlib.metadata` (PEP 639 `License-Expression`, legacy `License`, trove classifiers). No source scanning. Verdict `allowed | denied | unknown`; unconfigured, the axis reports `gating: false` — verdicts surface via the `warn` rung (FR37), never a silent clean — and any FR-33 flag activates the v1 gate (D12); a bare uninstalled PyPI manifest yields `unknown` (honest coverage gap + lock-nudge).
- WARDEN-REQ-33 (FR-33): ← WARDEN-CAP-5 *(v1, flag-activated — D12 2026-07-16)*: `--allow-licenses <SPDX,…>` / `--deny-licenses <SPDX,…>`; setting either flag activates the license gate: denied → `policy-violation` and unknown → `indeterminate` (unconfigured, verdicts surface via `warn` — FR37).
- WARDEN-REQ-34 (FR-34): ← WARDEN-CAP-4, WARDEN-CAP-11: For every resolved component and the Python runtime, the tool can compute currency/supportability, tiered: bundled LTS registry (`importlib.resources`) → endoflife.date (cached feed) → N/N-1 from conda channel data → `unknown`; emitting `latest`, `lag`, `eol_date` + verdict `supported | eol | unknown`. Per-mode tier matrix: edge mode (no atlas) = bundled registry + local caches, with N/N-1 degrading to a visible `unknown` when channel data is absent; the availability-at-N/N-1 ADD/UPDATE finding is fleet-mode only (edge omits it with a coverage note). Data-age provenance: verdicts from bundled data carry build-time `snapshot_at` + `max_age_ok` (NFR-S9). Unconfigured, the axis is `gating: false` via `warn` (FR37); any FR-35 flag activates the v1 gate (D12).
- WARDEN-REQ-35 (FR-35): ← WARDEN-CAP-5, WARDEN-CAP-11 *(v1, flag-activated — D12 2026-07-16)*: `--max-lag <n>` / `--require-lts` / `--fail-on-eol`; setting any flag activates the currency gate, freshness-preconditioned (stale bundled registry → `indeterminate`, never a pass); active gate: unknown → `indeterminate` (unconfigured → `warn`, FR37).
- WARDEN-REQ-36 (FR-36): ← WARDEN-CAP-4, WARDEN-CAP-11: The tool can enrich each security finding with CISA KEV (`kev`, `kev_date`) from a cached feed (offline default; opt-in online, never silent) and gate on it: `--fail-on-kev` ships v1 and KEV-block is part of the FR18 default. Feed-absence semantics: with no KEV policy in effect, null slots gate on CVSS as before; under a KEV-blocking policy an absent or stale KEV snapshot → `indeterminate` — the gate never silently no-ops. The report carries per-feed KEV provenance (`{source, snapshot_at, max_age_ok}`), so `kev: null` (feed absent) is distinguishable from "assessed, not KEV-listed." EPSS ships v1 (D12): `epss {score, percentile}` from the FIRST.org cached feed (same posture + per-feed provenance) and the `--min-epss <0..1>` gate, with the mirrored absence rule — an active `--min-epss` policy + an absent/stale EPSS feed → `indeterminate`, never a silent no-op.
- WARDEN-REQ-37 (FR-37): ← WARDEN-CAP-5: Unconfigured-axis visibility rule (re-framed 2026-07-16, D12). On any axis whose policy flags are unconfigured (`gating: false`), an `unknown` / `denied` / `eol` verdict feeds a `warn` rung — status `warn` (not `clean`), exit 0, driver naming the axis — never a silent clean; `--warn-as-error` escalates for strict shops; configuring the axis's policy flags activates its gate in v1, and the same outcomes escalate per FR-33/FR-35.
- WARDEN-REQ-38 (FR-38): ← WARDEN-CAP-7: The versioned schema amendment (story 6.1). One additive `schema_version` bump adding: per-axis `gating` bool · `license`/`currency` report sections (+ per-section coverage/provenance incl. `snapshot_at`/`max_age_ok`) · `kev_date` + `epss {score, percentile}` + KEV feed provenance. Coordinated updates: `report.py` runtime self-validation + `_REPORT_AXES` · `report-schema.json` · the exact-13 `Component` test · fixtures. The producer stays closed — this is the one deliberate amendment; no other story may widen the schema.
- WARDEN-REQ-39 (FR-39): ← WARDEN-CAP-9: Baseline & grandfathering (the fleet-scale adoption on-ramp). `--baseline <file>` reads a committed, schema-validated `.warden-baseline.yaml` recording existing (grandfathered) findings by their stable finding IDs (the same ID grammar waiver matching uses). A baselined finding does not block — the gate blocks NEW findings only. Entries carry `accepted_at` / `expires_at` (waiver-identical expiry: on expiry the finding re-blocks) and every applied entry is echoed in the report (loud, never a silent suppression). The tool reads the baseline and never writes the repository; a `--baseline-emit` helper prints a candidate stanza to stdout for the human to commit (NFR-R3.1/NFR-S4 intact).
- WARDEN-REQ-40 (FR-40): ← WARDEN-CAP-12: Automated fix-PR actuator (opt-in). `--open-fix-prs` runs a post-scan actuator: given forge credentials (environment-provided, never flags), it opens remediation pull requests from the run's findings via the forge API — security findings → upgrade-to-fixed-version PRs; hygiene unused-dependency findings → removal PRs — never writing the scanned working tree. The actuator is the only component permitted forge egress, runs strictly post-verdict, and is inert without the flag; `--fix-prs-dry-run` prints the would-be PRs. A failed PR-open never alters the verdict or exit code: it is recorded in the `actuation` report section (a story-6.1 schema slot, outside status/exit composition) and echoed to stderr — never an FR20 rung. Construction order: `cli.py` composes the verdict (exit code fixed), runs the actuator, then assembles + emits the final report including `actuation`; `actuation` content is in the NFR-R3.2 volatile-field set. `--fix-prs-dry-run` writes its intent into the same section and opens no sockets.
- WARDEN-CAP-7: The tool shall let a pipeline or a downstream estate consume the run as data, not prose.
- WARDEN-CAP-4: The tool shall assess every resolved component on each registered axis of trust, with a verdict that says which axis spoke.
- WARDEN-CAP-11: The tool shall let an air-gapped or firewalled fleet run the gate with no network at all, and know how fresh its data was.
- WARDEN-CAP-9: The tool shall let a repository carrying accumulated debt turn the gate on without a day-one red wall that gets it ripped out.

## Done when

- Every story of this epic is done and requirements WARDEN-REQ-32, WARDEN-REQ-33, WARDEN-REQ-34, WARDEN-REQ-35, WARDEN-REQ-36, WARDEN-REQ-37, WARDEN-REQ-38, WARDEN-REQ-39, WARDEN-REQ-40 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md, section Requirements

## Notes

- Converted from v6 `## Epic 6` (ledger key `epic-6`: done).
- Retrospective: epic-multi-axis-expansion-license-currency-kev-epss-a-retrospective.md
