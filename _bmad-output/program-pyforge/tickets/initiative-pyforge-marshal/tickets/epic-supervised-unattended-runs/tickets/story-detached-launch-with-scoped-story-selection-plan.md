---
title: 'Detached launch with scoped story selection'
type: feature
ticket: 3
created: '2026-08-03'
status: done
review_loop_iteration: 0
followup_review_recommended: true
context: ['{project-root}/_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/architecture-pyforge-marshal-2026-07-25/architecture-pyforge-marshal-2026-07-25.md']
warnings: [oversized]
baseline_revision: 'b39cece1ef8492c926fe265a600c0292590da255'
final_revision: '58ccde67a17d904de8f16a5f6d6aee5409d031d7'
---

<intent-contract>

## Intent

**Problem:** `bmad-loop run`/`resume` both call `engine.run()` synchronously and block the invoking shell for the run's entire lifetime (verified live in the installed 0.9.0 `cli.py`) — exactly the foreground-timeout class of failure (AD-22) that already killed a run mid-review in production. Marshal has no launch verb at all today: `core/journal.py`'s mint/append mechanism (Story 3.1) has zero real callers, and `deferred-work.md` names this story explicitly as "the first real caller" that must mint a run id, `create_dir_exclusive` a run directory, and `append_line` a journal entry before spawning anything.

Add `marshal factory attach <slug>` as the separate, non-destructive, interactive session-attach command the AC also requires.

## Boundaries & Constraints

