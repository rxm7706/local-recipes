---
title: 'Story 1.3: Layered policy composition with provenance and validation'
type: feature
ticket: 3
created: '2026-07-30'
status: done
review_loop_iteration: 0
followup_review_recommended: true
baseline_revision: '40df450070f32c964fccd7e59c4d5369896e7f29'
final_revision: '43ddcd6981e5f69f20f3545b213a735583f3490b'
context:
  - '{project-root}/_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/architecture-pyforge-marshal-2026-07-25/architecture-pyforge-marshal-2026-07-25.md'
  - '{project-root}/_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md'
warnings: ['oversized']
---

<intent-contract>

## Intent

**Problem:** Today one hand-edited `.bmad-loop/policy.toml` conflates repo-wide policy with per-project settings and per-story model tiering (the "HARD-STORY BATCH PROCEDURE" comment block), so switching projects or escalating a model tier means editing a shared tracked file — the F-1 cross-project bleed. Nothing yet composes Marshal's *own* effective policy with per-field provenance, so `EffectivePolicy` doesn't exist for Story 1.10 to render from.

**Approach:** Add `core/policy.py`: a bounded, closed 9-key policy vocabulary (traceable to FR-49/50/51/53/54) composed `defaults -> project -> flags`, last wins, pure; every field wrapped in a `PolicyField{value, layer, raw_source}`; static fields as public attributes, seed fields reachable only via `EffectivePolicy.seed_view()` (AD-26/F-8); a deterministic `content_hash` (AD-35's naming primitive); FR-53 shape/range validation emitting registered findings; a secret-redaction mechanism. `cli/config.py` wires `marshal config` (FR-54) as the package's first real subcommand.

## Boundaries & Constraints

**Always:**
- `core/policy.py` stays pure (AD-4): `compose(*, project_slug: str, project: Mapping, flags: Mapping) -> tuple[EffectivePolicy, tuple[Finding, ...]]` takes already-parsed layer mappings; it never reads a file or an env var. File I/O and `BMAD_ACTIVE_PROJECT` resolution live in `cli/config.py` (the CLI boundary) — AD-2's one sanctioned env var.
- Precedence fixed: Marshal defaults -> project -> flags, last wins, no fourth layer, no per-key reordering (AD-16). `compose()` is pure: identical inputs produce a byte-identical `content_hash`.
- Exactly 9 fields, closed set. **Static** (public `EffectivePolicy` attributes): `verify_commands`, `worktree_seed_paths`, `merge_subject_template`, `model_tier_map`. **Seed** (epics.md's own named examples — "frozen surfaces, gate mode, attempt counts"): `gate_mode`, `frozen_surfaces`, `max_dev_attempts`, `max_review_cycles`, `max_followup_reviews`. Seed fields live ONLY in a private `_seed: Mapping[str, PolicyField]`; `seed_view()` is the sole whitelisted accessor (AD-26, closing F-8: it is what lets `marshal config`/FR-54 and FR-53 validation range over every key without contradicting "reading a seed field outside the fold fails a meta-test").
- `worktree_seed_paths` is GENERATED, never literal (FR-50): `compose()` derives the base two paths from `project_slug` (`_bmad-output/projects/<slug>/implementation-artifacts`, `_bmad/custom/.active-project`) and appends any extra paths the project layer declares. Its winning layer is `"project"` only if the project layer contributed an extra path, else `"default"`.
- FR-53 validation is shape/range only (not filesystem/PATH resolution — FR-53 itself assigns that to preflight, Story 1.7): unknown top-level key in the project/flags layer -> `MRS-POLICY-001`; a non-string `verify_commands` entry, a `model_tier_map` stage name outside `{dev, review, triage}`, or a non-string model name -> `MRS-POLICY-002`; `gate_mode` outside `{none, per-epic, per-story-spec-approval}` or a negative/non-int attempt-count -> `MRS-POLICY-003`. All three classify `Verdict.UNEVALUABLE` (mirrors Story 1.2's `MRS-IDENT-*` reasoning: Marshal cannot determine operator intent, not that a gate failed). `compose()` never raises on malformed input — same "reported, not raised" convention as `resolve_feed`: an unknown key is excluded from composition (no field to fall back on); a known field with an out-of-range/malformed value falls back to Marshal's default value for that field. Either way, one `Finding` names the layer that introduced the problem.
- `content_hash` (a `sha256` hex digest over a canonical sorted-key JSON serialization of every field's value, static and seed) is `EffectivePolicy`'s AD-35 naming primitive. `cli/config.py` (the I/O boundary; `core/policy.py` stays pure) provides `materialize(policy, target_dir) -> Path`: writes `<target_dir>/policy-<content_hash>.json` via write-to-temp-then-`os.replace` and is a no-op if that exact path already exists — content-addressing makes write-once correct by construction, since an identical hash can only carry identical content. `target_dir` is caller-supplied (any directory), not a resolved "loop home" path — that resolution, the per-home `current` pointer file, and the "refuses when a live run holds an older hash" check all need the loop home (Story 1.4) and the run journal (Epic 3), neither of which exists yet.
- `marshal config` (`cli/config.py`, wired as `main.py`'s first subcommand): composes defaults + an optional `--project-policy PATH` TOML file (`tomllib`, read at the CLI boundary) + repeatable `--set KEY=VALUE` flags, resolves `project_slug` from `--project` or `BMAD_ACTIVE_PROJECT`, and prints every field (key, effective value, winning layer) via `seed_view()` + the static attributes, through the `Envelope` (AD-14), redacting any secret-shaped field. An optional `--materialize DIR` flag calls `materialize()` and reports the written (or already-present) path — giving the write-once mechanism a real caller rather than dead code.
- Secret redaction: a `SECRET_KEY_SUFFIXES` frozenset (`_TOKEN`, `_KEY`, `_SECRET`, `_PASSWORD`, case-insensitive suffix match against the field name) renders a fixed sentinel instead of the value. None of the 9 real fields match today; the mechanism is proven via a synthetic fixture, mirroring `findings.py`/`verdict.py`'s own "empty registry, mechanism proven via injected synthetic entries" precedent.
- `schemas/policy.json` mirrors `envelope.v1.json`'s style (draft 2020-12, `additionalProperties: false`, per-field `description`) and documents the 9-key closed shape plus the `{value, layer, raw_source}` `PolicyField` shape.
- `MRS-POLICY-001/002/003` are added to `findings.REGISTERED_CODES` and classified `Verdict.UNEVALUABLE` in `verdict._CLASSIFY_TABLE` — the registry's third real registrations (after Story 1.2's two), append-only.
- A meta-test (`tests/meta/test_ad26_seed_field_access_guard.py`, mirroring the AD-23 guard's AST-scan technique) fails the build if any module other than `core/policy.py` accesses the private `_seed` attribute directly instead of through `seed_view()`; a synthetic-violation fixture proves the detector fires (non-vacuous, matching every prior meta-test's convention).

**Block If:** None identified.

**Never:**
- Do not resolve an actual loop-home path, implement the per-home `current` pointer file, or the "refuses when a live run holds an older hash" check — those need the loop home (Story 1.4) and the run journal (Epic 3), neither of which exists yet. `materialize()` only writes a content-addressed file into a caller-supplied directory; deciding WHICH directory is a loop home is Story 1.4's job.
- Do not implement `shutil.which`/PATH-existence or any environmental resolvability check for `verify_commands` — FR-53's own text assigns that to preflight (FR-5, Story 1.7); this story validates shape only.
- Do not model the full `.bmad-loop/policy.toml` key surface (`mode`, `notify`, `review`, per-stage adapter models, `sweep`, `cleanup`, `scm`, `plugins`, `tui`, …) — that mapping is Story 1.10's rendering concern. This story defines Marshal's own bounded 9-key vocabulary, not a mirror of the harness's file.
- Do not implement AD-27's `policy_surface ∩ spec_surface` per-epic writable-surface allowlist — a separate, still-open planning gap (review finding F-18, unresolved) belonging to Epic 2's `core/gate` (Story 2.3, `Deps: S-1.2, S-2.2`). `frozen_surfaces` here is only the seed-tagged initial frozen SET epics.md names, not that allowlist.
- Do not import `core/identity.py` from `core/policy.py` or validate `merge_subject_template`'s placeholder shape — validate its TYPE only (non-empty `str`); template-shape conformance is `core/identity.py`'s own concern at the point a future story (4.3) actually calls `render_merge_subject`/`parse_merge_subject` with it. Matches the epics.md-declared `Deps: S-1.1` (no `S-1.2` dependency).
- Do not resolve a story's difficulty class or look up its per-stage model from `model_tier_map` — validated shape only; consuming it against a real story is a later story's surface (Epic 3/4).
- Do not support `--set` for the three list/mapping-typed fields (`verify_commands`, `worktree_seed_paths` extras, `model_tier_map`) — the flags layer overrides scalar fields only (`gate_mode`, `merge_subject_template`, the three attempt counts); list/mapping values come from the defaults/project TOML layers only.
- Do not invent a real secret key today — no chosen field is secret-shaped; the redaction mechanism is proven synthetically only, matching Story 1.1's `REGISTERED_CODES = frozenset()` precedent.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| All defaults | `project={}`, `flags={}`, `slug="acme"` | every field `layer="default"` | none |
| Project overrides one key | `project={"gate_mode": "none"}` | `gate_mode.value=="none"`, `layer=="project"`; every other field still `"default"` | none |
| Flag wins over project | `project={"gate_mode":"none"}`, `flags={"gate_mode":"per-epic"}` | `gate_mode.value=="per-epic"`, `layer=="flag"` | none |
| Unknown project key | `project={"bogus_key": 1}` | key ignored in the composed policy | one `MRS-POLICY-001` `Finding` naming `layer="project"` |
| Malformed `gate_mode` | `flags={"gate_mode": "yolo"}` | falls back to the Marshal default | one `MRS-POLICY-003` `Finding` naming `layer="flag"` |
| Negative attempt count | `project={"max_dev_attempts": -1}` | falls back to the Marshal default | one `MRS-POLICY-003` `Finding` naming `layer="project"` |
| `worktree_seed_paths` generation | `slug="acme"`, `project={}` | `("_bmad-output/projects/acme/implementation-artifacts", "_bmad/custom/.active-project")` | none |
| Determinism | `compose()` called twice, identical inputs | identical `EffectivePolicy.content_hash` both times | none |
| `seed_view()` | any composed `EffectivePolicy` | returns all 5 seed-tagged `PolicyField`s; none reachable as a public dataclass attribute | none |
| Secret redaction | a synthetic field name ending `_TOKEN` (test-only fixture) | `marshal config` output shows the sentinel, never the raw value | none |
| `materialize()` first call | empty `target_dir`, a composed `EffectivePolicy` | writes `<target_dir>/policy-<hash>.json`; returns that path | none |
| `materialize()` repeated call | same `target_dir` and `EffectivePolicy` as above | no-op (file already exists, byte-identical content); returns the same path, mtime unchanged | none |

</intent-contract>

## Code Map

- `src/pyforge/marshal/core/policy.py` -- NEW: `PolicyLayer`, `PolicyField`, `EffectivePolicy`, `compose()`, `seed_view()`, `content_hash`, redaction (pure -- no `materialize()` here, see `cli/config.py`)
- `src/pyforge/marshal/core/findings.py` -- add `MRS-POLICY-001/002/003`
- `src/pyforge/marshal/core/verdict.py` -- add 3 `_CLASSIFY_TABLE` entries -> `Verdict.UNEVALUABLE`
- `src/pyforge/marshal/cli/config.py` -- NEW: `marshal config` subcommand (composes + renders through the envelope) plus `materialize()`, the write-once file helper (I/O boundary; not in `core/`)
- `src/pyforge/marshal/cli/main.py` -- convert the flat `--version`/`--help` parser to a subparser tree; wire `config`
- `src/pyforge/marshal/schemas/policy.json` -- NEW, mirrors `envelope.v1.json`'s style
- `tests/unit/test_policy.py` -- NEW: composition, provenance, validation, determinism, redaction, `seed_view()`
- `tests/unit/test_cli.py` -- extend for the new `config` subcommand
- `tests/meta/test_ad26_seed_field_access_guard.py` -- NEW: AST-scan guard, mirrors `test_ad23_inline_key_format_guard.py`'s technique
- `tests/unit/test_findings.py` -- extend `REGISTERED_CODES` assertion to include the 3 new codes
- `tests/meta/test_ad23_inline_key_format_guard.py` -- READ-ONLY style reference for the new meta-test

## Tasks & Acceptance

**Execution:**
- [x] `src/pyforge/marshal/core/policy.py` -- `PolicyLayer(StrEnum)` (`DEFAULT`/`PROJECT`/`FLAG`); `PolicyField` (frozen, `value`/`layer`/`raw_source`, `__post_init__` coerces `layer`); `DEFAULT_POLICY` module constant (the 9-key defaults); `compose(*, project_slug, project, flags) -> tuple[EffectivePolicy, tuple[Finding,...]]`; `EffectivePolicy` (frozen, 4 public static `PolicyField` attributes + private `_seed` mapping, `content_hash` property, `seed_view()`); `SECRET_KEY_SUFFIXES` + a redaction helper -- the whole AD-10/16/26/35 surface
- [x] `src/pyforge/marshal/core/findings.py` -- add `"MRS-POLICY-001"`, `"MRS-POLICY-002"`, `"MRS-POLICY-003"` to `REGISTERED_CODES`
- [x] `src/pyforge/marshal/core/verdict.py` -- add all 3 codes to `_CLASSIFY_TABLE` -> `Verdict.UNEVALUABLE`
- [x] `src/pyforge/marshal/cli/main.py` -- add `add_subparsers(dest="command")`; `--version`/`--help` keep working with no subcommand; dispatch to `cli/config.py` on `config`
- [x] `src/pyforge/marshal/cli/config.py` -- `marshal config [--project-policy PATH] [--project SLUG] [--set KEY=VALUE ...] [--materialize DIR]`: resolves `project_slug` (flag > `BMAD_ACTIVE_PROJECT` > missing -> a registered finding, still prints defaults), reads `--project-policy` via `tomllib` if given, calls `policy.compose()`, renders through `build_envelope`, prints key/value/layer per field with redaction applied; `materialize(policy, target_dir)` writes `<target_dir>/policy-<content_hash>.json` via write-to-temp-then-`os.replace`, no-op if that path already exists
- [x] `src/pyforge/marshal/schemas/policy.json` -- NEW: draft 2020-12 schema for the composed policy's wire shape (9 keys, each a `{value, layer, raw_source}` object)
- [x] `tests/unit/test_policy.py` -- NEW: every I/O-matrix scenario; provenance per layer; determinism; `seed_view()` isolation; redaction; `compose()` never raises on malformed input
- [x] `tests/meta/test_ad26_seed_field_access_guard.py` -- NEW: AST-scan every installed module except `core/policy.py` for attribute access to `_seed`; synthetic-violation self-test proves the detector fires; positive assertion that `core/policy.py` itself defines `seed_view`
- [x] `tests/unit/test_findings.py` -- extend the registered-codes assertion to include the 3 new `MRS-POLICY-*` codes
- [x] `tests/unit/test_cli.py` -- `marshal config` exits 0 with defaults only; `--set gate_mode=bogus` prints the fallback value and a non-zero exit; `--help` still lists `config`; `--materialize DIR` writes `policy-<hash>.json` once and a second identical invocation leaves its mtime unchanged (real no-op, not a rewrite)

**Acceptance Criteria:**
- Given Marshal defaults, a project layer, and invocation flags, when `compose()` runs, then precedence is defaults -> project -> flags, last wins, with no fourth layer and no per-key reordering
- Given the same three inputs, when `compose()` runs twice, then both calls produce an `EffectivePolicy` with an identical `content_hash`
- Given a composed `EffectivePolicy`, when `marshal config` renders it, then every one of the 9 keys prints its effective value and winning layer, with any secret-shaped field redacted
- Given a composed `EffectivePolicy`, when any module outside `core/policy.py` accesses a seed-tagged field other than through `seed_view()`, then the AD-26 meta-test fails the build
- Given an active project slug, when `compose()` runs, then `worktree_seed_paths` is generated from that slug, never read as a literal -- switching projects requires no edit to any shared file
- Given a project or flags layer with an unknown key, an out-of-range value, or a malformed `model_tier_map` entry, when `compose()` runs, then the offending entry is excluded (unknown key) or its field falls back to the Marshal default (out-of-range/malformed value), and one registered finding names the layer that introduced it
- Given a composed `EffectivePolicy` and a target directory, when `materialize()` runs twice in a row, then the first call writes `policy-<content_hash>.json` and the second is a no-op that returns the same path (write-once, AD-35)

## Spec Change Log

## Review Triage Log

### 2026-07-30 — Follow-up review pass (fourth)
- intent_gap: 0
- bad_spec: 0
- patch: 11: (high 1, medium 2, low 8)
- defer: 0
- reject: 4: (high 0, medium 0, low 4)
- addressed_findings:
  - `[high]` `[patch]` The pipe/full-disk print guards both prior passes landed were DEAD CODE in real invocations: with stdout piped or redirected it is block-buffered, so `print()` never touches the fd inside the `try` — the write happens at interpreter shutdown, after `main()` returns, where CPython converts the failed flush into **exit status 120** (outside the frozen AD-7 domain) plus an "Exception ignored" stderr traceback. Reproduced live: `marshal config | true` → 120; `> /dev/full` → 120; `marshal --help | true` → 120. The in-process fake-stdout regression tests inject the failure at `write()` time — a shape that structurally cannot represent buffering — so they passed while the shipped binary violated the contract (this environment's `PYTHONUNBUFFERED=1` masked every dev-time repro too). Fixed at all three sites: `run_config`'s prints now `flush=True` inside the guard, the unified `except OSError` handler routes through the devnull redirect (a failed flush leaves the bytes IN the buffer — without the redirect the shutdown re-flush re-raises), and `cli/main.py` gains `_drain_stdout()` after the bare-usage print and in the `SystemExit` branch (argparse's buffered `--help`/`--version` output). New subprocess-based regression test spawns the real thing with the read end closed, parametrized over all three shapes — proven non-vacuous by stashing the fix and watching all three fail with `assert 120 == 0`.
  - `[medium]` `[patch]` `_valid_seed_path_extras` enforced a weaker threat model than the slug guard its docstring claims to mirror: splitting on `/` only, so `..\evil` (backslash traversal), `C:\x`, `a\x00b` (a later `Path()` consumer dies on the embedded NUL), `~/.ssh`, spaces, and newlines all composed cleanly with zero findings — the same field the third pass hardened, falsified one character class over. Each entry's charset is now confined to `_SLUG_CHARS ∪ {/}` before the segment check; 6 parametrized regressions added.
  - `[medium]` `[patch]` `_malformed_finding`'s hardcoded message claimed "falling back to the Marshal default" even when the excluded-not-poisoned semantics retained the previous valid layer's value (project-valid + flag-malformed keeps the project value; rejected extras keep the generated base) — a false operator-facing diagnostic contradicted by the effective value printed one line away, in exactly the scenario the module docstring singles out as its stated assumption. Message now says "this layer's value is ignored", accurate in every path; regression asserts the message in the retained-project-value scenario.
  - `[low]` `[patch]` `materialize()`'s pre-`O_EXCL` unlink defended against a scenario that cannot occur (a SIGKILLed earlier run has a different pid, so its leftover never collides) while enabling the one that can: a same-process sibling thread's unlink destroys the `O_EXCL` guarantee and can publish a half-written temp via `os.replace`. The tmp name now carries pid+native-thread-id and the pre-unlink is gone — a genuinely stale collision surfaces as an explicit `PolicyIOError` instead of silent corruption.
  - `[low]` `[patch]` `_valid_model_tier_map` accepted empty-string difficulty classes and model names (`{"": {"dev": ""}}` composed cleanly) — the exact empty-string-is-no-instance inconsistency the third pass patched on every other string field. Both are now rejected; 2 parametrized regressions.
  - `[low]` `[patch]` `--set verify_commands=...` flowed into `compose()` as a plain string and came back as "malformed value … in the flag layer" — a categorically wrong diagnostic (no string value could ever satisfy a list/mapping-typed key) sending the operator chasing value-format variations. The flag boundary now rejects the 4 list/mapping-typed keys as a clean usage error naming the fix (`--project-policy`); unknown keys still flow through to MRS-POLICY-001 unchanged.
  - `[low]` `[patch]` Both module docstrings enumerated "the three list/mapping-typed fields" — there are four (`frozen_surfaces` omitted), and the spec's own Never bullet has the same gap (it assigns `frozen_surfaces` to neither the scalar nor the list bucket; noted here since the intent-contract cannot be edited — the shipped behavior, list-typed and now not `--set`-able, is the only coherent reading). Both docstrings fixed to four.
  - `[low]` `[patch]` The dataclass-generated `EffectivePolicy.__repr__` printed every raw value — an unredacted egress through any traceback, log line, or debugger, indicted by the same mechanism-completeness standard the second pass applied to `_malformed_finding`. Custom `__repr__` now routes every value/raw_source through `redact()` keyed on field name; `PolicyField`'s own repr stays raw (it does not know its field name — documented). Proven via the synthetic suffix fixture.
  - `[low]` `[patch]` `PolicyField.__post_init__` froze `raw_source` but not `value`, so a directly constructed field (public API, exercised by this diff's own tests) kept a caller-mutable list/dict whose post-construction mutation silently changed `content_hash` — re-opening for non-`compose()` construction paths the AD-35 hole the second pass recorded as closed "covering every construction path". `value` now passes through the same `_freeze_raw`; the now-redundant `_freeze_model_tier_map` + its post-merge re-wrap in `compose()` were removed (uniform freezing covers it).
  - `[low]` `[patch]` The persist-only-ok-compositions gate the third pass added lives only in `run_config`; `materialize()` itself takes no findings (the spec pins the `(policy, target_dir)` signature) and will durably write an error-class composition for any future direct caller. Documented in `materialize()`'s docstring: the CALLER owns the gate — Story 1.4's loop-home work must apply it or revisit placement when a second caller becomes real.
  - `[low]` `[patch]` No length bound on the project slug: a 256+-char slug validated as shape-clean and composed a seed path no target filesystem accepts, deferring ENAMETOOLONG to every consumer. `_is_valid_project_slug` now caps at 255 (POSIX NAME_MAX; charset is ASCII so chars == bytes) → MRS-POLICY-006; boundary regressions at 255/256.
  - `reject` (low): materialize TOCTOU (foreign file landing between the byte-compare and `os.replace`) — explicitly rejected by the third pass (requires an adversarial writer racing the window; no concurrent caller exists); re-raised with no new evidence.
  - `reject` (low): `--materialize ""` resolves to the cwd — explicitly rejected by the third pass as conventional path semantics; re-litigation.
  - `reject` (low): `frozen_surfaces` entries get no path-segment validation — speculative: the spec's own Never bullet defers the AD-27 allowlist semantics to Epic 2's gate story, and surface entries may legitimately be glob-shaped (`src/**`); imposing the seed-path shape would invent semantics the spec never defined.
  - `reject` (low): other-pid orphan `.policy-*.tmp` files are never reclaimed — already deferred to the ledger by the FIRST pass (SIGKILL orphan sweep); no new information, and the orchestrator owns existing ledger entries.

### 2026-07-30 — Follow-up review pass (third)
- intent_gap: 0
- bad_spec: 0
- patch: 10: (high 0, medium 4, low 6)
- defer: 0
- reject: 8: (high 0, medium 2, low 6)
- addressed_findings:
  - `[medium]` `[patch]` `worktree_seed_paths` EXTRAS bypassed the module's own traversal threat model: the slug side was hardened (MRS-POLICY-005/006, second pass) while `project={"worktree_seed_paths": ["../../etc", "/etc/passwd", ""]}` composed cleanly with zero findings — falsifying `_base_worktree_seed_paths`'s "a traversal-shaped path can never enter a composed policy" claim via the field's OTHER entry route. New `_valid_seed_path_extras` (shape-only, FR-53): each extra must be a clean RELATIVE path — no empty/`.`/`..` segments, no absolute paths — rejection reports MRS-POLICY-002 and falls back to the generated base. Parametrized regression tests cover 7 bad shapes + the clean-accept case.
  - `[medium]` `[patch]` `--materialize` persisted the artifact even when composition failed (bogus `--set` → exit 1 yet the file was written; an unreadable `--project-policy` materialized a defaults-only artifact): a durable, content-addressed file born of an UNEVALUABLE invocation outlives the non-zero exit code for any consumer globbing the directory. Materialization now runs only when the pre-verdict status is ok ({clean, warn}); the error path reports `materialized: skipped -- ...` in text and `data.materialize_skipped` in JSON (the envelope schema's `data` is per-command open — no schema change).
  - `[medium]` `[patch]` Five CLI tests asserted exit 0 without pinning the slug, so an exported malformed `BMAD_ACTIVE_PROJECT` (the one env var this repo's own agent conventions export per invocation) flipped them red via MRS-POLICY-006. Added a module-level autouse fixture deleting the var before every test; verified the full suite green with `BMAD_ACTIVE_PROJECT="../evil"` exported.
  - `[medium]` `[patch]` A non-EPIPE `OSError` from the output `print()`s (EIO on a vanished pty, ENOSPC on a full-disk redirect) escaped `run_config()` uncaught — same crash class the two prior passes closed at the file-read and materialize boundaries, missed at the print boundary. The print guard now catches `OSError` after `BrokenPipeError` and returns the verdict-derived exit code; regression test injects EIO via a fake stdout.
  - `[low]` `[patch]` Empty-string entries passed `_valid_str_tuple` (`verify_commands=[""]`, `frozen_surfaces=[""]` composed cleanly) — inconsistent with the same module rejecting `merge_subject_template=""` as malformed. Entries must now be non-empty strings; regressions added.
  - `[low]` `[patch]` `materialize()`'s umask probe (`os.umask(0)` → restore, per write) was a process-GLOBAL toggle: another thread creating a file in that window inherited umask 0, and an interrupt between the two calls left the process at umask 0. Replaced mkstemp+fchmod with `os.open(tmp, O_CREAT|O_EXCL, 0o666)` — the kernel applies the umask natively, no probe at all; tmp name is content-hash+pid-suffixed (`.pid` joiner — the bare `.` form trips the AD-23 story-key guard, which fired on the first attempt and proved itself non-vacuous on real code).
  - `[low]` `[patch]` The broken-pipe suppression leaked one devnull fd per invocation (dup2 without closing the source), and the regression test injected the failure by monkeypatching `builtins.print` — under `pytest -s` (stdout IS the real fd 1) the guard would dup2 the entire test session's output to devnull. The fd is now closed in a `finally`; the test injects at the `sys.stdout` level, which the guard's identity check correctly declines to dup2.
  - `[low]` `[patch]` `--project-policy` read-failure findings rendered AFTER compose's findings — the root cause (MRS-POLICY-004, "could not read the file") printed below its own symptoms (every field `layer=default`). io_findings now splice first: cause before consequence.
  - `[low]` `[patch]` `EffectivePolicy`'s docstring claimed the AD-26 guard "fails the build if ANY module other than this one" touches `_seed` — the guard scans only the installed package (its own stated bounds); tests and external consumers are outside the surface. Docstring now states the actual scope.
  - `[low]` `[patch]` Bare `marshal` printed nothing and exited 0 — with a real subcommand tree, a caller that lost its argument array read as silent success. Now prints the usage line while preserving Story 1.1's pinned exit code (0).
  - `reject` (medium): content_hash fingerprints raw values while the file body redacts secret-shaped fields — already deferred to the ledger by the FIRST pass (redaction-vs-hashing threat model needs a human decision); the docstring explicitly documents unredacted hashing as an identity concern, so no new information; not re-deferred (the orchestrator owns existing ledger entries).
  - `reject` (medium): `schemas/policy.json` doesn't type-constrain `value`/`raw_source` — already deferred to the ledger by the first pass (needs per-field conditional typing, real authoring effort). The companion "filename should be `policy.v1.json`" point contradicts the spec's own Code Map, which pins `schemas/policy.json` verbatim.
  - `reject` (low): duplicate `--set` for the same key last-wins — explicitly rejected by the second pass as conventional repeatable-flag semantics; re-raised with no new evidence. Ditto its companion (`int()` accepting `"1_0"`/`"+5"` — standard Python coercion, harmless).
  - `reject` (low): internal wiring bugs clamp to EXIT_USAGE rather than 1 — the second pass deliberately landed this exact clamp with recorded rationale; re-litigation, not a defect.
  - `reject` (low): `main()` lacks a blanket `except Exception` — the documented contract is "never raises SystemExit", not "never raises"; a catch-all would mask wiring bugs the file's own posture insists stay visible, and the one REAL uncaught path (print OSError) is closed by this pass's targeted guard.
  - `reject` (low): materialize TOCTOU (foreign file landing between the byte-compare and `os.replace`) — requires an adversarial writer racing the window; cooperating writers converge byte-identically, and no concurrent caller exists in the package.
  - `reject` (low): slugs like `CON`/`name.` are invalid on Windows filesystems — the harness is POSIX/tmux-bound; `_SLUG_CHARS` is already conservative.
  - `reject` (low): `--materialize ""` resolves to the cwd (`Path("")` is `.`) — conventional path semantics, benign and immediately visible.

### 2026-07-30 — Follow-up review pass (second)
- intent_gap: 0
- bad_spec: 0
- patch: 13: (high 3, medium 3, low 7)
- defer: 0
- reject: 3: (high 0, medium 0, low 3)
- addressed_findings:
  - `[high]` `[patch]` A non-UTF-8 `--project-policy` file crashed straight through `main()` with an uncaught `UnicodeDecodeError` — it is a `ValueError` SIBLING of `TOMLDecodeError` (tomllib decodes the bytes itself and lets it propagate), caught by neither `except (OSError, tomllib.TOMLDecodeError)` nor `main()`'s `SystemExit`/`KeyboardInterrupt` relay. Same defect class the first pass patched, missed at the decode boundary. Added `UnicodeDecodeError` to the catch + a regression test with real invalid bytes.
  - `[high]` `[patch]` The spec's own task bullet — "missing -> **a registered finding**, still prints defaults" — was silently dropped: a missing slug produced zero findings, exit 0, and a garbage `_bmad-output/projects//implementation-artifacts` seed path; worse, `cli/config.py`'s docstring justified the deviation with a spec quote that appears nowhere in this spec or epics.md (fabricated). Fixed per the spec's own instruction: `compose()` now shape-validates the slug; missing slug → new registered `MRS-POLICY-005` (severity warn, classified `Verdict.WARN` so the bare invocation still exits 0, reconciling the spec's other bullet "`marshal config` exits 0 with defaults only"); the project-derived path is OMITTED, never generated around a bad slug; the fabricated quote is gone.
  - `[medium]` `[patch]` (companion to the above) A malformed slug (`--project ../evil`, a stale env var with a path separator) silently produced a traversal-shaped seed path with no finding. Now `MRS-POLICY-006` (error → `Verdict.UNEVALUABLE`, matching the malformed-`--set` precedent), project-derived path omitted; slug charset is shape-only (FR-53's split — no filesystem checks).
  - `[high]` `[patch]` `content_hash` was still mutable after composition through `raw_source` aliasing: `_merge_field`/`_compose_worktree_seed_paths` stored the CALLER's own list/dict object, and the hash (expanded by the first pass to cover `raw_source`) silently changed when the caller later mutated its config mapping — the first pass's two patches (hash-covers-raw_source + freeze-value-only) recombined to leave AD-35's write-once addressing breakable. `PolicyField.__post_init__` now snapshots `raw_source` via `_freeze_raw` (fresh tuples/`MappingProxyType`s), covering every construction path; wire shape unchanged, hashes unchanged for well-formed inputs; regression tests mutate inputs post-compose and assert hash stability.
  - `[medium]` `[patch]` `materialize()`'s write-once no-op trusted ANY pre-existing file at the content-addressed path ("content-addressing guarantees identical content" — only true for cooperating writers): a truncated, hand-edited, or foreign artifact was blessed as success forever. Now byte-compares the existing file against the expected serialization and raises `PolicyIOError` (→ `MRS-POLICY-004`) on mismatch.
  - `[medium]` `[patch]` A `BrokenPipeError` from the output `print()`s (`marshal config | head -1`) escaped `run_config()` and `main()` uncaught — an `OSError` the exit-relay never handles. Now caught around the print block; stdout is redirected to devnull (CPython-documented pattern, guarded to run only when `sys.stdout` is the real process stdout) and the verdict-derived exit code still returns.
  - `[low]` `[patch]` `main()`'s new handler dispatch relayed the handler's return with no domain clamp — a future handler returning `None` would reach `sys.exit(None)` = exit 0, masking a wiring bug as success, while the adjacent `SystemExit` path clamps meticulously. Handler returns now pass the identical guarded-domain clamp.
  - `[low]` `[patch]` The closed 9-key vocabulary was hand-declared in three unlinked places (`_FIELD_ORDER`, `_STATIC_KEYS|_SEED_KEYS`, `schemas/policy.json` — a key added to policy.py alone would be hashed but silently vanish from output and the materialized artifact). Added a tie-together test asserting all three agree ("derive, don't declare").
  - `[low]` `[patch]` `test_config_prints_all_nine_keys`'s layer assertion was vacuous (`count(...) >= 1` repeated inside the loop — satisfied by ONE labeled line out of nine). Now asserts exactly 9 `(layer=` suffixes.
  - `[low]` `[patch]` `schemas/policy.json`'s description attributed `materialize()` to `core/policy` — the wrong side of the purity boundary this story is built around (it lives in `cli/config.py`; the spec's Code Map says so verbatim). Fixed, plus the `worktree_seed_paths` description now covers the omitted-path case.
  - `[low]` `[patch]` The `--format json` envelope (the machine contract consumers parse) was never validated against `schemas/envelope.v1.json`, and the success-path `data.materialized_path` was asserted nowhere. Added both.
  - `[low]` `[patch]` `mkstemp` creates the temp file 0600 regardless of umask and `os.replace` carried that onto the final artifact — the materialized policy was owner-only-readable, unlike any ordinarily created file. Now re-applies the process umask to 0666 via `fchmod` before the rename.
  - `[low]` `[patch]` Two corrections to the FIRST pass's triage entries (recorded here, not rewritten there): (a) its missing-handler entry says the fix was "an `assert`" — the shipped code correctly returns `EXIT_USAGE` (an assert would violate the never-raise contract; the code is right, the log was wrong); (b) its `MappingProxyType` entry claimed the content-hash-mutability hole was closed — it froze `value` only; the `raw_source` half is closed by THIS pass's `_freeze_raw` patch.
  - `reject` (low): duplicate `--set` for the same key last-wins with no feedback — conventional, unsurprising repeatable-flag CLI semantics (deliberately enables scripted base-plus-override composition); the module docstring's "typo does not discard a valid decision" rationale is about cross-LAYER fallback, not intra-flag dedup.
  - `reject` (low): `compose()` honors list/mapping-typed fields arriving in the flags layer, which one reading of the spec's Never bullet ("the flags layer overrides scalar fields only") forbids — the bullet's primary command ("Do not support `--set` for the three list/mapping-typed fields") IS honored, the CLI cannot produce such flags, no library caller exists yet, and enforcing the stricter reading would require inventing a layer-eligibility finding semantic the spec never defined. The uniform-layering interpretation is documented in `core/policy.py`'s module docstring; noted here for visibility rather than silently.
  - `reject` (low): `run_config` and `materialize()` each call `_policy_fields_payload` ("computed twice, equal only by discipline") — both call the same pure function on the same frozen policy, which IS equal by construction, and the spec pins `materialize(policy, target_dir)`'s signature.

### 2026-07-30 — Review pass
- intent_gap: 0
- bad_spec: 0
- patch: 10: (high 3, medium 4, low 3)
- defer: 3: (high 0, medium 2, low 1)
- reject: 2: (high 0, medium 0, low 2)
- addressed_findings:
  - `[high]` `[patch]` `cli/config.py::run_config()` had no exception handling around `--project-policy` file I/O (`open()`/`tomllib.load()`); a missing/unreadable/directory/malformed-TOML path raised uncaught through `main()`, which only catches `SystemExit`/`KeyboardInterrupt` — contradicting the module's own "never raise, clamp anything foreign" exit-relay contract. Wrapped in a guard emitting a new registered finding (`MRS-POLICY-004`, `Verdict.UNEVALUABLE`) instead of crashing.
  - `[high]` `[patch]` `materialize()`'s `mkdir`/`mkstemp` calls were unguarded (permission errors, a non-directory occupying `target_dir`); same uncaught-crash class as above. Wrapped with the same `MRS-POLICY-004` finding path.
  - `[medium]` `[patch]` `materialize()`'s write-once check (`target_path.exists()`) didn't distinguish file vs. directory — a directory occupying the content-addressed path produced a silent no-write "success." Now checks `target_path.is_file()` specifically and reports `MRS-POLICY-004` if a non-file occupies the path.
  - `[high]` `[patch]` `EffectivePolicy.content_hash` serialized only each field's `.value`, excluding `.layer`/`.raw_source`, while the materialized JSON persists all three — two `compose()` calls with identical values but different winning layers hashed identically, so `materialize()`'s write-once semantics could silently persist stale provenance under a hash that no longer reflected what was written. `content_hash` now serializes the full `{value, layer, raw_source}` per field (unredacted, for correct content-addressing), matching exactly what `materialize()` persists.
  - `[medium]` `[patch]` `_malformed_finding()` embedded the raw invalid value via `{raw_value!r}` directly into the finding message, bypassing `policy.redact()` — inconsistent with the module's own redaction convention (currently unreachable since none of the 9 real keys are secret-shaped, but the mechanism should be complete, not selectively applied). Now redacts before formatting.
  - `[medium]` `[patch]` `--project ""` (an explicit empty string) was indistinguishable from omission (`args.project or os.environ.get(...) or ""` uses truthiness), silently losing to `BMAD_ACTIVE_PROJECT` — contradicting the documented precedence "`--project` flag, then env var." Now uses an explicit `is not None` check.
  - `[low]` `[patch]` `core/findings.py`'s docstring called Story 1.3's `core/policy.py` the registry's "third" real caller while `core/verdict.py`'s said "second" — only Story 1.2 (`core/identity.py`) precedes it, so `verdict.py` was correct and `findings.py` was wrong. Fixed the wording.
  - `[medium]` `[patch]` `EffectivePolicy.model_tier_map.value` was a mutable nested `dict`, unlike every other field (tuples/str/int) and unlike `_seed` (wrapped in `MappingProxyType`) — a caller holding a reference could mutate it in place, silently changing what `content_hash` computes afterward, breaking the documented "immutable"/"deterministic" guarantees. Now deep-wrapped in nested `MappingProxyType`.
  - `[low]` `[patch]` A malformed `--set` entry with no `=` was silently dropped with zero operator feedback (no finding, no usage error, exit 0) — inconsistent with the module's "report, never silently swallow" ethos. `--set` now validates via an `argparse` `type=` function, so a malformed entry is a clean usage error (`EXIT_USAGE`), consistent with how this CLI already handles other usage errors.
  - `[low]` `[patch]` `cli/main.py`'s dispatcher silently returned `EXIT_OK` if a subcommand had no `handler` set — currently unreachable (every registered subparser sets one) but a footgun for a future story that forgets to. Changed to an `assert` naming the missing handler, matching this file's "never silently succeed on an internal wiring bug" posture.
  - `defer` (medium): `content_hash`/the materialized filename fingerprints a field's raw value even when that field is secret-shaped and its file BODY is redacted — a real tension between content-addressing correctness (must discriminate distinct policies) and secret-safety (a filename shouldn't encode a secret) that the spec doesn't resolve, currently inert since none of the 9 real keys is secret-shaped (the spec's own Never bullet: "do not invent a real secret key today"). Needs a human decision on the redaction-vs-hashing threat model before any real key becomes secret-shaped. Ledger entry appended.
  - `defer` (medium): `schemas/policy.json`'s `policyField` `$defs` entry doesn't constrain the TYPE of `value`/`raw_source` (only key-set/layer-enum are checked) — a materialized document with a wrong-typed value still validates. A precise fix needs a per-field-name schema (conditional typing keyed by the 9 known field names, mirroring `pyforge-doctor`'s `if/then/else` pattern), which is real authoring effort beyond a mechanical patch. Ledger entry appended.
  - `defer` (low): orphaned `.policy-*.tmp` files if `materialize()` is interrupted by an unhandleable signal (SIGKILL) or host crash between `mkstemp()` and `os.replace()` — no sweep/cleanup mechanism exists anywhere in this package yet. Ledger entry appended.
  - `reject` (low): packaging concern that `schemas/policy.json` might not be declared in `pyproject.toml` for wheel inclusion — VERIFIED FALSE by building the wheel directly (`pixi run -e pyforge-marshal python -m hatchling build --target wheel`) and inspecting it: `pyforge/marshal/schemas/policy.json` is present, via the exact same default `packages = ["src/pyforge"]` inclusion mechanism that already ships the pre-existing `envelope.v1.json`. No pyproject.toml change needed.
  - `reject` (low): `_valid_str_tuple`'s `isinstance(value, str) or not isinstance(value, (list, tuple))` guard has a technically-redundant first clause (any `str` already fails the second clause) — logically dead but harmless (correct behavior either way), purely cosmetic; not worth the diff churn.

## Design Notes

**Why 9 fields, not the full `.bmad-loop/policy.toml` surface.** The real file (`~/.bmad-loops/pyforge-marshal/.bmad-loop/policy.toml`) carries ~25 keys across `[gates]`/`[limits]`/`[verify]`/`[notify]`/`[review]`/`[adapter]`/`[sweep]`/`[cleanup]`/`[scm]`/`[plugins]`/`[tui]`. Modeling all of them now would be Story 1.10's rendering-mapping job done backwards, and epics.md's own Deps line (`S-1.1` only) and Effort (`M`) don't support that scope. The 9 chosen keys are the ones FR-49/50/51/53/54 and AD-26's own parenthetical name explicitly: 4 static (`verify_commands`, `worktree_seed_paths`, `merge_subject_template`, `model_tier_map` -- FR-50/51's named examples) + 5 seed (`gate_mode`, `frozen_surfaces`, `max_dev_attempts`, `max_review_cycles`, `max_followup_reviews` -- AD-26's literal "frozen surfaces, gate mode, attempt counts"). Story 1.10 maps this bounded vocabulary onto the harness's larger key set; it does not require this story to have anticipated every harness key first.

**Why `seed_view()` already exists in the architecture text (F-8).** The 2026-07-25 adversarial review flagged AD-26 ("reading a seed field outside the journal fold fails a meta-test") as directly contradicting AD-16/FR-54 ("`marshal config` prints every key") and FR-53 ("validation ranges over every field") in the *same* acceptance-criteria block. The architecture's own resolution added `EffectivePolicy.seed_view()` as the whitelisted display/validation accessor before this story was ever drafted -- this story is what actually builds and meta-test-guards it, not a design decision made here from scratch.

**Static/seed storage split, not a uniform tag on one flat mapping.** A single `fields: Mapping[str, PolicyField]` with a `tag` attribute per entry would make the AD-26 guard's AST scan need to know WHICH keys are seed-tagged -- brittle, and it would have to special-case every new seed key added later. Splitting storage (public attributes for static, a private `_seed` mapping for seed) makes the guard's job purely structural: flag any non-`core/policy.py` access to the literal attribute name `_seed`, exactly mirroring the AD-23 guard's "flag a structural shape, not a semantic judgment" style.

**`compose()` returns `(EffectivePolicy, findings)`, not a raising function.** Matches `resolve_feed()`'s exact "malformed entries are reported, never raised" convention (Story 1.2) rather than inventing a second error-handling style in the same package.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` — expected: pass (station policy verify command; reconciled 2026-08-30 after policy drifted from this spec's original declaration).
- `pixi run --frozen -e pyforge-ci pyforge-deps-test` — expected: pass (station policy verify command; reconciled 2026-08-30 after policy drifted from this spec's original declaration).

## Auto Run Result

**Run:** 2026-07-30, fourth (follow-up) review pass via `bmad-dev-auto` — review-only iteration on the `done` spec; status `done` at `final_revision: 43ddcd6981` (baseline `40df4500` unchanged).

**Summary of implemented change (this pass):** adversarial + edge-case review of the full Story 1.3 diff surfaced 15 deduplicated findings; 11 patched, 0 deferred, 4 rejected. The headline: the CLI's pipe/full-disk output guards — landed by the second pass and extended by the third — were dead code in every real piped/redirected invocation because block-buffered stdout defers the write to interpreter-shutdown flush, which CPython converts to exit status 120 (outside the frozen AD-7 exit-code domain). Reproduced live (`marshal config | true` → 120, `> /dev/full` → 120, `marshal --help | true` → 120), fixed at all three output sites (guarded `flush=True` in `run_config`, `_drain_stdout()` for the bare-usage line and argparse's `SystemExit` output), and pinned by a subprocess-based regression test proven to fail (`assert 120 == 0`, all three shapes) against the pre-fix code. Also hardened: seed-path extras charset (backslash/NUL/`~`/whitespace now rejected like the slug guard), `--set` flag-boundary rejection of the 4 list/mapping-typed keys, uniform `PolicyField` value freezing (closing the direct-construction hash-mutability hole), empty-string model-tier names, slug NAME_MAX cap, accurate malformed-value finding text, thread-safe materialize tmp naming, and a redaction-routed `EffectivePolicy.__repr__`.

**Files changed (this pass):**
- `src/pyforge/marshal/cli/config.py` — guarded `flush=True` prints + unified `OSError`→devnull suppression; `_UNSETTABLE_KEYS` rejection in `_parse_set_item`; materialize tmp name pid+tid-suffixed with the pre-unlink removed; caller-owns-the-ok-gate documented on `materialize()`; docstring four-field enumeration fix
- `src/pyforge/marshal/cli/main.py` — `_drain_stdout()` after the bare-usage print and in the `SystemExit` relay (argparse's buffered `--help`/`--version` output)
- `src/pyforge/marshal/core/policy.py` — extras charset confinement; `_valid_model_tier_map` non-empty names; `_malformed_finding` message accuracy; slug 255-char cap (+ message); `PolicyField.__post_init__` freezes `value` (and the redundant `_freeze_model_tier_map` path removed); redaction-aware `EffectivePolicy.__repr__`; docstring fixes
- `tests/unit/test_cli.py` — subprocess piped-invocation regression (3 shapes), `--set` list/mapping-key usage-error test
- `tests/unit/test_policy.py` — 12 new regressions (extras charset ×6, fallback-message accuracy, empty tier names ×2, slug 255/256 boundary, PolicyField value snapshot, repr redaction)

**Review findings breakdown:** 11 patched (1 high, 2 medium, 8 low), 0 deferred (ledger untouched, per invocation constraint), 4 rejected (2 re-litigations of the third pass's explicit rejects, 1 speculative `frozen_surfaces` semantics guess belonging to Epic 2, 1 already-ledgered orphan-tmp item).

**Follow-up review recommendation: true** — the high fix changes observable exit-code behavior at three output boundaries, and the pass also tightened composition validation (extras charset, tier-map names, slug length) and the `--set` surface; the volume (11 findings, three modules) and the fact that this defect class survived two prior targeted patches both argue for one more independent look.

**Verification performed:**
- `pixi run -e pyforge-marshal pyforge-marshal-test` — 397 passed (380 pre-pass + 17 new)
- `pixi run -e pyforge-marshal lint-imports --config src/shared/packages/pyforge-marshal/pyproject.toml --no-cache` — `2 kept, 0 broken`
- Detector non-vacuity: stashed the CLI fixes, all 3 piped-invocation regressions failed with `assert 120 == 0`, restored, all green
- Live end-to-end: `marshal config | true`, `marshal --help | true`, and `> /dev/full` (all with `PYTHONUNBUFFERED` unset) exit 0 with no "Exception ignored" stderr noise

**Residual risks:**
- The devnull suppression protects only a real-process stdout (its documented bounds); an embedding host that replaces `sys.stdout` with an object that fails at ITS shutdown flush owns that lifecycle.
- The redaction-vs-hashing tension (`content_hash` fingerprints raw values) remains ledgered from the first pass, still inert while no real field is secret-shaped.
- `materialize()`'s ok-gate stays at the CLI call-site by spec-pinned signature; Story 1.4 must apply the documented caller-side gate when it becomes the second caller.

## Criteria from v6 epics.md (Story 1.3)

As the operator,
I want to see the effective run policy and where each value came from,
So that project-specific configuration never requires hand-editing a shared file.

**Type:** feature • **Effort:** M • **Deps:** S-1.1 • **FR/AD:** FR-49, FR-50, FR-53, FR-54; AD-10, AD-16, AD-26, AD-35
**Surface:** `core/policy.py`, `cli/config.py`, `schemas/policy.json`, `tests/unit/test_policy.py`

**Acceptance Criteria:**

**Given** Marshal defaults, a project policy layer, and invocation flags
**When** composition runs
**Then** precedence is defaults → project → flags, last wins, with no fourth layer and no per-key reordering (AD-16) *(amended 2026-11-28, Story 133.1: AD-16 now names four layers, the repo-wide defaults second, as `compose()` has folded them since Story 1.10)*
**And** the result is an immutable `EffectivePolicy` value; composition is pure and the same inputs produce the same output (AD-10)
**And** every field carries its winning layer and raw source value, and `marshal config` prints key, effective value, and winning layer, with secrets redacted
**And** **every field is tagged `static` or `seed`**; reading a `seed` field (frozen surfaces, gate mode, attempt counts) outside the journal fold fails a meta-test (AD-26) — **except through `EffectivePolicy.seed_view()`**, the display/validation accessor the meta-test whitelists, which is what lets this story's own `marshal config` AC and FR-53's preflight validation range over every key without contradiction (F-8)
**And** the worktree-seed path list is **generated from the active project**, never literal — switching projects requires no edit to any shared file (FR-50)
**And** unknown keys, unresolvable commands, and out-of-range values are rejected with a registered finding naming the layer that introduced them
**And** the materialized artifact is named by its content hash and never overwritten (AD-35)

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-REQ-78` (FR-49), `MARSHL-REQ-79` (FR-50), `MARSHL-REQ-82` (FR-53) and `MARSHL-REQ-83` (FR-54). Restored: `MARSHL-REQ-78` from `archive-v6/epics.md` line 235 (Story 1.3's `**FR/AD:**` line: `FR-49`); `MARSHL-REQ-79` from `archive-v6/epics.md` line 235 (Story 1.3's `**FR/AD:**` line: `FR-50`); `MARSHL-REQ-82` from `archive-v6/epics.md` line 235 (Story 1.3's `**FR/AD:**` line: `FR-53`); `MARSHL-REQ-83` from `archive-v6/epics.md` line 235 (Story 1.3's `**FR/AD:**` line: `FR-54`).
