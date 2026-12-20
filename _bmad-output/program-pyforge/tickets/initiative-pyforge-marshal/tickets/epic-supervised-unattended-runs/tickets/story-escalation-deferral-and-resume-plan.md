---
title: 'Escalation, deferral, and resume'
type: feature
ticket: 7
created: '2026-08-03'
status: done
review_loop_iteration: 0
followup_review_recommended: true
context: ['{project-root}/_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/architecture-pyforge-marshal-2026-07-25/architecture-pyforge-marshal-2026-07-25.md']
warnings: [oversized]
baseline_revision: 'd0df1b6d7608050a801c6f19c311ce8c3f033622'
final_revision: '94ba58a96db26475e71d4f7faab213e8f771e0ec'
---

<intent-contract>

## Intent

**Problem:** bmad-loop's own engine pauses a whole run when a session raises a CRITICAL escalation and quietly defers an individual story it could not land -- but neither fact is externally observable today (3.5/3.6's tick loop never reads `state.json`'s `paused_stage`/`Phase.DEFERRED`), and bmad-loop's own `resume` command does not itself refuse to re-drive a run whose escalated story was never resolved -- it silently abandons that story as "already handled" and moves on (FR-15/16/17).

**Approach:** add a new `HarnessPort.run_status_snapshot` (mirrors Story 3.6's `usage_snapshot`) reading bmad-loop's `state.json` for the run-level pause and every currently-`Phase.DEFERRED` task; a new pure `core/supervise.py::evaluate_escalation` classifying that read; supervisor tick-loop wiring that journals+notifies an escalation exactly once at loop-end (mirroring the existing `detach_reason or "watched-process-exited"` fallback site) and journals each newly-observed deferral per tick; a new `ports/notify.py`/`adapters/notify_file_desktop.py` pair (a durable file marker plus best-effort desktop notify, both AD-34 egress); and a new `marshal factory resume <slug>` CLI action that refuses on an unresolved escalation, otherwise detach-launches `bmad-loop resume` and re-attaches a supervisor, journaling an AD-45 back-reference.

## Boundaries & Constraints

**Always:**
- `run_status_snapshot` never raises (mirrors `usage_snapshot`'s exact `(OSError, ValueError, KeyError, TypeError, AttributeError, OverflowError, RecursionError)` guard, the tuple Story 3.6 arrived at only after three review passes -- reused verbatim, not re-derived narrower). Any pane/session-derived free text it reads (`state.paused_reason`, each deferred task's `defer_reason`) is redacted **at capture, before returning** -- the exact `to_redacted({"k": text}); json.loads(redacted.text)["k"]` wrap/unwrap round-trip `adapters/observer_mux.py::pane_content` already established for this same purpose (AD-34, F-16's `adapters -> core` authorization). Everything downstream (`core/supervise.py`, the supervisor, the journal payload) only ever sees the already-scrubbed plain `str`.
- Escalation is a **run-level** fact (`RunState.paused_stage`/`paused_story_key`/`paused_reason`), detected **once**, only when the tick loop discovers `watched_alive` has gone `False` with no other `detach_reason` already set by the idle ladder or a budget breach (those stay more specific and take precedence, matching the existing `detach_reason or "watched-process-exited"` fallback idiom exactly -- an escalation pause and a wedged/over-budget process are mutually exclusive causes of the same watched pid exiting). `core/supervise.py::evaluate_escalation(paused_stage, paused_story_key, task_phase) -> EscalationStatus` (`NONE | UNRESOLVED | RESOLVED`) is pure (AD-20): `UNRESOLVED` iff `paused_stage == "escalation" and paused_story_key is not None and task_phase == "escalated"`; anything else is `NONE` (not this kind of pause) or `RESOLVED` (paused for escalation, but the story's task already moved off `ESCALATED` -- only reachable at resume-time, see below). On `UNRESOLVED`, journal one `"escalation-detected"` observation (`story_key`, `reason`, `spec_file` -- the artifact needing a decision, from `tasks[paused_story_key].spec_file`) and call `NotifyPort.notify_file` (mandatory) then `NotifyPort.notify_desktop` (best-effort: any exception or `False` return is swallowed, never affects the detach outcome). `detach_reason` becomes `"escalation-paused"` instead of the generic fallback.
- Deferral capture is per-**story**, observed every tick while `watched_alive`: `run_status_snapshot`'s `deferred` tuple lists every task currently `Phase.DEFERRED`; the tick loop keeps a local `set[str]` of story keys already journaled this run and appends one `"story-deferred"` observation (`story_key`, `reason`, `attempt`, `branch`, `worktree_path`, `spec_file`) the first tick a key appears, never again. This is a **separate, budget/idle-independent** path -- it does not reuse `LadderRung`/`idle-defer` (Marshal's own idle-ladder giving up on a wedged *process*) or `evaluate_ceiling` (a budget *breach*); bmad-loop's engine deferring a *story* internally (verify exhaustion, a plugin veto) is a third, unrelated mechanism that merely shares the English word.
- `marshal factory resume <slug>` finds the most recent Marshal run directory for `slug` under the Tier-3 store (`<tier3>/runs/<slug>-*`, sorted -- AD-25's own "sortable chronologically within a slug"), folds its journal for `harness_run_id` (reusing `_resolve_harness_run_id`'s exact pattern), then calls `run_status_snapshot` **live** (never trusts the historical journal for the resolved/unresolved question -- only for discovering which `harness_run_id` to check). `EscalationStatus.UNRESOLVED` refuses with `MRS-SPIN-010` (ERROR) before any spawn. Otherwise it mints a fresh Marshal run id, journals a `"run-resume"` intent before spawn (AD-25), detach-launches `HarnessPort.resume` (the identical `Popen(..., start_new_session=True, ...)` recipe `spin` already uses -- AD-22), and spawns a new supervisor sidecar with the same 10-positional argv `spin` already constructs (idle threshold + 4 budget ceilings re-resolved from policy).
- The `run-resume` outcome payload carries AD-45's four fields: `story_key`, `reason` (the escalation's original, already-scrubbed reason, re-read live), `resolution_reference` (`bmad_loop.resolve.resolution_path(harness_run_dir, story_key).as_posix()` if that file exists on disk, else `None` -- `--no-interactive` resolves are never guaranteed to leave one), and `resolver` (`getpass.getuser()` -- attributable, not authenticated, exactly the trust model AD-27/F-4 already declares for every other "operator-attributed" entry in this codebase; no stronger identity primitive exists anywhere in Marshal to build on).
- `ports/notify.py::NotifyPort` is a new AD-34 egress port (`core/egress.py::EGRESS_PORTS["NotifyPort"] = True`); both methods accept only `Redacted`, never a bare `str` (`tests/meta/test_ad34_egress_registry_completeness.py` enforces this at build time). `adapters/notify_file_desktop.py::FileDesktopNotifier.notify_file` writes `<run_dir>/ESCALATION` via the same guarded `write_text_atomic(path, payload.text)` call `write_redacted_atomic` itself makes (no new atomic-write logic). `notify_desktop` is best-effort (a short-timeout `subprocess.run` to a platform notifier, e.g. `notify-send`), catches every exception, and returns `bool` -- never raises, never blocks the caller.

**Never:**
- No new Marshal policy/SEED key. "The run continues unless configured otherwise" (FR-16) describes bmad-loop's own existing continuation semantics, not a new Marshal stop-on-defer control surface -- Marshal's role here is observation and journaling only, never enforcement.
- No `reason_class` taxonomy invented for the deferral: bmad-loop's own `StoryTask.defer_reason` is free text at every one of its three call sites (no enum exists upstream); the journal field is named `reason` and carries it verbatim, matching this project's own precedent for not inventing structure bmad-loop itself doesn't provide.
- Resume does not accept `--epic`/`--story`/`--max-count`: `bmad-loop resume` itself ignores them, rebuilding the engine from **state-pinned** scope only.
- No new `HarnessPort.stop` return-shape widening (a `deferred-work.md` item already names this as a future story's concern) -- deferral capture reads `defer_reason` from `state.json` instead, which is sufficient for this story's own AC.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| Escalation raised | Watched pid exits; `state.json` shows `paused_stage="escalation"`, `paused_story_key` set, that task's `phase="escalated"` | One `"escalation-detected"` observation; file marker written; desktop notify attempted; `detach_reason="escalation-paused"` | File-marker write failure -> `MRS-SUPV-007` (WARN), detach still proceeds |
| Ordinary finish | Watched pid exits; `state.json` has no `paused_stage`, or one unrelated to escalation (`spec-approval`, etc.) | No escalation entry; ordinary `"watched-process-exited"` fallback unchanged | No error expected |
| `run_status_snapshot` read failure | `state.json` missing/malformed/non-mapping field | Returns `None`; loop-end falls back to the ordinary detach reason exactly as if unread | Never raises |
| Story deferred mid-run | A task transitions to `Phase.DEFERRED` between two ticks | One `"story-deferred"` observation on the FIRST tick it's observed, never repeated | No error expected |
| Resume, unresolved escalation | `marshal factory resume <slug>`; live snapshot still shows the paused story's task `phase="escalated"` | Exit non-zero, `MRS-SPIN-010`, no spawn, no journal write | Refusal itself never raises |
| Resume, resolved escalation | Same, but a human ran `bmad-loop resolve` first (task `phase` back to `pending`) | `"run-resume"` intent/outcome journaled with AD-45 fields; detached `bmad-loop resume`; new supervisor spawned | Launch failure reuses `MRS-SPIN-003`'s existing shape |
| Resume, no prior run for slug | No `<tier3>/runs/<slug>-*` directory exists | `MRS-SPIN-011`, exit non-zero | Never raises |
| Resolution marker absent | Escalation resolved via `bmad-loop resolve --no-interactive` (no `resolution.json` written) | `resolution_reference: null` in the `run-resume` payload; resume still proceeds | Documented limitation, not a defect (AD-45/F-4) |

</intent-contract>

## Code Map

- `src/pyforge/marshal/ports/harness.py` -- EDIT. `DeferredStory` (frozen dataclass: `story_key`, `reason: str | None`, `attempt: int`, `branch: str`, `worktree_path: str`, `spec_file: str | None`) and `RunStatusSnapshot` (frozen dataclass: `paused_stage: str | None`, `paused_story_key: str | None`, `paused_reason: str | None`, `escalated_spec_file: str | None`, `escalated_task_phase: str | None`, `deferred: tuple[DeferredStory, ...]`); `HarnessPort.run_status_snapshot(self, project: Path, run_id: str) -> RunStatusSnapshot | None`.
- `src/pyforge/marshal/adapters/harness_bmadloop.py` -- EDIT. Implement `run_status_snapshot`: lazy `bmad_loop.journal.load_state` (the same seam `usage_snapshot` uses), redact `paused_reason`/each `defer_reason` at capture via the `to_redacted`/`json.loads` round-trip (`observer_mux.py::pane_content`'s own idiom), collect every `Phase.DEFERRED` task into `DeferredStory`. Never raises.
- `src/pyforge/marshal/core/supervise.py` -- EDIT. `EscalationStatus` (`StrEnum`: `NONE`/`UNRESOLVED`/`RESOLVED`), `evaluate_escalation(paused_stage, paused_story_key, task_phase) -> EscalationStatus` -- pure, no I/O, mirrors `evaluate_ceiling`'s shape.
- `src/pyforge/marshal/ports/notify.py` -- NEW. `NotifyPort` Protocol: `notify_file(self, path: Path, payload: Redacted) -> None`, `notify_desktop(self, title: str, payload: Redacted) -> bool`.
- `src/pyforge/marshal/adapters/notify_file_desktop.py` -- NEW. `FileDesktopNotifier` implementing both (see Always).
- `src/pyforge/marshal/core/egress.py` -- EDIT. `EGRESS_PORTS["NotifyPort"] = True`.
- `src/pyforge/marshal/supervisor/__main__.py` -- EDIT. `run_supervisor` gains an injectable `notify: NotifyPort | None = None` kwarg (default `FileDesktopNotifier()`), no new argv positional. Tick loop: per-tick deferral capture (while `watched_alive`, diff `run_status_snapshot().deferred` against a local already-journaled set); at loop-end, when `detach_reason` is still unset, one `run_status_snapshot` read feeding `evaluate_escalation` -- on `UNRESOLVED`, journal `"escalation-detected"`, call both notify methods, set `detach_reason = "escalation-paused"`.
- `src/pyforge/marshal/cli/spin.py` -- EDIT. `add_factory_subparser` gains a third `resume` action (positional `slug`, `--foreground`, `--format`). New `run_resume`: resolve latest Tier-3 run dir for `slug` (`MRS-SPIN-011` if none), resolve `harness_run_id` from its fold, live `run_status_snapshot` + `evaluate_escalation` refusal gate (`MRS-SPIN-010`), mint a new Marshal run id, journal `"run-resume"` intent (AD-25/AD-45 fields) before spawn, `harness.resume(...)`, journal outcome, spawn supervisor sidecar (reuse `run_spin`'s existing argv-construction helper).
- `src/pyforge/marshal/core/findings.py` / `core/verdict.py` -- EDIT. `MRS-SUPV-007` (notify-file write failure, WARN), `MRS-SPIN-010` (resume refused: unresolved escalation, ERROR), `MRS-SPIN-011` (resume refused: no resumable run, ERROR).
- `src/pyforge/marshal/tests/unit/test_supervise.py` -- EDIT. `evaluate_escalation` transition matrix.
- `src/pyforge/marshal/tests/unit/test_supervisor.py` -- EDIT. Escalation loop-end wiring, deferral per-tick wiring, notify-call assertions (mandatory file, best-effort desktop), precedence over idle/budget `detach_reason`.
- `src/pyforge/marshal/tests/unit/test_harness_bmadloop_run_status_snapshot.py` -- NEW. Synthetic `state.json` fixtures (escalated, deferred x N, mixed, malformed, redaction round-trip).
- `src/pyforge/marshal/tests/unit/test_notify_file_desktop.py` -- NEW. File-marker write + best-effort desktop (subprocess missing/failing never raises).
- `src/pyforge/marshal/tests/unit/test_spin.py` -- EDIT. `resume` argv/refusal/journal-payload tests.
- `_bmad-output/implementation-artifacts/deferred-work.md` -- EDIT. Log: (1) `resolver` attribution is OS-username only, not authenticated; (2) `resolution_reference` is `None` for `--no-interactive` resolves with no written marker; (3) `defer_reason`'s free-text shape (no upstream taxonomy).

## Tasks & Acceptance

**Execution:**
- [x] `ports/harness.py` + `adapters/harness_bmadloop.py` -- `DeferredStory`/`RunStatusSnapshot`/`run_status_snapshot`, redaction at capture.
- [x] `core/supervise.py` -- `EscalationStatus`/`evaluate_escalation` pure core.
- [x] `ports/notify.py` + `adapters/notify_file_desktop.py` -- new egress port pair.
- [x] `core/egress.py` -- register `NotifyPort` in `EGRESS_PORTS`.
- [x] `supervisor/__main__.py` -- per-tick deferral capture; loop-end escalation detection, journal + notify, `detach_reason` precedence.
- [x] `cli/spin.py` -- `marshal factory resume` action: refusal gate, detached relaunch, supervisor respawn, AD-45 journal payload.
- [x] `core/findings.py` / `core/verdict.py` -- register and classify the 3 new codes.
- [x] Unit tests for every new/edited module, including the full I/O matrix above.
- [x] `deferred-work.md` -- log the three named limitations.

**Acceptance Criteria:**
*(Story 3.7's ACs from `epics.md`, preserved as the contract of record.)*
- Given an escalation, when it is raised, then the run pauses (bmad-loop's own invariant) and no story proceeds past it (enforced at resume time by Marshal, since bmad-loop's own `resume` does not itself check)
- And it is journaled with story key, reason, and the artifact needing a decision
- And notification fires on at least a durable file marker; desktop notification is best-effort and its failure never blocks
- And notification content is redacted at capture, before it enters the core (AD-34)
- Given a story the loop could not land, then the deferral records story key, reason class, attempt count, and where preserved work lives, and the run continues unless configured otherwise
- Given a paused run whose blocking condition a human resolved, when resume runs, then it is detached on the same terms as launch and re-attaches a supervisor
- And resuming a run with an unresolved escalation is refused with a registered finding
- And the resume journal entry records a reference to the resolving decision or artifact: story key, reason, resolution reference, resolver attribution (AD-45)

## Design Notes

**Why escalation detection happens once, at loop-end, not every tick.** bmad-loop's own `engine.run()` catches `RunPaused` internally and returns normally -- the harness CLI process (`bmad-loop run`/`bmad-loop resume`, whichever the supervisor is watching) exits exactly as it would on a clean finish. `state.json` is saved synchronously *before* that unwind (`engine.py`'s pause sites all call `self._save()` immediately before raising), so there is no race: by the tick the supervisor observes `watched_alive is False`, the pause fields are already durable. Polling for it on every tick while still alive would be pure waste -- nothing can be paused-for-escalation while the process supervised is still running.

**Why deferral capture is the opposite shape -- every tick, while alive.** `Phase.DEFERRED` does *not* pause the run (`engine._defer` returns normally; the loop picks the next story), so a deferred story is a fact that appears *during* a still-live run, potentially several times before the run itself ends. Missing one because the tick loop only checked at the end would silently drop every deferral but the last.

**Why `resume` re-checks live rather than trusting its own prior journal entry.** The AC's own framing -- "a paused run whose blocking condition a human resolved" -- describes an arbitrarily long gap between detection (this run's own `escalation-detected` observation, possibly hours old) and the resume attempt. Only a fresh `state.json` read can answer "is it *still* unresolved right now."

**Resolver attribution ceiling (documented, not a defect).** AD-45 itself carries F-4's caveat forward ("resolver attribution as the trust model defines it... not resolved") rather than promising authentication. `getpass.getuser()` is attributable, exactly like every other "operator-attributed" entry AD-27 already declares Marshal's ceiling to be (process isolation, the actual precondition for anything stronger, remains Deferred project-wide).

## Spec Change Log

**1. Intent-contract inaccuracy (Always bullet, `resolution_reference`) -- corrected during implementation, not just noted.** The contract's own text says: "`resolution_reference` (`bmad_loop.resolve.resolution_path(harness_run_dir, story_key).as_posix()` if that file exists on disk, else `None`...)" -- read literally, this is a direct `bmad_loop.resolve` import inside `cli/spin.py`'s own `run_resume`. That is factually incompatible with this package's own already-shipped, test-enforced AD-3 import-linter contract (`pyproject.toml`'s `[[tool.importlinter.contracts]]` "only adapters/harness_bmadloop.py may reference bmad_loop", `source_modules` explicitly including `pyforge.marshal.cli`): a direct import there fails `lint-imports` outright, one of this same story's own two required Verification commands. Fixed by adding `HarnessPort.resolution_reference(project, run_id, story_key) -> str | None` (mirrors `run_status_snapshot`'s own "lazy `bmad_loop` import inside `adapters/harness_bmadloop.py`, never raises" convention) and calling it from `cli/spin.py` instead of importing `bmad_loop.resolve` directly. Verified live: `lint-imports` reports "3 kept, 0 broken" including AD-3, with `resolution_reference`'s only `bmad_loop` import living in `adapters/harness_bmadloop.py`.

**2. Code Map inaccuracy (`ports/notify.py`'s `notify_desktop` signature) -- adapted, not the contract itself.** The Code Map names `notify_desktop(self, title: str, payload: Redacted) -> bool`. `tests/meta/test_ad34_egress_registry_completeness.py` (an already-shipped, three-review-pass-hardened guard cited by this very story's own Always bullet as what enforces "both methods accept only Redacted, never a bare str") flags ANY bare-`str`-typed parameter on an egress-classified port -- not only the one semantically carrying "the payload". A literal `title: str` parameter therefore fails that guard outright. Implemented as `notify_desktop(self, payload: Redacted) -> bool` instead, with the title text folded into the same `Redacted` payload the adapter unwraps; verified `test_guard_does_not_fire_on_the_real_notify_port` (new) passes against the real, shipped Protocol.

**3. Code Map inaccuracy (`resume` action registers `--foreground`) -- omitted, not implemented.** The Code Map's one-line action description lists `--foreground` among `resume`'s own argparse flags, alongside `slug`. No synchronous `HarnessPort` counterpart to `resume` exists (unlike `spin`'s own `run_foreground`), the intent-contract's own Never clause never mentions a foreground mode for resume, and inventing one with no real caller would be speculative surface this story's own Code Map does not otherwise ask for. `resume` registers only `slug` and `--format`; `--epic`/`--story`/`--max-count`/`--foreground` are all rejected by argparse (`tests/unit/test_spin.py::test_resume_cli_rejects_spin_only_flags`, parametrized over all four).

## Review Triage Log

### 2026-08-03 — Review pass 1 (Blind Hunter + Edge Case Hunter, parallel)

- intent_gap: 0
- bad_spec: 0
- patch: 6 (high 1, medium 3, low 2)
- defer: 1 (medium 1)
- reject: 3 (low 3)
- addressed_findings:
  - `[high]` `[patch]` **A supervisor spawned by `marshal factory resume` never recognized itself as Marshal-started, so it exited inert without ever entering the tick loop.** `supervisor/__main__.py`'s `started_by_marshal` ownership check and `_resolve_harness_run_id` both matched only journal `kind="run-launch"`, but `run_resume` mints its own intent/outcome pair exclusively under `kind="run-resume"` (a deliberate, distinct kind for AD-45's back-reference fields). Every resumed run's supervisor therefore printed "not a run Marshal started, staying inert" and returned before running the idle ladder, budget ceilings, or this same story's own escalation/deferral detection — while the CLI still reported a live `supervisor_pid` as though one had attached. Independently confirmed by both reviewers with exact citations. Fixed: `supervisor/__main__.py` gained its own `_RESUME_KIND = "run-resume"` constant, and both `started_by_marshal` and `_resolve_harness_run_id` now check both kinds. New test: `test_a_run_started_via_resume_is_recognized_and_supervised`.
  - `[medium]` `[patch]` **The live escalation-refusal gate failed open completely silently on a `run_status_snapshot` read failure.** When the live read returned `None` (a transient/corrupted `state.json`), `evaluate_escalation` classified it `NONE` and resume proceeded with zero registered finding — defeating visibility into the one gate whose entire purpose is confirming resolution before permitting a resume. Fixed: emits `MRS-SPIN-012` (WARN) and still proceeds — refusing outright on mere ambiguity would make the ordinary, never-escalated resume newly unreliable, mirroring AD-32's own "a stale/unreadable sample degrades to a registered WARN, never a silent pass" precedent. New test: `test_resume_warns_and_proceeds_when_live_status_read_fails`.
  - `[medium]` `[patch]` **`run_resume` populated AD-45's back-reference fields for any paused story, regardless of whether the pause was actually an escalation.** `paused_story_key` is a generic field shared by every bmad-loop pause reason (spec-approval, epic-boundary, a stories-mode checkpoint); a run paused for one of those, naming a story, still produced a `run-resume` journal entry with `story_key`/`reason`/`spec_file`/`resolution_reference` populated as though an escalation had been resolved. Fixed: gated on `EscalationStatus.RESOLVED` (the one status that means "this pause WAS an escalation, and it no longer is"). New test: `test_resume_does_not_populate_ad45_fields_for_a_non_escalation_pause`.
  - `[medium]` `[patch]` **`getpass.getuser()` was called unguarded.** It can raise `OSError`/`KeyError` when no pwd entry exists and none of LOGNAME/USER/LNAME/USERNAME is set — realistic in a detached/headless automation context, exactly where `marshal factory resume` is meant to run (AD-22) — crashing the whole command with a raw traceback instead of a registered outcome. Fixed: wrapped in try/except, degrading to `resolver: None` (AD-45's own attribution is already "attributable, not authenticated"; an unresolvable identity is just another unattested value). New test: `test_resume_resolver_falls_back_to_none_when_getpass_fails`.
  - `[low]` `[patch]` `_spawn_supervisor_sidecar` (shared between `run_spin` and `run_resume`) hardcoded "bmad-loop run launched..." in its `MRS-SPIN-007` message even when reached via resume, which actually launched `bmad-loop resume` — a misleading diagnostic. Fixed: new `launched_via` parameter, defaulting to `run_spin`'s own text; `run_resume` passes `"bmad-loop resume"`. Strengthened `test_resume_supervisor_spawn_failure_registers_a_warn` with a message-text assertion.
  - `[low]` `[patch]` `NotifyPort.notify_desktop`'s docstring claimed title text travels inside `payload`, but `FileDesktopNotifier.notify_desktop` always sends a fixed title constant and never reads one from `payload` — the stated design rationale was fictional relative to the actual implementation. Fixed: corrected the docstring to describe the real behavior.
- deferred (not fixed in this pass, appended to `deferred-work.md` as a NEW entry):
  - `[medium]` `_latest_run_dir` only ever considers the single most-recent Marshal run directory for a slug; if that latest attempt itself failed to launch (`harness_run_id` unrecoverable), every future `marshal factory resume <slug>` keeps refusing with `MRS-SPIN-011` even though an older, genuinely resumable run exists in the same Tier-3 store — permanently stranding the slug. Fixing it needs a real design decision (how many candidates to search; whether an older run is still safe to resume after time has passed), not a mechanical patch.
- rejected (noise, already-deliberate, or already captured):
  - `[low]` Resuming starts a fresh, empty `harness.log` rather than continuing the original run's log. Matches AD-25's own "each Marshal run mints its own run directory" design intentionally — the pre-pause history is discoverable via the new run's own `resumed_from_run` journal field, not a defect.
  - `[low]` `test_resume_refusal_never_raises` asserts only "did not raise", weaker than its sibling tests. Already covered more specifically by `test_resume_refuses_when_escalation_is_unresolved` and the new tests added this pass — test-hygiene nitpick, not a real gap.
  - `[low]` `_latest_run_dir`/`_resolve_harness_run_id_for_resume` read the filesystem directly rather than through `FsPort`. Already explicitly named in this story's own `## Auto Run Result` → Residual Risks as an accepted extension of Story 3.6's own precedent gap — re-flagging it here would be noise.

### 2026-08-03 — Review pass 2 (Blind Hunter + Edge Case Hunter, parallel)

- intent_gap: 0
- bad_spec: 0
- patch: 8 (high 0, medium 2, low 6)
- defer: 1 (medium 1)
- reject: 7 (medium 2, low 5)
- addressed_findings:
  - `[medium]` `[patch]` **A story bmad-loop defers after the supervisor's last live tick was silently dropped — and that is the COMMON deferral shape.** Per-tick capture is gated on `watched_alive`, so the run's LAST story (deferred, then immediately followed by the engine finishing and the watched pid exiting, usually well inside one 60s tick) never appeared in any tick's snapshot, losing exactly the FR-16 evidence the AC requires ("the deferral records story key, reason, attempt count, and where preserved work lives"). Fixed by extracting the capture body into a `_capture_deferrals` closure shared by the per-tick site and ONE new post-loop flush, through the same already-journaled `set[str]` (so a story reported mid-run is never repeated) — the identical shape and rationale as the `budget-usage` final flush Story 3.6 added two blocks below, for the identical reason. Three new tests: `test_a_story_deferred_after_the_last_live_tick_is_still_journaled` (keyed off a process fake's own last aliveness answer, not a call index, so it cannot silently stop testing what it names), `test_the_post_loop_deferral_flush_never_repeats_a_story_already_journaled`, `test_the_post_loop_deferral_flush_still_runs_when_the_idle_ladder_deferred`.
  - `[medium]` `[patch]` **`marshal factory resume` reported a successful resume for an already-FINISHED run that `bmad-loop resume` rejects outright.** `HarnessPort.resume` detaches (AD-22), so the child's exit code is never visible — and `bmad-loop`'s own `_resume_paused_run` refuses `state.finished` (`run <id> already finished`, exit 1) AFTER starting normally. Resuming a slug whose last run simply COMPLETED therefore printed a pid, journaled a clean `run-resume` intent/outcome pair, and spawned a supervisor for a resume that never happened — a false record in an append-only EVIDENCE journal. Fixed by adding `RunStatusSnapshot.finished` (trailing, defaulted; read from the SAME `state.json` the snapshot already reads) and refusing with `MRS-SPIN-011` before any run directory, journal write, or spawn — `MRS-SPIN-011`'s registered meaning ("no resumable run") is exactly this, so no new code was needed. Deliberately gated on `finished` ALONE, never on "not paused": bmad-loop resumes stopped/crashed/interrupted runs too (its own `clear_pause()` re-arms them), so refusing an unpaused run would break a real recovery path. Three new tests: `test_resume_refuses_an_already_finished_run`, `test_resume_proceeds_for_a_run_that_is_not_finished`, `test_a_finished_run_reports_finished`.
  - `[low]` `[patch]` `adapters/harness_bmadloop.py::resume` wrote the literal seam `--- marshal stop-and-retry: resuming <id> ---` into the log, but this story gave the method a SECOND caller: `marshal factory resume`, an operator-driven resume that is not a stop-and-retry and whose log is a brand-new file. Every operator resume therefore opened with a first line attributing it to the supervisor's automatic idle recovery. Fixed to the caller-neutral `--- marshal: resuming <id> ---` (which caller it was stays recoverable from the journal, where `idle-stop-and-retry` and `run-resume` are already distinct kinds); the surrounding `"ab"`-not-`"wb"` comment, which asserted the log is never brand new, was corrected too. Existing seam test updated to assert the new text and the absence of the old.
  - `[low]` `[patch]` `data["resolution_reference"]` was emitted unconditionally while its sibling `data["story_key"]` two lines above was conditional, so every ordinary never-escalated resume printed a bare `resolution_reference: null` for a field with no meaning outside a resolved escalation — and made `_render_text`'s own `"resolution_reference" in data` guard dead as a discriminator. Fixed to match `story_key`; the JOURNAL payload still carries the field unconditionally (AD-45 names it as one of its four, and an explicit `null` there is the evidence record's own "asked, and there was none"). New test: `test_resume_omits_resolution_reference_from_the_report_when_there_is_none`.
  - `[low]` `[patch]` `MRS-SPIN-012` — added during review pass 1 and correctly registered/classified — was missing from all four places that document the code range in prose: `cli/spin.py`'s module docstring ("Registers MRS-SPIN-001 through MRS-SPIN-011", plus the per-code rationale paragraph), `core/findings.py`'s comment three lines above a `REGISTERED_CODES` frozenset containing it, `core/verdict.py`'s comment three lines above a `_CLASSIFY_TABLE` adding it as WARN, and `tests/unit/test_findings.py`'s docstring. A reader auditing which codes the module can emit got a wrong, authoritative-looking answer. All four corrected, each recording why 012 is the lone WARN of resume's three codes.
  - `[low]` `[patch]` `core/supervise.py`'s module docstring called `evaluate_escalation` a "FOURTH pure decision" while its own section banner 350 lines below called it a "THIRD" — 3.5 added the first, 3.6 the second, so the banner was right. Docstring corrected.
  - `[low]` `[patch]` `ports/harness.py`'s Story 3.7 paragraph said it "adds two more methods, both reading the SAME `state.json` ... plus a third reading a wholly different bmad-loop-owned artifact" and then listed exactly two — an off-by-one count, and the "both reading the SAME `state.json`" clause was true of only one of them (`resolution_reference` reads `resolve/<story_key>/resolution.json`). Reworded to describe the two that exist.
  - `[low]` `[patch]` The new Story-3.7 section was spliced between `_APPROACH_RATIO = 0.8` and `evaluate_ceiling`, its sole consumer, leaving ~65 lines of unrelated code between a private constant and the only function that reads it. Moved the whole escalation block below `evaluate_ceiling` (a pure reorder; no forward references).
