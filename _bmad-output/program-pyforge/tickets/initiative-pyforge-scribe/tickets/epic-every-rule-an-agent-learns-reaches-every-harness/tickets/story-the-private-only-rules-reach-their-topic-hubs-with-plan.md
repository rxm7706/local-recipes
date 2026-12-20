---
title: "46.1: the private-only rules reach their topic hubs with their enforcement tier, and the stale records are pruned"
type: chore
ticket: 1
created: '2026-12-19'
status: done
story: 46-1-the-private-only-rules-reach-their-topic-hubs-with-their
spec: spec-pyforge-scribe
difficulty: 'hard'
flag-exempt: docs-only   # team-memory records and one how-to page; no code path (roster list)
surface: [".claude/memory/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/deferred-work-ledger.md", "archive/.claude/memory/**", "docs/how-to/run-a-deferral-burn-down.md", "src/shared/packages/pyforge-scribe/tests/meta/data/team_memory_retired_names.toml", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md", "docs/foundry/capability-ledger.yaml", "docs/foundry/capability-id-map.yaml", "docs/reference/roadmap.md", "scripts/v6_planning_path_baseline.toml"]
context:
  - docs/dreams/pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/capabilities-pyforge-scribe/capabilities-pyforge-scribe.md
  - .claude/memory/README.md
  - .claude/memory/MEMORY.md
  - .claude/memory/hubs/project.md
  - archive/.claude/memory/project/operator-ruling-d4-of-2026-11-29-harness-parity-and-burn-dow.md
  - archive/.claude/memory/project/operator-ruling-d23-of-2026-11-29-harness-parity-and-burn-do.md
  - src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_index.py
  - src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_retired_names.py
warnings: []
---

<intent-contract>

## Intent

**Problem:** The 2026-12-19 audit read Claude Code's auto-memory on the lead's machine: 349 files (166 feedback, 168 project, 12 reference, 1 user), one folder every local-recipes worktree shares, seen by no other computer and no other harness. After duplicates across its four lanes are removed, about 70 live, reusable rules exist only there: the coordination rules of the day, the operator's standing delegations, absolute paths for destructive commands, stopping only one's own processes, the harness and landing traps, and the rulings that live privately (the preflight working rules (cn) to (cq), no Gemini pull-request reviews, the subagent model routing). One note alone holds 20 atlas captures meant for team memory since 2026-10-19, 9 of them shared nowhere. In team memory, 15 of 345 records cite a repository path that no longer exists and two name a retired artifact. Rulings D4 and D23 ("Opus plans and Fable reviews") contradict the routing of 2026-12-12 that ruling (eo) adopts, and `docs/how-to/run-a-deferral-burn-down.md:116-118` accepts a commit SHA in a resolution line, which ruling (ep) rules out.

**Approach:** Operator rulings 2026-12-19 (ek), principles P2 and P3, (eo) and (ep). The lead hands the builder the location of the audit's classification tables in the build brief; no repository file names it. Work from a scratch copy of the private notes and write nothing back to them. In order, the atlas captures first: re-verify each rule against today's tree (a rule the tree now contradicts is not promoted, and the Result says why); word it for every harness, one rule per record, with no home-directory path and no Claude-only mechanism, and a `--description` of at most 120 characters that states the rule; end its text with one line, `Enforcement: <tier> — <enforcer>`, the tier `detector` (naming the registered detector or test), `hook` (naming the `session_denials` row) or `prose`; and write it with `pixi run --frozen -e pyforge-guild scribe capture --type <type> --hub <topic> --description "<rule>" --text "<text>"`. The coordination rules (pre-assigned ids; no further sessions; a session asks its own questions; the lead never re-asks a question a session put, never relays an answer as a ruling, and checks linked sessions before acting on a blocker; background-agent notifications; forks; a rejected tool call; outside services) go under a new topic hub, `orchestration`, added by hand with its `MEMORY.md` line as the README says. A private ruling or delegation becomes a `project` record quoting the ruling by its label, never the lead's reading as the operator's words. Ruling (eo) becomes one dated project record naming D4 and D23 as superseded, and the D4 and D23 records move to the archive with their hub lines, as superseded rulings. Ruling (ep): the how-to's resolution table and its re-cite step name path:line only, and the page says a `fixed:` line goes in the fix commit itself. Each stale record the audit named is corrected by a new capture, the old one archived, or archived alone.

Ledger key: `46-1-the-private-only-rules-reach-their-topic-hubs-with-their`. Type / Effort / Deps: chore / hard / none. Lane group: promote-and-prune.

### Living CAP citations

- SCRIBE-CAP-39 (this Story builds it).
- SCRIBE-CAP-36 (the two-tier index each new record joins).
- SCRIBE-CAP-38 (the retired-names rule the corrected records meet).

## Boundaries & Constraints

**Always:**
- Write each new test first and run it red against the unchanged tree; record the command and its exit code in the plan's Result.
- Read every verdict from its exit code, never through a pipe.
- Work in the Story's own worktree, and run `scribe capture` from it, never from the primary checkout; commit with `git -C <worktree> commit`, a plain-English subject and no attribution line.
- Pass `--description` and `--hub` to every capture.
- Quote an operator ruling by its label and its words; write the lead's reading as the lead's.

**Never:**
- Never run a bare `spec_surface_check.py --write-baseline`, a full `pr-preflight` while another runs on the machine, or `tickets.py mark ... built|done`.
- Never write a home-directory path, or the name of a file in an agent's private memory, into a repository file.
- Never edit a dated Dream entry, a memlog line already written, or a plan at `done`; never hand-edit `MEMORY.md` except to add a new hub's line.
- Never promote a landing receipt, a "traps met" episode or spent in-flight state.
- Never write to, stub or prune the operator's private notes.

## Acceptance Criteria

1. The Result's table lists every private-only rule of the audit's four lanes with the path of its new record, or the reason it stays private (personal, contradicted by the tree, spent, or held by a check or a governed document).
2. Each record the Story adds has exactly one `Enforcement:` line whose tier is `detector`, `hook` or `prose`; a check over the added paths (`git diff --name-only --diff-filter=A origin/main...HEAD -- .claude/memory ':!.claude/memory/hubs'`, since a hub, the new `orchestration` hub included, is an index and carries no `Enforcement:` line), written in the Result, exits 0.
3. Each added record is linked from exactly one hub, a topic hub unless none fits; `test_team_memory_index.py` passes (the index within 60 lines, each hub within 200).
4. Each of the 20 atlas captures has a record or a stated reason.
5. The (eo) record exists under `project/`; `git grep -n 'Fable reviews' -- .claude/memory/hubs` prints nothing.
6. `docs/how-to/run-a-deferral-burn-down.md` admits no commit SHA as a resolution citation, and says a `fixed:` line goes in the fix commit; `docs-currency-check` exits 0.
7. Each stale record the audit named is corrected or archived, listed in the Result; `test_team_memory_retired_names.py` passes.
8. No added or changed file names a home-directory path or a file of an agent's private memory.
9. Scribe's two suites and `test_instruction_surface_parity.py` exit 0.
10. SCRIBE-CAP-39's capability-ledger row is written by `pyforge steward cutover plan --append`, and its id-map row by the fold script's `--append-row` once that writer is on the integration branch; `capability-ledger-check` exits 0 with no warning for SCRIBE-CAP-39.

</intent-contract>

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-scribe pyforge-scribe-test` -- expected: exit 0
- `pixi run --frozen -e pyforge-scribe pyforge-scribe-live-test` -- expected: exit 0
- `pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_index.py src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_retired_names.py -q` -- expected: exit 0
- `pixi run --frozen -e pyforge-guild docs-currency-check` -- expected: exit 0

**Manual checks:**
- The lead reads the Result's table against the audit before the Story moves to `in-review`.
- `spec-surface-check` exits 0 after the scoped stamps the touched surfaces need.

## Result

Built 2026-12-19 on the lane branch `sr-46-1-promote`, cut from the integration branch `shared-rules-2026-12-19` at
`4588ba15bb`. The source is the 2026-12-19 audit's four lanes and their classification tables, read with a scratch copy of
the private notes; nothing was written back to them. Every rule promoted was re-read against today's tree first (each
record's text names the file or code it rests on); a rule the tree now contradicts, or one only a check or a governed
document should hold, is listed with that reason instead.

### What changed

- **64 records added** under `.claude/memory/`, each with exactly one `Enforcement:` line: 55 promoted rules (the (eo)
  ruling, 16 coordination rules in the new `orchestration` hub, 38 in topic hubs) and 9 stale records recaptured under a
  new name. A new topic hub, `hubs/orchestration.md`, with its one `MEMORY.md` line.
- **Ruling (eo):** `.claude/memory/project/operator-ruling-eo-of-2026-12-19-subagent-models-are-routed.md` names D4 and
  D23 as superseded; both records and their hub lines moved to `archive/.claude/memory/project/`.
- **Ruling (ep):** `docs/how-to/run-a-deferral-burn-down.md` § 3 and § 4: the verdict table and every re-cite step cite
  path:line only, and the page says a `fixed:` line goes in the fix commit itself; re-read whole, `verified:` 2026-12-19.
  Doctor's surface is reconciled by a scoped stamp (`--spec doctor/pyforge-doctor --accept` the page). After the review
  (L1), the page also says the ruling is policy ahead of the code, since doctor's `deferred-work` and `hunk-survival`
  sources still accept a SHA, and doctor's deferred-work ledger has the open row DW-doctor-ep-2026-12-19-1 to bring them in
  line; the roadmap is regenerated for the new open row, and a second scoped stamp reconciles the page.
- **Stale records:** 18 corrected, each old text archived under `archive/.claude/memory/`, 1 kept (table 4).
  `scripts/v6_planning_path_baseline.toml` loses the six `[lane.scribe]` entries whose records no longer name a v6 path
  (the file's own rule: each lane removes its own entries). That file is outside this plan's `surface:` list.
- **AC10 is the lead's:** SCRIBE-CAP-39's capability-ledger and id-map rows wait for the `--append-row` writer (PR #2566);
  until then `capability-ledger-check` reports SCRIBE-CAP-39 with the other 13 new capabilities.

### Red, then green

Each check was run first against the unchanged tree (`4588ba15bb`), then on the branch.

| AC | Command | Red (unchanged tree) | Green (branch) |
| --- | --- | --- | --- |
| 2 | each path piped to a check that counts `^Enforcement: (detector\|hook\|prose) — .+` lines (exactly one, and no other `Enforcement:` line) | over all 348 existing records: exit 1 (none carries the line) | over `git diff --name-only --diff-filter=A origin/main...HEAD -- .claude/memory ':!.claude/memory/hubs'`: 55 records, exit 0; with `--no-renames` (the 9 recaptures read as renames otherwise): 64, exit 0; adding the same-path corrections (9, and the prove-rows record of the review's M2): 74, exit 0 |
| 5 | `git grep -n 'Fable reviews' -- .claude/memory/hubs` | prints the D23 line, exit 0 | prints nothing, exit 1 |
| 6 | ``grep -nE '^\| `(fixed\|already fixed\|obsolete):`.*SHA'`` on the how-to | three rows, exit 0 | no row, exit 1 |
| 6 | ``grep -c 'A `fixed:` line goes in the fix commit itself'`` on the how-to | 0, exit 1 | 1, exit 0 |
| 7 | a scan for backticked repository paths in records that do not exist | 15 records | 1 record, the one kept (table 4) |
| 3, 7 | `pytest test_team_memory_index.py test_team_memory_retired_names.py` | 77 passed, exit 0 (the tree's own state) | 77 passed, exit 0 |
| 8 | the branch's added lines (`git diff 4588ba15bb..HEAD -- . ':!archive'`) matched for a home-directory prefix (the home root, a tilde or the HOME variable), a private-notes folder or a private note's name | the same pattern finds 5 lines in the conda-forge-expert skill (doctor Story 86.2's) | 0 lines |

Two changed files already named a home location, both folders, not files, and neither added here: the pixi-envs hub line of
an existing record (a user bin folder) and the how-to's default preflight scratch folder. Doctor Story 86.2's rule reads a
location named as a location as no citation.

This Story adds no test: its checks are the commands above.


### Table 1: every private-only rule of the audit's four lanes (AC1)

Row ids are the audit's: `a#n` and `b#n` are rows of the two feedback lanes' file tables, `a-T2.n` a row of the first
lane's table of grouped files, `c-A.n` a file row and `c-Bnn` an embedded rule of the project-and-reference lane, `d-…`
the other-private lane's ids. A record is named by its repository path. "Held by" names the check or
governed document that already holds the rule; "spent" means the tree no longer has what the rule is about;
"contradicted" means today's tree says otherwise; "personal" means a person's or one machine's setting, not a repository
rule.

| Audit row | The rule | Its record, or why it stays private |
| --- | --- | --- |
| a#5 | After a rejected tool call, stop and re-list the options | `.claude/memory/feedback/after-the-operator-rejects-a-tool-call-or-denies-a-permissio.md` |
| a#9 | A fork cannot run a skill that must start subagents | `.claude/memory/feedback/a-delegate-that-inherits-the-parent-s-whole-context-a-fork-c.md` |
| a#10 | Loop operations (grouped: escalation, blind spots, delegations) | split: see a-T2.1 and a-T2.2; the escalation half is held by `.claude/memory/feedback/recover-a-loop-escalation-at-most-once-per-story.md`; its index line's 'run bmad-switch' is contradicted (the script is gone) |
| a#36 | Review a dispatched branch and measure before re-landing | held by `.claude/memory/feedback/after-marshal-factory-dispatch-a-verified-run-and-a-story-sp.md` |
| a#59 | A late follow-up review commits after the merge | `.claude/memory/feedback/after-a-bmad-loop-story-lands-sweep-the-dispatch-branches-an.md` |
| a#61 | A fork follows the parent's mandate over its brief | `.claude/memory/feedback/a-delegate-that-inherits-the-parent-s-whole-context-a-fork-c.md` |
| a#63 | Run a full preflight as its own systemd unit | held by `.claude/memory/feedback/a-full-pr-preflight-run-as-its-own-systemd-run-user-collect.md`; the 10 GB vdb OOM cause was fixed by doctor Story 80.1 |
| a#65 | GitHub Actions API quirks (dynamic workflows, run timing) | stays private: not re-verifiable from the tree (GitHub API behaviour seen once in an external audit); its third item is one harness's classifier (personal) |
| a#72 | Host reboot recovery checklist | `.claude/memory/feedback/after-a-host-reboot-run-a-short-checklist-before-trusting-an.md` |
| a#74 | One desktop app's guard refuses text containing 'git' | stays private, personal: one app's isolated-session guard, met by no other harness |
| a#75 | Landing traps of 2026-10-08 (grouped) | split: see a-T2.33, a-T2.34 and the residue table below; twelve items were already team records |
| a#76 | The lead owns ids and questions across sessions | `.claude/memory/feedback/a-brief-pre-assigns-every-id-the-session-it-starts-may-mint.md`; `.claude/memory/feedback/a-session-or-subagent-that-another-session-started-starts-no.md`; `.claude/memory/feedback/a-session-asks-the-operator-its-own-blocking-questions-in-it.md`; `.claude/memory/feedback/the-lead-never-puts-to-the-operator-a-question-that-a-sessio.md`; `.claude/memory/feedback/an-answer-one-session-got-from-the-operator-is-never-relayed.md`; `.claude/memory/feedback/before-acting-on-a-blocker-a-session-reports-check-the-other.md` |
| a#79 | A fork merged its PR despite 'commit locally' | `.claude/memory/feedback/a-delegate-that-inherits-the-parent-s-whole-context-a-fork-c.md` |
| a-T2.1 | Standing loop-landing delegation and operator-reserved acts | `.claude/memory/project/delegation-the-operator-approved-on-2026-08-09-for-bmad-loop.md` (the escalation half: `.claude/memory/feedback/recover-a-loop-escalation-at-most-once-per-story.md`) |
| a-T2.2 | Loop blind spots: prompt stall, caps, damping, timeout kill | `.claude/memory/feedback/never-answer-a-harness-s-billing-credit-or-usage-limit-promp.md` (billing prompts); the prompt stall is held by the runtime detector loop_stall_check (`scripts/loop_stall_check.py`); the token-cap, damping and timeout-kill parts stay private, not re-verified against bmad-loop's engine |
| a-T2.8 | Audit a dependency closure before submitting recipes | stays private: recipe knowledge belongs in the conda-forge-expert skill, whose G58 holds the per-package lookup; a skill change (a CFE retro) is outside this Story's surface, the lead's call |
| a-T2.27 | git cherry misreads squash-merged branches | spent: this repository never squash-merges (hook gh-pr-merge-squash; squash is off) |
| a-T2.33 | environment.yaml captured pixi's stderr | `.claude/memory/feedback/regenerate-environment-yaml-with-the-exporter-s-stderr-dropp.md` |
| a-T2.34 | Landing-trap residue (items 6, 7, 9, 10, 13, 17, 29, 31, 37, 38, 39) | see the residue table below |
| b#4 | Merge your own green PR: residual (monitor, heal-only deltas, push form) | stays private: the PR monitor is one harness's tool (personal); auto-merge off is held by `.claude/memory/feedback/read-the-checks-then-merge-auto-merge-is-off.md`; 'heal-only deltas merge without a CI re-run' is contradicted by the merge bar, which wants a preflight-full receipt on each head (rulings D3, D20) |
| b#6 | A mutation lens mutates a scratch copy | `.claude/memory/feedback/a-verification-gap-mutation-lens-mutates-code-only-in-a-scra.md` |
| b#8 | Run no ref-moving git command in a shared checkout | `.claude/memory/feedback/before-any-git-command-in-a-checkout-another-session-shares.md` |
| b#12 | No courtesy preambles in PR comments | stays private, personal: the operator's style; the attribution half is hook-held (git-commit-guardrail, the commit-msg hook) |
| b#14 | No Gemini pull-request reviews (2026-07-17) | `.claude/memory/project/operator-ruling-of-2026-07-17-in-the-operator-s-words-no-mor.md` |
| b#21 | At most two concurrent dispatch drains | `.claude/memory/feedback/run-one-marshal-dispatch-drain-at-a-time-two-at-most-never-t.md` |
| b#26 | pixi run waits while another worktree solves | `.claude/memory/feedback/while-one-worktree-runs-pixi-lock-or-pixi-install-pixi-run-i.md` |
| b#33 | Prefer quick-dev over the loop for one story | contradicted: AGENTS.md's measured front door is marshal dispatch or spin, and the named skills are gone |
| b#34 | Preflight churn working rules (cn) to (cq) | `.claude/memory/project/four-working-rules-for-every-change-from-the-churn-analysis.md` |
| b#43 | Resolve every Gemini review thread | contradicted by the later ruling of 2026-07-17, now `.claude/memory/project/operator-ruling-of-2026-07-17-in-the-operator-s-words-no-mor.md` |
| b#46 | Return to main after a merge: residual | held: hand deletion of a worktree's .pixi is hand-rolled cleanup (`.claude/memory/feedback/never-hand-roll-worktree-or-branch-cleanup.md`); a merged remote branch's deletion is governed by `.claude/memory/feedback/the-session-hook-refuses-git-push-origin-delete-branch-for-a.md`; the worktree-exit steps are one harness's (personal) |
| b#48 | Route subagent models by cost; never Fable | `.claude/memory/project/operator-ruling-eo-of-2026-12-19-subagent-models-are-routed.md` |
| b#51 | Destructive commands on absolute paths only | `.claude/memory/feedback/run-a-destructive-command-rm-mv-tar-x-find-delete-xargs-rm-o.md` |
| b#54 | One story per background agent | `.claude/memory/feedback/give-a-background-agent-one-story-and-land-it-before-the-nex.md` |
| b#55 | Taking a side of a baseline conflict drops stamps | `.claude/memory/feedback/resolving-a-conflict-in-scripts-spec-surface-baseline-json-w.md` |
| b#56 | Default skill routing for vague requests | contradicted: it names skills the v7 install removed and a retired launcher |
| b#60 | Sync specs that share atlas facts | spent: the docs/specs tier is retired |
| b#65 | Briefs: shell and file tools only; tmpfs inode budget | `.claude/memory/feedback/a-subagent-brief-allows-shell-and-file-tools-only-and-bars-e.md`; `.claude/memory/feedback/keep-repository-clones-and-worktrees-off-a-tmpfs-tmp-a-clone.md` |
| b#66 | Subagent PR merges need the operator | spent: settled 2026-09-29 by a permission rule; the generic half is `.claude/memory/feedback/after-the-operator-rejects-a-tool-call-or-denies-a-permissio.md` |
| b#67 | A bmad-suite member's conda name carries bmad- | `.claude/memory/feedback/a-bmad-suite-member-s-conda-package-name-is-bmad-the-upstrea.md` |
| b#71 | Do not send keys into a loop pane unasked | stays private, personal: one harness's classifier behaviour |
| b#80 | Ask for a screenshot of UI work | stays private, personal: working style |
| c-A.6 | Twenty unlanded atlas team-memory captures | see the atlas table below (AC4) |
| c-A.115 | How the operator's profile lists are refreshed | stays private, personal |
| c-A.173 | Entering a sibling worktree always prompts | stays private, personal: one harness's permission quirk and one machine's hook |
| c-A.175 | Where each harness's live model list comes from | stays private, personal: reference for the operator's dispatch tooling, not shown shipped (marshal Epic 84) |
| c-A.178 | Trial a lock change read-only (method) | `.claude/memory/feedback/to-run-tests-against-a-trial-pixi-toml-or-pixi-lock-without.md` |
| c-A.182 | The operator owns two GitHub organisations | stays private, personal: a fact about the operator's accounts, not a repository rule |
| c-B01 | Reading a running agent's output can dump its transcript | stays private, personal: one harness's tool behaviour |
| c-B02 | A stop notice is not a final report | `.claude/memory/feedback/a-background-agent-s-stop-notice-is-not-its-final-report-the.md` |
| c-B06 | Chain merge and finalize with &&, never ; | `.claude/memory/feedback/chain-gh-pr-merge-and-the-landing-s-finalize-step-with-never.md` |
| c-B13 | A system python3 rejects the repo's 3.14 syntax | `.claude/memory/feedback/run-the-repository-s-python-through-its-pixi-environment-pix.md` |
| c-B14 | Never wrap a landing dispatch in a short timeout | `.claude/memory/feedback/a-land-only-marshal-dispatch-blocks-while-it-waits-for-the-p.md` |
| c-B16 | scribe capture writes into the checkout it runs in | `.claude/memory/feedback/run-scribe-capture-from-your-own-worktree-and-land-its-recor.md` |
| c-B17 | Cursor campaigns serialise on surface overlap | stays private: it describes marshal's own scheduling, no rule to follow |
| c-B19 | Never prune checkpoint tags | held by the hook unreachable-ref-deletion (a tag whose tip is not on main and no preserve or archive tag holds is refused) |
| c-B20 | The loop cannot see a session blocked on a prompt | held by the runtime detector loop_stall_check (`scripts/loop_stall_check.py`) |
| c-B23 | info/exclude hides new files under .claude | spent: the repository's info/exclude holds neither path on 2026-12-19 |
| c-B24 | The board's git source cannot show a withdrawal | spent: the board generator retired (retired-console-check refuses its return) |
| c-B27 | Check a Spec folder's surface before archiving it | spent: the v7 move retired v6 Spec folders |
| c-B31 | A refused scoped stamp prints 'baseline untouched' | contradicted: a refused stamp now exits 1 (`scripts/spec_surface_check.py`, main), and AGENTS.md reads every verdict from its exit code |
| c-B36 | Kedro APIDataset load is GET only | held by code: atlas's basilisk dataset says it where it does it (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/basilisk.py`) |
| c-B40 | Never time a token-expanding command with time -v | `.claude/memory/feedback/never-wrap-a-command-whose-arguments-expand-a-token-in-usr-b.md` |
| c-B44 | Test save then load for a marker-writing dataset | `.claude/memory/feedback/test-a-dataset-whose-save-writes-a-marker-a-staleness-reason.md` |
| c-B45 | Read wchan before killing a run that looks hung | `.claude/memory/feedback/before-killing-a-process-that-looks-hung-read-proc-pid-task.md` |
| c-B46 | Env python alone leaves the env's CLIs off PATH | `.claude/memory/feedback/run-a-station-s-tests-through-pixi-run-or-with-the-environme.md` |
| c-B48 | spec-surface can pass with a co-governor unreconciled | held by AGENTS.md's Pre-PR checklist item 5 (a reconcile line on each governing initiative's memlog); the detector gap is not re-verified against v7's per-Spec baseline entries, a doctor enforce-detector candidate for the lead |
| c-B52 | Symlink, never copy, packages into a lock trial | `.claude/memory/feedback/to-run-tests-against-a-trial-pixi-toml-or-pixi-lock-without.md` |
| c-B56 | Token-economy layers; one launch at a time; headroom | stays private: Claude-only mechanisms (headroom, the desktop app, its sign-in refresh), whose home is CLAUDE.md's interactive session path, outside this Story's surface |
| c-B61 | Persist a multi-agent pass's decisions; apply serially | `.claude/memory/feedback/a-pass-that-runs-several-agents-and-collects-operator-decisi.md` |
| c-B65 | CI's depth-2 checkout has no origin/main | `.claude/memory/feedback/ci-checks-a-pull-request-out-as-its-merge-commit-at-fetch-de.md` |
| c-B68 | Open questions in frontmatter; the map stamp | spent: ruling (cp) dropped the map stamp, and the v6 Spec frontmatter retired |
| c-B73 | kedro-dagster breaks on a param named 'keys' | stays private: one library quirk inside atlas, not re-verified |
| c-B75 | Never re-run the epic-creation step on a mature project | spent: the v6 skill and epics.md retired |
| c-B76 | bmad_loop.policy.load needs a file path | stays private: bmad-loop internals, not re-verified |
| c-B78 | Parallel landings race on generated data.js | spent: data.js retired (retired-console-check refuses its return) |
| d-A03 | No gh api DELETE on this repository | `.claude/memory/feedback/never-delete-an-object-of-this-repository-through-gh-api-x-d.md` |
| d-A04 | No destructive kubectl writes in platform namespaces | `.claude/memory/feedback/never-run-a-destructive-kubectl-write-delete-scale-patch-aga.md` |
| d-A05 | Name secret files; never print their values | `.claude/memory/feedback/the-gitignored-files-env-env-github-secrets-private-and-reci.md` |
| d-A06 | Auto-mode environment text (stale facts) | stays private, personal: one machine's classifier setting |
| d-A08 | Model, effort and display settings | stays private, personal |
| d-A10 | Terse-output plugin hooks | stays private, personal |
| d-A11 | Enabled plugins and marketplaces | stays private, personal |
| d-A13 | Account-synced skills and plugin blocklist | stays private, personal: reference, no rule |
| d-A14 | No user-level instruction file exists | stays private, personal: a finding, no rule |
| d-B02 | Local allows of pkill -f by pattern | stays private, personal: a local settings entry, contradicted by `.claude/memory/feedback/stop-only-the-processes-you-started-by-the-exact-pid-you-rec.md` |
| d-B03 | Local allow of the retired launcher | spent: the launcher is gone |
| d-B04 | Local read allow over the home folder | stays private, personal: a local settings entry |
| d-B06 | Exclusions for a bulk pixi upgrade | stays private: a dated per-machine allow entry, not re-verifiable item by item; the pins live in pixi.toml under pin-policy-check |
| d-B07 | Research prompts in a local private folder | stays private, personal |
| d-C03 | Cursor privacy mode | stays private, personal |
| d-C04 | Cursor user rules are empty | stays private, personal: a finding, no rule |
| d-C05 | Codex prefix allow rules | stays private, personal |
| d-C09 | Other harnesses' instruction files are empty | stays private, personal: a finding, no rule |
| d-C10 | Per-user Cursor plans | spent: written before the v7 move |
| d-C11 | Other harnesses' credential files | stays private, personal |
| d-C12 | Draft 'how we operate' text (BMAD v6.8) | spent: it describes BMAD v6.8 |
| d-D02 | Adapter probe cache | stays private, personal: machine state |
| d-E01 | No MCP tool in a subagent brief | `.claude/memory/feedback/a-subagent-brief-allows-shell-and-file-tools-only-and-bars-e.md` |
| d-E02 | tmpfs /tmp inode budget for clones | `.claude/memory/feedback/keep-repository-clones-and-worktrees-off-a-tmpfs-tmp-a-clone.md` |
| d-E05 | Stop only processes you started | `.claude/memory/feedback/stop-only-the-processes-you-started-by-the-exact-pid-you-rec.md` |
| d-E10 | No commit subject starting 'Story N.M' | `.claude/memory/feedback/never-begin-a-commit-subject-with-story-and-a-story-number-s.md` |
| d-E11 | Stage by path; never git add -A | `.claude/memory/feedback/stage-and-commit-by-explicit-path-git-add-paths-git-commit-p.md` |
| d-E13 | Commit cadence of a lane | stays private, personal: one effort's cadence |
| d-E17 | Never delete, skip or loosen a test to pass | `.claude/memory/feedback/never-delete-skip-xfail-loosen-to-nothing-or-baseline-withou.md` |
| d-E20 | Model routing for subagents | `.claude/memory/project/operator-ruling-eo-of-2026-12-19-subagent-models-are-routed.md` |
| d-E23 | Timing tests go red under load | `.claude/memory/feedback/a-timing-test-that-goes-red-while-the-machine-is-loaded-is-r.md` |
| d-E24 | A stray pytest-of file breaks the promote race test | stays private: not re-verified, no test by that name and no stray file on 2026-12-19; a leaking test is a bug for a Story, not a rule |
| d-E25 | pixi run blocks while another worktree solves | `.claude/memory/feedback/while-one-worktree-runs-pixi-lock-or-pixi-install-pixi-run-i.md` |
| d-E26 | Run docs-currency under pixi run | stays private: not re-verified, docs-currency's source does no PATH lookup that was found; its pixi task docs-currency-check is the form every brief uses; the PATH mechanism is `.claude/memory/feedback/run-a-station-s-tests-through-pixi-run-or-with-the-environme.md` |
| d-E27 | Git-history tests skip in a shallow clone | `.claude/memory/feedback/ci-checks-a-pull-request-out-as-its-merge-commit-at-fetch-de.md` |
| d-E28 | A machine failure is not a code fix | `.claude/memory/feedback/a-failure-that-comes-from-the-machine-a-service-not-started.md` |
| d-E30 | DO_NOT_TRACK=1 on every agent command | `.claude/memory/feedback/run-agent-commands-with-do-not-track-1-set-so-every-tool-tha.md` |
| d-E31 | Never name the retired launcher | spent: the launcher and its denial row are gone (`.claude/memory/project/2026-12-16-open-operator-ask-decide-later-the-session-hook-d.md`) |
| d-E34 | Planning edits through anchored scripts | `.claude/memory/feedback/edit-planning-text-plans-tickets-ledgers-dream-addenda-with.md` |
| d-E37 | The lead's decision is never the operator's words | `.claude/memory/feedback/a-decision-of-the-lead-session-is-never-written-as-the-opera.md` |
| d-E39 | Companion-format near-misses lose text | `.claude/memory/feedback/in-an-initiative-s-capabilities-companion-keep-each-capabili.md` |
| d-E57 | Nothing to outside services; no other harness session | `.claude/memory/feedback/nothing-about-this-repository-goes-to-an-outside-service-and.md` |
| d-E60 | Accept a mechanical rewrite by sampling tokens | `.claude/memory/feedback/accept-a-fold-a-renumbering-or-any-mechanical-rewrite-by-rea.md` |
| d-E61 | cited_as forms versus dated_forms in the id map | held by a governed document: the id map's own head comment (`docs/foundry/capability-id-map.yaml`, the dated_forms key) |
| d-E62 | Two lanes on one function land through one session | `.claude/memory/feedback/when-two-lanes-rewrite-the-same-function-land-them-through-o.md` |
| d-E66 | Resume prompt of 2026-12-17 | spent |
| d-E67 | Chat style | stays private, personal |
| d-E71 | Review token budget | stays private, personal |

