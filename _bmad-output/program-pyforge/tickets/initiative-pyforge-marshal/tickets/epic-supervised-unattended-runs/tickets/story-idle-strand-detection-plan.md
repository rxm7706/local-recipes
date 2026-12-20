---
title: 'Idle-strand detection'
type: feature
ticket: 5
created: '2026-08-03'
status: done
review_loop_iteration: 0
followup_review_recommended: true
context: ['{project-root}/_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/architecture-pyforge-marshal-2026-07-25/architecture-pyforge-marshal-2026-07-25.md']
warnings: [oversized]
baseline_revision: 'cb57737f2a453dba954701fde521b6c9da0a87a9'
final_revision: 'ec5f418104269fbbc9a4fd8f61bd0b5acf661d4e'
---

<intent-contract>

## Intent

**Problem:** A session that stops producing output but never exits is invisible to Story 3.4's supervisor today -- it samples pane content and log mtime every tick but discards both, so a wedged run burns tokens to a multi-million-token cap instead of being caught in minutes (the exact incident FR-12 exists to prevent).

**Approach:** Add a pure decision core (`core/supervise.py`, AD-20) that turns the accumulating tick-sample sequence into a 3-rung ladder position (nudge -> stop-and-retry -> defer), wire it into the supervisor's tick loop to execute each rung and journal it as `intent`->`outcome`, and close the two placeholder gaps Story 3.4 explicitly left for this story: the tmux target passed to the observer (today a non-resolving placeholder) and the harness-log path sampled for mtime (today the supervisor's own log).

## Boundaries & Constraints

**Always:**
- Idleness is measured only from `SessionObserverPort.pane_content`/`.mtime` -- never the agent's self-report (AD-9).
- The ladder decision is a pure function over a `Sequence[Sample]` (AD-20): no port, no clock call, no I/O inside it. Every ladder transition has a millisecond synthetic-sequence test.
- Fresh output (pane content OR mtime changed since the previous sample) re-arms the window: idle-elapsed resets to zero AND the last-acted rung resets to `NONE`, so a session that responds to a nudge earns a full threshold before the next rung.
- Each ladder rung is journaled as one `intent` entry then one `outcome` entry, never a single combined entry (matches the existing `Phase` pairing rule).
- `stop-and-retry` uses `HarnessPort.stop`+`HarnessPort.resume` (new methods, backed by `bmad-loop stop <harness_run_id>` / `bmad-loop resume <harness_run_id>`) -- confirmed live as the intended, supported pairing (hard-stop works against an unresponsive engine; resume re-derives state from the same run_id and self-clears any stale tmux session). A bare re-`bmad-loop run` is never used as the retry primitive: it mints an unrelated run id with no in-flight lock, so it would double-dispatch the same story against the old run's leftovers.
- After a successful `stop-and-retry`, the supervisor's in-memory `watched_pid` is replaced by the new one and the sample history resets (the new engine attempt starts its own fresh idle window).
- `defer` is terminal: after its outcome is journaled the supervisor exits its tick loop via a new `supervisor-detach` reason (`"idle-deferred"`), alongside the existing `"watched-process-exited"`.
- The idle threshold is an operator-configurable value, not a buried literal: add `idle_threshold_minutes` (default 25) as a 10th key in the closed `EffectivePolicy` vocabulary (SEED-tagged, alongside `max_dev_attempts`/`max_review_cycles`/`max_followup_reviews`, the closest existing analogs), threaded through `compose()`, `schemas/policy.json`, and `cli/config.py::_FIELD_ORDER`. `cli/spin.py` (which already composes `EffectivePolicy` before spawning) resolves the effective value and passes it as a 6th positional on the existing supervisor spawn argv -- the same mechanism `watched_pid`/`log_path` already use -- rather than having the supervisor re-read the materialized policy file itself.
- The tmux session for a run is `f"bmad-loop-{harness_run_id}"` (a fixed upstream formula, confirmed live) -- but the WINDOW inside it is never persisted or formula-derivable, so `pane_content`/the new `send_text` resolve the live window id via `tmux list-windows` at call time, not a cached or guessed target.
- `harness_run_id` (recovered once at attach, from the existing `run-launch` journal entry the inert-check already reads) is required for every ladder action that touches the session or the harness (nudge, stop-and-retry). If it is unavailable, the ladder cannot act: journal a registered finding once and continue heartbeat-only supervision (no crash, no guess).

**Block If:** none identified -- every action in this story is either already-precedented upstream (stop/resume, send-keys) or a pure function; no decision here needs human input.

**Never:**
- Full FR-16 deferral capture (reason-class taxonomy, cross-run attempt counting, preserved-work location) -- Story 3.7's surface. This story's `defer` outcome only records that the idle ladder exhausted and the run was stopped.
- FR-13/14 budget/token ceilings -- Story 3.6.
- A Marshal-level `resume` CLI verb or operator-facing resume flow -- Story 3.7. `stop-and-retry` calls `HarnessPort.stop`/`resume` directly from inside the supervisor loop.
- Desktop/file-marker notification channels -- FR-15, Story 3.7.
- Policy-driven customization of the ladder's shape (only the threshold is configurable; nudge -> stop-and-retry -> defer is a fixed 3-rung sequence).
- Widening `core.egress`'s token-redaction vocabulary for arbitrary third-party pane text -- a real, already-logged AD-34 gap that this story makes LIVE (pane content is now genuinely read) rather than closing; update the existing deferred-work entry's status, do not fix the vocabulary itself here.
- A second multiplexer backend -- tmux only, matching Story 3.4.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| Steady idle, no ladder yet | Samples show no pane/mtime change for < threshold | `evaluate_idle` returns `NONE`; no journal write, no action | No error expected |
| First threshold crossing | No change for >= 1x threshold, last acted rung is `NONE` | Ladder fires `nudge`: `idle-nudge` intent then outcome journaled; `send_text` called against the resolved window | `send_text` failure (no window resolves) is a registered finding, ladder still advances its own "last acted" bookkeeping so it doesn't retry nudge every tick |
| Fresh output after nudge | A later sample's pane/mtime differs from its predecessor | Idle-elapsed and last-acted rung both reset to zero/`NONE`; no further ladder action until a fresh full threshold elapses | No error expected |
| Second threshold crossing, still idle | No change for >= 2x threshold since last reset | Ladder fires `stop-and-retry`: `HarnessPort.stop` then `.resume`; `watched_pid` updated; `idle-stop-and-retry` intent/outcome journaled with `{old_pid, new_pid}`; sample history cleared | `stop` or `resume` raising `HarnessError` is caught, reported via a registered finding in the outcome payload, and the tick loop continues watching the (possibly still-wedged) original pid rather than crashing |
| Third threshold crossing, still idle | No change for >= 3x threshold since the last reset | Ladder fires `defer` (terminal): `idle-defer` intent/outcome journaled; supervisor writes `supervisor-detach` with `reason: "idle-deferred"` and exits its loop | No further ladder or heartbeat activity after detach |
| `harness_run_id` unavailable | The run-launch outcome entry's `harness_run_id` field is `None` | A registered finding is journaled once at attach; the tick loop continues heartbeats only, `evaluate_idle` is never consulted for this run | No crash |
| Window resolution finds zero or multiple candidates | `tmux list-windows` returns nothing, or more than one window with no clear active one | `pane_content`/`send_text` degrade to their existing documented `None`/`False` -- never raise | Logged via the existing "never raises" port contract, no new exception surface |

