---
title: "87.11: The build skills and recovery recipes preserve before they revert or rebuild"
type: feature
ticket: 11
created: '2026-10-04'
status: done
baseline_revision: 'db08e46a974ea2d59c84005242bfc7a545b69ba9'
review_loop_iteration: 0
followup_review_recommended: false
flag:
  key: pyforge.marshal.preserve_refs
  provider: openfeature-file
  default: {production: off, staging: off, dev: off}
  scope: global
  fallback: "the persistent fact's command meets the disabled `marshal preserve` verb, which refuses with a flag-off message; the skill records that and proceeds as today"
  cleanup: 90 days after ON in every environment (Q4)
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/research/preserved-work-refs-2026-10-04.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/research/preserved-work-refs-2026-10-04-review.md
  - _bmad/custom/bmad-build-auto.toml
  - .claude/skills/bmad-build-auto/step-04-review.md
  - .claude/skills/bmad-build/step-04-review.md
  - .claude/skills/bmad-build/step-05-present.md
  - .claude/skills/bmad-loop-resolve/SKILL.md
  - src/shared/packages/pyforge-core/src/pyforge/core/landing_evidence.py
  - scripts/bmad_loop_baseline_drift_check.py
  - docs/how-to/pixi-tasks.md
  - docs/how-to/troubleshoot-bmad-agent-loops.md
  - .claude/memory/reference/bmad-loop-escalation-and-landing-traps.md
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** The build skills discard attempts.
- `bmad-build` reverts on `intent_gap` and `bad_spec` with no patch (`.claude/skills/bmad-build/step-04-review.md:63-64`).
- `bmad-build-auto` keeps an unnamed patch on `intent_gap` and reverts on `bad_spec` (`.claude/skills/bmad-build-auto/step-04-review.md:71-72`).
- The hand recovery recipe for rebuilding a stranded story as `land/<station>-<epic>-<seq>` never keeps its source (`landing_evidence.py:172-181`, the baseline-drift remedy text, `docs/how-to/pixi-tasks.md:64`).
- The troubleshooting doc (`:38`) and team memory advise `--restore-patch` on re-arm, while the resolve skill refuses it for worktree-isolation runs (`bmad-loop-resolve/SKILL.md:200-206`).

**Approach:**
- **Build skills.** Deliver the rule as installer-safe persistent facts, never by editing an installer-owned step file: in `_bmad/custom/bmad-build-auto.toml` and a new `_bmad/custom/bmad-build.toml`. Before any `intent_gap` or `bad_spec` revert, the session runs `marshal preserve tag --producer build --story <slug> <N.M> --from .` and cites the tag in the Review Triage Log. The tag is local. `bmad-build` never auto-pushes (`step-05-present.md:9`), and under dispatch the supervisor pushes (Story 87.5), so a governed session never pushes a preserve itself.
- **Recovery recipe.** Step 1 of the recipe becomes "preserve the source (`--producer hand`) before cutting `land/…`". This changes the convention text in `landing_evidence.py`, the baseline-drift remedy and the pixi-tasks doc.
- **Docs and memory.** The troubleshooting doc says `--restore-patch` is refused for worktree-isolation runs. The team-memory reference is corrected through `scribe capture`, never by hand.

Ledger key: `87-11-the-build-skills-and-recovery-recipes-preserve-before-they-revert-or-rebuild`.
Type / Effort / Deps: feature / S / S-87.3.

### Living CAP citations

- `spec-pyforge-marshal` MARSHL-CAP-287 (FR-234, AD-81). Flag `pyforge.marshal.preserve_refs`: the facts call the flag-gated verb.

## Acceptance Criteria

- Given the rendered `bmad-build-auto` and `bmad-build` skills When `render_skill.py` resolves their customization Then the persistent facts say: before any `intent_gap` or `bad_spec` revert, run `marshal preserve tag --producer build --story <slug> <N.M> --from .`, cite the tag in the triage log, and leave the push to the dispatch supervisor or the operator.
- Given the installed step files When the story's diff is read Then no file under `.claude/skills/bmad-build*/` changed.
- Given the recovery-landing convention in `landing_evidence.py`, the baseline-drift remedy text and `docs/how-to/pixi-tasks.md` When they are read Then step 1 is "preserve the source (`--producer hand`) before cutting `land/…`"; `landing_evidence`'s parse behaviour is unchanged.
- Given `docs/how-to/troubleshoot-bmad-agent-loops.md` When it is read Then it states that `--restore-patch` is refused for worktree-isolation runs, matching the resolve skill; the team-memory reference is corrected by a `scribe capture` entry.
- Given the flag off When the fact's command runs Then it reports the verb disabled and the session proceeds; a test pins both states of the verb's response.
- `governance-currency`, the instruction-parity meta-test and `render_skill.py` stay green.

## Boundaries & Constraints

**Always:** Customization through `_bmad/custom/*.toml` only. A fact names one command and one citation.

**Never:** Never edit an installer-owned skill file. Never make a session push a preserve. Never hand-edit a `.claude/memory/` file.

</intent-contract>

## Binding

