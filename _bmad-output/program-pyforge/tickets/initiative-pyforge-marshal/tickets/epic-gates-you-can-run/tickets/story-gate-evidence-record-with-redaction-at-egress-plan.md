---
title: 'Gate evidence record with redaction at egress'
type: feature
ticket: 6
created: '2026-08-03'
status: done
review_loop_iteration: 0
followup_review_recommended: true
final_revision: 'a44738f26e4381cf1468b7e024059e8c985d908b'
baseline_revision: '613e5242dbcd5f29c08e422b9a8df376a76e91b0'
context: []
warnings: [oversized]
---

<intent-contract>

## Intent

**Problem:** Nothing in the tree durably records what a gate evaluation checked or said (`marshal gate evaluate` only prints to stdout), and AD-34's mandated single-redactor egress boundary (`core/egress.py`, a `Redacted` payload type, one egress-port registry) does not exist yet -- both `cli/gate.py` and `ports/process.py` merely note this as "planned."

**Approach:** Add `core/egress.py` owning a `Redacted` wrapper, the single redacting serializer (`to_redacted`), a pure `build_gate_record` shaping function matching the new `schemas/gate-record.json`, and the egress-port classification registry; add a new `ports/record.py` (`RecordPort`) as the first and only port classified `egress: true`, implemented by a new `LocalFs.write_redacted_atomic` in `adapters/fs_local.py` that reuses the existing `write_text_atomic` write mechanics.

## Boundaries & Constraints

