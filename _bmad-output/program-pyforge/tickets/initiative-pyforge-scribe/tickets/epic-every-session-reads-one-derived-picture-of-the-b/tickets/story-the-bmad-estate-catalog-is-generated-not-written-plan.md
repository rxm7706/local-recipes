---
title: '24.1: The BMAD estate catalog is generated, not written'
type: feature
ticket: 1
created: '2026-09-29'
status: done
flag-exempt: docs-only
review_loop_iteration: 0
followup_review_recommended: false
context:
  - docs/dreams/pyforge-scribe.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/technical-bmad-suite-lifecycle-agent-knowledge-surface-2026-09-12/technical-bmad-suite-lifecycle-agent-knowledge-surface-2026-09-12.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/specs/spec-bmad-suite-lifecycle/adoption-register.md
  - recipes/bmad-suite/suite-members.yaml
  - docs/reference/library-llms-full.md
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** The estate writes down almost everything about the BMAD Method it runs on (installed core in `_bmad/_config/manifest.yaml`, 127 skill dirs each with a `description:`, `bmad-help.csv`, the 13-member `suite-members.yaml` and steward's adoption register, the harness range, the release cadence), but a session gets one pointer line. No agent-facing file states the installed core version or the suite verbs; upstream stopped publishing `llms-full.txt` at 6.12.0; the same version numbers are hand-carried in four places and disagree.

**Approach:** A scribe CLI verb, `scribe catalog bmad-estate --write`, renders `docs/reference/bmad-estate-llms-full.md` from those in-tree sources — the shape `library-llms-full.md` already proved — with every fact followed by its source path. The first render is committed with the story.

## Boundaries & Constraints

**Always:**
- Read the adoption register and `suite-members.yaml` as data; render a verdict, wielder, provisioning path or hazard only as read (AD-2: the register is the one durable home).
- Render a disagreement between the register, a Spec header and `pixi.toml` as a disagreement naming its sources; relay it to steward as a deferred-work row; never resolve it in the generator.
- Read constants as text (regex over `HARNESS_VERSION_RANGE_TEXT` in `harness_bmadloop.py`, YAML over `suite-members.yaml`, frontmatter over `SKILL.md`); no `pyforge.<station>` import.
- Offline-safe: no registry or network call; steward's `pipeline-truth --json` is an optional `--pipeline-truth <file>` input.
- Fixture-driven unit tests under `src/shared/packages/pyforge-scribe/tests/unit/`.
- Co-governor reconcile before landing: a memlog entry on every Spec `spec-surface-check` names, `git add`, then a scoped `--write-baseline --spec` per named Spec; re-run the check and read its exit code.

**Never:**
- Do not hand-edit `docs/reference/bmad-estate-llms-full.md`, `sprint-status-ledger.yaml` or any `SPEC.md`.
- Do not touch `docs/reference/library-llms-full.md` or `scripts/llms_full_check.py`.
- Do not write into `AGENTS.md` (Story 24.3's surface).

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| first render | live tree | catalog written with header (date, regeneration command, detector name) + sections: core/modules/`installShims`; skills by family with counts; 13-member roster; `bmad-*` pins; harness range; cadence steps | n/a |
| register vs pixi disagreement | TEA 1.24.0 in the register, `>=1.26.0` in `pixi.toml` | a "sources disagree" row naming both files | never resolved |
| a member has no local recipe | `suite-members.yaml` row without `recipes/<name>/` | rendered with "no local recipe" marker | not an error |
| a source is missing | `manifest.yaml` absent | exit 2, no partial file written | fail loud |
| `--pipeline-truth` given | steward JSON | six-stage columns added per member | absent file → exit 2 |

</intent-contract>

## Binding

Parent Spec capability: `spec-pyforge-scribe SCRIBE-CAP-32`.
Dream: `docs/dreams/pyforge-scribe.md` § *2026-09-29 — Every session knows the BMAD estate it stands on*.
Ledger key: `24-1-the-bmad-estate-catalog-is-generated-not-written`.
Ledger status at mint: `backlog`; `done` 2026-09-29 after the review below.

## Epic excerpt

**Type:** feature • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-scribe SCRIBE-CAP-32 • Dream 2026-09-29
**Surface:** `src/shared/packages/pyforge-scribe/src/pyforge/scribe/catalog.py` (new), `cli.py` (`scribe catalog bmad-estate [--write|--check|--pipeline-truth <json>]`), `tests/unit/test_catalog_bmad_estate.py` (new), `docs/reference/bmad-estate-llms-full.md` (first committed render).
See `epics.md` § Story 24.1 for the full Given / When / Then / And.

## Review 2026-09-29 (adversarial, independent session) — passed after fixes

Findings addressed before `done`: block-scalar `description:` values were read as their first line only and digested truncated (now every continuation line is joined and the full text digested; truncation happens only in the render); the register "Member (version)" cell lost its commit pin (now quoted verbatim, e.g. `0.2.0.dev0 @3172162f`); the four rendered disagreements had no deferred-work row (relayed as `DW-steward-suite-versions-disagree-2026-09-29`); `''` in single-quoted frontmatter was not unescaped; the pin walk accepted a string-valued task as a pin (now dependency tables only); `csv.DictReader` over `splitlines()` (now `io.StringIO`); a skill listed under two `bmad-help.csv` modules is Core when any row says so. Accepted as-is: `check()` compares header digests, so a hand-edit of a rendered fact is not caught (OQ-CAP-32-1's consequence); `--output` may target any path (operator flag).

## Criteria from v6 epics.md (Story 24.1)

As an agent opening this repo,
I want one file that tells me which BMAD core, modules, skills and suite members are installed here and who wields each,
So that I never act on a retired skill name, a stale version, or a table hand-carried in four places.

**Type:** feature • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-scribe SCRIBE-CAP-32 • Dream 2026-09-29
**Surface:** `src/shared/packages/pyforge-scribe/src/pyforge/scribe/catalog.py` (new: the readers and the renderer), `cli.py` (`scribe catalog bmad-estate [--write|--check|--pipeline-truth <json>]`), `tests/unit/test_catalog_bmad_estate.py` (new, fixture-driven, offline), `docs/reference/bmad-estate-llms-full.md` (first committed render).
**Given** `_bmad/_config/manifest.yaml` and `skf-manifest.yaml` carry the installed core/modules, 127 `.claude/skills/*/SKILL.md` files carry a `description:`, `_bmad/_config/bmad-help.csv` carries phase/sequence/required, `recipes/bmad-suite/suite-members.yaml` and `spec-bmad-suite-lifecycle/adoption-register.md` § 1–2 carry the 13 members with verdict/wielder/provisioning path/hazards, `pixi.toml` carries the `bmad-*` pins, `harness_bmadloop.py` carries `HARNESS_VERSION_RANGE_TEXT`, and `release-cadence.md` carries the nine step headings — and no agent-facing file states the installed core version or the suite verbs
**When** `pixi run -e pyforge-guild scribe catalog bmad-estate --write` runs
**Then** `docs/reference/bmad-estate-llms-full.md` is rendered with a header (generation date, the regeneration command, the detector name), then: installed core/modules/`installShims`; the skill catalog by family (`bmad-*` core and BMM, `bmad-agent-*`, `bmad-os-*`, `bmad-cis-*`, `bmad-testarch-*`, `skf-*`, `bmad-loop-*`, labs consent, `pyforge-*`) with counts and one-line descriptions; the 13-member roster with install class, verdict, wielding station, provisioning path and hazards as read from the register; the `bmad-*` pins; the harness range; the cadence steps — every fact followed by its source path; a disagreement between the register, a Spec header and `pixi.toml` is rendered as such, never resolved
**And** the generator makes no network call and imports no `pyforge.<station>` internals (steward's `pipeline-truth --json` is an optional `--pipeline-truth` input); `test_catalog_bmad_estate.py` renders from fixtures and asserts the header, one row per family, one row per member and the disagreement rendering; `pixi run --frozen -e pyforge-scribe pyforge-scribe-test` green; the first render is committed in the same PR; co-governor reconcile: a memlog entry on every Spec `spec-surface-check` names, then a scoped stamp per Spec
**Status:** done
