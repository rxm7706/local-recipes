# pixi environments and the lock

Read when: editing pixi.toml, pixi.lock or a package's dependencies, or moving pixi, Python or nodejs.

## Entries

- [a-cached-local-pixi-false-greens-a-lock-whose-path-dependenc](../feedback/a-cached-local-pixi-false-greens-a-lock-whose-path-dependenc.md) — After editing a path package's dependencies, prove the lock with pixi install --locked in a clean git clone --shared
- [write-pixi-lock-only-with-the-pixi-version-the-workspace-pin](../feedback/write-pixi-lock-only-with-the-pixi-version-the-workspace-pin.md) — Write pixi.lock only with the pixi version the workspace pins, and prove it in a clean clone
- [diff-the-lock-per-environment-after-every-solve](../feedback/diff-the-lock-per-environment-after-every-solve.md) — Diff pixi.lock per environment and platform after every solve; hold unrelated movers at their locked versions
- [declare-each-runtime-once-in-every-env-that-locks-it](../feedback/declare-each-runtime-once-in-every-env-that-locks-it.md) — Declare Python or nodejs once and give its feature to every environment that locks it, found from the lock
- [move-pixi-with-bump-pixi-version-under-pixi-exec](../feedback/move-pixi-with-bump-pixi-version-under-pixi-exec.md) — Move pixi with scripts/bump_pixi_version.py under pixi exec, then run tasks and pushes under the new pixi
- [split-a-feature-instead-of-dropping-a-shared-package](../feedback/split-a-feature-instead-of-dropping-a-shared-package.md) — When dropping a package from a shared feature, give the environments that keep it a feature of their own
- [a-dependency-removal-lock-only-removes-records](../feedback/a-dependency-removal-lock-only-removes-records.md) — After removing dependencies, lock with the pinned pixi and check the lock diff adds no line
- [pin-the-host-python-exactly-in-path-packages](../feedback/pin-the-host-python-exactly-in-path-packages.md) — Pin python exactly in each path package's [package.host-dependencies]; pixi lock keeps stale pixi-build host records
- [pixi-build-caches-live-in-pixi-bld](../feedback/pixi-build-caches-live-in-pixi-bld.md) — The pixi-build cache is .pixi/bld plus .pixi/artifacts-v0 and .pixi/meta-v0; old conda-bld work dirs can go
- [start-a-fresh-worktrees-first-pixi-run-early](../feedback/start-a-fresh-worktrees-first-pixi-run-early.md) — Start a fresh worktree's first pixi run -e pyforge-guild early; it builds every path package for over ten minutes
- [create-tmpdir-before-pixi-run-in-a-fresh-worktree](../feedback/create-tmpdir-before-pixi-run-in-a-fresh-worktree.md) — Create the folder TMPDIR names before pixi run; a missing TMPDIR fails environment activation
- [a-pixi-env-runs-the-code-of-the-checkout-that-built-it](../feedback/a-pixi-env-runs-the-code-of-the-checkout-that-built-it.md) — Run a worktree's pyforge checks from the worktree's own pixi env; another checkout's env imports that checkout's code
- [measure-pins-in-the-lock-not-pr-text](../feedback/measure-pins-in-the-lock-not-pr-text.md) — Measure a version boundary in pixi.lock before writing it into a Spec or ruling; never copy it from a PR's prose
- [pin-one-package-to-a-channel-not-flexible-priority](../feedback/pin-one-package-to-a-channel-not-flexible-priority.md) — Take one package from a second channel with a channel = pin; flexible channel-priority re-solves the whole feature
- [pixi-env-repair-needs-env-dir-delete](../feedback/pixi-env-repair-needs-env-dir-delete.md) — Repair a corrupted pixi env by deleting its whole env directory; pixi install --frozen over it repairs nothing
- [worktree-src-first-on-pythonpath-with-primary-env-python](../feedback/worktree-src-first-on-pythonpath-with-primary-env-python.md) — When a worktree runs the primary checkout's env python, put the worktree's package src first on PYTHONPATH
- [since-steward-epic-159-2026-12-03-the-recipe-factory-s-tasks](../feedback/since-steward-epic-159-2026-12-03-the-recipe-factory-s-tasks.md) — Run recipe work in -e cfe and Guild tasks in -e pyforge-guild; local-recipes is the operator's lab and runs no task
- [pixi-exports-a-top-level-activation-env-only-to-environments](../feedback/pixi-exports-a-top-level-activation-env-only-to-environments.md) — Put a variable a task needs in that task feature's activation.env; no-default-feature envs skip the top level
- [a-conda-forge-recipe-carries-a-package-s-base-run-requiremen](../feedback/a-conda-forge-recipe-carries-a-package-s-base-run-requiremen.md) — A conda-forge build drops its PyPI extras' pins; read Requires-Dist of any extra the estate relies on
- [pyforge-marshal-asked-tomlkit-0-13-0-13-3-to-match-dagster-d](../feedback/pyforge-marshal-asked-tomlkit-0-13-0-13-3-to-match-dagster-d.md) — Before keeping a cap our package mirrors from an upstream, read the lock: the mirror can outlive the upstream's own cap