- deferred (not fixed in this pass, appended to `deferred-work.md` as a NEW entry):
  - `[medium]` `marshal factory resume` still reports success when the run is still LIVE: `bmad-loop resume` refuses a provably-live engine ("resuming would double-drive it; stop it first", exit 1) only after the process has started, and a detached launch never surfaces that. Unlike the `finished` sibling fixed above (a durable flag in the same `state.json`), liveness requires probing the engine process — **the missing `HarnessPort.engine_liveness` primitive now exists** (Story 24.1 / FR-195 MARSHL-CAP-1, `adapters/harness_bmadloop.py::BmadLoopHarness.engine_liveness`, shells out to `bmad-loop status <run_id> --json` + `list --json`, never reads `engine.pid`); consuming it at resume preflight (and the policy decision about `unknown`) remains this entry's own deferred fix, not 24.1's scope. Blast radius is bounded: bmad-loop's own refusal means no double-drive actually happens.
- rejected (contract-mandated, unreachable, or already captured):
  - `[medium]` "The escalation marker and `escalation-detected` entry are skipped whenever the idle ladder or a budget ceiling already set `detach_reason`." Contract-mandated verbatim by the intent-contract's own Always bullet ("only when the tick loop discovers `watched_alive` has gone `False` with no other `detach_reason` already set by the idle ladder or a budget breach — those stay more specific and take precedence"), with stated rationale and two dedicated precedence tests. Changing it is a contract change, not a review patch.
  - `[medium]` "`_latest_run_dir` only ever considers the single most-recent run directory, permanently stranding a slug whose newest run has an unrecoverable `harness_run_id`." Raised independently by both reviewers — and already deferred as a NEW ledger entry in review pass 1. Re-deferring would duplicate it. The companion "no test covers the two-resume / failed-newest-run shape" finding is the same item restated as a test gap.
  - `[low]` "`evaluate_escalation` classifies `paused_stage=="escalation"` with `paused_story_key is None` as `RESOLVED`, populating `reason` and `spec_file` for a story it cannot name." Verified unreachable against the installed `bmad_loop` 0.9.0: all three escalation sites (`_escalate`, `_escalate_unit`, the plugin-veto pause) raise `RunPaused(reason, PAUSE_ESCALATION, task.story_key)` with a non-`None` key. The reviewer's premise was also factually wrong — the adapter leaves `escalated_spec_file` at `None` whenever `paused_story_key` is `None`, so only `reason` could ever be populated.
  - `[low]` "`task_phase is None` (task missing from `state.tasks`) fails the resume gate OPEN." Same unreachability, verified at the source: `engine._loop` writes `self.state.tasks[story.key] = StoryTask(story_key=story.key, ...)`, so the dict key and `task.story_key` are the same value by construction and `state.tasks.get(paused_story_key)` cannot miss for a real escalation.
  - `[low]` "The supervisor catches only `FsError` around `notify.notify_file`, narrower than the port's real exception surface; a `ValueError` would kill the sidecar before `supervisor-detach`." The concrete escape named (`_tmp_sibling`'s bare `ValueError` on a nameless `Path`) is already converted to `FsError` by `LocalFs.write_redacted_atomic`'s own guard, and the supervisor's `marker_path` (`run_dir / "ESCALATION"`) always has a name, with both argument types statically correct.
  - `[low]` "The prior run's `ESCALATION` marker is never cleared after a successful resume, so marker scans yield permanent false positives." The marker is per-run evidence in a per-run directory (AD-25), and that run DID escalate — deleting or rewriting it would be revisionist in an append-only evidence store. No marker-scanning consumer exists to be misled.
  - `[low]` "`FileDesktopNotifier.notify_file`'s comment claims type guards it does not itself implement." The comment describes delegation, and the default `RecordPort` (`LocalFs`) does implement exactly those guards; for an injected port they are that port's contract.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` — expected: pass (station policy verify command; reconciled 2026-08-30 after policy drifted from this spec's original declaration).