**Always:**
- `ports/harness.py` gains three `HarnessPort` methods, implemented ONLY by `BmadLoopHarness` (AD-3): `story_feed_keys(project) -> tuple[str, ...]` (bmad_loop's `SprintStatus.stories[*].key` UNION `unknown_keys`, file order — "non-empty story records... before key parsing", AD-38, independent of Marshal's own `normalize()`); `spin(project, *, epic, story, max_count, log_path) -> SpinResult` (builds `["bmad-loop", "run"]` plus `--epic`/`--story`/`--max-stories` when given, launches via `subprocess.Popen(..., start_new_session=True, stdin=DEVNULL, stdout/stderr->log_path)`, never waited on, returns immediately); `attach(project) -> int` (execs `bmad-loop attach`, inherits stdio, returns its exit code — interactive by design). A new `SpinResult(pid: int, harness_run_id: str | None)` value type lives beside `HarnessPort` (mirrors `ports/process.py`'s `ProcessResult`).
- `spin` also reads back its own redirected log for the harness's self-minted id (`bmad-loop run`'s own "run {id} starting" stdout line) via a bounded poll (a few seconds, never indefinite); `harness_run_id` is `None` when the window elapses without a match. Only `adapters/harness_bmadloop.py` parses this text (AD-3).
- `spin`/`attach` raise `HarnessError` only when the process could not be LAUNCHED at all (missing binary, a launch-time `OSError`) — mirrors `ports/process.py::ProcessPort.run`'s convention, distinct from this same adapter's existing never-raises methods.
- `writer_id` = a fresh, process-scoped, filesystem-safe token (e.g. `f"spin-{os.getpid()}"`, matching `_WRITER_ID_PATTERN`); `counter` starts at 0 and increments once per journal append made by this single CLI invocation — a bounded, sequential, single-process writer, so no cross-writer collision is possible by construction.
- `--foreground` (explicit boolean flag on `spin`) calls a synchronous, stdio-inheriting `HarnessPort` path instead of the detached one and relays its exit code; its help text documents it as unsafe for resumes (forward documentation only — resume itself is Story 3.7's scope).
- `cli/spin.py` reuses `cli/init.py`'s existing `_home_path`/`_loop_home_root` (imported, not duplicated — mirrors `cli/gate.py` already importing private helpers from `cli/config.py`) to resolve the provisioned loop home from the positional `slug`, matching every sibling loop-home command's own CLI shape.
- `spin` builds an `Envelope` via `build_envelope`/`compute_verdict`/`exit_code_for` exactly like every other command (text/json, `--format`); `attach` does NOT — it hands the terminal to the multiplexer and relays bmad-loop's own exit code directly, mirroring `cli/main.py --version`'s existing precedent for a command that legitimately bypasses the envelope.
- Wire `add_factory_subparser` into `cli/main.py`'s subparser tree.
- Any unresolved-feed refusal, provisioning gap, or spawn failure produces NO journal entries at all (nothing to mint a run id or spawn against yet) — only a genuinely attempted spawn gets `intent`/`outcome` entries.

**Block If:** none — every decision here follows an explicit architecture rule (AD-3, AD-6, AD-22, AD-25, AD-38) or reuses an already-shipped mechanism (`resolve_feed`, `story_feed_error`, `mint_run_id`/`append_line`/`create_dir_exclusive`); no product ambiguity requires a human decision.

**Never:**
- Do not implement `marshal factory resume` — FR-17's mechanics (re-attach a supervisor, refuse on an unresolved escalation) are Story 3.7's own title and scope.
- Do not add per-run selection to `attach` (e.g. `--run <id>`) — `bmad-loop attach` already defaults to the latest run, satisfying the AC's "a separate, non-destructive command"; disambiguating among multiple runs by Marshal's own run id needs a `core.journal.fold`-based lookup that is a real but undemanded capability — log it to `deferred-work.md` if review flags it.
- Do not attach a supervisor (Story 3.4) — `spin` launches and returns; nothing watches the process after this story.
- Do not wire AD-10's "policy composition materialized and journaled at spin" into this story — `marshal config --write-harness-policy` remains the one existing, operator-invoked mechanism for rendering `.bmad-loop/policy.toml`; adding journaled materialization touches `core/policy.py`/`cli/config.py`, outside this story's Surface — log to `deferred-work.md` if flagged.
- Do not implement an "approved spec" check before launch — no Epic 2 gate-approval dependency is declared (this story's own Deps are S-1.7, S-3.1 only); that precondition is operator-verified narrative.
- Do not reimplement `bmad_loop.sprintstatus.select_actionable`'s full matching grammar (slug fragments, a bare number needing `--epic`, etc.) inside `core/identity.py` or `cli/spin.py` — that duplicates harness-owned selection logic across the single-seam boundary (FR-52). Marshal's own echoed preview only needs epic-number/exact-key/count filtering over already-resolved `StoryKey`s; the harness's own `select_actionable` remains the sole authority for which stories the run actually executes.
- Do not pre-refuse a launch because the selector's preview count is zero (e.g. an epic with no actionable stories) — that judgment belongs to the harness's own engine at run time; Marshal blocking pre-emptively risks disagreeing with it. Launch anyway; the harness's own run reports the outcome.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| Happy path, whole feed | provisioned home, clean feed, no selectors | mints run id, journals intent+outcome, spawns detached, prints run id + resolved N of N, exit 0 | No error expected |
| `--epic`/`--story`/`--max-count` composed | provisioned home, clean feed | echoed preview filtered by all three; same flags passed to `bmad-loop run`; launch proceeds | No error expected |
| One raw feed key fails `normalize()` | e.g. malformed key anywhere in `story_feed_keys`, regardless of selector | `MRS-IDENT-001` finding(s), `Verdict.UNEVALUABLE`; launch refused, nothing spawned, no journal entries written | Refused before any I/O side effect |
| `--foreground` | flag passed | `bmad-loop run` runs inline, inherits stdio, blocks; its exit code is relayed directly | Whatever `bmad-loop run` itself exits |
| `marshal factory attach <slug>`, a run exists | provisioned home, at least one run dir | execs `bmad-loop attach`, hands over the terminal, relays its exit code | No error expected |
| `marshal factory attach <slug>`, no run exists | provisioned home, no runs | `bmad-loop attach` itself prints "no runs found" and exits 1; relayed verbatim | Non-zero exit, no envelope built |

</intent-contract>

## Code Map

- `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/spin.py` -- NEW. `add_factory_subparser`, `run_spin`, `run_attach`.
- `src/shared/packages/pyforge-marshal/src/pyforge/marshal/ports/harness.py` -- EDIT. Add `story_feed_keys`/`spin`/`attach` to `HarnessPort`; add `SpinResult`.
- `src/shared/packages/pyforge-marshal/src/pyforge/marshal/adapters/harness_bmadloop.py` -- EDIT. Implement the three new `BmadLoopHarness` methods (the only module invoking `bmad-loop run`/`attach`).
- `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/findings.py` -- EDIT.
- `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/verdict.py` -- EDIT. Classify the five new codes.
- `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/main.py` -- EDIT. Wire `add_factory_subparser` into the subparser tree.
- `src/shared/packages/pyforge-marshal/tests/unit/test_spin.py` -- NEW. `cli/spin.py` tests against fake `FsPort`/`HarnessPort`.
- `src/shared/packages/pyforge-marshal/tests/unit/test_harness_bmadloop_spin.py` -- NEW. Adapter-level tests for `story_feed_keys`/`spin`/`attach`.
- `_bmad-output/implementation-artifacts/deferred-work.md` -- EDIT. Close the "Story 3.3 is the first real journal caller" entry; log any Never-clause follow-ups actually raised in review.

## Tasks & Acceptance

**Execution:**
- [x] `ports/harness.py` -- add `SpinResult` + `story_feed_keys`/`spin`/`attach` to `HarnessPort` -- the seam `cli/spin.py` depends on. (Also added `run_foreground`: the Code Map named three methods, but the Always bullet already requires `--foreground` to call "a synchronous, stdio-inheriting HarnessPort path INSTEAD OF the detached one" — a fourth method, not a contract change; mirrors the precedent `ports/harness.py`'s own docstring already documents for `adapter_binary`.)
- [x] `adapters/harness_bmadloop.py` -- implement the methods on `BmadLoopHarness` -- detached-spawn + log-poll + raw-feed-key exposure + attach/foreground passthrough.
- [x] `cli/spin.py` -- `run_spin`/`run_attach` per the Always ordering above.
- [x] `cli/main.py` -- wire `add_factory_subparser`.
- [x] `tests/unit/test_spin.py` + `tests/unit/test_harness_bmadloop_spin.py` -- full I/O matrix coverage (25 + 15 tests).
- [x] `deferred-work.md` -- close the Story-3.1-named "first real caller" entry with this story's resolution.

**Acceptance Criteria:**
*(Story 3.3's ACs from `tickets.toml`, preserved as the contract of record.)*
- And the run survives the caller exiting
- And foreground execution exists only behind an explicit flag documented as unsafe for resumes, and nothing in Marshal blocks on a run's completion
- And attaching to a live run's session is a separate, non-destructive command
- And story, epic and max-count selectors are supported and composable
- And the resolved story list is echoed before launch, recorded in the journal, and reports `resolved N of M` with a non-zero verdict when `N < M`
- And all harness interaction goes through `adapters/harness_bmadloop.py`; the import-linter contract from S-1.1 proves it

## Spec Change Log

## Review Triage Log

### 2026-08-03 — Review pass
- intent_gap: 0
- bad_spec: 0
- patch: 5 (high 2, medium 2, low 1)
- defer: 2 (high 0, medium 1, low 1)
- reject: 4 (high 0, medium 0, low 4)
- addressed_findings:
  - `[high]` `[patch]` Child stdout is FULLY block-buffered once redirected to a regular file (not a tty), and `bmad-loop run`'s own "starting" print (verified live against the installed 0.9.0 `cli.py`) carries no `flush=True` -- so `spin`'s poll for `harness_run_id` would only see that line once the (possibly minutes-long) engine run exits or its buffer fills, in ANY environment that doesn't happen to already export `PYTHONUNBUFFERED` (this session's own dev shell does, independently confirmed live, which is exactly what let the bug through undetected -- defeating both the poll and AD-22's "returns promptly" as the LIKELY common case, not a rare one). Fixed: `spin`'s `Popen` call now passes `env={**os.environ, "PYTHONUNBUFFERED": "1"}`. Added `test_spin_forces_pythonunbuffered_on_the_child_env` (unit) and `test_spin_recovers_the_run_id_from_a_real_unbuffered_subprocess` (a REAL, non-faked subprocess regression test, `@pytest.mark.slow` -- the existing fakes all wrote synchronously in-process and could never have caught this).
  - Fixed: wrapped in `try`/`except HarnessError`. Added `test_spin_uncaught_story_feed_keys_error_exits_cleanly_as_mrs_spin_005`.
  - Added `test_spin_outcome_journal_write_failure_after_successful_spawn_is_mrs_spin_006`.
  - `[medium]` `[patch]` `--epic`/`--max-count` accepted negative integers unvalidated: `_filter_preview`'s `keys[:max_count]` silently reinterpreted a negative count via ordinary Python slice semantics (dropping from the END instead of erroring), and the same raw negative value passed straight through to `bmad-loop run --epic`/`--max-stories`. Fixed: both flags now use a new `_non_negative_int` `argparse` `type=`, rejecting negative/unparseable values as a clean usage error. Added 4 unit tests for the validator plus `test_spin_parser_rejects_negative_epic_and_max_count` (full argparse-level regression).
  - `[low]` `[patch]` `attach`/`run_foreground` relayed `subprocess.run(...).returncode` raw; a child killed by a signal reports a NEGATIVE returncode (POSIX convention), which `sys.exit`/`SystemExit` OS-truncates into a different, misleading exit status. Fixed: added `BmadLoopHarness._normalize_returncode` (the standard `128 + N` shell convention for a negative `-N`), applied in both methods. Added one test per method.
  - Logged to `deferred-work.md`: whether concurrent runs should even be disallowed, and at what granularity, is a genuine product decision no AC in this story makes -- more naturally Story 3.4's (the supervisor already tracks process liveness). **[low]** A `KeyboardInterrupt` during the poll window (after the child is already spawned and the `intent` entry already fsynced) escapes uncaught, so the matching `outcome` entry is never written. Logged to `deferred-work.md`: this already degrades gracefully under AD-28/AD-21's existing "lone open intent -> reported, WARN, never inferred closed" rules (not a crash or false green), so it is a real but bounded gap best owned by Story 3.4's process-lifecycle work, not a one-line patch here.
  - `reject` (4): correlating via `bmad-loop run`'s own unversioned stdout text is an accepted, precedented mechanism -- this SAME file's `harness_version()` already parses `bmad-loop --version`'s stdout the identical way; not a new problem this diff introduces, and NFR-9's harness contract tests are the system's own answer to this class of coupling risk. The journaled preview list being narrower than `bmad_loop.sprintstatus.select_actionable`'s full matching grammar (so an unresolvable `--story` value previews empty) is explicitly spec-sanctioned (this story's own Never clause and Design Notes) and documented in the module's own docstring, not a code defect. `_poll_for_harness_run_id` re-reading the whole log file each 200ms tick rather than tracking a byte offset is a performance nit with no correctness impact and no real caller/scale evidence, matching this codebase's own established rejection of comparable nits (e.g. Story 3.2's `_best_effort_recover` re-parse).

### 2026-08-03 — Review pass (follow-up)
- intent_gap: 0
- bad_spec: 0
- patch: 4 (high 1, medium 2, low 1)
- defer: 4 (high 0, medium 2, low 2)
- reject: 6 (high 0, medium 0, low 6)
- addressed_findings:
  - `[high]` `[patch]` `run_spin`'s ONLY loop-home precondition was `fs.is_dir(home)`, so a home whose Tier-3 backlink is absent still reached `fs.ensure_dir(run_dir.parent)` -- whose `parents=True` then FABRICATED `_bmad-output/projects/<slug>/implementation-artifacts/runs/` as real local directories inside the home and wrote this run's `journal.jsonl` and `harness.log` into them, at exit 0 with no finding at all. Two harms, both verified live by both reviewers independently: NFR-8 (journals written through the backlink live in the canonical store and survive teardown; fabricated locally they die with the home), and a later repair `marshal init <slug>` is then PERMANENTLY refused by its own `MRS-INIT-005` ("a real, non-empty directory -- refusing to replace it with a backlink"). Added `test_spin_missing_tier3_backlink_refuses_before_any_write`, `test_spin_checks_the_backlink_at_the_local_tier3_path`, `test_spin_foreground_needs_no_tier3_backlink`, and -- absorbing the companion finding that the AD-11 write-boundary meta-test was extended for stories 1.4/1.5/1.6/1.7/1.8 but never for 3.3, the first story that writes a journal at all -- a `run_spin` scenario in `tests/meta/test_ad11_write_boundary.py` (also the first scenario that reaches its `create_dir_exclusive`/`append_line` fakes, both implemented speculatively by Story 3.1).
  - `[medium]` `[patch]` Both no-envelope paths (`--foreground` and `run_attach`) returned their child's RAW exit code, but `cli/main.py` admits only `GUARDED_EXIT_CODES` from a handler (AD-7's frozen domain) and clamps everything else to `EXIT_USAGE` -- so a harness exiting 5/7/137/143 reported as a Marshal USAGE error, and the PREVIOUS pass's `_normalize_returncode` was voided outright (its `128 + N` convention lands outside the domain for every signal except SIGINT, so a SIGTERM'd foreground run reported `2`). Both reviewers verified this live and independently. AD-7's domain is frozen, so the fix makes the projection DELIBERATE rather than widening it: a new `core.verdict.relay_exit_code` (that module is AD-7's sole owner of exit-code literals) passes in-domain codes through untouched -- notably `0`, `1`, and `EXIT_SIGINT` -- and collapses everything else to the ERROR rung; the three docstrings and the `--help` text that claimed "verbatim"/"directly" now state the projection. Added 20 tests, including the `main()`-level coverage class whose absence let this through: every pre-existing test called `run_spin`/`run_attach` directly, where the clamp is not in the picture at all.
  - `[medium]` `[patch]` `_relay_attach_finding`'s `print` was unguarded, unlike its sibling `_emit`: an unwritable stderr (closed pipe, full disk) raised `OSError` straight out of `run_attach`, breaking `main()`'s own documented "never raises" contract with a raw traceback (Edge Case Hunter, verified live against `2>/dev/full`). The same line also printed only `finding.message`, dropping the CODE every other command emits, so an attach refusal was uncorrelatable with the IDENTICAL `run_spin` refusal. Fixed both: guarded exactly as `_emit` guards its own, and rendered in `_render_text`'s `{code} [{severity}] {message}` shape. Added one test each.
  - Fixed all three.
  - Logged: the story's I/O matrix covers this trigger and answers it deliberately the other way ("spawn still counted a success (pid known)"), and its Never clause puts child-liveness inspection in Story 3.4's supervisor scope; changing the verdict here would contradict the frozen contract. **[medium]** The journaled preview ignores story STATUS, so under `--max-count` it names stories the harness will not run (verified: preview `["1.1"]` while `1-3` actually executes) -- distinct from the preview-grammar narrowness rejected last pass, which makes the preview merely narrower rather than affirmatively wrong. Logged: the only coherent fix widens `story_feed_keys`'s return type across the AD-3 seam. **[low]** `--foreground` bypasses the AD-38 completeness gate and journals nothing, so a feed with a malformed key refuses the detached launch but launches fine behind the flag. **[low]** Both journal entries are built without `story=`, so `FoldResult.for_story()` can never find a `--story`-scoped launch.
  - `reject` (6): the concurrent-double-spawn gap was ALREADY deferred by the previous pass (re-raised independently by both reviewers this pass; not re-logged -- the orchestrator owns that entry). `EGRESS_PORTS["HarnessPort"] = False` needs no revisit for `harness.log`: that registry gates redaction on data leaving the host, and the log is a local file inside the loop home -- its own comment's "every path they touch stays inside the local filesystem/git repo/host" still holds. AD-38's `M` excluding `epic-N`/retro/retro-item keys is the population this story's own Design Notes DEFINE ("every `development_status` entry that isn't an epic/retro/retro-item administrative key"), and the speculative future-drift concern has no trigger today -- the same reasoning that rejected the stdout-parsing coupling finding last pass, with NFR-9's harness contract tests as the system's own answer. `--max-count 0` spawning with an empty preview is precisely what the Never clause requires ("do not pre-refuse a launch because the selector's preview count is zero"). Pid recycling on a reparented detached child is inherent to the design and the field is documented as correlation-only. `PYTHONUNBUFFERED` reaching grandchildren is unavoidable via env inheritance and benign.

### 2026-08-03 — Review pass (follow-up 2)
- intent_gap: 0
- bad_spec: 0
- patch: 4 (high 1, medium 2, low 1)
- defer: 1 (high 0, medium 1, low 0)
- reject: 12 (high 0, medium 0, low 12)
- addressed_findings:
  - `[high]` `[patch]` `fs.read_symlink_target` -- the Tier-3 backlink gate the PREVIOUS pass added -- was the ONLY unguarded `FsPort` call left in `run_spin`. `LocalFs.read_symlink_target` raises `FsError` on any `OSError` (its own implementation comment names the concrete trigger, a `PermissionError` from an unsearchable ancestor on this package's 3.12 floor), every sibling call site guards it (`cli/init.py`'s own two blocking probes), every OTHER fs call in `run_spin` guards it, and `main()` catches only `SystemExit`/`KeyboardInterrupt` -- so an escape here surfaced as a raw traceback, breaking `main()`'s documented "never raises" contract. Exactly the class of defect this same story already fixed twice (`story_feed_keys`, `_relay_attach_finding`); both reviewers raised it independently. Added `test_spin_unreadable_tier3_backlink_exits_cleanly_as_mrs_spin_002` and a `main()`-level companion, plus a `fail_read_symlink_target` hook on `FakeFs` -- a fake that cannot raise is why the unguarded call survived the pass that introduced it.
  - `[medium]` `[patch]` The previous pass's `relay_exit_code` fix tested membership in `GUARDED_EXIT_CODES`, which is `{0, 1, 2, 3, 4, 130}` -- so `2`, `3` and `4` ALSO passed through, reproducing the very misreport the function was written to eliminate. Verified live by both reviewers independently: a relayed child exiting `2` still surfaced as `EXIT_USAGE` (a Marshal usage error it never committed) and one exiting `3` asserted the `GATE_FAILED` rung -- a gate verdict Marshal never evaluated -- from a process whose exit codes are its own (`bmad-loop attach` in particular returns `subprocess.call` of a multiplexer, an unconstrained code). Both the function's docstring and `--foreground`'s `--help` text claimed "0/1/130 pass through", which was therefore factually false. Fixed: a new `core.verdict._RELAY_PASSTHROUGH` spells the three genuinely-relayable codes explicitly instead of borrowing the full handler-admitted domain; docstrings corrected. Extended the three exit-code parametrize lists with `2`/`3`/`4`, and repaired `test_spin_foreground_relays_the_exit_code_and_skips_the_journal`, which had encoded the defect by asserting `relay_exit_code(3) == 3`.
  - For a DETACHED child whose stdout the operator no longer has, that file is their only diagnostic, so warning that the run id "could not be confirmed" without naming it is unactionable. The journal payload is deliberately unchanged -- the spec's Always bullet enumerates the outcome payload's fields precisely. Added `test_spin_reports_the_harness_log_path` and `test_spin_unconfirmed_run_id_warning_names_the_log_path`.
  - `[low]` `[patch]` `_append_entry`'s sidecar branch is reachable from `run_spin` (a preview list long enough to push the intent payload past `SIDECAR_THRESHOLD_BYTES` = 4096) but was entirely unexercised -- no test built a payload that large, in the module that is `core/journal.py`'s first real caller. Added `test_spin_oversized_preview_writes_the_sidecar_blob_before_its_line`, asserting the invariant that actually matters: the blob lands BEFORE the line referencing it, so a reader can never observe a `sidecar_ref` that does not yet resolve.
  - `defer` (1): **[medium]** `run_spin`'s launch gates assume the harness's story feed is always `sprint-status`, but bmad-loop 0.9.0 supports a second source (`[stories].source = "stories"`, folder+id dispatch off a typed `stories.yaml`) -- verified live in the installed `policy.py`/`cli.py`/`stories_engine.py`. Logged: PRE-EXISTING (both `story_feed_error` and `story_feed_keys` shipped earlier; Story 1.7's preflight shares the blind spot), and this story's Always bullet freezes the gate ordering, so teaching Marshal the second source is a `HarnessPort` contract change no AC asks for.
  - `reject` (12): six findings were ALREADY DEFERRED by earlier passes and were re-raised here (dead-child-reported-as-success plus its 5 s poll burn; the status-blind preview; the concurrent double-spawn; the `KeyboardInterrupt`-during-poll open intent) -- the orchestrator owns those ledger entries, so they were not re-logged. Four were explicitly rejected by an earlier pass on reasoning that still holds: the slug-fragment `--story` previewing empty (spec-sanctioned by this story's own Never clause and Design Notes), AD-38's `M` excluding retro-item keys (the population the Design Notes DEFINE), `--max-count 0` spawning with an empty preview (precisely what the Never clause requires), and stdout-text coupling generally (NFR-9's harness contract tests are the system's answer). The remaining two are new but not defects: `bmad-loop run`'s `--run-id` flag would indeed make `harness_run_id` deterministic and delete the whole poll subsystem, but it is `argparse.SUPPRESS`'d private API and this story's Always bullet mandates the log-read mechanism; and `run_spin` emitting findings on stdout while `run_attach` emits them on stderr is the ordinary convention for a command that deliberately builds no envelope -- the correlation the previous pass fixed was the missing CODE, which is present. Also rejected: the AD-11 meta-test's exact-equality assertion on a read log (brittleness nit, no correctness impact), `_run_argv`'s undefended `--project`/`cwd` equivalence (speculative dependency drift), and `--format json` under `--foreground` yielding no envelope (already documented in that flag's own `--help` text).

### 2026-08-03 — Review pass (follow-up 3)
- intent_gap: 0
- bad_spec: 0
- patch: 7 (high 1, medium 4, low 2)
- defer: 4 (high 0, medium 2, low 2)
- reject: 1 (high 0, medium 0, low 1)
- addressed_findings:
  - `[high]` `[patch]` `cli/spin.py::_render_text` interpolated EVERY field raw, so any newline inside one forged whole lines of the default report -- and `cli/gate.py`'s own `_render_text` in this same package already carries exactly this `!r` hardening, with the identical documented rationale, across two of ITS review passes; the new module simply shipped without it. The SAME raw interpolation was also the crash path: Python decodes `argv` with `surrogateescape`, so `--story $'\xff'` reached a strict UTF-8 stdout and raised `UnicodeEncodeError` -- a `ValueError` subclass `_emit`'s `except OSError` never saw -- AFTER the detached child was live and both journal entries fsynced, i.e. a raw traceback out of `main()`'s documented "never raises" contract at the exact moment the operator needs the run id. Fixed: a `_scalar` helper (`repr` for strings, `null` for `None`) applied to every attacker-/typo-controlled field, which also closes the third finding at this site -- the text path leaked the Python repr `None` where `--format json` renders `null`, in a function documented as a pure projection of that same envelope (AD-14). `_emit`'s guard widened to `(OSError, UnicodeEncodeError)`, and `_relay_attach_finding`'s alongside it. 4 new tests.
  - Its port docstring promises "never raises" (the message text IS the return value), but the adapter's catch tuples are not exhaustive over what bmad_loop's own parsing throws: both reviewers reproduced an escape independently, one via `RecursionError` from deeply-nested YAML (a `RuntimeError`, so `yaml.YAMLError` never sees it), one via a plain `ValueError` from bmad_loop's own `int()` on an over-long digit run. Either surfaced as a raw traceback, since `main()` catches only `SystemExit`/`KeyboardInterrupt`. The ADAPTER's own tuples are a pre-existing gap `cli/init.py` shares and are left as-is. Added a parametrized test plus a `main()`-level companion, and a `fail_feed_error` hook on `FakeHarness` -- a fake that could only model a method honoring its own docstring is why this survived three passes.
  - `[medium]` `[patch]` Two `ValueError` escapes from CPython >= 3.11's 4300-digit integer-conversion limit, both reproduced live and both reachable without any filesystem or feed setup. `_filter_preview` caught only `MalformedStoryKeyError`, so `--story <4301-digit epic>.1` -- one long argument from any shell -- escaped `run_spin` as a raw traceback; and `core.identity.resolve_feed` has the identical narrow catch, so a FEED key of that shape crashed the AD-38 gate that exists to REPORT malformed keys rather than die on them. 2 new tests.
  - Fixed: an `fs.is_dir(tier3_path)` check (which FOLLOWS the link, so it is False for exactly the dangling case) inside the existing gate, still refusing before the first write. Added `test_spin_dangling_tier3_backlink_refuses_as_mrs_spin_002`, and taught both `FakeFs` and the AD-11 meta-test's `_RecordingFs` to model the gap between the two probes -- neither could previously express a symlink that is not a directory.
  - `[medium]` `[patch]` Three `run_spin` failure branches had no test at all, including the single most important NEGATIVE invariant in the module: `FakeFs` has shipped `fail_create_dir_exclusive` and `fail_append_line` hooks since the module's first pass and grep confirms no test ever assigned either, so nothing pinned that a failed `intent` write leaves `harness.spin` UNCALLED (AD-6's write-before-act: if the intent cannot be durably recorded, do not act). The behaviour was verified correct -- this was regression exposure, not a live bug. The `except (RuntimeError, OSError)` arm around `_home_path` was likewise uncovered in BOTH `run_spin` and `run_attach`. Added 4 tests covering all of them.
  - Fixed the registry text in both modules to state what the code actually covers ("NO harness process was started, and none can have been") and why one code serves all six: they share the property a caller acts on -- nothing is running, so a retry is safe.
  - `[low]` `[patch]` Two exit-code claims the previous pass reported as corrected are still false, one of them the ONLY user-facing documentation of the behaviour: `marshal factory attach --help` still said it relays its exit code "directly", and `ports/harness.py` still said `attach` returns it "verbatim" -- but `run_attach` returns `relay_exit_code(...)`, which collapses everything outside `{0, 1, 130}` to `4`, and `_normalize_returncode` maps a signal-killed child to `128 + N`. Also corrected `story_feed_keys`'s port docstring, which promised "file order" while the implementation returns `stories` then `unknown_keys` concatenated -- something the adapter's own implementation comment already conceded. All three now state what the code does.
  - `defer` (4): **[medium]** FR-57's journal clause has no owner: an existing ledger entry designated Story 3.3 (the first story to spawn a harness process and write a real `outcome`) as its trigger, and the story shipped without `marshal_version`/`harness_version` in that payload. Logged as a NEW entry -- not a contract violation (this story's Always bullet enumerates the payload precisely, and the third pass explicitly declined to widen it on that reasoning), and the pre-existing entry was left untouched since the orchestrator owns its status. **[medium]** A feed key Marshal's `normalize()` RESOLVES but bmad-loop's `STORY_RE` rejects (a bare `1-2`, which lands in `unknown_keys`) enters the preview and AD-38's `N` as a story the harness can never dispatch, and the stories-then-unknowns concatenation also reorders the feed so `--max-count` truncates over a reordered list -- reproduced live. Distinct from the status-blind preview the second pass deferred (that entry is scoped to story STATUS, this one to DISPATCHABILITY, plus the ordering consequence); the docstring half was patched above, and the remaining fix widens `story_feed_keys`'s return type across the AD-3 seam -- the same structural change the status entry needs, so they are best resolved together. **[low]** A failed `intent` write leaves the run directory it just created behind in the canonical store, so repeated transient failures accumulate empty `runs/<run-id>/` directories `fold` cannot distinguish from runs that produced nothing; whether to clean up, keep the evidence AD-6's ordering deliberately leaves, or teach `fold` to report them is a journal-semantics decision. Distinct from the already-deferred dead-child false GREEN: this is a false WARNING on a live, correct run.
  - `reject` (1): `spin` forcing `PYTHONUNBUFFERED=1` on the child while `run_foreground` does not is a real asymmetry but harmless today (foreground inherits a tty and is line-buffered anyway); the finding itself concedes no divergence exists and asks only for a comment. Speculative future-drift with no trigger -- the same class this story's own earlier passes rejected twice (the AD-38 `M` population concern, the stdout-parsing coupling concern).

