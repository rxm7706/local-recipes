---
title: "49.1: Herald's absorbed Spec folders move to the archive home"
type: chore
ticket: 1
created: '2026-10-27'
status: done
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
baseline_revision: '9dd0a8f1f9'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md
  - docs/dreams/one-chain-per-station.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md
  - docs/governance/chain-sprawl-baseline.json
  - docs/foundry/capability-ledger.yaml
deferred: []
---

<intent-contract>

## Intent

**Problem:** spec-one-chain-per-station:CHNSTN-CAP-11 (operator ruling 2026-09-29; CHAIN-STANDARD §11) sends everything the
fleet retires to `archive/<original path>`. Its order is: the archived Dreams first (PR #2328, 2026-10-26), then the
absorbed and archived Spec folders, each with its memlog and every companion. At `9dd0a8f1f9` (2026-10-27), 9 herald
folders still read `status: absorbed` under `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/specs/`: `spec-deck-family-currency`, `spec-deck-family-lockstep`, `spec-deck-visual-qa`, `spec-design-sync-loop`, `spec-herald-moments-2-4-live-backend`, `spec-herald-moments-2-4-missing-surface`, `spec-pptx-custom-shapes`, `spec-pptx-deck-generation`, `spec-pyforge-pages`.

**Approach:**
- **Carry the live companions first (operator ruling 2026-10-27).** `spec-deck-family-currency/facts-ledger.md`, `spec-deck-family-currency/infographic-standard.md` are not records: a program, test or workflow opens each, or an instruction surface names it as the current home. Each moves with `git mv` to `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/<same name>`, and its readers follow it there. The absorbed folder's memlog gains an event naming where the companion went, before the folder moves.
- **Then the move.** Each of the 9 folders moves with `git mv` to `archive/<original path>`, with its pointer `SPEC.md`,
  its `.memlog.md` and its record companions. Nothing is deleted, and no moved file's text changes, apart from the memlog
  event appended before the move.
- **Pointers follow, records do not.** These follow the move:
  - every live pointer that named a moved path (code, tests, workflows, docs, deck headers);
  - `docs/foundry/capability-ledger.yaml`'s source paths;
  - the `SPEC.md` lines that name a moved path, script-rendered under the memlog with anchors asserted once and both
    self-validate passes logged.

  Memlogs, story specs, epic bodies, PRD prose, ledgers, research and the Dreams' own logs keep the path they were written
  with. `archive/<original path>` is structure-preserving, so the old path still reads.
- **Detector baselines.** `chain-sprawl`'s baseline drops the entries for the moved folders.

Ledger key: `49-1-herald-s-absorbed-spec-folders-move-to-the-archive-home`.
Type / Effort / Deps: chore / S / —.

### Living CAP citations

- spec-one-chain-per-station:CHNSTN-CAP-11: the Guild's. Herald mints no CAP and no FR, in the relay shape of doctor
  Epic 36, marshal Epic 75, herald Epic 33 and the 2026-10-26 mop. See CHAIN-STANDARD §11.
- `spec-feature-flag-governance` Q1: a `chore` needs no flag.
- Siblings, the other seven station stories of the 2026-10-27 one-PR close-out: atlas 45.1, doctor 54.1, herald 49.1,
  marshal 112.1, mason 36.1, scribe 30.1, steward 116.1, warden 24.1.

## Acceptance Criteria

- Given the 9 folders named above, when `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/specs/` is listed, then none of them is there, and each sits at `archive/_bmad-output/projects/pyforge-herald/planning-artifacts/specs/<same name>/` with the same files, less any carried companion.
- Given a moved file, when it is diffed against its pre-move content, then it is byte-identical, apart from the one memlog event appended before the move.
- Given every live pointer that named a moved path, when the repo is grepped, then it names the new path. `governance-currency`, `spec-surface`, `ad-citation`, `chain-sprawl`, `dream-chain` and `detectors-ci` all exit 0.
- Given the station suite, when `pixi run --frozen -e pyforge-herald pyforge-herald-test` runs, then it passes.

## Tasks

1. Carry each live companion into `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/`, with a memlog event on the absorbed folder first.
2. `git mv` the 9 folders to `archive/<original path>`.
3. Re-point every live pointer, and prune `docs/governance/chain-sprawl-baseline.json`.
4. Append a memlog event to `spec-pyforge-herald` (and to each co-governor the detector names), script-render the
   `SPEC.md` lines that name a moved path, then run a scoped `--write-baseline --spec`.
5. Run the planning detectors and the station suite, and read every verdict from the exit code.

## Boundaries & Constraints

**Always:**
- Move with `git mv`.
- Read every verdict from the exit code, never through a pipe.

**Never:**
- Do not archive a live companion.
- Do not delete a file.
- Do not rewrite a dated record to name the new path.
- Do not hand-edit `sprint-status-ledger.yaml` or any `SPEC.md`.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| record-only folder | pointer, memlog and record companions | whole folder under `archive/` | — |
| live companion | a program, test or workflow opens it | carried to `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/`; its readers repointed | — |
| dated record naming the old path | memlog, story spec, PRD prose | left as written | — |
| capability ledger row | `source:` names a moved Spec | names the archive path | — |

</intent-contract>

## Binding

- Parent capability: spec-one-chain-per-station:CHNSTN-CAP-11 (Guild relay; no herald CAP or FR).
- Dream: `docs/dreams/one-chain-per-station.md`, § *2026-10-27 — The absorbed Spec folders and the last side archives leave the live tree*.
- Ledger key: `49-1-herald-s-absorbed-spec-folders-move-to-the-archive-home`.
- Deps: none.
- Flag: none. This is a `chore` (`spec-feature-flag-governance` Q1).

## Verification

**Commands:**
- `pixi run -e pyforge-guild chain-sprawl-check`: expect exit 0.
- `pixi run -e pyforge-guild spec-surface-check`: expect exit 0 after the scoped stamps.
- `pixi run --frozen -e pyforge-herald pyforge-herald-test`: expect a pass.

**Manual checks:**
- `grep -l '^status: absorbed' _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/specs/*/SPEC.md`: expect no output.

## Review Triage Log

- **2026-10-27 — Independent review** (fresh reviewer, diff `9dd0a8f1f9..6a3ed54289`, read-only, scripted checks over the whole set): 0 deleted files, 399 pure renames + 10 memlogs changed only by the appended event; SPEC.md diffs limited to the documented lines with CAP counts unchanged. Fleet findings, all fixed in this PR:
  - `[high]` `[patch]` the conda-forge-expert surface lost its drift governor when spec-packaging-factory and spec-conda-forge-expert-rebuild moved: operator ruling 2026-10-27, `spec-pyforge-mason` governs it with normal drift.
  - `[high]` `[patch]` steward `test_fresh_clone_class_path.py` made the same directory twice once the playbook and the matrix both lived in `spec-pyforge-steward/`; it now passes `exist_ok=True`.
  - `[medium]` `[patch]` live pointers the rewrite rule missed were fixed: paths split across lines, relative `spec-archive/` links, marshal `index.md` rows in the wrong station, a layout listing.
  - `[medium]` `[patch]` two more live companions were carried: steward `failure-modes.md` and `cluster-bringup-facts.md`. The atlas kedro audit report and VS Code decision are records and stay archived.
  - `[low]` `[patch]` the carried spine is the pap host spine, not the canopy spine; the claims that moved text is unchanged are corrected in the Dream entry.
  - `[low]` `[defer]` `scripts/.spec-surface-baseline.json` still holds entries for Specs no longer discovered. A scoped stamp cannot drop a vanished Spec, and a bare stamp is forbidden. The verdict ignores them.

## Auto Run Result

Status: done

Summary: herald's 9 absorbed Spec folders moved to the archive home; `facts-ledger.md` and `infographic-standard.md` carried into `spec-pyforge-herald/`; `.gitignore` governed by `spec-pyforge-herald`. No folder under the station `specs/` reads `status: absorbed`; spec-surface, chain-sprawl, ad-citation and governance-currency exit 0.

## Criteria from v6 epics.md (Story 49.1)

As a reader of the herald planning tree,
I want the station's 9 absorbed Spec folders to live under `archive/<original path>`, each with its pointer, memlog and record companions,
So that `specs/` holds the station Spec, its declared seams and its story specs only, and nothing an absorbed Spec said is lost.

**Type:** chore • **Effort:** S • **Deps:** — • **FR/AD:** spec-one-chain-per-station:CHNSTN-CAP-11 (CHAIN-STANDARD §11 step 2: the absorbed and archived Spec folders move, each with its memlog and every companion; readers follow the move); no herald CAP or FR
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `archive/_bmad-output/projects/pyforge-herald/planning-artifacts/specs/spec-<slug>/` × 9 (each moved with `git mv`: its pointer `SPEC.md`, its `.memlog.md` and its record companions); the 2 live companions `spec-deck-family-currency/facts-ledger.md`, `spec-deck-family-currency/infographic-standard.md` carried with `git mv` into `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/` before their folders move (operator ruling 2026-10-27), their readers following; every live pointer that named a moved path (code, tests, workflows, docs, `docs/foundry/capability-ledger.yaml`'s source paths); `docs/governance/chain-sprawl-baseline.json` (the moved folders' entries leave); `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/.memlog.md` (the surface reconcile)
**Spec:** `planning-artifacts/specs/spec-49-1-herald-s-absorbed-spec-folders-move-to-the-archive-home.md`
**Given** at `9dd0a8f1f9` 9 `status: absorbed` Spec folders sat under the station `specs/` directory
**When** each live companion is carried into `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/` and every absorbed folder moves to `archive/<original path>`
**Then** no folder under `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/specs/` reads `status: absorbed`, each moved folder keeps its files, and every live pointer names the file's new path
**And** `chain-sprawl` (its baseline pruned), `dream-chain`, `governance-currency`, `spec-surface`, `ad-citation`, `chain-completeness`, `chain-currency` and `detectors-ci` stay green, and the station suite passes
**Status:** done
