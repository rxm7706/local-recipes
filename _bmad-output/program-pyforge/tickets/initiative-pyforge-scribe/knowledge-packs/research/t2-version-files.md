# T2 where a repository holds its versions: lock and manifest formats — digest

Confidence: H = primary page or source file fetched by the researcher; M = secondary page, or a search summary (even
of a primary page); L = aggregator or hearsay. Every page was accessed on 2026-12-25.

**How this was made.** One researcher, a fresh session with a neutral brief that named no repository, read the web
on 2026-12-25 (36 page fetches, 22 searches) and wrote this digest. Python and npm formats were covered first; the
rest is thinner, and gaps are marked "not verified". The column "Stdlib parseable" follows the question's framing
(`tomllib`, `json`); no page of the Python standard library was fetched. Page text reached the researcher through a
summarising fetch tool. The author of the PRD read the digest, not the pages behind it. The last section holds what
the author added from this repository's own tree.

## A. Formats

| Format | Syntax | Stdlib parseable | Where name and version sit | Format version field and changes | Several environments or platforms | Lock or manifest | Source [confidence] |
|---|---|---|---|---|---|---|---|
| uv.lock | TOML | Yes, tomllib | `[[package]]` `name`, `version` | top `version = 1` (schema) and `revision` (5 in one real file). Schema bumps only in minor uv releases. Bump count not found | Yes. Universal. One name may appear several times, gated by markers. Top `resolution-markers` | Lock. uv says the format is uv's own | https://docs.astral.sh/uv/concepts/projects/layout/ (2026-12-16) [H]; https://docs.astral.sh/uv/concepts/resolution/ (2026-12-16) [H]; https://raw.githubusercontent.com/pydantic/pydantic/main/uv.lock (one real file, first part) [H] |
| pylock.toml, pylock.NAME.toml | TOML | Yes | `[[packages]]` `name` (required, normalised), `version` (OPTIONAL) | `lock-version = "1.0"`, the only value. Initial April 2025; a clarification March 2026 | `environments`, `extras`, `dependency-groups`, per-package `marker`; also several named files | Lock | https://packaging.python.org/en/latest/specifications/pylock-toml/ [H]; https://peps.python.org/pep-0751/ (status Final, resolved 2025-03-31) [H] |
| poetry.lock | TOML | Yes | `[[package]]` `name`, `version` | `[metadata] lock-version`; writes "2.1", reads >=1,<3 | Yes. One entry per distinct version or source. `groups` list. `markers` is a string or a table per group | Lock | https://raw.githubusercontent.com/python-poetry/poetry/main/src/poetry/packages/locker.py [H] |
| pdm.lock | TOML tables (`[[package]]`, `[metadata]`) | Yes | `[[package]]` `name`, `version` | `[metadata] lock_version`, now "4.6.0". Major and minor carry compatibility rules | Yes. `metadata.targets`, `groups`; per-package `marker` and `groups` if `inherit_metadata` | Lock | https://pdm-project.org/latest/usage/lockfile/ [H]; https://raw.githubusercontent.com/pdm-project/pdm/main/src/pdm/project/lockfile/pdmlock.py [H] |
| Pipfile.lock | JSON | Yes, json | `default.NAME.version` and `develop.NAME.version`, written `"==1.2.3"`. git, path and file entries use other fields | `_meta.pipfile-spec` (6) | `default`, `develop`, custom categories as extra top keys; `markers` | Lock | https://pipenv.pypa.io/en/latest/pipfile.html [H]; https://raw.githubusercontent.com/pypa/pipfile/main/README.rst [H] |
| requirements.txt (pip-compile, uv pip compile) | pip's own line syntax | No. Custom or third-party parser | requirement line `name==version`, then `--hash` options. `\` continuations, `-r`, `-c`, `${VAR}` | None | Markers after `;`. One file per chosen set | Either. A lock only if fully pinned. pip says full syntax is meant for pip only | https://pip.pypa.io/en/stable/reference/requirements-file-format/ [H]; https://docs.astral.sh/uv/pip/compile/ [H] |
| NAME.conda-lock.yml | YAML | No | Per entry: `name`, `version`, `manager` (conda or pip), `platform`, `build`, `url`, `hash`, category. The on-disk list key was not verified | Code shows a model `version` 2 and a v1 form with `category`/`optional`. On-disk value not verified | Yes. One entry per platform; `metadata.platforms`; categories | Lock | https://conda.github.io/conda-lock/output/ [H]; https://raw.githubusercontent.com/conda/conda-lock/main/conda_lock/lockfile/v2prelim/models.py [H] |
| environment.yml | YAML | No | `dependencies:` strings such as `numpy=1.21.*`, `conda-forge::numpy=1.21.*`; nested `pip:` list | None seen | One environment per file | Manifest. Installing solves again | https://docs.conda.io/projects/conda/en/stable/user-guide/tasks/manage-environments.html [H] |
| conda explicit spec | text: `# platform:` comment, `@EXPLICIT`, one URL per line, optional `#md5` or SHA256 | No parser needed beyond line code | Inside the archive file name in each URL | None seen. CEP 23 | One platform per file | Lock (URL list). conda does not check dependencies | same page [H] |
| pixi.lock | YAML | No | Shared `packages` list; entry key `conda:`, `conda_source:` or `pypi:`. conda `name`/`version` are explicit, else derived from the URL. pypi `name` required, `version` optional | `version: 7` (May 2026). Seven versions, V1 to V7. Old pixi cannot read new files | Yes. `environments.ENV.packages.PLATFORM` point into `packages`; `platforms` list | Lock | https://pixi.prefix.dev/latest/workspace/lock_file/ [H]; https://prefix.dev/blog/lock-file-v7 (2026-05-13) [H]; https://raw.githubusercontent.com/conda/rattler/main/crates/rattler_lock/src/file_format_version.rs [H]; .../src/parse/deserialize.rs [H]; .../src/parse/models/v7/conda_package_data.rs [H] |
| package-lock.json, npm-shrinkwrap.json | JSON | Yes | `packages["relative/path"].version`; root key is `""` | `lockfileVersion`: 1 (npm 5-6), 2 (7-8), 3 (9+). npm 12 docs list no 4. npm 12 no longer reads or writes npm-shrinkwrap.json | Keys are folder paths, so one name can sit at several paths. `dev`, `optional`, `os`, `cpu`. Before npm 12, shrinkwrap wins over package-lock | Lock | https://docs.npmjs.com/cli/v11/configuring-npm/package-lock-json (edited 2025-10-04) [H]; https://docs.npmjs.com/cli/v12/configuring-npm/package-lock-json (npm 12.2.3; edited 2025-10-04) [H] |
| pnpm-lock.yaml | YAML, possibly TWO documents | No | `importers.PATH.dependencies.NAME.version`; `packages` keys `name@version`; `snapshots` keys add `(peer@ver)` suffixes | `lockfileVersion: '9.0'`; pnpm also reads "older '12.0'" (page wording); v13 experimental | Yes. Importers per workspace; one snapshot per peer set. First document may hold pnpm's own pins | Lock | https://pnpm.io/lockfile [H]; https://pnpm.io/lockfile-format [H] |
| yarn.lock classic | custom, YAML-like | No | not verified in detail | header comment `# yarn lockfile v1` | not verified | Lock | https://classic.yarnpkg.com/lang/en/docs/yarn-lock [M] |
| yarn.lock Berry | YAML | No | entries with `version`, `resolution`, `checksum` | `__metadata:` mapping | not verified | Lock | third-party parser source https://docs.rs/crate/aube-lockfile/1.22.0/source/src/yarn/mod.rs [M] |
| bun.lock | JSONC | Likely not with plain json (inference, untested) | `packages` object; entry shape not verified | `lockfileVersion` (examples disagree: 0 and 1) | `workspaces` key | Lock. Default since Bun 1.2 | https://bun.sh/blog/bun-lock-text-lockfile [M]; https://bun.sh/docs/pm/lockfile [M] |
| Cargo.lock | TOML | Yes | `[[package]]` `name`, `version`, `source`, `checksum` | top `version = 4`; tool sources list variants V1 to V5 | repeated names not verified | Lock | https://rust.googlesource.com/cargo/+/HEAD/tests/testsuite/lockfile_compat.rs [M]; https://doc.rust-lang.org/nightly/nightly-rustc/cargo/resolver/resolve/enum.ResolveVersion.html [M] |
| go.mod, go.sum | custom text | No | go.sum line: module path, version (maybe `/go.mod`), `h1:` hash. go.mod `require` not verified | none seen | go.sum may hold several versions of one module, so it is not the selected set | go.sum is a checksum list; go.mod is the manifest | https://go.dev/ref/mod [M] |
| Gemfile.lock | custom indented text | No | `GEM` then `specs:` name and version; also `GIT`, `PATH` blocks | none seen; `BUNDLED WITH` is the Bundler version; `CHECKSUMS` section exists | `PLATFORMS` list | Lock | https://guides.rubygems.org/gemfile-lock [M]; https://git.ruby-lang.org/ruby.git/plain/spec/bundler/lock/lockfile_spec.rb [M] |
| composer.lock | JSON | Yes | `packages[]` and `packages-dev[]`; entry keys not verified | `content-hash`; `plugin-api-version` (meaning not verified) | runtime vs dev; `platform`, `platform-dev` | Lock | https://pkg.go.dev/github.com/allegro-php/allegro/internal/parser [M] |
| gradle.lockfile, buildscript-gradle.lockfile | text | No | `group:artifact:version=configurations`; last `empty=` line | none seen. Legacy per-configuration files stop being read in Gradle 10 | per configuration and per project | Lock | https://docs.gradle.org/current/userguide/dependency_locking.html [M] |
| libs.versions.toml | TOML by name | Presumably | not verified | not verified | not verified | not verified | not verified (search returned nothing) |
| pom.xml | XML | Stdlib XML parser (not checked) | dependency `version`, maybe set by parent `dependencyManagement` | not verified | inheritance changes the answer | Manifest. Soft requirements and ranges | https://maven.apache.org/pom.html [M] |
| mise.toml, .tool-versions | TOML; line text | mise.toml yes | `[tools]` key and value; `.tool-versions` tool then version | none seen | several tools per file | Manifest. Values may be prefixes or `latest`; mise.toml wins over .tool-versions | https://mise.jdx.dev/dev-tools/versions.html [M] |
| .python-version, .nvmrc | plain text | Yes (read text) | the file content | none | not verified | Request, not a lock | same mise page [M] |
| GitHub Actions `uses:` | YAML | No | ref after the action name; only a full commit SHA is immutable | not applicable | per workflow | Pin or tag. GitHub now also documents a "workflow dependency lockfile"; file name and format not read | https://docs.github.com/en/actions/reference/security/secure-use [M]; https://docs.github.com/en/actions/concepts/security/workflow-dependency-lockfiles [M] |
| Dockerfile tags, .pre-commit-config.yaml revs, git submodules | - | - | not verified | - | - | - | skipped |
| Claude Code plugins and skills | - | - | No documented lock file found in one search. Plugin dependency versions resolve against git tags | - | - | - | https://code.claude.com/docs/en/plugin-dependencies.md [M] |