</intent-contract>

## Code Map

- `src/pyforge/marshal/core/supervise.py` -- NEW. `Sample` (frozen dataclass: `moment: datetime`, `pane_content: str | None`, `log_mtime: float | None`), `LadderRung` (`StrEnum`: `NONE`/`NUDGE`/`STOP_AND_RETRY`/`DEFER`), `evaluate_idle(samples: Sequence[Sample], *, threshold_s: float) -> LadderRung` -- pure, no I/O.
- `src/pyforge/marshal/ports/observer.py` -- EDIT. Add `send_text(self, session: str, text: str) -> bool` to `SessionObserverPort` (never raises; `False` on any failure to resolve a target or deliver).
- `src/pyforge/marshal/adapters/observer_mux.py` -- EDIT. Implement `send_text` (mirrors upstream's own `send-keys -l <text>` then `send-keys Enter` with a short settle delay). Add a private window-target resolver (`tmux list-windows -t <session> -F ...`, pick the sole/active window) shared by `pane_content` and `send_text`, replacing `pane_content`'s current bare-session target.
- `src/pyforge/marshal/ports/harness.py` -- EDIT. Add `stop(self, project: Path, run_id: str) -> bool` and `resume(self, project: Path, run_id: str, *, log_path: Path) -> int` (returns the resumed process's pid; raises `HarnessError` only on launch failure, matching `spin`'s convention).
- `src/pyforge/marshal/adapters/harness_bmadloop.py` -- EDIT. Implement `stop`/`resume`: `stop` runs `["bmad-loop", "stop", run_id]` synchronously via `ProcessPort.run`; `resume` detach-spawns `["bmad-loop", "resume", run_id]` via `ProcessPort.spawn_detached`, mirroring `spin`'s own detach recipe.
- `src/pyforge/marshal/supervisor/__main__.py` -- EDIT. `main()`'s argv grows from 5 to 6 positionals: `<home> <slug> <run_id> <watched_pid> <log_path> <idle_threshold_minutes>` (validated as a positive number; usage string updated). At attach: recover `harness_run_id` from the already-read `run-launch` entry; if present, derive `session_name = f"bmad-loop-{harness_run_id}"` and `harness_log_path = _run_dir(...) / "harness.log"` (duplicate the one literal, matching the existing `_tier3_path`/`_run_dir` duplication convention -- AD-9 forbids importing `cli.spin`). In the tick loop: sample real `pane_content(session_name)`/`mtime(harness_log_path)` (replacing today's placeholders and discarded returns), accumulate into a `list[Sample]`, call `evaluate_idle(..., threshold_s=idle_threshold_minutes * 60)`, and act on any rung above the last-acted rung -- journaling `idle-nudge`/`idle-stop-and-retry`/`idle-defer` as `intent`->`outcome` pairs, resetting sample history and `watched_pid` after a successful `stop-and-retry`, and exiting via `supervisor-detach reason="idle-deferred"` after `defer`. Guard: skip ladder evaluation entirely (heartbeat-only) when `harness_run_id` is unavailable.
- `src/pyforge/marshal/cli/spin.py` -- EDIT. Resolve `idle_threshold_minutes` from the already-composed `EffectivePolicy` (`seed_view()`) and append it as the supervisor spawn's 6th argv element.
- `src/pyforge/marshal/core/policy.py` -- EDIT. Add `idle_threshold_minutes` to `_SEED_KEYS`/`DEFAULT_POLICY` (default `25`), a validator (positive number, mirrors `max_dev_attempts`'s non-negative-int check), and its `compose()` merge entry.
- `src/pyforge/marshal/cli/config.py` -- EDIT. Add `idle_threshold_minutes` to `_FIELD_ORDER`.
- `src/pyforge/marshal/schemas/policy.json` -- EDIT. Add `idle_threshold_minutes` to `required` and `properties` (SEED, matching the other three).
- `src/pyforge/marshal/core/findings.py` / `core/verdict.py` -- EDIT. Register the new `MRS-SUPV-*` area (nudge-send failure, stop/resume failure, harness-run-id-unavailable), classify each `Verdict.WARN`.
- `src/pyforge/marshal/tests/unit/test_supervise.py` -- NEW. Full ladder-transition matrix against synthetic `Sample` sequences, millisecond runtime.
- `src/pyforge/marshal/tests/unit/test_supervisor.py` -- EDIT. Wire ladder execution into the existing fake-port harness; new tests per the I/O matrix above.
- `src/pyforge/marshal/tests/unit/test_observer_mux.py` -- EDIT. `send_text` tests; window-resolution tests (single window, multiple windows, zero windows).
- `src/pyforge/marshal/tests/unit/test_harness_bmadloop_spin.py` -- EDIT (or a sibling `test_harness_bmadloop_stop_resume.py`). `stop`/`resume` tests.
- `src/pyforge/marshal/tests/unit/test_spin.py` -- EDIT. Supervisor-spawn argv grows to 6 elements (the new `idle_threshold_minutes`); update the existing argv-contract test and its companion in `test_supervisor.py`'s `test_the_supervisor_accepts_the_argv_spin_actually_builds`.
- `src/pyforge/marshal/tests/unit/test_policy.py`, `tests/unit/test_cli.py` -- EDIT. New field's compose/validation/rendering coverage; update the hardcoded `9`/"9-key" assertions to 10.
- `_bmad-output/implementation-artifacts/deferred-work.md` -- EDIT. Update the AD-34 pane-redaction entry's status from latent to live; log any new Never-clause follow-ups this pass raises.

## Tasks & Acceptance

**Execution:**
- [x] `core/supervise.py` -- `Sample`/`LadderRung`/`evaluate_idle` -- the pure decision core AD-20 requires.
- [x] `ports/observer.py` + `adapters/observer_mux.py` -- `send_text` plus the shared window-target resolver -- the nudge delivery mechanism and the fix for `pane_content`'s placeholder target.
- [x] `ports/harness.py` + `adapters/harness_bmadloop.py` -- `stop`/`resume` -- the stop-and-retry primitive.
- [x] `supervisor/__main__.py` -- extend argv to 6 positionals (`idle_threshold_minutes`); resolve `harness_run_id`/session/harness-log-path at attach; wire `evaluate_idle` into the tick loop; execute and journal each rung; terminal `idle-deferred` detach.
- [x] `core/policy.py` + `cli/config.py` + `schemas/policy.json` -- `idle_threshold_minutes` as the 10th closed-vocabulary key.
- [x] `cli/spin.py` -- resolve the effective `idle_threshold_minutes` and pass it as the supervisor spawn's 6th argv element.
- [x] `core/findings.py` / `core/verdict.py` -- register and classify the new `MRS-SUPV-*` codes.
- [x] Unit tests for every new/edited module, including the full I/O matrix above.
- [x] `deferred-work.md` -- update the AD-34 entry's status; log new follow-ups.

**Acceptance Criteria:**
*(Story 3.5's ACs from `epics.md`, preserved as the contract of record.)*
- Given a running session, when idleness is evaluated, then it is measured from observable session output -- pane content and log modification time -- never from the agent's self-report
- And the threshold is configurable with a default of 25 minutes, materially below the session budget
- And fresh output re-arms the window
- And on expiry the supervisor takes the configured ladder action -- nudge, then stop-and-retry, then defer -- with each step journaled `intent` then `outcome` and counted
- And the decision is a pure function over a sample sequence, and every ladder behaviour has a test running in milliseconds against synthetic samples (AD-20)
- And the supervisor's poll interval is never longer than the active prompt-cache TTL, defaulting to <=60 seconds (NFR-14) -- already satisfied by Story 3.4's `_TICK_SECONDS = 60.0`; unchanged by this story

## Spec Change Log

### 2026-08-03 -- implementation-time deviations from the Code Map/Always bullet, verified against actual code

- **`cli/spin.py` did NOT already compose `EffectivePolicy` before this story.** The spec's own Always bullet states "`cli/spin.py` (which already composes `EffectivePolicy` before spawning) resolves the effective value and passes it as a 6th positional" -- verified live by reading the pre-existing `cli/spin.py` in full and grepping it for `compose`/`EffectivePolicy`/`seed_view`: none appear anywhere in the file before this story. `run_spin` only ever called `policy._is_valid_project_slug` (a shape check, not a composition). This story therefore ADDS the composition step itself: `run_spin` now reads the conventional project-policy file (mirroring `cli/config.py`'s own `conventional_project_policy_path`/`_read_project_policy` lookup, falling back to an empty project layer on a missing/unreadable file -- see the new deferred-work.md entry on why that fallback is silent rather than finding-bearing) and calls `policy.compose(project_slug=slug, project=project_policy_data, flags={})` immediately before building the supervisor's spawn argv. The resulting `idle_threshold_minutes` value is identical to what the (false) "already composes" premise would have produced; only the code path that gets there is new.
- **`adapters/harness_bmadloop.py::resume` does NOT literally call `ports.process.ProcessPort.spawn_detached`.** The Code Map's line for that file reads "`resume` detach-spawns `["bmad-loop", "resume", run_id]` via `ProcessPort.spawn_detached`, mirroring `spin`'s own detach recipe." Taken literally this would require `harness_bmadloop.py` to import `adapters/process_posix.py`'s `PosixProcess` (the sole implementation of `ProcessPort`) -- a direct violation of AD-4's "adapters never import each other" (already the explicit rationale `adapters/observer_mux.py`'s own docstring gives for NOT reusing `process_posix.py`, and the same constraint every other method on `BmadLoopHarness` already respects: `spin`/`attach`/`run_foreground` all call `subprocess`/`Popen` directly, never through an injected `ProcessPort`). Implemented instead as a raw `subprocess.Popen` call inside `resume` itself, reproducing `PosixProcess.spawn_detached`'s exact recipe (`start_new_session=True`, `stdin=DEVNULL`, both streams to `log_path`, `PYTHONUNBUFFERED=1`, never waited on) -- mirroring the MECHANICS `ProcessPort.spawn_detached` documents, not literally calling through that Protocol. `stop` is likewise a direct, synchronous `subprocess.run` call (mirroring `attach`'s own captured-output shape), not a call through `ProcessPort.run`.

### 2026-08-03 -- third follow-up review: Code Map deviations for the monotonic elapsed basis

- **`core/supervise.py::Sample` carries a FOURTH field, `monotonic_s: float | None`.** The Code Map specifies `Sample` as a frozen dataclass of exactly `moment: datetime`, `pane_content: str | None`, `log_mtime: float | None`. The third follow-up review found that measuring elapsed idle time from `moment` alone makes the ladder score wall-clock JUMPS as idleness: a host suspended for an hour mid-run (or an NTP step) advances `moment` across an interval in which the session was not running and could not have produced output, so at the shipped 25-minute default the first tick after wake nudged and the next one hard-stopped and relaunched a healthy engine. `moment` is kept -- it remains the journal's timestamp basis and the anchor `idle_since` returns -- and the new field is OPTIONAL with a `None` default, so `evaluate_idle` falls back to `moment` deltas whenever either endpoint lacks a monotonic reading. Every pre-existing synthetic-sequence test therefore keeps its exact previous semantics with no edit.
- **`ports/clock.py::ClockPort` grows a second method, `monotonic() -> float`** (implemented by `adapters/clock_system.py::SystemClock` over `time.monotonic`). The Code Map does not list either file. AD-20's injected-clock seam is the architecture-consistent home for the reading: the supervisor takes it once per tick alongside `now()` and passes it into the pure core as a plain value, never calling it from inside `core/**`.
- **`core/supervise.py` exports a new public `idle_anchor(samples) -> Sample | None`**, with `idle_since` delegating to it (so the two cannot disagree, the same discipline `evaluate_idle`/`idle_since` already share). The supervisor's post-nudge rebase needs BOTH of the anchor's time readings; pinning only `moment` while letting `monotonic_s` fall to the current tick's reading would restart the very elapsed count that rebase exists to preserve.
- **`supervisor/__main__.py` no longer records a `Sample` on a tick whose pane is unobservable.** The Code Map says the tick loop "accumulates into a `list[Sample]`" without qualification. Recording unobservable ticks made a flaked `capture-pane` read as two changes (text -> `None`, `None` -> text), re-arming the idle window every time it happened; dropping them keeps the history to genuine observations, which is also what makes the pane-keyed observability guard coherent.

## Review Triage Log

### 2026-08-03 -- Review pass
- intent_gap: 0
- bad_spec: 0
- patch: 11 (high 2, medium 7, low 2)
- defer: 3 (high 0, medium 1, low 2)
- reject: 1 (high 0, medium 0, low 1)
- addressed_findings:
  - `[high]` `[patch]` A successful `stop-and-retry` unconditionally reset the sample history, giving a persistently-wedged resumed process another full clean idle window every time -- with no retry-attempt cap, the ladder could cycle nudge -> stop-and-retry -> reset forever and never reach the terminal `defer` rung. Fixed: added `already_retried`, set once on a successful retry and never reset; any later idle recurrence escalates straight to `DEFER` instead of repeating nudge/stop-and-retry.
  - `[high]` `[patch]` The `defer` outcome only detached the supervisor's own loop and never stopped the watched harness process, contradicting this spec's own Never-clause text ("the run was stopped") -- a deferred run kept burning tokens fully unsupervised. Fixed: the `DEFER` branch now calls `harness.stop(home, harness_run_id)` best-effort (tolerant of failure, recorded in the outcome payload), before the loop exits either way.
  - `[medium]` `[patch]` `supervisor-heartbeat` could carry a stale `watched_alive` reading for the OLD pid in the same tick a `stop-and-retry` pid swap succeeded, reintroducing a defect class Story 3.4's own review had already fought to eliminate for the ordinary case. Fixed: `watched_alive` is recomputed against the NEW pid immediately after a successful swap, before that tick's heartbeat append.
  - `[medium]` `[patch]` A single `except HarnessError` around both `stop()` and `resume()` conflated "stop itself failed" (process possibly still alive) with "stop succeeded but resume then failed" (process confirmed dead) -- the latter silently fell through to an ordinary `"watched-process-exited"` detach later, masking a failed recovery as a normal completion. Fixed: split the handling; a `resume()` failure after a successful `stop()` now journals a distinct outcome and sets `deferred = True` instead of continuing to watch a pid already known dead.
  - `[medium]` `[patch]` `HarnessPort.stop()`'s documented `False` return (the run had already finished) was discarded, and `resume()` was called unconditionally regardless -- risking relaunching a run that had already completed cleanly. Fixed: `resume()` is now skipped when `stop()` returns `False`, journaling `already_finished: True` instead.
  - `[medium]` `[patch]` The idle-ladder evaluation block ran regardless of that tick's own freshly-computed `watched_alive`, so a process that exited naturally in the exact tick an idle threshold also crossed could still get a `stop-and-retry`/`defer` action fired against it, producing a misleading journal record. Fixed: the whole ladder block is now gated on `watched_alive` being `True` for that tick; the ordinary heartbeat still appends unconditionally.
  - `[medium]` `[patch]` `cli/config.py`'s own comment claimed `idle_threshold_minutes` is "deliberately NOT a `--set` target," but the key was in neither `_UNSETTABLE_KEYS` nor `_INT_SET_KEYS`, so `--set idle_threshold_minutes=30` was silently accepted, stayed an unconverted string, and only failed later as a misleading `MRS-POLICY-003` "malformed value". Fixed: added to `_UNSETTABLE_KEYS`, matching the comment's stated intent and the clean usage-error UX the other 4 non-settable keys already get.
  - `[medium]` `[patch]` `cli/spin.py`'s new `EffectivePolicy` composition for `idle_threshold_minutes` captured `policy.compose()`'s own returned `Finding`s into a variable that was never used again, so a malformed project-policy override silently fell back to the default with zero operator diagnostic. Fixed: these findings now flow into `spin`'s own reported findings, the same way every other WARN-tier finding in this command already surfaces.
  - `[medium]` `[patch]` `core/supervise.py::evaluate_idle`'s `threshold_s <= 0` guard did not reject `NaN` (IEEE 754 comparisons with NaN are always `False`), so a `NaN` threshold silently passed validation. Fixed: changed to `not (threshold_s > 0)`, verified live to correctly reject `NaN` while still accepting every valid positive value.
  - `[low]` `[patch]` A test's inline comment computed an idle-threshold-crossing tick using the wrong elapsed-time basis (measuring from tick-zero rather than from the first sample's own moment, taken one tick later) -- both numbers happened to floor to the same rung, so the test itself was correct, only its stated reasoning was wrong. Fixed: corrected the comment.
  - `[low]` `[patch]` `run_supervisor`'s `log_path` parameter (Story 3.4's placeholder mtime target) became genuinely unused internally once this story introduced `harness_log_path`, with no comment explaining why it's retained. Fixed: added a one-line note that it stays for the argv contract's own shape/stability, not for internal use -- no argv renumbering (out of proportion to the finding).

