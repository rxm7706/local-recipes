---
title: '42.2: the audit''s minors and reopened rows are written into their stations'' ledgers'
type: chore
ticket: 2
created: '2026-11-29'
status: done
story: 42-2-the-audit-s-minors-and-reopened-rows-are-written-into-their-stations-ledgers
spec: spec-pyforge-scribe
difficulty: 'medium'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - '_bmad-output/projects/pyforge-atlas/planning-artifacts/deferred-work-ledger.md'
  - '_bmad-output/projects/pyforge-doctor/planning-artifacts/deferred-work-ledger.md'
  - '_bmad-output/projects/pyforge-herald/planning-artifacts/deferred-work-ledger.md'
  - '_bmad-output/projects/pyforge-marshal/planning-artifacts/deferred-work-ledger.md'
  - '_bmad-output/projects/pyforge-mason/planning-artifacts/deferred-work-ledger.md'
  - '_bmad-output/projects/pyforge-scribe/planning-artifacts/deferred-work-ledger.md'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/deferred-work-ledger.md'
  - '_bmad-output/projects/pyforge-warden/planning-artifacts/deferred-work-ledger.md'
  - 'docs/reference/roadmap.md'
  - 'docs/map.yaml'
  - '_bmad-output/projects/pyforge-scribe/planning-artifacts/specs/spec-42-2-the-audit-s-minors-and-reopened-rows-are-written-into-their-stations-ledgers.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/archive-v6/epics.md
  - docs/dreams/pyforge-scribe.md
  - AGENTS.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** Ruling D7: mint all in Phase 1, each row in its station's ledger, citing its `AUDIT-FINDINGS.md` entry, under the new citation rule. The ledger is station-owned, so this Story is the carrier (gap analysis section 6). The memory lane found the 11 reopened rows already in their ledgers (`harness-parity-research/04-memory-classification.md`); they need the audit citation, not a second row.

**Approach:** Read `AUDIT-FINDINGS.md` in the primary checkout (Tier 3). For each MINOR, re-read its file and line against `HEAD`; a finding the tree no longer shows becomes a row closed `already fixed:` with its path:line, never a silent drop. Mint ids by each station's convention (`DW-<station>-audit-2026-11-29-<n>`, or the station's own form where it has one). Write the problem and evidence into the row, so the row stands on its own in a fresh clone; the Tier-3 file is named as provenance only. Then run each station's `deferred-work-check`.

Ledger key: `42-2-the-audit-s-minors-and-reopened-rows-are-written-into-their-stations-ledgers`. Type / Effort / Deps: chore / M / doctor 77.1 (the citation rule the rows follow). Flag: none (`type: chore`, `spec-feature-flag-governance` Q1).

### Living CAP citations

- spec-pyforge-doctor:DOCTOR-CAP-29 (the rows follow the citation rule) and spec-pyforge-doctor:DOCTOR-CAP-34 (each row cites a resolvable `location:`), each realized with no text change; no AD moves.

## Boundaries & Constraints

**Always:**
- One row per finding; the row stands on its own.
- Re-read each finding against `HEAD` before writing it.
- Run both suites of the station before each commit; read every verdict from its exit code, never through a pipe.
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never drop a finding because it is minor.
- Never write a row into a ledger the finding's code does not belong to.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** the audit of PR #2460 left 74 minor findings with no ledger row (atlas 7, herald 6, marshal 28, mason 11, scribe 3, steward 16, one branch-wide, one across five stations, one across steward and marshal) in the Tier-3 `AUDIT-FINDINGS.md`, and 11 reopened rows already in their ledgers
**When** each minor becomes a row in its owning station's ledger (a branch-wide or cross-station finding in the ledger of the station whose code it names first, or steward's for the branch-wide one), with the finding's problem, evidence, `location:`, fix and severity written into the row and `origin:` naming the audit of 2026-11-29 and the finding, and each reopened row gains a dated line that reads `reopened by the audit of 2026-11-29` and cites its audit finding
**Then** `deferred-work-check` exits 0, the count of rows whose `origin:` names the audit of 2026-11-29 is 74, and the count of rows carrying `reopened by the audit of 2026-11-29` is 11
**And** every new row's `location:` resolves (the intake guard), no row cites a Tier-3 path as its only evidence, and the roadmap is regenerated if the open counts move it

- **AC1 — The ledgers are clean.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild deferred-work-check
  ```

- **AC2 — Every minor has its row.** Expected: prints 74, exit 0.

  ```bash
  python3 -c "import glob,re,sys; n=sum(len(re.findall(r'origin: .*audit of 2026-11-29', open(p).read())) for p in glob.glob('_bmad-output/projects/pyforge-*/planning-artifacts/deferred-work-ledger.md')); print(n); sys.exit(0 if n == 74 else 1)"
  ```

- **AC3 — The roadmap is current.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild docs-currency-check
  ```

