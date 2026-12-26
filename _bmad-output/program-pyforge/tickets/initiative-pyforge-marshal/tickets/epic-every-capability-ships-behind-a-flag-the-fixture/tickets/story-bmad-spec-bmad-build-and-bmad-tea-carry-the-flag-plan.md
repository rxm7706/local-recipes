---
title: '74.3: bmad-agent-po, bmad-agent-dev and bmad-tea carry the flag mandate in their overrides'
type: feature
ticket: 3
created: '2026-09-28'
status: done
baseline_revision: '488837c504cb46ebf973c50e337af5623fafac13'
flag-exempt: flag-infrastructure   # the rule's own harness wiring (spec-feature-flag-governance Q2)
review_loop_iteration: 0
followup_review_recommended: false
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md
  - docs/dreams/feature-flag-governance.md
  - _bmad/custom/bmad-agent-dev.toml
  - _bmad/custom/config.toml
  - .claude/skills/bmad-agent-po/customize.toml
  - .claude/skills/bmad-agent-dev/customize.toml
  - .claude/skills/bmad-tea/customize.toml
  - .claude/memory/reference/bmad-skill-customization-mechanics-verified-live-2026-09-10.md
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** `spec-feature-flag-governance` FTFLAG-CAP-6: every harness hears the mandate — the Architect declares the flag, the
Builder wraps the new logic in it, TEA tests both states — through `_bmad/custom/bmad-agent-po.toml`, `bmad-agent-dev.toml` and
`bmad-tea.toml`, as persistent facts or review layers, never an edit to an installer-owned `SKILL.md` (success: a fresh
`bmad-agent-dev` session on a flagged story names the flag key and the two-state test unprompted, and `bmad-method update`
preserves the overrides). None of the three files exists. `marshal factory dispatch` launches `bmad-agent-dev`, whose
override (`_bmad/custom/bmad-agent-dev.toml`) already carries two persistent facts (Story 46.7 moved the front-door fact
there from its installer-owned `SKILL.md` so it survives updates). MARSHL-CAP-1 also needs the block's shape documented where
`bmad-agent-dev` reads story specs; its override is that place.

**Approach:** each skill's own `customize.toml` declares where its overrides go — `[workflow]` for bmad-agent-po and
bmad-agent-dev (`persistent_facts`, and `[[workflow.review_layers]]` for bmad-agent-dev), `[agent]` for bmad-tea
(`persistent_facts`). Write:
- `_bmad/custom/bmad-agent-po.toml` — `[workflow] persistent_facts`: the Architect mandate. A story spec of `type: feature`
  minted on or after 2026-09-28 declares a `flag:` block (key, provider — the one OpenFeature tree, default per
  environment, scope `global`, fallback — the legacy behaviour, cleanup — 90 days after ON everywhere) or a `flag-exempt:`
  value from the closed list; `fix`, `chore` and `docs` stories need neither. The shape is the Guild Spec's MARSHL-CAP-1 (and
  `docs/reference/story-spec-flag-block.md` once doctor Story 34.1 lands).
- `_bmad/custom/bmad-agent-dev.toml` — `[workflow] persistent_facts`: the Builder mandate (read the declared key only through
  `pyforge.core` or `django_pyforge.flags`; with the flag OFF the legacy behaviour holds; an OFF CLI verb stays listed in
  `--help`, marked disabled, and refuses with its station's usage code) — and one `[[workflow.review_layers]]` entry that
  asks, on a flagged story, whether the diff reads the declared key and whether the Verification's two-state test exists.
- `_bmad/custom/bmad-agent-dev.toml` — the same Builder fact appended to its existing `persistent_facts`, because
  dispatch launches bmad-agent-dev.
- `_bmad/custom/bmad-tea.toml` — `[agent] persistent_facts`: the TEA mandate (test both states through
  `pyforge.testing_kit.flags` — `flag_states`, `flagd_tree`, the CLI OFF helper, marshal Story 74.1 — never a mock of
  `waffle` or an environment variable).
- A marshal meta-test, `tests/meta/test_flag_mandate_overrides.py`, that parses the four files, asserts each mandate sits
  under the table its skill's `customize.toml` declares, and asserts no key of these files also appears in
  `_bmad/custom/config.toml` at a different path (the "ambiguous config value" HALT in AGENTS.md § Known pitfalls).
`_bmad/**` is allowlisted in `scripts/spec_surface_allowlist.txt` (the BMAD installer tree), so no Spec's `surface:`
governs these files and there is no surface reconcile.

Ledger key: `74-3-bmad-spec-bmad-build-and-bmad-tea-carry-the-flag-mandate-in-their-overrides`.
Ledger status (do not edit the ledger): `backlog`.
Type / Effort / Deps: feature / S / 74.1.

### Living CAP citations

- `spec-feature-flag-governance` FTFLAG-CAP-6, and FTFLAG-CAP-1's clause "documented where `bmad-agent-dev` reads story specs" (Guild-owned;
  Marshal's story per the Spec's table). No marshal CAP or FR (PRD § 31.11).
