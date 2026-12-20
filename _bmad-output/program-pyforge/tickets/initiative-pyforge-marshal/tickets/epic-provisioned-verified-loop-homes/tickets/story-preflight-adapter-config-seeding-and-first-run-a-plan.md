---
title: 'Story 1.7: Preflight, adapter config seeding, and first-run acknowledgement'
type: feature
ticket: 7
created: '2026-07-31'
status: done
baseline_revision: '6a8c6c0a521cad1d31f4fa58ab7fbb926589d956'
final_revision: 'ddb5e5727bff95eed8a55ad66704e4597cf277cd'
review_loop_iteration: 0
followup_review_recommended: false
context:
  - '{project-root}/_bmad-output/implementation-artifacts/epic-1-context.md'
warnings: ['oversized']
---

<intent-contract>

## Intent

**Problem:** `marshal init` (1.4/1.5) provisions a loop home but never proves it can actually RUN one: the harness binary might be missing, the configured adapter's CLI might not be on PATH, its gitignored config (MCP servers, hook settings) is absent from the fresh worktree, and nobody has confirmed the adapter's first-run trust dialog was ever answered -- discovered today only when an unattended session times out 90 minutes in.

**Approach:** A new `marshal preflight <slug>` command resolves the composed policy (S-1.3) and the configured adapter's declarative profile (via `adapters/harness_bmadloop.py`, AD-3/AD-19 -- the sole module permitted to invoke the `bmad-loop` binary or import its package), reports six presence/resolvability facts, copies the adapter's declared gitignored seed files into the home (real copies, never symlinks -- ports `bmad_loop.install.provision_worktree`'s own copy-when-absent semantics one layer up, from Marshal's loop home to the main checkout), and blocks on an unacknowledged adapter first-run requirement, recording acknowledgement in a new machine-scoped (not git-tracked) state file per AD-37's fourth write target.

## Boundaries & Constraints

