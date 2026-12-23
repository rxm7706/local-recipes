# Skills, BMAD and lint tooling

Read when: rebuilding a station skill, upgrading BMAD or meeting a BMAD v7 name, closing a conda-forge effort, or running ruff/mypy by hand.

## Entries

- [bmad-runs-cfe-retro](../feedback/bmad-runs-cfe-retro.md) — Close every conda-forge effort with a conda-forge-expert retro and a CHANGELOG entry, even with no findings
- [running-skf-update-skill-skill-forge-3-0-0-on-a-station-skil](../feedback/running-skf-update-skill-skill-forge-3-0-0-on-a-station-skil.md) — Rebuild a station skill with skf-update-skill from the module copy, with sidecar, forge data and PATH set first
- [upgrade-bmad-core-and-the-skf-custom-module-only-through-pix](../feedback/upgrade-bmad-core-and-the-skf-custom-module-only-through-pix.md) — Move BMAD only through pyforge steward upgrade bmad-core --target <ref>, never a raw bmad-method or skf update
- [lint-one-file-the-way-lint-types-does](../feedback/lint-one-file-the-way-lint-types-does.md) — Lint one file as lint-types does: package code from its package dir, _bmad/scripts with --config from the root
- [keep-line-counts-when-rewording-cited-source](../feedback/keep-line-counts-when-rewording-cited-source.md) — When a compiled skill cites source lines, reword comments and docstrings keeping their line counts
- [remove-a-packages-mypy-overrides-together](../feedback/remove-a-packages-mypy-overrides-together.md) — Remove all of a package's mypy overrides together to see its real debt; one removal shows only that module
- [a-green-build-does-not-license-a-recipe-fix](../feedback/a-green-build-does-not-license-a-recipe-fix.md) — A green recipe build does not make a fix permitted; read the conda-forge-expert rule and the recipe's comments first
- [build-a-worktree-recipe-with-an-envs-rattler-build](../feedback/build-a-worktree-recipe-with-an-envs-rattler-build.md) — In a worktree with no cfe env, install cfe for recipe-build, or build with an installed cfe env's rattler-build and both variant configs
- [commit-cfe-surface-changes-alone-under-a-retro-subject](../feedback/commit-cfe-surface-changes-alone-under-a-retro-subject.md) — Commit a conda-forge-expert change alone, under a retro: or retro(cfe): subject, with the CFE CHANGELOG in that commit
- [mason-cfe-surface-check-judges-every-commit](../feedback/mason-cfe-surface-check-judges-every-commit.md) — A commit touching both pyforge-mason and the CFE surface reds mason-cfe-surface-check, even if a later commit undoes it
- [point-cfe-scripts-at-a-worktree-with-cfe-recipes-root](../feedback/point-cfe-scripts-at-a-worktree-with-cfe-recipes-root.md) — A CFE script confines recipe paths to its own checkout's recipes/; run the worktree's copy or set CFE_RECIPES_ROOT
- [put-run-wide-bmad-skill-facts-in-bmad-custom-toml](../feedback/put-run-wide-bmad-skill-facts-in-bmad-custom-toml.md) — Put run-wide text for an installed bmad-* skill in _bmad/custom/<skill>.toml persistent_facts, never in its SKILL.md
- [render-the-steward-catalog-after-a-suite-member-bump](../feedback/render-the-steward-catalog-after-a-suite-member-bump.md) — After bumping any bmad-suite member recipe, run steward catalog render; the marketplace manifests embed member versions
- [renumber-a-cfe-retro-that-lands-second-on-one-version](../feedback/renumber-a-cfe-retro-that-lands-second-on-one-version.md) — When two conda-forge-expert retros take one version, the one landing second renumbers in its own retro(cfe) commit
- [conda-metadata-ceps-extra-watch](../reference/conda-metadata-ceps-extra-watch.md) — Put conda package metadata in its CEP home, not recipe extra:; on CEP 63 ratification move factory purls to about.purls
- [after-a-station-skill-is-updated-or-rebuilt-set-the-version](../feedback/after-a-station-skill-is-updated-or-rebuilt-set-the-version.md) — After a station skill update, set its brief's version to the active version and keep target_version out
- [deleting-or-adding-lines-in-a-module-that-a-compiled-station](../feedback/deleting-or-adding-lines-in-a-module-that-a-compiled-station.md) — When a change shifts lines a compiled station skill cites, re-anchor the skill in place at its version in that change
- [a-bmad-apply-lays-skill-forge-s-skills-skf-and-the-shared-an](../feedback/a-bmad-apply-lays-skill-forge-s-skills-skf-and-the-shared-an.md) — An apply lays Skill Forge's skills and shared/knowledge folders under .agents/skills from the pixi.lock package pins
- [a-retro-cfe-minor-bump-of-the-conda-forge-expert-skill-trips](../feedback/a-retro-cfe-minor-bump-of-the-conda-forge-expert-skill-trips.md) — Carry marshal's drift re-sync in the change that makes a retro(cfe) MINOR bump; it trips bmad-drift surface-changed
- [a-bmad-suite-member-s-conda-package-name-is-bmad-the-upstrea](../feedback/a-bmad-suite-member-s-conda-package-name-is-bmad-the-upstrea.md) — A bmad-suite member's conda name is bmad-<upstream repo name>; its pin joins the suite test's baseline set
- [a-bmad-v7-session-on-any-named-harness-opens-docs-reference](../feedback/a-bmad-v7-session-on-any-named-harness-opens-docs-reference.md) — Open the BMAD v7 agent card after the bmad skill; the snapshot stays the dated research record
- [bmad-v7-is-installed-here-before-work-that-names-a-bmad-skil-2](../reference/bmad-v7-is-installed-here-before-work-that-names-a-bmad-skil-2.md) — BMAD v7 is installed: open docs/reference/bmad-v7-agent-card.md; an upgrade goes through steward only
- [a-recipe-tests-script-list-that-runs-a-bat-entry-point-witho](../feedback/a-recipe-tests-script-list-that-runs-a-bat-entry-point-witho.md) — In a recipe script test, call each .bat entry point in the win branch; without call only the first command runs
- [conda-smithy-recipe-lint-conda-forge-at-the-pinned-conda-smi](../feedback/conda-smithy-recipe-lint-conda-forge-at-the-pinned-conda-smi.md) — conda-smithy 2026.12.2 rejects bot.inspection update-grayskull in a recipe conda-forge.yml; update passes
- [when-the-estate-stops-carrying-a-skill-that-its-upstream-mod](../feedback/when-the-estate-stops-carrying-a-skill-that-its-upstream-mod.md) — Removing an installed skill: sweep its readers; the module's own record keeps naming it
