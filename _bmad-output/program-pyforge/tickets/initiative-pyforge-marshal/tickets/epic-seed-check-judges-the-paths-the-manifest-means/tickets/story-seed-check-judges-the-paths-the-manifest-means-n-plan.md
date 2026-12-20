---
title: '70.1: Seed check judges the paths the manifest means, never its placeholders'
type: bugfix
ticket: 1
created: '2026-09-28'
status: done
review_loop_iteration: 0
followup_review_recommended: false
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - docs/dreams/pyforge-marshal.md
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/templates/manifest.yaml
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/context.py
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** `pixi run --frozen -e pyforge-guild marshal seed check --json` exits 1 on this repository with `result.failing: true`. Its HARD `artifact-missing` findings include five literal placeholders — `docs/dreams/{{ slug }}.md` (`starter-dream`), `_bmad-output/projects/{{ slug }}/.bmad-config.toml` (`project-config`), `_bmad-output/projects/{{ slug }}/planning-artifacts/specs/README.md` (`specs-readme`), `presentations/{{ slug }}/` (`deck-scaffolding`), `_bmad-output/projects/{{ slug }}/` (`project-subtree`) — and the literal glob `.claude/skills/**` (`claude-skills`, class `unclassified-deferred`). All eight projects here carry every rendered path. The cause:
- `seed/verbs/check.py::run_check` hands the packaged manifest to `detect.inventory.classify` and `plan.build.build_plan` unrendered, and its `ARTIFACT_MISSING` branch reports every `ABSENT` entry with a pending action.
- Only `seed/verbs/init.py::_manifest_for_init` substitutes `{{ slug }}` (`entry.path.replace("{{ slug }}", slug)`, `:387`); `init.py`'s own docstring records that `check` cannot verify a templated entry and leaves it for a later story (Story 10.7). AD-55 declares a manifest path templated on the slug.
- `cli/seed.py` already resolves a project for `check` (`_resolve_project_slug`: `--project`, then `BMAD_ACTIVE_PROJECT`, then the target's `_bmad/custom/.active-project` marker) and uses it only for the `[context]` read.
- An `unclassified-deferred` entry has no class contract (`model/artifact.py` excludes it from `CLASS_BEHAVIOR`); Story 12.2's oracle already excludes it explicitly.
- *(Amended 2026-09-28, operator ruling.)* `.bmad-loop/policy.toml` (`bmad-loop-policy`, generated-derived, `templates/manifest.yaml:236-245`) is HARD `artifact-missing` on the primary checkout, yet every writer renders it into a loop home only — `adapters/harness_bmadloop.py::write_policy_toml(effective, <loop_home>)` (`:797`), from `cli/config.py:732` (`--write-harness-policy`), `cli/refresh.py:135`, `cli/adapters.py:1490` and `cli/spin.py:744`, on the homes `marshal init` provisions (`~/.bmad-loops/<slug>`, branch `loop/<slug>`). The manifest has no word for where an entry is required: `_ENTRY_KEYS` (`model/manifest.py`) has no scope key and `AppliesTo` names seed verbs only. The operator ruled that the file is required in loop homes only — this repository is the seed's home, not a loop home — and that the model entry carries that scope.

**Approach:**
- Move the substitution into `seed/model/manifest.py` as the one renderer (for example `render_slug_paths(manifest, slug) -> Manifest`, `dataclasses.replace` per entry, a no-op where the placeholder is absent). `_manifest_for_init` calls it; `init`'s behaviour is byte-identical.
- `run_check` gains a keyword-only `slug: str | None = None`. With a non-empty slug, the manifest is rendered before `classify`/`build_plan`, so every templated entry is classified, planned and reported at its rendered path.
- With no slug, each entry whose path still carries `{{ slug }}` is left out of classification and planning and yields one INFO `slug-unresolved` finding (new `FindingType`), path = the templated path, message naming the entry, remedy naming `--project`. INFO never affects `failing`.
- An `unclassified-deferred` entry never yields `ARTIFACT_MISSING` (its `ABSENT` classification is skipped in the finding loop, the way `REFERENCED` already is).
- `cli/seed.py::run_check` passes the slug `_resolve_project_slug` returns (an empty string is "no slug").
- `init.py`'s docstring paragraph on the check gap is replaced by a pointer to this story; the PRD-J1 test in `test_seed_verbs_init.py` checks the full manifest with the init slug instead of a manifest that excludes templated entries.
- **The loop-home scope (amended 2026-09-28, operator ruling).** `model/manifest.py` gains one closed optional entry key, `required_in`, added to `_ENTRY_KEYS` and validated the way `applies_to` is (a `RequiredIn` enum whose one member is `loop-home`; an unknown value is a `ManifestError` prefixed with the entry id; absent means required in every checked repository). `templates/manifest.yaml`'s `bmad-loop-policy` gains `required_in: loop-home`, and its rationale says why (rendered per loop home; a primary checkout never holds one). No other entry changes; `model_version` stays `1.0.0` and the manifest keeps 43 entries.
- `cli/seed.py::run_check` resolves whether the target is a loop home: the `VcsPort.list_worktrees` entry whose path is the target carries a branch `core/context.slug_from_loop_branch` accepts (`loop/<slug>`). It passes `run_check` a keyword-only `in_loop_home: bool | None` — `None` when the listing fails or no entry matches. A keyword-only `vcs` seam defaults to the real adapter, the way `manifest=` does.
- In `run_check`'s `ARTIFACT_MISSING` branch, an absent entry with `required_in: loop-home` yields no finding when `in_loop_home is False`, beside the existing `applies_to` skip (`check.py:389-400`). `True` or `None` judges it as today: an unreadable target never passes on the scope.

Checking this repository still applies: the model was extracted from it and SC-02 / Story 12.2 hold it to the model, so it is never exempted by name. After this story its remaining findings are true and none is HARD — never adopted (`model-behind`, DRIFT), plus the DRIFT and INFO findings for managed regions, referenced dependencies and the kit — so it reads `failing: false` and exits 0 without `--strict`. `.bmad-loop/policy.toml` is not owed on it: the scope is the manifest entry's and holds for every primary checkout, not an exemption of this repository. Whether `adopt` should also skip a `loop-home` entry off a loop home is Story 12.2's (K-02) question, not this story's.

Ledger key: `70-1-seed-check-judges-the-paths-the-manifest-means-never-its-placeholders`.
Ledger status (do not edit the ledger): `backlog`.
Type / Effort / Deps: fix / S / —.

### Living CAP citations

- `spec-pyforge-marshal` MARSHL-CAP-279 (FR-225; amended 2026-09-28, operator ruling: `.bmad-loop/policy.toml` is required in loop homes only, a scope the manifest entry carries); AD-55 (amended in place 2026-09-28: the entry's optional `required_in`).
- Kinship: Story 10.7 (the gap named in `init.py`), Story 12.2 (the local-recipes oracle, K-02); `spec-pyforge-steward:STEWRD-CAP-162` (steward Story 73.1: `steward session check` reads this command's envelope whatever its exit code — the parse half, a separate steward CAP, not this story).

## Acceptance Criteria

- Given a fixture repository carrying `docs/dreams/demo.md`, `_bmad-output/projects/demo/.bmad-config.toml`, `_bmad-output/projects/demo/planning-artifacts/specs/README.md`, `presentations/demo/` and `_bmad-output/projects/demo/` When `marshal seed check --project demo --json` runs Then no finding's path contains `{{` and none of the five templated entries is `artifact-missing`
- Given the same fixture without `docs/dreams/demo.md` When the check runs with `--project demo` Then a HARD `artifact-missing` finding names `docs/dreams/demo.md` and `failing` is true
- Given no `--project`, no `BMAD_ACTIVE_PROJECT` and no marker When the check runs Then the five templated entries yield five INFO `slug-unresolved` findings naming `--project`, none is classified at a literal placeholder path, and `failing` is unaffected by them
- Given `BMAD_ACTIVE_PROJECT=demo`, or the target's marker reading `demo`, When the check runs without `--project` Then the entries are judged at the `demo` paths
- Given a manifest `unclassified-deferred` entry whose path is a glob with no literal match When the check runs Then it yields no `artifact-missing`
- Given `seed init` into a fresh directory with `--slug demo` When `run_check` runs on it with `slug="demo"` against the full packaged manifest Then the templated entries are conformant (the PRD-J1 test's exclusion is retired)
- Given the renderer called by both `init` and `check` When a manifest path carries no placeholder Then it is returned unchanged
- Given the rendering removed from `run_check` When the fixture case runs Then `docs/dreams/{{ slug }}.md` is reported missing and the test fails (mutation)
- Given a fixture repository without `.bmad-loop/policy.toml`, checked out on `main` When `marshal seed check --project demo --json` runs Then no finding names `.bmad-loop/policy.toml` (amended 2026-09-28)
- Given the same fixture checked out on `loop/demo` (a loop home) When the check runs Then a HARD `artifact-missing` finding names `.bmad-loop/policy.toml` and `failing` is true
- Given a target whose worktree listing fails (`in_loop_home` is `None`) When the check runs Then the absent `.bmad-loop/policy.toml` is HARD `artifact-missing`, as today
- Given the packaged manifest When it loads Then it holds 43 entries at `model_version` 1.0.0 and `bmad-loop-policy` carries `required_in: loop-home`; given an entry declaring `required_in: nowhere` Then `load_manifest` raises `ManifestError` prefixed with that entry's id
- Given the scope check removed from `run_check` When the `main` fixture runs Then `.bmad-loop/policy.toml` is reported missing and the test fails (mutation)

## Boundaries & Constraints

**Always:** Implement only the Surface named in `epics.md` Story 70.1. One renderer, in `seed/model/manifest.py`, called by `init` and `check` (P-03: no module re-derives a sibling's rule). The slug comes from the command's existing resolution, never from state. `check` stays read-only (no `seed.fs` import, no writes). A truly absent rendered path stays HARD. The loop-home scope lives on the manifest entry (`required_in`) and is resolved at the CLI boundary from the target's own branch; it is never a test of a path or a repository name.

**Never:**
- Do not add a `slug` key (or any key) to the seed state schema.
- Do not exempt this repository, or any repository, by name or path.
- Do not change `init`'s or `adopt`'s plans or `build_plan`. The packaged `manifest.yaml` changes only by `bmad-loop-policy`'s `required_in` and its rationale: no entry, class, path or `model_version` moves (amended 2026-09-28; the prior rule left the manifest untouched).
- Do not let the scope pass a loop home, or a target whose branch cannot be read: there `.bmad-loop/policy.toml` stays HARD when absent (amended 2026-09-28; the prior rule left this finding to Story 12.2's K-02).
- Do not touch steward's session check (`src/shared/packages/pyforge-steward/src/pyforge/steward/session.py`); its parse of this JSON is `spec-pyforge-steward:STEWRD-CAP-162`.
- Do not hand-edit `sprint-status-ledger.yaml` or `SPEC.md`; do not run `scripts/bmad-switch`.

Co-governing Specs: `spec-pyforge-marshal` (owner of `src/shared/packages/pyforge-marshal/**`) and `spec-pyforge-core` (co-governs every station's `src/`) — reconcile each one the spec-surface detector names.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| slug resolved, paths present | `--project demo`, rendered paths exist | no templated finding | none |
| slug resolved, a path absent | `docs/dreams/demo.md` missing | HARD `artifact-missing` naming it | `failing` true |
| no slug | no flag, env or marker | five INFO `slug-unresolved`; nothing classified at a placeholder | `failing` unaffected |
| env or marker only | `BMAD_ACTIVE_PROJECT` / marker `demo` | judged at `demo` paths | none |
| unclassified-deferred glob | `.claude/skills/**` | no `artifact-missing` | none |
| this repository's primary checkout | marker names a station | no `{{` path, no glob finding, no `.bmad-loop/policy.toml` finding; `model-behind` and the other DRIFT / INFO findings remain | `failing` false, exit 0 without `--strict` |
| not a loop home | branch `main`, `.bmad-loop/policy.toml` absent | no finding for `bmad-loop-policy` | none |
| loop home | branch `loop/demo`, `.bmad-loop/policy.toml` absent | HARD `artifact-missing` naming it | `failing` true |
| branch unreadable | worktree listing fails | judged as today (HARD when absent) | never passes on the scope |
| unknown scope value | an entry with `required_in: nowhere` | `ManifestError` prefixed with the entry id | manifest load fails, as for any schema error |
| `init --slug demo` | fresh directory | unchanged plan and files | as today |

</intent-contract>

## Source

Contract authored from the operator's 2026-09-28 direction, `docs/dreams/pyforge-marshal.md`'s 2026-09-28 entry (*`marshal seed check` judges the paths the manifest means*) and `spec-pyforge-marshal` MARSHL-CAP-279 with its 2026-09-28 direction entry in the Spec's `.memlog.md` (the reproduction and the file:line evidence), decomposed the same session as Epic 70's mint. Amended the same day from the operator's ruling that `.bmad-loop/policy.toml` is required in loop homes only (the Spec's `.memlog.md` decision entry of 2026-09-28 and MARSHL-CAP-279's amended text).

## Binding

Parent Spec capability: `spec-pyforge-marshal` MARSHL-CAP-279 (FR-225).
Ledger key: `70-1-seed-check-judges-the-paths-the-manifest-means-never-its-placeholders`.
Ledger status at mint: `backlog`.
Amended 2026-09-28 (operator ruling): the loop-home scope for `.bmad-loop/policy.toml`; key and status kept.
Policy: no `[epic_surfaces]` entry; the Surface, including `seed/templates/manifest.yaml`, is inside marshal's default surface.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` — expected: pass (the station's `verify_commands`; MRS-GATE-010 binding).
- `pixi run --frozen -e pyforge-ci pyforge-deps-test` — expected: pass (the station's `verify_commands`; MRS-GATE-010 binding).

**Manual checks:**
- On the primary checkout, `pixi run --frozen -e pyforge-guild marshal seed check --json` carries no finding whose path contains `{{`, no `.claude/skills/**` finding and no `.bmad-loop/policy.toml` finding, reads `result.failing: false` and exits 0.

## Review Triage Log

- 2026-10-04 — Build complete (hand-built, branch `land/pyforge-marshal-70-1`); ready for an independent review.
  Every behaviour AC carries a test that fails with its rule removed (17 mutants, all killed, run on a scratch copy of
  the package). Story 86.1's note for this story is folded in: `render_slug_paths` re-runs the one-owner rule
  (`_refuse_shared_paths`) on the rendered entries, so `init` (a `UsageError` naming `--slug`) and `check` (a
  `UsageError` naming the project slug, exit 2) refuse a slug that renders two owners of one path. A detached-HEAD
  target reads `in_loop_home=None`, never `False` (Boundaries: a target whose branch cannot be read never passes on
  the scope). Manual check on the primary checkout (marker `pyforge-steward`): exit 0, `failing: false`, no `{{`
  path, no `.claude/skills/**` and no `.bmad-loop/policy.toml` finding. One file outside the named Surface:
  `src/shared/packages/pyforge-marshal/docs/finding-remedy-reference.md` gains the `slug-unresolved` row, because
  `tests/meta/test_finding_remedy_reference_sync.py` requires every `FindingType` (with its exact remedy) there.
- 2026-10-04 — Found while building, outside this story's ACs and Surface (for the operator's triage, not deferred
  here): (1) `seed check` never reads `state.skips` -- an absent artifact the operator recorded a skip for is still
  HARD `artifact-missing` with the remedy "run `marshal seed adopt`", which would skip it (Story 86.1 made adopt and
  update honour recorded skips; `verbs/check.py` imports no `verbs.skips`). (2) Story 86.1's note also asked that
  `tests/unit/test_seed_verbs_update.py::_shipped_entries_for_slug` call `render_slug_paths` instead of its own
  `str.replace`; that file is outside this story's Surface. (3) A directory entry that a commit really creates as a
  directory makes `verbs/adopt.py::_managed_artifact_after_apply` read it as a file (`IsADirectoryError`), so `seed
  init` against the full packaged manifest cannot write state -- the record half of what `DW-marshal-86-1` tracks for
  the commit dispatchers.

## Criteria from v6 epics.md (Story 70.1)

As an operator (or steward's session check) reading `marshal seed check --json`,
I want the check to judge the manifest's templated paths at the project the command already resolves, and to say so when it cannot,
So that `failing` names real gaps instead of files that could never exist under a literal `{{ slug }}` name.

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-marshal MARSHL-CAP-279 (FR-225; amended 2026-09-28); AD-54, AD-55
(amended in place 2026-09-28), AD-60 • Story 10.7 (the gap named), Story 12.2 (the oracle, K-02) • `spec-pyforge-steward:STEWRD-CAP-162`
(Kinship: steward's session check reads this envelope)
**Surface:**
- `src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/model/manifest.py`: the one `{{ slug }}` path renderer (moved
  from `verbs/init.py::_manifest_for_init`, which now calls it); the closed optional entry key `required_in` (`loop-home`;
  absent = every checked repository), in `_ENTRY_KEYS`, an unknown value a `ManifestError` naming the entry.
- `src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/templates/manifest.yaml`: `bmad-loop-policy` gains
  `required_in: loop-home` and a rationale naming the scope; no other entry, and `model_version` stays `1.0.0`.
- `src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/verbs/check.py`: `run_check` gains keyword-only `slug` and
  `in_loop_home`; templated entries are rendered before `classify`/`build_plan`; with no slug they yield one INFO
  `slug-unresolved` finding each and are left out of classification; an `unclassified-deferred` entry never yields
  `artifact-missing`; an absent `loop-home` entry yields none when `in_loop_home` is false (true or unreadable: as today).
- `src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/detect/findings.py`: the `slug-unresolved` finding type (INFO,
  remedy naming `--project`).
- `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/seed.py`: `run_check` passes the slug `_resolve_project_slug`
  already resolves, and whether the target is a loop home (its `VcsPort.list_worktrees` entry's branch, by
  `core/context.slug_from_loop_branch`; `None` when unreadable), behind a keyword-only `vcs` seam.
- `src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/verbs/init.py`: calls the moved renderer; its docstring's
  "check cannot verify a templated entry" paragraph is replaced by a pointer to Story 70.1.
- Tests: `src/shared/packages/pyforge-marshal/tests/unit/test_seed_verbs_check.py`,
  `src/shared/packages/pyforge-marshal/tests/unit/test_seed_cli_seed_check.py`,
  `src/shared/packages/pyforge-marshal/tests/unit/test_seed_model_manifest.py`,
  `src/shared/packages/pyforge-marshal/tests/unit/test_seed_templates_manifest.py`,
  `src/shared/packages/pyforge-marshal/tests/unit/test_seed_detect_findings.py`,
  `src/shared/packages/pyforge-marshal/tests/unit/test_seed_verbs_init.py` (the PRD-J1 test checks the full manifest with the
  init slug).

**Given** a fixture repository carrying `docs/dreams/demo.md`, `_bmad-output/projects/demo/.bmad-config.toml`, its
`planning-artifacts/specs/README.md`, `presentations/demo/` and `_bmad-output/projects/demo/`
**When** `marshal seed check --project demo --json` runs
**Then** no finding's path contains `{{` and none of the five templated entries is `artifact-missing`; removing
`docs/dreams/demo.md` yields HARD `artifact-missing` naming `docs/dreams/demo.md`
**And** with no `--project`, no `BMAD_ACTIVE_PROJECT` and no marker, the five entries yield five INFO `slug-unresolved`
findings and `failing` is unaffected by them; an `unclassified-deferred` glob entry never yields `artifact-missing`; with
`.bmad-loop/policy.toml` absent, a fixture on `main` reports no finding for it, the same fixture on `loop/demo` reports it HARD
`artifact-missing`, and a target whose branch cannot be read reports it as today; the packaged manifest loads 43 entries at
`model_version` 1.0.0 with `bmad-loop-policy` carrying `required_in: loop-home`, and an unknown `required_in` value is a
`ManifestError`; removing the scope check makes the `main` fixture report the file missing (mutation); on this repository's
primary checkout no `{{` path, no `.claude/skills/**` finding and no `.bmad-loop/policy.toml` finding remains and the check reads
`failing: false`; `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` green
**Amended 2026-09-28 (operator ruling):** the loop-home scope for `.bmad-loop/policy.toml` joins the story (key, status and
Deps kept); the prior text left that finding to Story 12.2's K-02 and the packaged manifest untouched.

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-REQ-225` (FR-225). Restored: `MARSHL-REQ-225` from `archive-v6/epics.md` line 7745 (Story 70.1's `**FR/AD:**` line: `FR-225`).
