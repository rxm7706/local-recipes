---
title: 'Story 2.2: Non-rendering extraction (common case) + differential-oracle'
type: feature
ticket: 2
created: '2026-07-16'
status: done
baseline_revision: 'ac2da5bff2617d320b2ad639074c2e7d3e1b8c0d'
final_revision: '2eeaa7119c66d9522532986bbbea63eec457be05'
review_loop_iteration: 0
followup_review_recommended: true
context:
  - '{project-root}/_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/architecture.md'
  - '{project-root}/_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/archive-v6/epics.md'
  - '{project-root}/_bmad-output/projects/pyforge-warden/implementation-artifacts/epic-2-context.md'
warnings: [oversized]
---

<!-- RECOVERED 2026-07-25 from a surviving bmad-loop run worktree (.bmad-loop/runs/20260718-101504-2c07/worktrees/6-2-license-axis-producer-gate-flags/_bmad-output/implementation-artifacts/spec-2-2-non-rendering-extraction-common-case-differential-oracle.md); this is the ORIGINAL spec, not an epics.md regeneration. Promoted to tracked planning-artifacts/specs/ for durability. -->

<intent-contract>

## Intent

**Problem:** No extractor exists for conda/pixi SOURCE manifests (`recipe.yaml`, `meta.yaml`, `environment.yml`, `pixi.toml`) — the tool sees only `pyproject.toml` and lockfiles today. The fleet's majority shape (a bare feedstock recipe with no Python packaging manifest) is invisible to both axes: no components extract, and `hygiene.py`'s own docstring already flags that DEP001 trust-gating "can't be reliably correlated to one component without Story 2.2's synthesized front-door (not yet built)."

**Approach:** Add 4 format-specific extractors (`extract/recipe_v1.py`, `meta_v0.py`, `environment_yml.py`, `pixi.py`) that parse-as-data: literal deps pass through; bare `{{ VAR }}`/`${{ VAR }}` context-variable refs resolve to their captured literal; anything else (filters, control flow, selectors) degrades to `NAME_ONLY`/`RAW_MALFORMED` — never crashes, never evaluates Jinja (2.3 owns the full construct matrix). Factor `extract/lockfiles.py`'s conda-identity component builders into a shared `extract/_identity.py` so all 6 extractors share one path. `run_constrained`/`run_constraints` entries are excluded entirely (never become a `Component` — no schema change). Wire `discovery.py`/`routing.py`/`extract/__init__.py` the same additive way 2.6 did. Give `DeptryEngine` an unconditional synthesized front-door (`--requirements-files <tempfile>`) so conda-sourced hygiene works; deptry's own priority rule makes this a no-op for existing pyproject-native scans. Build the differential-oracle (`tests/conformance/test_extraction_oracle.py`) for recipe.yaml/meta.yaml against `rattler_build`/`conda_build`'s real renderers, skip-if-unavailable, on a fixture-scale common-case corpus (2.3 later ratchets complex-construct fixtures against this same harness).

## Boundaries & Constraints

