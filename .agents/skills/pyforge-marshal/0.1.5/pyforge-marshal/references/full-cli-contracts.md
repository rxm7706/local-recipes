## Full CLI Contracts

Each `marshal` verb as the code and the contract state it: its arguments, what it prints, what it reads and
writes, its flags, its refusals and the codes it exits with. Quick Start gives the verb list and its gotchas;
§ *Key Types* gives the exit domains.

**Status** (`marshal status`) [AST:src/pyforge/marshal/cli/status.py:L486]:
one row per loop home (runtime state, current story, elapsed, budget) from
journals — never a hand-maintained story feed [SRC:src/pyforge/marshal/cli/status.py:L1-L9].
`--project SLUG` scopes the fleet; `--run RUN_ID` needs `--project`; `--escalations` keeps the
homes paused on an escalation. The fleet summary also carries `data.tickets`, one board per
station whose initiative the checkout holds (only `--project`'s when given), read through the
ticket tree: a `built` ticket shows as awaiting landing, a `blocked` one with its reason, and a
`done` one as landed only with its merge on `main` [AST:src/pyforge/marshal/cli/status.py:L1831]
[AST:src/pyforge/marshal/cli/status.py:L1884]. `--reconcile-ledger` (needs `--project`) compares the story keys of
the station's plans that read `done` with the story keys git has durably merged, names each
disagreement and writes nothing [SRC:src/pyforge/marshal/cli/status.py:L2847-L2936].
A home shows `home_state: parked` beside its run state (below).

**Homes** (`marshal homes`) [AST:src/pyforge/marshal/cli/init.py:L328]:
lists every discovered `loop/<slug>` worktree and verifies isolation; each shows
`home_state: parked` while the loop homes are parked. Read-only.

**Check** (`marshal check`) [AST:src/pyforge/marshal/cli/check.py:L90]:
routes to `scripts/detectors.py` (`--scope repo|runtime|all`, default `all`).
An advisory detector is read as one INFO note naming its count (`MRS-CHECK-006`), exit 0.

**Seed check** (`marshal seed check`) [SRC:src/pyforge/marshal/cli/seed.py:L1355]:
read-only Genesis conformance report. Eight verbs total:
`init`/`adopt`/`check`/`update`/`explain`/`version`/`kit`/`accept`.

**Seed accept** (`marshal seed accept <artifact-id>[#<region>]`): records an
intended edit to a tool-owned file or region as the new baseline, the way
`update --force` cannot (that one *discards* the edit). Dry run by default;
`--apply --reason "..."` re-records the hash and appends one `acceptances`
journal entry to `.marshal/seed-state.yml` in the same atomic replace, on a
clean worktree. It writes nothing else. A `copied-seeded` (repo-owned) file
needs no accept: the guard follows the manifest's current class.

**Seed kit** (`marshal seed kit`) [SRC:src/pyforge/marshal/cli/seed.py:L1381]:
provisions a LOOP HOME's token-economy kit (caveman skill + articulate
carve-out, CCR store dir, codegraph index), each gated by its own
`[context]` layer. Dry-run by default, `--apply` provisions; exits 0 on
every completed run -- an unavailable instrument skips its layer with a
named finding and never blocks.