pylock.toml today:

- Writes: uv (`uv export --format pylock.toml`, `uv pip compile ... -o pylock.toml`) [H]; pip 26.3.1 `pip lock`, marked experimental, valid only for the current Python and platform [H]; PDM (`lock.format = pylock`, experimental; `pdm export -f pylock`) [H]. Poetry: only a third-party claim [L].
- Reads: uv (`uv pip sync`, `uv pip install -r`) [H]; pip `-r` (experimental) [H]; OSV-Scanner [H]; `packaging.pylock` since packaging 26.0 [M] (https://packaging.pypa.io/en/stable/pylock.html); pip-audit 2.9.0+ [M].
- Sources: https://docs.astral.sh/uv/concepts/projects/export/ (2026-12-03); https://pip.pypa.io/en/stable/cli/pip_lock/ ; the pdm and uv pages above.

Also: the conda docs say conda 26.5+ reads conda-lock.yaml and pixi.lock natively [H] (conda environments page above).

## B. How multi-ecosystem tools read locks

Licence, language and Python-library use were NOT verified for the scanners and bots. Searches did not return them.

| Tool | Formats seen | Licence, language | Use from Python | Source [confidence] |
|---|---|---|---|---|
| OSV-Scanner | uv.lock, pylock.toml, poetry.lock, pdm.lock, Pipfile.lock, requirements.txt, package-lock.json, pnpm-lock.yaml, yarn.lock, bun.lock, Cargo.lock, go.mod, Gemfile.lock, gems.locked, composer.lock, pom.xml, both Gradle lockfiles, verification-metadata.xml, conan.lock, mix.lock, pubspec.lock, packages.lock.json, renv.lock and more. No pixi.lock or conda listed | not verified | not verified | https://google.github.io/osv-scanner/supported-languages-and-lockfiles/ [H] |
| osv-scalibr | not researched | not verified | not verified | - |
| Syft | manifests, lock files, installed package data; cataloger list not read | not verified | not verified | https://oss.anchore.com/docs/capabilities/ [M] |
| Trivy | includes uv.lock and bun.lock (filesystem and repo scans, not image), pnpm-lock.yaml, package-lock.json, composer.lock. No pixi or pylock mention seen | not verified | not verified | https://trivy.dev/docs/dev/coverage/language/ [M] |
| cdxgen | Node locks, go.mod, go.sum, composer and more | on npm; licence not verified | CLI, library and server; no Python API seen | https://github.com/cdxgen/cdxgen [M] |
| Renovate | full manager list not read | not verified | not verified | https://docs.renovatebot.com/bot-comparison/ [M] |
| Dependabot | reads text bun.lock, not bun.lockb; full list not read | not verified | not verified | https://docs.github.com/en/code-security/reference/supply-chain-security/supported-ecosystems-and-repositories [M] |
| GitHub dependency graph | Bazel, Cargo.lock, composer.lock, deno.lock, NuGet project files, Actions workflows, go.mod, Julia, pom.xml, package-lock.json, OpenTofu, requirements.txt, Pipfile.lock, pnpm-lock.yaml, pubspec.lock, poetry.lock, Gemfile.lock, Package.resolved, yarn.lock. Gradle row names no file. No uv.lock, pylock, pixi, conda or bun row | hosted service | not a library | https://docs.github.com/en/code-security/supply-chain-security/understanding-your-software-supply-chain/dependency-graph-supported-package-ecosystems [H] |

Python libraries on PyPI:

- `packaging` 26.4, 2026-11-23, Apache-2.0 OR BSD-2-Clause. Has pylock parsing and validation. https://pypi.org/project/packaging/ [H]
- `packageurl-python` 0.17.6, 2025-11-24, MIT. https://pypi.org/project/packageurl-python/ [H]
- `pip-requirements-parser` 32.0.1, 2022-12-21, MIT. Says it uses pip's own code and is "mostly correct". https://pypi.org/project/pip-requirements-parser/ [H]
- `cyclonedx-python-lib` 11.14.0, 2026-11-30, Apache-2.0. Creates and reads CycloneDX. The page mentions no lock parsing. https://pypi.org/project/cyclonedx-python-lib/ [H]
- Small lock parsers: `ganzua` (uv, Poetry, pylock; CLI with JSON output), `deplock` 0.1.0 (uv.lock and others), `lockfile-parser` 0.1.0 (Cargo.lock, poetry.lock). Dates and licences not verified. https://pypi.org/project/ganzua/ , https://pypi.org/project/deplock/0.1.0/ , https://pypi.org/project/lockfile-parser/0.1.0 [M]
- One search found no established Python library that reads poetry.lock, uv.lock and package-lock.json together. [M]

## C. Interchange forms

- purl is standard ECMA-427, 1st edition, December 2025. Parts: scheme, type, namespace, name, version, qualifiers, subpath. https://www.ecma-international.org/publications-and-standards/standards/ecma-427/ [M]
- CycloneDX and SPDX: the current spec versions were not checked at their own sites. Tools emit CycloneDX 1.5 (uv), 1.7 (pnpm), and SPDX 2.3 (pnpm) or 3.0.1 (cdxgen).
- uv: `uv export --format cyclonedx1.5 --output-file sbom.json` (preview). Also `--format pylock.toml` and `--format requirements.txt`. https://docs.astral.sh/uv/concepts/projects/export/ (2026-12-03) [H]
- PDM: `pdm export -f pylock -o pylock.toml`; `pdm export -o requirements.txt`. https://pdm-project.org/latest/usage/lockfile/ [H]
- pip: `pip lock` writes pylock.toml (experimental). https://pip.pypa.io/en/stable/cli/pip_lock/ [H]
- npm: `npm sbom --sbom-format cyclonedx` or `spdx`. https://docs.npmjs.com/cli/v12/commands/npm-sbom/ [M]
- pnpm: `pnpm sbom --sbom-format ...`; needs a lockfile; added in pnpm 11. https://pnpm.io/cli/sbom [M]
- conda: `conda export` to environment-yaml, environment-json, explicit, requirements, or multi-platform `conda-lock.yaml`. These are not SBOMs. conda environments page above [H]
- pixi: `pixi workspace export conda-explicit-spec` and `conda-environment` exist [H, lock file page sidebar]. No native SBOM export was established.
- cargo: no native SBOM export was established.
- Poetry: pylock export not verified.

## What this means for a reader that must work offline in pure Python

- tomllib and json cover uv.lock, pylock.toml, poetry.lock, pdm.lock, Pipfile.lock, package-lock.json, Cargo.lock, composer.lock and mise.toml. pixi, pnpm, conda YAML and yarn Berry files need a YAML parser. requirements.txt, explicit specs, go.sum, Gemfile.lock, gradle.lockfile and classic yarn.lock need line parsers. bun.lock needs a JSONC reader.
- The answer must be a list, not one value. Each hit needs its file and its environment, platform, marker, group or path.
- A version can be missing (pylock, pixi pypi entries, and likely Pipfile VCS or path entries). "Present, version unknown" must be a result. For pixi conda entries, the version may have to come from the archive file name.
- Check each format version before reading (uv `version`, `lock-version`, `lock_version`, `pipfile-spec`, `lockfileVersion`, pixi `version`). Report an unknown one; do not guess.
- Keep "locked" apart from "declared". environment.yml, pom.xml, mise.toml and unpinned requirements give requests or ranges, and go.sum is not a selection.
- For pnpm, load every YAML document. Use the last one for the project graph. A first-document-only reader reports no dependencies.
- Exports and SBOMs cannot be assumed. Someone must have generated them, support differs by tool, and I did not check whether the export commands run offline.
- No found library covers the set. `packaging` covers pylock.toml. Other formats need own code or small libraries of unverified upkeep.

## Open questions

- conda-lock.yml: the on-disk `version` value and the package list key.
- uv.lock and pylock.toml: the exact shape when one name repeats. uv.lock has no published schema in the pages read.
- pip-compile and `uv pip compile`: hash line shape, and `--universal` / `--generate-hashes` output. Not confirmed on a page.
- yarn classic and Berry entry shapes, bun `packages` entries, Cargo repeated names, go.mod `require`, composer entry keys, libs.versions.toml.
- Dockerfile tags, pre-commit revs, submodule commits: not researched.
- GitHub Actions dependency lockfile: file name, syntax, version field.
- Licence, language and Python-library use of OSV-Scanner, osv-scalibr, Syft, Trivy, cdxgen, Renovate, Dependabot.
- Does py-rattler read pixi.lock and conda-lock files from Python? Not checked.
- pnpm's docs call '12.0' an older format than '9.0'. Check against a real old file.

## Added from this repository's tree (read 2026-12-25)

- This repository's `pixi.lock` reads `version: 7`, names three platforms and holds 34 environments in 78,672 lines.
  One package stands at different versions in different environments, which is the digest's second bullet seen at
  home. (See `t5-estate-prior-art.md`, Q3.)
- The estate's one currency test already reads that lock offline in Python: it loads the YAML with PyYAML and takes
  the highest version of a package among all entries
  (`.agents/skills/conda-forge-expert/tests/meta/test_upstream_snapshot_currency.py`, `_highest_locked`). It reads no
  environment or platform, which AD-10's registry then added (`environments`, `platforms`).
- Five of the six places where this estate holds a version that a knowledge base speaks of are not a package lock
  (`t5-estate-prior-art.md`, Q3). A reader of lock formats alone would cover one of the six.