**Always:**
- Parse-as-data only: no `jinja2` import, no execution primitive — the AST-denylist meta-test (`tests/meta/test_extract_no_execution.py`, auto-discovers every `.py` under `extract/`) covers all 4 new files for free.
- `{{ VAR }}`/`${{ VAR }}` substitution is BARE-token only — `VAR` must be a literal string/number already captured (meta.yaml v0: regex-strip `{% set NAME = "..." %}` lines before YAML load, since they aren't valid YAML; recipe.yaml v1: `context:` is itself valid YAML, so `yaml.safe_load` the whole document first, then string-substitute on the parsed scalars). No filter/expression/function-call evaluation (`{{ version.replace(...) }}` etc. is 2.3's job) — an unresolved/unrecognized template degrades that one dependency to `NAME_ONLY`+marked (best-effort name) or `RAW_MALFORMED`, never a crash, never a guess.
- Walk `requirements.{build,host,run}` (both spellings) + the v0 singular `test.requires` / v1 list-valued `tests[].requirements.{build,run}` + `outputs[].requirements` (multi-output) for recipe.yaml/meta.yaml.
- `requirements.run_constrained` (v0) / `requirements.run_constraints` (v1) sections are recognized ONLY to be skipped — excluded entirely from the returned components (never counted toward vuln matching or SBOM counts; no `provenance: constraint` field — the frozen `Component` contract stays untouched).
- `pixi.toml` walks base `[dependencies]`/`[pypi-dependencies]` plus every present `[feature.<name>.dependencies]`/`[feature.<name>.pypi-dependencies]`/`[target.<name>.dependencies]`/`[target.<name>.pypi-dependencies]` table, routed through 6 GENERIC static section tokens (`routing.py`'s `_ROUTES` dict stays small/fixed — the feature/target NAME is never baked into the routing key, only into `Provenance.section`, e.g. `f"feature.{name}.dependencies"`).
- `pixi.toml`/`environment.yml` conda-ecosystem values use conda matchspec syntax (`name op version`, e.g. `numpy >=1.20`, bare `python`) — parse via a simple split, mirroring `pyproject.py::_exact_pin`'s discipline (only a bare/no-operator/`==` exact version is concrete; any range withholds `RANGE_ONLY`). `pixi.toml`'s `[pypi-dependencies]` tables and `environment.yml`'s nested `- pip:` list use PEP 508 syntax — parse via `packaging.Requirement`, identical to `pyproject.py`.
- Every conda-ecosystem row consults the shared `extract/_identity.py` path (factored out of `extract/lockfiles.py`, behavior-identical for lockfiles — existing 2.6 tests must stay green byte-for-byte): only a `verified`-confidence hit sets `pypi_identity`; anything else withholds `UNMAPPED_ECOSYSTEM`.
- NFR-S5: each new extractor bounds total-file-size + per-line-byte-length BEFORE parsing (mirror `extract/lockfiles.py::_read_bounded`'s two-cap pattern exactly, including for the TOML-based `pixi.py`, which otherwise would follow `pyproject.py`'s direct-`tomllib` precedent).
- `DeptryEngine.run` unconditionally synthesizes a `name==version` temp requirements file (system temp, `tempfile.mkstemp` + `finally: os.unlink` — mirrors `OsvEngine.run`'s own input-file idiom exactly, NFR-S4) from components where `hygiene_covered and pypi_identity is not None`, and always adds `--requirements-files <path>` to the existing `deptry . -o <output> --no-ansi` argv. This is safe unconditionally: deptry's own documented rule ("if a pyproject.toml with `[project]`/`[tool.poetry.dependencies]` is found, this argument is ignored") makes the addition a no-op for every existing pyproject-native scan — verified via `deptry --help`. Apply the same NFR-S6 token-safety purity guard `vuln._synthesize_requirements` uses (mirror `_is_safe_token`).
- The oracle (`tests/conformance/test_extraction_oracle.py`) covers ONLY recipe.yaml + meta.yaml (the two templated formats with a real render step), via verified-live APIs: `rattler_build.Stage0Recipe.from_yaml(text).render(VariantConfig.from_yaml("{}"))[i].recipe.requirements.to_dict()` (v1) and `conda_build.api.render(recipe_dir, finalize=False, bypass_env_check=True)[i][0].get_value("requirements/run")` etc. (v0) — both confirmed callable against a live fixture during spec research. `pytest.skip` (NOT `test_lockfile_oracle.py`'s hard-fail convention) when either import fails — explicit divergence from 2.6, because these renderers aren't guaranteed provisioned the way `py-rattler` already was. Assertion is NAME-LEVEL coverage only (`extracted-names ⊇ rendered-names`, modulo our `NAME_ONLY`-marked entries) — never version equality (the renderer variant-pins bare deps we correctly leave unversioned, confirmed live: bare `python` rendered `python 3.14.*`).
- `environment.yml`/`pixi.toml` get NO oracle: neither format has a template/render step — `safe_load`/`tomllib` parsing IS the ground truth, same as `pyproject.py`'s existing no-oracle precedent.
- C0c/NFR-S2 socket-deny holds automatically (no socket-capable import is legal under `extract/`'s AST-denylist; the whole-suite behavioral harness in `tests/conftest.py` covers every new test transparently).

**Block If:** none identified — routing/schema/renderer-API/deptry-CLI design questions are all resolved above.

**Never:** the full supported-construct matrix (`compiler()`/`stdlib()`/`pin_subpackage()`/selector-union/expression-degrade ratcheting — Story 2.3; 2.2 only guarantees no-crash degrade for what it doesn't recognize); the corpus-scale (~1,950 recipe) 0-uncaught-exception sweep (Story 5.2); Story 1.9's full multi-manifest deterministic-selection discovery policy (this story's discovery additions stay narrow/fixed-kind, like 2.6's); a `provenance: constraint` schema field; touching `verdict.py`/`DefaultPolicy`'s rung ordering; writing the synthesized deptry front-door into the scanned tree.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| recipe.yaml common case | `context: {name: mypkg, version: "1.2.3"}`, `run: [python, numpy >=1.20]` | Literal + context-resolved components, `PARSED` | No error |
| meta.yaml common case | `{% set version = "1.2.3" %}` + `run: [{{ name }} {{ version }}]` | Same as above via v0 syntax | No error |
| `environment.yml` with nested pip | `dependencies: [python=3.11, {pip: [requests==2.31.0]}]` | conda row (ecosystem=conda) + pypi row (ecosystem=pypi, exact) | No error |
| `pixi.toml` feature/target tables | `[feature.test.dependencies]` + `[target.linux-64.dependencies]` | Both routed via generic tokens; `Provenance.section` carries the concrete `feature.test.dependencies`/`target.linux-64.dependencies` string | No error |
| `run_constrained`/`run_constraints` present | `requirements.run_constrained: [scipy >=1.0]` | Zero components from that section — never in the returned tuple | No error |
| Unresolvable Jinja construct | `{{ version.replace('.', '_') }}` in a run dep | Degrades to `NAME_ONLY`+marked (best-effort name) or `RAW_MALFORMED` | Never raised as unparsable-manifest |
| Oversized/malformed line | line exceeds NFR-S5 byte cap | `UnparsableManifestError` | Report still emitted |
| Conda-only project + adjacent Python source | no `pyproject.toml`, `src/*.py` present | Front-door synthesized, deptry's DEP001/DEP002 findings surface | No error |
| Native pyproject.toml already present | `pyproject.toml` with `[project].dependencies` | Front-door still synthesized but deptry ignores `-rf` (native behavior byte-for-byte unchanged) | No error |
| Oracle: fixture recipe.yaml | common-case fixture, `rattler_build` importable | `extracted-names ⊇ rendered-names` | Assertion failure on real gap |
| Oracle: renderer unavailable | `rattler_build`/`conda_build` not importable | `pytest.skip` | Never blocks the suite |

</intent-contract>

## Code Map

- `src/pyforge/warden/extract/_identity.py` -- NEW: `_conda_component`, `_pypi_component`, `_raw_malformed`, `_resolve_conda_pypi_identity`, `TRUSTED_MATCH_CONFIDENCE` factored out of `extract/lockfiles.py` verbatim (behavior-identical) so all 6 extractors share one identity-resolution path.
- `src/pyforge/warden/extract/lockfiles.py` -- MODIFY: import the above from `extract/_identity.py` instead of defining them; existing 2.6 tests must stay green byte-for-byte.
- `src/pyforge/warden/extract/recipe_v1.py` -- NEW: `RecipeV1Extractor` (`recipe.yaml`) — `yaml.safe_load` + `context:` substitution.
- `src/pyforge/warden/extract/meta_v0.py` -- NEW: `MetaV0Extractor` (`meta.yaml`) — strip `{% set %}` lines, substitute, then `yaml.safe_load`.
- `src/pyforge/warden/extract/environment_yml.py` -- NEW: `EnvironmentYmlExtractor` (`environment.yml`) — direct `yaml.safe_load`, no template pass.
- `src/pyforge/warden/extract/pixi.py` -- NEW: `PixiTomlExtractor` (`pixi.toml`) — `tomllib`, base + feature/target tables.
- `src/pyforge/warden/discovery.py` -- MODIFY: add `RECIPE_YAML_KIND`, `META_YAML_KIND`, `ENVIRONMENT_YML_KIND`, `PIXI_TOML_KIND` constants, append to `_DISCOVERED_KINDS`.
- `src/pyforge/warden/routing.py` -- MODIFY: new static section-token routes for all 4 formats, including the 6 generic pixi.toml feature/target tokens.
- `src/pyforge/warden/extract/__init__.py` -- MODIFY: dispatch the 4 new kinds.
- `src/pyforge/warden/hygiene.py` -- MODIFY: add `_synthesize_deptry_frontdoor(components) -> SynthesizedInput`-shaped pure function mirroring `vuln._synthesize_requirements`.
- `src/pyforge/warden/engines.py` -- MODIFY: `DeptryEngine.run` synthesizes + writes the front-door temp file unconditionally, adds `--requirements-files <path>`, cleans up in `finally` (mirrors `OsvEngine.run`'s exact input-file idiom).
- `pixi.toml` (repo root) -- MODIFY: add `py-rattler-build >=0.68.0` + `conda-build >=25.3.1` to `[feature.pyforge-warden.dependencies]` (test-only oracle deps, matching the pins already used in `[feature.local-recipes.dependencies]`), re-resolve.
- `tests/fixtures/projects/{recipe_common,meta_common,environment_yml_common,pixi_toml_common}/` -- NEW: one common-case fixture per format.
- `tests/unit/test_recipe_v1_extractor.py`, `test_meta_v0_extractor.py`, `test_environment_yml_extractor.py`, `test_pixi_extractor.py` -- NEW: cover the I/O matrix per format.
- `tests/unit/test_discovery_extract_cli.py` -- MODIFY: discovery coverage for the 4 new kinds (present/absent/dangling-symlink/non-regular-file).
- `tests/unit/test_engines.py`, `tests/unit/test_hygiene.py` -- MODIFY: front-door synthesis + `DeptryEngine`'s `-rf` wiring, including the native-pyproject no-op regression row.
- `tests/conformance/test_extraction_oracle.py` -- NEW: recipe.yaml + meta.yaml vs `rattler_build`/`conda_build`, skip-if-unavailable, name-level superset assertion.

## Tasks & Acceptance

**Execution:**
- [x] `extract/_identity.py` -- factor identity-resolution builders out of `lockfiles.py` -- shared foundation for 6 extractors, avoids 4x duplication of trust-sensitive mapping logic.
- [x] `extract/recipe_v1.py` + `extract/meta_v0.py` -- Jinja-neutralize (context-capture + bare-substitution) + walk requirements/tests/outputs -- the two templated formats' core deliverable.
- [x] `extract/environment_yml.py` + `extract/pixi.py` -- direct-parse (no template pass) + feature/target table walk -- the two non-templated formats.
- [x] `discovery.py` + `routing.py` + `extract/__init__.py` -- wire the 4 new kinds through existing seams -- required for the CLI to reach the new extractors at all.
- [x] `hygiene.py` + `engines.py` -- deptry front-door synthesis + `-rf` wiring -- required for FR8's conda-side hygiene signal to exist.
- [x] `pixi.toml` -- add `py-rattler-build`/`conda-build` test-only deps, re-resolve -- required by the oracle AC. (`pixi.toml` edited; the re-resolve itself could NOT run in this sandbox — same UNRELATED `bmad-ui` local-channel issue Story 2.6 hit; verified instead via the root `local-recipes` env.)
- [x] fixtures (4 new dirs) + 4 new unit test files + discovery/engine test additions + `test_extraction_oracle.py` -- cover the I/O matrix + the oracle AC.

**Acceptance Criteria** *(from `epics.md`, preserved verbatim):*

**Given** a common-case `recipe.yaml`/`meta.yaml`/`environment.yml`/`pixi.toml`, **When** extracted, **Then** it is **parse-as-data, never rendered** — the extract module imports no execution primitive and no `jinja2` (S1 AST-denylist) — and its deps land in the inventory (**FR3**). **And** pixi extraction covers the `[feature.*]` and `[target.*]` tables (provenance-tagged) beyond the base sections. **And** `run_constrained:`/`run_constraints:` entries are **constraints, not dependencies** — excluded from vuln matching + SBOM counts. **And** the C0c socket-deny gate holds (extraction performs no egress). **And** with adjacent Python source present, deptry consumes the synthesized front-door so **hygiene findings surface for the conda-sourced project too**. **And** extraction is **line-bounded with a per-line byte cap + a total manifest-size cap**, and no compiled pattern carries nested unbounded quantifiers (NFR-S5).

**Given** the **differential-oracle**, **When** it runs on the fixture corpus, **Then** the non-rendering dep-set ⊇ the rattler-build/conda-build render (modulo name-only-marked), with 0 uncaught exceptions. **And** the oracle is **skip-if-renderer-unavailable** so 2.2 never hard-blocks on renderer provisioning.

## Spec Change Log

<!-- Append-only. Populated by step-04 during review loops. Do not modify or delete existing entries.
     Each entry records: what finding triggered the change, what was amended, what known-bad state
     the amendment avoids, and any KEEP instructions (what worked well and must survive re-derivation).
     Empty until the first bad_spec loopback. -->

No `bad_spec` loopback occurred during this story's review (all findings were `patch`/`defer`/`reject`) — this section stays empty.

## Review Triage Log

<!-- Append-only. Populated by step-04 on EVERY review pass, including loopbacks and blocked exits.
     Each entry records triage decision counts for intent_gap, bad_spec, patch, defer, and reject,
     with per-category severity breakdowns using low/medium/high, plus the findings addressed in
     that pass. Empty until the first review pass. -->

### 2026-07-16 — Review pass

- intent_gap: 0
- bad_spec: 0
- patch: 9 (high 5, medium 3, low 1)
- defer: 2 (high 0, medium 2, low 0)
- reject: 4 (high 0, medium 0, low 4)
- addressed_findings:
  - `[high]` `[patch]` Blind Hunter — `{# ... #}` Jinja comments crashed the WHOLE recipe.yaml/meta.yaml parse (`UnparsableManifestError`) instead of degrading per-entry. Fixed: `meta_v0.py` gained one unified non-anchored `_JINJA_SPAN_RE` tokenizer stripping `{% ... %}`/`{# ... #}` spans anywhere on a line; `recipe_v1.py` gained a new `strip_jinja_comments()` neutralize pass it previously lacked entirely. Regression fixtures/tests added; `meta_common` fixture's comment line verified green against the real `conda_build` oracle (a bare `{# #}` in `recipe.yaml` was excluded from the shared oracle fixture — real `rattler-build` itself rejects that construct upstream, unrelated to this fix — covered instead by a dedicated `tmp_path` regression test).
  - `[high]` `[patch]` Blind Hunter — `recipe_v1.py` ran NO neutralization pass at all before `yaml.safe_load`, so its own `_BARE_VAR_RE`'s optional-`$` detection of a bare (non-`$`-prefixed) `{{ VAR }}` crashed the whole document instead of degrading. Fixed: added `neutralize_bare_braces()` (ported from `meta_v0.py`'s equivalent), wired in before `yaml.safe_load`. Regression test added.
  - `[high]` `[patch]` Edge Case Hunter + Blind Hunter (same root cause, merged) — `meta_v0.py`'s statement-blanking regex was `^...$`-anchored, so two `{% set %}` tags sharing one line silently garbled the first's captured value and dropped the second, and any `{% set %}` sharing a line with trailing content reached `yaml.safe_load` raw (whole-manifest crash). Fixed by the same unified `_JINJA_SPAN_RE` tokenizer as the comment fix above (`re.sub`-based, not anchored). Regression test added: two `{% set %}` tags on one line, both variables correctly captured.
  - `[high]` `[patch]` Edge Case Hunter — `classify_conda_specifier('===1.2.3')` (triple-equals) returned a corrupted version `'=1.2.3'` (stray leading `=`) treated as a confident EXACT match, silently poisoning CVE/vuln-match data (verified live before and after the fix). Fixed in `_identity.py`: the `==` branch's exactness check now also requires the value not start with `=`, so 3+ leading equals falls through to the existing conservative `RANGE_ONLY` withhold instead of fabricating a version. Regression test added.
  - `[high]` `[patch]` Edge Case Hunter — `pixi.toml`'s `[pypi-dependencies]` bare (no-operator) version value (e.g. `requests = "2.31.0"`, pixi's own documented exact-pin shorthand) was concatenated with no operator (`f"{name}{specifier}"` → `"requests2.31.0"`), which `packaging.Requirement` silently misparsed as one bogus package with no version — the real `requests` dependency vanished from the inventory entirely (verified live before and after). Fixed in `pixi.py`'s `_pep508_synthetic_requirement`: prepends `==` when the specifier doesn't already start with a recognized PEP 508 comparison operator. Regression test added.
  - `[medium]` `[patch]` Blind Hunter — `DeptryEngine.run`'s new front-door synthesis computed `SynthesizedInput.excluded` (NFR-S6-unsafe components) but never consumed it, unlike `OsvEngine.run`'s parallel `unsafe_identity_finding` handling — an unsafe-identity component vanished from the hygiene axis with zero surfaced record. Fixed: added a hygiene-axis `unsafe_identity_finding` equivalent (deliberately duplicated rather than imported from `vuln.py`, matching this module's own already-stated rationale for duplicating the NFR-S6 token-safety guard rather than cross-importing a security-relevant helper), wired into every `DeptryEngine.run` return path. Regression test added.
  - `[medium]` `[patch]` Blind Hunter — `routing.py`'s `_ROUTES` table answer was discarded (called only as a "fail-loud if unregistered" gate, `# fail-loud gate`) in `pixi.py`'s and `environment_yml.py`'s conda/pypi table walkers; the actual `Ecosystem` was hardcoded by which builder function got called, not derived from the router's return value — no current wrong output (today's routes happen to align), but a future `_ROUTES` edit would silently fail to change behavior, defeating the routing seam's single-source-of-truth purpose (confirmed live: return value of `.route()` was never assigned). Fixed: both walkers now capture the router's return value and `assert` it matches the branch about to run, closing the silent-drift gap with a minimal diff (the component builders don't accept an `ecosystem` param, so threading it through was the larger option).
  - `[medium]` `[patch]` Blind Hunter — the "unconditional deptry front-door is a no-op for a native pyproject.toml" claim was only regression-tested via a fully-mocked `subprocess.run`, never against the real `deptry` binary's actual `-rf`-ignoring behavior (deptry is already a normal runtime dependency of this package, unlike the renderers). Fixed: added a real, unmocked `deptry`-invoking regression test asserting identical findings with/without the front-door flag present, matching this suite's existing hard-fail convention for a provisioned runtime tool (no skip guard).
  - `[low]` `[patch]` Blind Hunter — `lockfiles.py`'s `__all__` comment misattributed why `interfaces.py`'s backward-compat import keeps working (claimed `__all__` was the mechanism; it's actually the plain `from ._identity import (...)` re-import statement — `__all__`'s only real effect here is lint-suppression). Fixed: corrected the comment; `_resolve_conda_pypi_identity`'s re-export was kept per the finding's own "optional, only if confident nothing breaks" guidance.
  - `[low]` `[reject]` Blind Hunter — claimed the differential-oracle "has apparently never actually run" (both oracle tests reportedly skip). Empirically disproven: `pytest -v` against the `local-recipes` env (which has both renderers installed) shows both `test_recipe_v1_extraction_is_a_superset_of_the_rattler_build_render` and `test_meta_v0_extraction_is_a_superset_of_the_conda_build_render` genuinely PASS (not skip) — the reviewer evidently only exercised the dedicated `pyforge-warden` env, where the 2 skips are the already-disclosed, pre-existing lockfile-freshness gap (see defer entry below), not evidence the oracle never runs.
  - `[low]` `[reject]` Blind Hunter — claimed the oracle's `_names_from_matchspecs` tokenizer assumption "has not been exercised even once" because both oracle tests skip. Same root misunderstanding as above — disproven by the same live `local-recipes` run, where the tokenizer executed against real renderer output and the assertions passed.
  - `[low]` `[reject]` Blind Hunter — flagged `classify_conda_specifier` as having "format-dependent correctness" (a documented dead path for v1) as a forward-looking cross-format regression risk. No current defect; the code behaves correctly for all 4 formats today (confirmed by the full green suite) and the risk is already self-documented in the function's own docstring — speculative, not actionable now.
  - `[low]` `[reject]` Blind Hunter — flagged `environment_yml.py`'s nested `pip:` list (a non-string entry raises `UnparsableManifestError` for the whole manifest) as inconsistent with per-entry degradation elsewhere. Verified this directly mirrors `pyproject.py`'s own pre-existing, established precedent for exactly this shape (a declared list-of-strings field containing a non-string entry is a structural/type problem, not a content-level degeneracy) — not a novel inconsistency this story introduced.

### 2026-07-16 — Review pass (independent follow-up; Blind Hunter + Edge Case Hunter re-run on the full story diff)

- intent_gap: 0
- bad_spec: 0
- patch: 15 (high 6, medium 5, low 4)
- defer: 4 (medium 3, low 1)
- reject: 8 (low 8)
- addressed_findings:
  - `[high]` `[patch]` Both hunters (merged) — `~=` (compatible-release) was absent from the conda-matchspec operator grammar, so `numpy ~=1.20` returned the RANGE `'~=1.20'` as a confident EXACT version (C0 violation, poisons CVE matching; verified live), and the contiguous `numpy~=1.20` form additionally corrupted the NAME to `numpy~`. Fixed in `_identity.py`: `~=` added to `_CONDA_SPEC_RE`'s op alternation + the classifier's operator tuple (→ RANGE_ONLY withhold); `~` excluded from the name charset. Regression tests added.
  - `[high]` `[patch]` Both hunters (merged) — the classic v0 3-token `name version build` spec (`zlib 1.2.11 h470a237_3`) baked the whole `version build` pair into one corrupted EXACT version (which then also produced spurious `unsafe-identity` findings downstream), and `==1.20=py39` returned `'1.20=py39'` EXACT. Fixed via a positive `_EXACT_VERSION_RE` shape gate (conda's own version grammar — the generalization of the first pass's `===` fix, so ANY out-of-grammar candidate withholds instead of fabricating) + explicit version/build-pair recognition that yields the exact version part and drops the build string. Regression tests added.
  - `[high]` `[patch]` Edge Case Hunter — a conda-legal but PEP-440-illegal exact version (`numpy==1.20rc1x`) or PEP-508-illegal name (`pkg-`) on a verified-mapped component passed the charset-only NFR-S6 guard into the deptry front-door, and real deptry 0.25.x CRASHES on the first invalid requirements line (exit 1, no output file — verified live end-to-end), killing the ENTIRE hygiene axis for the scan. Fixed: `hygiene._synthesize_deptry_frontdoor` now validates every line against `packaging`'s own `Requirement` grammar (deptry's own parser) and excludes+surfaces failures exactly like charset failures. Regression tests added. (The parallel pre-existing `vuln.py` gap is a new defer entry.)
  - `[high]` `[patch]` Edge Case Hunter — the defensive brace-quoting in BOTH `meta_v0.py` and `recipe_v1.py` quoted to end-of-line, swallowing a trailing selector comment INTO the string, so `- {{ nv }}  # [linux]` produced the corrupted EXACT version `'# [linux]'` (verified live). Fixed: `_strip_trailing_yaml_comment` (after the expression's last `}}`) runs before quoting in both neutralize functions; the new shape gate independently backstops the classify layer. Regression tests added.
  - `[high]` `[patch]` Both hunters (merged) — `best_effort_name` kept the whole pre-marker prefix, so the canonical conda-forge templated pin `python >=${{ python_min }}` (variant variable — hits essentially every real noarch v1 recipe) degraded to a component literally named `'python >='`, unable to ever hit the conda→pypi map (verified live). Fixed: first whitespace-token only + trailing operator-debris strip (`numpy>=` → `numpy`); empty result stays RAW_MALFORMED. Unit + end-to-end regression tests added.
  - `[high]` `[patch]` Blind Hunter — `_parse_set_literal`'s first-char==last-char quote check captured a conditional EXPRESSION RHS (`{% set version = "1.0" if unix else "2.0" %}`, a common real meta.yaml pattern) as the corrupted "literal" `'1.0" if unix else "2.0'`, silently reported as a PARSED exact version (verified live). Fixed: any RHS whose interior contains the quote character is rejected (not a bare literal) → uses degrade per-entry.
  - `[medium]` `[patch]` Edge Case Hunter — conditional `{% set %}` branches (`{% if win %}...{% else %}...{% endif %}` re-assigning one name) collapsed last-wins, confidently reporting the wrong branch's value as PARSED. Fixed: a name `{% set %}`-assigned more than once is ambiguous — dropped from the captured context entirely; its uses degrade (never guess a branch). Regression tests added (single-set still resolves).
  - `[medium]` `[patch]` Blind Hunter — the unconditional `--requirements-files` front-door REPLACES (not merges with) deptry's own native default `requirements.txt` source (verified live against real deptry 0.25.1), so a conda-sourced scan with a sibling requirements.txt false-DEP001'd every pip-declared dep there; the module's "genuine no-op" docstring claim was overbroad (it holds only for pyproject-native scans). Fixed: a `requirements.txt` at the scan root is re-appended to the flag's comma-list (still always passing the synthesized file first); docstrings corrected; mocked argv tests + a real-deptry conformance test added.
  - `[medium]` `[patch]` Blind Hunter — `classify_conda_specifier`'s computed `WithholdReason` was discarded at every conda call site (all four extractors), so `RANGE_ONLY` was unreachable for conda components and a range-declared dep dishonestly reported `no-version`. Fixed: new keyword-only `no_version_reason` param on `_identity._conda_component` (default `NO_VERSION` — lockfiles.py's byte-identical pre-2.2 behavior preserved), threaded from the classifier at all four call sites. Regression tests added.
  - `[medium]` `[patch]` Both hunters (merged) — a `channel::` prefix (`conda-forge::numpy=1.20`, standard environment.yml syntax) stayed baked into the component name, guaranteeing a conda→pypi map miss for verified-mapped packages. Fixed in `split_conda_dep_string`: the channel-routing prefix is stripped before the name/spec split (channel itself is unmodeled — identity correctness wins). Regression tests added.
  - `[medium]` `[patch]` Edge Case Hunter — v0 `outputs[].test.requires` / v1 `outputs[].tests[]` were never walked (asymmetric with their top-level twins, which ARE walked), silently losing per-output test deps in multi-output recipes. Fixed: both `_walk_outputs` implementations now also walk their per-output test analog with indexed provenance (`outputs[0].test.requires` / `outputs[0].tests[0].requirements.run`). Regression tests added.
  - `[low]` `[patch]` Edge Case Hunter — an `environment.yml` `- pip:` key with a null value (a common authoring leftover) failed the WHOLE manifest as unparsable, discarding every conda dep along with it. Fixed: a null `pip:` node means "no pip deps" (an empty node is not structural corruption; any other wrong type still fails structurally). Regression test added.
  - `[low]` `[patch]` Edge Case Hunter — `split_conda_dep_string`'s "the pattern is total" `pragma: no cover` claim was false: an operator-leading, name-less spec (`==1.2.3`) took the "unreachable" fallback and fabricated a component NAMED `'==1.2.3'`. Fixed: regex non-match now returns `None` (unidentifiable → caller degrades to RAW_MALFORMED); false pragma removed; regression tests added.
  - `[low]` `[patch]` Both hunters (merged) — the first pass's Fix-7 route-assert was applied to only 2 of the 4 extractors; `recipe_v1.walk_requirements` (shared by meta_v0's requirements/outputs walks) and `meta_v0._walk_test` still discarded the router's answer. Fixed: both now assert the routed ecosystem is CONDA, matching `pixi.py`/`environment_yml.py`'s identical gates.
  - `[low]` `[patch]` Blind Hunter — `hygiene.py`'s duplication rationale ("avoid cross-module coupling") was inconsistent with its own `from .vuln import SynthesizedInput`. Fixed: docstring now scopes the duplication rationale to security-relevant GUARD logic and explicitly notes the inert carrier dataclass is shared by design.
  - `[reject x8, low]` (dropped silently, summarized for the record): the pixi.lock/oracle-skip finding (duplicate of this story's existing ledger entry — the oracle demonstrably passes for real in the `local-recipes` env, re-verified again this pass); bare-version exact-vs-fuzzy conda semantics (the spec's intent contract mandates the bare-token-is-concrete discipline); "the oracle can't catch extractor name corruption" (spec-scoped name-level/fixture-scale design — 2.3/5.2 own the ratchets; direct unit tests added instead); bare `assert` gates vanish under `python -O` (speculative execution mode; CI never runs optimized; consistent with the first pass's minimal-diff choice); a `{% set %}` RHS containing `%}` inside a string literal (pathological, fail-closed); pixi `[pypi-dependencies]` conda-style `=1.2.3` becoming a PEP 440 `===` pin (input pixi itself rejects; the manufactured pin equals the only sensible intent); an environment.yml dict entry with `pip` plus sibling keys dropping the siblings (undefined semantics, speculative shape); the front-door `write_text` `OSError` window losing `excluded_findings` (same unguarded window as this story's existing OSError ledger entry — the ledgered combined hardening subsumes it).

### 2026-07-16 — Review pass (second independent follow-up; fresh Blind Hunter + Edge Case Hunter re-run on the full story diff)

- intent_gap: 0
- bad_spec: 0
- patch: 9 (high 2, medium 4, low 3)
- defer: 4 (medium 2, low 2)
- reject: 1 (low 1)
- addressed_findings:
  - `[high]` `[patch]` Both hunters (merged) — numeric version literals mis-resolved against the real render in BOTH templated extractors, feeding a confidently-wrong exact version to CVE matching (the C0 corrupted-version class): v1's `context_map` `str()`-ed YAML-parsed floats (`context: {version: 1.20}` → `'1.2'` while the real rattler-build render preserves `==1.20` — verified live against the renderer), and v0's `_parse_set_literal` kept a numeric RHS's raw spelling (`{% set version = 2.10 %}` → `'2.10'` while jinja/conda-build renders `'2.1'` — verified live against real jinja2). Fixed divergently per format, each matching ITS renderer's semantics: v1 drops float-typed context values entirely (the source spelling is unrecoverable post-YAML; uses degrade to `NAME_ONLY`, integers still captured), v0 captures plain-decimal int/float RHS as `str(int(...))`/`str(float(...))` (jinja's own coercion — `'2.1'` IS the render), with exponents/`inf`/`nan`/underscores/leading-`+` rejected (jinja names or non-plain forms, never guessed). Regression tests both formats, unit + end-to-end.
  - `[high]` `[patch]` Edge Case Hunter — a tiny YAML anchors/aliases file ("billion laughs") passed `read_bounded_text`'s raw-byte NFR-S5 caps trivially, then amplified exponentially INSIDE `yaml.safe_load` (verified live: a 434-byte `environment.yml` drove ~628 MB RSS and an 86-million-char `str(entry)` component name; one more nesting level exhausts memory), defeating `_identity.py`'s own "can never hang or OOM the parser" guarantee. Fixed: new shared `_identity._StrictSafeLoader`/`yaml_safe_load_strict` (a RESTRICTION of SafeLoader — alias expansion refused, duplicate mapping keys rejected, anchor-definitions-without-use still legal; driven through the loader protocol because the AST-denylist meta-test rightly bans the generic `yaml.load` entry point) wired into all 3 YAML extractors, plus `truncate_for_name` bounding stringified parsed entries before they become `RAW_MALFORMED` names. `pixi.py` (tomllib) has no alias vector; `lockfiles.py`'s parallel pre-existing gap is a new defer entry.
  - `[medium]` `[patch]` Blind Hunter — the front-door's `--requirements-files` flag REPLACES deptry's requirements-source SETTING, which is `[tool.deptry].requirements_files` when config-declared, not always the literal `requirements.txt` the second pass's fix re-appended — so a conda-first project keeping pip deps at a configured path false-DEP001'd every dep it declares (reproduced live end-to-end: bare `deptry .` green, full warden pipeline red on the same tree). Fixed: `_deptry_requirements_sources` reads the scan root's `[tool.deptry].requirements_files` (string or list; malformed/unreadable config degrades to deptry's `requirements.txt` default) and re-appends THAT effective list; mocked argv tests + a real-deptry conformance test mirroring the reviewer's exact repro.
  - `[medium]` `[patch]` Blind Hunter — the classic v0 platform-conditional idiom that duplicates a key across `{% if %}`/`{% else %}` branches hit PyYAML's silent last-wins semantics after statement blanking: `winpkg` produced NO component at all — not `NAME_ONLY`, not `RAW_MALFORMED`, just gone (verified live), contradicting the module's own "kept, marked, never dropped silently" invariant (the second pass fixed the `{% set %}` re-assignment twin but missed the duplicate-KEY form). Fixed via the same strict loader: a duplicate mapping key now fails closed as a typed whole-manifest `UnparsableManifestError` (honest error, never silent loss; branch-UNION semantics stay Story 2.3's control-flow work). Regression tests: dup-key shape raises, same-list branch entries still union.
  - `[medium]` `[patch]` Blind Hunter — hygiene's new Fix-6 `unsafe_identity_finding` reused vuln's EXACT id family (`indeterminate:unsafe-identity:<pkg>@<ver>`), and `DefaultPolicy.evaluate`'s id-keyed engine-vs-engine dedupe (first registration wins) silently dropped the vulnerability-axis record whenever one component was excluded by BOTH front-doors (verified live by the reviewer through `DefaultPolicy.evaluate`) — destroying exactly the per-axis attribution the duplicated helpers exist to protect. Fixed on the NEW side only (`interfaces.py` stays untouched per the story's frozen-file gate): the hygiene reason segment is now the distinct `unsafe-identity-hygiene`, so both axes' exclusion records and rung drivers survive; `hygiene_rung` degrades the unknown code to `indeterminate` identically. Id assertions updated.
  - `[medium]` `[patch]` Edge Case Hunter — a valid bracket-form conda matchspec (`numpy[subdir=linux-64]`, `numpy[version='>=1.20']`) split at the bracket's INNER `=`, baking `numpy[subdir` into the component name as a confident `PARSED` row — a guaranteed conda→pypi map miss silently costing a real, `verified`-mapped package its vuln coverage (verified live). Fixed in `_CONDA_SPEC_RE`: the name now stops at `[` too; the bracket remainder lands in the specifier where the existing `_EXACT_VERSION_RE` shape gate withholds it conservatively (clean name, honest `RANGE_ONLY`, no fabricated version). Regression tests at both the split and end-to-end layers.
  - `[low]` `[patch]` Blind Hunter — the second pass's requirements.txt re-append check used `Path.is_file()`, which swallows every `OSError` — the exact anti-pattern `discovery.py`'s own module docstring bans, at the exact spot where a miss re-creates the false-DEP001 bug the fix targets (EACCES → file treated absent → every pip-declared dep red). Fixed inside `_deptry_requirements_sources`: stat-honest semantics — definitively-absent paths dropped (deptry crashes on a nonexistent `-rf` entry), AMBIGUOUS stat failures kept so deptry fails loudly into a typed error (parity with its native behavior on the same unreadable file), never a silent false-DEP001.
  - `[low]` `[patch]` Blind Hunter — `environment_yml.py`'s module docstring claimed "exactly one nested `{pip: [...]}` mapping entry" while the loop processes EVERY dict entry carrying a `pip` key — doc-as-contract drift inviting a future maintainer to assume dedupe/rejection semantics that don't exist. Fixed: docstring now records the every-entry-processed behavior explicitly.
  - `[low]` `[patch]` Blind Hunter — `best_effort_name` emitted impossible truncated names for templated-SUFFIX deps: `mypkg-data-${{ version }}` degraded to a component literally named `mypkg-data-` (no conda name ends in `-`; stripping further would fabricate a DIFFERENT package's identity). Fixed: a marker abutting the single pre-marker token with no operator debris between them means the NAME itself is templated → `None` → `RAW_MALFORMED`; operator-abutting (`numpy>=${{ v }}`) and whitespace-separated forms keep their clean names. Regression tests added.
  - `[low]` `[reject]` Blind Hunter — "the differential oracle is one-directional and name-level only, and the float-coercion finding proves the class it cannot catch." The concrete divergence is real and was fixed + unit-regression-tested above, but the oracle's name-level-only assertion is the intent contract's own explicit mandate ("never version equality" — the renderer variant-pins bare deps), the same design objection the second pass already rejected as spec-scoped; 2.3/5.2 own the oracle ratchets. Not re-litigated at the patch layer.

## Design Notes

**Why `context:`/`{% set %}` capture differs by format:** recipe.yaml v1's `context:` block is itself valid YAML — `${{ name }}` is just a string scalar, so `yaml.safe_load` the WHOLE document first, then string-substitute `${{ VAR }}` occurrences on the already-parsed structure's scalar values. meta.yaml v0's `{% set name = "x" %}` lines are NOT valid YAML — they must be regex-captured into a `dict[str, str]` and STRIPPED from the text before `yaml.safe_load` runs; then `{{ VAR }}` substitutes the same way. Any leftover unresolved `{{ }}`/`${{ }}` after substitution must never be handed to `yaml.safe_load` as-is (a bare `{{ }}` can be misparsed as YAML flow-mapping syntax) — quote it defensively or fall back to a raw-text name scrape for that one entry, degrading to `NAME_ONLY`/`RAW_MALFORMED`.

**Verified renderer APIs (live-tested against the `local-recipes` pixi env during spec research, not guessed):**
```python
# v1 (recipe.yaml) — rattler_build
from rattler_build import Stage0Recipe, VariantConfig
rendered = Stage0Recipe.from_yaml(text).render(VariantConfig.from_yaml("{}"))
rendered[0].recipe.requirements.to_dict()
# -> {'host': ['python', 'pip'], 'run': ['python', 'numpy >=1.20'], 'run_constraints': [...]}

# v0 (meta.yaml) — conda_build
from conda_build import api
metas = api.render(recipe_dir, finalize=False, bypass_env_check=True)
metas[0][0].get_value("requirements/run")  # -> ['python', 'numpy >=1.20']
```
Both were exercised live against throwaway fixtures; `conda_build`'s renderer variant-pins bare `python` to `python 3.14.*` (the host's own interpreter) — confirming the oracle assertion must be name-level, not version-equality.

**Why the deptry front-door is unconditional, not conditionally detected:** duplicating deptry's own "does a pyproject.toml with declared deps exist at cwd" sniffing logic in `DeptryEngine` would be a second, driftable source of truth. `deptry --help` confirms `-rf`/`--requirements-files` is silently ignored whenever deptry's own native detection succeeds — so always synthesizing + always passing the flag is strictly simpler and can never diverge from deptry's real behavior.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-warden pyforge-warden-test` — expected: pass (station policy verify command; reconciled 2026-08-30 after policy drifted from this spec's original declaration).

## Auto Run Result

Status: `done`

**Summary:** Implemented Story 2.2 end-to-end: 4 new parse-as-data extractors for conda/pixi source manifests (`recipe.yaml`, `meta.yaml`, `environment.yml`, `pixi.toml`), a shared identity-resolution module (`extract/_identity.py`) factored out of `extract/lockfiles.py`, discovery/routing/dispatch wiring, a deptry front-door synthesis giving conda-sourced projects real hygiene coverage, and a fixture-scale differential oracle validating extraction against real `rattler-build`/`conda-build` renders. A subsequent adversarial review pass (Blind Hunter + Edge Case Hunter, run in parallel) found and fixed 9 real defects — 5 of them HIGH severity, including two silent-data-corruption bugs — before the story closed.

**Files changed** (27 total; see the commit for the full list):
- `extract/_identity.py` (new) — shared conda/pypi component-builder + matchspec/PEP-508 parsing foundation for all 6 extractors.
- `extract/recipe_v1.py`, `extract/meta_v0.py`, `extract/environment_yml.py`, `extract/pixi.py` (new) — the 4 format extractors.
- `extract/lockfiles.py` (modified) — re-points to the factored-out identity builders; behavior unchanged.
- `discovery.py`, `routing.py`, `extract/__init__.py` (modified) — wire the 4 new manifest kinds through the existing seams.
- `hygiene.py`, `engines.py` (modified) — deptry front-door synthesis (`DeptryEngine.run` now unconditionally synthesizes+passes a `--requirements-files` temp file) + a hygiene-axis `unsafe_identity_finding` equivalent so NFR-S6-excluded components surface a finding instead of vanishing.
- `pixi.toml` (modified) — added `py-rattler-build`/`conda-build` as test-only oracle deps to `[feature.pyforge-warden.dependencies]`.
- 4 new fixture dirs (`tests/fixtures/projects/{recipe_common,meta_common,environment_yml_common,pixi_toml_common}/`) + 6 new/modified unit test files + `tests/conformance/test_extraction_oracle.py` (new) + a real-deptry regression test added to `tests/conformance/test_scan_harness.py`.

**Review findings breakdown:**
- 9 `patch` (5 high, 3 medium, 1 low) — all auto-fixed and verified. Highlights: whole-document parse crashes on Jinja `{# comments #}` and same-line multi-statement `{% set %}` tags (both recipe.yaml and meta.yaml); a corrupted-version bug where a conda `===X` specifier silently produced a mangled version string treated as a confident exact match; a silently-dropped PyPI dependency where a bare (no-operator) `pixi.toml` `[pypi-dependencies]` version got mis-concatenated into one bogus unversioned package name; unsurfaced NFR-S6 exclusions in the new deptry front-door; a routing seam whose return value was discarded rather than driving the actual ecosystem; and a front-door "no-op for native pyproject.toml" claim that was only mock-tested, now backed by a real-deptry regression test.
- 2 `defer` — appended to `deferred-work.md`: (1) `pixi.lock` wasn't regenerated for the 2 new pyforge-warden-env test deps, blocked by the same pre-existing `bmad-ui` sandboxed-worktree channel issue Story 2.6 already hit (needs a lockfile re-resolve outside this worktree at landing); (2) `DeptryEngine.run`'s new front-door temp-file write has an unguarded `OSError` window, but this is a REPLICATED pre-existing gap already present, unguarded, in `OsvEngine.run` — recommended as a combined hardening pass for both engines together, not scoped to this story.
- 4 `reject` — two were factually disproven by live verification (the reviewer claimed the differential oracle "never actually ran," but it demonstrably passes for real against `rattler_build`/`conda_build` in the `local-recipes` env — the reviewer had only checked the `pyforge-warden` env, where the 2 skips are the already-disclosed lockfile-freshness gap above); one was speculative/self-documented forward-compat risk with no current defect; one claimed an "inconsistency" that on inspection directly mirrors `pyproject.py`'s own pre-existing, established error-taxonomy precedent.

**Verification performed:**
- Full suite, `local-recipes` env (has both renderers installed): 836 passed (810 baseline + 26 new), including both oracle tests executing for real (not skipped) against live `rattler_build`/`conda_build` output.
- Dedicated env, `pixi run --frozen -e pyforge-warden pyforge-warden-test`: 834 passed, 2 skipped (the 2 renderer-oracle tests — expected, see the deferred `pixi.lock` item; the AC's own "skip-if-renderer-unavailable" behavior working as designed).
- Independently re-verified (not just trusted the implementing/patching subagents' self-reports) by directly re-running both test suites myself and live-reproducing the two most severe bug claims (`classify_conda_specifier('===1.2.3')` and `_pep508_synthetic_requirement('requests', '2.31.0')`) before and after the fix.
- `git diff --stat` for `verdict.py`, `interfaces.py`, `models.py`: empty, confirmed both after implementation and after the patch pass.
- LSP diagnostics surfaced during both the implementation and patch passes were spot-checked against the live file contents and the actual test run; every flagged item was a stale/false-positive snapshot (confirmed imports resolve, confirmed symbols are used) — not indicative of real defects.

**Residual risks:**
- The `pixi.lock` gap (deferred) means `pixi install --locked -e pyforge-warden` would currently reject this diff in a clean environment outside this sandboxed worktree until the lockfile is re-resolved — same known class of issue as Story 2.6, expected to be handled the same way at landing.
- Story 2.3 (full supported-construct matrix — `compiler()`/`stdlib()`/`pin_subpackage()`/selector-union) is NOT yet implemented; this story's extractors degrade those constructs gracefully (never crash) but don't yet handle them richly — by design, per the epics' own sequencing.
- The oracle covers only a fixture-scale common-case corpus; corpus-scale validation against the repo's ~1,950 real recipes is Story 5.2's job.

---

### Follow-up review pass (2026-07-16, independent — `followup_review_recommended` honored)

**Summary:** A second, independent adversarial pass (fresh Blind Hunter + Edge Case Hunter run in parallel over the full story diff, findings then independently re-verified live before triage) found and fixed **15 more real defects — 6 of them HIGH severity**, all in the follow-up-review-worthy area the first pass flagged: the conda version-exactness grammar was still accepting three corrupted-version families as confident EXACT matches (`~=` ranges, v0 `version build` pairs / `=`-embedded values, and selector comments baked in by the defensive brace-quoting); one conda-legal-but-PEP-440-illegal identity could crash real deptry and take the whole hygiene axis down; the canonical `python >=${{ python_min }}` shape degraded to a garbage component name on essentially every real noarch v1 recipe; and meta.yaml's `{% set %}` capture confidently mis-resolved conditional expressions and re-assigned branch variables.

**Files changed this pass** (15 — 7 source, 8 test):
- `extract/_identity.py` — `~=` operator + `_EXACT_VERSION_RE` positive shape gate + version/build-pair recognition + `channel::` prefix strip + name-less-spec degrade + `no_version_reason` threading param.
- `extract/meta_v0.py` — conditional-expression `{% set %}` RHS rejection; re-assigned-name ambiguity drop; trailing-comment strip before brace-quoting; Fix-7 route assert completed; `outputs[].test.requires` walked.
- `extract/recipe_v1.py` — trailing-comment strip before brace-quoting; `best_effort_name` first-token + operator-debris strip; Fix-7 route assert completed; `outputs[].tests[]` walked; withhold-reason threading.
- `extract/environment_yml.py` — null `- pip:` = no pip deps (not whole-manifest failure); withhold-reason threading.
- `extract/pixi.py` — withhold-reason threading.
- `hygiene.py` — `_is_valid_requirement_line` (`packaging.Requirement` grammar) gate on every synthesized front-door line; finding message generalized; duplication-rationale docstring corrected.
- `engines.py` — scan-root `requirements.txt` re-appended to `--requirements-files` (deptry's flag REPLACES its native default; verified live); docstrings corrected.
- Tests: `test_identity.py`, `test_meta_v0_extractor.py`, `test_recipe_v1_extractor.py`, `test_environment_yml_extractor.py`, `test_pixi_extractor.py`, `test_hygiene.py`, `test_engine_env_deptry.py`, `test_scan_harness.py` (incl. a new real-deptry requirements.txt-merge conformance test) — ~26 new regression tests.

**Findings breakdown:** 15 patch (6 high, 5 medium, 4 low) — all fixed + verified; 4 defer (new ledger entries only: multi-line Jinja tags → 2.3, deps_assessed accounting facet → 1.7, `environment.yaml` spelling → 1.9, `vuln.py`'s parallel PEP-440-validity gap); 8 reject (incl. two duplicates of this story's own existing ledger entries, left untouched per the orchestrator's instruction). 0 intent_gap, 0 bad_spec — the spec's discipline statements were clear; every defect was implementation-level. Full detail: the second `## Review Triage Log` entry.

**Verification performed:**
- Key claims independently re-reproduced live before patching (not trusted from the reviewer reports): `classify_conda_specifier("~=1.20")`/`("1.2.11 h470a237_3")`/`("==1.20=py39")`, `split_conda_dep_string("numpy~=1.20")`/`("==1.2.3")`/`("conda-forge::numpy=1.20")`, and the deptry `-rf` comma syntax via `deptry --help`.
- Dedicated env (`pixi run --frozen -e pyforge-warden pyforge-warden-test`): **860 passed, 2 skipped** (the 2 renderer-oracle skips — the same already-ledgered `pixi.lock` provisioning gap, unchanged).
- `local-recipes` env (both renderers + real deptry): **862 passed, 0 skipped** — both differential-oracle tests executed for real against live `rattler_build`/`conda_build` renders WITH the patched extractors, and the new real-deptry merge test exercised the real binary.
- `git diff` for `verdict.py`, `interfaces.py`, `models.py`: still empty; `extract/lockfiles.py` untouched this pass (the `no_version_reason` param defaults preserve 2.6's byte-identical behavior — its tests stayed green).

**Follow-up recommendation:** `true` again — this pass introduced genuinely new logic (the exactness shape gate, build-pair recognition, the requirements.txt merge, per-output test walks, the PEP-440 front-door gate) whose volume and severity (6 high) meet the same bar the first pass applied to itself; that new logic has not yet been independently reviewed.

---

### Second follow-up review pass (2026-07-16, independent — `followup_review_recommended` honored again)

**Summary:** A third, fully independent adversarial pass (fresh Blind Hunter + Edge Case Hunter in parallel over the complete story diff, with the key claims independently re-reproduced live before triage) found and fixed **9 more real defects — 2 HIGH**: a denial-of-service hole (a 434-byte YAML anchors/aliases file drove hundreds of MB of parser RSS straight past the NFR-S5 byte caps, violating the module's own stated guarantee) and one more corrupted-version family (numeric literals — v1 `context: {version: 1.20}` extracted as a confident exact `'1.2'` while the real rattler-build render preserves `1.20`; v0 `{% set version = 2.10 %}` extracted raw as `'2.10'` while the real jinja/conda-build render emits `'2.1'`), plus a config-declared `[tool.deptry].requirements_files` list the front-door flag still clobbered into false DEP001s (reproduced end-to-end against real deptry), a silent one-branch dependency loss on the classic v0 duplicated-key `{% if %}/{% else %}` idiom, a cross-axis finding-id collision that let the policy layer's id-keyed dedupe drop the vuln-axis record, and a bracket-matchspec name-corruption path.

**Files changed this pass** (13 — 6 source, 7 test):
- `extract/_identity.py` — `_StrictSafeLoader`/`yaml_safe_load_strict` (aliases refused + duplicate mapping keys rejected; a pure RESTRICTION of SafeLoader, driven through the loader protocol because the AST-denylist meta-test bans generic `yaml.load`); `truncate_for_name`; `[` added to the matchspec name-terminating charset.
- `extract/recipe_v1.py` — float context values dropped (uses degrade `NAME_ONLY`, ints kept); strict loader; `best_effort_name` returns `None` when the marker abuts the name token; bounded stringify for non-string entries.
- `extract/meta_v0.py` — numeric `{% set %}` RHS captured as jinja itself renders it (`str(int/float)`, plain-decimal shapes only); strict loader (duplicate-key branches now fail closed instead of silently dropping one).
- `extract/environment_yml.py` — strict loader; bounded stringify; "exactly one pip entry" docstring corrected to the real every-entry behavior.
- `hygiene.py` — the Fix-6 finding's reason segment renamed to the distinct `unsafe-identity-hygiene` so `DefaultPolicy`'s id-keyed dedupe can never drop one axis's record (`interfaces.py` untouched, per the frozen-file gate).
- `engines.py` — `_deptry_requirements_sources`: the re-append list is deptry's EFFECTIVE source list (`[tool.deptry].requirements_files` when declared, else the `requirements.txt` default), with stat-honest existence checks replacing the `is_file()` OSError-swallow.
- Tests: `test_identity.py`, `test_recipe_v1_extractor.py`, `test_meta_v0_extractor.py`, `test_environment_yml_extractor.py`, `test_hygiene.py`, `test_engine_env_deptry.py`, `test_scan_harness.py` (incl. a new real-deptry config-declared-requirements conformance test) — 23 new regression tests; 2 existing id assertions updated.

**Findings breakdown:** 9 patch (2 high, 4 medium, 3 low) — all fixed + verified; 4 defer (new ledger entries only: pixi `[host-dependencies]`/`[build-dependencies]` tables → future extraction story, pyproject-embedded `[tool.pixi.*]` manifests → 1.9, the `conda env export` `name=version=build` exactness decision → spec-level, and `lockfiles.py`'s parallel pre-existing alias-amplification gap → focused hardening pass); 1 reject (the oracle's name-level-only design — the intent contract's own explicit mandate, same objection the second pass already rejected; the concrete divergence it cited was fixed + unit-tested directly). 0 intent_gap, 0 bad_spec. Full detail: the third `## Review Triage Log` entry.

**Verification performed:**
- All six live-reproducible claims independently re-reproduced before patching (float context `{'version': '1.2'}`, meta ctx `'2.10'`, bracket split `('numpy[subdir', ...)`, dup-key last-wins, `best_effort_name` → `'mypkg-data-'`, alias amplification), and all re-probed fixed after.
- Dedicated env (`pixi run --frozen -e pyforge-warden pyforge-warden-test`): **883 passed, 2 skipped** (the same already-ledgered renderer-provisioning skips, unchanged) — including both new real-deptry conformance tests against the real binary.
- `local-recipes` env (both renderers): **885 passed, 0 skipped** — both differential-oracle tests executed for real against live `rattler_build`/`conda_build` renders WITH this pass's patched extractors.
- Frozen-file gate: `git diff` for `verdict.py`, `interfaces.py`, `models.py` empty; `extract/lockfiles.py` untouched (2.6 byte-frozen preserved — its strict-loader twin is a ledger entry, not a silent edit).

**Follow-up recommendation:** `true` — smaller than the second pass (9 vs 15 findings, 2 vs 6 high) but this pass again introduced genuinely new, security-adjacent logic that no independent reviewer has seen: a new YAML parse path (the strict loader) now in front of every YAML manifest, new config-file parsing feeding subprocess argv (`_deptry_requirements_sources`), and a finding-id-family change at the policy-dedupe seam. Same bar as before: new load-bearing logic ⇒ one more independent look.

## Criteria from v6 epics.md (Story 2.2)

As a **conda/pixi maintainer**,
I want my source manifests' common-case dependency set extracted without a resolved environment, validated against a real render,
So that I can scan my source recipe pre-build with confidence it isn't silently dropping deps.

**Acceptance Criteria:**

**Given** a common-case `recipe.yaml`/`meta.yaml`/`environment.yml`/`pixi.toml`, **When** extracted, **Then** it is **parse-as-data, never rendered** — the extract module imports no execution primitive and no `jinja2` (S1 AST-denylist) — and its deps land in the inventory (**FR3** — tagged 2026-07-12). **And** pixi extraction covers the `[feature.*]` and `[target.*]` tables (provenance-tagged) beyond the base sections. **And** `run_constrained:`/`run_constraints:` entries are **constraints, not dependencies** — excluded or ingested as `provenance: constraint` (out of vuln matching + SBOM counts), matching the shipped `scan_project` semantics (added 2026-07-12). **And** the C0c socket-deny gate holds (extraction performs no egress — explicit NFR-S2 AC). **And** with adjacent Python source present, deptry consumes the synthesized front-door so **hygiene findings surface for the conda-sourced project too** (FR8's conda half — was implicit). **And** extraction is **line-bounded with a per-line byte cap + a total manifest-size cap**, and no compiled pattern carries nested unbounded quantifiers (NFR-S5 — statically asserted).

**Given** the **differential-oracle**, **When** it runs on the fixture corpus, **Then** the non-rendering dep-set ⊇ the rattler-build/conda-build render (modulo name-only-marked), with 0 uncaught exceptions. **And** the oracle is **skip-if-renderer-unavailable** (fixture scale here; matured to corpus scale in 5.2) so 2.2 never hard-blocks on renderer provisioning.

## Covers (v7 ids)

Added 2026-12-18 by warden Story 39.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `WARDEN-REQ-3` (FR-3). The text above names them in their v6 form (`FRn`); the v7 trace reads these ids.
