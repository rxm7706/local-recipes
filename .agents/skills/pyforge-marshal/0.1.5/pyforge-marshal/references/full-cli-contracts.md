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
the station's tickets that read `done` with the story keys git has durably merged, names each
disagreement and writes nothing [SRC:src/pyforge/marshal/cli/status.py:L2847-L2936].
A home shows `home_state: parked` beside its run state (below).

**Homes** (`marshal homes`) [AST:src/pyforge/marshal/cli/init.py:L328]:
lists every discovered `loop/<slug>` worktree and verifies isolation; each shows
`home_state: parked` while the loop homes are parked. Read-only.

**Check** (`marshal check`) [AST:src/pyforge/marshal/cli/check.py:L90]:
routes to `scripts/detectors.py` (`--scope repo|runtime|all`, default `all`).
An advisory detector is read as one INFO note naming its count (`MRS-CHECK-006`), exit 0.

**Seed check** (`marshal seed check`) [SRC:src/pyforge/marshal/cli/seed.py:L1355]: read-only Genesis conformance
report. Eight verbs total: `init`/`adopt`/`check`/`update`/`explain`/`version`/`kit`/`accept`. `init` runs `git init`
in a folder that is no repository yet [SRC:src/pyforge/marshal/seed/verbs/init.py:L327]. A seed verb that writes files
commits none of them.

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

**Factory dispatch** (`marshal factory dispatch <slug> <story>`) [AST:src/pyforge/marshal/cli/dispatch.py:L272]
[AST:src/pyforge/marshal/cli/dispatch.py:L2953]: provisions an isolated worktree on the story's own branch, made from
`origin/main` or reused where it exists, and launches exactly one detached `bmad-agent-dev` session in auto mode on
one ticket of the station's initiative (v7's build contract), with `BMAD_ACTIVE_PROJECT` set per invocation, journals
the launch and returns promptly. The measured front door for one story. Before any worktree exists the ticket must
resolve and the station's feed must list it as startable: a reference `tickets.py find` cannot resolve is
`MRS-DISP-005`, and one the feed does not list is `MRS-DISP-070`, naming why (a prerequisite that is not `done`, a
`needs:` line waiting on another station's ticket that is not `done`, a story file that declares no `surface`, or a
ticket the tree lists as ready to refine); a key written before the move resolves through the initiative's `v6_key`
[AST:src/pyforge/marshal/cli/dispatch.py:L5724] [AST:src/pyforge/marshal/cli/dispatch.py:L5678]. The session's result
is in the ticket's plan where it has one, else in its result file, `story-<slug>-result.md`, in the dispatch worktree:
marshal reads the status, the `blocked_reason` and the review verdict there and writes no status into it
[SRC:src/pyforge/marshal/cli/dispatch.py:L3616-L3652]. The launch reads the
file that worktree's own ticket tree joins to the ticket [SRC:src/pyforge/marshal/core/dispatch.py:L250] and starts no
session while it reads `blocked` (`MRS-DISP-045`). It refuses a worktree whose ticket tree cannot be read, a plan and a
result file for one ticket among the reasons (`MRS-DISP-005`). A file the build leaves `built` goes to verification and
a landing.

A detached supervisor follows the session [SRC:src/pyforge/marshal/cli/dispatch.py:L4135], and it writes too. On the
story branch it commits a checkpoint while an idle session leaves the worktree changed, what a finished or blocked
session left uncommitted, and its repairs before verification: ruff's fixes, a regenerated `environment.yaml`, a
repeated key in the plan's frontmatter, and conda-forge-expert files as one `retro(cfe):` commit. It pushes the branch
before it verifies [SRC:src/pyforge/marshal/dispatch_supervisor/__main__.py:L2287]. When verification fails and the
switch `pyforge.marshal.verify_fix_loop` is on, it can start one more model session in the worktree to repair it
[SRC:src/pyforge/marshal/dispatch_supervisor/__main__.py:L1472]; when that session finishes, it commits what the session
changed, and a memlog line and a new stamp for each initiative whose governed files it moved
[SRC:src/pyforge/marshal/dispatch_supervisor/__main__.py:L1612]. When a run that made progress ends failed, blocked or
stopped from outside and `pyforge.marshal.preserve_refs` is on, it tags the worktree under `preserve/` and pushes the
tag to `origin` [SRC:src/pyforge/marshal/dispatch_supervisor/__main__.py:L438].

