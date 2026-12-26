# T3 publishing one product from a repository of many, and the channels — digest

Confidence: high = the researcher fetched the primary page or source file; medium = search summary or secondary page;
low = one third-party claim. Every address was accessed on 2026-12-25; a date is given only where the page showed
one. "Inference" marks the researcher's own reasoning from the facts.

**How this was made.** One researcher, a fresh session with a neutral brief that named no repository, read the web
on 2026-12-25 (about 33 page fetches, 20 searches) and wrote this digest. The fetch tool returns extracts made by a
small model, so a line is re-read at its source before it is quoted. The author of the PRD read the digest, not the
pages behind it. The last section holds what the author added from this repository's own tree.

## A. Publishing from a multi-product repository

### 1. PyPI Trusted Publishing (OIDC)

- One publisher can be registered against several PyPI projects. A project can also have several publishers. [high] https://docs.pypi.org/trusted-publishers/adding-a-publisher/
- A GitHub entry binds: owner, repository, workflow file name, and optionally an environment. The environment is "optional, but strongly recommended". [high] same page
- A "pending" publisher creates the project on first publish. It does not reserve the name. If someone else registers the name first, it is invalidated. [high] https://docs.pypi.org/trusted-publishers/creating-a-project-through-oidc/
- **Monorepo trap.** A pending publisher must be unique on `(owner, repo, workflow, environment?)`. So one workflow and environment cannot pre-register several new projects at once. The issue was opened 2024-10-18 and is still open. A user asked about a design on 2026-11-05. [high] https://github.com/pypi/warehouse/issues/16920
- Third-party repositories work around this with one GitHub environment per package. PyPI does not document this on the pages I read. [medium] same issue; search of GitHub pull requests
- A reusable workflow cannot be the Trusted Publisher workflow (tracked in warehouse#11096). [high] https://docs.pypi.org/trusted-publishers/troubleshooting/
- Publisher registration is limited to 100 per user or IP per 24 hours. [high] same page
- The triggers `pull_request_target` and `issue_comment` are forbidden. [high] same page
- `pypa/gh-action-pypi-publish` generates and uploads attestations by default. [high] https://docs.pypi.org/attestations/producing-attestations/
- `uv publish` uploads attestations but does not generate them. It needs no credentials under Trusted Publishing. The page links attestations to PEP 740. [high; page shows 2026-12-03] https://docs.astral.sh/uv/guides/package/

### 2. Building one package from a sub-folder

- `uv build <SRC>` builds the package in that directory. `uv build --package <NAME>` builds one workspace member. uv recommends `uv build --no-sources` to check the package builds without `tool.uv.sources`. [high] https://docs.astral.sh/uv/guides/package/
- uv's global `--directory` changes directory before the command runs. `--project` changes only the project root. [medium] https://docs.astral.sh/uv/reference/cli/
- `python -m build path/to/project` (or `--srcdir`) works. By default it builds the sdist, then builds the wheel from the unpacked sdist. Output goes to `dist/` inside the source directory. [high; docs for build 1.6.1] https://build.pypa.io/en/stable/how-to/basic-usage.html
- Hatchling can pull in outside files with `force-include`. Users report that a wheel built from the sdist then fails, or cannot import, when the source path lies outside the project. [medium] https://github.com/pypa/hatch/issues/1130 , https://github.com/pypa/hatch/issues/1305
- A uv workspace is a set of packages managed together with a single lockfile. Members are chosen by `members` and `exclude` globs, and each needs a `pyproject.toml`. [high; 2026-12-17] https://docs.astral.sh/uv/concepts/projects/workspaces/
- Workspaces do not suit members with conflicting requirements. Path dependencies are preferred then. [high] same page
- Inference: a sub-folder with its own lockfile is a separate project, not a member, because members share one lock.

### 3. Calendar versions

- "Date-based release segments are also permitted." Integers are normalised with `int()`, so leading zeros are dropped. Releases compare number by number, and shorter ones are padded with zeros. [high] https://packaging.python.org/en/latest/specifications/version-specifiers/
- Inference: `2026.12.25` is valid. `2027.01.05` becomes `2027.1.5`, so unpadded versions and tags match the normalised form.
- A later switch from date versions to `1.0` would sort as older. The spec describes epochs for this, and its history says epochs were discouraged in January 2026. [high] same page
- The packaging guide says CalVer shows a release's age. It says SemVer does not suit every project. I found no caution specific to CalVer for libraries there. [high] https://packaging.python.org/en/latest/discussions/versioning/
- CalVer's own site suggests it for large or changing scopes and tool collections. It advises against zero padding. [medium; advocate site] https://calver.org/

### 4. Tags and releases

- `on.push.tags` takes globs. `*` matches any characters except `/`. `**` also matches `/`. `+`, `?` and `[]` ranges work. [high] https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax
- Inference: `foo-*` also matches `foo-bar-2026.1.1`. A tighter filter is `foo-[0-9]+.[0-9]+.[0-9]+`.
- release-please manifest mode tags `<component>-v<version>` by default. [high] https://raw.githubusercontent.com/googleapis/release-please/main/docs/manifest-releaser.md
- `include-component-in-tag` and `include-v-in-tag` default to true. `tag-separator` is configurable. [high] https://raw.githubusercontent.com/googleapis/release-please/main/schemas/config.json
- Inference: `<product>-YYYY.M.D` needs `include-v-in-tag: false`. The manifest page does not mention calendar versioning.
- The semantic-release-monorepo plugin tags `<package>-v<version>` by default. It assigns a commit to a package when it touches a file under the package root, and filters release notes the same way. [high; third-party plugin] https://github.com/pmowrer/semantic-release-monorepo
- Changesets tags monorepo packages `name@version`. The official page I tried returned 404. [medium] https://www.npmjs.com/package/@changesets/cli
- "Latest release" is one per repository. The REST API calls it the newest non-draft, non-prerelease release by `created_at`. `make_latest` defaults to true. [high] https://docs.github.com/en/rest/releases/releases
- The web UI docs say the label is otherwise assigned "based on semantic versioning". Generated notes let you pick the previous tag. I saw no per-folder filter. [high] https://docs.github.com/en/repositories/releasing-projects-on-github/managing-releases-in-a-repository

### 5. Real examples

- **LangChain.** Tag `<package>==<version>`. A `_release.yml` run by hand (`workflow_dispatch`) or by `workflow_call`, with a `working-directory` input. Publishes with `id-token: write`, environment `Release`, and `attestations: false` (a stated temporary workaround). [high] https://github.com/langchain-ai/langchain/blob/master/.github/workflows/_release.yml
- **pydantic-ai.** One tag releases everything. On a tag ref, `uv build --all-packages --no-sources`, then a separate publish job with environment `release`, `id-token: write` and `skip-existing: true`. [high] https://github.com/pydantic/pydantic-ai/blob/main/.github/workflows/ci.yml . The tags look like `vX.Y.Z`. [medium]
- **opentelemetry-python-contrib.** Two tracks. A combined release, and `[Package] Release` run from `package-release/{package}/v{major}.{minor}.x` branches. [high] https://github.com/open-telemetry/opentelemetry-python-contrib/blob/main/RELEASING.md . Combined tags look like `v0.67b0`; per-package tags `<package>==<version>`. [medium] https://github.com/open-telemetry/opentelemetry-python-contrib/releases
- **Apache Airflow providers.** A dated "wave" tag `providers/<date>` plus per-provider tags `providers-<name>/<version>`. A dispatched workflow builds from the wave tag, with a second approver in environment `providers-pypi`. The doc says Trusted Publishing is not yet deployed, so a manual token upload is still the recommended path. [high] https://github.com/apache/airflow/blob/main/dev/README_RELEASE_PROVIDERS.md
- **Azure SDK for Python.** One internal pipeline per service folder. PyPI upload goes through Microsoft's ESRP process, not GitHub. [high] https://github.com/Azure/azure-sdk-for-python/blob/main/doc/dev/release.md . Tags are `<package>_<version>`. [medium] https://azure.github.io/azure-sdk/policies_releases.html

## B. Channels

Placeholders: `O/R` = owner/repository, `TAG` = `<product>-2026.12.25`, `V` = `2026.12.25`, `DIR` = sub-folder.

| Channel | What the user types | Pin a version | Works from a sub-folder | Third-party account or review | Source [confidence] |
|---|---|---|---|---|---|
| PyPI, `uvx` | `uvx pkg@V` or `uvx --from 'pkg==V' cmd` | yes | yes (index package) | publisher needs PyPI; no review seen | https://docs.astral.sh/uv/guides/tools/ [high; 2026-12-03] |
| PyPI, `uv tool install` | `uv tool install pkg==V` | yes | yes | same | same [high; `==V` form is inference] |
| PyPI, `pipx` | `pipx install 'pkg==V'` | yes (specifiers) | yes | same | https://github.com/pypa/pipx [medium] |
| PyPI, `pip` | `pip install pkg==V` | yes | yes | same | https://pip.pypa.io/en/stable/cli/pip_install/ [medium] |
| PyPI, dev dependency | `uv add --dev pkg==V` | yes, plus lockfile | yes | same | https://docs.astral.sh/uv/concepts/projects/dependencies/ [high; 2026-12-09] |
| conda-forge, global | `pixi global install pkg=V` | yes (MatchSpec) | yes, recipe handles it | PR to staged-recipes | https://pixi.prefix.dev/latest/reference/cli/pixi/global/install/ [high] ; https://conda-forge.org/docs/maintainer/adding_pkgs/ [high; 2026-12-17] |
| conda-forge, one-off | `pixi exec --spec pkg==V cmd` | yes | yes | same | https://pixi.prefix.dev/latest/reference/cli/pixi/exec/ [medium] |
| conda-forge, pixi task | add `pkg` to `[dependencies]`; task runs `cmd`; chain with `depends-on` | yes, plus lockfile | yes | same | https://pixi.prefix.dev/latest/workspace/advanced_tasks/ [medium] |
| Git, pip | `pip install "git+https://github.com/O/R.git@TAG#subdirectory=DIR"` | tag or SHA | yes | none | https://pip.pypa.io/en/stable/topics/vcs-support/ [high; pip 26.3.1] |
| Git, uv project | `uv add "git+https://github.com/O/R#subdirectory=DIR" --tag TAG` | tag or rev | yes | none | uv dependencies page above [high] |
| Git, `uvx` | `uvx --from "git+https://github.com/O/R@TAG#subdirectory=DIR" cmd` | tag or SHA | yes | none | uv tools and dependencies pages [medium; combined form is inference] |
| Git, pipx | `pipx install "git+https://github.com/O/R.git@TAG#subdirectory=DIR"` | tag or SHA | reported yes | none | third-party READMEs [medium] |
| Git, pixi source build | `pixi global install --git URL --tag TAG --subdirectory DIR pkg` | tag or rev | yes | none | pixi global install page [high] |
| Release asset | `pip install https://github.com/O/R/releases/download/TAG/<wheel>` | yes (URL) | yes (already built) | none | https://docs.github.com/en/repositories/releasing-projects-on-github/linking-to-releases [medium] |
| pre-commit, direct | `repo: https://github.com/O/R`, `rev: TAG` | yes | **no**: manifest is read from the clone root | none | https://github.com/pre-commit/pre-commit/blob/main/pre_commit/repository.py [high] |
| pre-commit, local hook | `repo: local`, `language: python`, `additional_dependencies: ["pkg==V"]` | yes | yes | needs `pkg` on an index | https://pre-commit.com/ [high] |
| pre-commit, system hook | `repo: local`, `language: unsupported` (formerly `system`) | no, user installs | yes | none | same [high] |
| pre-commit, mirror repo | point `repo:` at a small mirror that depends on `pkg==V` | yes | yes | second repository | https://github.com/pre-commit/pre-commit-mirror-maker [medium] |
| GitHub Action | `uses: O/R/DIR@TAG` (or a SHA) | yes | yes | none | workflow syntax page above [high] |
| prefix.dev channel | `pixi global install -c https://prefix.dev/<channel> pkg=V` | yes | yes | prefix.dev account; no review seen (inference) | https://pixi.prefix.dev/latest/deployment/prefix/ , https://prefix.dev/blog/trusted_publishing_to_conda_channels [medium] |
| Agent skill | `npx skills add https://github.com/O/R/tree/<ref>/DIR/skill` or `npx skills add O/R@TAG --skill name` | tag or full SHA; lockfile stores commit | yes (tree URL) | none | https://github.com/vercel-labs/skills/blob/main/docs/commands.md [high] |

### Pitfalls

- **Autotick bot, PyPI source.** It reads `info.version` from PyPI's JSON. Git tags play no part. [high] https://github.com/regro/cf-scripts/blob/main/conda_forge_tick/update_sources.py
- **Autotick bot, GitHub source.** It reads the whole repository's `releases.atom`. It strips `release-`, `v`, `v.`, `v_` and the one prefix taken from the recipe's source URL. It skips entries containing dev markers, including `a`, `b`, `m`, `rc`, `pre`, `test`, `git`. It then keeps text from the first digit, and the highest version wins. [high] same file
- Inference: your own `<product>-` prefix should be stripped correctly. A sibling tag whose name has none of those strings could be read as your new version.
- The bot's `GithubReleases` source follows `/releases/latest`, strips only `v`, `release-`, `releases/`, then takes the digits. [high] same file. Inference: it can pick a sibling's version.
- **conda-forge source.** Use a `url` archive; `git_url` is discouraged. A license file is required. The page gives no monorepo guidance. [high] https://conda-forge.org/docs/maintainer/adding_pkgs/
- Inference: a GitHub tag archive holds the whole repository, so the build script must install from `DIR`. A PyPI sdist holds only the product.
- **Git installs.** pip makes a partial clone by default with Git 2.17 or later. [high] pip VCS page. Inference: the user still fetches the shared repository and needs `git` plus a local build.
- **pre-commit.** `language: python` needs `pip install .` to work in the hook repository. `rev` must be an immutable ref. [high] https://pre-commit.com/
- **Release assets.** `/releases/latest/download/<name>` follows the repository-wide "latest". GitHub renames some special characters in asset names. [medium] linking-to-releases page. With immutable releases, assets cannot change after publishing. [high] managing-releases page
- **Actions.** GitHub calls a commit SHA the safest ref. A floating major tag exists only if the author maintains one. [high] workflow syntax page

## Constraints a sub-folder product meets

- Plan a distinct publisher identity per product (for example one environment each), or create projects one at a time.
- Put the PyPI publish step in an ordinary workflow file, not a reusable one.
- Filter tags tightly, and avoid product names that are prefixes of each other.
- Never depend on the repository-wide "latest" release; pin by tag.
- Publish an sdist that builds by itself, and source conda-forge from it, to avoid tag parsing and sub-folder builds.
- If you want attestations by default, publish with the PyPA action, not `uv publish` alone.
- A pre-commit hook needs a manifest at the repository root, a mirror, or a local hook.
- Keep versions unpadded and equal to the tag suffix; changing the version scheme later is awkward.

## Open questions

- `YYYY.M.D` has no slot for a second release on one day. I did not research which suffix to use.
- Does PyPI endorse one environment per package as the fix for pending publishers? I found only third-party use.
- Is there a cap on new PyPI projects per day? One third-party pull request says 4 per account. [low] https://github.com/datadouble/datadouble/pull/136
- `skills add` uses `@` for both a ref and a skill name. How is `O/R@<product>-2026.12.25` read? Test it.
- No official pipx page was read for `#subdirectory=`. No uv page shows the `uvx` tag plus sub-folder form. Test both.
- Which bot version source runs first for a GitHub-sourced feedstock, and how far back `releases.atom` reaches, were not checked.
- release-please support for calendar versions was not confirmed.
- google-cloud-python and dagster were not examined.

## Added from this repository's tree (read 2026-12-25)

- The estate's own rule matches the version specification: "a version is unpadded CalVer, `YYYY.M.D`, and its git tag
  is the same string" (`AGENTS.md`, section *Dates, tags and versions*). A product's tag adds its slug in front:
  `<slug>-YYYY.M.D` (the pattern for products, `docs/dreams/pyforge-steward.md`, entry of 2026-12-25).
- The open question above on a second release in one day is answered here already: "A second release on one day
  takes a fourth segment: `2026.7.30.1`" (`docs/reference/agents-md-on-trigger.md`, line 566).
- The estate's own tag is the bare version, so a workflow filter for a product's tags must not match it, and the
  estate's must not match a product's. The digest's tight filter, `<slug>-[0-9]+.[0-9]+.[0-9]+`, does the first.
- `AGENTS.md`, section *Policy*: "Never open a feedstock, staged-recipes or upstream PR without an explicit ask." A
  conda-forge channel therefore starts with the operator's ask, each time.
- This repository is a conda recipe workshop (`recipes/`, the `conda-forge-expert` skill), and its environments come
  from conda-forge through pixi. No workflow publishes a package of this repository to PyPI: the search
  `git grep -l "pypi-publish\|uv publish\|twine upload" -- .github/workflows` printed nothing. One workflow,
  `pyforge-pip-install.yml`, installs the estate's own packages outside pixi to prove that they work as ordinary
  Python distributions; it uploads nothing.