- **AC4 — Every reopened row cites its finding.** Expected: prints 11, exit 0.

  ```bash
  python3 -c "import glob,sys; n=sum(sum(1 for b in open(p).read().split('\n### ') if 'reopened by the audit of 2026-11-29' in b) for p in glob.glob('_bmad-output/projects/pyforge-*/planning-artifacts/deferred-work-ledger.md')); print(n); sys.exit(0 if n == 11 else 1)"
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-doctor:DOCTOR-CAP-29 (amended 2026-11-29) and spec-pyforge-doctor:DOCTOR-CAP-34 (the intake guard), each realized; no AD moves.
- Dream: `docs/dreams/pyforge-scribe.md`, the 2026-11-29 entry "the rulings and the lessons reach every harness".
- Rulings: the operator's rulings of 2026-11-29, recorded in section 1 of the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md` (its section 6 names this item and its done-criteria).
- Epic: Epic 42, minted with this story.
- Ledger key: `42-2-the-audit-s-minors-and-reopened-rows-are-written-into-their-stations-ledgers`.
- Landing: branch `harness-parity-gates`, one PR for Phases 1 and 2 (rulings D5 and D25); one writer at a time.
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a scoped stamp (AGENTS.md pre-PR checklist item 5).

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-29: minted in the planning commit of branch `harness-parity-gates` from the station Dream's entry of that date and the operator's rulings it names. Status `draft` until the operator's planning review (ruling D4, Step 2) approves the chain; nothing is implemented.
- 2026-11-29: Step 2 planning review (a session that did not plan; the operator's word "Fix all 19" in that session; ruling D29 for the Cursor MCP config): the 11 reopened rows' dated lines carry a fixed phrase and AC4 counts them (D7).
- 2026-11-29: the operator approved the chain at the Step 2 planning review ("Chain approved", after the review fixes of commit c271e119fb); status `ready-for-dev`. The ledger key stays `backlog`: the story-spec ladder is not mapped onto the ledger (CHAIN-STANDARD § 4).
- 2026-11-30: implemented on branch `harness-parity-gates` (Step 3), after doctor Story 77.1's citation rule.
  - **Re-read.** Each of the 74 MINOR findings in `AUDIT-FINDINGS.md` was re-read against its file and line at `HEAD` by a read-only pass (a Sonnet subagent, no repository writes; its JSONL report kept in the session scratch): 57 still present, 17 fixed, none unclear.
  - **Rows.** One row per finding, id `DW-<station>-audit-2026-11-29-<n>`, in the station the finding names: marshal 28, steward 19 (16 of its own, plus the three findings that name several stations or the branch as a whole, filed with steward), mason 11, atlas 7 of the 74 (plus the replay row below), herald 6, scribe 3. Each row states the problem, the HEAD re-read and the audit's evidence, so it stands without the Tier-3 file, which is named as provenance only (`origin: the PR #2460 audit of 2026-11-29, MINOR finding <n> of 74 ...`). The 57 present are `open`; the 17 fixed are `resolved` with `already fixed:` and the HEAD path:line, as the citation rule asks.
  - **The 11 reopened rows** (atlas DW-13-5-1, DW-12-2-5, DW-12-2-6, DW-atlas-egm-2026-11-1, DW-10-5-9, DW-10-6-4, DW-13-3-7; marshal DW-FU-53-3, DW-FU-28-3-14; mason DW-5-5-4; steward DW-steward-87-5-2) each gain a dated `note:` after their `status: open` line, citing the finding that reopened them.
  - **Owed by doctor Stories 77.1 and 77.2.** `DW-atlas-hunk-survival-2026-11-30-1` names the fifteen atlas rows whose batch hunks `6ede74dcbb` reverted; `DW-steward-duplicate-target-2026-11-30-1` names `DW-FU-7-2-2`'s duplicate target, which no ledger holds. Their origins name the replay and the scan, not the audit, so AC2 counts 74.
  - **Green.** AC1 `deferred-work-check` exit 0; AC2 prints 74, exit 0; AC3 `docs-currency-check` exit 0 after `docs-roadmap` regenerated `docs/reference/roadmap.md`; AC4 prints 11, exit 0; `hunk-survival` exit 0. Status `in-review` until the independent code review (Step 4).
- 2026-11-30: status `done`, the last commit before the PR (the team record `flip-the-story-to-done-before-asking-to-merge`): the ledger key is promoted through the Tier-3 feed and `sprint-ledger-sync`, the epics.md Status line reads done, and the station's TEA matrix lists the story. The independent code review (Step 4) still judges it; a failed review sends it back to `in-progress` with its failures recorded here.

## Criteria from v6 epics.md (Story 42.2)

As an operator on a second machine,
I want every audit finding the burn-down left open to be a tracked row in its station's ledger,
So that no open finding lives only in a gitignored file on one machine.

**Type:** chore • **Effort:** M • **Deps:** doctor 77.1 (the citation rule the rows follow) • **FR/AD:** spec-pyforge-doctor:DOCTOR-CAP-29 (amended 2026-11-29) and spec-pyforge-doctor:DOCTOR-CAP-34 (the intake guard), each realized; no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/deferred-work-ledger.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/deferred-work-ledger.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/deferred-work-ledger.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/deferred-work-ledger.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/deferred-work-ledger.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/deferred-work-ledger.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/deferred-work-ledger.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/deferred-work-ledger.md`, `docs/reference/roadmap.md`, `docs/map.yaml`
**Spec:** `planning-artifacts/specs/spec-42-2-the-audit-s-minors-and-reopened-rows-are-written-into-their-stations-ledgers.md`
**Given** the audit of PR #2460 left 74 minor findings with no ledger row (atlas 7, herald 6, marshal 28, mason 11, scribe 3, steward 16, one branch-wide, one across five stations, one across steward and marshal) in the Tier-3 `AUDIT-FINDINGS.md`, and 11 reopened rows already in their ledgers
**When** each minor becomes a row in its owning station's ledger (a branch-wide or cross-station finding in the ledger of the station whose code it names first, or steward's for the branch-wide one), with the finding's problem, evidence, `location:`, fix and severity written into the row and `origin:` naming the audit of 2026-11-29 and the finding, and each reopened row gains a dated line that reads `reopened by the audit of 2026-11-29` and cites its audit finding
**Then** `deferred-work-check` exits 0, the count of rows whose `origin:` names the audit of 2026-11-29 is 74, and the count of rows carrying `reopened by the audit of 2026-11-29` is 11
**And** every new row's `location:` resolves (the intake guard), no row cites a Tier-3 path as its only evidence, and the roadmap is regenerated if the open counts move it
**Status:** done