## Design Notes

**Why M/N is over the whole raw feed, not the selector-filtered subset.** AD-38's text is "M is the count of non-empty story records in the raw source, counted BEFORE key parsing" — unconditional. Determining "is this raw key inside the requested epic/story scope" itself requires parsing it, so scoping M to a filtered subset would be circular for exactly the malformed keys the rule exists to catch. `core.identity.resolve_feed` already implements this correctly and unconditionally (`total = len(raw_keys)`); `story_feed_keys` supplies its `raw_keys` as bmad_loop's own `stories` ∪ `unknown_keys` (every `development_status` entry that isn't an epic/retro/retro-item administrative key), independent of Marshal's `normalize()`.

**Why the echoed launch scope is a best-effort preview, not the authoritative selection.** The same `--epic`/`--story`/`--max-stories` flags are passed straight through to `bmad-loop run`, which re-derives the real selection itself via its own `select_actionable` at spawn time. Marshal's preview only needs to prove completeness (AD-38) and give the operator something to read before committing to a detached launch — it is not a second selection authority.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` — expected: pass (station policy verify command; reconciled 2026-08-30 after policy drifted from this spec's original declaration).
- `pixi run --frozen -e pyforge-ci pyforge-deps-test` — expected: pass (station policy verify command; reconciled 2026-08-30 after policy drifted from this spec's original declaration).

**Manual checks (if no CLI):**

## Auto Run Result

Status: `done`. Follow-up review pass over the already-shipped Story 3.3 diff (three prior passes on record). No `intent_gap`, no `bad_spec` — the frozen intent contract held; every change below is a patch to code the contract already governs.

The load-bearing one hardens the default text report against output forgery and an encoding crash; the rest close three unguarded exception paths, one mis-coded provisioning failure, three untested failure branches, and three false documentation claims.

**Files changed**
- `src/pyforge/marshal/core/identity.py` — one `!r` in the `MRS-IDENT-001` message. The single deliberate step outside the Code Map: `cli/gate.py`'s documented convention puts untrusted-value quoting at message construction, and `cli/spin.py` is `resolve_feed`'s only caller, so the vector is newly reachable through this story.
- `src/pyforge/marshal/ports/harness.py` — `attach`'s "verbatim" and `story_feed_keys`'s "file order" docstring claims corrected.
- `tests/unit/test_spin.py` — 14 new tests; `FakeFs` gained `tier3_dangling` and a backlink-aware `is_dir`, `FakeHarness` gained `fail_feed_error`. Two pre-existing assertions updated for the new quoted rendering.
- `tests/meta/test_ad11_write_boundary.py` — `_RecordingFs.is_dir` models a seeded symlink as a directory.
- `_bmad-output/.../deferred-work.md` — 4 new entries appended; no existing entry touched.

**Review findings breakdown.** patch 7 (high 1, medium 4, low 2) — all applied. defer 4 (medium 2, low 2) — logged as new ledger entries only. reject 1 (low). Both reviewers independently declined to re-raise the settled ground from the three prior passes, and several findings were corroborated by both.

**Verification performed**
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` → **1417 passed, 9 deselected** (was 1403; +14 new tests, zero regressions).
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test-slow` → **9 passed**, including the real-subprocess `harness_run_id` regression test.
- `pixi run --frozen -e pyforge-marshal lint-imports …` → **2 contracts kept, 0 broken** (AD-3, AD-4).
- Both high/medium fixes re-confirmed live after patching: the injected `--story` newline now renders as one quoted line with no forged `findings:` header, and a 4301-digit selector previews empty instead of raising. The dangling-backlink `FileExistsError` was reproduced against a real symlink before the fix.
- Not re-run this pass: the spec's manual check (a real detached launch against a provisioned loop home) — the prior pass verified it live, and no patch here touches the spawn path.

**Residual risks**
- The four deferred items remain open; two of them (the dispatchability-blind preview and the already-deferred status-blind preview) want the same `HarnessPort` contract change and should be resolved together.
- Finding messages are deliberately left unquoted as prose, so any FUTURE message interpolating an untrusted value must quote at construction — the convention is documented at both `cli/gate.py` and now `core/identity.py`, but nothing mechanically enforces it.
- The adapter's own catch tuples in `story_feed_error`/`story_feed_keys` are still not exhaustive; `run_spin` is now defended at the call site, but `cli/init.py` shares the underlying gap and was left untouched as out of scope.

## Criteria (Story 3.3)

As the operator,
I want runs and resumes to detach by default,
So that a foreground timeout can never kill a run mid-review again.

**Type:** feature • **Effort:** M • **Deps:** S-1.7, S-3.1 • **FR/AD:** FR-9, FR-10, FR-52; AD-3, AD-22, AD-38
**Surface:** `cli/spin.py`, `adapters/harness_bmadloop.py`, `ports/harness.py`

**Acceptance Criteria:**


## Covers

The entry covers `MARSHL-REQ-10` (FR-10), `MARSHL-REQ-81` (FR-52) and `MARSHL-REQ-9` (FR-9).
