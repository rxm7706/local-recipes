# pyforge-marshal

General documentation (architecture, operations, how-tos): docs/MAP.md at the repository root.

Deterministic BMAD-loop supervisor CLI (`marshal`) wrapping
[`bmad-loop`](https://github.com/bmad-code-org/bmad-loop) with gates-as-objects,
run supervision, landing, fleet status, and adapter portability — built on a
closed verdict lattice and a coded finding registry.

The same package ships **Genesis** — the seed installer (`marshal seed …`) that
delivers this repository's operating model (Dream-first tiers, BMAD layout,
detectors, agent entry files) into another git repo. **Genesis installs the
machinery; Marshal operates it.**

## Documentation

| Doc | Audience |
|---|---|
| [Adoption guide](../../../../docs/how-to/adopt-the-operating-model-with-marshal-seed.md) | First-time adopters — brownfield dry-run → apply → CI |
| [Finding → remedy reference](../../../../docs/reference/marshal-seed-findings.md) | Operators fixing `marshal seed check` output |
| [Managed region contract](../../../../docs/reference/marshal-seed-managed-regions.md) | Authors editing hybrid files with marker spans |
| [Air-gapped deployment](../../../../docs/how-to/use-marshal-in-an-air-gapped-site.md) | Offline conda mirrors — in-package templates, no runtime fetch |

Planning artifacts:
[`_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/`](../../../../_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/)

## Public contract

Marshal's whole public surface is written down once, in the Spec's companion
[`contract.md`](../../../../_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/pyforge-marshal/contract.md)
(MARSHL-CAP-304): every CLI verb path and flag, both MCP surfaces (the `marshal-mcp`
stdio server and the station face at `POST /stations/marshal/mcp`), the feature-flag keys and
environment variables marshal reads, its `MRS-*` finding codes and seed finding types, and its two
exit-code domains. `tests/meta/test_public_contract.py` derives each of those from the code and fails
when `contract.md` lacks an item or keeps one the code does not have, so a change to the surface
changes `contract.md` in the same change. The persona grammar is `pyforge marshal …`; the `marshal`
console script takes the same verb paths.

The verbs, by group (the flags of each are in `contract.md`):

| Group | Verbs |
|---|---|
| Fleet and loop homes | `status`, `watch`, `homes`, `init`, `preflight`, `refresh`, `teardown`, `retire` |
| The factory | `factory dispatch`, `dispatch-attach`, `dispatch-resume`, `checkpoint`, `factory drain`, `factory challenge`; parked, each refuses with `MRS-LOOP-019`: `factory loop`, `attach`, `resume` |
| Gates and landing | `gate evaluate`, `land`, `deploy …`, `preserve …` |
| Policy, context and adapters | `config`, `context …`, `adapters …`, `benchmark …`, `check`, `upstream`, `login` |
| Genesis | `seed …` (below) |

## Genesis — seed verbs

| Verb | Purpose | Typical use |
|---|---|---|
| **`init`** | Greenfield install into an empty directory | `marshal seed init ./my-repo --slug my-project --agents claude,cursor` |
| **`adopt`** | Brownfield layer onto an existing repo (dry-run by default) | `marshal seed adopt --repo-root . --agents claude,cursor` then `--apply --yes` |
| **`check`** | Read-only conformance report (CI gate) | `marshal seed check --repo-root . --strict` |
| **`update`** | Upgrade to a newer bundled `model_version` | `marshal seed update --repo-root .` (dry run), then `--run --yes` |
| **`accept`** | Record an intended edit to a tool-owned file or region as the new baseline (dry run by default; journaled) | `marshal seed accept bmad-loop-worktree --apply --reason "…"` |

Helper verbs: `marshal seed explain <artifact-id>` and `marshal seed version`
(read-only), and `marshal seed kit` (per-loop-home token-economy kit). `accept` is
the sanctioned writer for a hash re-record: `update --force` *discards* a local
edit, it never accepts one.

### Worked examples

**Greenfield** — provision a new repo tree:

```bash
marshal seed init /path/to/empty-dir --slug pyforge-scribe --agents claude,cursor
marshal seed check --repo-root /path/to/empty-dir
```

**Brownfield** — review then apply:

```bash
cd /path/to/existing-repo
marshal seed adopt --repo-root . --agents claude,cursor          # dry-run plan
marshal seed adopt --repo-root . --agents claude,cursor --apply --yes
marshal seed check --repo-root . --strict
```

**Upgrade** when a newer Genesis release ships:

```bash
marshal seed update --repo-root .                # dry-run plan
marshal seed update --repo-root . --run --yes
```

## Five artifact classes

Every manifest entry is classified (see [adoption guide](../../../../docs/how-to/adopt-the-operating-model-with-marshal-seed.md)):

| Class | Reader takeaway |
|---|---|
| **referenced** | Verified upstream dependency — not copied into the repo |
| **copied-managed** | Tool-owned whole file — do not hand-edit; to keep an intended edit, `marshal seed accept` it |
| **copied-seeded** | Installed once as a starter — repo-owned forever after |
| **generated-derived** | Recomputed from contract/state — safe to regenerate |
| **hybrid-managed-region** | Repo-owned file, tool-owned marker span — see [managed region contract](../../../../docs/reference/marshal-seed-managed-regions.md) |

## Two version numbers

| Version | Meaning |
|---|---|
| **`model_version`** | Operating model semver in the bundled manifest and `.marshal/seed-state.yml` |
| **`seed_model_version`** | Genesis package release that last wrote state |

`marshal seed version --repo-root .` prints both. `model-behind` means run `marshal seed update`.

## State file

Genesis records install truth in **`.marshal/seed-state.yml`** — managed hashes,
opt-outs, skips, `present-legacy` paths, and applied migrations. Never hand-edit; restore
from git or rebuild with `marshal seed adopt` if corrupt (`state-invalid` finding).

## Develop

Run from the repository root (the parent pixi workspace):

```bash
pixi run -e pyforge-marshal pyforge-marshal-test         # the package half of the test suite
pixi run -e pyforge-marshal pyforge-marshal-live-test    # the live-tree half
pixi run -e pyforge-marshal marshal --version             # console-script smoke test
pixi run -e pyforge-marshal lint-imports --config src/shared/packages/pyforge-marshal/pyproject.toml --no-cache  # AD-3/AD-4 contracts

pixi run -e pyforge-marshal pyforge-marshal-build-conda   # .conda package via pixi-build-python
pixi run -e pyforge-marshal pyforge-marshal-build-dist    # wheel + sdist via `python -m build`
pixi run -e pyforge-marshal pyforge-marshal-build         # both of the above
pixi run -e pyforge-marshal pyforge-marshal-smoke         # marshal --help/--version against the INSTALLED artifact
```

The `pyforge-marshal` environment is lean by design (`no-default-feature`): built
package, conda run-dependencies, build toolchain, pytest, and import-linter.

## Platforms

Build and smoke targets: `linux-64` and `osx-arm64`. Windows support is
WSL-first — run Marshal inside WSL rather than as a native `win-64` build.