Parent: `spec-pyforge-marshal` MARSHL-CAP-287 (FR-234, AD-81).
Dream: `docs/dreams/pyforge-marshal.md` § *Realization log*, the 2026-10-04 (preserved-work refs) entry.
Research: drafts' Story 87.11; review mode table (the build skills write a local tag; the supervisor or the operator pushes).
Ledger key: `87-11-the-build-skills-and-recovery-recipes-preserve-before-they-revert-or-rebuild`.
Ledger status at mint: `backlog`.
Deps: S-87.3.
Minted 2026-10-04 under the operator's ruling of the same day.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` — expected: pass (the station's `verify_commands`; MRS-GATE-010 binding).
- `pixi run --frozen -e pyforge-ci pyforge-deps-test` — expected: pass (the station's `verify_commands`; MRS-GATE-010 binding).
- `pixi run --frozen -e pyforge-guild lint-types` — expected: exit 0.

**Manual checks (not a dispatch gate):**
- `PYTHONPATH="$PWD/_bmad/scripts:$PYTHONPATH" uv run _bmad/scripts/resolve_customization.py --skill .claude/skills/bmad-build-auto --project-root . --key workflow` — expected: the new fact is present (and the same for `bmad-build`).
- `pixi run --frozen -e pyforge-guild governance-currency` — expected: exit 0.
- The two-state flag test: `src/shared/packages/pyforge-marshal/tests/unit/test_preserve_cli.py` (the verb's disabled response).

## Spec Change Log

- 2026-10-09: Review pass — aligned `bmad-build.toml` push wording with dispatch supervisor; moved `baseline-drift-check` preserve-first remedy to `pixi.toml` and regenerated `docs/how-to/pixi-tasks.md` (generated file).

## Review Triage Log

### 2026-10-09 — Review pass
- verdicts: 3 findings — high 0, medium 1, low 0, false 2, maybe-false 0
- findings:
  - `[medium]` `[patch]` Hand-edited generated `docs/how-to/pixi-tasks.md` without updating `pixi.toml` task description — regenerated via `docs-pixi-tasks` after fixing `[feature.guild-tasks.tasks.baseline-drift-check].description`.
  - `[false]` `[reject]` MEMORY.md index line treated as forbidden hand-edit — entry landed via `scribe capture` (reference promotion), not manual memory authoring.
  - `[false]` `[reject]` Missing build-producer flag-off test — `test_preserve_refuses_when_flag_off` already pins disabled `preserve tag` for all producers when flag is OFF.

## Auto Run Result

Status: done

**Summary:** Build skills now carry installer-safe persistent facts to run `marshal preserve tag --producer build` before `intent_gap` / `bad_spec` reverts; recovery docs and baseline-drift remedies require a hand preserve before cutting `land/…`; troubleshooting doc documents worktree-isolation `--restore-patch` refusal; scribe capture added a team-memory reference superseding trap (2) for dispatch runs.

**Files changed:**
- `_bmad/custom/bmad-build.toml`, `_bmad/custom/bmad-build-auto.toml` — preserve-before-revert persistent facts
- `src/shared/packages/pyforge-core/src/pyforge/core/landing_evidence.py` — recovery convention step 1
- `scripts/bmad_loop_baseline_drift_check.py` — module doc + printed remedy
- `pixi.toml`, `docs/how-to/pixi-tasks.md` — baseline-drift-check description
- `docs/how-to/troubleshoot-bmad-agent-loops.md` — restore-patch refusal on worktree isolation
- `src/shared/packages/pyforge-marshal/tests/unit/test_preserve_cli.py` — build producer tag test (flag on)
- `.claude/memory/` — scribe capture reference for worktree-isolation restore-patch
- Spec memlogs (pyforge-marshal, pyforge-core, pyforge-doctor)

**Review:** One medium patch (pixi.toml source for generated pixi-tasks); two false rejects.

**Follow-up review recommended:** false

**Verification:** `pyforge-marshal-test` pass; `pyforge-deps-test` pass; `lint-types` exit 0; `governance-currency` exit 0; `python scripts/spec_surface_reconcile.py` exit 0; `resolve_customization.py` shows preserve facts for bmad-build and bmad-build-auto; no diff under `.claude/skills/bmad-build*`.

**Residual risks:** Revert loopbacks still depend on rendered persistent facts (no runtime enforce hook); legacy `bmad-loop-escalation-and-landing-traps.md` trap (2) unchanged — superseded in memory/troubleshoot for isolation runs only.

## Criteria from v6 epics.md (Story 87.11)

As the operator whose `bmad-build` sessions revert an intent gap with nothing kept, and whose hand rebuilds never keep their source,
I want the build skills and the recovery recipes to write a preserve tag before any revert or rebuild,
So that a discarded attempt is a reviewed choice, not an accident.

**Type:** feature • **Effort:** S • **Deps:** S-87.3 • **FR/AD:** spec-pyforge-marshal MARSHL-CAP-287 (FR-234); AD-81 •
**Flag:** `pyforge.marshal.preserve_refs` (OFF: the fact's command reports the verb disabled and the skill proceeds as today)
**Surface:** `_bmad/custom/bmad-build-auto.toml`, `_bmad/custom/bmad-build.toml` (new; installed step files are never edited), `src/shared/packages/pyforge-core/src/pyforge/core/landing_evidence.py` (convention text), `scripts/bmad_loop_baseline_drift_check.py` (remedy text), `docs/how-to/pixi-tasks.md`, `docs/how-to/troubleshoot-bmad-agent-loops.md`; a team-memory correction through `scribe capture`
**Spec:** `planning-artifacts/specs/spec-87-11-the-build-skills-and-recovery-recipes-preserve-before-they-revert-or-rebuild.md`
**Given** the rendered `bmad-build-auto` and `bmad-build` skills
**When** `render_skill.py` resolves their customization
**Then** the persistent facts say: before any `intent_gap` or `bad_spec` revert, run `marshal preserve tag --producer build`, cite the tag in the triage log, and leave the push to the supervisor or the operator
**And** the recovery recipe's first step preserves the source (`--producer hand`); the troubleshooting doc matches the resolve skill's `--restore-patch` refusal; `governance-currency` and the instruction-parity meta-test stay green

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-REQ-234` (FR-234). Restored: `MARSHL-REQ-234` from `archive-v6/epics.md` line 9569 (Story 87.11's `**FR/AD:**` line: `FR-234`).