### 2026-08-03 -- Follow-up review pass

- intent_gap: 0
- bad_spec: 0
- patch: 16 (high 2, medium 8, low 6)
- defer: 2 (high 0, medium 2, low 0)
- reject: 5 (high 0, medium 2, low 3)
- addressed_findings:
  - `[high]` `[patch]` **The nudge's own echo re-armed the very window it was escalating from, making the ladder unable to escalate at all.** `send_text` types into the SAME pane `pane_content` samples, so the tick after a nudge captured a pane containing the supervisor's own text; `evaluate_idle` read that as fresh output, the rung fell back to `NONE`, and the run cycled nudge -> re-arm -> nudge forever without ever reaching `stop-and-retry` -- precisely the wedged-session recovery FR-12 exists to perform. Fixed: `core/supervise.py` gained a public `idle_since()` (which `evaluate_idle` now delegates to, so the two can never disagree), and a successful nudge re-captures the pane and collapses its sample history onto that text while PRESERVING the idle anchor -- so the echo counts as no change, elapsed idle time keeps accruing, and genuine agent output still re-arms.
  - `[high]` `[patch]` **`marshal factory spin` exited 1 for any project-policy finding, over a live, successfully launched run.** The previous pass spliced `policy.compose()`'s findings into `spin`'s own verbatim; `MRS-POLICY-001/002/003/004/006` all classify `Verdict.UNEVALUABLE` -> exit 1, so a single unknown key or malformed value anywhere in `marshal-policy.toml` re-classified a launched, supervised run as a failure -- and a caller retrying on non-zero would double-dispatch the story, the exact hazard this spec's own Design Notes give as the reason `stop`+`resume` is the retry primitive. Fixed: a new WARN-tier `MRS-SPIN-008` carries every underlying code and message, preserving the diagnostic without inheriting a verdict tier meant for `marshal config`.
  - `[medium]` `[patch]` The `already_retried` gate collapsed the post-retry ladder to `NONE -> DEFER`, so the FIRST threshold crossing on a freshly resumed run hard-stopped it with none of the harmless-first-response grace an un-retried run gets -- a long build or test on the resumed engine was enough. Fixed: the gate now bounds only `STOP_AND_RETRY` and above; a second `nudge` is still reachable.
  - `[medium]` `[patch]` `HarnessPort.resume` opened the wedged run's own `harness.log` with mode `"wb"`, truncating it -- destroying the only record of what the run was doing when it stopped producing output, at exactly the moment `stop-and-retry` fires and that record is most valuable. Fixed: `"ab"`; the port contract now documents append-never-truncate.
  - `[medium]` `[patch]` A short threshold let one tick skip ladder rungs: `evaluate_idle` floor-divides, so `idle_threshold_minutes = 0.25` against the fixed 60s tick reached `DEFER` on the second sample and hard-stopped a healthy run without ever nudging it -- contradicting this spec's own Never clause that the 3-rung sequence is fixed. Fixed: a new public `rung_at()` clamps escalation to one rung per tick, keeping the sequence intact for every threshold rather than rejecting small ones.
  - `[medium]` `[patch]` An all-`None` sample history (no pane AND no log mtime -- tmux missing from the detached sidecar's PATH, session torn down, `harness.log` absent) read as maximal idleness, because `None != None` is `False` and such a history never re-arms. Tolerable while `defer` merely detached; once `defer` gained its `harness.stop` call it turned a broken observation channel into a KILLED HEALTHY run. Fixed: the ladder is skipped entirely when nothing was ever observed -- heartbeat-only, exactly like an unresolvable `harness_run_id`.
  - `[medium]` `[patch]` The `defer` rung swallowed `HarnessError` into a bare `stopped: false` with no registered finding, unlike the identical call one branch up -- so the worst case this story exists to prevent (supervisor exits, wedged run keeps burning tokens unsupervised) had nothing at WARN tier anywhere. Fixed: `MRS-SUPV-002` is registered whenever the terminal stop does not take, whether it raised or returned `False`.
  - `[medium]` `[patch]` `stop()` returning `False` was journaled as `already_finished: True`. The port documents `False` as "any other determinable outcome", of which already-finished is only one example -- so this wrote into an append-only EVIDENCE journal a completion the process never observed, contradicting its own fresh `is_alive` reading from the same tick. Fixed: records `stopped: False` plus an `MRS-SUPV-002` saying what is actually known.
  - `[medium]` `[patch]` `core/policy.py::_valid_positive_number` accepted `float('inf')` (TOML 1.0 spells it natively), which composed cleanly, rendered as the effective value, and then silently disabled the idle ladder forever for every supervised run. Fixed: `math.isfinite` alongside the `> 0` test.
  - `[medium]` `[patch]` `supervisor/__main__.py::main`'s threshold guard was a bare `<= 0` -- the exact NaN footgun `evaluate_idle`'s own guard documents and negates. A NaN threshold passed, then surfaced one tick later as a `ValueError` reported as "cannot append to journal", blaming the journal for an argv defect and leaving a `supervisor-attach` with no matching detach. Fixed: `not (x > 0)` plus `math.isfinite`.
  - `[low]` `[patch]` A failed `resume` after a successful `stop` detached with `reason: "idle-deferred"` despite no `idle-defer` pair existing -- a consumer counting deferrals by entry kind saw zero while one reading detach reasons saw one, and a failed recovery was labelled with a reason class that misdescribes it (FR-16's own unit). Fixed: a distinct `"idle-retry-failed"` reason, threaded through a new `detach_reason` variable.
  - `[low]` `[patch]` `_NUDGE_TEXT` contained a `;` and a clause opening with `if`, delivered as a literal keystroke stream into whatever window tmux marks active -- so a mis-targeted nudge ran one bogus command and then hung the shell at a `>` continuation prompt forever, which the supervisor would then read back as a permanently unchanging pane. Fixed: reworded free of every shell metacharacter, with a test asserting so.
  - `[low]` `[patch]` The in-memory `samples` list grew one captured pane per tick for the run's whole life, with an O(n) rescan every 60s. Fixed: the history is pruned to the retained pair whenever a tick observes a change -- semantics-identical, since the retained pair pins the same reference moment.
  - `[low]` `[patch]` `cli/config.py`'s `--set` rejection called `idle_threshold_minutes` "list/mapping-typed" -- true of the other four unsettable keys, false of this plain number, and a false statement about the operator's own policy vocabulary that sends them hunting a type error which does not exist. Fixed: the message branches on the actual reason.
  - `[low]` `[patch]` `core/supervise.py`'s module comment and `rung_index` docstring both claimed `supervisor/__main__.py` imports `_RUNGS_IN_ORDER`; it never did (it imports `rung_index`). Fixed, and the private tuple is now documented as private.
  - `[low]` `[patch]` No test validated a ladder journal entry against the frozen `schemas/journal.json` -- the three ladder kinds are the first entries this module writes with `phase: intent`, a populated `intent_id`, and a nested `finding` object, so a shape mismatch would have shipped green and surfaced only as an unreadable line in a live run's journal. Fixed: a new test drives all three kinds plus both finding-bearing payloads through `jsonschema.validate`.

### 2026-08-03 -- Second follow-up review pass

- intent_gap: 0
- bad_spec: 0
- patch: 12 (high 2, medium 2, low 8)
- defer: 3 (high 0, medium 2, low 1)
- reject: 4 (high 0, medium 2, low 2)
- addressed_findings:
  - `[high]` `[patch]` **A broken observation channel still killed a healthy run -- the "UNOBSERVABLE is not IDLE" guard only caught a channel that never worked.** The previous pass's guard tested the WHOLE sample history for all-`None`, but the history trim retains one stale observed sample whenever a change occurs -- and a channel GOING DARK is itself a change. So a channel that broke mid-run (the engine's tmux window closed while it kept working in-process) left that stale sample at the front forever, the `all(...)` test stayed `False`, and the ladder ran anyway, anchored on the instant the channel died: nudge, then a genuine hard stop and relaunch of a perfectly healthy engine. Fixed: the guard now tests THIS tick's own sample -- the only one that answers "can this run be observed right now" -- which subsumes the never-observable case it replaces.
  - `[high]` `[patch]` **A nudge reporting failed delivery reopened the infinite nudge -> re-arm -> nudge loop.** `send_text` sends the text and the submitting `Enter` as two separate tmux calls and returns only the second one's fate, so `False` does not mean nothing was typed. The echo-neutralizing rebase was conditioned on that return, so a paste that landed before a failing or timing-out `Enter` left the supervisor's own text in the observed pane with nothing collapsing it away -- `stop-and-retry` became unreachable through the partial-delivery door, exactly the defect the previous pass fixed for the success path. Fixed: the rebase runs regardless of `sent` (when nothing was typed the re-capture equals the pane already sampled, making it a semantic no-op).
  - `[medium]` `[patch]` A run's FINAL `supervisor-heartbeat` asserted `watched_alive: True` for a process the supervisor had just stopped. Both branches that kill the watched pid -- the terminal `defer` stop, and a `resume()` failure after a confirmed-successful `stop()` -- left the top-of-tick reading in place, while the same tick's heartbeat still appended below it, directly under an outcome saying the process was stopped. Fixed: both recompute, for the same reason the stop-and-retry branch already did.
  - `[medium]` `[patch]` `MRS-SPIN-008` misattributed every project-policy finding to the idle threshold. `compose()` is called over the whole 10-key vocabulary, so an unknown key or a malformed `max_dev_attempts` produced a WARN asserting, on a successful launch, that "the threshold fell back to its composed default" when it had not -- sending the operator hunting a defect in a key that was never involved. Fixed: the message now says every key a finding NAMES kept its composed default, which is what actually happened.
  - `[low]` `[patch]` `run_supervisor` accepted a threshold that overflows to infinite seconds. `main()`'s guard checks `idle_threshold_minutes` for finiteness, but the ladder consumes `minutes * 60` and `1e308 * 60.0` is `inf` -- precisely the value that guard and `core/policy.py`'s validator exist to reject, because every elapsed/`inf` floor-divides to `NONE` and silently disables the ladder for the run's whole life. Fixed: the derived seconds value is validated.
  - `[low]` `[patch]` `run_supervisor` carried no threshold guard at all despite being a public entry point every test drives directly; a bad value surfaced a tick later as `evaluate_idle`'s `ValueError`, caught by the journal-write handler and misreported as "cannot append to journal", leaving a `supervisor-attach` with no matching detach. Fixed by the same guard, placed before anything is journaled.
  - `[low]` `[patch]` A denormal-small `threshold_s` overflowed `evaluate_idle`'s own division to `inf`, and `int(inf)` raises `OverflowError` -- neither `FsError` nor `ValueError`, so it escaped the supervisor's tick handler and would kill the sidecar with a raw traceback after `supervisor-attach`. Fixed: an infinite ratio saturates to `DEFER`, which is what it means under this function's own floor-and-cap definition.
  - `[low]` `[patch]` `defer`'s finding message was garbled on the non-raising path: the detail string restated the whole clause its own frame already said, producing "could not stop harness run bmad-loop reported harness run '...' was not stopped". Fixed: the frame names the run, the detail says only what is known about why.
  - `[low]` `[patch]` `idle_since` is public and called directly by the supervisor but carried none of `evaluate_idle`'s type guards, so the input that earns a documented `TypeError` one call over raised a raw `AttributeError` from inside its `zip` -- an exception class outside the tick's own handler. Fixed: the same guard, so the two genuinely cannot disagree.
  - `[low]` `[patch]` `resume` appended to the wedged run's `harness.log` (the previous pass's fix) but wrote no boundary, so the resumed attempt's output was byte-concatenated onto the record the append exists to preserve. Fixed: a best-effort one-line marker ahead of the child's own writes; the port contract documents it.
  - `[low]` `[patch]` The history trim only fired on a tick that observed a CHANGE, so the two paths that never observe one again -- an unobservable channel (now heartbeat-only, so it never terminates via `defer`) and any long resting run -- still grew one `Sample` per tick for the whole run, with an O(n) rescan every 60s. Fixed: a semantics-preserving no-change prune to `[first, second, latest]`, with a test proving the idle anchor survives it.
  - `[low]` `[patch]` A `test_observer_mux.py` assertion loop over recorded subprocess kwargs would pass vacuously if the adapter ever stopped calling `subprocess.run`, while still reading as a green cross-call hardening check. Fixed: the call count is asserted first.