- `pixi run --frozen -e pyforge-ci pyforge-deps-test` — expected: pass (station policy verify command; reconciled 2026-08-30 after policy drifted from this spec's original declaration).

**Manual checks (if no CLI):**
- Against a real provisioned loop home with a run paused on a genuine CRITICAL escalation: confirm `marshal factory resume <slug>` refuses with `MRS-SPIN-010`; run `bmad-loop resolve --no-interactive` (after hand-editing the spec) and confirm the same command now proceeds and re-attaches a supervisor.

## Criteria from v6 epics.md (Story 3.7)

As the operator,
I want undecidable situations to pause the run and reach me, and resolved ones to resume safely,
So that the agent never guesses at something it cannot safely decide.

**Type:** feature • **Effort:** M • **Deps:** S-3.4, S-3.2 • **FR/AD:** FR-15, FR-16, FR-17; AD-22, AD-28
**Surface:** `core/supervise.py`, `cli/spin.py`, `ports/notify.py`, `adapters/notify_file_desktop.py`

**Acceptance Criteria:**

**Given** an escalation
**When** it is raised
**Then** the run pauses and **no story proceeds past an unresolved escalation**
**And** it is journaled with story key, reason, and the artifact needing a decision
**And** notification fires on at least a durable file marker; desktop notification is best-effort and its failure never blocks
**And** notification content is redacted at capture, before it enters the core, because pane-derived text routinely carries secrets (AD-34)
**Given** a story the loop could not land
**Then** the deferral records story key, reason class, attempt count, and where preserved work lives, and the run continues unless configured otherwise
**Given** a paused run whose blocking condition a human resolved
**When** resume runs
**Then** it is detached on the same terms as launch and re-attaches a supervisor
**And** resuming a run with an unresolved escalation is **refused** with a registered finding
**And** *(added 2026-08-01 — AD-45)* the resume journal entry records a **reference to the resolving decision or artifact**, ingestion-sufficient for the knowledge station's pull (story key, reason, resolution reference, resolver attribution)

---

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-REQ-15` (FR-15), `MARSHL-REQ-16` (FR-16) and `MARSHL-REQ-17` (FR-17). Restored: `MARSHL-REQ-15` from `archive-v6/epics.md` line 812 (Story 3.7's `**FR/AD:**` line: `FR-15`); `MARSHL-REQ-16` from `archive-v6/epics.md` line 812 (Story 3.7's `**FR/AD:**` line: `FR-16`); `MARSHL-REQ-17` from `archive-v6/epics.md` line 812 (Story 3.7's `**FR/AD:**` line: `FR-17`).