The landing commits on the story branch what it owes there: a follow-up review row in the station's
`deferred-work-ledger.md`, and, where the branch's own files drifted from a surface stamp, a memlog line and a new
stamp for each initiative that governs them [SRC:src/pyforge/marshal/dispatch_land.py:L1500]
[SRC:src/pyforge/marshal/dispatch_land.py:L786]. It pushes the branch, opens or updates a pull request, waits for its
checks and merges it, and it deletes the branch where `landing_branch_retirement` is on. It then marks the file `done`
through the ticket tree (one commit by marshal, pushed to `origin/main`, that changes that file); a file the landing
could not mark is `MRS-DISP-071`. It fast-forwards the primary checkout to `origin/main` when that checkout is
clean and its commit is the tip of its `main`; the branch that moves is the one checked out there
[SRC:src/pyforge/marshal/dispatch_land_finalize/__main__.py:L584]. It writes no feed. Where the landing promotes
deferred work, or carries or closes a follow-up review row, marshal also pushes the station's
`deferred-work-ledger.md` to `origin/main` in a commit of its own
[SRC:src/pyforge/marshal/dispatch_land_finalize/__main__.py:L412].

When GitHub refuses the merge, the landing tries once more. Where the conflicts are in files marshal joins by itself
(memlogs, the station's deferred-work ledger, the team-memory index, the surface baseline, the flag registry), it
merges `origin/main` into the story branch, pushes the branch, waits for its checks and merges the pull request. Where
git finds no conflict and GitHub still reports one, it merges the story branch into the local `main`, pushes `main` to
`origin` and closes the pull request [SRC:src/pyforge/marshal/dispatch_land_heal.py:L446-L478]. A conflict in any
other file is `MRS-DISP-038`.

Verification binds to the proof table under `## Verification & AC Proof`: a result file with no table, a table with no
row and a row that names no command are `MRS-GATE-010`, and a row marked `NOT VERIFIED` is the warning `MRS-GATE-023`;
a plan is held to the commands its `## Verification` declares, and to that table where it has one
[SRC:src/pyforge/marshal/core/spec_binding.py:L203-L218] [SRC:src/pyforge/marshal/core/gate.py:L835-L872]. Before
verification, and again after a landing, the bullets under `## Follow-ups` of a result file, or of a plan with a
`review` or `blocked_reason` key, go to the station's `deferred-work-ledger.md`
[SRC:src/pyforge/marshal/dispatch_verify.py:L518-L531]: before, as a commit on the story branch; after, in the ledger
commit named above.

A dispatch of a ticket whose file in the dispatch worktree reads `built` starts no second session: once the land gate
passes, it verifies the file and lands it, with the landing's writes named above. A file that reads `done` there starts
no session either, and its landing is refused (`MRS-DISP-072`) unless its last run was a follow-up review. The
exception for both is a file, an earlier build's plan, that reads `followup_review_recommended: true` and whose last
run was no follow-up review: the dispatch launches one review session on it.

The land gate reads the review. With a `review` key that names a level, the last review section must end with the
verdict line, `Verdict: PASS`. With any `review` key, a line below that section that is a verdict or looks like one
refuses the file. The gate reads the sections with a Markdown parser, so a verdict inside a code block does not count.
A failed review is `MRS-DISP-063`, and a verdict the gate cannot read `MRS-DISP-074`
[SRC:src/pyforge/marshal/core/dispatch_harness_done.py:L723-L796]. The landing that ends a run refuses such a review too, with
the same codes, before any call of the forge [SRC:src/pyforge/marshal/dispatch_land.py:L1655-L1677].

`--stories K1,K2,…` chains an ordered sequence on one station through `factory drain`'s campaign machinery, its
detached campaign supervisor with it (every key must already be eligible on the station's backlog, or the whole
sequence is refused before any worktree); pass exactly one of the `story` argument or `--stories` (`MRS-DISP-032`);
`--harness` overrides the session-harness preference for this invocation; `--hold-landing` pushes the branch, opens the
PR as a draft and keeps the merge for the operator.

**Factory drain** (`marshal factory drain --mode …`) [AST:src/pyforge/marshal/cli/dispatch.py:L4586]
[AST:src/pyforge/marshal/cli/dispatch.py:L6755]: reads each station's ordered backlog from its initiative in the ticket
tree (plus optional in-repo order overrides), applies the named campaign mode (`--mode` is required: `drain_to_zero`,
`leave_one` or `skip_on_blocked`), and launches one story per station, detached, or up to `--max-in-flight` (else the
policy's `dispatch.max_parallel`) of them; a detached campaign supervisor re-runs the cycle, so a station's next story
is chained once its predecessor's landing marks it `done`; `--once` runs one cycle and starts no campaign supervisor.
Each launch writes, pushes and merges as `factory dispatch` does. A cycle also launches a review session on a landed
story whose follow-up review row is open, at most the policy's `max_followup_reviews_per_campaign` in one campaign
[SRC:src/pyforge/marshal/cli/dispatch.py:L5307]. A station whose initiative holds no ticket breakdown is reported, and
no v6 ledger is read in its place [AST:src/pyforge/marshal/cli/dispatch.py:L5562]. `--plan` reports each station's next
story and every refusal decidable before launch, and launches nothing (exit 4 when a station's next story would not
dispatch cleanly, 1 when a plan cannot be computed, 0 otherwise); `--all-stories` and `--check-env` extend it.

**Factory loop, attach and resume are parked.** `factory loop`, `attach` and `resume` stay listed (their
help starts `[parked]`) and each refuses before any launch with one line on standard error,
`marshal factory <verb>: MRS-LOOP-019 <reason>`, and exit 2. Why: the loop homes are parked: the released
bmad-loop reads a story feed the ticket tree no longer writes, and its ticket mode is unreleased; it also
drives a build skill the estate no longer carries. They un-park after (1) a released bmad-loop whose ticket
mode marshal has verified against its harness range and which drives `bmad-agent-dev`, and then (2) one Story
that proves `marshal factory loop` in one home. The park is one switch in code
(`LOOP_HOMES_PARKED`), never a flag [SRC:src/pyforge/marshal/core/status.py:L426-L455]
[AST:src/pyforge/marshal/cli/loop_run.py:L1123] [AST:src/pyforge/marshal/cli/loop_run.py:L1148]. Do not run loop, attach or resume, and do not
describe spin as a launch that works today. While parked, `marshal homes` and `marshal status`
show each home as `home_state: parked`; `marshal refresh` still fast-forwards a home and skips its
policy render with the reason [SRC:src/pyforge/marshal/cli/refresh.py:L145-L150];
`marshal preflight` reports `story_feed: parked` (`MRS-LOOP-019`, a WARN, so a parked and otherwise
sound home exits 0) in place of the story-feed check
[SRC:src/pyforge/marshal/cli/init.py:L1676-L1683]; and
`marshal config --write-harness-policy` refuses with `MRS-LOOP-019` and exit 2
[SRC:src/pyforge/marshal/cli/config.py:L770-L779].
`dispatch-attach`, `dispatch-resume`, `drain` and `checkpoint` are the other `factory` verbs.

**Factory dispatch-attach and dispatch-resume** (`marshal factory dispatch-attach <slug>`, `marshal factory
dispatch-resume <slug>`) [SRC:src/pyforge/marshal/cli/dispatch.py:L4244]: recover the station's latest dispatch run.
Where the run is live and its supervisor has died, each starts the supervisor again, and that supervisor makes the
writes named above: it commits on the story branch and pushes it, then lands the story and merges its pull request.
`dispatch-attach` then follows the session log, and `dispatch-resume` returns at once. Without a live run both refuse
(`MRS-DISP-023`).

**Factory checkpoint** (`marshal factory checkpoint <slug>`) [SRC:src/pyforge/marshal/cli/checkpoint.py:L31]: commits
what is uncommitted in the worktree of the station's latest dispatch run, or in its loop home where it finds no
dispatch run or the latest one recorded no session, as one local `wip:` commit. It pushes nothing and leaves conda-forge-expert files out.

**Factory challenge** (`marshal factory challenge`)
[AST:src/pyforge/marshal/cli/challenge.py:L140] [SRC:src/pyforge/marshal/cli/challenge.py:L1-L30]:
a fresh-context EGM review of one chain artifact, in a paid model session; it writes a report and no commit:
`--project`, `--stage` `mint|decompose|readiness|drift|rules`, `--target`, `--epic` with `drift`. Every stage reads the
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
launches [AST:src/pyforge/marshal/cli/challenge.py:L1315] [AST:src/pyforge/marshal/cli/dispatch.py:L5605]. `challenge resolve --project P --report R --accept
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

**Deploy** (`marshal deploy …`) [SRC:src/pyforge/marshal/cli/deploy.py:L259]: three verbs, `land-story` (merge one
story under the full gate, with `--justification`: it merges the loop branch `loop/<slug>`, with every commit it holds,
in one merge commit on the local `main` of the checkout, with no pull request and no push; it moves the branch, not the files of a checkout that stands on it), `batch-pr` (open or update a
wave's pull request and add its labels; it neither pushes nor merges) and `reconcile-completions` (mark `done`, with
one commit for each pushed to `origin/main`, a ticket that landed by a route marshal did not drive, from git and the
ticket tree alone). `promote`, `recover-spec` and `refresh-feed` are retired.

**Init** (`marshal init <slug>`) [AST:src/pyforge/marshal/cli/init.py:L303]: provisions the loop home of one project, a
worktree on the branch `loop/<slug>`, which it creates from the local `main` where there is none, with its own
active-project marker and links; a second run over a home that is as it should be writes nothing and exits 0.

**Preflight** (`marshal preflight <slug>`) [AST:src/pyforge/marshal/cli/init.py:L1251]: checks a loop home before a
launch (harness, multiplexer, adapter, verify commands), copies in the adapter's seed files where they are absent and
refuses on an adapter's first-run requirement until `--acknowledge ADAPTER` records it. It also applies the loop home's
token-economy kit and starts each declared MCP server for a handshake. `--check` runs the checks, writes nothing and
starts no server.

**Refresh** (`marshal refresh`) [SRC:src/pyforge/marshal/cli/refresh.py:L91]: for each attached loop home, or the one
`--project` names, reports how far it is behind `origin/<base>`, fast-forwards a clean tree and pushes the
`loop/<slug>` it moved; a dirty home is refused by name, and no push is forced.

**Teardown** (`marshal teardown <slug>`) [AST:src/pyforge/marshal/cli/init.py:L2124]: removes a loop home's worktree
and its local `loop/<slug>` branch. It refuses while the home, or a worktree nested in it, has uncommitted changes, or while
the branch holds work that is not on `main`. `--force` overrides the refusal. While `pyforge.marshal.preserve_refs` is
on, work that no preserve or archive tag and no remote-tracking ref holds refuses too, and `--force` then also needs
`--abandon KEY …` with exactly the names the refusal lists (`MRS-TEARDOWN-007`). A slug with no home and no
`loop/<slug>` branch is a clean no-op. A branch left without its home is still deleted, with `--force` even when it is
not merged. Read what the refusal lists before you force it: the branch is deleted.

**Retire** (`marshal retire`) [SRC:src/pyforge/marshal/cli/retire.py:L112]: for each attached loop home, or the one
`--project` names, lists the per-story branches its latest bmad-loop run left that are merged, checked out in no
worktree and `done` with a recorded commit. It is a dry run; `--execute` deletes the listed local branches. A
`loop/<slug>` branch is not a candidate: `teardown` removes that one.

**Gate** (`marshal gate evaluate`) [SRC:src/pyforge/marshal/cli/gate.py:L243]: composes the project's policy as
`marshal config` does, runs each of its verify commands and reports each result. `--scope-check` compares the changed
files with the declared surface. `--story KEY` also binds the file the build wrote to its proof, as a dispatch does,
and reports a review tier for the story: a file with no `risk`, as a build's result file is, is `standard`, and
`risk: low` on a change of at most three files is `low`, with a ceiling of one cycle
[SRC:src/pyforge/marshal/core/gate.py:L923-L986]. It is a report: no dispatch or landing reads it, and a dispatched
build reviews at its own `workflow.review` level. `--story` also writes the story's gate record, under the run's
directory or, with no run, under the loop home's `sessions/`; `MRS-GATE-017` says why none was written.
`--run RUN_ID` reads a recorded run.

**Land** (`marshal land <slug>`) [SRC:src/pyforge/marshal/cli/land.py:L206]: takes one project's wave from passed gates
to merged: it opens or updates the wave's pull request (it does not push the loop branch first), reads each required
check once, refuses on a red check or on a warning nobody acknowledged, and else merges it. It keeps the `loop/<slug>`
branch, also where the policy or `--retire-live-branch` asks to delete it (`MRS-LAND-012`)
[SRC:src/pyforge/marshal/cli/land.py:L362-L376]. After the merge it commits any deferred work it promotes in the root
checkout and does not push that commit, pushes the `done` marks of the wave's tickets to `origin/main`, and
fast-forwards the loop home where `landing_resync` is on, the merge strategy is `merge` and no run is live. A wave that
is merged already gets the same steps without a merge. It merges and pushes, so run it when asked.

**Watch** (`marshal watch`) [SRC:src/pyforge/marshal/cli/watch.py:L153]: what moved since the last look in one run
(`--project` with `--run`), one station (`--project`) or the fleet (`--fleet`), and when to look again. It writes no
file but its own cache under `.claude/data/marshal-run-watch/`; it also runs `git fetch origin`.

**Config** (`marshal config`) [SRC:src/pyforge/marshal/cli/config.py:L316]: composes marshal's defaults, the
project's policy file and each `--set KEY=VALUE` into the effective policy, and prints each key with the layer it came
from. `--materialize DIR` also writes it to a file; `--write-harness-policy` is parked (above).

**Adapters** (`marshal adapters …`) [SRC:src/pyforge/marshal/cli/adapters.py:L247]: the skill trees and the abilities
of the session harnesses. `sync` links each configured adapter's skill tree in a loop home to the canonical one, where
the repository does not track that tree, and removes a link it made before for a tree no configured adapter declares any
more; `conform` reports where one drifted, and `entry-files` where the cross-tool entry files disagree, both read-only;
`probe` records what one adapter supports on this machine; `smoke` drives one small story through an adapter in a
throwaway home, which runs that adapter's model session, and deletes that home and its branch after; `matrix` writes the
results of this host to `conformance/matrix/<hostname>.md` in the station's initiative folder; `models` asks each harness
for its live model list, reports each model that a policy or a harness profile names and that list does not hold, and
with `--write` writes the lists to a dated file under `model-lists/` in that folder. The slug `guild` writes in the
guild's initiative folder. For a slug that is neither a station's nor `guild`, `matrix` and `models --write` write no
file and end in an error, `MRS-MATRIX-002` and `MRS-MDL-004`. `models` refuses while the switch
`pyforge.marshal.model_list_refresh` is off.

**Upstream** (`marshal upstream`) [SRC:src/pyforge/marshal/cli/upstream.py:L44]: read-only. Lists each gap in
bmad-loop that marshal works around, the state of the fix upstream and the requirement the workaround serves, from
`upstream-register.json` in marshal's initiative folder. A gap whose fix has landed is the warning
`MRS-UPSTREAM-002`: its workaround can go. A register that is absent or unreadable is `MRS-UPSTREAM-001`, a warning
too. The register is edited by hand.

**Login** (`marshal login [persona]`) [SRC:src/pyforge/marshal/cli/login.py:L21]: writes a bearer token for calls to
the platform host to a file with mode 0600 and prints the file's path: `--bearer-file`, else
`$PYFORGE_IDP_BEARER_FILE`, else `~/.pyforge/idp-bearer`. With a persona it mints a local-dev token through
`src/platform`; with `--pkce --issuer URL` it signs in at an identity provider, takes no persona, opens a browser and
listens on a port of 127.0.0.1 until the answer comes or two minutes pass. A refusal exits 2.

**Benchmark** (`marshal benchmark compare`, `marshal benchmark structure-graph-dispatch`)
[SRC:src/pyforge/marshal/cli/benchmark.py:L35]: writes a comparison file from two runs that were recorded before
(`--off PATH`, `--on PATH`), or from measurements given as flags; it starts no session. When the two legs did not do
the same work the file is written as void with the warning `MRS-BENCH-004`. `--per-layer` needs `--layer-legs`
(`MRS-BENCH-005`).

**Preserve** (`marshal preserve tag|list|push|retire`) [SRC:src/pyforge/marshal/cli/preserve.py:L40]: keeps work that
is not merged in annotated tags under `refs/tags/preserve/`. `tag` snapshots a worktree into one local tag; `list`
shows the local tags and their state; `push` sends the tags it is given, or with `--pending` each local `preserve/` and
`archive/` tag `origin` does not have, to the remote after a content gate (`MRS-PRESERVE-002`, or `MRS-PRESERVE-003`
past a push cap); `retire` records a tag as done with in `docs/governance/preserve-retirements.yaml` and moves no tag.
Each of the four refuses with exit 2 while `pyforge.marshal.preserve_refs` is off. A push publishes the work, so run it
when asked.
