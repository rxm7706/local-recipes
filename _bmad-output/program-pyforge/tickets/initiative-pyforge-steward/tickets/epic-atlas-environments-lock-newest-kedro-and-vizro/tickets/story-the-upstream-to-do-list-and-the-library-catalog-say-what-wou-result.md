---
title: "180.2: the upstream to-do list and the library catalog say what would not move"
ticket: 2
status: done
interactive: true
review: none
---

# 180.2 result

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| STEWRD-CAP-167 — dagster's item | `docs/foundry/upstream-todos.yaml:369` `dagster-dg-typer-cap` | `pixi run --frozen -e pyforge-guild upstream-todos-check`; the PyPI metadata of `dagster-dg-core` and `dagster-dg-cli` 1.13.28, 1.13.29 and 1.13.35 | exit 0. The projects' own metadata asks `typer<0.26` from 1.13.29 (`dagster-dg-core`: `typer<0.26,>=0.15.1`, where 1.13.28 asks `typer<1.0,>=0.15.1`), so the recipe copied the cap and the item's `fix_kind` is `source` (operator, 2026-12-24, "Copied cap = source") |
| STEWRD-CAP-167 — kedro-mcp's item | `docs/foundry/upstream-todos.yaml:393` `kedro-mcp-fastmcp-4-import`; `pixi.toml:2465` the comment beside `kedro-mcp` | a scratch conda-forge environment on Python 3.14 with `kedro-mcp >=0.1.2` and `fastmcp >=4.2.10`: `python -c "import kedro_mcp.server"` | exit 1: `ModuleNotFoundError: No module named 'fastmcp.prompts.prompt'`, from `kedro_mcp/server.py` line 3, with `kedro-mcp 0.1.2`, `fastmcp 4.2.11` and `mcp 2.4.1` installed. 0.1.2 is the newest release on PyPI and asks `fastmcp>=0.3` |
| the two target repositories exist | the items' `target.repo` | `gh repo view dagster-io/dagster` and `gh repo view kedro-org/kedro-mcp` | both exist, neither archived (2026-12-24) |
| the catalog | `docs/reference/library-llms-full.md:433` dagster, `:448` kedro-telemetry, `:452` kedro-mcp, `:453` kedro-skills, `:376` duckdb | `pixi run --frozen -e pyforge-guild llms-full-check` | first run exit 1: "duckdb: catalog says (>=1.5.5) but pixi.toml pins >=1.5.6, >=2.0.1", the member's floor having been the lowest until this change; with the catalog's floor at 1.5.6, exit 0: "catalog covers every active dependency; no ghost entries or floor drift" |
| the seven skills | `docs/reference/library-llms-full.md:453` | `pixi run --frozen -e pyforge-atlas kedro-skills-audit` | exit 0; it lists seven ids, each starting `kedro-`, and reports `catalog-config` as renamed to `kedro-catalog-config` |
| the generated pages | `docs/how-to/pixi-tasks.md`, the environment matrix of `docs/dreams/pyforge-unifying-strategy.md`, `docs/reference/roadmap.md` | `pyforge steward estate reconcile` for the first two; `pixi run --frozen -e pyforge-guild docs-roadmap`; then `docs-currency-check` | regenerated. The matrix on main was stale against main's own lock in five rows (`default`, `local-recipes`, `pyforge-foundry-full`, `pyforge-foundry-full-stack` and `pyforge-guild`, each one record too many; `default` read 308 where the lock gives 307). `docs-currency-check` exit 2 on the roadmap and on two pages that list `mcp/tools.py` and `admission.py`; after the regeneration and the two re-readings, exit 0 |

## Notes

- The four knowledge bases under `.claude/docs/` are not on `main` at this commit, so the Story's last check, which holds once `main` has them, does not bind here. Agreed on 2026-12-24 with the session that owns those pages (the pyforge-pipeline-workbench planning change, pull request 21) and with the BMAD waves session: whichever of the two changes merges second corrects the pages' lines on atlas's versions (`kedro` 1.9.0, `vizro` 1.0.1, `kedro-telemetry` 0.9.0, `flask-caching` 2.4.1 and `dagster` 1.13.28 in the four environments). If this change merges second, it does so before it merges.

## Review

2026-12-24, one independent reviewer on `origin/main...d3aad4a5`, a session that had not built the Story and wrote nothing in the tree.

- Should-fix: the to-do item said the next lock takes the newer `dagster`. It says the floor is raised and the lock written again.
- Note: the `kedro-mcp` failure was measured beside `fastmcp` 4.2.11, and the lock holds 4.2.10. The item says so, and that the locked pair was not run.
- Note: the matrix was stale in five rows, not four. The row above says five.
- The reviewer's call on the two holds: `dagster` at 1.13.28 is sound; keeping `kedro-mcp` declared is the lead's to keep and the operator's to remove, the feature being the operator's lab.