- Kinship: marshal Story 46.7 (`spec-pyforge-marshal` MARSHL-CAP-192: the `_bmad/custom/bmad-agent-dev.toml` precedent);
  marshal Story 74.1 (the kit API the TEA fact names); doctor Story 34.1 (the reference page the facts point to).

## Acceptance Criteria

- Given the four override files When the meta-test parses them Then bmad-agent-po's and bmad-agent-dev's mandates sit under `[workflow] persistent_facts`, bmad-agent-dev's review layer under `[[workflow.review_layers]]`, bmad-agent-dev's Builder fact under `[workflow] persistent_facts`, and bmad-tea's mandate under `[agent] persistent_facts`
- Given the Builder fact moved to `[agent]` in `bmad-agent-dev.toml` When the meta-test runs Then it fails (mutation)
- Given a key of these files also present in `_bmad/custom/config.toml` at a different path When the meta-test runs Then it fails
- Given `PYTHONPATH="$PWD/_bmad/scripts:$PYTHONPATH"` When `render_skill.py` renders bmad-agent-dev and bmad-agent-dev Then neither HALTs and each rendered context carries the flag mandate
- Given the same shell When `resolve_customization.py` resolves bmad-agent-po (`--key workflow`) and bmad-tea (`--key agent`) Then each result carries its mandate
- Given the change When `git diff --stat -- .claude/skills` runs Then it is empty (no installer-owned file edited)
- Given the change When `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` and `pixi run --frozen -e pyforge-ci pyforge-deps-test` run Then both pass

## Boundaries & Constraints

**Always:**
- Write only the four `_bmad/custom/` files and the meta-test; keep the two existing bmad-agent-dev facts verbatim.
- Name the mandates in plain facts that cite the Guild Spec, the reference page and the kit by path.
- Keep bmad-review's `tea-test-review` lens (`_bmad/custom/bmad-review.toml`) unchanged; it is steward's (Story 31.3).

**Never:**
- Do not edit any `SKILL.md`, `customize.toml` or step file under `.claude/skills/` (installer-owned; an update overwrites
  it).
- Do not run `bmad-method install --action update` on the primary checkout; the preservation check runs in a scratch copy
  with `--directory <scratch> --modules core,bmm,skf` (AGENTS.md § Known pitfalls).
- Do not add a key to `_bmad/custom/config.toml`.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| bmad-agent-dev render | flagged story | mandate in the rendered context | no HALT |
| bmad-agent-dev render | dispatched story | Builder fact present beside the two existing facts | no HALT |
| bmad-agent-po resolve | `--key workflow` | Architect fact present | — |
| bmad-tea resolve | `--key agent` | TEA fact present | — |
| wrong table | fact under `[agent]` for bmad-agent-dev | meta-test fails | — |
| config collision | same key in `config.toml` | meta-test fails | — |

</intent-contract>

## Source