**Always:**
- `marshal preflight <slug>` (mirrors `init`'s slug-argument convention) reports, in `data`: `harness_version`, `multiplexer` (`{backend, available}`), `adapter` (`{name, binary_present}`), `story_feed` (`{resolvable, error}`), `verify_commands` (per-command `{command, resolvable}`), `main_checked_out_once` (bool), `seed_files` (per-file `{path, status: copied|skipped|failed}`), `first_run_acknowledged` (bool). Every check populates `data` regardless of outcome; only a FAILING check also emits a registered finding.
- `effective` (the composed `EffectivePolicy` S-1.3's ACs require) is obtained by calling `policy.compose(project_slug=slug, project=<parsed TOML>, flags={})`, where `<parsed TOML>` comes from the SAME lookup `cli/config.py` already uses (`conventional_project_policy_path(slug)`, i.e. `planning-artifacts/marshal-policy.toml`) -- reused via import, never re-derived; preflight passes no flag layer (`--acknowledge` is not a policy field).
- The configured adapter's NAME is resolved by calling the existing pure `adapters.harness_bmadloop.render_policy_toml(effective)` (Story 1.10, unchanged) in-memory and reading `[adapter].name` from the parsed result -- never a second, independent guess at which adapter is configured. This does NOT write `.bmad-loop/policy.toml`; `marshal config --write-harness-policy` remains the only writer of that file (Story 1.10's own surface, untouched).
- Seed files and their first-run note come from `bmad_loop.adapters.profile.get_profile(name, project=home)` (packaged profile TOML, overlaid by the home's own `.bmad-loop/profiles/*.toml` if present) -- never a hard-coded per-adapter list (AD-19, FR-7). Harness presence/version, adapter-binary presence, and verify-command resolvability are all one generic `shutil.which`-backed primitive (`HarnessPort.binary_present`) -- no adapter-specific branching.
- Multiplexer backend availability and story-feed resolvability reuse the harness's OWN detection (`bmad_loop.adapters.multiplexer.get_multiplexer`/`bmad_loop.sprintstatus.load` respectively) rather than a parallel reimplementation (FR-52: one seam) -- both calls live in `adapters/harness_bmadloop.py` only.
- Seed-file copying is reconcile-then-act (AD-21): a file already present at the home's destination path is reported `skipped`, never overwritten -- an operator's local edit to a seeded file survives a re-run. Copies are REAL bytes (`shutil.copy2`), never symlinks, matching `bmad_loop.install.provision_worktree`'s own semantics for the identical class of gitignored config.
- The first-run acknowledgement is a single combined gate per adapter (first-run trust requirement + a Marshal-authored sustained-automation caveat, shown together): `marshal preflight <slug> --acknowledge <adapter-name>` records it (idempotent) in a NEW machine-scoped, gitignored JSON file (AD-37's fourth write target; default `~/.local/state/pyforge-marshal/adapter-acknowledgements.json`, overridable via `MARSHAL_STATE_HOME`) BEFORE the check runs in the same invocation, so one command can both acknowledge and pass. An adapter absent from that file is unacknowledged.
- `bmad-loop` becomes a declared runtime dependency of `pyforge-marshal` as of this story (`pyproject.toml`, range `>=0.9.0,<0.10` matching AD-3/Story 1.9's planned conda pin) -- `adapters/harness_bmadloop.py` now hard-imports it (lazily, inside the functions that need it) to read profiles/multiplexer/story-feed data per AD-19; `pyforge-deps-test` (already one of this project's own verify_commands) fails on an undeclared hard import, making this a correctness requirement, not a style choice. Update the stale `pyproject.toml` comment claiming "no runtime dependency on bmad-loop exists yet."
- `main` checked out twice reuses `VcsPort.list_worktrees` (Story 1.6): a violation if any worktree OTHER than the repo root itself has `branch == "main"`.
- Policy validation (S-1.3) runs as part of preflight: `policy.compose()`'s own `MRS-POLICY-*` findings merge into preflight's finding list and its own verdict tier -- reused, never reclassified.
- Every check must complete well inside NFR-14's 10s budget: presence/resolvability checks only (`shutil.which`, one `--version` subprocess call, one YAML parse) -- never launch the adapter CLI itself.
- New finding codes `MRS-PREFLIGHT-001..009`, all classify `Verdict.ERROR` (a real prerequisite check ran and failed -- same tier as `MRS-INIT-003/004/005`/`MRS-HOMES-*`, not "could not evaluate").

**Block If:** none -- every decision here (adapter-name resolution path, seed-copy semantics, ack persistence location, dependency declaration) ports an already-adjudicated convention (Story 1.10's render function, `bmad_loop.install`'s own copy semantics, AD-37's enumerated fourth write target, `pyforge-deps-test`'s existing rule) rather than requiring a new product decision.

**Never:**
- Never invoke the adapter CLI itself (only `shutil.which` presence + the harness's OWN `--version`) -- launching it could itself trigger the very first-run dialog this story exists to gate ahead of time.
- Never treat "harness version outside the declared `>=0.9.0,<0.10` range" as anything but blocking -- the range IS the boundary of supported; there is no reachable "outside range but non-major" input for a pre-1.0 pin to justify a second, non-blocking tier (a simplification from FR-57's "prominent warning vs. major mismatch" wording, recorded here since nothing narrower is falsifiable today).
- Never resolve "stories mode" (`--spec`/`[stories].source == "stories"`) story feeds -- Marshal's own policy composition has no field driving that mode; only the default `sprint-status.yaml` path is checked.
- No remediation beyond naming the gap (mirrors `marshal homes`): preflight never fixes a missing binary, never auto-answers a first-run dialog, and the `--acknowledge` flag records ONLY the operator's own explicit assertion, never an inferred one.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| Fully converged home, adapter already acknowledged | Harness + adapter binary on PATH, in-range version, tmux available, valid sprint-status.yaml, all verify commands resolvable, seed files already present, ack file has the adapter | Exit 0, all `data` fields report success, zero findings | n/a |
| Harness binary absent | `shutil.which("bmad-loop")` is `None` | Exit non-zero, `MRS-PREFLIGHT-001` | n/a |
| Harness version outside `>=0.9.0,<0.10` | `bmad-loop --version` reports e.g. `0.10.2` | Exit non-zero, `MRS-PREFLIGHT-002` naming both versions | n/a |
| Adapter binary absent | Configured adapter's `binary` (e.g. `claude`) not on PATH | Exit non-zero, `MRS-PREFLIGHT-004` naming the adapter and binary | n/a |
| Unacknowledged adapter, no `--acknowledge` given | Adapter absent from the ack state file | Exit non-zero, `MRS-PREFLIGHT-008` naming the adapter's first-run note + the sustained-automation caveat text | n/a |
| `--acknowledge claude` supplied this run | Same as above, plus the flag | Ack recorded first, `data.first_run_acknowledged = true`, that check passes this and every future run | n/a |
| Seed file already present | `.mcp.json` exists in the home | `data.seed_files` reports that entry `skipped`; no write | n/a |
| Seed file copy fails (unwritable home) | `fs.copy_file` raises `FsError` | Exit non-zero, `MRS-PREFLIGHT-009` naming the path | Command halts after reporting the failure |
| `main` checked out twice | A second worktree also has `branch == "main"` | Exit non-zero, `MRS-PREFLIGHT-007` naming both paths | n/a |
| Story feed missing/unparseable | No `sprint-status.yaml`, or invalid YAML shape | Exit non-zero, `MRS-PREFLIGHT-005` with the harness's own error text | n/a |
| Loop home not provisioned | `<loop-home-root>/<slug>` is not a directory | Exit non-zero, `MRS-PREFLIGHT-009` telling the operator to run `marshal init` first; no further checks run | n/a |

</intent-contract>

## Code Map

- `src/pyforge/marshal/ports/harness.py` -- NEW: `HarnessPort` Protocol (`binary_present`, `harness_version`, `multiplexer_backend_available`, `adapter_seed_files`, `adapter_first_run_note`, `story_feed_error`) -- pure shape, no `bmad_loop` import (mirrors `ports/vcs.py`/`ports/fs.py`)
- `src/pyforge/marshal/adapters/harness_bmadloop.py` -- EDIT: implement `HarnessPort` as `BmadLoopHarness`; new `_run(["bmad-loop", "--version"], ...)` subprocess helper (mirrors `vcs_git.py::_run`); lazy `import bmad_loop.adapters.profile` / `bmad_loop.adapters.multiplexer` / `bmad_loop.bmadconfig` / `bmad_loop.sprintstatus` inside the relevant methods (catch `ImportError`/their own error types, never let one escape raw); extend module docstring's "reserved for a later story" paragraph to record this story closing it
- `src/pyforge/marshal/ports/fs.py`, `adapters/fs_local.py` -- EDIT: add `copy_file(src, dst) -> None` (real-bytes copy via `shutil.copy2`, creates parent dirs, raises `FsError` on failure -- no exists-guard baked in, caller decides skip-vs-copy per AD-21)
- `src/pyforge/marshal/core/findings.py` -- EDIT: register `MRS-PREFLIGHT-001..009`, extend module docstring
- `src/pyforge/marshal/core/verdict.py` -- EDIT: classify all nine `Verdict.ERROR`, extend module docstring
- `src/pyforge/marshal/cli/init.py` -- EDIT: add `add_preflight_subparser`/`run_preflight` (mirrors `run_init`/`run_homes`'s DI-seam, now also taking `harness: HarnessPort | None`) plus per-check helpers; a module-level `_ack_state_path()`/`_read_acknowledged()`/`_write_acknowledged()` trio for the machine-scoped JSON file; imports `cli.config.conventional_project_policy_path`/`_read_project_policy` to source the project-policy TOML (no edit to `cli/config.py` itself); extend the module docstring's registry paragraph
- `src/pyforge/marshal/cli/main.py` -- EDIT: wire `init_cli.add_preflight_subparser(subparsers)`
- `src/pyforge/marshal/pyproject.toml` -- EDIT: add `"bmad-loop>=0.9.0,<0.10"` to `dependencies`; correct the stale "no runtime dependency on bmad-loop exists yet" comment
- `tests/unit/test_harness_policy_render.py` -- EXTEND (or a new `test_harness_bmadloop_preflight.py` alongside it): `BmadLoopHarness`'s five new methods against the real installed `bmad_loop` 0.9.0 (binary present/absent via `PATH` monkeypatch, version parse, a known profile's seed files/first-run note, a valid/invalid sprint-status fixture)
- `tests/unit/test_fs_local.py` -- EXTEND: `copy_file` (success, missing source, unwritable destination)
- `tests/unit/test_init.py` -- EXTEND: `FakeHarness` (implements `HarnessPort`) + CLI-layer tests for `run_preflight` covering every I/O-matrix row; `test_init_finding_codes_classify_as_documented`-style coverage gains the nine new codes
- `tests/meta/test_ad11_write_boundary.py` -- EXTEND: `run_preflight`'s writes are exactly the seed-file copies and the ack-state file (not zero, unlike `run_homes` -- update the meta-test's per-command write-target allowlist rather than asserting empty)
- `tests/meta/test_ad3_ad4_import_linter.py` -- verify still green: `ports/harness.py` must not appear as a `bmad_loop` importer
- `tests/integration/test_init_worktree.py` -- EXTEND: one real `marshal init` + `marshal preflight` end-to-end pass against a throwaway repo with the real harness on PATH

## Tasks & Acceptance

**Execution:**
- [x] `ports/harness.py` -- new `HarnessPort` Protocol -- the seam `cli/init.py` depends on
- [x] `adapters/harness_bmadloop.py` -- implement `BmadLoopHarness`, adapter-name resolution via `render_policy_toml`, lazy `bmad_loop` imports
- [x] `ports/fs.py`, `adapters/fs_local.py` -- add `copy_file`
- [x] `core/findings.py`, `core/verdict.py` -- register + classify `MRS-PREFLIGHT-001..009`
- [x] `cli/init.py` -- `add_preflight_subparser`/`run_preflight`, ack-state file helpers, all six report checks + seeding + first-run gate
- [x] `cli/main.py` -- wire the new subparser
- [x] `pyproject.toml` -- declare `bmad-loop` dependency, fix stale comment
- [x] `tests/unit/test_harness_policy_render.py` (or new file) -- cover the five new `HarnessPort` methods
- [x] `tests/unit/test_fs_local.py` -- cover `copy_file`
- [x] `tests/unit/test_init.py` -- cover the full I/O matrix at the CLI/envelope layer
- [x] `tests/meta/test_ad11_write_boundary.py` -- update the write-target allowlist for `run_preflight`
- [x] `tests/integration/test_init_worktree.py` -- one real end-to-end preflight pass

**Acceptance Criteria:**
- Given a provisioned loop home with the harness, adapter, tmux, story feed, and every verify command all resolvable, when `marshal preflight <slug>` runs, then it exits 0 and `data` reports every check as passing
- Given the configured adapter has not been acknowledged, when `marshal preflight <slug>` runs without `--acknowledge`, then it exits non-zero with `MRS-PREFLIGHT-008` naming the adapter's first-run note and the sustained-automation caveat
- Given the same state, when `marshal preflight <slug> --acknowledge <adapter>` runs, then the acknowledgement is recorded in the machine-scoped state file and that same invocation's first-run check passes
- Given any of harness-absent, harness-out-of-range, multiplexer-unavailable, adapter-binary-absent, story-feed-unresolvable, a verify command unresolvable, or `main` checked out twice, when `marshal preflight <slug>` runs, then it exits non-zero with the matching registered code naming the specific gap
- Given an adapter's seed file is already present in the home, when `marshal preflight <slug>` runs, then that file is reported `skipped` and its bytes are untouched
- Given an adapter's seed file is absent, when `marshal preflight <slug>` runs, then it is copied as real bytes (never a symlink) from the main checkout
- Given a composed policy with an unknown key or malformed value, when `marshal preflight <slug>` runs, then the corresponding `MRS-POLICY-*` finding appears in preflight's own finding list and verdict
- Given a fully converged home, when `marshal preflight <slug>` is timed, then it completes in under 10 seconds

## Spec Change Log

**2026-07-31, implementation.** Two discoveries during implementation, neither touching the intent-contract's Intent/Boundaries & Constraints/I/O matrix (both are Code Map / tooling-configuration level, recorded here for the next reader rather than reinterpreted silently):

1. **`HarnessPort` needed a seventh method, `adapter_binary`, beyond the Code Map's literal six (`binary_present`, `harness_version`, `multiplexer_backend_available`, `adapter_seed_files`, `adapter_first_run_note`, `story_feed_error`).** The intent-contract's own `data.adapter.binary_present` fact requires the adapter's REAL binary name -- and two of the six packaged profiles diverge from their adapter name (`antigravity` -> binary `agy`, `opencode-http` -> binary `opencode`). The Always bullet also pins `binary_present` as the ONE generic, adapter-blind presence primitive shared by the harness/adapter/verify-commands checks, so resolving the binary NAME needed its own seam rather than overloading `binary_present` with adapter-specific logic. `adapter_binary(name, project) -> str` closes this, symmetric with the two sibling profile-derived methods.
2. **The AD-3 import-linter contract (`pyproject.toml`) needed `allow_indirect_imports = true` added.** Its default (indirect chains checked) never mattered before this story, because `harness_bmadloop.py` carried zero real `import bmad_loop` statements until now (Story 1.10 only ever rendered a vendored template). The moment `BmadLoopHarness`'s methods added real, lazy `bmad_loop` imports, the PRE-EXISTING `cli.config -> harness_bmadloop` edge (Story 1.10's `write_policy_toml` wiring) became a transitive "cli imports bmad_loop" violation under strict checking, even though `cli.config`/`cli.init` never write that import themselves. AD-3's own wording ("only ... may invoke the harness binary, import its package") is about direct import authorship, not about calling into the seam's public API -- the whole point of having one -- so this flag makes the contract's enforcement match its stated intent (`cli`/`core`/`ports`/`supervisor` still may never themselves write `import bmad_loop`) rather than loosen it.

## Review Triage Log

### 2026-07-31 — Review pass
- intent_gap: 0
- bad_spec: 0
- patch: 6: (high 3, medium 3, low 0)
- defer: 1: (low 1)
- reject: 8: (low 8)
- addressed_findings:
  - `[high]` `[patch]` `run_preflight` never validated the `slug` argument's shape before joining it into filesystem paths, unlike `run_init`'s own pre-I/O `MRS-INIT-001` gate — both reviewers reproduced live that `../escaped-dir`/`/etc`-shaped slugs made `_home_path(slug)` resolve OUTSIDE `loop_home_root` entirely, and the seed-copy step then wrote real bytes there, violating AD-11's write-boundary invariant. Added a new pre-I/O gate reusing `core.policy._is_valid_project_slug` (the same shape check `run_init` already uses, whose charset excludes `/`), registered as a new code `MRS-PREFLIGHT-010` (`Verdict.UNEVALUABLE`, mirroring `MRS-INIT-001`'s own tier). Tests: `test_preflight_malformed_slug_rejected_before_any_io` (parametrized over `../escaped-dir`, `/etc`, `a/b`, `..`, `.`), asserting zero `FsPort`/`VcsPort`/`HarnessPort` calls.
  - `[high]` `[patch]` `HarnessPort.story_feed_error`'s documented "never raises" contract was false: `bmad_loop`'s own `bmadconfig.load_paths`/`sprintstatus.load` read their config/feed file via plain `Path.read_text(encoding="utf-8")` before their typed error handling begins, so a non-UTF-8 file raised `UnicodeDecodeError` RAW past this method straight through `run_preflight` into an unhandled crash (both reviewers reproduced live). Added `except (OSError, UnicodeDecodeError)` around both calls, returning the error text as documented. Tests: `test_story_feed_error_never_raises_when_bmad_config_is_not_utf8`, `test_story_feed_error_never_raises_when_sprint_status_is_not_utf8` — both confirmed to fail without the fix (verified by temporarily reverting it) and pass with it.
  - `[high]` `[patch]` The same gap as above, one seam over: `adapter_binary`/`adapter_seed_files`/`adapter_first_run_note` all route through `_get_profile` -> `bmad_loop.adapters.profile.get_profile`, which reads EVERY project-local `.bmad-loop/profiles/*.toml` overlay file (via `load_profiles`) before doing the name lookup — a corrupt overlay file raised `UnicodeDecodeError` RAW even when looking up an adapter the broken file never mentions. Added the same `except (OSError, UnicodeDecodeError)` to `_get_profile`, re-raised as `HarnessError` per this method's own documented contract. Test: `test_adapter_binary_raises_harness_error_not_raw_when_profile_overlay_is_not_utf8` (confirmed to fail without the fix).
  - `[medium]` `[patch]` When `--acknowledge <adapter>` was supplied and the persisting write (`_write_acknowledged`) failed with `FsError`, the in-memory `acknowledged` set was already unioned with the requested name BEFORE the write was attempted, so `data.first_run_acknowledged` still read `true` alongside the `MRS-PREFLIGHT-008` "cannot record acknowledgement" finding — a self-contradictory pair a consumer reading only the data field (not cross-referencing findings) could be misled by. Fixed by only committing the union to `acknowledged` in the write's success path (a local `candidate` variable, promoted only on success), so `is_acknowledged` reflects what is actually on disk. Test: `test_preflight_acknowledge_write_failure_does_not_report_acknowledged`.
  - `[medium]` `[patch]` `MARSHAL_STATE_HOME`'s relative-path override was not anchored to the CWD, unlike `BMAD_LOOP_HOME_ROOT`'s own explicit anchoring (with a code comment documenting the exact split-brain bug that anchoring avoids) — a relative override would resolve to a different absolute path on every invocation with a different CWD, so an acknowledgement would never appear to "stick." Mirrored `_loop_home_root`'s own anchoring exactly. Test: `test_ack_state_path_anchors_a_relative_marshal_state_home_to_cwd`.
  - `[medium]` `[patch]` The "main checked out once" block's two `fs.resolve_path` calls had no `try`/`except`, unlike the byte-identical pattern in this same file's `run_homes` sibling command, which wraps the equivalent calls in `except FsError`. A resolve failure (permission-denied ancestor, symlink loop) crashed `run_preflight` instead of yielding `MRS-PREFLIGHT-007`. Wrapped in `try`/`except FsError`, matching `run_homes`'s convention exactly. Test: `test_preflight_main_checked_out_once_resolve_path_failure_reports_finding`.
- deferred: 1 — the harness version range (`>=0.9.0,<0.10`) is now hardcoded independently in three places (`pyproject.toml`, `pixi.toml`, and `cli/init.py`'s own validation constants), with only the first two pair-checked by `test_manifest_sync.py`. Low severity (all three currently agree) but a real future-drift risk; fixing it is a design choice (derive from one string vs. extend the sync meta-test) rather than a one-line patch — logged to `deferred-work.md`.
- rejected as noise, unrealistic, or already tolerable by this codebase's own established precedent: a seed destination pre-occupied by a real, non-symlink DIRECTORY is reported "skipped" rather than a distinct failure (requires a hand-crafted precondition — something else must have created a directory exactly at the seed path first — and is self-revealing the moment the adapter actually runs against a missing config); a pre-existing DANGLING symlink at a seed destination would let `shutil.copy2` write through it rather than replace it (same class of hand-crafted precondition, and `Path.exists()`'s dangling-symlink-is-False behavior is itself already covered by this diff's own `test_exists_false_for_a_dangling_symlink`); `--acknowledge <adapter>` performs no validation that the name is a real, resolvable adapter (cosmetic — `MRS-PREFLIGHT-008` still correctly fires for the actual configured adapter every time); the machine-scoped ack-state file has no write-locking against two concurrent `marshal preflight --acknowledge` invocations (matches this package's own existing precedent — no other Marshal-owned state file in this package locks either, and the worst case is a lost single boolean flag, self-correcting on the next `--acknowledge` run); `adapter_binary`/`adapter_seed_files`/`adapter_first_run_note` each independently re-parse every profile TOML via three separate `_get_profile` calls for the one configured adapter (a pure performance nit, well inside NFR-14's 10s budget, confirmed by the existing `test_preflight_completes_well_under_ten_seconds`); `main_checked_out_once`'s naming/docstring overclaims "exactly once" when it only detects a SECOND checkout (matches the epics.md AC's own actual scope — "main is never checked out in a second tree" — a cosmetic precision nit, not a behavior gap); `MRS-PREFLIGHT-004` collapses three distinct root causes (adapter unresolvable, adapter binary absent, a `render_policy_toml` `ValueError`) under one code (matches `MRS-INIT-004`'s own already-adjudicated precedent of collapsing multiple op-failure causes under one code); `adapter_seed_files`/`adapter_first_run_note` silently default to `()`/`""` on `HarnessError` under the assumption they share root cause with a prior `adapter_binary` call to the same deterministic `_get_profile` (no realistic TOCTOU window within one process's single invocation).

### 2026-07-31 — Review pass (follow-up, second)
- intent_gap: 0
- bad_spec: 0
- patch: 9: (high 2, medium 4, low 3)
- defer: 0
- reject: 18: (low 18)
- addressed_findings:
  - `[high]` `[patch]` `story_feed_error`'s "never raises" contract had a second hole beyond the first pass's non-UTF-8 fix: `bmad_loop.bmadconfig.load_paths` calls `doc.get(...)` on whatever `yaml.safe_load` returned with no isinstance check, so a `_bmad/bmm/config.yaml` whose top level is a LIST or scalar (valid YAML, wrong shape) raised `AttributeError` RAW through `run_preflight` into an unhandled crash — confirmed live against the installed bmad_loop 0.9.0 (`'list' object has no attribute 'get'`). Added an `except (AttributeError, TypeError)` returning `"invalid bmad-config shape: ..."` (sprintstatus.load is shape-safe — it isinstance-checks its own doc, verified — so only this call needed the catch). Test: `test_story_feed_error_never_raises_when_bmad_config_top_level_is_a_list`.
  - `[high]` `[patch]` Same contract, profile seam: `_parse_profile` coerces overlay values with bare `float()`/`int()`/`.items()`, so a VALID-TOML overlay with a wrong-typed field (`usage_grace_s = "boom"`) raised `ValueError` RAW past `ProfileError` and `_get_profile`'s `(OSError, UnicodeDecodeError)` catch — even when querying an adapter the broken file never mentions (load_profiles parses every overlay first). Confirmed live (`could not convert string to float: 'boom'`). Extended the except tuple with `ValueError, TypeError, AttributeError`. Test: `test_adapter_binary_raises_harness_error_when_profile_overlay_field_is_wrong_typed`.
  - `[medium]` `[patch]` A rendered harness policy with no `[adapter].name` left `adapter_name` None with NO finding, so the adapter check, seeding, and the first-run gate all silently skipped and preflight could exit 0 having gated nothing — a fail-open on the story's core gate. Unreachable while the vendored template always emits the baseline name, but nothing guarded the template edit that would make it reachable. Added a fail-loud isinstance/empty guard emitting `MRS-PREFLIGHT-004`. Test: `test_preflight_adapter_name_missing_from_rendered_policy_fails_loud`.
  - `[medium]` `[patch]` `policy_path.is_file()` was unguarded: on the package's own 3.12 floor, pathlib raises `PermissionError` for an unreadable ancestor (3.13+ suppresses it — the exact class `fs_local.py` already backports, making this a deviation from the package's own discipline), crashing the whole command. Guarded with `except OSError → policy_present = True` so `_read_project_policy` converts the identical failure into its typed `MRS-POLICY-004` finding. Test: `test_preflight_policy_path_is_file_oserror_degrades_to_typed_finding`.
  - `[medium]` `[patch]` The Spec Change Log's `allow_indirect_imports = true` amendment removed the only AUTOMATED enforcement of the module docstring's headline promise (marshal config/init/homes keep working when bmad_loop is broken or absent) — nothing asserted the imports stay lazy, so a future top-level `import bmad_loop` would pass import-linter and brick every CLI command at import time. Added `test_harness_bmadloop_imports_bmad_loop_lazily_only` (AST check: no Import/ImportFrom naming bmad_loop in the module body's top level) to the AD-3 meta-test file.
  - `[medium]` `[patch]` `_VERSION_TIMEOUT_S` was `10.0` — the ENTIRE NFR-14 budget, directly contradicting its own adjacent comment ("no room for a generous timeout here"): a hung `bmad-loop --version` alone exhausted the budget before the other checks started. Reduced to `5.0` (a healthy argparse `action="version"` responds in milliseconds); comment now records the contradiction.
  - `[low]` `[patch]` `HarnessError`'s docstring named `MultiplexerError` as caught-and-re-raised while nothing caught it — `multiplexer_backend_available` trusted `detect_multiplexers`'s "never raises" docstring raw, so an upstream promise-break would leak a bmad_loop exception type exactly the way the module contract forbids. Added the catch (lazy-imported `MultiplexerError` → `HarnessError`), making the docstring true and the contract self-contained. Test: `test_multiplexer_backend_available_raises_harness_error_not_raw_on_multiplexer_error`.
  - `[low]` `[patch]` Docstring drift, three sites: `cli/init.py` claimed "Its own nine codes … through MRS-PREFLIGHT-009" for a command registering TEN (010 was added by the first review pass without updating the count); `core/findings.py` documented only one of 008's three conditions and two of 009's three; `harness_bmadloop.py`'s module docstring said "the two methods documented to never raise … `None`/`False`" when three methods never raise and `story_feed_error`'s sentinel is error TEXT. All three corrected to match the code.
  - `[low]` `[patch]` `MRS-PREFLIGHT-010` — the ONE preflight code with a special-cased verdict tier — was the one classification nothing asserted (`test_preflight_finding_codes_classify_as_documented` looped only 001–009). Added `assert classify("MRS-PREFLIGHT-010") == Verdict.UNEVALUABLE`.
- rejected (18, deduplicated across both reviewers) as spec-adjudicated, premise-false, or prior-pass precedent: the headline "seed-path traversal through profile overlays" claim (premise FALSE — verified `bmad_loop._parse_profile` rejects absolute/parent-ref `seed_files` entries via `is_absolute_path`/`has_parent_ref`, both cross-platform, before any path reaches Marshal); resolving the adapter from the re-render rather than the home's live `policy.toml` (spec-pinned Always bullet — the live file is a DERIVED artifact whose only writer is `marshal config`); "the configured adapter is an unconfigurable constant" (the spec's own Design Notes adjudicate exactly this); machine-scoped acknowledgement vs. the claude profile's per-project trust-dialog wording (spec Design Notes adjudicate machine scope per AD-37/FR-47); `--acknowledge` accepting arbitrary names and recording amid other failing checks (first-pass reject precedent + spec-pinned ack-before-check ordering); the lockless ack read-modify-write race (first-pass precedent); the `_ack_state_path` CWD-anchoring "non-fix" critique (the anchoring matches `_loop_home_root`'s adjudicated convention; a relative override resolving per-CWD is its documented semantics); `_version_tuple` accepting pre-releases at the floor (docstring-documented deliberate behavior, unreachable under this factory's pinned provisioning); the false "declares no first-run note" wording when the profile is unresolvable (first-pass class — the adjacent 004 names the real cause); verify-command resolvability heuristics (env-prefix tokens, CWD-relative paths, preflight-PATH≠loop-PATH — the spec pins the one generic `shutil.which` primitive); unit tests requiring the real installed harness (spec Code Map pins testing against the real bmad_loop 0.9.0, which the env now declares as a dependency); the integration test's <10s wall-clock assertion (it verifies the AC as written); the hardcoded `"main"` branch (spec-pinned rule wording); seeding/ack writes proceeding on red runs plus "failed" for never-attempted seed entries (spec-pinned design; the status enum is spec-pinned to `copied|skipped|failed`); the `bmad-loop` pyproject pin assuming pip-resolvability (spec-pinned declaration matching Story 1.9's conda pin); a dangling symlink at a seed destination writing through (first-pass precedent); a live symlink at a seed destination reported "skipped" (first-pass precedent); `copy_file` silently copying INTO a pre-existing directory destination (unreachable from `run_preflight` — the exists-guard skips first; first-pass directory-at-seed-path precedent); a corrupt ack file plus `--acknowledge` rewriting away previously recorded names (first-pass "self-correcting single-flag state" precedent — degrade direction is fail-closed).

## Design Notes

**Why adapter-name resolution goes through `render_policy_toml` rather than a new field.** Marshal's `EffectivePolicy` deliberately owns only 9 keys (Story 1.3); `[adapter].name` is not one of them -- today it is always the vendored template's baseline (`"claude"`), and the only code path that could ever diverge from that baseline is the SAME rendering function preflight now calls in-memory. Reusing it (rather than re-deriving "which adapter" from a second source) guarantees preflight and `marshal config --write-harness-policy` can never disagree about which adapter is configured.

**Why seed-file copies are real bytes, never symlinks.** `bmad_loop.install.provision_worktree` already established this exact semantics for the identical problem one layer down (bmad-loop's own per-story worktrees needing the main repo's gitignored MCP/CLI config) -- a symlinked `.claude/settings.json` would mean an edit inside the loop home silently mutates the main checkout's copy, the opposite of the isolation Epic 1 exists to guarantee.

**Why the first-run acknowledgement is machine-scoped, not per-loop-home.** The underlying fact -- "has the operator answered this adapter's trust dialog on this machine" -- is a property of the OPERATOR'S MACHINE and the ADAPTER, not of any one project's loop home (the same `claude`/`codex` binary is shared across every home). AD-37 already enumerates exactly one further write target beyond the loop home / Tier-3 store / promotion targets for this class of fact ("a single declared machine-scoped path... raw, per-host, per-adapter observations"); recording the acknowledgement there means acknowledging `claude` once covers every project's loop home, matching FR-47's "presented once per adapter" (not "once per home").

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` — expected: pass (station policy verify command; reconciled 2026-08-30 after policy drifted from this spec's original declaration).
- `pixi run --frozen -e pyforge-ci pyforge-deps-test` — expected: pass (station policy verify command; reconciled 2026-08-30 after policy drifted from this spec's original declaration).

## Auto Run Result

**Status:** done (follow-up review pass, 2026-07-31 — invoked on the `done` spec per its `followup_review_recommended: true`).

**Summary of implemented change:** This pass made no functional changes to the preflight feature's happy path — it hardened the error contracts the first pass established. Two reviewers (adversarial + edge-case) ran against the full Story 1.7 diff; 27 deduplicated findings triaged to 9 patches (2 high, 4 medium, 3 low), 0 intent gaps, 0 bad-spec loopbacks, 0 deferred, 18 rejected (spec-adjudicated, premise-false, or first-pass precedent — full disposition in the second Review Triage Log entry).

**Files changed (commit `ddb5e57`):**
- `adapters/harness_bmadloop.py` — two new exception catches closing raw-escape holes in `story_feed_error` (non-mapping config.yaml → `AttributeError`) and `_get_profile` (wrong-typed overlay field → `ValueError`/`TypeError`/`AttributeError`); `MultiplexerError` now actually caught as the `HarnessError` docstring always claimed; `_VERSION_TIMEOUT_S` 10.0 → 5.0; module docstring's never-raise inventory corrected.
- `cli/init.py` — fail-loud `MRS-PREFLIGHT-004` when the rendered policy declares no `[adapter].name` (was silently fail-open on the first-run gate); `policy_path.is_file()` guarded for the 3.12 floor's `PermissionError`; module docstring now counts ten codes.
- `core/findings.py` — 008's and 009's full condition sets documented.
- `tests/`: 6 new tests + 1 extended assertion across `test_harness_bmadloop_preflight.py`, `test_init.py`, and a new lazy-import AST meta-test in `test_ad3_ad4_import_linter.py`.

**Review findings breakdown:** 9 patched (all applied this pass), 0 deferred, 18 rejected. The deferred-work ledger was not touched (no new defers; existing entries untouched per the orchestrator's instruction).

**Verification:** `pyforge-marshal-test` 694 passed (687 before this pass); `pyforge-marshal-test-slow` 5 passed. Both high-severity raw-exception paths were proven live against the installed bmad_loop 0.9.0 before fixing (reproduced `AttributeError: 'list' object has no attribute 'get'` from `load_paths` and `ValueError: could not convert string to float: 'boom'` from `get_profile`), so the new tests demonstrably fail without the fixes. `pyforge-deps-test` was not re-run: this pass added no imports and changed no dependency declarations.

**Follow-up review recommendation:** false — every patch is a narrow, additive, error-path-only guard (except-clause extensions, a fail-loud check, a timeout constant, docstring corrections), each independently proven by a test; no API, happy-path, or design surface moved.

**Residual risks:** the harness version range remains triplicated (first pass's open deferred-work entry — unchanged); `bmad_loop`'s own parsing may grow new raw-exception paths in future versions, but the `>=0.9.0,<0.10` pin bounds that exposure and the never-raise tests now cover the known classes.

## Criteria from v6 epics.md (Story 1.7)

As the operator,
I want to be told a run cannot start *before* I launch it,
So that I never discover a missing prerequisite at minute 90.

**Type:** feature • **Effort:** M • **Deps:** S-1.3, S-1.4 • **FR/AD:** FR-5, FR-7, FR-47; AD-19
**Surface:** `cli/init.py`, `adapters/harness_bmadloop.py`, `ports/harness.py`

**Acceptance Criteria:**

**Given** a provisioned loop home
**When** preflight runs
**Then** it reports harness presence and version, multiplexer backend availability, adapter binary presence, story-feed resolvability and parseability, verify-command resolvability, and that `main` is not checked out twice
**And** each configured adapter's declared seed files are present in the home afterwards, sourced from the harness profile and composed policy — **not** from a hard-coded list (AD-19, FR-7)
**And** each adapter's declared first-run requirement is surfaced as an explicit required human action, and an unacknowledged adapter is a **blocking** finding — because an unanswered first-run dialog is indistinguishable from a session timeout (FR-47)
**And** a sustained-automation caveat is presented once per adapter and the acknowledgement recorded
**And** any blocking finding exits non-zero and names itself; policy validation (S-1.3) runs as part of preflight
**And** preflight completes in under 10 seconds on a warm checkout (NFR-14)

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-REQ-5` (FR-5), `MARSHL-REQ-7` (FR-7) and `MARSHL-REQ-76` (FR-47). Restored: `MARSHL-REQ-5` from `archive-v6/epics.md` line 346 (Story 1.7's `**FR/AD:**` line: `FR-5`); `MARSHL-REQ-7` from `archive-v6/epics.md` line 346 (Story 1.7's `**FR/AD:**` line: `FR-7`); `MARSHL-REQ-76` from `archive-v6/epics.md` line 346 (Story 1.7's `**FR/AD:**` line: `FR-47`).