**Always:**
- `core/egress.py::Redacted` -- a frozen dataclass wrapping `text: str` (already-redacted, already-serialized). `to_redacted(payload: Mapping[str, object]) -> Redacted` recursively walks a dict/list/scalar payload: a key matching `core.policy.is_secret_key` has its value replaced by `core.policy.REDACTED_SENTINEL` (reuses Story 1.3's existing suffix vocabulary -- no second secret-key concept); every `str` value (keyed or not) is additionally scanned against a small closed set of known token-shape regexes (GitHub PAT `ghp_[A-Za-z0-9]{36}`, GitHub fine-grained PAT `github_pat_[A-Za-z0-9_]{20,}`, AWS access key `AKIA[0-9A-Z]{16}`, a generic `sk-[A-Za-z0-9]{20,}` secret-key prefix) and any match is replaced with the same sentinel; result is `json.dumps(..., sort_keys=True)` wrapped in `Redacted`. Raises `TypeError` for a non-`Mapping` payload (contract violation).
- `core/egress.py::build_gate_record(*, story_key: str, commands: Sequence[Mapping[str, object]], scope_check_verdict: str | None, tree_revision: str, timestamp: str) -> dict[str, object]` -- pure, matches `schemas/gate-record.json` exactly: `story_key` is canonicalized via `core.identity.normalize()` (reuses AD-23's one parser, stored as `str(key)`); each `commands` entry requires `command`/`returncode`/`resolvable` (mirrors `core.gate.classify_outcome`'s existing report shape); `scope_check_verdict` must be `None` or one of `core.model.Verdict`'s 6 values (Story 2.3 doesn't exist yet, so `None` is the only value any real caller can supply today); `tree_revision` a non-empty `str`; `timestamp` a UTC ISO-8601 string (validated via `datetime.fromisoformat`, tz offset zero -- parsing only, never `datetime.now()`, so this stays clock-free per AD-4). Malformed input raises `ValueError`/`MalformedStoryKeyError` (a caller bug, matching `EffectivePolicy`/`StoryKey`'s own "raise for contract violations" convention) -- no new `MRS-*` finding code, mirroring Story 2.5's `describe_gate_mode` precedent.
- `core/egress.py::EGRESS_PORTS: Mapping[str, bool]` -- the one registry, keyed by Protocol class name: `{"ProcessPort": False, "FsPort": False, "HarnessPort": False, "VcsPort": False, "RecordPort": True}`.
- `ports/record.py` (new) -- `RecordPort` Protocol, one method: `write_redacted_atomic(path: Path, payload: Redacted) -> None`. `adapters/fs_local.py::LocalFs.write_redacted_atomic` implements it by delegating to the existing `self.write_text_atomic(path, payload.text)` -- no new write mechanics, only a type boundary.
- `tests/meta/test_ad34_egress_registry_completeness.py` (new, AST/introspection style matching `test_ad26_seed_field_access_guard.py`/`test_ad7_verdict_sole_ownership.py`): (1) every `Protocol` subclass defined under `pyforge.marshal.ports.*` has an entry in `EGRESS_PORTS` -- a new port module with no entry fails the build; (2) every port classified `True` has no method parameter type-hinted bare `str` (must be `Redacted`); (3) no module other than `core/egress.py` references its private `_TOKEN_SHAPE_PATTERNS` (AST scan, matching `test_ad26`'s privacy-boundary style) -- the structural proof that a future caller cannot hand-roll its own redaction.
- Redaction fixture tests cover BOTH halves: a secret-shaped key (e.g. `API_TOKEN`) and a known-shape substring buried in an ordinary-named field, plus a non-redacted control proving no over-redaction.

**Block If:** N/A -- no ambiguity requiring a human decision; every scope question below resolves from the epics.md Surface line and existing Story 2.4/2.5 precedent.

**Never:**
- Do not wire `build_gate_record`/`RecordPort` into `cli/gate.py`'s `run_evaluate`. Epics.md's own Surface line for this story lists only `core/egress.py`, `ports/*.py`, `adapters/fs_local.py`, `schemas/gate-record.json` -- `cli/gate.py` and `core/gate.py` are absent, exactly like Story 2.4's `classify_doc_only_declaration`, which shipped `done` as a fully-tested pure function never called from `cli/gate.py`. Live wiring needs a `tree_revision` source (no `VcsPort` method returns one today) and a real scope-check verdict (Story 2.3, blocked on S-3.2) -- both out of this story's declared surface. Log the deferred CLI wiring in `deferred-work.md`.
- Do not touch `core/policy.py` or `cli/config.py`. Both already call `policy.redact()` directly for policy-field DISPLAY (Story 1.3, pre-AD-34) -- a narrower, already-shipped, differently-scoped mechanism. `cli/config.py --materialize` persisting a redacted policy JSON is a pre-existing AD-34 tension (a "persisted-record write" not routed through the new registry) this story does not retrofit; log it in `deferred-work.md` rather than silently expanding the surface.
- Do not touch `ports/process.py`, `ports/vcs.py`, `ports/harness.py`, `adapters/vcs_git.py`, `adapters/process_posix.py`, `adapters/harness_bmadloop.py` beyond reading them for the registry's 4 pre-existing `False` entries -- all already documented (or, for `VcsPort`/`HarnessPort`, self-evidently) as non-egress; no functional change needed.
- Do not add a `tree_revision`-fetching `VcsPort` method. Not in this story's surface; `build_gate_record` takes it as an already-gathered fact, matching `classify_outcome`'s "caller already gathered the fact" convention throughout this package.
- Do not runtime-validate `build_gate_record`'s output against `schemas/gate-record.json` in `src/`. `jsonschema` is a dependency used ONLY in tests today (`schemas/policy.json`/`envelope.v1.json` are validated exclusively by `tests/unit/test_*.py`, never at runtime) -- match that established precedent exactly.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| Secret-shaped key | `{"API_TOKEN": "x"}` | value replaced with `REDACTED_SENTINEL` | No error expected |
| Known token shape in an ordinary field | `{"note": "leak ghp_" + "a"*36}` | the matched substring replaced with the sentinel | No error expected |
| Ordinary data | `{"command": "pytest -x"}` | passes through unchanged | No error expected |
| Non-`Mapping` payload | `to_redacted("bare str")` | rejected | `TypeError` |
| Valid gate record | canonical `story_key="2-6"`, 2 commands, `scope_check_verdict=None`, valid UTC timestamp | dict matching `schemas/gate-record.json`, `story_key` canonicalized to `"2.6"` | No error expected |
| Malformed timestamp | `timestamp="not-a-date"` | rejected | `ValueError` |
| Non-UTC or unparseable story key | `story_key="!!"` | rejected | `MalformedStoryKeyError` |
| New port added, not classified | a 5th `Protocol` under `ports/` with no `EGRESS_PORTS` entry | meta-test fails | Build fails (pytest) |
| Egress-classified port with a bare `str` param | hypothetical `RecordPort` method typed `content: str` | meta-test fails | Build fails (pytest) |

</intent-contract>

## Code Map

- `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/egress.py` -- CREATE. `Redacted`, `to_redacted`, `build_gate_record`, `EGRESS_PORTS`, the private `_TOKEN_SHAPE_PATTERNS`.
- `src/shared/packages/pyforge-marshal/src/pyforge/marshal/ports/record.py` -- CREATE. `RecordPort` Protocol.
- `src/shared/packages/pyforge-marshal/src/pyforge/marshal/ports/__init__.py` -- EDIT. Replace the "reserved for a later story" docstring with a pointer to `core.egress.EGRESS_PORTS` as the now-real registry.
- `src/shared/packages/pyforge-marshal/src/pyforge/marshal/adapters/fs_local.py` -- EDIT. Add `LocalFs.write_redacted_atomic`, delegating to `write_text_atomic`.
- `src/shared/packages/pyforge-marshal/src/pyforge/marshal/schemas/gate-record.json` -- CREATE. Mirrors `schemas/policy.json`'s style (`$schema`, `$id`, `additionalProperties: false`, `required`).
- `src/shared/packages/pyforge-marshal/tests/unit/test_egress.py` -- CREATE. `to_redacted`/`build_gate_record`/`Redacted` coverage, incl. schema validation via `jsonschema.validate`.
- `src/shared/packages/pyforge-marshal/tests/unit/test_fs_local.py` -- EDIT. `write_redacted_atomic` coverage (delegates correctly; atomicity already proven for `write_text_atomic`).
- `src/shared/packages/pyforge-marshal/tests/meta/test_ad34_egress_registry_completeness.py` -- CREATE. Registry completeness, no-bare-`str`, redaction-privacy guards, each with a synthetic "guard is alive" self-check.

## Tasks & Acceptance

**Execution:**
- [x] `core/egress.py` -- add `Redacted`, `to_redacted`, `EGRESS_PORTS`, `build_gate_record` -- the AC's "single redacting serializer" and record shape.
- [x] `ports/record.py` -- add `RecordPort` Protocol -- the one port classified `egress: true`.
- [x] `ports/__init__.py` -- point the package docstring at `core.egress.EGRESS_PORTS`.
- [x] `adapters/fs_local.py` -- add `LocalFs.write_redacted_atomic` -- `RecordPort`'s sole implementation.
- [x] `schemas/gate-record.json` -- add the schema `build_gate_record` matches.
- [x] `tests/unit/test_egress.py`, `tests/unit/test_fs_local.py` -- the I/O matrix's scenarios as direct tests, incl. jsonschema validation.
- [x] `tests/meta/test_ad34_egress_registry_completeness.py` -- registry completeness + no-bare-string + redaction-privacy guards.
- [x] `deferred-work.md` -- log the deferred `cli/gate.py` wiring and the pre-existing `cli/config.py --materialize` AD-34 tension.

**Acceptance Criteria:**
*(Story 2.6's ACs from `epics-with-stories.md`, preserved verbatim -- the contract of record.)*
- Given a completed gate evaluation, when the record is written, then it captures commands run, exit codes, scope-check verdict, tree revision, and a UTC ISO-8601 timestamp (satisfied structurally by `build_gate_record`'s required fields; live `cli/gate.py` wiring deferred, see Never)
- And the record is schema-validated and retrievable per story (schema-validated in tests against `schemas/gate-record.json`, matching the `policy.json`/`envelope.v1.json` precedent; retrievable via the record's own canonicalized `story` field -- named `story`, not `story_key`, to avoid colliding with `is_secret_key`'s `_KEY` suffix match, see Review Triage Log)
- And every port that emits bytes outside the process is a declared egress port, routed through the single redacting serializer in `core/egress.py`; egress ports accept only a `Redacted` payload type and a meta-test asserts none accepts a bare string (AD-34)
- And the egress-port set lives in one code registry, and adding a port without classifying it fails the build
- And redaction is tested against a fixture of known token shapes and covers policy-declared secret keys
- And no call site performs its own redaction (structurally enforced: `_TOKEN_SHAPE_PATTERNS` stays private to `core/egress.py`, guarded by a meta-test)

## Spec Change Log

## Review Triage Log

### 2026-08-03 — Review pass
- intent_gap: 0
- bad_spec: 0
- patch: 10 (high 2, medium 5, low 3)
- defer: 0
- reject: 6
- addressed_findings:
  - `[high]` `[patch]` `_TOKEN_SHAPE_PATTERNS`'s `ghp_`/`AKIA` patterns used exact-length quantifiers (`{36}`/`{16}`), so a real token LONGER than the hardcoded length left a trailing plaintext fragment after redaction (`"***REDACTED***aaaa"`) -- a real leak in the story's own central security mechanism. Verified live. Fixed: changed to open-ended `{36,}`/`{16,}` and added a leading `(?<![A-Za-z0-9_])` boundary to all 4 patterns (also fixes the paired over-redaction finding below). Added `test_token_longer_than_the_hardcoded_length_is_fully_redacted`.
  - `[high]` `[patch]` The output dict's `"story_key"` field name itself ends in the `_KEY` suffix `core.policy.is_secret_key` matches, so every real `to_redacted(build_gate_record(...))` call silently redacted the record's own story identifier to `***REDACTED***` -- defeating "retrievable per story", the exact AC this field exists for. Self-discovered while adding the end-to-end pipeline test the review recommended (below) -- the test failed with `assert '***REDACTED***' == '2.6'`, exposing the collision live. Fixed: renamed the OUTPUT key to `"story"` (the function parameter stays `story_key`); updated `schemas/gate-record.json` and all referencing tests.
  - `[medium]` `[patch]` No leading word-boundary on `sk-`/`ghp_`/`AKIA`/`github_pat_` meant they matched mid-word, so an ordinary value like a `tree_revision` `"risk-8f3a9b2c1d4e5f6a7b8c9d0e1f2a3b4c"` had its trailing hex corrupted as if `sk-...` were a leaked secret. Verified live. Fixed by the same boundary-assertion change as the high finding above. Added `test_ordinary_word_containing_a_token_prefix_mid_word_is_not_redacted`.
  - `[medium]` `[patch]` The AD-34 meta-test's bare-`str` detector (`_bare_str_param_violations`) recognized only a literal `ast.Name(id="str")` annotation, so an unannotated parameter or an `Optional[str]`/`str | None` union on a future egress port would silently pass the one structural guarantee AD-34 depends on. Fixed: extended detection to also flag no-annotation and `Optional[str]`/`str | None` unions (documented remaining bounds: `*args`/`**kwargs`, `str` nested in a container, or reached through a type alias -- none appear on any port today). Added 3 new self-tests plus a regression test proving the real shipped `RecordPort` produces zero false positives.
  - `[medium]` `[patch]` A nested `set`/`bytes`/`datetime` (or any non-JSON-safe value) anywhere in an otherwise-valid `Mapping` payload crashed `to_redacted()` with `json.dumps`'s own unannotated `TypeError` ("Object of type set is not JSON serializable") rather than the function's documented failure mode. Verified live. Fixed: wrapped the `json.dumps` call, re-raising a `TypeError` naming the value, mirroring `core.model.Envelope.__post_init__`'s existing "wrap json.dumps's failure" precedent. Added `test_to_redacted_raises_type_error_for_a_non_json_serializable_value`.
  - `[medium]` `[patch]` `_validate_command_report` enforced only the 3 required keys, silently accepting an unrecognized key (which would only fail much later, and only in a test, against the packaged schema's own `additionalProperties: false`) and never type-checking `stdout`/`stderr` even though the schema types both as `string`. Fixed: added a closed-key-set check (reject anything outside `command`/`returncode`/`resolvable`/`stdout`/`stderr`) and a `str`-type check for `stdout`/`stderr` when present. Added 3 new parametrized rejection cases; the previously-raised shallow-copy-aliasing concern (a mutable `stdout`/`stderr` value) is now moot by construction, since every permitted key's value is a validated immutable scalar.
  - `[medium]` `[patch]` `LocalFs.write_redacted_atomic` performed no type check on `payload`, so a caller passing e.g. a bare `str` or `None` crashed with a raw `AttributeError` on `payload.text` instead of the documented contract. Verified live. Fixed: added an `isinstance(payload, Redacted)` check raising `TypeError`. Added a parametrized regression test in `test_fs_local.py`.
  - `[low]` `[patch]` `build_gate_record`'s timestamp-rejection message was identical ("must be UTC (zero tz offset)") whether the input had a non-zero real offset or NO timezone information at all -- conflating "wrong timezone" with "forgot a timezone" made the more common real mistake harder to diagnose. Fixed: split into two distinct messages, checking `utcoffset() is None` first. Added 2 tests asserting the distinct messages.
  - `[low]` `[patch]` `ports/__init__.py`'s docstring restated `EGRESS_PORTS`'s exact literal contents as prose, with nothing keeping the two in sync as ports are added/reclassified. Fixed: removed the literal duplication, pointing at `core.egress.EGRESS_PORTS` directly instead.
  - `[low]` `[patch]` No test composed `build_gate_record` -> `to_redacted` -> `RecordPort.write_redacted_atomic` end-to-end; the 3 pieces were only unit-tested in isolation. Added `test_end_to_end_pipeline_redacts_a_leaked_token_and_writes_a_schema_valid_file` (which is what surfaced the `story_key`/`_KEY` collision high finding above).
  - `reject` (6): "`Redacted` performs no validation that its `text` actually came from `to_redacted()`" -- the module's own docstring already discloses this precisely ("nothing stops a caller from wrapping already-secret text directly... What DOES stop that is structural"); it is a declared type-boundary, not a mechanism, matching AD-34's own AC wording ("egress ports accept only a Redacted payload type"), not "Redacted is tamper-proof". "`EGRESS_PORTS` is a plain mutable `dict`, not `MappingProxyType`-wrapped" -- matches `DEFAULT_POLICY`'s/`GATE_MODE_AUTONOMY_LABELS`'s own established un-proxied precedent in this same package, and Story 2.5's own review explicitly rejected this identical complaint for the sibling registry. "`build_gate_record` ships a large validation surface with zero real caller" -- relitigates this story's own spec-approved, precedent-matching scope decision (Design Notes: "Why `cli/gate.py` is untouched"), not a new defect. "Two redaction mechanisms coexist with no mechanical guardrail steering callers to the correct one" -- already named and justified in this story's own Design Notes and logged as a tracked tension in `deferred-work.md`, not a silent gap. "`stdout`/`stderr` command-report fields are aliased, not deep-copied" -- resolved by construction once the medium patch above validates both as `str` (immutable): no permitted key's value can be a mutable object anymore. "A self-referential dict/list (cycle) causes `RecursionError` instead of a reported error" -- requires a contrived, self-inflicted cyclic input `build_gate_record` itself could never produce (it only ever builds flat dicts of scalars); defending against an input with no real call path in this codebase is speculative hardening beyond this story's scope.

### 2026-08-03 — Review pass (follow-up)
- intent_gap: 0
- bad_spec: 0
- patch: 10 (high 1, medium 3, low 6)
- defer: 4
- reject: 8
- addressed_findings:
  - `[high]` `[patch]` **The token-shape fixture did not match either dominant real-world API-key format, so both passed through in FULL PLAINTEXT.** `sk-[A-Za-z0-9]{20,}` requires 20 *contiguous* alnum characters after `sk-`; an OpenAI project key (`sk-proj-<48>T3BlbkFJ<48>`) and an Anthropic key (`sk-ant-api03-<40>-<40>`) both place a `-` within the first 8 characters. Verified live: `_redact_string()` returned both unchanged. This is the credential shape a Marshal gate record is *most* likely to capture, since Marshal's own agent sessions authenticate with one. The same gap leaked the TAIL of any separated token (`"sk-"+"c"*25+"-"+"d"*25` → `"***REDACTED***-ddddd…"`) — a sentinel that made the record *look* redacted while half the secret sat beside it, which is the same defect class the previous pass believed it had closed with `{20,}`. Fixed: added a separator-tolerant `sk-[A-Za-z0-9_-]{40,}` pattern ordered BEFORE the contiguous one (order is load-bearing — reversed, the contiguous pattern eats the leading run and destroys the `sk-` prefix the tolerant one needs, re-opening the tail leak). The 40-char floor is deliberate: real provider keys far exceed it, while an ordinary hyphenated value merely starting with `sk-` almost never reaches 40 unbroken `[A-Za-z0-9_-]` characters. Added 3 tests (both real formats, the separated-tail regression, and an over-redaction control proving `pytest -k sk-test-selector` survives).
  - `[medium]` `[patch]` Mapping KEYS were never shape-scanned — only values — so a token-shaped key was written verbatim. Verified live: `to_redacted({"ghp_"+"a"*36: "v"})` emitted the credential as a JSON key. Realistic for any future caller folding a captured environment, header map, or URL-keyed map into a record. Fixed: `_redact` now shape-scans `str` keys, while a key matching `is_secret_key` keeps its NAME (the name is not the secret) so records stay findable. Documented the one bound: two distinct token-shaped keys collapse to a single sentinel key. Added 3 tests.
  - `[medium]` `[patch]` `_validate_command_report` had no cross-field consistency check, so a self-contradictory entry — `resolvable: False` **and** `returncode: 0` **and** `stdout: "all good"` — was accepted *and* validated clean against the packaged schema, whose own prose documents both invariants (`returncode` is "null when the command never ran"; stdout/stderr "present only when resolvable is true") but enforced neither. For a record whose entire purpose is proving months later what was checked, an internally false entry is worse than a rejected one. Fixed: enforced both directions. Verified `core.gate.classify_outcome` — the sole real producer — already satisfies them, and added a test pinning that so the check can never reject its own upstream. Added 5 tests.
  - `[medium]` `[patch]` `json.dumps` defaults to `allow_nan=True`, so a non-finite float was serialized as a bare `NaN`/`Infinity` token — not valid RFC-8259 JSON, unreadable by any strict parser (jq, Go, Rust) — and written to disk *silently*, instead of the `TypeError` the function's own docstring promises. Verified live. Fixed: `allow_nan=False` plus `ValueError` added to the wrap. Added 3 tests.
  - `[low]` `[patch]` The schema's `timestamp` was a bare `"type": "string"`, so the durable `$id`-bearing contract green-lit records `build_gate_record` itself rejects (`"yesterday afternoon"`, a `+05:00` offset). An asymmetry, not a policy: `story` carries a pattern and `tree_revision`/`command` carry `minLength`. Verified live. Fixed: added a UTC ISO-8601 pattern. Added 6 tests (3 rejection, 3 acceptance across `Z`/`+00:00`/fractional-seconds forms).
  - `[low]` `[patch]` `LocalFs.write_redacted_atomic` type-guarded `payload` but not `path`, so a `str` path still escaped as a raw `AttributeError: 'str' object has no attribute 'parent'` — the exact failure class the `payload` guard was added for one pass earlier. Verified live. Fixed symmetrically. Added 3 tests.
  - `[low]` `[patch]` The AD-34 meta-guard iterated only `ast.FunctionDef`, so an `async def` egress method with a bare-`str` parameter produced ZERO violations; separately, `Any`/`object` annotations were invisible, an escape hatch that accepts a bare string as readily as `str`. Both verified live against synthetic ports. Fixed both; added 4 tests.
  - `[low]` `[patch]` `_port_modules()` used a non-recursive `glob("*.py")` while this same module's guard-(3) surface used `rglob`, so a Protocol in a `ports/` subpackage escaped both the registry-completeness and bare-`str` guards — and the module's otherwise-meticulous Bounds section did not state it. Fixed to `rglob`; added a test.
  - `[low]` `[patch]` `schemas/gate-record.json`'s `description` contradicted itself inside one sentence — "the shape a RecordPort implementation persists **AFTER** … `to_redacted()`" vs "this schema describes the **pre-redaction** dict shape". These are different documents, and this is the durable contract a future consumer reads. Fixed: it is the pre-redaction shape; the description now also states why a redacted record still validates (redaction replaces string content, never adds/removes/retypes a field).
  - `[low]` `[patch]` `test_redacted_is_frozen` used `pytest.raises(Exception)` — the only such usage in the 1074-test suite — which passes on any exception, including an unrelated `AttributeError` from a typo, so it would keep passing if the dataclass stopped being frozen. Fixed to `dataclasses.FrozenInstanceError`.
  - `defer` (4): the `FsPort`/`VcsPort` non-egress classification vs. AD-34's "durable or third-party sink … any persisted-record write" criterion (with the verified one-line `LocalFs.write_text_atomic` bypass) — **pre-existing**: both port docstrings have declared themselves non-egress since Story 1.4, and this story only transcribed them; `is_secret_key`'s leading-underscore suffix rule missing bare `password`/`token`/`secret`/`authorization` — spec-mandated reuse, `core/policy.py` is out of surface; AD-34's "no egress **adapter** accepts a bare string" vs. the guard scanning only `ports/`; and `ports/process.py`'s now-false "`core/egress.py` … does not exist in the tree yet" plus the four sibling port files' duplicated classification prose — all in files this story's Never clause forbids touching.
  - `reject` (8): "the `deferred-work.md` the docstring cites does not exist / has no Story-2.6 entry" — **factually wrong**: the file exists and carries both promised entries (the reviewer searched `planning-artifacts/deferred-work-ledger.md`, a different project-level ledger, and did not follow the `implementation-artifacts` symlink). "A genuine token preceded by an alnum/underscore (`GITHUB_TOKEN_ghp_…`) survives" and "an ordinary value preceded by `-`/`/`/a non-ASCII letter (`feature-sk-…`, `tâsk-…`) is over-redacted" — the two are the *same* lookbehind knob pulled in opposite directions; the previous pass tuned it deliberately, both inputs are contrived, and either "fix" re-opens the other. "`EGRESS_PORTS` is a mutable `dict`, not `MappingProxyType`" — explicitly rejected by the previous pass with in-package precedent (`DEFAULT_POLICY`, `GATE_MODE_AUTONOMY_LABELS`) and by Story 2.5's review for the sibling registry; re-litigating a settled decision. "A self-referential or 2000-deep payload raises `RecursionError`, not the documented `TypeError`" — also previously rejected: requires a contrived, self-inflicted input `build_gate_record` can never produce (it only ever builds flat dicts of scalars). "The registry is keyed by bare class name, not module-qualified" — speculative; no duplicate-named port exists or is planned, and the meta-test would surface the collision the moment one did. "A mixed-key-type payload gives an imprecise diagnostic" — the failure is contained and correctly typed; the message names a real cause. "The five-port registry assertion is duplicated across the unit and meta suites" — deliberate belt-and-braces on the AC's central claim, one trivial line each.

### 2026-08-03 — Review pass (follow-up #2)
- intent_gap: 0
- bad_spec: 0
- patch: 13 (high 1, medium 4, low 8)
- defer: 2 (medium 1, low 1)
- reject: 9
- addressed_findings:
  - `[high]` `[patch]` **The tail leak closed in each of the two previous passes was still open in two other shapes — a partial credential sat in plaintext beside a sentinel that made the record look redacted.** Both verified live. (a) `"sk-" + "c"*25 + "-" + "d"*12` → `"***REDACTED***-dddddddddddd"`: the separated run is 38 characters, UNDER the tolerant `sk-[A-Za-z0-9_-]{40,}` pattern's 40-char floor, so the contiguous `sk-[A-Za-z0-9]{20,}` matched the leading run alone — and the previous pass's own regression test happened to pick a 51-character run, clearing the floor and never exercising the gap it was written for. (b) `"ghp_" + "a"*36 + "sk-" + "b"*45` → `"***REDACTED***-bbbb…"`: `ghp_[A-Za-z0-9]{36,}` greedily ate the `a`s AND the following `sk`, destroying the `sk-` prefix the next pattern needed. Both are the same defect class as the previous two passes' high findings, which is why the fix this time is structural rather than another point patch on one quantifier: a trailing `_TOKEN_RUN_TAIL` (`[A-Za-z0-9_-]*`) on every pattern, so whichever pattern fires consumes the WHOLE adjoining token-ish run and no partial tail can survive. It can only ever extend a substitution that was already going to happen, so it adds no over-redaction risk to a value not already classified as a token — verified against 8 controls (`pytest -k sk-test-selector`, `risk-8f3a…`, `feature/sk-thing`, `AKIA is a prefix`, …), all unchanged, while all 5 real key formats redact whole. Added 6 tests (5 parametrized tail lengths spanning the former gap, plus the adjacent-token case).
  - `[medium]` `[patch]` `build_gate_record` accepted four legitimate UTC ISO-8601 spellings its own packaged schema rejects — a missing seconds field (`2026-08-03T00:00+00:00`), the compact offsets `+0000`/`+00`, and the basic form `20260803T000000Z` — because `datetime.fromisoformat` is far more permissive on Python 3.11+ than the pattern the previous pass added. Verified live in both directions. A well-behaved caller therefore wrote a durable, `$id`-bearing record that no consumer validating against the shipped contract would accept, while that schema's own description claimed "the pattern enforces what `build_gate_record()` itself enforces". Fixed: the producer now matches `_TIMESTAMP_PATTERN`, kept character-for-character identical to the schema's, checked LAST so the two more specific diagnostics (no timezone / non-UTC offset) still win for the mistakes they name. Added 8 tests including one pinning the two pattern strings equal, and the accept direction the previous pass never covered.
  - `[medium]` `[patch]` The schema — the durable contract a non-Python consumer reads — documented both `commandReport` cross-field invariants in prose (`returncode` is "null when the command never ran"; stdout/stderr "present only when resolvable is true") but enforced neither, so the self-contradictory entry the previous pass taught the *producer* to reject still validated clean against the *contract*. Verified live. Fixed with an `allOf`/`if-then-else`; verified it still accepts all three shapes `core.gate.classify_outcome` really emits. Added 6 tests asserting producer and schema now reject and accept the same entries.
  - `[medium]` `[patch]` A Mapping key that was BOTH secret-shaped and token-shaped emitted the raw credential verbatim as a JSON key: the `is_secret_key` branch replaced the value and `continue`d before the key ever reached `_redact_string`, so `{"ghp_"+"a"*36+"_TOKEN": "v"}` wrote the token out. Verified live. This is the one case `_redact`'s own docstring claims is rewritten. Fixed in one line; added a regression test plus a control proving an ordinary secret-shaped key still keeps its NAME (so records stay findable).
  - `[medium]` `[patch]` The AD-34 guard filtered `__init__.py` out by name, so a Protocol declared directly in `ports/__init__.py` escaped guards (1) and (2) entirely — while producing violations when parsed directly. Found independently by both reviewers; verified live. That file is precisely where the Story-1.1 registry placeholder lived and where a future shared base Protocol or re-export would naturally go, and the module's otherwise-meticulous Bounds section did not state the blind spot. Fixed (stop filtering) and documented; added a test.
  - `[low]` `[patch]` The bare-`str` detector compared a string annotation to the literal `"str"`, so the QUOTED union forms `"str | None"`/`"Optional[str]"` produced zero violations while their unquoted equivalents fired correctly — the same escape-hatch class as the `Any`/`object` gap the previous pass closed. Verified live. Fixed by parsing a string annotation and recursing; added 4 tests, including a control proving a stringified `"Redacted"` (the real `from __future__ import annotations` shape) stays clean.
  - `[low]` `[patch]` `_validate_command_report`'s unknown-key diagnostic did `sorted(unknown)`, which raises its own bare `TypeError` for a Mapping carrying both `str` and non-`str` keys — masking the `ValueError` the validator documents for every malformed-input case. Verified live. Fixed to `sorted(map(repr, unknown))`; added a test.
  - `[low]` `[patch]` `test_port_scan_is_recursive` asserted `"rglob" in inspect.getsource(_port_modules)`, which passes for any implementation merely MENTIONING the string — including a `# was rglob, now glob` comment above a non-recursive call — so the regression it names was not actually guarded. Fixed: `_port_modules` takes an injectable `root`, and the test now proves recursion behaviorally against a `tmp_path` subpackage (which is also what made the `__init__.py` test above possible).
  - `[low]` `[patch]` The schema's `scope_check_verdict` enum hand-duplicates `core.model.Verdict`'s six values with nothing keeping them in sync: `build_gate_record` validates against `Verdict`, the schema against its own frozen list, so adding a seventh member would ship a producer emitting schema-invalid records with the whole suite green. Added the missing tripwire test.
  - `[low]` `[patch]` Guard (3) recognized only the literal `_TOKEN_SHAPE_PATTERNS` name, so the most natural way to hand-roll redaction — pasting `re.compile(r"ghp_[A-Za-z0-9]{36,}")` into another module — was invisible to the very guard whose docstring names that threat ("no call site can hand-roll its own redaction against a COPY of this vocabulary"). Fixed by also flagging a copied regex literal (a known prefix immediately followed by a character class); added 2 tests including a control proving prose, fixtures and `pytest -k sk-…` selectors do not trip it.
  - `[low]` `[patch]` `RecordPort`'s docstring promised "this port adds no new failure mode, only a narrower accepted payload type", but the sole implementation grew two `TypeError` contract guards over the previous two passes — so a caller writing `except FsError` around the only failure the port declares crashes instead of handling it. Docstring corrected to state both.
  - `[low]` `[patch]` `LocalFs`'s class docstring still read "``ports.FsPort``'s sole implementation" though it now also implements `RecordPort`; only the module-level docstring was updated when `write_redacted_atomic` landed. It is the one line a reader checks to learn what an adapter implements — and its inaccuracy is what makes the dual-protocol egress bypass (tracked in `deferred-work.md`) easy to miss, so the corrected docstring names that bypass too.
  - `[low]` `[patch]` `Redacted.__post_init__` raised `ValueError` where the other two type guards in the same three-call pipeline (`to_redacted`'s non-Mapping payload, `write_redacted_atomic`'s non-`Redacted`/non-`Path` arguments) both raise `TypeError` for the identical "wrong type supplied" category, so a caller wrapping the pipeline in one `except TypeError` handled two of three failure points. Changed to `TypeError`; test updated.
  - `defer` (2): gate-evidence records land group- and world-readable (`0o664`) because `write_redacted_atomic` reuses `write_text_atomic`'s general-purpose `0o666` primitive — verified live, but pre-existing in Story 1.4's primitive and out of a surface whose Always clause mandates "no new write mechanics, only a type boundary"; and `pixi run --frozen -e pyforge-ci pyforge-deps-test`'s 2 failures (both `pyforge-steward`, both the same undeclared `age` dependency), definitively not caused by this story — the diff's 8 files are all under `src/shared/packages/pyforge-marshal/` — but not previously logged, which the spec's own Verification block requires.
  - `reject` (9): "`EGRESS_PORTS` is a mutable `dict`, not `MappingProxyType`" — now raised by a third reviewer and rejected for the third time, with in-package precedent (`DEFAULT_POLICY`, `GATE_MODE_AUTONOMY_LABELS`) and Story 2.5's own review of the sibling registry. "A self-referential or 2000-deep payload raises `RecursionError`, not the documented `TypeError`" — also a third raising, also previously rejected twice: it needs a contrived, self-inflicted input `build_gate_record` can never produce. "`LocalFs` satisfies both `RecordPort` and `FsPort` against the identical sink, so the AD-34 boundary is one method call wide" / "`is_secret_key`'s vocabulary is too narrow, and a `KEY=value` pair inside captured `stdout` gets shape-scanning only" / "the guard scans `ports/` but AD-34's sentence says `adapter`" — all three are already tracked in `deferred-work.md` with accurate evidence (the Blind Hunter independently re-verified the first and confirmed the ledger entries truthful); re-reporting is not a new finding. "Redaction is silent and untelemetered, so an over-redacted record is indistinguishable from a clean one" — a real evidence-quality question, but the remedy is a new field on a closed `additionalProperties: false` durable schema, which is the scope expansion AD-27 forbids a machine-drafted spec from making. "The `AKIA` pattern redacts the public access key ID and passes the actual secret access key" — the four token shapes are mandated verbatim by this story's own Boundaries clause, and the AWS secret access key is 40 characters of prefix-less base64, so a pattern for it would redact essentially every hash, revision and digest in every record. "The field-NAME half of redaction can never fire on the closed record shape this story ships" — true but not a defect: `to_redacted` is a general-purpose serializer for any payload and the gate record is one caller of it. "The meta-guards resolve their scan surface from `pyforge.marshal.__file__`, which in a bmad-loop worktree points at the main checkout rather than the branch under review, so the registry guard is not enforced on a feature branch" — **verified FALSE** rather than merely rejected: run under this story's own verification command, `pixi run --frozen -e pyforge-marshal python -c "import pyforge.marshal; print(pyforge.marshal.__file__)"` resolves inside the worktree, so the guards do scan the branch.

### 2026-08-03 — Review pass (follow-up #3)
- intent_gap: 0
- bad_spec: 0
- patch: 11 (high 1, medium 3, low 7)
- defer: 2 (medium 1, low 1)
- reject: 8
- addressed_findings:
  - `[high]` `[patch]` **Four of the five GitHub token prefixes, and the AWS temporary-credential prefix, were absent from the vocabulary entirely — each passed through in FULL PLAINTEXT while its covered sibling redacted.** Found independently by both reviewers, verified live: `to_redacted({"stderr": "https://x-access-token:ghs_" + "A"*36 + "@github.com/o/r.git"})` returned the URL verbatim, and so did `gho_`/`ghu_`/`ghr_` and `ASIA`+16. `ghp_` is only the classic USER PAT; the identical 36-character body ships under `ghs_` (App/Actions installation token — what `GITHUB_TOKEN` and `gh` carry, and what `git` echoes inside the remote URL of a failed push, straight into a verify command's captured stderr), `gho_` (OAuth user token, what a logged-in `gh` stores), `ghu_` and `ghr_`. `ASIA` is the AWS STS temporary key ID, byte-identical in shape to `AKIA` and what anything assuming a role actually uses. Distinct from the previously-rejected "AWS secret access key" finding: these are the SAME four vocabularies spelled completely, not new shape classes, and the implementation had already established the precedent of completing a vocabulary (the separator-tolerant `sk-` pattern). Fixed: `ghp_` → `gh[pousr]_`, `AKIA` → `(?:AKIA|ASIA)`. Added 7 tests; the meta-guard's own `_COPIED_TOKEN_REGEX` was widened to match, so a copy of a newly-covered prefix cannot evade guard (3).
  - `[medium]` `[patch]` **The egress module printed unredacted payloads in its own exception messages.** Verified live: `to_redacted("token=sk-ant-api03-…")` raised `TypeError: payload must be a Mapping, got 'token=sk-ant-api03-<the whole key>'`, and `_validate_command_report`'s four `{entry!r}` echoes printed a command report *including its captured `stdout`*. `cli/main.py` catches only `SystemExit`/`KeyboardInterrupt`, so these escape as a raw traceback on stderr, which the harness captures and logs — the one module whose stated purpose is keeping credentials out of a sink leaked them itself on every contract-violation path. Fixed: whole-payload echoes now name the TYPE only (a rejected payload is maximally secret-bearing and may carry a secret matching no known shape, so shape-scanning it is not enough); individual values go through a new `_safe_repr` that reuses `_redact_string`, so diagnostics get the same redaction the record does. Same fix applied to `LocalFs.write_redacted_atomic`'s `payload` guard. Added 4 tests.
  - `[medium]` `[patch]` Every date/time component in the shared `_TIMESTAMP_PATTERN` was a bare `[0-9]{2}`, so the pattern — and therefore the packaged schema, pinned character-for-character to it — green-lit `2026-13-45T99:99:99Z`; worse, `2026-08-03T24:00:00Z` passed BOTH the schema and the producer while `datetime.fromisoformat` silently resolves hour 24 to `2026-08-04T00:00:00+00:00`, i.e. a durable evidence record whose stored text and meaning disagree by a day. Verified live in both directions. Fixed: real ranges on month/day/hour/minute/second in both spellings (the pinning test keeps them identical). Added 5 parametrized producer+schema rejection tests.
  - `[medium]` `[patch]` The token lookbehind was `(?<![A-Za-z0-9_])`, which blocked `_` — the most common token-ADJACENT separator in env-var-shaped text — so `"GITHUB_TOKEN_ghp_" + "a"*36` passed through in full plaintext. Verified live. The previous pass rejected this as "the same knob pulled in opposite directions; either fix re-opens the other"; that reasoning does not hold for the `_` half specifically, and this pass verified why: every over-redaction control in the suite (`risk-8f3a…`, `pytest -k sk-test-selector`, `feature/sk-thing`, `AKIA is a prefix`) has an ALNUM character before the prefix, so `(?<![A-Za-z0-9])` still blocks all of them. Fixed and pinned with a control test asserting all five controls survive unchanged.
  - `[low]` `[patch]` The schema's top-level description claimed redaction "never adds, removes or retypes a field", which is false for the general `to_redacted` serializer: two DISTINCT token-shaped mapping keys both rewrite to the sentinel and collapse into one entry, dropping a field (verified live — `_redact`'s own docstring already documented this bound; the durable contract asserted the opposite). Fixed: the claim is now scoped to records `build_gate_record` produces (whose field names are fixed and none token-shaped), with the general-case exception stated.
  - `[low]` `[patch]` The schema's timestamp description claimed the producer/schema symmetry was "literally true in BOTH directions". Still false: `2026-02-30T12:00:00Z`, `2026-13-45T99:99:99Z` and `0000-00-00T00:00:00+00:00` all validated against the schema and all raise `ValueError` from `build_gate_record`, because the producer additionally runs `fromisoformat`. The component-range fix above closes all but calendar validity, which a regex cannot express. Fixed: the description now states the one remaining asymmetry instead of claiming it away, and a test pins the claim in both directions so it cannot silently rot.
  - `[low]` `[patch]` `build_gate_record`'s "canonical spelling" rejection message named a narrower form (`YYYY-MM-DDTHH:MM:SS[.ffffff]`) than the pattern accepts — a space in place of the `T`, and any number of fractional digits, both verified accepted — so a caller could not predict what would be taken. Message corrected to describe the real accepted set.
  - `[low]` `[patch]` `tree_revision` and `command` used `== ""`, admitting a whitespace-only value: verified live that a record could identify the evaluated tree state as `"   "` — nothing, in a record whose whole purpose is proving what was checked. Fixed with `.strip()` on both, plus a `"pattern": "\\S"` on both schema fields so producer and contract reject the same values. Added 4 tests.
  - `[low]` `[patch]` `LocalFs.write_redacted_atomic` type-guarded `path` but not its shape, so `Path("/")`/`Path(".")` escaped as `ValueError: PosixPath('/') has an empty name` from `_tmp_sibling` — which `write_text_atomic`'s `except OSError` does not catch, so it satisfied neither failure mode this method and `ports/record.py` document (`TypeError` or `FsError`). Verified live. Fixed with an `FsError` guard; added 2 tests.
  - `[low]` `[patch]` Three gaps in the AD-34 bare-`str` meta-guard, each verified live against synthetic ports: `Annotated[str, ...]` (a `str` at runtime and to a type checker) produced zero violations; `*args: str`/`**kwargs: str` were a stated bound but accept a bare string as readily as a positional parameter; and a method declared under `if TYPE_CHECKING:` — an ordinary way to spell a Protocol's surface — was invisible because the guard iterated `cls.body` directly. All three fixed, plus same-module base-class resolution so a bare-`str` method inherited from a shared base Protocol is now caught (cross-module bases remain a stated bound, deferred). Added 8 tests including two controls; the Bounds docstring was rewritten to match what the guard now actually does.
  - `[low]` `[patch]` Two guard-quality defects: guard (3)'s single shared assertion message told a module that pasted `re.compile(r"ghp_[A-Za-z0-9]{36,}")` — and never mentions `_TOKEN_SHAPE_PATTERNS` — that it "references `_TOKEN_SHAPE_PATTERNS`", sending the reader to grep for a symbol its source does not contain (fixed by carrying the cause alongside the line number); and guard (1)'s "guard is alive" self-test asserted *around* the guard rather than through it, so it would have stayed green if the real test's surface stopped being fed by `_all_protocol_class_names` — the same shape a previous pass already patched out of `test_port_scan_is_recursive` (fixed by extracting `_unclassified_ports(root=)` and exercising it behaviorally over a synthetic tree, in both the fires and stays-silent directions). Also added the missing test that a REDACTED record still validates against the schema — the one claim linking the two documents, previously unguarded.
  - `defer` (2): `write_text_atomic` never `fsync`s the temp fd or the parent directory, so the evidence record gets atomic VISIBILITY but not durability — a host crash right after `marshal` returns can leave it absent or empty, which is a weaker guarantee than `RecordPort`'s docstring implies; pre-existing in Story 1.4's primitive, out of a surface whose Always clause mandates "no new write mechanics", and pairs with the already-logged file-mode entry. And the meta-guard's remaining inability to resolve a base Protocol imported from ANOTHER module (same-module bases were fixed in this pass) — closing it properly means a runtime-`__mro__` rewrite of a spec-declared structural contract, which interacts with the already-logged `ports/`-vs-`adapters/` scan-surface entry.
  - `reject` (8): "the tail leak is still open for a separator outside `[A-Za-z0-9_-]`" — verified true (`"sk-"+"c"*25+"."+"d"*25` leaves `.ddd…`), but genuinely different from the three prior high findings, which involved `-`, a separator real provider keys DO use: none of the five covered formats admits `.`/`/`/`:`, so the "tail" in that construction is not credential material, while extending `_TOKEN_RUN_TAIL` across those characters would eat the rest of a sentence after a token or the path after a URL — real over-redaction bought with no real coverage. "An `sk-` value whose runs are all under 20 and total under 40 is not redacted at all" — inside the deliberate, documented 40-char floor tradeoff; every real provider key far exceeds it. "The record has no findings or aggregate-verdict field, so it cannot prove what the gate SAID" — the AC enumerates exactly the five fields shipped ("commands run, exit codes, scope-check verdict, tree revision, and a UTC ISO-8601 timestamp"); adding a field to a closed `additionalProperties: false` durable schema is the scope expansion AD-27 forbids a machine-drafted spec from making. "`scope_check_verdict` is the only parameter with no `isinstance` guard" — `Verdict(<non-str>)` already raises, and is already wrapped into the documented `ValueError`; the finding is speculative about a future change to `Verdict`. "The two new test modules resolve the package by different strategies, and nothing asserts the schema ships in the distribution" — both resolve identically under the editable install the gate uses, and `[tool.hatch.build.targets.wheel] packages = ["src/pyforge"]` ships `gate-record.json` exactly as it already ships `policy.json`/`envelope.v1.json`. "The filename/`$id` convention is broken (`gate-record.json` ↔ `gate-record.v1`)" — factually the opposite: `policy.json` ↔ `policy.v1` is the identical shape already in the tree, so the new file matches an existing precedent rather than breaking one. "`EGRESS_PORTS` is a mutable `dict`, not `MappingProxyType`" — a FOURTH raising of a decision settled with in-package precedent (`DEFAULT_POLICY`, `GATE_MODE_AUTONOMY_LABELS`) and by Story 2.5's review of the sibling registry. "A self-referential or 2000-deep payload raises `RecursionError`, not the documented `TypeError`" — also a fourth raising, previously rejected three times: it needs a contrived, self-inflicted input `build_gate_record` can never produce.

## Design Notes

**Why `cli/gate.py` is untouched.** Epics.md's declared Surface for this story omits it, `core/gate.py`, `ports/vcs.py`, and `adapters/vcs_git.py` -- and Story 2.4 already set the precedent of shipping a fully-tested pure function (`classify_doc_only_declaration`) with zero `cli/gate.py` wiring, landing `done` with `followup_review_recommended: false`. Live wiring here would additionally need a `VcsPort` method returning a tree revision (none exists) and a real scope-check verdict (Story 2.3, blocked on S-3.2) -- both genuinely out of reach without widening the declared surface, which AD-27 forbids a machine-drafted spec from doing.

**Why two redaction mechanisms coexist.** `core/policy.py::redact()` (Story 1.3) redacts by field NAME for policy-value DISPLAY (`cli/config.py`); `core/egress.py::to_redacted` is the NEW, broader AD-34 serializer for durable records, reusing `policy.is_secret_key`/`REDACTED_SENTINEL` rather than inventing a second vocabulary, but adding shape-pattern scanning `policy.redact()` never had. `cli/config.py --materialize`'s own persisted-record write is a real, pre-existing AD-34 gap this story doesn't retrofit (out of surface) -- named here and in `deferred-work.md`, not silently left unmentioned.

**Why the registry lives in `core/egress.py`, not scattered per-port-file.** `ports/__init__.py`'s Story-1.1 placeholder said "each port will declare egress: true|false", but the AC requires ONE registry -- and a per-file declaration importing `Redacted` from `core.egress` while `core.egress` also imports that port module would risk a cycle. Keying the registry by class-name STRING (not an imported class reference) avoids `core/egress.py` needing to import `ports/*` at all; only the meta-test (test code, outside the package's own layering rules) imports both sides.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` -- expected: all tests green, including the new `test_egress.py`/`test_fs_local.py`/`test_ad34_egress_registry_completeness.py` cases, zero regressions.
- `pixi run --frozen -e pyforge-ci pyforge-deps-test` -- expected: green, or only the same pre-existing unrelated failures already logged in `deferred-work.md`.

## Auto Run Result

Status: `done` (review pass, follow-up #3)

**Implemented change.** No new feature work; this was a review-only pass over the
already-shipped Story 2.6 diff (`613e5242` → HEAD). Two reviewers (Blind Hunter,
Edge Case Hunter) ran in parallel against the full 2120-line diff. 11 findings
were patched, 2 deferred, 8 rejected; no `intent_gap` and no `bad_spec`, so no
spec amendment or implementation loopback was triggered.

**Files changed.**
- `core/egress.py` — completed the GitHub (`gh[pousr]_`) and AWS (`AKIA|ASIA`)
  token vocabularies; dropped `_` from the token lookbehind; added `_safe_repr`
  and stopped every diagnostic echoing an unredacted payload; real component
  ranges in `_TIMESTAMP_PATTERN`; `.strip()` on `tree_revision`/`command`;
  corrected the timestamp rejection message.
- `adapters/fs_local.py` — `FsError` guard for an empty-name `Path`; the
  `payload` type diagnostic no longer echoes the rejected value.
- `schemas/gate-record.json` — matching component ranges in the timestamp
  pattern, `"pattern": "\\S"` on `tree_revision`/`command`, and two false
  description claims (the redaction invariant, the "true in BOTH directions"
  producer/schema symmetry) replaced with what is actually true.
- `tests/unit/test_egress.py` — +23 tests covering the vocabulary, the
  diagnostic-leak fixes, the component ranges, blank values, the stated
  calendar-validity asymmetry, and a redacted record validating against the
  schema.
- `tests/unit/test_fs_local.py` — +3 tests (empty-name path, payload
  diagnostic).
- `tests/meta/test_ad34_egress_registry_completeness.py` — guard (2) now
  detects `Annotated[str, ...]`, `*args`/`**kwargs`, methods under `if
  TYPE_CHECKING`, and same-module inherited bases; guard (3) reports the
  correct cause per branch; guard (1)'s self-test runs the guard behaviorally;
  `_COPIED_TOKEN_REGEX` tracks the widened vocabulary; Bounds docstring
  rewritten to match. +9 tests.

**Review findings breakdown.** patch 11 (high 1, medium 3, low 7); defer 2
(medium 1, low 1); reject 8. Full detail in the Review Triage Log entry above.
The one high finding — five real credential prefixes passing in full plaintext
through the module whose sole purpose is preventing that — was found
independently by both reviewers and verified live before and after the fix.

**Verification.**
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` → **1141 passed,
  8 deselected** (baseline 1106; +35 new tests, zero regressions).
- `pixi run --frozen -e pyforge-ci pyforge-deps-test` → 2 failed, 58 passed —
  both `pyforge-steward`/`age`, byte-identical at this story's baseline and
  already logged in `deferred-work.md`. This story's diff touches only
  `src/shared/packages/pyforge-marshal/`.
- Direct re-verification of every reproduction: all five newly-covered token
  prefixes now redact (including inside a push URL); all five over-redaction
  controls (`risk-8f3a…`, `pytest -k sk-test-selector`, `feature/sk-thing`,
  `AKIA is a prefix`, ordinary data) are byte-unchanged; all three real
  provider key formats still redact whole.

**Residual risks.**
- Redaction remains a fixed vocabulary of five shapes. Any credential format
  outside it — a Stripe `sk_live_…` (underscore, not hyphen), a Slack
  `xox[bpa]-…`, a bare high-entropy secret — is not detected. The field-NAME
  half is close to inert for captured command output (logged in
  `deferred-work.md`), so shape scanning is doing nearly all the work.
- One producer/schema asymmetry is now stated rather than closed: a regex
  cannot express calendar validity, so `2026-02-30T12:00:00Z` validates
  against the shipped schema while `build_gate_record` rejects it. A consumer
  needing that guarantee must parse, not only validate.
- Still no end-to-end caller: `cli/gate.py` wiring stays deferred (blocked on a
  `VcsPort` tree-revision method and Story 2.3), so no gate record is written
  in production yet. The file-mode (`0o664`) and `fsync` durability entries in
  `deferred-work.md` only become urgent once it is.
- `followup_review_recommended: true` — this pass changed the central security
  mechanism (the pattern set, the lookbehind, and every diagnostic path), the
  durable schema, and the structural guard, and the previous three passes each
  found a real leak the pass before believed closed. An independent pass is
  warranted before treating the boundary as settled.

## Criteria from v6 epics.md (Story 2.6)

As the operator,
I want every gate evaluation to leave a durable, redacted record,
So that I can prove months later what was checked and what it said.

**Type:** feature • **Effort:** M • **Deps:** S-2.2 • **FR/AD:** FR-25; NFR-8, NFR-11; AD-34
**Surface:** `core/egress.py`, `ports/*.py` (egress classification), `adapters/fs_local.py`, `schemas/gate-record.json`

**Acceptance Criteria:**

**Given** a completed gate evaluation
**When** the record is written
**Then** it captures commands run, exit codes, scope-check verdict, tree revision, and a UTC ISO-8601 timestamp
**And** the record is schema-validated and retrievable per story
**And** **every port that emits bytes outside the process is a declared egress port**, routed through the single redacting serializer in `core/egress.py`; egress ports accept only a `Redacted` payload type and a meta-test asserts none accepts a bare string (AD-34)
**And** the egress-port set lives in one code registry, and adding a port without classifying it fails the build
**And** redaction is tested against a fixture of known token shapes and covers policy-declared secret keys
**And** no call site performs its own redaction

---

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-REQ-48` (FR-25). Restored: `MARSHL-REQ-48` from `archive-v6/epics.md` line 585 (Story 2.6's `**FR/AD:**` line: `FR-25`).
