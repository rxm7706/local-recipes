# The Extraction Manifest — V1 per-artifact classification

This manifest is what MARSHL-CAP-10 (genesis-installer's former MARSHL-CAP-1, "model-as-data") is judged against. The
kernel's Constraints declare the five classes, the classification rule, and the never-write set as the normative
contract; this file holds the **V1 inventory** — which artifact sits in which class, and why. It is the reference
`genesis explain <artifact>` renders from, and the thing a manifest diff is reviewed against.

Derived from a live inventory of the model surface in `local-recipes` (2026-07-25),
**re-audited 2026-07-31** — that audit added ten REFERENCED rows the V1 inventory had
missed entirely and flagged two rows as restated-rather-than-derived. See the Spec's
memlog for the findings; the gaps are recorded there rather than silently closed here,
because this file is a companion and the kernel re-renders from the log.

---

## The classification rule

> Classify each artifact by **who must be able to change it** and **how an installed repo
> takes a later model upgrade for it.**

| Class | Definition | On `genesis update` | On hand-edit |
|---|---|---|---|
| **REFERENCED** | Not materialized. The repo depends on it by version range; it lives upstream. | nothing in the repo changes | n/a |
| **COPIED · MANAGED** | Materialized, **tool-owned**. The repo should not hand-edit it. | regenerated wholesale | `check` reports; `update` refuses without `--force` |
| **COPIED · SEEDED** | Materialized once as a starting point, then **repo-owned forever**. | never touched | expected and fine |
| **GENERATED · DERIVED** | Computed from the neutral contract and/or repo state. | recomputed every run (idempotent) | overwritten on next run; `check` reports |
| **HYBRID · MANAGED REGION** | A repo-owned file containing a tool-owned, marker-delimited span. | only the span is replaced | `check` reports hash mismatch on the span only |

The Dream posed a three-way split (copied / referenced / generated). "Copied" divides into
**MANAGED** and **SEEDED**, and that distinction is load-bearing rather than pedantic: it
is exactly what decides whether a model upgrade may rewrite a file.

---

## REFERENCED

Genesis **verifies presence and floor** for these and never installs them.

| Artifact | Pin | Rationale |
|---|---|---|
| `bmad-loop` | `>=0.8.1` (conda-forge) | Marshal's orchestrator; Genesis declares the floor, Marshal operates it. **Floor is hand-written and has drifted** — 0.9.0 is what the model is exercised against. Deliberately not bumped: raising a floor without a load-bearing feature behind it invents a requirement. |
| `bmad-builder` (**BMB**) | `>=2.1.0` (conda-forge) | Custom agents & workflows. *Added 2026-07-31 — the Dream promised it and V1 classified it nowhere.* |
| `bmad-method-test-architecture-enterprise` (**TEA**) | `>=1.19.1` (conda-forge) | Risk-based test strategy. *Added 2026-07-31.* |
| `bmad-creative-intelligence-suite` (**CIS**) | `>=0.2.1` (conda-forge) | Brainstorming / design thinking. *Added 2026-07-31.* |
| `bmad-dashboard` | `>=1.2.2` (conda-forge) | BMad Method UI boards. *Added 2026-07-31.* |
| `bmad-manticore` · `bmad-labs-skills` · `bmad-utility-skills` · `bmad-method-wds-expansion` · `bmad-module-template` | installed, floors unset | **TRIAGE OPEN** — installed here but barely exercised. Keep, wrap, or remove is an operator call, tracked in `docs/dreams/one-front-door.md`; an unexercised dependency is surface area with no owner. Classified REFERENCED provisionally so MARSHL-CAP-1's coverage check can pass honestly rather than by omission. |
| `copier` | `>=9.17,<10` (conda-forge) | Genesis's own engine |
| `pixi` | `>=0.72.2` | `preview = ["pixi-build"]` requires it |
| `tmux` | `>=3.7b` | the loop spawns agent sessions in it; Linux/macOS only |

## COPIED · MANAGED

| Artifact | Why managed |
|---|---|
| `scripts/bmad-loop-worktree` | concurrent loop homes; same reasoning |
| The `.gitignore` model block | the tier rules made executable — delivered as a managed **region** inside a repo-owned `.gitignore` (see HYBRID) |
| The model's own rule text (tier tables, portability contract) | delivered *into* hybrid files, not as standalone files (see HYBRID) |

## COPIED · SEEDED

| Artifact | Why seeded |
|---|---|
| A starter Dream at `docs/dreams/<slug>.md` | it is the repo's content from the moment it is written |
| `_bmad-output/projects/<slug>/.bmad-config.toml` | per-project config the team tunes |
| `_bmad/custom/config.toml` (global custom layer) | exists precisely so teams customize it |
| `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/specs/README.md` | the durable-specs convention explainer; the repo extends it with its own provenance table |
| Deck-family scaffolding under `presentations/<slug>/` | Herald's surface; Genesis lays the directory, Herald owns the content |
| `scripts/detectors.py` (`detector-registry`) | **Story 97.1 (operator ruling 2026-10-12):** repo-owned from the day it is laid down — the registry and Doctor source lists evolve with every local detector; no hash guard may refuse the repo's own edits |
| `docs/dreams/README.md` (`dreams-readme`) | **Story 97.1 (operator ruling 2026-10-12):** repo-owned — the Tier-0 Dream table grows with every new Dream |
| `.github/workflows/detectors.yml` (`detectors-ci-workflow`) | **Story 97.1 (operator ruling 2026-10-12):** repo-owned CI wiring the adopting repo extends with its own lanes |

## GENERATED · DERIVED

| Artifact | Derived from |
|---|---|
| `CLAUDE.md` (Dream-first / tiers head matter) | the neutral contract + selected agents |
| `.cursor/rules/specs.mdc` | the neutral contract |
| `GEMINI.md` | same |
| `.github/copilot-instructions.md` | same |
| `_bmad-output/PROJECTS.md` § *Projects* table rows | the set of `_bmad-output/projects/*/.bmad-config.toml` files present |
| Directory skeletons (`docs/dreams/`, `docs/specs/` only when legacy, project subtrees) | the manifest + slug |
| `.bmad-loop/policy.toml` | the composed project policy (`generated-derived`; Marshal rewrites it, Genesis does not seed a hand-owned copy) |

The four agent-adapter files are the clearest case for DERIVED: all inspected variants
restate the same tier table with per-tool framing. Maintaining them as four independent
copies is how they drift; generating them from one contract is how they cannot.

## HYBRID · MANAGED REGION

| File | Region(s) | Rationale |
|---|---|---|
| `AGENTS.md` | `tiers`, `portability-contract`, `dream-first-workflow` | the neutral contract must upgrade; the rest of the file is the repo's own |
| `CLAUDE.md` | `tiers`, `bmad-multiproject` | in `local-recipes` this is ~230 lines of repo-specific guidance around a small model core; the core must upgrade, the rest must never be touched |
| `.gitignore` | `model-ignores` | the tier rules in executable form, inside a file every repo owns |
| `README.md` (optional) | `model-badge` | opt-in; off by default |

Marker grammar (per AD-53 in the kernel):

```
<open> genesis:begin region=<name> model-version=<semver> sha=<8-hex> <close>
<open> genesis:end region=<name> <close>
```

Registry v1 covers `html` (`<!-- … -->`) for `.md` and `hash` (`# …`) for `.gitignore`,
`.toml`, `.yml`/`.yaml`, and shell. `slashstar` is reserved and unused in V1.

---

## The never-write set

Restated from the kernel's Constraints for locality. Enforced by code and proven by test,
not by convention.

| Path | Why |
|---|---|
| `docs/dreams/*.md` (except the starter Dream that `init` lays and `docs/dreams/README.md`) | Tier 0 is the team's aspiration |
| `_bmad-output/program-*/**` | Tier 2, a program's ticket tree: the team's spec and planning work |
| `_bmad-output/initiative-*/**` | Tier 2, an initiative that stands alone |
| `_bmad-output/backlog/**` | Tier 2, the tickets no initiative holds yet |
| `**/implementation-artifacts/**` | Tier 3, gitignored, runtime scratch |
| `docs/specs/*.md` | Tier 1 — preserve and mark, never edit |
| `_bmad/method/**` | installer-owned; regenerated by BMAD |
| `_bmad/skf/**` | installer-owned Skill Forge tree |

## Watch metrics — signals that a classification was assigned wrong

These do not gate a release; they are read after adopters accumulate, and each has a
specific remedy in the manifest rather than in the engine.

| Signal | What it means |
|---|---|
| Manifest entries in **COPIED · SEEDED** that adopters later hand-edit back *toward* the model | the class was assigned wrong — those artifacts should be COPIED · MANAGED |
| A growing `skips[]` list across adopters | the model is being rejected in practice at that path |
| Migrations authored per model **minor** version | if every minor needs a migration, the model surface is too volatile to install (the unresolved K-03 threshold) |

## `unclassified-deferred`

`.claude/skills/**` (skill content), `pixi.toml` task blocks, and
`docs/reference/library-llms-full.md` are model-adjacent but too repo-specific to classify
confidently at V1. They are recorded as `unclassified-deferred` in the manifest, so the
coverage check treats deferral as an explicit, enumerated state rather than a gap.