### 2026-08-03 -- Third follow-up review pass

- intent_gap: 0
- bad_spec: 0
- patch: 10 (high 2, medium 4, low 4)
- defer: 1 (high 0, medium 0, low 1)
- reject: 0
- addressed_findings:
  - `[high]` `[patch]` **The "UNOBSERVABLE is not IDLE" guard was dead code in production, and the test that covered it could not fail.** Both reviewers reproduced this independently. The guard required `pane_content` AND `log_mtime` to both be `None`, but `cli/spin.py` opens `harness.log` before it spawns the supervisor at all, so `mtime()` always returns a float and the condition could never hold in a real run. With tmux merely missing from the detached sidecar's PATH, the pane read `None` every tick while that static float held each sample equal to its predecessor forever -- an unchanging value cannot re-arm -- so the ladder ran its full sequence (nudge, a genuine `stop`+`resume`, then a terminal `defer` that hard-stops the run) against a process observed ALIVE on every one of those ticks. This is the third consecutive pass to aim at this defect and the first to reach it; the two prior fixes were verified against a `FakeObserver` whose `mtime` returned `None` unconditionally, which no production run can do. Fixed: the guard now keys on the PANE alone -- the only channel that observes the AGENT, since `harness.log` is the engine's own stdout and a working agent can go a long time without the engine writing a line -- and `FakeObserver.mtime` now returns a real constant float by default. Verified by mutation: restoring the old `and` form fails both unobservable tests, which previously passed against it.
  - `[high]` `[patch]` **Elapsed idle time was measured on the wall clock, so a host suspend was scored as idleness.** `Sample.moment` is a `ClockPort.now()` reading, and wall clocks jump. A laptop suspended for an hour mid-run -- the ordinary case for the overnight unattended runs this supervisor exists to watch -- advances `moment` across an interval in which the session was not running and could not possibly have produced output. At the shipped 25-minute default that meant a nudge on the first tick after wake and a genuine hard stop and relaunch of a perfectly healthy engine 60 seconds later. Fixed: `ClockPort` gained `monotonic()`, `Sample` gained an optional `monotonic_s`, and `evaluate_idle` prefers the monotonic pair when both endpoints carry one (falling back to `moment` deltas otherwise, so every pre-existing synthetic test keeps its exact semantics). `CLOCK_MONOTONIC` excludes suspended time and cannot be stepped. Verified by mutation at both the pure-core and the `run_supervisor` level.
  - `[medium]` `[patch]` A flaky `capture-pane` re-armed the idle window and could keep a wedged run alive indefinitely. A capture that merely timed out under load returned `None` for one tick and text again after, which the history recorded as TWO changes (text -> `None`, `None` -> text). A wedged session whose capture flaked once per threshold window could never accumulate a full threshold and burned to the token cap with the ladder permanently at rest. Fixed: unobservable ticks are dropped rather than recorded, so the idle anchor survives the gap and elapsed time keeps accruing across it, while genuine output on the far side still re-arms.
  - `[medium]` `[patch]` The nudge's echo still re-armed the window through a TIMING door. `send_text` settles 0.3s between the literal paste and the submitting Enter, then returns immediately -- but `tmux send-keys` returns once tmux has QUEUED the keys, not once the target has processed them and redrawn. The supervisor re-captures that pane the instant `send_text` returns, so the rebase baseline was the PRE-submit frame; the post-submit redraw (input cleared, message in the transcript) landed in the next tick's capture 60s later and read as fresh session output. That is the nudge -> re-arm -> nudge loop the previous pass closed, reopened -- `stop-and-retry` unreachable again no matter how wedged the session. Fixed: `send_text` settles AFTER the Enter as well, with a test asserting the full ordering rather than just the sleep count.
  - `[medium]` `[patch]` A `resume` that bmad-loop REJECTED was journaled as a successful retry and then as a clean completion. `HarnessPort.resume` returns the pid it spawned, which proves only that the spawn worked: `bmad-loop resume` exits non-zero -- after starting normally -- for an unknown run ref, a run whose engine it still considers alive, an already-finished run, or missing base skills. In every one of those cases the supervisor wrote a clean `{old_pid, new_pid}` outcome with no finding and detached with the ordinary `"watched-process-exited"`, recording a failed recovery as a normal completion in an append-only EVIDENCE journal. Fixed: a resumed pid that does not survive its first tick now carries `MRS-SUPV-002` on the detach entry and the `"idle-retry-failed"` reason the story already defines.
  - `[medium]` `[patch]` The new post-launch project-policy read was the only unguarded step on a path where a harness is already live. It caught `PolicyIOError` alone, but `tomllib.load` raises a bare `RecursionError` on a deeply nested document -- neither an `OSError` nor a `ValueError` -- which escaped `run_spin` after the run was launched and journaled and BEFORE the supervisor was spawned, leaving a running, unsupervised harness and a non-zero exit that invites the caller to retry and double-dispatch the same story. Fixed: the read is now broadly guarded, matching this module's own stated rule that it "must never abort an otherwise-successful harness launch".
  - `[low]` `[patch]` `core/policy.py`'s validator accepted `1e308`: finite here, infinite where it is used. Every consumer converts the field to seconds and `1e308 * 60.0` is `inf` -- exactly the value the `isfinite` check was added to reject -- so it composed cleanly, rendered as the effective policy, and was then rejected by the supervisor's own guard one process later. The sidecar exited 1 silently (its stderr goes only to `supervisor.log`) while `spin` had already printed a `supervisor_pid` and exited 0, telling the operator a run was supervised when nothing was watching it. Fixed: the derived seconds value is validated too, making it an ordinary visible malformed-value finding.
  - `[low]` `[patch]` `FakeObserver.mtime` returned `None` unconditionally, giving the mtime leg of the observation channel zero coverage and making two "unobservable" tests assert a state production can never reach. This is what let the high-severity guard defect above survive three review passes. Fixed alongside it, with the honest constant-float default and an optional sequence for tests that need the channel to change.
  - `[low]` `[patch]` `run_supervisor`'s threshold guard opened with an unprotected `float()`, 13 lines before the try/except that would have contained it -- so a direct caller (which the guard's own justification names as the reason it exists) got a raw `TypeError`/`ValueError` instead of the clean non-zero return. Fixed: the conversion is guarded. (The reviewer's example, `"25"`, is not actually a rejected value -- `float` converts it -- so the test covers genuinely non-numeric inputs and says so.)
  - `[low]` `[patch]` A comment justifying the `_MAX_PROBEABLE_PID` refusal claimed the story enumerates "exactly TWO detach reasons", when the same story added `"idle-retry-failed"` as a third -- a false statement about this story's own design, leaving the boundary decision unable to be re-derived on its own terms. Fixed: the argument now rests on where it always rested, which is refusing to journal an exit the process never observed.

## Design Notes

**Why `stop`+`resume`, never a raw kill or a bare re-`run`.** Verified live against this repo's own upstream `bmad-loop` install: a bare re-`bmad-loop run` mints an unrelated run id with no in-flight lock anywhere in the engine, so it would happily re-select and double-dispatch the very story the wedged run is still (nominally) working, racing against whatever worktree/branch/agent-window state that run left behind. `bmad-loop stop <run_id>` (hard path) SIGTERMs-then-force-kills without needing the target to cooperate, tears down its tmux session, and marks it stopped; `bmad-loop resume <run_id>` reloads that exact run's state, re-derives its original selectors, self-clears any stale session, and (under this repo's own `scm.isolation=worktree` policy) auto-recovers the abandoned in-flight task from its baseline commit. This is the one pairing upstream itself documents and exercises for exactly this scenario.

**Why the window target is resolved live, never cached or formula-derived.** The session name is a pure formula (`bmad-loop-{harness_run_id}`, verified live), but the window id is backend-assigned at creation and never persisted anywhere Marshal could read it back from -- confirmed by grepping a live `state.json`/`journal.jsonl` for `window_id`/`native_id` and finding neither. Querying `tmux list-windows` at call time is also what upstream's own multiplexer seam recommends over caching a native id.

**Why `idle_threshold_minutes` joins the closed policy vocabulary rather than a hardcoded constant (unlike Story 3.4's `_TICK_SECONDS`).** `_TICK_SECONDS` had no AC calling it configurable; FR-12's own AC explicitly does ("the threshold is configurable"). The three existing SEED fields (`max_dev_attempts`/`max_review_cycles`/`max_followup_reviews`) are the established home for exactly this shape of operator-tunable numeric ceiling -- extending that vocabulary is the precedented path, not new surface invented for this story alone.

**Why the ladder rung is derived by floor-division over elapsed-since-last-change rather than a stateful counter threaded through the loop.** AD-20 requires the DECISION to be a pure function over the sample sequence -- computing `rung = min(idle_elapsed // threshold, DEFER)` from the samples alone (no external mutable ladder state passed in) keeps `evaluate_idle` trivially replayable against any synthetic sequence. The supervisor's own tick loop is the only place that tracks "last rung acted on," purely to decide whether THIS tick's computed rung is new -- an ordinary imperative concern, not part of the tested pure contract.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` — expected: pass (station policy verify command; reconciled 2026-08-30 after policy drifted from this spec's original declaration).
- `pixi run --frozen -e pyforge-ci pyforge-deps-test` — expected: pass (station policy verify command; reconciled 2026-08-30 after policy drifted from this spec's original declaration).

**Manual checks (if no CLI):**
- Against a real provisioned loop home: launch a run, let it idle past a shortened test threshold, confirm a `tmux capture-pane` snapshot shows the nudge text landed in the pane and `journal.jsonl` gains matching `idle-nudge` intent/outcome entries.

## Auto Run Result

Status: done (third follow-up review pass, `final_revision` `ec5f4181`)

**Summary.** A fresh adversarial + edge-case review over the full Story 3.5 diff (`cb57737f..HEAD`, 20 files). Two independent reviewers converged on the same top defect. Triage: 0 intent_gap, 0 bad_spec, 10 patch (2 high, 4 medium, 4 low), 1 defer, 0 reject. All 10 patches applied; the 1 defer appended to the ledger as a new entry.

**Files changed (this pass).**
- `core/supervise.py` -- `Sample` gains optional `monotonic_s`; new public `idle_anchor`; new private `_anchor_index` shared by `idle_since`/`evaluate_idle`; elapsed prefers the monotonic pair.
- `ports/clock.py` + `adapters/clock_system.py` -- `ClockPort.monotonic()` and its `time.monotonic` implementation.
- `supervisor/__main__.py` -- pane-keyed observability guard; unobservable ticks no longer recorded; monotonic sampling; anchor's monotonic pinned across the nudge rebase; resume-acceptance verification on the detach entry; guarded `float()` in the threshold check; corrected `_MAX_PROBEABLE_PID` rationale.
- `adapters/observer_mux.py` -- `send_text` settles after the submitting Enter.
- `cli/spin.py` -- the post-launch project-policy read can no longer abort a live launch.
- `core/policy.py` -- rejects thresholds whose derived seconds overflow to `inf`.
- 5 test files -- `FakeObserver.mtime` returns a real float (with an optional sequence), `FakeProcess` gains `dead_pids`, `AdvancingClock` gains `monotonic`/`jump_wall_clock`, plus 8 new regression tests.

**Verification.**
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` -- **1661 passed, 9 deselected** (was 1658 before this pass; zero regressions).
- `pixi run --frozen -e pyforge-marshal lint-imports --config src/shared/packages/pyforge-marshal/pyproject.toml --no-cache` -- **3 kept, 0 broken** (AD-4, AD-3, AD-9 all hold; the supervisor still does not reach `cli`).
- **Mutation-verified**, not just green: reverting the pane-keyed guard fails both unobservable tests (which passed against the old code); reverting the monotonic basis fails the wall-clock-jump tests at both the pure-core and `run_supervisor` levels; each passes again against the restored code. The flaky-pane test was rewritten mid-pass after mutation testing showed the first version did not discriminate.

**Follow-up review recommended: `true`.** Two high-severity behavioural fixes, one of which (the monotonic elapsed basis) widens a port, its adapter, the pure decision core's value type, and the tick loop together. Breadth (7 production files) and consequence (both fixes change whether a live run gets hard-stopped) both argue for an independent pass.

**Residual risks.**
- The monotonic fallback is deliberately silent: a caller supplying only `moment` gets the old wall-clock semantics with no diagnostic. That is what keeps every pre-existing synthetic test valid, but it means a future caller that forgets `monotonic_s` inherits the suspend defect without warning.
- `_resolve_window` still targets whichever window tmux marks ACTIVE, so an operator attaching and switching windows re-points the supervisor's observation — already on the ledger, untouched here.
- Two ledger entries (the "unobservable vs idle" `Sample`-shape entry and the unbounded-`samples` growth entry) are now substantially addressed by this pass's fixes, but were **left unmodified per the invocation's explicit instruction** that the orchestrator owns existing entries' status.

## Criteria from v6 epics.md (Story 3.5)

As the operator,
I want a session that stopped producing output but did not exit to be caught in minutes, not at a 4M-token cap,
So that the failure that cost three story attempts in one wave cannot recur.

**Type:** feature • **Effort:** L • **Deps:** S-3.4 • **FR/AD:** FR-12; NFR-4; AD-9, AD-20, AD-32
**Surface:** `core/supervise.py`, `supervisor/`, `tests/unit/test_supervise.py`

**Acceptance Criteria:**

**Given** a running session
**When** idleness is evaluated
**Then** it is measured from **observable session output** — pane content and log modification time — never from the agent's self-report
**And** the threshold is configurable with a default of 25 minutes, materially below the session budget
**And** fresh output re-arms the window
**And** on expiry the supervisor takes the configured ladder action — nudge, then stop-and-retry, then defer — with each step journaled `intent` then `outcome` and counted
**And** the decision is a **pure function over a sample sequence**, and every ladder behaviour has a test running in milliseconds against synthetic samples (AD-20)
**And** the supervisor's poll interval is never longer than the active prompt-cache TTL, defaulting to ≤60 seconds (NFR-14)

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-REQ-12` (FR-12). Restored: `MARSHL-REQ-12` from `archive-v6/epics.md` line 772 (Story 3.5's `**FR/AD:**` line: `FR-12`).
