"""The central finding-code registry (Story 1.1, architecture spine AD-15).

Every failure or warning Marshal ever emits carries a stable machine code
from this one registry, plus a human message (AD-15). Codes are never
reused or renumbered. Format: ``MRS-<AREA>-<NNN>`` (Consistency Conventions'
``Findings`` row) -- e.g. ``MRS-GATE-001``.

``REGISTERED_CODES`` shipped Story 1.1 as an empty ``frozenset()`` --
``marshal --version``/``--help`` bypass the envelope entirely (mirrors
``pyforge-doctor``), so nothing emitted a real finding yet. Story 1.2's
``core/identity.py`` is the first real caller: ``MRS-IDENT-001`` (a
malformed story key) and ``MRS-IDENT-002`` (a non-conforming merge subject)
are its two registered codes. Story 1.3's ``core/policy.py``/``cli/config.py``
add the registry's second real caller: ``MRS-POLICY-001`` (an unknown
top-level policy key), ``MRS-POLICY-002`` (a malformed STATIC field value),
``MRS-POLICY-003`` (a malformed SEED field value), ``MRS-POLICY-004``
(a CLI-boundary I/O failure resolving or writing policy -- an unreadable
``--project-policy`` file or an unwritable ``--materialize`` target),
``MRS-POLICY-005`` (no project slug supplied -- the composed policy omits
its project-derived seed path), and ``MRS-POLICY-006`` (a malformed project
slug -- not usable as a single path segment). 001-004 and 006 classify
``Verdict.UNEVALUABLE``; 005 classifies ``Verdict.WARN`` (a bare
no-active-project invocation legitimately shows the defaults and exits 0)
-- see ``core/verdict.py``. Story 1.4's ``cli/init.py`` adds the registry's
third real caller: ``MRS-INIT-001`` (a malformed project slug -- the shape
check itself is shared with ``core/policy.py`` via
``is_valid_project_slug``, but ``init`` registers its own code since
``marshal init`` is a distinct command with its own envelope),
``MRS-INIT-002`` (the slug names no known BMAD project -- no
``_bmad-output/projects/<slug>/planning-artifacts`` in the main checkout),
``MRS-INIT-003`` (the loop home's active-project marker and its two top-level
artifact symlinks disagree, or agree on a project other than the one requested,
or either symlink names another project or carries a target shape this command
never writes -- a prior partial failure or hand configuration, blocked before the
links or the marker are written, never repointed), and ``MRS-INIT-004`` (a ``git``/filesystem
operation failed -- worktree add, marker write, or symlink repoint -- or a
blocking in-home check found the provisioned tree missing the project the
symlink would target). 001-002 classify ``Verdict.UNEVALUABLE`` (Marshal
could not determine what to provision); 003-004 classify ``Verdict.ERROR``
(a real operation was attempted and failed, or was blocked to avoid
compounding an existing failure) -- see ``core/verdict.py``. Story 1.5's
``tier3_backlink`` step (still ``cli/init.py``) adds a fifth code,
``MRS-INIT-005``: a real, non-empty directory already occupies the loop
home's local Tier-3 path (``_bmad-output/projects/<slug>/implementation-artifacts``)
-- the safe, structural refusal to silently replace it with a backlink to the
main checkout's canonical copy (see the spec's Design Notes on why this is a
distinct code from ``MRS-INIT-004`` rather than a message a caller would need
to string-match). Since Story 136.8 it also names a real directory or file,
empty or not, at the home's top-level ``_bmad-output/implementation-artifacts``,
refused before the ``symlink`` step writes. It classifies ``Verdict.ERROR``, the
tier of 003-004: attempted and blocked, not "could not evaluate". Story 1.6's read-only ``cli/init.py::run_homes``
(``marshal homes``, FR-4/FR-8) adds the registry's fourth real caller and its
own three codes: ``MRS-HOMES-001`` (a discovered home's marker slug, symlink
slug, or branch-derived slug disagree -- the three-way check that closes
``MRS-INIT-003``'s own narrower two-way blind spot named in deferred-work,
scoped to this NEW command only; the SAME code also names the main
checkout's own marker/symlink pair disagreeing, checked by the identical
two-way rule with no branch-derived third leg), ``MRS-HOMES-002`` (a home's
local Tier-3 backlink resolves, BY REALPATH, to a directory other than its
expected canonical store), and ``MRS-HOMES-003`` (a ``git``/filesystem
operation failed while gathering state -- the same "real operation attempted
and did not complete" tier as ``MRS-INIT-004``, not "could not evaluate").
All three classify ``Verdict.ERROR``, following ``MRS-INIT-003/004/005``'s
precedent: a real isolation check ran and found (or could not complete)
a real violation. Story 1.7's ``cli/init.py::run_preflight``
(``marshal preflight``, FR-7/FR-47/FR-52) adds the registry's fifth real
caller and its own ten codes, one per report check plus one shared by two
pre-provisioning gates, plus a pre-I/O slug-shape gate: ``MRS-PREFLIGHT-001``
(the ``bmad-loop`` harness binary is not on ``PATH``), ``MRS-PREFLIGHT-002``
(the harness's ``--version`` is outside the declared ``>=0.9.0,<0.10`` range,
or could not be determined at all), ``MRS-PREFLIGHT-003`` (no multiplexer
backend is available), ``MRS-PREFLIGHT-004`` (the configured adapter cannot
be resolved, or its binary is not on ``PATH``), ``MRS-PREFLIGHT-005`` (the
story feed is missing or unparseable), ``MRS-PREFLIGHT-006`` (a configured
verify command's executable is not on ``PATH``), ``MRS-PREFLIGHT-007``
(``main`` is checked out in more than one worktree, or that could not be
verified), ``MRS-PREFLIGHT-008`` (the configured adapter's first-run
requirement is unacknowledged, OR the acknowledgement state path could not
be resolved, OR a requested acknowledgement could not be recorded -- all
three are "the first-run gate is not satisfiably recorded"), and
``MRS-PREFLIGHT-009`` (a seed-file copy failed, OR the loop-home ROOT could
not be resolved, OR the loop home named on the command line is not
provisioned at all -- the latter two checked before any of the other eight,
sharing this code rather than adding more: each is "a real filesystem
precondition this command needs is not met", the same tier as the seed-copy
failure). All nine
classify ``Verdict.ERROR`` -- a real prerequisite check ran and failed, the
same tier as ``MRS-INIT-003/004/005``/``MRS-HOMES-*``, never "could not
evaluate". ``MRS-PREFLIGHT-010`` (a malformed project slug, checked before
any filesystem read/write -- review finding: an unvalidated slug could
resolve OUTSIDE the loop home via ``..``/an absolute path, and the seed-copy
step would then write real bytes there) classifies ``Verdict.UNEVALUABLE``
instead, mirroring ``MRS-INIT-001``'s own tier for the identical shape check:
a malformed slug means Marshal cannot determine what to preflight, not that
a gate failed. Story 1.8's ``cli/init.py::run_teardown`` (``marshal
teardown``, NFR-6/AD-29) adds the registry's sixth real caller and its own
three codes: ``MRS-TEARDOWN-001`` (a malformed project slug, including a
shape git rejects as a branch-name component -- the same pre-I/O shape gate
``run_init`` already applies, reusing its identical checks rather than a
third slug regex; ``run_preflight`` does not apply this same git-ref-shape
guard today, a pre-existing gap this story surfaced but did not cause),
``MRS-TEARDOWN-002`` (a git operation
failed -- resolving the current working directory or the loop-home root,
resolving worktree/branch state, or the removal itself -- or an on-disk
state git can no longer account for: a deregistered home path that still
exists and was never checked for uncommitted work), and
``MRS-TEARDOWN-003`` (refused: the home -- or a worktree registered inside
it, Story 82.8 -- has uncommitted changes, the
branch's content is not yet safely captured on ``main``, or the AD-29
promotion-reachability stub names something unreachable -- and ``--force``
was not supplied; the one finding names every triggering condition).
``MRS-TEARDOWN-001`` classifies ``Verdict.UNEVALUABLE`` (Marshal cannot
determine what to tear down), the same tier as ``MRS-INIT-001``/
``MRS-PREFLIGHT-010``'s identical shape check; ``MRS-TEARDOWN-002/003``
classify ``Verdict.ERROR``, the same tier as every other story's
real-operation-attempted-and-did-not-complete codes -- see
``core/verdict.py``. Story 1.9's ``cli/init.py::run_preflight`` (packaging,
FR-52/FR-57) graduates the harness-version check and adds an eleventh
code, ``MRS-PREFLIGHT-011`` (a resolvable, same-major harness version that
lies outside the declared minor range, ``>=0.9.0,<0.10``) -- previously
this state shared ``MRS-PREFLIGHT-002`` with the undeterminable/
major-mismatch case; it is now split into its own code because it does
NOT block: ``MRS-PREFLIGHT-002`` remains for ``harness_version is None``
or a genuine major-version mismatch (``Verdict.ERROR``, blocking,
unchanged), while ``MRS-PREFLIGHT-011`` classifies ``Verdict.WARN``
(non-blocking) -- see ``core/verdict.py``. Story 2.1's ``cli/gate.py``/
``core/gate.py`` (``marshal gate evaluate``, FR-20) add the registry's
seventh real caller and its own five codes: ``MRS-GATE-001`` (a configured
verify command ran and exited non-zero), ``MRS-GATE-002`` (a verify
command's executable could not be launched at all -- surfaced by the
injected ``ProcessPort``, never a pre-flight ``shutil.which`` check),
``MRS-GATE-003`` (a verify command's string could not be ``shlex.split``,
e.g. an unterminated quote), ``MRS-GATE-004`` (``verify_commands`` composed
to the empty tuple -- Marshal's own ``DEFAULT_POLICY`` value, not a
project's declared intent to skip gating), and ``MRS-GATE-005`` (``--run
<id>`` was supplied but no run-journal fold exists yet -- ``core/journal``
is Story 3.1/3.2, both ``backlog``). ``MRS-GATE-001`` classifies
``Verdict.GATE_FAILED`` -- the table's first classification into that rung,
distinct from every prior code's ``Verdict.ERROR``/``Verdict.UNEVALUABLE``
tier: a REAL check ran and failed, not "an internal Marshal operation
failed" or "could not evaluate". ``MRS-GATE-002``/``003``/``005`` classify
``Verdict.UNEVALUABLE`` (Marshal could not run the check at all -- the same
tier as ``MRS-PREFLIGHT-006``'s own verify-command-resolvability code);
``MRS-GATE-004`` classifies ``Verdict.WARN``, the same tier as
``MRS-POLICY-005``/``MRS-PREFLIGHT-011`` -- a legitimate, non-blocking
bootstrap state, never a silent ``clean`` -- see ``core/verdict.py``. Story
2.4's ``core/gate.py::classify_doc_only_declaration`` adds a sixth code,
``MRS-GATE-006`` (the worktree has no changes AND the story was not
declared doc-only -- the one combination indistinguishable from a story
that silently failed to do its work). It classifies ``Verdict.GATE_FAILED``,
the same tier as ``MRS-GATE-001``: a real, determinable outcome (Marshal
evaluated and found nothing produced while no doc-only exemption was
claimed), never "could not evaluate" -- see ``core/verdict.py``. Story
3.2's ``core/journal.py::fold`` adds the registry's eighth real caller and
its own two codes: ``MRS-JOURNAL-001`` (a journal line that failed to
parse as JSON, or parsed but failed one of ``build_entry``'s own shape
invariants) and ``MRS-JOURNAL-002`` (a ``sidecar_ref`` payload whose blob
is missing from the caller-supplied ``sidecars`` mapping, or whose text is
not valid JSON, or whose decoded value is not itself a JSON object). Both
classify ``Verdict.UNEVALUABLE`` (AD-8): a quarantined line's own story key
and decision domain could not be evaluated, never a gate that failed --
see ``core/verdict.py``. Story 3.3's ``cli/loop_run.py`` (``marshal factory
loop``/``attach``, FR-9/FR-17) adds the registry's ninth real caller and its
own six codes: ``MRS-LOOP-001`` (a malformed project slug, checked before
any I/O -- the same pre-I/O shape gate every sibling command's own
``MRS-INIT-001``/``MRS-PREFLIGHT-010``/``MRS-TEARDOWN-001`` applies),
``MRS-LOOP-002`` (the loop home is not provisioned -- ``fs.is_dir(home)`` is
``False``, its Tier-3 backlink is absent, or that backlink dangles),
``MRS-LOOP-003`` (nothing is running, so a retry is safe -- either NO harness
process was started, or (Story 82.7) one was started and exited before its
starting line appeared, the message quoting the tail of ``harness.log`` --
covers ``loop``'s detached launch, ``run_foreground``'s synchronous one, and
``attach``'s exec failing to launch at all (a missing binary, a launch-time
``OSError``), AND ``run_loop``'s two pre-spawn filesystem setup failures,
creating the run directory and journaling the ``intent``, which abort before
``HarnessPort.launch_loop`` is ever called. Review finding, Blind Hunter: the
earlier wording said "could not be LAUNCHED at all", which was false for
those latter two of its six emit sites. One code serves them all because
they share the property a caller acts on -- nothing is running, so a retry
is safe -- and each site's own message names which one it was), ``MRS-LOOP-004`` (the
harness's own self-minted ``harness_run_id`` could not be recovered within
``loop``'s bounded poll window -- the detached spawn itself still
succeeded), ``MRS-LOOP-005`` (the story feed is missing or unparseable --
``HarnessPort.story_feed_error`` returned non-``None``), and ``MRS-LOOP-006``
(the detached spawn itself SUCCEEDED, but its ``outcome`` entry could not be
journaled -- review finding, Blind Hunter, verified live: this case
originally reused ``MRS-LOOP-003``, conflating "never launched, safe to
retry" with "a live process now exists, unaccounted for in the journal" --
a caller treating either alike as safe-to-retry could double-spawn a second
concurrent run). ``MRS-LOOP-001`` classifies ``Verdict.UNEVALUABLE``, the
same tier as every sibling pre-I/O shape gate: Marshal cannot determine what
to launch. ``MRS-LOOP-002``/``003``/``005`` classify ``Verdict.ERROR``, the
same tier as every other real-precondition-checked-and-failed code
(``MRS-INIT-003/004/005``, ``MRS-PREFLIGHT-001``-``009``,
``MRS-TEARDOWN-002/003``): a real operation was attempted (or a real
precondition was checked) and did not converge, never "could not evaluate".
``MRS-LOOP-004``/``006`` classify ``Verdict.WARN``, the same tier as
``MRS-POLICY-005``/``MRS-PREFLIGHT-011``/``MRS-GATE-004`` -- and, for
``006`` specifically, the SAME tier AD-21's amendment (F-17) already assigns
a lone unclosed journal ``intent`` generally ("an unclosed intent... stays
open and is reported... classifies WARN, not error... escalating it is an
operator decision, never automatic"): a launch that already succeeded is
never re-classified as a failure over a paper-trail gap this codebase's own
architecture already treats as WARN system-wide. A malformed raw feed key
surfaces via the EXISTING ``MRS-IDENT-001`` (``core/identity.py``, already
``Verdict.UNEVALUABLE``) -- no new code was needed for that scenario, per
this story's own spec. Story 3.4's ``cli/loop_run.py`` (the supervisor's own
process lifecycle, AD-9/AD-20/AD-25) adds a SEVENTH code to the SAME
caller: ``MRS-LOOP-007`` (``ProcessPort.spawn_detached`` raised
``ProcessError`` spawning the supervisor sidecar, after the harness itself
already launched successfully). It classifies ``Verdict.WARN``, the same
tier as ``MRS-LOOP-006`` and for the identical reason: a live,
already-launched process is never re-classified as a failure over a
paper-trail gap -- here "no supervisor is watching this run" rather than
"the outcome entry could not be journaled." Story 3.5's
``supervisor/__main__.py`` (idle-strand detection, AD-9/AD-20) adds the
registry's tenth real caller and a NEW area, ``MRS-SUPV-*``, its own three
codes: ``MRS-SUPV-001`` (the idle ladder's ``nudge`` rung resolved no
window to deliver its text to, or delivery otherwise failed --
``SessionObserverPort.send_text`` returned ``False``), ``MRS-SUPV-002``
(the ``stop-and-retry`` rung's ``HarnessPort.stop``/``.resume`` call
raised ``HarnessError`` -- the tick loop continues watching the
possibly-still-wedged original pid rather than crashing), and
``MRS-SUPV-003`` (the run-launch outcome entry's ``harness_run_id`` field
is unavailable, so the ladder cannot act at all for this run -- journaled
once at attach; the tick loop continues heartbeat-only). All three
classify ``Verdict.WARN``, the same tier as ``MRS-LOOP-004``/``006``/
``007``: each names a DEGRADED-but-still-supervised condition (a nudge that
could not be delivered, a stop-and-retry that could not complete, a ladder
that cannot act at all) over a run that is never itself invalidated by it.
The same story adds an EIGHTH code to ``cli/loop_run.py``: ``MRS-LOOP-008``
(composing the project-policy layer to resolve the supervisor's own
``idle_threshold_minutes`` produced one or more ``MRS-POLICY-*`` findings).
It exists specifically so those findings reach the operator WITHOUT
inheriting their ``Verdict.UNEVALUABLE`` classification (review finding):
they are raised by ``core/policy.py`` for a command -- ``marshal config``
-- whose entire job IS the policy, where "the policy could not be
evaluated" is the correct verdict. In ``loop`` the policy is a supplementary
input consulted AFTER the harness has already launched, so re-using their
own tier would exit ``1`` over a live, running, supervised process and
invite a retrying caller to double-dispatch the story. ``MRS-LOOP-008``
therefore classifies ``Verdict.WARN``, for the identical reason
``MRS-LOOP-006``/``007`` do: a launch that already succeeded is never
re-classified as a failure over a diagnostic about something else.

Story 3.6 (budget ceilings, AD-20/AD-32, FR-13) adds THREE more codes to
``supervisor/__main__.py``'s own ``MRS-SUPV-*`` area: ``MRS-SUPV-004`` (a
budget ceiling transitioned ``NONE`` -> ``APPROACHING`` -- the 80%-of-limit
warning, journaled once on the rising edge), ``MRS-SUPV-005`` (a budget
ceiling BREACHED and the terminal ``HarnessPort.stop`` call either raised
``HarnessError``, reported the run was not stopped, or had no
``harness_run_id`` to stop against -- the identical shape ``MRS-SUPV-002``
already registers for the idle ladder's own ``stop``/``resume`` failures,
given a distinct code because a budget breach and an idle-ladder action are
different DECISIONS reaching the same kind of stop-call failure), and
``MRS-SUPV-006`` (a token-ceiling usage sample is ``stale-evidence`` --
``state.json``'s own mtime is older than the reused idle-ladder threshold,
or unresolvable -- AD-32's own amendment, F-24: this is NEVER
``unevaluable``, which is AD-8-blocking and would red the run over the
ordinary case FR-12's ladder already handles gracefully with a nudge; both
token ceilings are simply skipped for that tick, and the wall-clock
ceilings remain the binding constraint). All three classify
``Verdict.WARN``, the same tier as the story's own ``MRS-SUPV-001/002/003``
and every DEGRADED-but-still-supervised condition this area already
registers -- a budget warning, a failed stop, or stale evidence never
itself invalidates the run's supervision. The same story adds a NINTH code
to ``cli/loop_run.py``: ``MRS-LOOP-009`` (FR-14's own non-blocking preflight
advisory -- a resolved story's spec size or prior-attempt history in this
loop home's own past runs suggests it is likely to exceed budget). It
classifies ``Verdict.WARN`` for the same reason ``MRS-LOOP-004``/``006``/
``007``/``008`` do: a heads-up about a story about to run is never a
launch precondition, and never re-classifies an otherwise-clean launch as a
failure.

Story 3.7 (escalation, deferral, and resume, AD-9/AD-34/AD-45,
FR-15/16/17) adds a TWELFTH code to ``supervisor/__main__.py``'s own
``MRS-SUPV-*`` area, ``MRS-SUPV-007`` (the mandatory escalation file-marker
write -- ``NotifyPort.notify_file`` -- raised ``FsError``; the desktop
notify is fully best-effort and registers no finding at all). It classifies
``Verdict.WARN``, the same tier as this area's own 001-006: a degraded-but-
still-supervised condition (the escalation was detected and journaled
regardless; only the durable marker's own write failed) never itself
invalidates the detach. The same story adds two more codes to
``cli/loop_run.py``'s own caller: ``MRS-LOOP-010`` (``marshal factory resume``
refused -- a live ``run_status_snapshot`` read classified
``EscalationStatus.UNRESOLVED`` before any spawn) and ``MRS-LOOP-011``
(``marshal factory resume`` refused -- no resumable Marshal run exists for
the slug, or the one found could not have its ``harness_run_id`` recovered
from its own journal). Both classify
``Verdict.ERROR``, the same tier as every other real-precondition-checked-
and-failed code on this caller (``MRS-LOOP-002/003/005``): a real refusal
gate ran and blocked the resume, never "could not evaluate" and never a
degraded-but-proceeding launch.

Review finding (pass 1): the SAME caller adds a THIRTEENTH code,
``MRS-LOOP-012`` -- the live ``run_status_snapshot`` read the resume
refusal gate depends on returned ``None`` (a ``state.json`` read/parse
failure at exactly the moment ``resume`` runs), so the gate could not
positively confirm the escalation is resolved and proceeded anyway
(mirrors AD-32's own "a stale/unreadable sample degrades to a registered
WARN, never a silent pass" precedent for the budget ceilings' identical
ambiguity). It classifies ``Verdict.WARN``: the launch is not refused on
mere ambiguity -- refusing every resume on a transient read hiccup would
make the common case (resuming an ordinary, never-escalated pause) newly
unreliable -- but the ambiguity is never silent.

Story 3.8 (stage-bound durability and fleet-launch wiring, AD-46/FR-61)
adds an EIGHTH code to ``supervisor/__main__.py``'s own ``MRS-SUPV-*``
area, ``MRS-SUPV-008`` (a durability push -- ``VcsPort.push``, at a stage
boundary or the interval-watcher fallback -- raised ``VcsCommandError``).
It classifies ``Verdict.WARN``, the same tier as this area's own 001-007:
AD-46 states plainly that durability is "best-effort against transient
network conditions, never a new refusal gate" -- a failed push never
invalidates the run's own supervision, and the tick loop continues
regardless.

Story 82.5 (budget and idle signals, AD-8/AD-9/AD-32; DW-FU-3-6-8,
DW-FU-3-5-6) adds two more codes to the same area, both ``Verdict.WARN``:
``MRS-SUPV-014`` (a per-STORY budget ceiling -- tokens or wall-clock -- was
breached: journaled once per (story, metric) with the story, the observed and
the limit values, and the run CONTINUES; a per-story breach used to stop the
whole run and abandon every remaining story of an overnight wave, and only a
per-RUN ceiling still does) and ``MRS-SUPV-015`` (neither the session pane nor
the harness log could be observed on a tick -- the observer is broken, not the
session idle -- so the idle ladder holds its rung; journaled once per
unobservable episode). WARN for the reason this area's own 001-010 are: each
reports a condition the run survives, and neither invalidates supervision.

Story 2.3 (frozen-surface scope check, narrowing only, AD-4/AD-26/AD-27)
adds THREE more codes to ``cli/gate.py``/``core/gate.py``'s own area, the
first real classifications into ``Verdict.SCOPE_VIOLATION`` (reserved
since Story 1.1, never used until now): ``MRS-GATE-007`` (a changed path
matches no glob in the computed effective surface,
``policy_surface ∩ spec_surface``), ``MRS-GATE-008`` (a changed path
matches a glob in the live frozen set -- names the offending path and the
freezing story, or "policy" for a policy-seeded freeze), and
``MRS-GATE-009`` (``--scope-check`` was requested but could not be
evaluated at all -- no active/resolvable project, no ``--story``, a
``VcsPort`` failure resolving the worktree's changed files, or the
story's own tracked spec declaring a ``surface:`` key in a form
``core.spec_surface.parse_declared_surface`` does not support -- a
multi-line YAML block, review finding, Edge Case Hunter: that form must
never be silently treated as "no declared surface", which would WIDEN the
effective surface, the exact AD-27 violation this whole feature exists to
prevent). An unresolvable ``--story`` value is a DIFFERENT, EXISTING code
-- ``MRS-IDENT-001`` (``core/identity.py``'s own malformed-story-key code),
never ``MRS-GATE-009`` (review finding, Blind Hunter: an earlier draft of
this docstring, and of ``cli/gate.py``'s own, both claimed
``MRS-GATE-009`` here, which the code has never actually emitted for this
case -- pinned by
``tests/unit/test_cli.py::test_gate_evaluate_scope_check_unresolved_story_reports_mrs_ident_001``).

Story 4.1 (story-spec promotion, AD-13/AD-24/AD-29/AD-33) adds the
registry's eleventh real caller, ``cli/deploy.py``/``core/promotion.py``
(``marshal deploy promote``), and a NEW area, ``MRS-DEPLOY-*``, its own
three codes: ``MRS-DEPLOY-001`` (a story is durable per
``core.promotion.merged_story_keys`` -- reachable from ``origin/main`` or
local ``main`` -- but no Tier-3 ``spec-<key>*.md`` file exists to promote
for it at all), ``MRS-DEPLOY-002`` (a durable story's Tier-3 spec exists but
fails ``core.promotion.is_valid_spec_text``'s minimal parse -- zero-byte or
missing frontmatter/``status:`` -- and is therefore NOT promoted, never
overwriting a good existing tracked copy, per AD-13), and
``MRS-DEPLOY-003`` (``VcsPort.commit_subjects`` could not read local
``main``'s own commit history at all -- the run cannot determine ANY
story's durability, so nothing is promoted -- OR the promotion write path
itself -- copying a spec's bytes into the tracked archive, or
``CommitPort.commit_paths``'s stage-and-commit -- failed, leaving that run
unable to positively confirm its own promotion completed). ``MRS-DEPLOY-001``/
``002`` classify ``Verdict.WARN``, the same tier as this codebase's every
other "reported, never blocks progression" paper-trail-gap code
(``MRS-POLICY-005``, ``MRS-PREFLIGHT-011``, ``MRS-GATE-004``, AD-21's own
F-17 unclosed-``intent`` precedent): a gap is named so it is never passed
over silently, but promotion continues for every OTHER candidate in the
same run -- the same reasoning this codebase already applies system-wide to
a paper-trail gap that does not itself invalidate the surrounding
operation. ``MRS-DEPLOY-003`` classifies ``Verdict.UNEVALUABLE`` (the
story's own edge-case matrix names this explicitly for the ``commit_subjects``
failure; the write-path failure is folded into the SAME code and tier per
AD-31's "one code, one classification" rule -- AD-31 forbids the same code
classifying two different rungs depending on context, so a git-history read
failure and a promotion-write failure are reported as the SAME "Marshal
could not confirm this run's promotion truthfully" condition rather than
inventing an asymmetric ERROR-tier sibling for an untested edge no
acceptance criterion names). The push route (``commit_subjects(repo_root,
"origin/main")``) is deliberately EXEMPT from ``MRS-DEPLOY-003``: a missing
``origin`` remote (or an unfetched ``origin/main``) is the ordinary,
non-error "no push route available" case (the story's own I/O matrix: "No
error, no ``VcsCommandError``") and falls back to the local-``main`` route
silently, per AD-29's own "durability must not require the network"
amendment (F-14).
``MRS-GATE-007``/``008`` classify ``Verdict.
SCOPE_VIOLATION``: a real change was evaluated and found outside the
allowlist it is judged against, or touching a file its own or another
story froze -- a distinct rung from ``GATE_FAILED`` (a configured check
that ran and failed) and from ``UNEVALUABLE`` (Marshal could not determine
an answer at all). ``MRS-GATE-009`` classifies ``Verdict.UNEVALUABLE``,
the same tier as ``MRS-GATE-002``/``003``/``005``: Marshal could not run
the scope check at all. The SAME story also generalizes ``MRS-GATE-005``'s
own meaning: since ``core/journal.fold`` now has a real caller here (Story
3.2's own fold gains its second real caller), ``--run <id>`` no longer
means "no run-journal fold exists yet" -- it now means "the requested
run-scoped fold could not be PRODUCED" (no loop home resolvable for the
active project, the run directory does not exist, or its journal could
not be read/folded), a strictly broader reading of the SAME code rather
than a new one, since both describe the identical caller-facing shape
("a run-scoped answer was requested and Marshal could not honor it") and
the identical ``Verdict.UNEVALUABLE`` classification.

Story 2.7 (a gate binds to the spec's Success signal, AD-4/AD-31/AD-49)
adds two more codes to ``cli/gate.py``/``core/gate.py``'s own area:
``MRS-GATE-010`` (``core.gate.check_spec_binding`` was given
``declared_commands is None`` -- no tracked spec exists for the story
``--story`` names, or its tracked spec's ``## Verification`` ->
``**Commands:**`` section could not be parsed at all) and ``MRS-GATE-011``
(one per command the spec's own Success signal declared that is no longer
present in the policy's ``verify_commands`` -- narrowed or removed since
the spec was tracked). Both classify ``Verdict.SCOPE_VIOLATION``, the SAME
rung ``MRS-GATE-007``/``008`` already use: per AD-49's own text, "an
untraceable or mismatched binding cannot itself be waived to green" --
the identical closed-lattice reasoning this codebase's other
``SCOPE_VIOLATION`` codes already carry, never a ``WARN`` folded into an
otherwise-green verdict. Since marshal Story 142.4 ``MRS-GATE-010`` also says
what is missing where a BMAD v7.3.0 build's proof table should be
(``core.gate.check_proof_table``).

Story 4.2 (teardown reachability and spec-recovery assistance, AD-27/AD-29)
adds two more codes. ``MRS-TEARDOWN-004`` (``cli/init.py::run_teardown``,
joining the ``MRS-TEARDOWN-*`` area Story 1.8 opened): an AD-29
unreachable-promotion refusal was met with ``--force`` but no ``--abandon``,
or an ``--abandon`` set that does not EXACTLY match the reachability check's
own reported set (a superset or a subset both refuse -- no vacuous or
partial abandonment). Classifies ``Verdict.ERROR``, the same tier as
``MRS-TEARDOWN-003``: a real refusal gate ran and the operator's own
override attempt did not satisfy it. ``MRS-DEPLOY-004``
(``cli/deploy.py::run_recover_spec``, joining the ``MRS-DEPLOY-*`` area
Story 4.1 opened): a story key has neither a surviving Tier-3 run-worktree
snapshot nor an ``epics.md`` section to regenerate from -- a genuinely
orphaned key, reported rather than fabricated. Classifies ``Verdict.WARN``,
the same tier as ``MRS-DEPLOY-001``/``002``: a paper-trail gap reported for
the operator's attention, not itself a failed operation (recovery
correctly found nothing to recover, and said so).

Code review (2026-08-06, P5, Edge Case Hunter) adds a fifth ``MRS-DEPLOY-*``
code, ``MRS-DEPLOY-005``: ``deploy recover-spec``'s epics.md-derived
fallback wrote a "recovered" spec whose Intent and/or Acceptance Criteria
section came back empty after parsing (a parsing miss, or a genuinely
sparse epics.md section) -- the file is still written (this command
"reports, never fabricates"), but the operator is warned rather than
trusting a hollow recovery silently. Classifies ``Verdict.WARN``, the same
tier as ``MRS-DEPLOY-001``/``002``/``004``: a paper-trail caveat, never
itself a failed operation.

Code review (2026-08-06, P1, both reviewers' independent top finding) adds a
third ``MRS-TEARDOWN-*`` code, ``MRS-TEARDOWN-005``: ``run_teardown``'s AD-29
reachability check itself could not run (its delegate,
``deploy.unreachable_promotions_for_slug``, returns ``None`` rather than
``()`` when the REQUIRED local-``main`` route -- ``VcsPort.commit_subjects``
-- raises, ``MRS-DEPLOY-003``). An UNDETERMINED reachability state must
never be reported the same as a CONFIRMED-empty one -- classifies
``Verdict.ERROR``, the SAME tier as ``MRS-TEARDOWN-003``/``004``, never a
looser ``UNEVALUABLE``: this refusal must be AT LEAST as strict as a real
non-empty unreachable set, and ``--force`` alone must never silently carry
past it (see ``run_teardown``'s own comment for the ``--abandon
UNDETERMINED`` sentinel override it requires instead).

Story 4.3 (merge-subject conformance and review-cap landing, FR-27/AD-24)
adds four more codes, joining the ``MRS-DEPLOY-*`` area with
``cli/deploy.py``'s ``marshal deploy land-story`` action. ``MRS-DEPLOY-006``
(``--justification`` missing or empty -- the cheap precondition checked
FIRST, before any gate re-run) and ``MRS-DEPLOY-007`` (the named story's
loop-home/station branch could not be resolved: no provisioned loop home,
the branch does not exist, or the ``--since`` merge-base read failed)
classify ``Verdict.UNEVALUABLE`` -- both mean Marshal cannot determine what
to land, the same tier as ``MRS-INIT-001``/``MRS-GATE-009``'s own precondition
codes. ``MRS-DEPLOY-008`` (``VcsPort.merge_branch`` raised -- a real
conflict or other git failure) classifies ``Verdict.ERROR``, the same tier
as ``MRS-INIT-003``/``MRS-TEARDOWN-002``: a real write was attempted against
a gate that had already passed, and did not converge. ``MRS-DEPLOY-009``
(the post-merge conformance audit's own ``VcsPort.commit_subjects`` read
failed) classifies ``Verdict.WARN``, the same tier as ``MRS-DEPLOY-001``/
``002``/``004``/``005``: the landing itself already succeeded by this point
(a merge failure is ``MRS-DEPLOY-008``, reported before any journal entry
is written), so an audit that cannot enumerate its own window is a
reporting gap, never grounds to undo or block a landing that has already
happened (the story's own "the conformance audit never blocks the landing"
Never bullet).

Code review (2026-08-06) adds three more ``MRS-DEPLOY-*`` codes for
``land-story``. ``MRS-DEPLOY-010`` (P2: the full gate's verdict was not
EXACTLY ``clean`` -- e.g. ``warn``, real non-blocking findings exist)
classifies ``Verdict.GATE_FAILED``, the same tier as ``MRS-GATE-001``: FR-27
requires a fully clean gate before a deliberate manual landing, so anything
short of ``clean`` (even the ordinarily-exit-0 ``warn`` rung) is refused
here, same as a real gate failure. ``MRS-DEPLOY-011`` (P4: the loop-home
station branch's tip could not be reconfirmed immediately before merging,
or had moved since the gate evaluated it) classifies ``Verdict.ERROR``, the
same tier as ``MRS-TEARDOWN-003``/``004``: a real safety refusal after an
already-attempted operation, not "could not determine" -- the gate DID run;
this is a stronger, race-condition-specific stop. ``MRS-DEPLOY-012`` (P7: a
redaction failure at journal-capture time swallowed the operator's
``--justification`` text) classifies ``Verdict.WARN``, the same tier as
``MRS-DEPLOY-001``/``002``/``004``/``005``/``009``: the landing itself
already succeeded, so a lost justification is a paper-trail visibility gap,
never grounds to undo it.

Story 4.4 (batch pull request with hygiene preflight, FR-29/NFR-2, AD-34)
adds two more ``MRS-DEPLOY-*`` codes for ``marshal deploy batch-pr``.
``MRS-DEPLOY-013`` (a fired ``landing_rules`` entry with ``required_check``
set is NOT satisfied -- its named check is missing or did not conclude
``"success"`` on the wave's own head commit) classifies
``Verdict.SCOPE_VIOLATION``, the same rung ``MRS-GATE-007``-``011`` already
use: a real, project-declared gate evaluated the change set and found it
non-conforming, blocking before any PR write is attempted -- never a mere
internal-operation failure. ``MRS-DEPLOY-014`` (``ForgePort``'s own ``gh``
invocation failed -- listing, creating, updating a PR, or applying labels)
classifies ``Verdict.ERROR``, the same tier as ``MRS-DEPLOY-008``
(``VcsPort.merge_branch`` failing): a real outbound write was attempted and
did not complete.

Code review (2026-08-06) adds three more ``MRS-DEPLOY-*`` codes for
``marshal deploy batch-pr``, most severe first. ``MRS-DEPLOY-015`` (P1: policy
composition reported an ERROR-severity finding naming the ``landing_rules``
key -- a malformed layer that ``core/policy.py`` silently excludes, falling
back to ``DEFAULT_POLICY``'s empty rule set) HARD REFUSES the entire
``batch-pr`` invocation before the hygiene preflight ever runs and before the
forge is ever touched: proceeding on a malformed ``landing_rules`` layer
would silently evaluate against ZERO rules instead of the project's declared
ones, letting a config typo -- not a deliberate decision -- bypass the
hygiene gate entirely. Story 61.1 (CAP-271) widens it to a malformed
``landing_base_branch`` layer, whose fallback is ``main``: proceeding would
open the PR against a base nobody declared. Classifies ``Verdict.ERROR``, the same tier as
``MRS-TEARDOWN-005``'s identical "this refusal must be at least as strict as
a real violation, never a softer UNEVALUABLE" reasoning. ``MRS-DEPLOY-016``
(P4: the head branch moved between the hygiene preflight's own read of its
tip and the PR write that was about to follow) classifies ``Verdict.ERROR``,
the same tier as ``MRS-DEPLOY-011``'s identical TOCTOU shape for
``land-story``'s own branch-tip pinning: content the hygiene preflight never
vetted must never reach ``create_pr``/``update_pr``. ``MRS-DEPLOY-017`` (P5:
the loop-home worktree's own checked-out commit does not match the head
branch's resolved tip immediately before ``changed_files`` is trusted)
classifies ``Verdict.ERROR``, the same tier: a stale or detached local
worktree must never silently under-report the hygiene preflight's own
change set. ``MRS-DEPLOY-018`` (P8, Edge Case Hunter: ``find_open_pr``
returned an existing PR whose own ``base`` does not equal the
policy-declared ``landing_base_branch``) classifies ``Verdict.ERROR``, the
same tier: ``update_pr`` must never be called against a PR targeting a
different base than policy declares -- that PR belongs to some other,
unrelated intent this command must not silently rewrite.

Story 4.5 (feed refresh with truth partitioned by domain, AD-33) adds two
more ``MRS-DEPLOY-*`` codes for ``marshal deploy refresh-feed`` plus a new
area, ``MRS-STATUS-*``. ``MRS-DEPLOY-019`` (a ``landing_resync_commands``
entry could not be run at all -- it failed to ``shlex.split``, used bare
shell syntax ``ProcessPort`` would never honor, or ``ProcessPort.run``
itself raised) classifies ``Verdict.UNEVALUABLE``, the same tier as
``MRS-GATE-002``/``003``: Marshal could not run the configured command at
all. ``MRS-DEPLOY-020`` (a ``landing_resync_commands`` entry ran and exited
non-zero) classifies ``Verdict.GATE_FAILED``, the same tier as
``MRS-GATE-001``/``MRS-DEPLOY-010``: a real, policy-configured command ran
and did not pass. ``MRS-STATUS-001`` (``core.status.reconcile_feed_domains``:
a journal-claimed ``commit_sha`` for a story that git's own
``core.promotion.merged_story_keys`` does not confirm -- the harness
believes a commit landed; git disagrees) classifies ``Verdict.WARN``, the
same tier as this codebase's every other "reported, never blocks
progression" paper-trail-gap code (``MRS-DEPLOY-001``/``002``/``004``/
``005``/``009``/``012``): AD-33 forbids resolving the discrepancy either
way, so it is named, never silently passed over, but never itself
invalidates the report.

Story 4.6 (deploy idempotence and reconciliation of open intents, AD-6/
AD-21/AD-28) adds a twenty-first ``MRS-DEPLOY-*`` code, ``MRS-DEPLOY-021``
(``cli/deploy.py``'s ``promote``/``land-story``/``batch-pr`` all gain
intent/outcome journal pairs around their own irreversible step -- a
committed spec, a merge, a PR create/update -- and, before re-attempting
that step, fold the journal for a matching OPEN intent left by a prior,
possibly-crashed invocation; ``core.journal.intent_reconciles`` judges
whether externally-gathered evidence closes it). ``MRS-DEPLOY-021`` names
an open intent that no evidence yet confirms -- classifies ``Verdict.WARN``,
never ``Verdict.ERROR``, per AD-21's own F-17 amendment: an unclosed
intent must never make every subsequent ``deploy`` invocation non-zero,
and never blocks the run reporting it; escalating it is an operator
decision, never automatic.

Code review (2026-08-06, P3, Blind Hunter) adds a twenty-second
``MRS-DEPLOY-*`` code, ``MRS-DEPLOY-022``: ``_fold_deploy_journal``'s own
GLOBAL fold across every run directory can itself fail (a shape ``fold``
does not tolerate escaping as ``TypeError``/``ValueError``/``KeyError``/
``OSError``) -- previously this degraded SILENTLY to an empty
``FoldResult``, indistinguishable from "confirmed: no open intents
anywhere" and hiding every genuinely open intent from reconciliation with
zero signal. ``MRS-DEPLOY-022`` names that the cross-run fold failed and
reconciliation could not be attempted this invocation. Classifies
``Verdict.WARN``, the same tier as ``MRS-DEPLOY-021``: the underlying
action still proceeds normally (this story's own architecture-wide "never
blocking" posture for a paper-trail gap), but the gap itself is reported,
never silently absorbed.

Story 4.8's ``cli/land.py::run_land`` adds the twelfth real caller's own NEW
area, ``MRS-LAND-*`` (FR-60/AD-40, "marshal land -- the last mile lands
itself"): seven codes. ``MRS-LAND-001`` (the loop-home station branch
``loop/<slug>`` could not be resolved or does not exist -- refused before
any forge call) and ``MRS-LAND-002`` (a malformed ``landing_rules`` or,
since Story 61.1, ``landing_base_branch`` policy
layer -- the SAME hard-refuse-before-any-forge-call precondition
``MRS-DEPLOY-015`` already established for ``batch-pr``, copied verbatim
for ``land``) both classify ``Verdict.ERROR`` -- a precondition failure,
never "ran and found nothing". ``MRS-LAND-003`` (this wave is already
durably merged into the base branch, but ``ForgePort`` reports the PR's own
head branch is still open on the forge -- ``ForgePort`` has no standalone
"delete this branch" primitive, deliberately, per this story's own Design
Notes, so this run has no forge-side action left to retire it through)
classifies ``Verdict.WARN`` -- reported, never blocking: the landing itself
already happened, only its own retirement bookkeeping is unconfirmed.
``MRS-LAND-004`` (a fired ``required_check`` landing rule resolved to a
real, non-``"success"`` conclusion -- e.g. ``"failure"``/``"cancelled"`` --
or could not be read at all) classifies ``Verdict.GATE_FAILED``, the same
tier as ``MRS-GATE-001``/``MRS-DEPLOY-010``/``020``: a real, negative CI
signal, never treated the same as "still running". ``MRS-LAND-005`` (a
fired ``required_check`` has not concluded yet -- ``ForgePort.
check_run_status`` returned ``None``) classifies ``Verdict.WARN``: this run
refuses to merge, but a still-pending check is not itself a failure --
AD-8's own "an unevaluable/pending signal is treated as NOT-YET-SAFE-TO-ACT,
never silently treated as passing" amendment, re-run ``marshal land`` once
the check concludes. ``MRS-LAND-006`` (this run's own hygiene/required-check
evaluation surfaced a WARN-tier finding whose code is NOT already present
in ``cli/init.py``'s shared, machine-scoped acknowledgement store, Story
1.7's ``_ack_state_path``/``_read_acknowledged``) classifies
``Verdict.ERROR`` -- escalated, and blocks the merge: an unacknowledged
advisory is never a silent force, mirroring ``land-story``'s own "no partial
force" precedent. ``MRS-LAND-007`` (``ForgePort.merge_pr`` itself failed --
network/auth/conflict) classifies ``Verdict.ERROR``, the same tier as
``MRS-DEPLOY-008``/``014``: a real, irreversible-step write was attempted
and did not converge; the intent stays open, no outcome is journaled.

Story 4.9 (an advisory lock serializes concurrent writes to the shared,
git-tracked ``planning-artifacts/specs/`` store, AD-42) adds a twenty-third
``MRS-DEPLOY-*`` code, ``MRS-DEPLOY-023``: ``run_promote``'s new
``FsPort.acquire_advisory_lock`` call (wrapping the ``copy_file`` loop plus
``commit_paths``) could not acquire the lock within its own ``timeout_s`` --
another process is plausibly promoting the SAME project concurrently, or the
lock file's parent is unwritable. Classifies ``Verdict.WARN``, the same tier
as ``MRS-DEPLOY-021``/``022``: a clean, re-entrant refusal
(``data.lock_contended: true``, ``data.promoted: []``), never a hard error
-- re-running ``promote`` later is always safe and expected to converge,
matching AD-6's own idempotence posture for every other ``deploy``
precondition.

Story 4.10 (fleet-wide branch retirement, FR-63/AD-47) adds the thirteenth
real caller's own NEW area, ``MRS-RETIRE-*`` (``cli/retire.py``'s ``marshal
retire``): three codes. ``MRS-RETIRE-001`` (a malformed ``--project`` slug,
checked before any I/O -- the same pre-I/O shape gate every sibling
command's own ``MRS-INIT-001``/``MRS-LOOP-001``/``MRS-TEARDOWN-001``
applies) classifies ``Verdict.UNEVALUABLE``: Marshal cannot determine what
to sweep. ``MRS-RETIRE-002`` (a ``VcsCommandError`` from
``VcsPort.is_branch_merged``/``worktree_path_for_branch`` while gathering
evidence for one candidate branch, or from enumerating the fleet's
worktrees at all) classifies ``Verdict.WARN`` -- per the story's own I/O
matrix, that branch is refused (``insufficient_evidence``) and the sweep
continues for every other branch/project; a read failure never itself
invalidates the report. ``MRS-RETIRE-003`` (a ``VcsPort.delete_branch``
call under ``--execute`` failed for one already-PROPOSED branch, or the
post-deletion journal write for a project's own deleted set failed)
classifies ``Verdict.WARN``, the same tier as ``MRS-RETIRE-002`` and this
codebase's every other "reported, never blocks progression" paper-trail-gap
code: the remaining proposed branches still get their own attempt, per the
story's own Always bullet ("a delete_branch failure for one branch does not
abort the sweep").

Story 5.1 (fleet-wide runtime status, FR-36/AD-5) adds one more code,
``MRS-STATUS-002`` (``cli/status.py``'s ``marshal status``): a discovered
home's most recent run journal, or bmad-loop's own ``state.json`` (via
``HarnessPort.run_status_snapshot``), could not be read far enough to
recover a supervisor pid and a live snapshot -- OR the fleet's own
``VcsPort.list_worktrees`` enumeration itself failed. Classifies
``Verdict.WARN``, the same "a per-row/per-sweep read failure degrades
cleanly, never aborts the whole report" tier as ``MRS-RETIRE-002``'s
identical rationale: the affected row (or the whole sweep, for an
enumeration failure) reports a reportable ``"unknown"``-shaped state
rather than crashing or silently reading as healthy -- see
``core/status.py::build_fleet_row``'s own docstring for the row-shape
degradation.

Story 5.2 (per-run detail, FR-37/NFR-12) adds two more codes to
``cli/status.py``'s own ``MRS-STATUS-*`` area: ``MRS-STATUS-003``
(``--run <run_id>`` was supplied without ``--project <slug>`` alongside it
-- a run id alone does not name which project's Tier-3 store to look
under, checked before any I/O) and ``MRS-STATUS-004`` (``--run``/
``--project`` were both supplied but no run directory exists for that
project/run-id pair). ``MRS-STATUS-003`` classifies ``Verdict.
UNEVALUABLE``, the same tier as every other pre-I/O precondition-shape
gate (``MRS-INIT-001``, ``MRS-LOOP-001``, ``MRS-DEPLOY-006``'s own
``--justification`` precedent): Marshal cannot determine what to report.
``MRS-STATUS-004`` classifies ``Verdict.WARN``, the same "clean, reportable
gap, never itself a failure" tier as ``MRS-DEPLOY-004``'s own orphaned-key
precedent: a typo'd or torn-down run id is reported, never fabricated, and
never blocks (``data.found: false``). ``MRS-STATUS-002`` (already
registered, Story 5.1) is REUSED, not replaced, with a broadened meaning:
it now ALSO names a per-run detail view whose live ``state.json`` could not
be read (no loop home currently attached for the project, or its own
``RunStatusSnapshot`` read failed) -- the identical shape and rationale
Story 4.1's own ``MRS-GATE-005`` broadening already established for the
SAME "a run-scoped answer was requested and Marshal could not honor it"
caller-facing meaning.

Story 5.4 (ledger-vs-git reconciliation, FR-39/FR-40) adds three more codes
to ``cli/status.py``'s own ``MRS-STATUS-*`` area. ``MRS-STATUS-005`` (the
tracked ``sprint-status-ledger.yaml`` twin for ``--project SLUG`` could not
be read -- missing entirely, invalid YAML, or no ``development_status``
map) classifies ``Verdict.WARN``, the same "clean, reportable gap, never
itself a failure" tier as ``MRS-STATUS-004``'s own orphaned-run precedent:
``data.discrepancies`` reports empty, never fabricated. ``MRS-STATUS-006``
(``--reconcile-ledger`` supplied without ``--project`` alongside it,
checked before any I/O) classifies ``Verdict.UNEVALUABLE``, the same
pre-I/O shape-gate tier as ``MRS-STATUS-003``'s own ``--run``/``--project``
precedent -- a fleet-wide reconciliation sweep is out of this story's own
scope. ``MRS-STATUS-007`` (git's own commit history for ``main`` could not
be read while gathering ``core.promotion.merged_story_keys``'s durability
evidence) classifies ``Verdict.UNEVALUABLE``, mirroring
``MRS-DEPLOY-003``'s identical rationale in the promotion area: Marshal
cannot honestly determine ANY story's durability this run, so this is a
"could not evaluate", never a "reported and moved on", finding.

Story 5.5 (durability as a reported fleet-status dimension, FR-62/AD-48)
adds two more codes to ``cli/status.py``'s own ``MRS-STATUS-*`` area, both
sourced from the fleet-summary path's ONE-per-sweep read of the EXISTING
``scripts/unpushed_work_check.py --json --branches-only`` detector (AD-48:
read from that detector, never re-derive its branch-vs-remote diff a
second way). ``MRS-STATUS-008`` (a home's own station branch,
``loop/<slug>``, carries local-only content the detector confirmed is not
on any remote) classifies ``Verdict.WARN``, the same "reported, never
blocks progression" tier as this area's own 001/005 -- a home with
unpushed work is never reported clean, but the sweep still reports every
other home normally. ``MRS-STATUS-009`` (the detector itself could not be
consulted this run at all -- the script is missing, its launch failed, it
returned its own documented ``UNKNOWN``/exit-2 case, or its ``--json``
output failed to parse) also classifies ``Verdict.WARN``, the same tier:
every row's ``unpushed_work`` reports ``null`` (unknown) rather than
crashing the sweep or, worse, silently reading as "confirmed clean" -- the
exact false-green the detector's own module docstring names as the
2026-07-31 incident's root cause.

Story 4.14 (the failed-story safety net is reported, FR-176) adds two more
codes to that same fleet-summary path, folding a SECOND durability signal
onto every home's row beside ``unpushed_work``: the
``.bmad-loop/runs/*/failed/*/changes.patch`` a session-timeout kill
preserves. ``MRS-STATUS-010`` (a found patch whose story is NOT CONFIRMED
landed -- either no conforming merge subject for its key on ``main``, or a
story-directory name that never parsed as a story key at all) classifies
``Verdict.WARN``, this area's own "reported, never blocks progression"
tier: the check is a best-effort read and must never change ``marshal
status``'s exit code. It states the UNCONFIRMED direction rather than
asserting "has not landed", because an ABSENCE of a match proves nothing
(the squash-merge blind spot ``core/status.py``'s own
``CONFIDENCE_UNCONFIRMED`` block documents in full). ``MRS-STATUS-011`` (a
patch's landed-status could not be determined at all) is ``Verdict.WARN``
for the same reason and has TWO distinct causes: ``main``'s commit history
could not be read -- ONCE for the whole sweep, since that read is attempted
at most once -- OR resolving one project's own merge-subject policy raised
an exit-code-changing finding, which is withheld and re-reported at this
tier, once per affected home. Both name the patches they degraded; every
degraded entry reports ``done: null``, never a fabricated ``false``.

Story 6.1 (profile-driven adapter selection, project-scoped, FR-48/FR-51/
AD-19) adds two more codes to ``cli/loop_run.py``'s own ``MRS-LOOP-*`` area:
``MRS-LOOP-013`` (a resolved in-scope story's own tracked spec declares a
``difficulty:`` frontmatter key in a form ``core.spec_difficulty.
parse_declared_difficulty`` does not support -- the multi-line YAML block
form, ``DifficultyParseError`` -- that story is treated as undeclared for
governance purposes, but the gap is reported rather than silently
absorbed) and ``MRS-LOOP-014`` (the loop home's own configured adapter name
could not be resolved to a real profile -- ``HarnessPort.adapter_binary``
raised ``HarnessError`` for an unknown/unrecognized adapter). Both classify
``Verdict.WARN``/``Verdict.UNEVALUABLE`` respectively (``MRS-LOOP-013``
alongside this area's own 004/006/007/008/009/012 "reported, never blocks
an already-in-flight launch" paper-trail-gap tier: the launch's own model
resolution degrades to "no override" for that one story, exactly as an
undeclared difficulty already does, and every other story in the batch is
unaffected; ``MRS-LOOP-014`` at the SAME tier ``MRS-GATE-009``'s own
"Marshal could not evaluate this at all" reasoning uses, per the spec's own
explicit "Verdict.UNEVALUABLE, never a crash" wording for this exact
scenario -- distinct from ``MRS-LOOP-002``/``003``/``005``'s ERROR tier
because an unresolvable adapter name is a configuration fact Marshal cannot
determine, not a real precondition that was checked and failed) -- see
``core/verdict.py``.

A review pass on Story 6.1 found the resolved model tiering was journaled
and reported but never actually reached the loop home's own
``.bmad-loop/policy.toml`` -- the file ``bmad-loop run`` (the process this
same launch spawns) actually reads -- so the launched process could apply a
DIFFERENT model tier than the one this run's own outcome entry claimed.
The fix persists the resolved policy via ``write_policy_toml`` once the
adapter itself resolves; ``MRS-LOOP-015`` (``Verdict.WARN``, alongside
013/007's identical "reported, never blocks an already-viable launch"
tier) covers the one failure mode that write can still hit -- an
unwritable loop home -- degrading to whatever policy was already on disk
rather than aborting the launch.

Story 5.9 ("a story finished by hand is not invisible to the ledger",
AD-5/AD-6/AD-29/AD-33) adds the fourteenth real caller's own new codes to
``cli/deploy.py``'s existing ``MRS-DEPLOY-*`` area for `marshal deploy
reconcile-completions`, read on the ticket tree since marshal Story 139.6:
``MRS-DEPLOY-024`` (the station's ticket tree cannot be read -- the project
names no station, or ``pyforge.core.ticket_tree`` refused the store) classifies
``Verdict.WARN``: the run degrades to report-only, marking nothing and
promoting nothing, a reportable gap and never itself a failure.
``MRS-DEPLOY-026`` (a key corroborated as durably merged via a route Marshal
did not drive -- not-loop-native -- has no plan joining it among the station's
tickets) classifies ``Verdict.WARN``, the "reported, never blocks progression"
tier of ``MRS-DEPLOY-001``/``004``/``009``/``012``: nothing is invented, the
gap is named per key and every other eligible ticket is still marked. A failed
mark is the landing mark's own ``MRS-DISP-071``. ``MRS-DEPLOY-025`` (the
ledger's durable write failed) and ``MRS-DEPLOY-027`` (the Tier-3 feed repair
after it failed) retired with the ledger write in marshal Story 139.6; their
numbers are not reused.

Story 83.20 (landing finalize never promotes a Tier-3 spec no story owns)
adds ``MRS-DEPLOY-028``: a Tier-3 spec candidate of a merged, not-yet-promoted
story is an orphan -- its full key (the file name after ``spec-``) is the
``v6_key`` of no ticket of the station's initiative (read on the ticket tree
since marshal Story 139.6), or a tracked spec already carries its title slug
under another story key -- and was not promoted. It classifies
``Verdict.WARN``, the same "reported, never blocks" tier as
``MRS-DEPLOY-001``/``002``: the refusal itself is the safety, and the operator
resolves the orphan by hand.

Story 53.2 ("the landing reconciles from git facts and runs intake",
MARSHL-CAP-261b) adds two more codes to ``dispatch_land.py``'s
existing ``MRS-DISP-*`` area, closing the gap 53.1 left open: even a
gated, told producer can still exit with drift on its OWN files, which
today lands green and leaves ``main`` red until a human hand-writes the
memlog entry, stamps the Spec, and runs ``deferred_work_intake`` -- the
four fallout PRs of 2026-09-20 (#1533, #1537, #1544, #1546) were nothing
but that ritual. Between verification and ``forge.merge_pr``, the landing
now runs the doctor spec-surface verdict (``pyforge.doctor.sources.chain.
gather_spec_surface``, read-only, never modified) over the branch's own
``git diff``-derived changed governed paths. ``MRS-DISP-047`` names a
Spec whose drift consists ENTIRELY of this branch's own changed paths: the
landing appended one memlog event (via ``scripts/memlog.py append``)
naming the story key, run id, and every path, scoped-stamped exactly that
Spec (``scripts/spec_surface_check.py --write-baseline --spec``, never a
bare ``--write-baseline``), committed the reconcile onto the dispatch
branch, and pushed again before merging. It classifies ``Verdict.WARN``,
the same tier as ``MRS-DISP-046``: the reconcile succeeded and the merge
proceeds, so this is visibility only (surfaced in ``marshal watch`` and
``fleet-picture``'s ATTENTION rows), never a refusal. The same code also
names a landing that could not even EVALUATE drift (the doctor source
tree unreachable from the worktree, or the verdict crashing -- both
should be unreachable from a real dispatch worktree, always a full
checkout, but blocking every landing on an environment gap this story is
not scoped to fix would be a worse outage than the ritual it closes), and
a post-merge ``dispatch_land_finalize`` run of
``scripts/deferred_work_intake.py --fix`` refusing a deferral (e.g. no
resolvable ``location:``) -- three triggering shapes, one non-blocking
tier (AD-31's "same code, several triggering shapes, same tier"
precedent, e.g. ``MRS-DEPLOY-003``/``MRS-DEPLOY-024``). ``MRS-DISP-048``
names a Spec whose drift includes AT LEAST ONE path this branch did NOT
change -- foreign drift a scoped stamp would silently launder alongside
the branch's own, since a stamp accepts that Spec's ENTIRE current
file-hash snapshot. It also covers the surrounding reconcile machinery
failing to safely APPLY a reconcile once drift is already known
(``VcsPort.changed_files`` failing to tell own from foreign, a memlog
append erroring on a locked/missing-frontmatter file, the scoped-stamp
subprocess exiting non-zero, or the post-reconcile push failing).
``MRS-DISP-048`` classifies ``Verdict.ERROR``, the same tier as
``MRS-DISP-044``: both fire immediately before ``forge.merge_pr`` and both
stop the land attempt cold, naming every foreign path (or the failure)
rather than absorbing it. Neither code changes what a self-reconciled
session does: a branch whose own memlog already names every changed path
produces no entry, no stamp, and neither finding.

Story 80.1 ("a dispatch landing waits for its PR's checks",
MARSHL-CAP-284) adds two more codes to ``dispatch_land.py``'s ``MRS-DISP-*`` area, closing
the gap the 2026-10-01 landings exposed (doctor 38.3 merged with
``Detectors / scripts-suite`` already failing; steward 80.1 merged with Platform CI
and Detectors still pending): ``main`` has no branch protection, and the landing
never evaluated ``landing_rules`` at all, so nothing made a landing wait for CI.
Immediately before ``forge.merge_pr`` (after the spec-surface reconcile has left the
head sha final) the landing now polls the head's check runs under the
``dispatch.landing_check_*`` policy bounds -- and, when a failed merge is healed by a
union commit, polls the pushed union head the same way before the retried merge (a
commit CI has not seen). ``MRS-DISP-056`` names each check run
that concluded anything but ``success``/``skipped``/``neutral`` -- red beats pending,
so one red run refuses at once without waiting for the rest. ``MRS-DISP-057`` names
the runs still pending when ``dispatch.landing_check_timeout_minutes`` elapsed (or
states that no run was ever reported, when the empty set outlasts the timeout without
the grace having let it count as green). Both classify ``Verdict.ERROR``, the same
tier as ``MRS-DISP-044``/``048``: they fire immediately before the merge, stop the
land attempt cold, and leave the PR open so re-running the landing merges once CI is
green. A forge read failure while polling reuses ``MRS-DISP-018`` (the landing's own
forge-lookup refusal) -- no third code, and it refuses, never passes (AD-8).

Later stories append further real codes here as they gain their own real
callers. The registry MECHANISM (format check, then membership check) is
separately proven via ``monkeypatch``-injected synthetic codes in
``tests/unit/test_findings.py``.

This module is pure data: no I/O, no subprocess, no network, no clock
(AD-4).
"""