### Table 2: the 20 pending atlas captures (AC4)

| Capture | The rule | Its record, or why not |
| --- | --- | --- |
| 1 | A refused scoped stamp prints 'baseline untouched' | contradicted: a refused stamp exits 1 (row c-B31) |
| 2 | An exception root needs PyforgeError as a base | held by the test `src/shared/packages/pyforge-core/tests/meta/test_exception_root_sole_ownership.py` |
| 3 | Qualify a cross-project AD citation | held by the detector ad_citation_check, which reds a bare AD citation that resolves in no project it names |
| 4 | A merge can drop a shared trailing ledger line | held by `.claude/memory/feedback/resolve-a-deferred-work-ledger-conflict-then-check-statuses.md` |
| 5 | The ledger sync re-adds a story key from a worktree | spent: it governs the ledger sync and the Tier-3 feed the v7 move retires (retired names) |
| 6 | Kedro APIDataset load is GET only | held by code (row c-B36) |
| 7 | flag-gate-check reds a feature spec with no flag block | held by the detector flag_gate_check |
| 8 | A new story id needs the TEA matrix regenerated | held by the detector tea_playwright_check and `.claude/memory/feedback/regenerate-the-tea-matrix-after-each-story-edit.md` |
| 9 | Atlas advisories need a token; the switch's limits (ruling 2026-10-18) | held by the pyforge-atlas skill's PYFORGE_ATLAS_CREDENTIALED gotcha and CLAUDE.md's skill block |
| 10 | The atlas credentials file is a placeholder | spent: in-flight state, tracked as atlas's DW-atlas-35-1-1 |
| 11 | Never time a token-expanding command; credentialed config outside the package | `.claude/memory/feedback/never-wrap-a-command-whose-arguments-expand-a-token-in-usr-b.md` |
| 12 | pr-preflight stops at the first red lane | held by `.claude/memory/feedback/pre-run-slow-to-find-lanes-before-a-full-preflight.md` |
| 13 | A steward workspace may lack the Tier-3 backlink | held by `.claude/memory/feedback/copy-tier-3-feeds-between-worktree-and-primary-by-exact-key.md` |
| 14 | crates.io refuses python-requests' User-Agent | held by code: atlas's `vcs_sources.USER_AGENT` names atlas on every registry request |
| 15 | Test save then load for a marker-writing dataset | `.claude/memory/feedback/test-a-dataset-whose-save-writes-a-marker-a-staleness-reason.md` |
| 16 | Read wchan before killing a run that looks hung | `.claude/memory/feedback/before-killing-a-process-that-looks-hung-read-proc-pid-task.md` |
| 17 | Env python alone leaves the env's CLIs off PATH | `.claude/memory/feedback/run-a-station-s-tests-through-pixi-run-or-with-the-environme.md` |
| 18 | flag-gate judges the two-state test only at done | held by the detector flag_gate_check, `.claude/memory/feedback/write-a-flag-key-literally-in-its-two-state-test.md` and `.claude/memory/feedback/a-story-spec-that-carries-a-flag-block-must-name-its-test-fi.md` |
| 19 | spec-surface can pass with a co-governor unreconciled | held by AGENTS.md's Pre-PR checklist item 5 (row c-B48) |
| 20 | conda-smithy lint makes four network reads | held by the conda-forge-expert skill and its test stub (`.agents/skills/conda-forge-expert/tests/_smithy_maintainer_stub.py`); its testing lesson is `.claude/memory/feedback/prove-a-test-or-a-lint-step-is-network-independent-by-runnin.md` |

