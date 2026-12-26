---
id: 1
type: story
title: "the skill's body is short, and no rule is lost"
parent: epic-the-conda-forge-expert-skill-loads-a-short-body
covers: [MASON-CAP-38, MASON-REQ-65]
after: []
refined: true
hitl: false
risk: high
flag-exempt: no-new-user-surface   # text moves between files of one skill, with one meta-test; a script changes only the paths it reads and the places it cites
surface: [".agents/skills/conda-forge-expert/**", ".agents/mcp/conda_forge_server.py", ".agents/skills/mason-feedstock-failure-remediation/SKILL.md", ".agents/skills/mason-feedstock-platform-expansion/SKILL.md", "docs/explanation/enterprise-deployment.md", "docs/explanation/mcp-server-architecture.md", "docs/foundry/tier3-readers.toml", "docs/foundry/upstream-todos.yaml", "docs/foundry/upstream-drafts/crm-parse-crash-on-valid-indentation.md", "docs/foundry/upstream-drafts/crm-sentinel-type-key-leak.md", "docs/reference/agent-instruction-notes.md", "pixi.toml", "pixi.lock", "environment.yaml", "docs/how-to/pixi-tasks.md", "scripts/failure_catalog_check.py", "scripts/bmad_drift_check.py", "tests/scripts/test_failure_catalog_check.py", "tests/scripts/test_bmad_drift_check_specs_retired.py", "src/shared/packages/pyforge-mason/tests/meta/test_no_recipe_knowledge.py", "src/shared/packages/pyforge-mason/src/pyforge/mason/cfe.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/factory.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_factory.py", "recipes/ast-grep/recipe.yaml", "recipes/bce-python-sdk/recipe.yaml", "recipes/bmad-dashboard/recipe.yaml", "recipes/burner-redis/recipe.yaml", "recipes/codegraph/recipe.yaml", "recipes/composio-langchain/recipe.yaml", "recipes/fastmcp-v4/recipe.yaml", "recipes/headroom-ai/recipe.yaml", "recipes/html-to-markdown/recipe.yaml", "recipes/hyperframes/recipe.yaml", "recipes/ibm-watsonx-ai/recipe.yaml", "recipes/ibm-watsonx-orchestrate-clients/recipe.yaml", "recipes/ibm-watsonx-orchestrate-core/recipe.yaml", "recipes/jigsawstack/recipe.yaml", "recipes/langchain-cohere/recipe.yaml", "recipes/langchain-nvidia-ai-endpoints/recipe.yaml", "recipes/lyric-py/recipe.yaml", "recipes/nebari-infrastructure-core/recipe.yaml", "recipes/openreview-py/recipe.yaml", "recipes/pngquant/recipe.yaml", "recipes/ragstack-ai-knowledge-store/recipe.yaml", "recipes/xorq-datafusion/recipe.yaml", "recipes/zep-python/recipe.yaml", "recipes/cookiecutter-django/conda-forge.yml", "src/shared/packages/pyforge-marshal/tests/meta/test_policy_globs_follow_the_store.py", "_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
---

# the skill's body is short, and no rule is lost

## Description

`SKILL.md` of conda-forge-expert keeps when to use the skill, the rules that hold for every recipe and where each other part is. Every other part moves to a file the body names, with its heading and its wording kept.

## Requirements

- **MASON-CAP-38 — size:** `SKILL.md` of conda-forge-expert shall hold at most 500 lines.
- **MASON-CAP-38 — what the body says:** The body shall say when to use the skill, the rules for every recipe and the file that holds each other part.
- **MASON-CAP-38 — where a part goes:** Each part that leaves the body shall sit in one file under `reference/`, `guides/` or `quickref/`, with its heading and its wording kept.
- **MASON-CAP-38 — one level:** The body shall name each such file itself.
- **MASON-CAP-38 — no heading lost:** IF a heading of the old body is in no file of the skill, THEN the meta-test shall fail and name it.
- **MASON-CAP-38 — size test:** IF `SKILL.md` passes 500 lines, THEN the meta-test shall fail.
- **MASON-CAP-38 — citations:** Each live file of the repository that cited a line or a section of the old body shall cite the new place.
- **MASON-CAP-38 — commit:** The change shall be a `retro(cfe):` commit with its CHANGELOG entry.
- **MASON-CAP-38 — lanes:** `test-ci-meta` shall pass.
- **MASON-CAP-38 — readers follow:** Each script and test that reads a part from `SKILL.md` shall read it from the file that now holds it.

## Invariants & Boundaries

- Must not change: the wording of a rule or a gotcha, a template, an example, or what a script does. A script changes only the paths it reads a part from and the places its messages cite. No text is removed.
- Snapshot bodies and dated history keep their citations.
- The old body is `SKILL.md` as it stood on 2026-12-25, at commit `0adce81e` of `main`; the meta-test reads its headings from a list written from that commit.
- The critical constraints a recipe session needs before its first action stay in the body.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| size | the body as landed | at most 500 lines; the meta-test passes | pytest in the skill's `tests/meta` |
| a heading is lost | a copy of the skill with one moved part deleted | fail; the message names the heading | the meta-test's negative case |
| citations | a search of the repository for citations of the old body's lines | each names the new place | the Story's proof, with the search's command and output |
| lane | the tree as landed | `test-ci-meta` passes | the lane, read from its exit code |
| the gotcha catalog | the tree as landed | `test_failure_catalog_freshness.py` passes with the gotchas read from their new file | the skill's `tests/meta` |

Verify: a meta-test of the skill fails when `SKILL.md` passes 500 lines and when a heading of the body of 2026-12-25 is in no file of the skill; `test-ci-meta` passes; each file that cited a line of the old body cites the new place

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/tickets/epic-the-conda-forge-expert-skill-loads-a-short-body/epic-the-conda-forge-expert-skill-loads-a-short-body.md
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/capabilities-pyforge-mason/capabilities-pyforge-mason.md, MASON-CAP-38
- dream — docs/dreams/pyforge-mason.md, 2026-12-25

## Notes

- A check beyond the criteria, because the risk is high: a session that did not make the change picks ten rules of the old body at random and finds each in the new files with the same wording.
- The entry carries a plan checkpoint: the plan of the split is shown before any file moves.
- Unknown: has scribe Story 51.1 landed? It edits the same skill's `SKILL.md`, `INDEX.md` and CHANGELOG. The lead removes this line, and the entry's `unknown`, once it has.