**Factory dispatch** (`marshal factory dispatch <slug> <story>`)
[AST:src/pyforge/marshal/cli/dispatch.py:L272] [AST:src/pyforge/marshal/cli/dispatch.py:L2953]: provisions a fresh
isolated worktree from `origin/main` and launches exactly one detached
`bmad-agent-dev` session in auto mode on one ticket of the station's initiative (v7's build contract), with
`BMAD_ACTIVE_PROJECT` set per invocation, journals the launch and returns promptly. The measured
front door for one story. Before any worktree exists the ticket must resolve and the station's
feed must list it as startable: a reference `tickets.py find` cannot resolve is `MRS-DISP-005`,
and one the feed does not list is `MRS-DISP-070`, naming why (a prerequisite that is not `done`, a
`needs:` line waiting on another station's ticket that is not `done`, a story file that declares
no `surface`, or a ticket the tree lists as ready to refine); a key written before the move
resolves through the initiative's `v6_key` [AST:src/pyforge/marshal/cli/dispatch.py:L5718]
[AST:src/pyforge/marshal/cli/dispatch.py:L5672]. The session's result is the worktree plan's frontmatter: marshal writes no
status into it, a plan the build leaves `built` goes to verification and a landing, and a landing
marks the plan `done` through the ticket tree (one commit by marshal on `origin/main` that changes
only that plan) and writes no feed or ledger; a plan the landing could not mark is `MRS-DISP-071`
[SRC:src/pyforge/marshal/cli/dispatch.py:L3610-L3646].
`--stories K1,K2,…` chains an ordered sequence on one station through `factory drain`'s
campaign machinery (every key must already be eligible on the station's backlog, or the whole
sequence is refused before any worktree); pass exactly one of the `story` argument or
`--stories` (`MRS-DISP-032`); `--harness` overrides the session-harness preference for this
invocation; `--hold-landing` opens the PR as a draft and keeps the landing for the operator.

**Factory drain** (`marshal factory drain --mode …`) [AST:src/pyforge/marshal/cli/dispatch.py:L4580]
[AST:src/pyforge/marshal/cli/dispatch.py:L6749]: reads each station's ordered backlog from its initiative in the ticket
tree (plus optional in-repo order overrides), applies the named campaign mode (`--mode` is required:
`drain_to_zero`, `leave_one` or `skip_on_blocked`), and launches one story per station, detached;
a detached campaign supervisor re-runs the cycle, so a station's next story is chained once its
predecessor's landing marks its plan done. A station whose initiative holds no ticket breakdown
is reported, and no v6 ledger is read in its place [AST:src/pyforge/marshal/cli/dispatch.py:L5556]. `--plan` reports each
station's next story and every refusal decidable before launch, and launches nothing (exit 4 when a
station's next story would not dispatch cleanly, 1 when a plan cannot be computed, 0 otherwise);
`--all-stories` and `--check-env` extend it.

**Factory spin, attach and resume are parked.** The loop homes are parked: the released bmad-loop
reads a story feed the ticket tree no longer writes, and its ticket mode is unreleased. The
three verbs stay listed (their help starts `[parked]`) and each refuses before any launch with
one line on standard error, `marshal factory <verb>: MRS-SPIN-019 <reason>`, and exit 2. The
reason names the condition that ends the park: first a released bmad-loop whose ticket mode
marshal has verified against its harness range, then one Story that proves
`marshal factory spin` in one home. The park is one switch in code
(`LOOP_HOMES_PARKED`), never a flag [SRC:src/pyforge/marshal/core/status.py:L426-L455]
[AST:src/pyforge/marshal/cli/spin.py:L1123] [AST:src/pyforge/marshal/cli/spin.py:L1148]. Do not run spin, attach or resume, and do not
describe spin as a launch that works today. While parked, `marshal homes` and `marshal status`
show each home as `home_state: parked`; `marshal refresh` still fast-forwards a home and skips its
policy render with the reason [SRC:src/pyforge/marshal/cli/refresh.py:L145-L150];
`marshal preflight` reports `story_feed: parked` (`MRS-SPIN-019`, a WARN, so a parked and otherwise
sound home exits 0) in place of the story-feed check
[SRC:src/pyforge/marshal/cli/init.py:L1676-L1683]; and
`marshal config --write-harness-policy` refuses with `MRS-SPIN-019` and exit 2
[SRC:src/pyforge/marshal/cli/config.py:L770-L779].
`dispatch-attach`, `dispatch-resume`, `drain` and `checkpoint` are the other `factory` verbs.