### Table 3: the landing-trap residue (row a-T2.34)

| Item | The trap | Its record, or why not |
| --- | --- | --- |
| 6 | One-live-story counts only the coding session | stays private: marshal's in-flight guard, not re-verified |
| 7 | Doctor's speed test fails under load | `.claude/memory/feedback/a-timing-test-that-goes-red-while-the-machine-is-loaded-is-r.md` |
| 9 | A watcher misses failures that predate its start | personal: a scratch watcher script |
| 10 | Subagents cannot commit in a dispatch worktree | contradicted: git -C <worktree> commit is the sanctioned form (`.claude/memory/feedback/commit-in-a-worktree-with-git-dash-c.md`) |
| 13 | A path-filtered lane lets a doc move break main | held by `.claude/memory/feedback/a-station-test-that-names-a-tracked-path-in-a-string-constan.md` |
| 17 | cfe_rebuild_guard_check flakes on an all-digit SHA | spent: fixed in code (`scripts/cfe_rebuild_guard_check.py`, `_amendment_sha_tokens` reads int scalars) |
| 29 | A killed fix turn holds platform-ci-local's lock | spent: fixed by steward Stories 63.7 and 125.1 (only the script's shell holds the flock) |
| 31 | A child pytest inherits the preflight's basetemp | held by `.claude/memory/feedback/a-test-that-starts-its-own-pytest-in-a-subprocess-must-drop.md` |
| 37 | platform-ci-local falls back to another env's python | held by `.claude/memory/feedback/pixi-env-repair-needs-env-dir-delete.md` |
| 38 | Removing dispatch worktrees crashes later launches | stays private: marshal's handling of a missing worktree, not re-verified; a fix belongs in a marshal Story |
| 39 | Archiving a Dream reds doctor's README-count test | held by the test `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_chain_dreams_hygiene.py` (now pinned at 0) and AGENTS.md's Pre-PR checklist item 8 |