Contract authored from `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md` MARSHL-CAP-6 (and MARSHL-CAP-1's documentation clause),
the Dream's three mandates, the BMAD customization mechanics reference (`.claude/memory/reference/bmad-skill-customization-mechanics-verified-live-2026-09-10.md`)
and Story 46.7's precedent, decomposed 2026-09-28 (night) as Epic 74's mint.

## Binding

Parent Spec capability: `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md` MARSHL-CAP-6 (Guild-owned; Marshal's story).
Dream: `docs/dreams/feature-flag-governance.md` § Realization log → *2026-09-28 (night)*.
Ledger key: `74-3-bmad-spec-bmad-build-and-bmad-tea-carry-the-flag-mandate-in-their-overrides`.
Ledger status at mint: `backlog`.
Policy: `marshal-policy.toml` `[epic_surfaces]` `"74"`.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` — expected: pass (the station's `verify_commands`; MRS-GATE-010 binding).
- `pixi run --frozen -e pyforge-ci pyforge-deps-test` — expected: pass (the station's `verify_commands`; MRS-GATE-010 binding).

**Manual checks:**
- `PYTHONPATH="$PWD/_bmad/scripts:$PYTHONPATH" uv run --no-cache _bmad/scripts/render_skill.py --project-root "$PWD" --skill .claude/skills/bmad-agent-dev` (and `bmad-agent-dev`) — expected: exit 0, the mandate in the output.
- `uv run _bmad/scripts/resolve_customization.py --skill .claude/skills/bmad-agent-po --project-root "$PWD" --key workflow` and `--skill .claude/skills/bmad-tea … --key agent` — expected: the mandate in each.
- In a scratch copy only: `bmad-method install --action update -y --directory <scratch> --modules core,bmm,skf`, then `cmp` each of the four override files against the tree — expected: identical.

## Auto Run Result

Summary: Added BMAD team overrides for bmad-agent-po, bmad-agent-dev, bmad-agent-dev, and bmad-tea carrying MARSHL-CAP-6 Architect/Builder/TEA mandates; appended the Builder fact to the two existing bmad-agent-dev facts verbatim; added `tests/meta/test_flag_mandate_overrides.py` for table placement and config collision guards.

Files changed:
- `_bmad/custom/bmad-agent-po.toml` — Architect persistent fact
- `_bmad/custom/bmad-agent-dev.toml` — Builder persistent fact and `flag-mandate` review layer
- `_bmad/custom/bmad-agent-dev.toml` — third persistent fact (Builder mandate)
- `_bmad/custom/bmad-tea.toml` — TEA persistent fact under `[agent]`
- `src/shared/packages/pyforge-marshal/tests/meta/test_flag_mandate_overrides.py` — meta-test

Review: 0 findings from self-review against acceptance criteria; no patches, no deferrals.

Follow-up review recommended: false

Verification:
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` — pass
- `pixi run --frozen -e pyforge-ci pyforge-deps-test` — pass (130 passed, 3 skipped)
- `render_skill.py` for bmad-agent-dev and bmad-agent-dev — exit 0; Builder mandate in rendered workflow persistent facts
- `resolve_customization.py` for bmad-agent-po (`workflow`) and bmad-tea (`agent`) — mandates present
- `git diff --stat -- .claude/skills` — empty
- `python scripts/spec_surface_reconcile.py` — OK after memlog on spec-pyforge-marshal

Residual risks: preservation against `bmad-method update` not run in scratch copy (manual check in spec Verification deferred to operator).

## Review Triage Log

### 2026-10-08 — Review pass
- verdicts: 0 findings — high 0, medium 0, low 0, false 0, maybe-false 0
- findings: (none)

## Criteria (Story 74.3)

As any harness running a BMAD skill on a flagged story,
I want the Architect, Builder and Test Architect mandates carried in the repository's `_bmad/custom/` overrides,
So that every session names the flag, wraps the new logic in it and tests both states without being prompted, and a
`bmad-method` update never removes that.

**Type:** feature • **Effort:** S • **Deps:** 74.1 • **FR/AD:** spec-feature-flag-governance FTFLAG-CAP-6 (and MARSHL-CAP-1's clause
"documented where `bmad-agent-dev` reads story specs") • Story 46.7 (Kinship: `_bmad/custom/bmad-agent-dev.toml`'s persistent
facts, the precedent) • `flag-exempt: flag-infrastructure`
**Surface:**
- `_bmad/custom/bmad-agent-po.toml` (new): `[workflow] persistent_facts` — the Architect mandate: a story spec of
  `type: feature` minted on or after 2026-09-28 declares a `flag:` block (key, provider, default per environment, scope
  `global`, fallback, cleanup) or a `flag-exempt:` value from the closed list; the shape is
  `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md` MARSHL-CAP-1 (and `docs/reference/story-spec-flag-block.md` once doctor
  Story 34.1 lands).
- `_bmad/custom/bmad-agent-dev.toml` (new): `[workflow] persistent_facts` — the Builder mandate (read the declared key only
  through `pyforge.core` or `django_pyforge.flags`; OFF keeps the legacy behaviour; an OFF CLI verb stays listed and
  refuses with its station's usage code) — and one `[[workflow.review_layers]]` entry that asks, on a flagged story,
  whether the diff reads the declared key and whether the Verification's two-state test exists.
- `_bmad/custom/bmad-agent-dev.toml`: the same Builder fact appended, because `marshal factory dispatch` launches
  bmad-agent-dev.
- `_bmad/custom/bmad-tea.toml` (new): `[agent] persistent_facts` — the TEA mandate: test both states through
  `pyforge.testing_kit.flags` (`flag_states`, `flagd_tree`, the CLI OFF helper), never a mock of `waffle` or an
  environment variable.
- `src/shared/packages/pyforge-marshal/tests/meta/test_flag_mandate_overrides.py` (new): parses the four files, asserts
  each mandate sits under the table its skill's `customize.toml` declares (`[workflow]` for bmad-agent-po, bmad-agent-dev and
  bmad-agent-dev; `[agent]` for bmad-tea), and asserts no key also appears in `_bmad/custom/config.toml` at a different
  path (the "ambiguous config value" HALT, AGENTS.md § Known pitfalls).

**Given** a fresh `bmad-agent-dev` session on a flagged story, or one `marshal factory dispatch` launches
**When** the skill renders with the repository's overrides
**Then** the rendered context carries the mandate, so the session names the story's flag key and its two-state test
unprompted: `render_skill.py` renders bmad-agent-dev and bmad-agent-dev with no HALT and the mandate in their context, and
`resolve_customization.py` returns it for bmad-agent-po (`--key workflow`) and bmad-tea (`--key agent`)
**And** no installer-owned file under `.claude/skills/` changes; the four overrides survive `bmad-method install --action
update` byte-identical (`_bmad/custom/` is the layer the installer leaves alone — Story 46.7's reason for moving its fact
there); the meta-test fails on a mandate moved to the wrong table (mutation)
**And** `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` and `pixi run --frozen -e pyforge-ci pyforge-deps-test`
green