**Factory challenge** (`marshal factory challenge`)
[AST:src/pyforge/marshal/cli/challenge.py:L140] [SRC:src/pyforge/marshal/cli/challenge.py:L1-L30]:
a fresh-context EGM review of one chain artifact: `--project`, `--stage`
`mint|decompose|readiness|drift|rules`, `--target`, `--epic` with `drift`. Every stage reads the
ticket tree through `pyforge.core.planning_store` and the prefix table of
`docs/foundry/capability-id-map.yaml`: `mint` reviews an initiative ticket, `decompose` an
initiative's `tickets.toml` with its epic files, `readiness` a story ticket's plan, `drift` an
epic's tickets against its code, `rules` a rules file; `mint`, `decompose` and `readiness` refuse
a target outside the `--project` station's initiative [AST:src/pyforge/marshal/cli/challenge.py:L488]
[AST:src/pyforge/marshal/cli/challenge.py:L425]. A whole initiative ticket, `tickets.toml` or Dream outgrows one
reviewer, so a review can take a slice: `--section SELECTOR` cuts one part of `--target` (a
capability range of an initiative ticket written with its Spec's prefix, such as
`MARSHL-CAP-298..MARSHL-CAP-303`, an epic range of an initiative's `tickets.toml` such as
`epic:138..139,140`, or `heading:<text>` with `#N` to pick the Nth match), and `--dream-section
SELECTOR` cuts the `--project` station's Dream context the same way (not with `--audit`); each
slice is written under the run's own Tier-3 directory. `--audit` sweeps the repo rules and, for
every station, its skill (`rules`), its newest capability slice (`mint`) and the epic range that
covers it (`decompose`), each with the Dream entry the slice cites — never a whole initiative
ticket, `tickets.toml` or Dream (`--force` re-runs a station whose report exists)
[AST:src/pyforge/marshal/cli/challenge.py:L953]. Dispatch runs the `readiness` stage, when its switches are on, on the file the ticket declares its
`surface` in (its story file, or its plan where the story file declares none) before its harness
launches [AST:src/pyforge/marshal/cli/challenge.py:L1315] [AST:src/pyforge/marshal/cli/dispatch.py:L5599]. `challenge resolve --project P --report R --accept
ID[:NOTE] --reject ID[:REASON]` writes the report and nothing else: it prints each accepted
finding with its hand-off to `bmad-agent-po` and appends no memlog line [AST:src/pyforge/marshal/cli/challenge.py:L1096]. Off
unless the flag `pyforge.marshal.egm_challenge` is on [SRC:src/pyforge/marshal/cli/challenge.py:L66];
while it is off the verb stays listed and refuses with the usage code. Its prerequisites, cost,
exit codes and report path are in the notes below.

**Context** (`marshal context …`) [AST:src/pyforge/marshal/cli/context.py:L114]:
the derived-context layer on the ticket tree. `advisory` [SRC:src/pyforge/marshal/cli/context.py:L264]
reports which declared-active `[context]` layers have lapsed (one MRS-CTX-009
WARN per lapsed layer, one journal entry, never blocks); `retrieve --epic N
[--story M]` [SRC:src/pyforge/marshal/cli/context.py:L172] answers for one ticket,
`<station>:<epic>.<entry>`, through Scribe's recall grammar over the station's initiative folder,
or reports `epic-context-fallback`, naming the ticket's story file and its epic file; `refresh
--epic N` declares nothing: it reports `mode` `none-declared` and exits 0, since v7's build reads
the ticket's story file, its epic file and its prerequisites' plans and compiles no distill (a
policy that turns the `derived-context` layer on is one WARN `MRS-CTX-002`, never an error);
`bundle --epic N` assembles the digest-pinned context bundle, which carries the same empty
declaration; `bootstrap` / `pack` fetch-or-rebuild and write the shared substrate. A station with
no initiative folder is `MRS-CTX-001` (unevaluable). `--project` defaults to
`BMAD_ACTIVE_PROJECT`; no marker is read.

**Deploy** (`marshal deploy …`) [SRC:src/pyforge/marshal/cli/deploy.py:L259]: three verbs,
`land-story` (merge one story under the full gate, with `--justification`), `batch-pr` (open or
update a wave's pull request) and `reconcile-completions` (mark done the plan of a ticket that
landed by a route marshal did not drive, from git and the ticket tree alone). `promote`,
`recover-spec` and `refresh-feed` are retired.