### Table 4: the stale records (AC7)

The audit named 15 records citing a repository path that no longer exists, 2 naming a retired artifact, rulings D4 and
D23, a record citing the wrong line, and an open ask its subject has since closed. Each old text is under
`archive/.claude/memory/`.

| Record (before) | What was stale | Now |
| --- | --- | --- |
| `feedback/a-ci-job-that-runs-on-the-push-to-main-and-never-on-a-pull-r` | two steward tests by package-relative path | corrected, same path: full paths |
| `feedback/a-default-argument-bound-to-a-module-constant-def-f-path-mod` | a gitignored data file as a path | corrected, same path: named, not cited |
| `feedback/a-retro-cfe-minor-bump-of-the-conda-forge-expert-skill-trips` | the sync runbook's v6 path, in its How to apply | corrected, same path: `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/SYNC-RUNBOOK.md` |
| `feedback/an-ancestor-branch-can-hold-files-main-lacks` | a script removed on purpose, cited by path | corrected: `feedback/git-merge-base-is-ancestor-branch-origin-main-proves-the-bra.md` |
| `feedback/check-main-with-the-detectors-after-each-landing` | a v6 README path | corrected: `feedback/a-landing-can-leave-main-red-in-a-way-its-own-checks-did-not.md` |
| `feedback/cogovernor-stamp-drifts-inflight-dispatch` | a folded Spec's v6 memlog path | corrected: `feedback/a-scoped-spec-surface-stamp-on-main-re-records-that-spec-s-f.md` |
| `feedback/depth-shift-applies-only-across-the-moved-boundary` | package-relative and placeholder test paths | corrected: `feedback/moving-files-one-directory-deeper-does-not-mean-every-path-f.md` |
| `feedback/flag-gate-verification-paths-repo-root` | a package-relative example path, and "only a `done` spec is judged" | corrected: `feedback/a-story-spec-that-carries-a-flag-block-must-name-its-test-fi.md`, a `built` or `done` story is judged (review M1) |
| `feedback/measure-with-the-real-parser` | marshal's v6 deferred-work ledger path | corrected: `feedback/when-you-count-or-diff-an-artifact-this-repository-s-own-cod.md` |
| `feedback/never-pair-harness-claude-with-a-cursor-model-tier-map` | steward's v6 policy path | corrected: `feedback/marshal-factory-dispatch-harness-x-overrides-only-the-harnes.md` |
| `feedback/pyforge-preflight-scope-full-runs-the-lanes-ci-s-own-rules-s` | a steward test by package-relative path | corrected, same path |
| `feedback/pyforge-steward-cutover-plan-append-writes-each-new-capabili` | a steward test by package-relative path | corrected, same path |
| `feedback/verify-every-project-a-command-mutates` | marshal's v6 deferred-work ledger path | corrected: `feedback/a-verification-is-only-as-wide-as-its-scope-before-running-a.md` |
| `project/operator-inbox-as-of-2026-09-19-the-asks-a-session-cannot-cl` | two v6 research paths, a tag written as a path, five folders on the operator's machine | corrected, same path: current homes, `refs/tags/…`, "a folder on the operator's machine" |
| `reference/a-loop-home-needs-the-top-level-bmad-output-implementation-a` | the removed `_bmad/bmm/config.yaml` and the Tier-3 link | **kept as written**: an open scribe deferred-work row (the lead's decision of 2026-12-17, verified 2026-12-19) and its v6-baseline entry hold it until marshal Story 139.24 settles what a v7 loop reads; correcting it now would decide that Story |
| `feedback/copy-tier-3-feeds-between-worktree-and-primary-by-exact-key` | names the retired launcher script | corrected, same path: the launcher clause dropped; the feed rule stays held until marshal Story 139.24 (its kept-list row and v6-baseline entry stand) |
| `feedback/a-pr-from-a-parallel-agent-that-adds-a-station-capability-mu` | names a retired skill and the v6 chain (Spec CAP, story spec, ledger row) | corrected, same path (a docs page cites it): the v7 chain of AGENTS.md's checklist items 5 and 6 |
| `feedback/ledger-direction-reads-local-main-not-origin-main` | "about line 1074", and the tracked ledger the check no longer reads | corrected: `feedback/doctor-s-ledger-direction-check-compares-the-plans-statuses.md`, line 1008 and plan statuses (review M1) |
| `project/2026-12-16-open-operator-ask-decide-later-the-session-hook-d` | an ask closed since (the denial row is gone) | corrected, same path: closed, and the rule that stands |
| `project/operator-ruling-d4-of-2026-11-29-harness-parity-and-burn-dow` | a Fable validator, superseded by (eo) | archived with its hub line |
| `project/operator-ruling-d23-of-2026-11-29-harness-parity-and-burn-do` | a Fable reviewer, superseded by (eo) | archived with its hub line |

### For the lead and the operator

- **Outside the plan's surface:** `scripts/v6_planning_path_baseline.toml` (six `[lane.scribe]` entries pruned with
  `v6_planning_path_check.py --prune`; the copy-tier-3 entry, pruned while its recapture was untracked, is restored).