from __future__ import annotations

import re

from pyforge.core.errors import PyforgeError

# No ^/$ anchors -- matched with .fullmatch(), not .match(), so a trailing
# newline can never sneak a malformed code past the check (a known Python
# `re` pitfall: `$` alone matches immediately before a trailing "\n"; see
# pyforge-warden's models.py docstring, which calls out this exact gotcha).
# [0-9], never \d: Python's \d matches any Unicode decimal digit, while the
# packaged JSON schema's ECMA-262 pattern treats \d as [0-9] -- spelling
# [0-9] in both keeps the two independent copies behaviorally identical.
CODE_PATTERN = re.compile(r"MRS-[A-Z][A-Z0-9]*-[0-9]{3}")

# Story 1.2's core/identity.py -- the registry's first real registrations.
# Story 1.3's core/policy.py/cli/config.py add the second real caller's six codes.
# Story 1.4's cli/init.py adds the third real caller's four codes.
# Story 1.5's cli/init.py tier3_backlink step adds a fifth code.
# Story 1.6's cli/init.py::run_homes adds the fourth real caller's three codes.
# Story 1.7's cli/init.py::run_preflight adds the fifth real caller's ten codes.
# Story 1.8's cli/init.py::run_teardown adds the sixth real caller's three codes.
# Story 1.9's cli/init.py::run_preflight adds an eleventh code, graduating
# the harness-version check into two tiers.
# Story 2.1's cli/gate.py/core/gate.py add the seventh real caller's five codes.
# Story 2.4's core/gate.py::classify_doc_only_declaration adds a sixth code.
# Story 3.2's core/journal.py::fold adds the eighth real caller's two codes.
# Story 3.3's cli/loop_run.py adds the ninth real caller's SIX codes (MRS-LOOP-006
# joined 001-005 in review, splitting "launched but its outcome could not be
# journaled" off MRS-LOOP-003's "never launched, safe to retry").
# Story 3.4's cli/loop_run.py adds a SEVENTH code to the same caller,
# MRS-LOOP-007 (the supervisor sidecar could not be spawned).
# Story 3.5's supervisor/__main__.py adds the tenth real caller's own NEW
# area, MRS-SUPV-* (three codes: nudge-send failure, stop/resume failure,
# harness-run-id-unavailable), and an EIGHTH cli/loop_run.py code, MRS-LOOP-008
# (the project-policy layer produced findings while resolving the
# supervisor's idle threshold, over an already-live launch).
# Story 3.6's supervisor/__main__.py adds three more MRS-SUPV-* codes
# (budget-warn, budget-stop failure, stale usage evidence), and cli/loop_run.py
# adds a NINTH code, MRS-LOOP-009 (the FR-14 preflight advisory).
# Story 3.7's supervisor/__main__.py adds a SEVENTH MRS-SUPV-* code,
# MRS-SUPV-007 (the mandatory escalation file-marker write failed), and
# cli/loop_run.py adds a TENTH, ELEVENTH and TWELFTH code: MRS-LOOP-010 (resume
# refused: unresolved escalation), MRS-LOOP-011 (resume refused: no
# resumable run) and MRS-LOOP-012 (resume proceeding without having been
# able to read the run's live status at all -- added in review).
# Story 3.8's supervisor/__main__.py adds an EIGHTH MRS-SUPV-* code,
# MRS-SUPV-008 (a durability push -- stage-boundary or interval-watcher --
# failed).
# Story 3.9 adds a NINTH, MRS-SUPV-009 (a per-story branch was retired while
# its work was NOT reachable from the station branch). A separate code, not a
# reuse of 008, and the distinction IS the story: 008 was firing on the
# SUCCESS path -- bmad-loop deletes a story's branch when the story merges,
# and this supervisor polls, so the branch is routinely gone by the time the
# boundary is acted on. Measured 2026-08-09: 6 of 22 pushes in one live run.
# 009 is reserved for the genuinely alarming shape (branch gone, work not
# landed), so that a durability finding means something again.
# Story 82.4 adds MRS-SUPV-011/012/013 (an unproven-ownership attach; the
# journal was tampered with and the run was stopped; the same tamper with no
# harness run id to stop against) and MRS-LOOP-018 (the `supervisor-spawn`
# observation could not be journaled) -- all WARN; see the tuple below.
# Story 2.3's cli/gate.py/core/gate.py add MRS-GATE-007/008/009 -- the
# table's first SCOPE_VIOLATION classifications (007/008) plus a new
# UNEVALUABLE code for a --scope-check that could not be evaluated at all
# (009). MRS-GATE-005 is REUSED, not replaced, with a broadened meaning
# (see the prose above).
# Story 4.1's cli/deploy.py/core/promotion.py add the eleventh real
# caller's own NEW area, MRS-DEPLOY-* (three codes: missing spec for a
# merged story, invalid/truncated spec, and a commit-history-read or
# promotion-write failure).
# Story 4.2's cli/init.py/cli/deploy.py add two more codes:
# MRS-TEARDOWN-004 (an unreachable-promotion refusal met with --force but
# no/mismatched --abandon) and MRS-DEPLOY-004 (recover-spec found a
# genuinely orphaned key -- no snapshot, no epics.md section).
# Code review (2026-08-06, P1) adds a third MRS-TEARDOWN-* code,
# MRS-TEARDOWN-005 (the AD-29 reachability check itself could not run --
# local main's commit history was unreadable -- an UNDETERMINED state,
# never treated the same as a confirmed-empty one).
# Story 87.7 (CAP-287 / AD-81) adds MRS-TEARDOWN-006 (one unpreserved
# runtime item the home still holds) and MRS-TEARDOWN-007 (--force with a
# mismatched --abandon set for those items).
# Code review (2026-08-06, P5) adds a fifth MRS-DEPLOY-* code,
# MRS-DEPLOY-005 (recover-spec's epics-derived fallback wrote a recovered
# spec whose Intent and/or Acceptance Criteria came back empty).
# Story 2.7's cli/gate.py/core/gate.py add MRS-GATE-010/011 (missing/
# unparseable Success signal binding; a declared command narrowed or
# removed from policy since tracking) -- both SCOPE_VIOLATION, the same
# rung as MRS-GATE-007/008.
# Story 4.3's cli/deploy.py adds four more MRS-DEPLOY-* codes for
# `marshal deploy land-story`: MRS-DEPLOY-006 (missing/empty
# --justification), MRS-DEPLOY-007 (the station branch could not be
# resolved), MRS-DEPLOY-008 (the merge itself failed), and MRS-DEPLOY-009
# (the post-merge conformance audit could not enumerate its own window).
# Code review (2026-08-06) adds three more MRS-DEPLOY-* codes:
# MRS-DEPLOY-010 (P2: the gate's verdict was not exactly clean),
# MRS-DEPLOY-011 (P4: the station branch's tip moved or could not be
# reconfirmed before merging), and MRS-DEPLOY-012 (P7: --justification
# redaction failed at journal-capture time).
# Story 4.4's cli/deploy.py adds two more MRS-DEPLOY-* codes for
# `marshal deploy batch-pr`: MRS-DEPLOY-013 (an unsatisfied blocking
# hygiene rule) and MRS-DEPLOY-014 (a ForgePort/gh command failure).
# Code review (2026-08-06) adds four more MRS-DEPLOY-* codes for
# `marshal deploy batch-pr`: MRS-DEPLOY-015 (P1: a malformed landing_rules --
# or, since Story 61.1, landing_base_branch --
# policy layer hard-refuses the whole invocation), MRS-DEPLOY-016 (P4: the
# head branch moved between hygiene evaluation and the PR write),
# MRS-DEPLOY-017 (P5: the loop-home worktree's checkout does not match the
# head branch's resolved tip before changed_files is trusted), and
# MRS-DEPLOY-018 (P8: an existing PR's own base branch does not match the
# policy-declared landing_base_branch).
# Story 4.5's cli/deploy.py/core/status.py add two more MRS-DEPLOY-* codes
# for `marshal deploy refresh-feed` (MRS-DEPLOY-019: a landing_resync_
# commands entry could not be run at all; MRS-DEPLOY-020: it ran and exited
# non-zero) plus a new area, MRS-STATUS-* (MRS-STATUS-001: a journal-claimed
# commit_sha for a story git's own merged_story_keys does not confirm).
# Story 4.6's cli/deploy.py adds a twenty-first MRS-DEPLOY-* code,
# MRS-DEPLOY-021 (an open intent from a prior promote/land-story/batch-pr
# invocation has no confirming evidence yet -- WARN, never ERROR, per
# AD-21's own F-17 amendment).
# Code review (2026-08-06, P3) adds a twenty-second MRS-DEPLOY-* code,
# MRS-DEPLOY-022 (the cross-run journal fold itself failed, so
# reconciliation could not be attempted this invocation -- WARN, never a
# silent empty FoldResult).
# Story 4.8's cli/land.py adds the twelfth real caller's own NEW area,
# MRS-LAND-* (seven codes): MRS-LAND-001 (the station branch could not be
# resolved/does not exist), MRS-LAND-002 (a malformed landing_rules or, since
# Story 61.1, landing_base_branch policy
# layer), MRS-LAND-003 (an already-landed wave's own branch retirement
# could not be confirmed), MRS-LAND-004 (a fired required_check resolved to
# a real failure or could not be read), MRS-LAND-005 (a fired
# required_check has not concluded yet), MRS-LAND-006 (an unacknowledged
# WARN-tier finding from this run's own evaluation, escalated), and
# MRS-LAND-007 (ForgePort.merge_pr itself failed).
# Story 4.11 ("marshal land refuses while a run is in flight") adds an
# EIGHTH MRS-LAND-* code, MRS-LAND-008: a policy-true landing_branch_
# retirement was downgraded to False for THIS invocation only (never
# policy) because core.status.is_run_live confirmed the slug's own
# bmad-loop supervisor/engine run is still using the station branch about
# to be deleted -- names the slug and branch, never fires when
# --retire-live-branch overrode the refusal or when policy already had
# landing_branch_retirement=False. Classifies WARN, the same "reported,
# never blocks progression" tier as MRS-LAND-003/MRS-DEPLOY-001: the merge
# itself still proceeds, only the branch's own retirement is skipped.
# Story 4.9 (an advisory lock serializes concurrent writes to the shared
# planning-artifacts/specs/ store, AD-42) adds a twenty-third MRS-DEPLOY-*
# code, MRS-DEPLOY-023: run_promote's new FsPort.acquire_advisory_lock call
# could not acquire the lock within timeout_s -- WARN, a clean re-entrant
# refusal (lock_contended: true, promoted: []), never a hard error.
# Story 4.10 (fleet-wide branch retirement, FR-63/AD-47) adds the thirteenth
# real caller's own NEW area, MRS-RETIRE-* (three codes): MRS-RETIRE-001
# (a malformed --project slug) at UNEVALUABLE; MRS-RETIRE-002 (a
# VcsCommandError gathering evidence for one branch, or enumerating the
# fleet) and MRS-RETIRE-003 (a delete_branch failure under --execute, or a
# post-deletion journal-write failure) both at WARN -- never blocking, the
# sweep continues.
# Story 5.1's cli/status.py adds MRS-STATUS-002 (a discovered home's
# journal/state.json couldn't be read far enough, or the fleet enumeration
# itself failed) at WARN.
# Story 5.2 (per-run detail, FR-37/NFR-12) adds MRS-STATUS-003 (--run given
# without --project) at UNEVALUABLE and MRS-STATUS-004 (a run id that does
# not resolve to a real run directory) at WARN; MRS-STATUS-002 is reused,
# broadened to also cover a per-run detail view's own unreadable
# state.json.
# Story 5.4 (ledger-vs-git reconciliation, FR-39/FR-40) adds three more
# MRS-STATUS-* codes: MRS-STATUS-005 (the tracked ledger could not be read)
# at WARN, MRS-STATUS-006 (--reconcile-ledger given without --project) at
# UNEVALUABLE, and MRS-STATUS-007 (main's own commit history could not be
# read while gathering merged_story_keys) at UNEVALUABLE.
# Story 5.5 (durability as a reported fleet-status dimension, FR-62/AD-48)
# adds two more MRS-STATUS-* codes, both WARN: MRS-STATUS-008 (a home's own
# station branch carries local-only content the unpushed_work_check.py
# detector confirmed is not on origin) and MRS-STATUS-009 (that detector
# could not be consulted this run at all -- every row's unpushed_work
# reports null, never fabricated as clean).
# Story 5.6 (marshal check, FR-65/AD-50) adds the fourteenth real caller's
# own NEW area, MRS-CHECK-* (four codes): MRS-CHECK-001 (the detector
# registry -- scripts/detectors.py -- could not be consulted this run at
# all: a subprocess launch failure or unparseable JSON output, mirroring
# MRS-STATUS-009's identical "detector unavailable" precedent) at WARN;
# MRS-CHECK-002 (one detector reported status == "FINDINGS") and
# MRS-CHECK-003 (one registry-self-reported gap -- an undeclared or
# untasked detector) both at ERROR; MRS-CHECK-004 (one detector reported
# status == "unknown", could not run) at UNEVALUABLE.
# Story 6.1 (profile-driven adapter selection, project-scoped, FR-48/FR-51/
# AD-19) adds two more MRS-LOOP-* codes: MRS-LOOP-013 (a resolved story's own
# declared difficulty was malformed -- DifficultyParseError -- treated as
# undeclared, reported) at WARN, and MRS-LOOP-014 (the configured adapter
# name could not be resolved -- HarnessError from adapter_binary) at
# UNEVALUABLE.
# Story 6.2 (skill-tree projection, FR-41, AD-12/AD-36) adds the fifteenth
# real caller's own NEW area, MRS-ADP-* (ten codes): MRS-ADP-001/002
# (malformed --slug / loop home not provisioned, mirroring MRS-LOOP-001/
# 002 exactly) at ERROR; MRS-ADP-003 (the canonical skill tree, Story 139.21's
# `.agents/skills`, does not exist in the loop home) at ERROR; MRS-ADP-004 (HarnessPort.
# adapter_skill_trees failed -- unimportable bmad_loop or an unreadable
# profile overlay) and MRS-ADP-005 (the resolved platform has no declared
# projection-mechanism table row) both at UNEVALUABLE, mirroring
# MRS-LOOP-014's "Marshal cannot determine" tier; MRS-ADP-006/008 (a
# specific tree's create/repoint or stale-removal I/O failed) both at
# ERROR, isolated per tree; MRS-ADP-007 (a structural conflict -- real
# content occupies a projection path, or an existing symlink points
# somewhere other than canonical -- refused, never destroyed) at WARN;
# MRS-ADP-009/010 (a malformed skill-projection.json manifest / the
# manifest write itself failed) both at WARN, mirroring MRS-LOOP-015's
# "degrades, never blocks an otherwise-viable operation" precedent.
#
# A review pass on Story 6.2 added MRS-ADP-011 (WARN, same "skip this one
# tree, never abort the run" tier as 005/007): an adapter-declared
# skill_tree -- including one from a project-local profile overlay -- that
# is absolute, or that resolves outside the loop home once joined against
# it, is refused rather than projected. Previously `home / Path(rel)` for
# such a value could write a symlink anywhere the process could reach.
#
# Story 6.3 (projection drift detection, FR-42, AD-31/AD-36) adds the
# sixteenth real caller's own ONE new code, MRS-CONFORM-001 (link-target
# identity drift detected for one or more projected trees -- added/removed/
# modified, folded into one code per the MRS-GATE-001 "one code, several
# triggering shapes, same tier" precedent) at ERROR.
#
# A review pass on this same story added MRS-ADP-012 (ERROR: reading a
# tree's own live symlink state failed -- an unsearchable
# ancestor directory, a real, documented `LocalFs` failure mode). Isolated
# per tree (mirrors MRS-ADP-006/008's own "one tree's failure never aborts
# another's" precedent) rather than letting the raw `FsError` propagate
# out of `gather_conformance_findings` -- since that function now runs
# UNCONDITIONALLY as part of `marshal preflight`, an unguarded I/O failure
# here would have crashed the whole preflight command.
# `gather_conformance_findings` (`cli/adapters.py`, shared by the new
# `marshal adapters conform` verb and `marshal preflight`'s own additional
# step) reuses MRS-ADP-001/002/003/004/005/009/011 verbatim for the
# preconditions it shares with `adapters sync` -- the same code, the same
# tier, a second call site, per AD-31's own MRS-DEPLOY-003 precedent ("the
# SAME code two different ways depending on which of its two emit sites
# fired... both fold into this one rung").
#
# Story 6.4 (adapter probe with a machine-scoped record, FR-43, AD-31/AD-34/
# AD-37) adds `cli/adapters.py`'s own `run_adapters_probe` (`marshal
# adapters probe`), reusing MRS-ADP-001/002 verbatim for the preconditions
# it shares with `sync`/`conform` (the SAME MRS-DEPLOY-003 precedent, now a
# THIRD call site), plus four wholly new codes. MRS-ADP-013 (`--adapter` is
# missing/blank, checked before any harness/filesystem touch) classifies
# UNEVALUABLE, the same pre-I/O shape-gate tier as MRS-STATUS-003's own
# "a required companion argument is missing" precedent. MRS-ADP-014
# (`HarnessPort.adapter_probe` raised `HarnessError` -- an unknown adapter
# name or an unimportable `bmad_loop`) classifies UNEVALUABLE, the same
# tier as MRS-LOOP-014's own "an adapter name could not be resolved to a
# real profile" reasoning -- a configuration fact Marshal cannot determine,
# never a real precondition that was checked and failed. MRS-ADP-015
# (writing the machine-scoped probe record failed -- `RecordPort.
# write_redacted_atomic` raised `FsError`) classifies ERROR, the same tier
# as MRS-ADP-006/008's own "a real write was attempted and failed" rung --
# the OBSERVATION itself still succeeded and is still reported in
# `data.probe`; only the durable write is what failed. MRS-ADP-016 (a
# pre-existing `adapter-probes.json` was malformed JSON or not a JSON
# object) classifies WARN, the same "malformed bookkeeping degrades to
# empty, never blocks" tier MRS-ADP-009 already established for the
# skill-projection manifest -- this probe's own fresh entry still writes.
# Deliberately, `binary_present is False` (the AC's own "unavailable")
# registers NO finding at all: `data.probe.status == "unavailable"` with an
# empty findings list folds to `Verdict.CLEAN`, exit 0 -- the AC's own
# "reports it as unavailable and exits 0", read literally. The DIFFERENT
# reading ("unevaluable anywhere a run depends on it", AD-31) is already
# satisfied by the SHIPPED `MRS-PREFLIGHT-004` (a run-dependent call site
# reporting the identical real-world fact at `Verdict.ERROR`) -- see the
# story's own spec Design Notes for why this needed no new code.
#
# Story 6.5 (conformance smoke in an ephemeral home, FR-44/AD-37) adds
# `cli/adapters.py`'s own `run_adapters_smoke` (`marshal adapters smoke`) --
# a NEW area, `MRS-SMOKE-*`, never reusing `MRS-ADP-001`/`002` (this verb
# provisions its OWN throwaway home rather than operating on an existing
# project's, so the slug-shape/home-provisioned preconditions those two
# codes name simply do not apply the same way here). MRS-SMOKE-005 (a
# missing/blank `--adapter`, checked before any I/O) classifies
# UNEVALUABLE, the same pre-I/O shape-gate tier MRS-ADP-013 already
# established. MRS-SMOKE-001 (`HarnessPort.run_smoke` raised `HarnessError`
# -- an unknown adapter name or an unimportable `bmad_loop`) classifies
# UNEVALUABLE, mirroring MRS-ADP-014's identical reasoning. MRS-SMOKE-002
# (ephemeral-home provisioning failed -- a git/filesystem operation) and
# MRS-SMOKE-003 (the smoke's own status is `"fail"`, naming the failing
# stage) both classify ERROR, the same "a real operation was attempted and
# failed, or real drift/failure was detected" tier MRS-ADP-002/
# MRS-CONFORM-001 already established. MRS-SMOKE-006 (writing the
# machine-scoped smoke record failed) classifies ERROR, mirroring
# MRS-ADP-015 verbatim -- the OBSERVATION itself still succeeded and is
# still reported in `data.smoke`; only the durable write is what failed.
# MRS-SMOKE-004 (teardown of the ephemeral home failed -- residue left
# behind) and MRS-SMOKE-007 (a pre-existing `adapter-smoke.json` was
# malformed) both classify WARN, the same "degrades, never blocks, the
# primary observation already succeeded" tier MRS-ADP-009/016 already
# established -- a teardown failure NEVER overrides the smoke's own
# already-computed pass/fail/unavailable verdict (AD-31: the context lives
# in the code, and cleanup is a different fact from the smoke's own
# result). Deliberately, `binary_present is False` (the AC's own
# "unavailable") registers NO finding at all -- the SAME "read-only
# reporting surface, never a run precondition" tier MRS-ADP-013/014's own
# sibling verb (`adapters probe`) already established for the identical
# real-world fact.
# Story 6.8 (upstream contribution register, FR-58/AD-2) adds
# `cli/upstream.py`'s own `run_upstream` (`marshal upstream`) -- a NEW
# area, `MRS-UPSTREAM-*`, two codes. `MRS-UPSTREAM-001` (the tracked
# register is absent, malformed JSON, or one of its own entries fails the
# shape check) classifies WARN, mirroring `MRS-ADP-016`/`MRS-SMOKE-007`'s
# own "degrades to empty, never blocks" tier -- every OTHER well-formed
# entry still reports. `MRS-UPSTREAM-002` (an entry's own `upstream_status`
# is `landed` -- its compensating workaround is flagged for review/
# removal) classifies WARN too: purely informational, a landed gap is good
# news, never a failure of anything Marshal did, but it IS actionable so a
# silent `CLEAN` would under-report it.
# Story 6.7 (entry-file family drift check, detect-only, FR-46/C-3/AD-11)
# adds `cli/adapters.py`'s own `run_adapters_entry_files` (`marshal
# adapters entry-files`) -- a NEW area, `MRS-ENTRY-*`, one code.
# `MRS-ENTRY-001` (a declared family member -- the hub `AGENTS.md` or one
# of its per-tool satellite pointers -- is absent, or present but no
# longer references the hub) classifies WARN: a detect-only advisory that
# never blocks, the same tier as `MRS-ADP-007`/`MRS-DEPLOY-001`'s own
# "reported, never blocks" precedent. This command never writes (C-3/AD-11:
# ownership between stations for a shared repo-level file is unsettled),
# so no code here ever classifies ERROR/GATE_FAILED for a failed write --
# there is no write to fail.
# Story 84.1 (operator-run model-list refresh, CAP-285 / FR-232) adds
# `cli/adapters.py`'s own `run_adapters_models` (`marshal adapters models`)
# -- `MRS-MDL-001` (a declared model id is absent from its harness live
# list and not declared as a profile alias) classifies WARN, never ERROR:
# drift is advisory and must not change the rendered-report exit code.
# `MRS-MDL-002` (one or more harness live lists unavailable) and
# `MRS-MDL-003` (unchecked catalog providers) classify WARN for the same
# rendered-report exit tier. `MRS-MDL-004` (`--write` asked for a snapshot
# and the slug names neither a station nor `guild`, so there is no initiative
# folder to write it in; marshal bug 139.31) classifies ERROR, as
# `MRS-MATRIX-002` does.
# Story 6.6 (the conformance matrix, FR-45/SM-6/AD-31/AD-37) adds
# `cli/adapters.py`'s own `run_adapters_matrix` (`marshal adapters matrix`)
# -- a NEW area, `MRS-MATRIX-*`, reusing `MRS-ADP-001` verbatim for its one
# shared precondition (a malformed project slug). `MRS-MATRIX-001` (a
# pre-existing `adapter-probes.json`/`adapter-smoke.json` was malformed
# JSON -- the SAME underlying fact `MRS-ADP-016`/`MRS-SMOKE-007` already
# name from their own sibling commands, re-reported under this command's
# own area) classifies WARN, mirroring `MRS-ADP-016`/`MRS-SMOKE-007`'s own
# "degrades to empty, never blocks" tier. `MRS-MATRIX-002` (writing the
# tracked matrix file failed, or the slug names no initiative and so has no
# folder to write it in) classifies ERROR, mirroring
# `MRS-ADP-015`/`MRS-SMOKE-006`'s own "a real write was attempted and
# failed" tier -- the envelope still reports the computed `data.rows`.
# Story 6.9 (tool-surface rendering and preflight probe, AD-43/the Q-11
# resolution) adds `cli/init.py::run_preflight`'s own new MCP-server
# resolvability check (`run_init` gains a companion `.mcp.json` render step,
# but that step reuses the EXISTING `MRS-INIT-004` op-failed code -- a
# fs.write_text_atomic failure is the same "git/filesystem operation
# failed" fact that code already covers, not a new one). One new code,
# `MRS-PREFLIGHT-012`, bundles three sub-cases the same way
# `MRS-PREFLIGHT-008` already bundles its own three ("the declared tool
# surface is not fully resolvable"): the home's `.mcp.json` is missing
# despite the composed policy declaring `mcp_servers`; the file exists but
# is not valid JSON or carries no top-level `mcpServers` object; or a
# declared server's `command` is not resolvable (not on `PATH` via
# `HarnessPort.binary_present`, and not an existing absolute path via
# `FsPort.exists`) -- the SAME resolvability seam `MRS-PREFLIGHT-006`'s own
# `verify_commands` check already uses; or (Story 103.1, fourth sub-case) the
# command resolves but the server fails the stdio startup handshake
# (exited, timed-out, bad-reply, error-reply, spawn-failed). It classifies
# `Verdict.ERROR`, the
# same tier as `MRS-PREFLIGHT-006`/`008`/`009`: a real, attempted
# resolvability check found (or could not confirm) a real problem. This
# probe reads ONLY the home's own rendered `.mcp.json` plus `PATH`/disk
# state -- never `~/.claude.json` or any other user-scoped registry (AD-43's
# own hard constraint).
#
# Story 4.12 (a landing leaves the loop home current with `main`, FR-173)
# adds a NINTH `MRS-LAND-*` code, `MRS-LAND-009`: after a landing (or a
# clean no-op `land` invocation that finds nothing new to land -- between-
# runs drift is this story's own primary scenario), `VcsPort.fetch` plus
# `VcsPort.fast_forward` attempt to advance the loop-home's own checked-out
# station branch to `origin/<base>`. `MRS-LAND-009` names ANY failure of
# that attempt -- a diverged branch (e.g. a live run that kept committing
# past the landed wave, making the fast-forward impossible), a fetch
# failure (no network/remote), a dirty working tree, or a held lock --
# never fired when `landing_resync` is `False` or `landing_merge_strategy`
# is `"squash"`/`"rebase"` (a fast-forward is impossible BY CONSTRUCTION
# under either of those two strategies, every single landing, so the resync
# step is skipped entirely rather than firing a WARN that can never clear).
# Story 82.2 (DW-FU-4-12) adds one DELIBERATE-skip meaning to the same code:
# while `core.status.is_run_live` says the home's run is live (an engine
# alive behind a dead supervisor counts), or could not be proven finished
# (an unreadable journal, a retired run), `_resync_home_branch` attempts no
# fetch and no fast-forward and fires this WARN instead -- no attempt was
# made, so nothing failed; the message says which.
# Deliberately a NEW code, not a reuse of `MRS-LAND-008`: that code is
# reserved by Story 4.11 (`is_run_live`/`--retire-live-branch`), a sibling
# effort against the same `MRS-LAND-*` area.
#
# Story 4.13 (the loop's deferred work reaches the tracked ledger, FR-175)
# adds a TENTH `MRS-LAND-*` code, `MRS-LAND-010`: once a wave is confirmed
# landed (the already-landed shortcut, or immediately after `forge.merge_pr`
# succeeds), `cli/land.py::_promote_deferred_work` promotes each landing
# story's Tier-3 `review-budget-followup` deferral (bmad-loop's own
# follow-up-review damping safety valve, written to the gitignored
# `implementation-artifacts/deferred-work.md`) into the tracked
# `planning-artifacts/deferred-work-ledger.md`, mirroring `cli/deploy.py`'s
# own spec-promotion lock/write/commit shape (AD-42). `MRS-LAND-010` names
# EITHER failure this best-effort step can have -- the ledger's own
# advisory lock could not be acquired, or `CommitPort.commit_paths` raised
# after the ledger was rewritten locally -- never fired for the ordinary
# "nothing to promote" case (silent, no finding, per the story's own Never
# bullet). Classifies WARN, the same tier as `MRS-LAND-003`/`008`/`009`:
# reported, never blocking -- the wave's own landing already succeeded (or
# there was nothing new to land this run) by the time this best-effort step
# runs.
#
# Story 15.2 added an ELEVENTH `MRS-LAND-*` code, `MRS-LAND-011` (the landing's
# sprint-ledger promotion and, from Story 68.1, the supervisor's blocked-twin
# publish). Marshal Story 139.6 retires both writers (a landing marks the
# ticket's plan, `MRS-DISP-071`; a `blocked` write is the operator's act), so
# the code can no longer fire and is unregistered; its number is not reused.
#
# Story 4.14 (the failed-story safety net is reported, FR-176) adds two more
# codes to `cli/status.py`'s own `MRS-STATUS-*` area, both sourced from a
# bare `Path.glob` over every currently-attached home's own
# `.bmad-loop/runs/*/failed/*/changes.patch` files -- bmad-loop's own
# on-disk shape (external to this repo) for a session-timeout-killed
# story's preserved diff, previously read by nothing in this repo.
#
# `MRS-STATUS-010` names ONE such patch whose story is NOT CONFIRMED
# durably merged into `main` (per `core.promotion.merged_story_keys`,
# AD-33 -- never the harness's own journal/`state.json`) -- reported per
# matching patch, never silently absorbed; a patch whose own story-dir
# name does not even parse as a story key reports the same code (it
# cannot be confirmed landed either). It states an UNCONFIRMED direction,
# never "has not landed" as established fact: the absence of a match is
# exactly the direction `core/status.py`'s own `CONFIDENCE_UNCONFIRMED`
# block documents as proving nothing (squash-merge prose and
# `land/<station>-<epic>-<seq>` merge subjects are both unparseable), and
# 2 of the 3 WARNs the first implementation emitted against the real
# 12-patch fleet were false positives for exactly that reason. Every
# reported entry carries the matching `confidence` value.
#
# `MRS-STATUS-011` names that a patch's landed-status could not be
# determined AT ALL, and has TWO distinct causes:
#   1. `main`'s own commit history could not be read -- that read is
#      attempted at most ONCE, lazily, for the whole sweep, so this arm
#      fires at most once per invocation and degrades EVERY patch found
#      this run to `done: null`.
#   2. One project slug's own merge-subject policy could not be resolved
#      (a malformed project-policy TOML, i.e. an ERROR-severity
#      `MRS-POLICY-004`) -- this arm is PER-SLUG, so it can fire once per
#      affected home, and degrades only THAT project's patches. It exists
#      because a raw `MRS-POLICY-004` (`Verdict.ERROR`) in the DEFAULT
#      `marshal status` sweep would change that command's exit code over a
#      best-effort durability read, which Story 4.14's own Boundaries
#      forbid.
# Either way the affected patches report `done: null` (landed-status
# unavailable), never fabricated as landed or unlanded. Also
# `Verdict.WARN`, mirroring `MRS-STATUS-009`'s identical "the read failed,
# degrade every affected value to unknown, never a hard failure"
# reasoning.
#
# Story 82.8 adds `MRS-STATUS-014` beside them (DW-FU-4-14-10): the history
# `main` (with `origin/main`) yielded is non-empty but NOT ONE subject
# conforms to any merge-subject pattern `core.promotion.merged_story_keys`
# reads -- a shallow `--depth` clone, a grafted or truncated history, or one
# predating the merge-subject convention. It carries the examined and matched
# counts `marshal deploy promote` reports as `subjects_examined` /
# `subjects_matched`, and takes the place of one `MRS-STATUS-010` per patch:
# the history cannot show what landed, so no patch is told "unlanded". PER
# HOME like `MRS-STATUS-011`'s second cause (the count is per slug), and
# `Verdict.WARN` for the same "degrade to unknown, never a hard failure"
# reason.
#
# Story 5.9 (a story finished by hand is not invisible, AD-5/AD-6/AD-29/
# AD-33) added four MRS-DEPLOY-* codes for `marshal deploy
# reconcile-completions`; marshal Story 139.6 reads it on the ticket tree:
# MRS-DEPLOY-024 (the station's ticket tree cannot be read) at WARN and
# MRS-DEPLOY-026 (a corroborated not-loop-native key no plan joins) at WARN
# stay; MRS-DEPLOY-025 and MRS-DEPLOY-027 (the ledger write and the feed
# repair after it) retired with the ledger write, their numbers not reused.
#
# Story 3.12 (retry escalation, AD-26, the `spec-adaptive-model-tiering`
# Spec's own CAP-2) adds a THIRTEENTH `MRS-LOOP-*` code, `MRS-LOOP-016`: the
# atomic write of the resumed run's floor-raised `[adapter].model` (Story
# 3.12's own `write_policy_document`) failed -- mirroring `MRS-LOOP-015`'s
# identical "a best-effort policy-toml persistence step failed" precedent at
# the SAME `Verdict.WARN` tier: the resume is already viable by the time
# this step runs (the live escalation-refusal gate already passed), so a
# lost floor-raise degrades the run to "resumed on the un-escalated model,"
# never a reason to abort an otherwise-viable resume.
#
# Story 3.13 (the parallel-fan-out clamp is surfaced, not silent, FR-184)
# adds `MRS-POLICY-007`: `core/policy.py::compose` names a resolved
# `max_parallel` value above 1 and its cause -- `bmad_loop` through 0.12
# still has an unbuilt Phase 5 parallel-fan-out scheduler and clamps every run to 1
# with no diagnostic of its own (confirmed direct read of the vendored
# package: `policy.py:448-451` states it is "not built yet";
# `policy.py:815-817,841-842` clamp any requested value unconditionally).
# Classifies `Verdict.WARN`, the same tier as `MRS-POLICY-005`: the request
# composes and is reported, never rejected -- a project's own
# `max_parallel > 1` setting is a legitimate, forward-looking declaration
# for whenever the upstream scheduler ships, not a malformed value.
#
# Story 28.15 (scope-violation enforcement mode, policy-declared, default
# warn, SPEC-marshal-token-economy CAP-17) adds `MRS-GATE-012`/`013`: the
# `warn`-mode advisory siblings `core/gate.py::check_scope_with_mode` emits
# in place of the raw `MRS-GATE-007`/`008` when a station's declared
# `scope_violation_mode` is `warn` -- same offending path, `Verdict.WARN`
# instead of `Verdict.SCOPE_VIOLATION`, so the finding is visible (journaled,
# rendered by `marshal status`/`fleet-picture`) without refusing landing.
# `mode == "off"` emits neither the raw nor the advisory code -- the check
# is not evaluated at all.
#
# Story 28.8 (derived context recomputes only on source change,
# SPEC-marshal-token-economy CAP-5) opens a NEW area, `MRS-CTX`, for the
# `[context]` pipeline's own command surface (`marshal context`):
# `MRS-CTX-001` (the request could not be resolved at all -- a
# malformed slug/epic, or a station with no initiative folder;
# UNEVALUABLE, the same tier as `MRS-POLICY-001`) and `MRS-CTX-002` (the
# enabled `derived-context` layer has nothing left to keep, since v7's
# build reads the ticket's own files and compiles no distill (Story
# 139.13); WARN, the same graceful-degradation tier and the same reasoning
# as Story 28.2's `MRS-DISP-033` and Story 28.3's `MRS-PREFLIGHT-015`:
# the iteration is entirely viable without the layer, so it is reported,
# never blocking). A layer declared OFF raises neither -- there is nothing
# to report about a layer nobody enabled.
REGISTERED_CODES: frozenset[str] = frozenset(
    {
        "MRS-IDENT-001",
        "MRS-IDENT-002",
        "MRS-POLICY-001",
        "MRS-POLICY-002",
        "MRS-POLICY-003",
        "MRS-POLICY-004",
        "MRS-POLICY-005",
        "MRS-POLICY-006",
        "MRS-POLICY-007",
        # Story 22.8 (FR-193 CAP-8, "one preference, two engines"):
        # MRS-POLICY-008 -- no `harness_preference` entry has a bmad-loop
        # adapter counterpart, so the rendered `[adapter].name` keeps the
        # template default (WARN, the MRS-POLICY-005 advisory tier: the
        # composition stands, the operator is told their preference did not
        # reach the bmad-loop engine).
        "MRS-POLICY-008",
        # Story 87.6 (CAP-287, AD-47): a layer's `protected_ref_prefixes` is
        # refused at policy load -- MRS-POLICY-009 malformed, MRS-POLICY-010
        # it tries to remove a code-floor entry (named). Either makes
        # `marshal retire` refuse the project (UNEVALUABLE, MRS-POLICY-002's
        # tier).
        "MRS-POLICY-009",
        "MRS-POLICY-010",
        "MRS-INIT-001",
        "MRS-INIT-002",
        "MRS-INIT-003",
        "MRS-INIT-004",
        "MRS-INIT-005",
        "MRS-HOMES-001",
        "MRS-HOMES-002",
        "MRS-HOMES-003",
        "MRS-PREFLIGHT-001",
        "MRS-PREFLIGHT-002",
        "MRS-PREFLIGHT-003",
        "MRS-PREFLIGHT-004",
        "MRS-PREFLIGHT-005",
        "MRS-PREFLIGHT-006",
        "MRS-PREFLIGHT-007",
        "MRS-PREFLIGHT-008",
        "MRS-PREFLIGHT-009",
        "MRS-PREFLIGHT-010",
        "MRS-PREFLIGHT-011",
        "MRS-TEARDOWN-001",
        "MRS-TEARDOWN-002",
        "MRS-TEARDOWN-003",
        "MRS-GATE-001",
        "MRS-GATE-002",
        "MRS-GATE-003",
        "MRS-GATE-004",
        "MRS-GATE-005",
        "MRS-GATE-006",
        "MRS-JOURNAL-001",
        "MRS-JOURNAL-002",
        "MRS-LOOP-001",
        "MRS-LOOP-002",
        "MRS-LOOP-003",
        "MRS-LOOP-004",
        "MRS-LOOP-005",
        "MRS-LOOP-006",
        "MRS-LOOP-007",
        "MRS-LOOP-008",
        "MRS-LOOP-009",
        "MRS-SUPV-001",
        "MRS-SUPV-002",
        "MRS-SUPV-003",
        "MRS-SUPV-004",
        "MRS-SUPV-005",
        "MRS-SUPV-006",
        "MRS-SUPV-007",
        "MRS-LOOP-010",
        "MRS-LOOP-011",
        "MRS-LOOP-012",
        "MRS-SUPV-008",
        "MRS-SUPV-009",
        "MRS-SUPV-010",
        "MRS-SUPV-014",
        "MRS-SUPV-015",
        "MRS-GATE-007",
        "MRS-GATE-008",
        "MRS-GATE-009",
        "MRS-DEPLOY-001",
        "MRS-DEPLOY-002",
        "MRS-DEPLOY-003",
        "MRS-GATE-010",
        "MRS-GATE-011",
        "MRS-TEARDOWN-004",
        "MRS-DEPLOY-004",
        "MRS-TEARDOWN-005",
        "MRS-TEARDOWN-006",
        "MRS-TEARDOWN-007",
        "MRS-DEPLOY-005",
        "MRS-DEPLOY-006",
        "MRS-DEPLOY-007",
        "MRS-DEPLOY-008",
        "MRS-DEPLOY-009",
        "MRS-DEPLOY-010",
        "MRS-DEPLOY-011",
        "MRS-DEPLOY-012",
        "MRS-DEPLOY-013",
        "MRS-DEPLOY-014",
        "MRS-DEPLOY-015",
        "MRS-DEPLOY-016",
        "MRS-DEPLOY-017",
        "MRS-DEPLOY-018",
        "MRS-DEPLOY-019",
        "MRS-DEPLOY-020",
        "MRS-STATUS-001",
        "MRS-DEPLOY-021",
        "MRS-DEPLOY-022",
        "MRS-LAND-001",
        "MRS-LAND-002",
        "MRS-LAND-003",
        "MRS-LAND-004",
        "MRS-LAND-005",
        "MRS-LAND-006",
        "MRS-LAND-007",
        "MRS-LAND-008",
        "MRS-DEPLOY-023",
        "MRS-RETIRE-001",
        "MRS-RETIRE-002",
        "MRS-RETIRE-003",
        "MRS-RETIRE-004",
        "MRS-STATUS-002",
        "MRS-STATUS-003",
        "MRS-STATUS-004",
        "MRS-STATUS-005",
        "MRS-STATUS-006",
        "MRS-STATUS-007",
        "MRS-STATUS-008",
        "MRS-STATUS-009",
        "MRS-CHECK-001",
        "MRS-CHECK-002",
        "MRS-CHECK-003",
        "MRS-CHECK-004",
        "MRS-CHECK-005",
        "MRS-CHECK-006",
        "MRS-LOOP-013",
        "MRS-LOOP-014",
        "MRS-LOOP-015",
        "MRS-ADP-001",
        "MRS-ADP-002",
        "MRS-ADP-003",
        "MRS-ADP-004",
        "MRS-ADP-005",
        "MRS-ADP-006",
        "MRS-ADP-007",
        "MRS-ADP-008",
        "MRS-ADP-009",
        "MRS-ADP-010",
        "MRS-ADP-011",
        "MRS-CONFORM-001",
        "MRS-ADP-012",
        "MRS-ADP-013",
        "MRS-ADP-014",
        "MRS-ADP-015",
        "MRS-ADP-016",
        "MRS-SMOKE-001",
        "MRS-SMOKE-002",
        "MRS-SMOKE-003",
        "MRS-SMOKE-004",
        "MRS-SMOKE-005",
        "MRS-SMOKE-006",
        "MRS-SMOKE-007",
        "MRS-MDL-001",
        "MRS-MDL-002",
        "MRS-MDL-003",
        "MRS-MDL-004",
        "MRS-MATRIX-001",
        "MRS-MATRIX-002",
        "MRS-ENTRY-001",
        "MRS-UPSTREAM-001",
        "MRS-UPSTREAM-002",
        "MRS-PREFLIGHT-012",
        "MRS-PREFLIGHT-013",
        "MRS-PREFLIGHT-014",
        "MRS-LAND-009",
        "MRS-LAND-010",
        "MRS-LAND-012",
        "MRS-LAND-013",
        "MRS-STATUS-010",
        "MRS-STATUS-011",
        # Story 82.8 (DW-FU-4-14-10): a non-empty history in which nothing
        # conforms to a merge-subject pattern -- WARN, replacing the
        # per-patch MRS-STATUS-010s with one finding carrying the counts.
        "MRS-STATUS-014",
        # A run whose journal read fine but whose harness snapshot is gone --
        # the retired/cleaned-run shape (DW-STATUS-2026-09-08-1). WARN: the home
        # is reported free rather than `unknown`, and the unresolvable run is
        # named rather than silently dropped.
        "MRS-STATUS-012",
        # Story 5.11 (FR-196): a harness-native terminal run Marshal never
        # launched -- WARN naming the gap, never a silent healthy state.
        "MRS-STATUS-013",
        # Story 87.9 (FR-62/AD-48 as amended 2026-10-04): 015 an unpushed branch no home row
        # accounts for (fleet-wide); 016 local-only preserve tags `ls-remote` does not list on
        # origin; 017 engine scratch refs no preserve tag holds; 018 failed-story patches with
        # no preserve tag. All WARN: a home with preserve debt is reported, never clean.
        "MRS-STATUS-015",
        "MRS-STATUS-016",
        "MRS-STATUS-017",
        "MRS-STATUS-018",
        # Marshal Story 139.11 (MARSHL-CAP-312): a ticket status the one status table
        # (`core/ticket_status.py`) lacks -- UNEVALUABLE: what marshal does with the ticket cannot be judged.
        "MRS-STATUS-019",
        "MRS-DEPLOY-024",
        "MRS-DEPLOY-026",
        # Story 83.20: an orphan Tier-3 spec (no ticket carries its full key,
        # or a tracked twin under another key) is never promoted -- WARN.
        "MRS-DEPLOY-028",
        # Deferral burn-down: 029 INFO when a configured origin cannot be read;
        # 030 WARN when the head branch is not on the forge remote.
        "MRS-DEPLOY-029",
        "MRS-DEPLOY-030",
        # Deferral burn-down: the PR exists; labels that did not apply are a WARN, not the forge-write error.
        "MRS-DEPLOY-031",
        "MRS-LOOP-016",
        # Story 15.1 (fleet homes refresh, FR-133..FR-135, AD-21):
        # MRS-REFRESH-001 enumerate/fetch/repo-root failure (ERROR);
        # 002 unreadable / dirt-probe (WARN); 003 dirty refuse (WARN);
        # 004 fast-forward failure (WARN); 005 push failure (WARN);
        # 006 harness-policy re-render failure (WARN);
        # 007 FF-without-render incomplete (WARN).
        # 2026-09-10: 008 sprint-status.yaml regeneration failure (WARN) --
        # the Tier-3 feed `marshal factory loop`/bmad-loop read had gone
        # stale against `sprint-status-ledger.yaml` with no error anywhere.
        "MRS-REFRESH-001",
        "MRS-REFRESH-002",
        "MRS-REFRESH-003",
        "MRS-REFRESH-004",
        "MRS-REFRESH-005",
        "MRS-REFRESH-006",
        "MRS-REFRESH-007",
        "MRS-REFRESH-008",
        # Story 17.4 (orchestrated chain regen, FR-148/149/151, AD-72):
        # MRS-CHAIN-001 missing planning tree (WARN/UNEVALUABLE);
        # 002 phase failure (ERROR); 003 done-key regression refuse (ERROR);
        # 004 orphan candidate reported, not deleted (WARN).
        # Story 21.2: 005 skill blocked mid-chain (ERROR; planning verb halt).
        # Story 86.5 retired `marshal chain regenerate`: `planning
        # chain-regenerate` emits 001, 002 and 005; 003 and 004 are emitted by
        # nothing now and stay registered (codes are never reused).
        # Story 139.22 retired `planning chain-regenerate` with its modules: all
        # five are emitted by nothing now and stay registered.
        "MRS-CHAIN-001",
        "MRS-CHAIN-002",
        "MRS-CHAIN-003",
        "MRS-CHAIN-004",
        "MRS-CHAIN-005",
        # Story 22.1 (factory dispatch, FR-193 CAP-1):
        # MRS-DISP-001 malformed slug (ERROR); 002 malformed story (ERROR);
        # 003 harness missing (ERROR); 004 repo root (ERROR); 005 spec
        # missing/unreadable (ERROR); 006 worktree (ERROR); 007 run dir/journal
        # (ERROR); 008 launch (ERROR); 009 outcome journal (WARN); 010 dead-pid
        # (WARN).
        "MRS-DISP-001",
        "MRS-DISP-002",
        "MRS-DISP-003",
        "MRS-DISP-004",
        "MRS-DISP-005",
        "MRS-DISP-006",
        "MRS-DISP-007",
        "MRS-DISP-008",
        "MRS-DISP-009",
        "MRS-DISP-010",
        # Story 22.2 (factory dispatch completion, FR-193 CAP-2): 011 zombie/
        # in-flight redispatch refused (ERROR); 012 baseline head read ERROR;
        # 013 supervisor spawn WARN.
        "MRS-DISP-011",
        "MRS-DISP-012",
        "MRS-DISP-013",
        # Story 22.4 (dispatch land, FR-193 CAP-4): 014 unverified refuse
        # (ERROR); 015 malformed key (ERROR); 016 main history (ERROR);
        # 017 push/ref (ERROR); 018 PR open/update (ERROR); 019 non-native
        # subject (ERROR); 020 merge failure (ERROR).
        "MRS-DISP-014",
        "MRS-DISP-015",
        "MRS-DISP-016",
        "MRS-DISP-017",
        "MRS-DISP-018",
        "MRS-DISP-019",
        "MRS-DISP-020",
        # Story 22.5 (factory dispatch station guard, FR-193 CAP-5): 021
        # station already has a different in-flight story (ERROR); 022
        # cross-station declared-surface overlap advisory (WARN).
        "MRS-DISP-021",
        "MRS-DISP-022",
        # Story 22.6 (dispatch operator survival, FR-193 CAP-6): 023 no live
        # dispatch to attach/resume (ERROR); 024 supervisor re-spawn failed
        # (WARN); 025 operator journal failed (WARN); 026 tail exec failed
        # (ERROR).
        "MRS-DISP-023",
        "MRS-DISP-024",
        "MRS-DISP-025",
        "MRS-DISP-026",
        # Story 22.7 (fleet-wide drain, FR-193 CAP-7): its own area, not more
        # MRS-DISP-* codes -- the fleet driver is a distinct command surface
        # (`marshal factory drain`) whose findings are about the CAMPAIGN,
        # while every per-dispatch refusal it relays keeps its own MRS-DISP-*
        # code named verbatim in the relay message.
        # 001 missing/unknown campaign mode (ERROR -- never defaulted);
        # 002 repo root unresolvable (ERROR); 003 a station's tracked ledger
        # could not be read (WARN -- that station is reported, the campaign
        # continues); 004 story skipped -- either a hand-declared skip policy
        # (honored under every mode) or a derived block under
        # skip_on_blocked; either way it stays in backlog (WARN);
        # 005 station blocked, story stays in backlog, never auto-retried
        # (WARN); 006 a station's dispatch was refused this cycle because it
        # already has a live in-flight story (WARN -- "busy" is the normal
        # state of a healthy campaign, so relaying MRS-DISP-011/021's own
        # ERROR tier verbatim would red every cycle); 007 campaign supervisor
        # could not be spawned (WARN -- the cycle that already ran stands);
        # 008 the optional queue-override file could not be read/parsed
        # (WARN -- ledger order applies); 009 cycle journal write failed
        # (WARN, mirroring MRS-DISP-009's "the work happened, the record
        # didn't" tier); 010 another fleet-drain cycle holds the fleet-wide
        # campaign lock (ERROR -- this invocation dispatched nothing and
        # spawned no supervisor; the interim runner's singleton-coordinator
        # convention made structural); 011 one station's dispatch raised
        # unexpectedly (ERROR for that station -- the rest of the fleet
        # continues, because an alphabetical loop that aborts starves every
        # station after it, on every tick, forever); 012 no pyforge stations
        # were discovered at all (ERROR -- an empty fleet is vacuously
        # "complete", which must never read as a drained one).
        "MRS-DRAIN-001",
        "MRS-DRAIN-002",
        "MRS-DRAIN-003",
        "MRS-DRAIN-004",
        "MRS-DRAIN-005",
        "MRS-DRAIN-006",
        "MRS-DRAIN-007",
        "MRS-DRAIN-008",
        "MRS-DRAIN-009",
        "MRS-DRAIN-010",
        "MRS-DRAIN-011",
        "MRS-DRAIN-012",
        # Story 22.8 (profile-driven session harness, FR-193 CAP-8): 027
        # one preference candidate skipped -- unknown profile / binary not
        # found / authcheck failed (WARN, one per skip: the 2026-08-27
        # cursor-auth failure mode made a named, structured skip); 028 an
        # overlay profile file under `_bmad-output/harness-profiles/` could
        # not be loaded and was ignored (WARN); 029 the policy model tier
        # could not be rendered for the resolved profile -- no model_map
        # entry and no verbatim passthrough -- so the model flags were
        # omitted and the session runs on the CLI's default model (WARN,
        # honest-over-guessed). MRS-DISP-003 (registered at Story 22.1)
        # stays the ERROR for "nothing dispatchable", now naming every
        # candidate tried.
        "MRS-DISP-027",
        "MRS-DISP-028",
        "MRS-DISP-029",
        # Story 22.9 (station-scoped dispatch branches, FR-193 CAP-2/CAP-5):
        # 030 a pre-22.9 `marshal/<key>` branch exists that cannot be
        # attributed to this station -- either git has it checked out at
        # another station's worktree, or it has no worktree at all -- so
        # dispatch/landing refuses with the land-first remedy rather than
        # silently reusing another station's tree (ERROR); 031 this run IS
        # on such a legacy branch and git attributes it to this station, so
        # it proceeds from there while the next dispatch of the same story
        # uses the station-scoped name (WARN -- the migration is visible,
        # never silent).
        "MRS-DISP-030",
        "MRS-DISP-031",
        # Story 22.11 (station-scoped drain + an explicit story sequence,
        # FR-193 CAP-10): 032 `dispatch`'s sequence-argument validation --
        # neither/both of a `story` positional and `--stories` given, or
        # `--stories` names a key unknown or already `done` on the
        # station's tracked backlog (ERROR; refuses before any worktree is
        # provisioned, never partway through the sequence).
        "MRS-DISP-032",
        # Story 22.11 (FR-193 CAP-10): `drain`'s station-scoping and
        # explicit-sequence surface, extended (not forked) from Story
        # 22.7's fleet-wide campaign: 013 `--station` names a slug that is
        # not among the live pyforge stations (ERROR); 014 `--stories` was
        # given without `--station` -- an explicit sequence names exactly
        # one station's backlog, never the whole fleet's (ERROR); 015 the
        # tracked ledger could not be read while validating a FRESH
        # `--stories` sequence, before anything was provisioned (ERROR --
        # distinct from MRS-DRAIN-003's per-station WARN relay, since this
        # one stops the whole invocation rather than excluding one station
        # from an otherwise-continuing cycle).
        "MRS-DRAIN-013",
        "MRS-DRAIN-014",
        "MRS-DRAIN-015",
        # Story 28.16 (CAP-3): a story refused from a parallel wave batch
        # (surface overlap, cap, unknown surface, dep-unmet) -- named, never
        # silent.
        "MRS-DRAIN-016",
        # Story 28.18 (CAP-1): a campaign-blocked story was skipped this
        # tick because its refuse predicate is unchanged -- rate-limited,
        # never silently looped.
        "MRS-DRAIN-017",
        # Story 73.2 (MARSHL-CAP-281): a drain schedules the
        # follow-up review a landed story recommended. 018 WARN: a fact about
        # the follow-up queue the operator should see -- an open `DW-FRR` row
        # whose story spec no longer qualifies (named, never dispatched), a
        # station's deferred-work ledger or `origin/main`'s history that could
        # not be read (no follow-ups for it this cycle), or a station project
        # layer that sets `dispatch.max_followup_reviews_per_campaign` (not
        # applied: the cap bounds a campaign, not a station); 019 (emitted at
        # INFO severity, classified WARN -- the lattice has no INFO rung): how
        # many qualifying follow-up reviews wait for a later campaign because
        # the per-campaign cap is spent.
        "MRS-DRAIN-018",
        "MRS-DRAIN-019",
        # Story 87.5 (FR-234): a fleet cycle held/blocked/stopped a story whose latest dispatch run
        # journaled no ``preserve_tag`` while ``pyforge.marshal.preserve_refs`` is on.
        "MRS-DRAIN-020",
        # Story 28.2 (wire compression at the harness seam,
        # SPEC-marshal-token-economy CAP-2): the declared `[context]`
        # `wire` layer was ENABLED but could not be applied to this launch
        # -- the resolved harness profile declares no `[wrapper]`, the
        # wrapper binary did not resolve, or its loop-home-scoped CCR store
        # could not be created. WARN, not ERROR: the spec's own
        # graceful-degradation constraint is "disables its layer with a
        # named finding, never blocks a run", and this launch is already
        # viable unwrapped. A DISABLED wire layer raises nothing at all --
        # there is no degradation to report about a layer nobody enabled.
        "MRS-DISP-033",
        # Story 28.16 (parallel dispatch fan-out, CAP-2): within-station
        # effective-surface intersection blocks a second dispatch -- distinct
        # from cross-station MRS-DISP-022 (advisory only).
        "MRS-DISP-034",
        # Story 28.16 (CAP-2): candidate declares a dependency on an
        # in-flight story -- blocks parallel dispatch until dependency lands.
        "MRS-DISP-035",
        # Story 28.13 (CAP-15): worktree already has uncommitted WIP before retry.
        "MRS-DISP-036",
        # Story 28.21 (CAP-4): pre-verify dispatch-branch push failed.
        "MRS-DISP-037",
        # Story 28.20 (CAP-3): unknown merge conflict paths — escalate named.
        "MRS-DISP-038",
        # Story 28.24 (CAP-7): redispatch blocked until supervisor finalize.
        "MRS-DISP-039",
        # Story 29.2 (CAP-11 marshal half): harness-done story is CAP-4 only;
        # land failed or is not yet eligible — park, never another session.
        "MRS-DISP-040",
        # Story 33.9 (spec-bmad-switch-scope-enforcement CAP-1 third call
        # site), narrowed by Story 64.1 (CAP-273, FR-219): `verify_scope`
        # against the dispatch WORKTREE's own triangle, or the parent
        # BMAD_ACTIVE_PROJECT disagreeing with the dispatch slug — the
        # primary checkout's marker/links are never read here.
        "MRS-DISP-041",
        # Story 28.30 (CAP-3, dispatch half of the `output` layer): the
        # caveman skill's instrument is unavailable, or deploying it into
        # the dispatch worktree failed — the layer is off for this
        # iteration and the session runs unwrapped.
        "MRS-DISP-042",
        # 2026-09-12 (dispatch-tier-routing-fails-safe): a tier-mapped
        # model's declared cost-catalog provider disagrees with the
        # live-verified harness profile the binary+authcheck walk actually
        # landed on — the model override is dropped, the harness's own
        # default applies. The dispatch engine's own counterpart to
        # adapters/harness_bmadloop.py::render_policy_toml's same guard on
        # the loop engine. Widened by Story 51.5 (CAP-253): also fires when
        # the model is catalogued under NO provider at all and is not one
        # of the harness's own default/alias ids (`sonnet`/`opus`/`haiku`)
        # — a genuinely foreign or mistyped model id must not reach a live
        # launch uncaught.
        "MRS-DISP-043",
        # Story 51.1 (verification sees the merge result, CAP-4): the tree
        # `git merge-tree --write-tree origin/main <head>` would actually
        # produce fails the station's own `verify_commands` (or the
        # `commits_behind`/merge-tree-preview check itself could not be
        # evaluated) -- a break the branch's own tree never exposed, caught
        # immediately before `forge.merge_pr` (the 2026-09-18 50.4/27.5
        # incident this closes).
        "MRS-DISP-044",
        # Story 51.4 (MARSHL-CAP-252): the pre-launch guard's
        # worktree spec is `status: blocked` -- refuse to relaunch
        # the build session without an operator decision. The sibling of
        # MRS-DISP-040's `done`-status CAP-4-only refusal above.
        "MRS-DISP-045",
        # Story 51.11 (CAP-258): a worktree spec reads status: blocked, gives no v7 `blocked_reason` (marshal Story
        # 142.6), and its baseline_revision does not match this run's own baseline -- advisory only, the exit still
        # classifies as stopped_externally.
        "MRS-DISP-046",
        # Story 53.2 (MARSHL-CAP-261b): the landing reconciled
        # spec-surface drift on this branch's own changed governed paths --
        # memlog entries appended, exactly those Specs scoped-stamped, a
        # commit pushed before merge. Visibility only, never a refusal.
        "MRS-DISP-047",
        # Story 53.2 (MARSHL-CAP-261b): a Spec this branch's
        # own changed paths co-govern also carries drift on a path the
        # branch did not change -- foreign drift the landing refuses rather
        # than silently launder into a scoped stamp.
        "MRS-DISP-048",
        # Story 63.4 (STEWRD-CAP-5): a pre-launch shell-out to
        # `steward session check --json` reported a non-ok session-precondition
        # verdict (pixi/pyforge-guild, bmad-method drift, the token-economy
        # kit + codegraph index, gh auth/rate-limit, the Tier-3 sprint-status
        # feed) -- WARN, non-blocking, mirroring MRS-DISP-036's worktree-WIP
        # surfacing shape. Never escalated to ERROR: a session precondition
        # gap is worth flagging before a dispatch launches, not worth
        # refusing the launch over.
        "MRS-DISP-049",
        # MRS-DISP-051 (Story 68.1: finalize's read-back of the landed key in the tracked ledger on
        # `origin/main`) retired with that read in marshal Story 139.6; its number is not reused.
        # Story 65.2 (MARSHL-CAP-274): ``dispatch_once`` refused
        # before launch because the tracked spec's Success signal cannot bind
        # against the station's guard-appended verify commands (``MRS-GATE-010``
        # or ``011`` from the shared prelaunch predicate). No worktree, harness,
        # run directory or journal entry.
        "MRS-DISP-050",
        # Story 77.1 (MARSHL-CAP-282): the dispatch half of the
        # `structure-graph` layer gave a worktree its codegraph index the slow
        # way -- 053: no base index on the primary checkout (or the copied one
        # would not sync), so `codegraph init -y` built one in the worktree;
        # the message names `marshal context bootstrap` (CAP-192) as the fix.
        # 054: no index was seeded at all (`codegraph` not on PATH, the base
        # could not be copied, a build failed or hit its ceiling) and the
        # session runs without one. Both WARN, never blocking -- the SAME tier
        # as MRS-DISP-042 / MRS-DISP-033: a layer disables itself with a named
        # finding.
        "MRS-DISP-053",
        "MRS-DISP-054",
        # Story 74.2 (FTFLAG-CAP-3): the pre-session
        # consult of the Guild's flag gate (`scripts/flag_gate_check.py --spec`)
        # in `dispatch_once`'s preflight. 052 ERROR: the gate reds the story's
        # spec (a post-rule `type: feature` spec with neither a `flag:` block
        # nor a `flag-exempt:` value), or the gate could not judge it (exit 2,
        # a timeout, output that is not its JSON -- AD-8, unevaluable is
        # failure); the dispatch is refused before any worktree or session.
        # 055 WARN: the gate warned (a pre-rule spec, backlog warns until it
        # is retrofitted) or the script is absent from this repository (one
        # that has not adopted the rule); the dispatch proceeds. Its own code,
        # not 052 -- the verdict is classified by code alone and AD-31 gives
        # one code one rung. (053/054 are Story 77.1's, 050 Story 65.2's.)
        "MRS-DISP-052",
        "MRS-DISP-055",
        # Story 80.1 (MARSHL-CAP-284): a dispatch landing waits for
        # its PR head's check runs before `forge.merge_pr`. 056: at least one run
        # concluded anything but success/skipped/neutral (failure, cancelled,
        # timed_out, action_required, ...) -- the message names each; the PR
        # stays open. 057: runs were still pending when
        # `dispatch.landing_check_timeout_minutes` elapsed (or none was ever
        # reported and the grace outlasted the timeout) -- the message names
        # them; the PR stays open. Both ERROR: they stop the land attempt cold
        # immediately before the merge, the tier of MRS-DISP-044/048.
        "MRS-DISP-056",
        "MRS-DISP-057",
        # Story 85.1 (CAP-286): verification fix turn could not start, exceeded
        # its wall-clock budget, or re-verification still refused — ERROR, never
        # a pass or a second turn.
        "MRS-DISP-058",
        "MRS-DISP-059",
        "MRS-DISP-060",
        # Story 83.25 (spec-83-25): the operator Cursor ``cli-config.json``
        # could not be read when building a run-scoped attribution-off copy
        # for a Cursor harness launch -- ERROR, the launch is refused.
        "MRS-DISP-061",
        # Story 22.17: harness-done land-only independent verify raised before
        # gate findings were produced -- ERROR, same tier as a refused gate.
        "MRS-DISP-062",
        # Story 89.1: land-only re-dispatch refused — worktree spec not in-review/built/done, or its latest
        # Review Triage Log entry records a failed review (ERROR, exit before verify/land). Marshal Story 142.1:
        # or the line that ends its last review section is `Verdict: FAIL`. Marshal bug 142.7: that verdict refuses
        # the landing that ends a run too, before any call of the forge.
        "MRS-DISP-063",
        # Story 93.1: scribe recall failed on factory dispatch -- WARN, launch proceeds.
        "MRS-DISP-064",
        # Story 92.1: dispatch run whose worktree was removed — WARN, never blocks launch.
        "MRS-DISP-065",
        # Story 100.1 (CAP-292): landing could not update the PR body with the CI pause line — WARN, merge proceeds.
        "MRS-DISP-066",
        # Story 113.3 (CAP-300): the EGM readiness challenge reported findings, or could not run — WARN, launch proceeds.
        "MRS-DISP-067",
        # Story 135.1 (CAP-306): the harness walk skipped a profile with no live-verified deny-hook record (or one
        # that cannot be parsed) -- WARN; a walk left with no candidate is MRS-DISP-003.
        "MRS-DISP-068",
        # Marshal Story 139.10 (CAP-311): the dispatch worktree lacks a file of `_bmad/` the dispatching checkout
        # holds, so v7 would fall back to the main checkout's -- ERROR, refused before any session.
        "MRS-DISP-069",
        # Marshal Story 139.2 (CAP-159): the ticket `find` resolves is not one the station's feed lists as startable
        # (a prerequisite not `done`, no declared `surface`, waiting on refinement, or its status) -- ERROR, refused
        # before any worktree. Marshal Story 139.5 (CAP-308): also a ticket a `needs:` line holds, its target in
        # another station's initiative not `done` (or naming no ticket); the message names each target and status.
        "MRS-DISP-070",
        # Marshal Story 139.6 (CAP-229, CAP-244): the landing's one status write. 071: the mark of the ticket's plan
        # `done` on `origin/main` failed (the store refused it, the script failed, the publish failed, or the plan does
        # not read `done` there after it) -- ERROR, `origin/main` as it was. 072: the ticket is not landable (no plan
        # joins its reference, or the plan reads a status the table does not let land) -- ERROR, refused before any
        # push. 073: the ticket's plan already reads `done` on `origin/main`, so the landing would land it again --
        # ERROR, refused before any push.
        "MRS-DISP-071",
        "MRS-DISP-072",
        "MRS-DISP-073",
        # Marshal Story 142.1 (CAP-314): the land-only re-dispatch of a file with a `review` key where no exact line
        # states the review's verdict: the last review section does not end with `Verdict: PASS` or `Verdict: FAIL`, a
        # line of one only looks like a verdict, or a line below the last one is or looks like one (Story 142.5), or the
        # text is nested too deep to read -- ERROR, exit before verify/land, as MRS-DISP-063 does, and the landing that
        # ends a run is refused too (bug 142.7).
        "MRS-DISP-074",
        # Story 28.2, the same layer on the OTHER engine: `marshal factory
        # loop` launches `bmad-loop run`, and bmad-loop -- not marshal --
        # launches the coding CLI, so marshal's harness-seam wrapper has no
        # command to wrap there. Enabling the wire layer for a loop run
        # therefore reports what did NOT happen (WARN, the
        # MRS-LOOP-004/006/007/008/009 advisory tier) instead of leaving
        # the operator to believe a bmad-loop run was compressed.
        "MRS-LOOP-017",
        # Story 28.3 (Genesis seeds the token-economy kit,
        # SPEC-marshal-token-economy CAP-3/CAP-4): `run_preflight` provisions
        # the per-loop-home kit (caveman skill, CCR store directory,
        # codegraph index), each gated by its own `[context]` layer.
        # `MRS-PREFLIGHT-015` names ANY item that did not end up in place:
        # its instrument is unavailable here (a platform gap -- caveman and
        # codegraph are linux-64-only -- or simply not installed), its
        # provisioning step failed, or the whole kit could not be attempted
        # because the packaged seed manifest would not load. WARN, never
        # ERROR, and deliberately so: the spec's own constraint is "an
        # unavailable instrument disables its layer with a named finding,
        # never blocks a run", and this story's Never bullets forbid
        # blocking a seed on a missing optional instrument -- the same
        # reasoning (and the same tier) as Story 28.2's MRS-DISP-033 /
        # MRS-LOOP-017. A home with every layer off raises nothing at all:
        # there is no degradation to report about a layer nobody enabled.
        "MRS-PREFLIGHT-015",
        # 2026-09-10: MRS-PREFLIGHT-016 -- the Tier-3 `sprint-status.yaml`
        # `marshal factory loop`/bmad-loop reads has drifted stale against
        # the tracked `sprint-status-ledger.yaml` `marshal factory
        # dispatch` reads instead (an actionable story in
        # the ledger missing from the Tier-3 copy). WARN, never blocking --
        # `marshal refresh` is the fix; this is only the smoke detector for
        # the silent "0 actionable stories" failure mode it replaces.
        "MRS-PREFLIGHT-016",
        # Marshal Story 139.10 (CAP-311): the checkout sets `core.standalone` or `bmad.workspace`, which move where
        # v7 resolves `_bmad/` -- WARN, reported, never blocking.
        "MRS-PREFLIGHT-017",
        # Story 28.15 (scope-violation enforcement mode, policy-declared,
        # default warn, SPEC-marshal-token-economy CAP-17): MRS-GATE-012/013
        # are the `warn`-mode advisory siblings of MRS-GATE-007/008 --
        # `core/gate.py::check_scope_with_mode` emits one of THESE (never the
        # raw 007/008 code) when a station's declared `scope_violation_mode`
        # is `warn`, naming the same offending path but classifying
        # `Verdict.WARN` instead of `Verdict.SCOPE_VIOLATION` (AD-31: a
        # registered code's classification never varies by caller, so a
        # NEW code is what lets the same fact carry two different lattice
        # weights depending on the declared mode). Both WARN.
        "MRS-GATE-012",
        "MRS-GATE-013",
        # Story 28.22 (verify blast radius, spec-marshal-drain-self-resolution
        # CAP-5): MRS-GATE-014 -- pre-existing-gate WARN sibling of
        # MRS-GATE-001 when failure paths are outside story diff + surface.
        "MRS-GATE-014",
        # Story 22.12 (shared-surface cross-suite gate, CAP-12):
        # MRS-GATE-015 -- cross-surface verify failed (platform-ci-local).
        "MRS-GATE-015",
        # Story 82.1 (DW-FU-2-1-7): MRS-GATE-016 -- the repository root could
        # not be resolved (an installed package invoked outside any git
        # checkout), so no gate was evaluated; UNEVALUABLE, never the bare
        # defaults + MRS-GATE-004 false green.
        "MRS-GATE-016",
        # Story 82.9 (FR-25, DW-FU-2-6-2): MRS-GATE-017 -- `marshal gate evaluate --story`
        # could not write its redacted gate record (no loop home provisioned, an
        # unreadable tree revision, a failed write); WARN, because the record is evidence
        # about the verdict and never an input to it -- the verdict and exit code stand.
        "MRS-GATE-017",
        # Story 83.2 (spec-83-2): MRS-GATE-018 -- pre-verification
        # ``deferred_work_intake.py --fix`` refused or could not run before
        # the derived ``deferred-work-check``; GATE_FAILED, never WARN.
        "MRS-GATE-018",
        # Story 83.17 (spec-83-17): MRS-GATE-019 -- a commit on the story
        # branch carries an AI-attribution trailer the commit-msg hook refuses.
        "MRS-GATE-019",
        # Story 83.19 (spec-83-19): MRS-GATE-020 -- the CFE surface moved outside
        # a sanctioned retro commit or pending CFE edits lack a CHANGELOG change.
        "MRS-GATE-020",
        # Story 83.24 (spec-83-24): MRS-GATE-021 -- an unsanctioned CFE commit is
        # already on the story branch (terminal; no fix turn).
        "MRS-GATE-021",
        # Story 96.1 (spec-96-1): MRS-GATE-022 -- a story-changed spec repeats a
        # top-level frontmatter key and the collapse step cannot pick a single
        # occurrence (ambiguous blame or YAML trial edit failed).
        "MRS-GATE-022",
        # Marshal Story 142.4 (CAP-314): MRS-GATE-023 -- the build marked an item ``NOT VERIFIED`` in the proof table
        # of its result file or plan. WARN: the policy's own commands ran, and the build says what it left open.
        "MRS-GATE-023",
        # Story 34.2 shipped `marshal factory checkpoint` building these three findings
        # without registering them, so every failure path of that command raised
        # `UnregisteredFindingCodeError` out of `Finding(...)` instead of exiting non-zero
        # (found by Story 82.9's touched-module coverage gate on `cli/checkpoint.py`).
        # 001 -- the dispatch journal names no worktree or story to checkpoint; 002 -- the
        # invocation directory is not inside a git repository; 003 -- the station's loop
        # home does not exist, so no in-flight dispatch or loop worktree. All ERROR.
        "MRS-CHK-001",
        "MRS-CHK-002",
        "MRS-CHK-003",
        # Story 87.3: `marshal preserve list` could not read local preserve tags (git/ref error).
        "MRS-PRESERVE-001",
        # Story 87.15: content gate refused a preserve/archive push, or a push cap fired.
        "MRS-PRESERVE-002",
        "MRS-PRESERVE-003",
        # Story 82.4 (MARSHL-CAP-2, DW-FU-3-4-3/6/7/8): the
        # supervisor stops being silenceable through its own journal, and the
        # run journal finally records the supervisor spawn. MRS-SUPV-011 --
        # the journal proves nothing about who owns the run (no run-launch or
        # run-resume line for ANY run id, but at least one quarantined line),
        # so the supervisor attaches anyway and says so on its
        # `supervisor-attach`. MRS-SUPV-012 -- the journal was replaced,
        # truncated, removed or made read-only (or an append to it failed), so
        # the supervisor stopped the watched run through `HarnessPort.stop`
        # rather than leave it alive and unwatched; carried on the final
        # `supervisor-detach` when the held descriptor still takes it.
        # MRS-SUPV-013 -- the same tamper with NO harness run id to stop
        # against: the supervisor cannot act, reports it once and keeps
        # watching (the MRS-SUPV-003/005 precedent). MRS-LOOP-018 -- the
        # `supervisor-spawn` observation (`marshal factory loop`/`resume`)
        # could not be journaled; the launch outcome is unchanged. All WARN:
        # each reports a degraded supervision condition over a run that is
        # otherwise live, never a refusal.
        "MRS-SUPV-011",
        "MRS-SUPV-012",
        "MRS-SUPV-013",
        "MRS-LOOP-018",
        # Story 139.7 (MARSHL-CAP-309): the loop homes are
        # parked. `marshal factory loop`/`attach`/`resume` and `marshal config
        # --write-harness-policy` refuse with it (marshal's usage exit), and
        # `marshal preflight` reports it in place of the story-feed check.
        # WARN: a parked home is not a broken one, so preflight exits 0.
        "MRS-LOOP-019",
        # Story 28.8 (derived context recomputes only on source change,
        # SPEC-marshal-token-economy CAP-5): `marshal context`'s own two
        # codes -- 001 UNEVALUABLE (the request itself could not be
        # resolved), 002 WARN (the enabled layer has nothing left to keep,
        # Story 139.13).
        "MRS-CTX-001",
        "MRS-CTX-002",
        # Story 46.1 (a bare clone bootstraps the substrate,
        # MARSHL-CAP-192): `marshal context bootstrap` / `context pack`.
        # 003 WARN (a member was rebuilt locally -- names the command run
        # and why the fetch did not serve it); 004 UNEVALUABLE (a member
        # was neither fetched nor rebuilt); 005 WARN (a fetched pack was
        # refused -- digest mismatch, malformed manifest or unsafe entry --
        # and installed nothing); 006 WARN (`context pack` wrote the pair
        # without an absent member); 007 UNEVALUABLE (nothing packable).
        "MRS-CTX-003",
        "MRS-CTX-004",
        "MRS-CTX-005",
        "MRS-CTX-006",
        "MRS-CTX-007",
        # Story 46.2 (the canonical context bundle is digest-pinned,
        # MARSHL-CAP-192): `marshal context bundle`'s own
        # code. 008 WARN -- a second harness's `--expect-digest` does not
        # match the freshly assembled bundle's digest; never blocks.
        "MRS-CTX-008",
        # Story 46.6 (2026-09-25, MARSHL-CAP-193, fold-remint
        # of spec-marshal-token-economy CAP-20): `marshal context advisory`'s
        # own code. 009 WARN -- a declared-active `[context]` layer's
        # instrument/binary no longer resolves at session-close (a kit item
        # gone MISSING/STALE -- UNAVAILABLE is deliberately excluded -- or
        # an enabled derived-context/planning-graph layer whose `scribe`
        # binary does not resolve on PATH); never blocks.
        "MRS-CTX-009",
        # Deferral burn-down: bootstrap reports a pack source_commit that is not HEAD. INFO, never blocks.
        "MRS-CTX-010",
        # Story 28.9 (planning-graph retrieval, CAP-6/CAP-13):
        # `marshal context retrieve`'s degradation code -- WARN, never
        # blocking; falls back to the ticket's story file and epic file.
        "MRS-PLAN-001",
        # Story 28.7 (index freshness is an advisory finding,
        # SPEC-marshal-token-economy CAP-10): `marshal check` gains advisory
        # codegraph/cocoindex staleness findings, evaluated against loop-home
        # worktree state and the declared `[context]` layers. Four codes:
        # `MRS-IDXF-001` (codegraph index is missing in a home where the layer
        # is declared enabled), `MRS-IDXF-002` (codegraph index is present but
        # stale -- its mtime predates HEAD's timestamp), `MRS-IDXF-003`
        # (cocoindex is missing), and `MRS-IDXF-004` (cocoindex is stale).
        # All four classify WARN, never ERROR -- advisory only, per the
        # spec's constraint that a staleness finding alone never blocks a run.
        # A home with a layer declared OFF raises no staleness finding for
        # that layer at all (AC 3). A layer declared ON that is not available
        # (platform gap, not installed) is reported separately by the kit-check
        # surface (`MRS-PREFLIGHT-015`), not by these codes.
        "MRS-IDXF-001",
        "MRS-IDXF-002",
        "MRS-IDXF-003",
        "MRS-IDXF-004",
        # Story 28.5 (pinned wrapped-vs-unwrapped benchmark,
        # SPEC-marshal-token-economy CAP-9): `marshal benchmark compare`'s
        # own four codes -- 001-003 ERROR (invalid slug, leg load/write
        # failure), 004 WARN (equivalence gate voided the comparison but
        # the artifact was still materialized for inspection).
        "MRS-BENCH-001",
        "MRS-BENCH-002",
        "MRS-BENCH-003",
        "MRS-BENCH-004",
        # Story 46.9 (per-layer benchmark legs, CAP-196): 005 ERROR invalid
        # --per-layer / --layer-legs pairing.
        "MRS-BENCH-005",
        # Story 44.1 (marshal watch ports the operator ritual): 001 ERROR
        # (bmad-loop status/list failed -- no delta fabricated); 002 ERROR
        # (no active run / invalid scope); 003 WARN (git probe failed);
        # 004 WARN (gh probe failed).
        "MRS-WATCH-001",
        "MRS-WATCH-002",
        "MRS-WATCH-003",
        "MRS-WATCH-004",
        # Story 65.1 (MARSHL-CAP-274): `marshal factory drain
        # --plan`'s own area (`MRS-PLAN` is planning-graph retrieval's, and
        # CODE_PATTERN admits one token). 001 ERROR: a story the cycle would
        # hand to `dispatch_once` (the next story; every wave member in
        # parallel mode) would not dispatch cleanly -- one finding per reason,
        # naming the would-be code (MRS-DISP-041/005/070/045/030/036/039/019/
        # 003/002, MRS-GATE-010/011/003), `already-landed` or `prose-park`; 002
        # WARN: the same for a queued story beyond those, and every prose park
        # in a backlog that no `skip_policies` entry mirrors; 003 WARN: an
        # `order_overrides` list whose keys are all done or absent (it reorders
        # nothing); 004 WARN: the next story's declared Deps are not all done
        # (only `--stories` brings one to the head: parallel mode holds it out
        # of the wave, and the launch refuses it with MRS-DISP-070); 005
        # UNEVALUABLE: the station's plan could not be computed.
        "MRS-DRAINPLAN-001",
        "MRS-DRAINPLAN-002",
        "MRS-DRAINPLAN-003",
        "MRS-DRAINPLAN-004",
        "MRS-DRAINPLAN-005",
    }
)


class UnregisteredFindingCodeError(PyforgeError, ValueError):
    """Raised when a ``Finding`` is constructed with a code that either does
    not match ``CODE_PATTERN`` or is not a member of ``REGISTERED_CODES``.

    Story 14.3, SPEC-pyforge-core CAP-5: gains ``PyforgeError`` as an
    additional base -- ``ValueError`` stays in the MRO."""


def require_registered(code: str) -> str:
    """Return ``code`` unchanged if it is well-formed AND registered; raise
    ``UnregisteredFindingCodeError`` otherwise. Format is checked first -- a
    malformed code fails before the membership check ever runs."""
    if not CODE_PATTERN.fullmatch(code):
        raise UnregisteredFindingCodeError(f"malformed finding code {code!r} -- expected MRS-<AREA>-<NNN>")
    if code not in REGISTERED_CODES:
        raise UnregisteredFindingCodeError(f"unregistered finding code {code!r} -- not in REGISTERED_CODES")
    return code