- **Kept for Story 46.3's kept list:** the loop-home record (table 4).
- **Not named by the audit, at odds with (ep) until the review's M2:** `.claude/memory/feedback/the-full-preflight-s-blocking-lane-preflight-prove-rows-prov.md`
  showed an `already fixed:` line with a commit SHA. Recaptured at the same path with path:line only; its old text is archived.
- **Enforcement candidates written as prose here** (a session-hook row or a detector would bind more harnesses): `;`
  between a merge and its finalize, a short timeout around a landing dispatch, `time -v` around a token, `gh api` DELETE
  on the repository, destructive `kubectl` in the platform namespaces, `pkill -f` and `killall`, a ref-moving git command
  in a shared checkout, a `Story N.M` commit subject (the commit-msg hook warns only), a skip or xfail ratchet, and the
  spec-surface co-governor gap (row c-B48). No hook patch was written: none was needed for this Story's criteria.
- **AGENTS.md or card candidates** (B13 system python, B16 capture in a worktree, E17 no skip, E37 the operator's words,
  a#5 a rejected tool call) are team records here; AGENTS.md is outside this Story's surface.
- **Recipe knowledge** (row a-T2.8, closure audit before submitting) belongs in the conda-forge-expert skill as a CFE retro.


### The Story's verification and the lane's checks

Run on the branch at `87b1b1e9db`, every verdict read from its exit code; each command's log is kept with the lane's scratch.

| Command | Exit |
| --- | --- |
| `pixi run --frozen -e pyforge-scribe pyforge-scribe-test` (601 passed) | 0 |
| `pixi run --frozen -e pyforge-scribe pyforge-scribe-live-test` (482 passed) | 0 |
| `pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_index.py src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_retired_names.py -q` | 0 |
| `pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py -q` (211 passed) | 0 |
| `pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_spec_not_behind_memlog.py -q` | 0 |
| `pixi run --frozen -e pyforge-guild docs-currency-check` | 0 |
| `pixi run --frozen -e pyforge-guild spec-surface-check` (after the scoped stamp; the 12 stale-surface warnings predate the branch) | 0 |
| `pixi run --frozen -e pyforge-guild memlog-fidelity-check` | 0 |
| `pixi run --frozen -e pyforge-guild python -m pyforge.doctor.sources ticket-trace --fail-unevaluable` | 0 |
| `pixi run --frozen -e pyforge-guild python -m pyforge.doctor.sources spec-lint --fail-unevaluable` | 0 |
| `pixi run --frozen -e pyforge-guild v6-planning-path-check` | 0 |
| `pixi run --frozen -e pyforge-guild lint-types` | 0 |
| `pixi run --frozen -e pyforge-guild capability-ledger-check` (warns on SCRIBE-CAP-39 and DOCTOR-CAP-110 to 112: post-PIN unclassified, AC10, the lead's) | 0 |

The checks were re-run after this Result and the status move; their exits are the hand-back's.

### Review follow-ups (2026-12-19)

The review's findings M1, M2, L1, L3, L4, L5 and L8 are fixed, one commit each (L2, L6, L7 and L9 left, as the lead asked):
the flag-block and ledger-direction records (M1), the prove-rows record's SHA form (M2), the how-to's note that (ep) is ahead
of doctor's sources with the open row DW-doctor-ep-2026-12-19-1 (L1), the (eo) record's tense and unverifiable quote (L3), the
2026-07-17 record's added sentence (L4), the capability-PR record's detector tier (L5), and AC2's hub exclusion (L8). Re-run
at `ea77943c7a`, each exit 0: `test_team_memory_index.py`, `test_team_memory_retired_names.py`,
`test_instruction_surface_parity.py`, `test_spec_not_behind_memlog.py`, `docs-currency-check`, `deferred-work-check`,
`memlog-fidelity-check`, `spec-surface-check` (after one scoped stamp of doctor for the how-to), `v6-planning-path-check`,
`ticket-trace --fail-unevaluable`, `spec-lint --fail-unevaluable`, and AC2's check (57 added records; 74 added or changed).
