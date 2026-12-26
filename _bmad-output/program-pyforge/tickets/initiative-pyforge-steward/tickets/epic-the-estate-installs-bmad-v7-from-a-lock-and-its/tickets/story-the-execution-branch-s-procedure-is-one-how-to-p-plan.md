---
title: "164.8: The execution branch's procedure is one how-to page, and a check holds planning frozen on main"
type: chore
ticket: 8
created: '2026-12-11'
status: done
story: 164-8-the-execution-branch-s-procedure-is-one-how-to-page-and-a-check-holds-planning-frozen-on-main
spec: spec-pyforge-steward
difficulty: 'medium'
review_loop_iteration: 9
followup_review_recommended: false
declared_low_risk: false
surface: ["docs/how-to/build-a-story-on-the-bmad-v7-execution-branch.md", "docs/map.yaml", "docs/MAP.md", "tests/scripts/test_bmad_v7_execution_branch_page.py", "scripts/planning_freeze_check.py", "tests/scripts/test_planning_freeze_check.py", "pixi.toml", "docs/how-to/pixi-tasks.md"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - docs/dreams/pyforge-steward.md
  - AGENTS.md
  - .pre-commit-config.yaml
warnings: []
deferred:
  - summary: >-
      Adding only a final newline to a planning Markdown file whose last line is an Epic or Story heading makes the
      freeze check name that heading on both sides, so the operator reads a heading edit that changed no text.
    evidence: |-
      2026-12-11. Found by the ninth review of Story 164.8 (operator ruling (bw), 'Narrow last review (Recommended)'),
      on a synthetic repo. `check()` hands a Markdown file's raw diff lines to `_heading_lines`
      (`scripts/planning_freeze_check.py:620`), without the `_without_unchanged` filter that drops a ledger or memlog
      line removed and added back unchanged; git shows a gained final newline as the last line removed and added
      back, and both copies sit inside a heading span. Exit 1, never 0, so nothing frozen passes. Closes when a line
      removed and added back unchanged is not named by the heading rule, its test shown red first.
    location: scripts/planning_freeze_check.py:620
    severity: low
  - summary: >-
      A lead's merge of `main` shaped as a branch cut from `main` that merges the execution branch (first parent on
      `main`) is read as "a Story branch cut from main", so `--merge` gives exit 1 with findings or exit 2 with a
      message that misnames the merge.
    evidence: |-
      2026-12-11. Found by the ninth review of Story 164.8 (operator ruling (bw)), on a synthetic repo.
      `_range_for_merge` (`scripts/planning_freeze_check.py:281`) takes the first parent as the execution branch;
      `_lead_merge` (`:256`) recognises the lead's merge only with the branch first and `main` second. The page's
      procedure makes the lead's merge on a branch cut from the execution branch's head, so the procedure never
      makes this shape. Never exit 0, so nothing frozen passes. Closes when the check names this shape in its
      message, or the page states the shape is refused, with a test.
    location: scripts/planning_freeze_check.py:256
    severity: low
  - summary: >-
      A heading made by unchanged lines can go unnamed when another heading of the same text is also touched, for
      example by a whitespace edit; the touched line is still named, so the check still exits 1.
    evidence: |-
      2026-12-11. Found by the ninth review of Story 164.8 (operator ruling (bw)), on a synthetic repo. In
      `_heading_lines` a touched heading of a gained text lowers that text's gained count
      (`scripts/planning_freeze_check.py:513`), so when the touched copy is not the new one, the copy unchanged lines
      made is not named. The shape needs two edits to one heading text in one merge, and the exit is 1 either way.
      Closes when every heading of a gained text is named whenever no changed line makes a new one, or the page
      names this limit, with a test.
    location: scripts/planning_freeze_check.py:513
    severity: low
  - summary: >-
      The freeze check names a changed fence line anywhere in a planning Markdown file that holds an Epic or Story
      heading, so a body edit that adds a code block to `tickets.toml` exits 1; the page's "an exit 1 always means a
      frozen change or a heading edit" does not cover it.
    evidence: |-
      2026-12-11. Found by the ninth review of Story 164.8 (operator ruling (bw)). The fence rule
      (`scripts/planning_freeze_check.py:499`) is by ruling (bv), 'Name changed heading lines (Recommended)': a fence
      can turn a heading into text or text into a heading. The page at
      `docs/how-to/build-a-story-on-the-bmad-v7-execution-branch.md:77` says an exit 1 always means a frozen change
      or a heading edit for the operator to read. Closes when the page's sentence also names a changed fence line.
    location: docs/how-to/build-a-story-on-the-bmad-v7-execution-branch.md:77
    severity: low
  - summary: >-
      A byte-order mark at the start of a planning Markdown file hides a first-line `## Epic` or `## Story` heading
      from the freeze check's heading pattern.
    evidence: |-
      2026-12-11. Found by the ninth review of Story 164.8 (operator ruling (bw)), on a synthetic repo. `_HEADING`
      (`scripts/planning_freeze_check.py:125`) allows only whitespace before the hashes, and U+FEFF is not whitespace
      to Python's `str.isspace`. Whether any of the repo's readers of these files strips a BOM was not checked. No
      planning file starts with a BOM today. Closes when the pattern allows a leading U+FEFF, or a check shows no
      reader takes such a line for a heading, with a test either way.
    location: scripts/planning_freeze_check.py:125
    severity: low
  - summary: >-
      The page and the story spec say the check names "a new empty" the initiative ticket by its path alone, while the check
      names an empty the initiative ticket added or deleted, and a mode change.
    evidence: |-
      2026-12-11. Found by the ninth review of Story 164.8 (operator ruling (bw)). The check's finding reads "no text
      line moved: an empty file added or deleted, or a mode change" (`scripts/planning_freeze_check.py:615`); the page
      at `docs/how-to/build-a-story-on-the-bmad-v7-execution-branch.md:77` says "a new empty one or a mode change is
      named by its path alone", and the story spec's "What the check judges" says the same. Closes when the page and
      the story spec say an empty the initiative ticket added or deleted.
    location: docs/how-to/build-a-story-on-the-bmad-v7-execution-branch.md:77
    severity: low
---

<intent-contract>

## Intent

**Problem:** the move to BMAD v7 is built on one integration branch, `bmad-v7-execution-2026-12-11`, cut on 2026-12-11 at `fa1314b136` (the merge of pull request #2539, the planning change of rulings (s) and (t)). `marshal factory dispatch` cuts every Story from `origin/main` and lands it there, so it cannot build a Story of the move. Rulings (m), (n), (o) and (p) of 2026-12-06 say how a Story of the move is built and judged instead, and that planning is frozen on `main` while the branch is open. That procedure is written only in Epic 164's constraints and STEWRD-CAP-199; no page states it, and nothing checks that a merge of `main` into the branch brings no planning change.

**Approach:** one how-to page, `docs/how-to/build-a-story-on-the-bmad-v7-execution-branch.md`, states the procedure: the branch and its point on `main`, a worktree and one session per Story, a separate review session, the operator's release, who writes `done` and by which route before and after Story 164.3, the notice on `main`, the `tickets.py mark` rule, the `bmad-agent-po` rule, the freeze and its scope, the one bar, and what a push of the branch runs while a full-scope preflight is red by design. It exits 1, naming each path and line, on the changes the Story lists, and exits 0 on a merge that brings only the allowed lines. Its test builds fixture repositories and merges.

Ledger key: `164-8-the-execution-branch-s-procedure-is-one-how-to-page-and-a-check-holds-planning-frozen-on-main`.

### Readings this Story makes

- Ledger entries are paired by indent and key across the diff's removed and added lines; a status is read with its quotes dropped, so `'blocked'` is `blocked`. No reader of headings is modelled (ruling (bv)): a heading (`_HEADING`) is any text one of the repo's readers could take for one, at a line's start (after `\n` or any other break `str.splitlines` splits at), past any blanks, one or more hashes, `Epic` or `Story` in any case and an id that starts with a digit, or a letter and a digit (`Story A1`, as test architecture writes one), with any whitespace, line breaks among it, between them, and a separator after the id when one follows (`## Epic 9` with `- nine` on the next line is one heading over two lines, as a reader that matches the whole text reads it). The check reads each changed Markdown file whole at both sides and names each added line a heading at `main`'s side spans and each removed line a heading at the base spans; each changed fence line (three backticks or tildes at any indent, a tab among them) in a file that holds a heading at either side, since a fence decides what a reader that skips fenced lines (BMAD's `sprint_plan.py`, marshal's challenge) counts; and, when `main`'s side holds more headings of one text than the base and no changed line names the new one, every heading of that text, at its first line, since history cannot tell which of them is new. So a heading added, deleted, retitled, re-cased, re-levelled, re-indented, fenced or unfenced is named, and an exit 1 may be a heading edit, not a new Epic or Story, for the operator to read (ruling (bt)). (The eighth review showed the seventh build's per-reader model, ten readers each with its own pattern, missed the repo's other readers: seventeen in the code, among them scribe's compiler, which strips a line's indent, four readers whose `\s` crosses line breaks, doctor's board's own Story and Epic readers, marshal's challenge, which skips fences, and lettered ids. The operator chose to drop the model rather than copy every reader.) Every file is read as text, so a file git would call binary is judged line by line, git's diff runs without the user's colour, external diff or textconv, and lines are counted as git counts them, at `\n` alone, a CRLF line's `\r` dropped. Outside a the initiative ticket, a line that holds any other character `str.splitlines` breaks at (a lone `\r`, `\x0b`, `\x0c`, `\x1c` to `\x1e`, `\x85`, `\u2028`, `\u2029`) is judged piece by piece, each piece as a line of its own at the git line's number: the repo's readers of these files (`fleet_scan.py`, `memlog.py`) split there, so such a line is two lines to them and one to git. (The fifth build exited 2 on such a line; with a base that never moves, one such line on `main` would have blocked every later merge of `main`, and hid the frozen changes beside it.) In a the initiative ticket every changed line is a finding, so its line numbers stay git's. A memlog line is judged whole, and named once however many of its pieces are frozen: an indented line, a heading or an entry of another kind is a finding, and a removed line is a finding of its own, since a memlog is appended and never rewritten. Only the memlog's leading frontmatter block (its `---` fences and `updated:`, which `memlog.py append` writes) is not judged; the same lines in the body are. A ledger or memlog line removed and added back unchanged is not judged; in a the initiative ticket every line is. The check never reads git through its pathspec or diff environment (`GIT_LITERAL_PATHSPECS` would match nothing; `GIT_DIFF_OPTS=--unified=3` with a user's `diff.suppressBlankEmpty` shifted a ledger finding's line number, the eighth review showed). It judges those four kinds of change and no other, so code fixes and deferred-work rows pass; the page and the docstring name, among the rest, what the lead reads the merge for: an edit to an existing Epic's or Story's text or `**Status:**` line away from its heading lines, a story spec's text other than its heading and fence lines, a deferred-work row deleted or edited beyond its status, a Spec's other files, a project's other planning files beyond their heading and fence lines, the capability ledger, a Dream, a governance Spec's other files, and anything under `archive/`.
- **Which side is `main`.** On a merge commit, `main` is the second parent and the branch the first. The check's base is the freeze's start, held as data: `FREEZE_START`, `fa1314b136`, the merge of pull request #2539 where the branch was cut (`--freeze-start` names another, and must be on `main`). The branch takes `main` only by merge and is never rebased, so the base never moves: each run judges all that `main` has changed since the freeze began, through whichever merge it reached the branch, and a frozen change stays named on every run until `main` reverts it. (The sixth build found the base from the commit a run starts at, the first of its first parents on `main`; the seventh review showed a run from a worktree cut from `main` with its own commits judging from that worktree's cut, a narrower window that exits 0 over a frozen change. A base held as data needs no cut point and no refusal of a checkout on `main`.) A merge base would not do: a Story branch that merged `main` moves it past the commits it carried in. A merge whose first parent does not hold the freeze's start is not the execution branch: exit 2. A merge whose second parent is on `main` but does not hold the freeze's start brings nothing of `main` since the freeze began: exit 2. The check judges `base..parent 2` when parent 2 is on `--main` (default `origin/main`) and the merge commit itself is not (`--merge origin/main` typed for `--incoming origin/main` would judge one pull request, not what `main` brings: exit 2). A Story branch never merges `main`; when parent 2 is not on `main`, the check asks whether it carries commits of `main` the branch did not hold. If it carries none, as with a Story's pull request merged into the branch, it exits 2, with a hint to fetch a stale `origin/main`. If it does (a Story branch that merged `main`), it judges those commits, `base..C` where `C` is the newest commit of `main` parent 2 holds since the freeze began: of the merge bases of parent 2 and `main` (`git merge-base --all`), the one that holds the freeze's start. A branch cut before the freeze and taken by `main` later, which a Story branch merged, is a merge base that does not hold it; the eighth review showed the seventh build judged from that base, which read `main`'s planning since that branch's base as removed, a false exit 1. With no such base the merge brings no commit of `main` since the freeze began (exit 2), and with more than one the check cannot tell which is `C` (exit 2). and exits 1 on a frozen change among them and 2 when there is none, since the rest of that merge is the Story's. A merge with more than two parents exits 2. With `--incoming <ref>` it judges what merging `<ref>` would bring, `freeze start..<ref>`, before the merge is made, from any checkout; the page runs that, and merges only on its exit 0. It exits 2 when `<ref>` is not on `--main` or does not hold the freeze's start. A pull request whose branch's first-parent line, above the commits the execution branch holds and below those `main` holds, holds a merge of `main` onto a commit the branch holds is the lead's merge of `main`, landed through a pull request as AGENTS.md lands every change, and is judged as that merge, also when that branch was brought up to date with the execution branch or given a fix-up after the merge (the seventh review showed the sixth build read only a pull request whose second parent was itself the merge). The walk stops at a commit `main` holds: the eighth review showed the seventh build, on a Story branch cut from a `main` that lands its pull requests by merge commits, as the real `main` does, took `main`'s own first merge after the freeze for the lead's merge and exited 0 where the branch's cut from `main` should exit 2. A Story branch whose first commit is a merge of `main` onto the execution branch has the lead's merge's shape, and history cannot tell the two apart: it is judged as the lead's merge, exit 1 on a frozen change in its carry and 0 otherwise, and the page's rule that a Story branch never merges `main` is the lead's to hold in review. A Story branch cut from `main` is told apart from one that merged `main` (the newest commit of `main` it holds is on its first-parent line), and the exit-2 message names which. It resolves the repository's top level, so a run from a subdirectory judges the whole repository. Exit 1 always means a frozen change or a heading edit for the operator to read: an empty or unknown ref, or any unexpected error, exits 2, and a byte that is not UTF-8 is printed as `\xNN`.
- **Which commands the page names.** The commands the page names to run are its fenced shell or console blocks (``` or ~~~, at any indent, a `bash`, `sh`, `shell`, `zsh`, `console` or `shell-session` fence or one with no language, a leading `$ ` prompt dropped; a fence of another language is skipped whole) and its inline `pixi run …` spans. `tickets.py mark` is upstream v7's script, which arrives with Story 164.2's setup; the page names it in prose as the route after Story 164.3, not as a command to run today.
- **What the page must carry.** Each part the Story lists is looked for in the page section that states it, so the label of ruling (p), 'One bar', never stands in for the One bar section: the test moves each part's words out of its section into another and fails, and it fails on a page missing any one section, naming that section's parts. Beyond the Story's list of parts, the page carries the picked labels of rulings (m) to (r), since STEWRD-CAP-199's success names those rulings, and of rulings (br) to (bv) and (bx), which amended this Story; its test fails on a page missing any one label. The amended Then adds two parts, the allowlist route and the kept-change route, and (bv) a third, the changed heading lines and the exit 1 that may be a heading edit; the test looks for each in the freeze section. (bx) adds a fourth, the move's review budget (one full review and one re-review per Story; after it only a wrong verdict in real use sends a Story back, and other findings become deferred-work rows), which the test looks for in the build steps.
- **What counts as a command.** A `pixi run` names a task that the named environment has (through one of its features), or a console script a package of `src/` declares in `[project.scripts]` (so `pyforge`), installed in the named environment through one of its features' `path` dependencies; an environment it names must exist, and a `.py` path a command runs must exist. System tools (`git`, `gh`, `systemd-run`) are not judged: the page's test checks what this repository provides, not the host.
- Marshal's guard on the store's literals (Story 165.4) does not exist yet; that Story keeps this script as an exempt baseline entry with a written reason (tickets.toml, Story 165.4), the reason this module's docstring gives.
- **What a push runs.** The Story's Given first said the pre-push hook runs a full-scope `pr-preflight` on every push. It does not: `scripts/pre_push_preflight.sh` runs a bare `pr-preflight`, whose scope, with `PYFORGE_PREFLIGHT_SCOPE` unset, follows the flag `pyforge.steward.preflight_ci_arbitrates`, on in the `dev` overlay of `src/platform/config/flag-overlays.json`, so a push from a developer machine runs the `touched` scope (`docs/how-to/run-and-read-pr-preflight.md` says the same): the lanes the diff `refs/remotes/origin/main...HEAD` touches (`preflight_ci.py`), plus the fast-core detectors (`preflight.py`). On the execution branch that diff holds every Story landed so far. The operator corrected the Given and Story 165.11's premise to say so (operator ruling 2026-12-11 (bu), 'Correct both (Recommended)'), and the page states what the hook does.

### Living CAP citations

- spec-pyforge-steward STEWRD-CAP-199 (the cutover has an order; its procedure page and freeze check are built here; the rest of STEWRD-CAP-199 is Stories 165.x's), amended 2026-12-11 for operator ruling (br): its success's ledger clause follows the amended Story. Ruling (bv) does not move it: its success names a new heading among the changes that exit 1 and lists what exits 0, and a heading edit is in neither list.
- Works with STEWRD-CAP-104 to STEWRD-CAP-108 (the workspace duty) and STEWRD-CAP-165 (the session hook); no AD moves.

## Boundaries & Constraints

**Always:**
- Write each test first and show it red.
- Quote no ruling's text as the operator's words beyond the picked labels.
- Read every verdict from its exit code, never through a pipe.
- Keep the check stdlib-only, so it runs in `pyforge-ci` with `tests/scripts`.

**Never:**
- Never write the `AGENTS.md` freeze line: the planning change of rulings (s) and (t) wrote it, and Story 165.9 removes it.
- Never change a hook, a roster row or a `session_denials` entry (Stories 165.8 and 165.11 own them).
- Never add a flag (`type: chore`), a capability or an architecture decision.

## Acceptance Criteria

**Given** the move is built on `bmad-v7-execution-2026-12-11`, which `marshal factory dispatch` cannot build on, and rulings (m) to (p) of 2026-12-06 and (r), (s), (t) and (bf) of 2026-12-07 say how a Story is built there and that planning is frozen on `main`, and rulings (br) to (bv) and (bx) of 2026-12-11 amend the freeze's rules and the review budget
**When** one how-to page states that procedure, and a check judges what a merge of `main` brings into the branch
**Then** the page's test fails when the page leaves out one of the required parts or names a command that does not exist; the check exits 1 naming each path and line on each listed change and on each changed heading or fence line (ruling (bv)), and exits 0 on a fixture merge that brings only the allowed lines, an existing ledger key's status move among them; the page states the allowlist route, the kept-change route and the review budget; the page has its row in `docs/map.yaml`, and `docs/MAP.md` re-renders unchanged
**And** both halves of steward's suite pass in `pyforge-steward`, the page's and the check's tests pass, and the Story leaves no other lane red

- **AC1 — The page's test passes on the page and fails on a page missing each part.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-ci python -m pytest -q -p no:cacheprovider tests/scripts/test_bmad_v7_execution_branch_page.py
  ```

- **AC2 — The check's test passes: exit 1 on each listed change, exit 0 on the allowed merge.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-ci python -m pytest -q -p no:cacheprovider tests/scripts/test_planning_freeze_check.py
  ```

- **AC3 — The check reads this branch against `main` today.** Expected: exit 0, since nothing frozen has landed on `main` since the branch opened.

  ```bash
  git fetch origin main && pixi run --frozen -e pyforge-guild planning-freeze-check -- --incoming origin/main
  ```

- **AC4 — The page is registered.** Expected: each exits 0, and `docs/MAP.md` has no diff after the render.

  ```bash
  pixi run --frozen -e pyforge-guild docs-map-render && git diff --exit-code docs/MAP.md
  pixi run --frozen -e pyforge-guild docs-map-hygiene-check
  ```

- **AC5 — Steward's suite passes.** Expected: each exits 0.

  ```bash
  pixi run --frozen -e pyforge-steward pyforge-steward-test
  pixi run --frozen -e pyforge-steward pyforge-steward-live-test
  ```

</intent-contract>

## Result

Built 2026-12-11 on `refs/heads/bmad-v7-story-164-8-2026-12-11`, cut from the execution branch at `b26a9e2fc9`. Eight reviews, each in a separate session, sent it back: the first with seven should-fix findings and ten nits, the second with seven should-fix findings and two nits, the third with four should-fix findings and eight nits, the fourth with two should-fix findings and eight nits, the fifth with five should-fix findings and six nits, the sixth with three should-fix findings and four nits, the seventh with three should-fix findings and six nits, the eighth with four should-fix findings and seven nits. Every one is fixed here, test-first, but one nit of the fifth: that steward's surface also claim the two test modules, as `pin_policy_check` does. The operator's choice rendered the surface line for the script; a further render of the initiative ticket waits for the operator's word, and `spec-surface` does not ask for it. The sixth review's three questions on the Story's own text went to the operator, who amended Stories 164.8 and 165.11 on 2026-12-11: a Story's landing on `main` moves its ledger keys, so an existing key's status move passes unless it moves into or out of `blocked` ((br), 'Allow existing-key moves (Recommended)'); a code fix on `main` that adds a file lists it in the spec-surface allowlist ((bs), 'Allowlist entry (Recommended)'); a frozen change the operator keeps is merged over the exit 1 on the operator's word, its findings recorded in that merge's pull request ((bt), 'Merge on your word (Recommended)'); and the Given and Story 165.11 say a push from a developer machine runs the touched scope ((bu), 'Correct both (Recommended)'). The eighth review's finding that the check's readers of headings still missed real readers went to the operator, who chose to model none and name every changed heading line ((bv), 'Name changed heading lines (Recommended)'); two of its nits (a heading's number keyed as text, so `Epic 05` is not `Epic 5`; reader patterns no test pinned) went with the model. After eight full reviews the operator chose how the Story finishes and what later Stories get: a ninth review of the ninth build's diff only, on Sonnet, which sends the Story back only on a wrong verdict on real history or a frozen change that exits 0 in a shape a real merge makes, every other finding a deferred-work row on the branch ((bw), 'Narrow last review (Recommended)'); and for the move's later Stories one full review and one re-review, stated on the page ((bx), 'Review + one re-review (Recommended)').

- **Red first.** The page test ran red before the page existed (19 failed); the check's test ran red before the script existed (`ModuleNotFoundError`). After the first review, 22 new check tests ran red against the first script, the page test ran red on the page's two defects, and the section tests ran red under a whole-page search (3 failed). After the second review, 17 new check tests ran red against the second script and the page test on the page's two remaining gaps (3 failed). After the third review, 12 new check tests ran red against the third script, each for its own defect (a Story branch that merged `main`, judged and refused; a line separator `str.splitlines` splits at, six of them; an inline code span opening a fence; retro titles `## Epic summary` and `### Story boundaries`; a heading moved out of a fence), and the page test on the procedure's gaps (the done route's `epic-N` row and feed check, the merge step, a Story branch never merging `main`) and on the command judge's fences (an indented fence, `zsh`, `shell-session`), 6 failed. Building the fix found a gap of the same kind the review did not name, a fence removed around an existing heading, whose heading never enters the diff; its test ran red, and the Markdown rule now compares the headings outside fences at each side. Keying those headings by line read a retitled Story as a new one; its tests ran red (2 failed) before they were keyed by number. After the fourth review, 9 new check tests ran red against the fourth script (a Story branch's carry of `main` missed by the lead's next run, twice; a heading in an HTML comment, uncommented, or bared by a removed opener; a lone carriage return in an added line, twice; an unclosed fence; `GIT_LITERAL_PATHSPECS`), and the page test on the done route's status lines and `REPAIRED`, and on the next run catching a carry (3 failed). After the fifth review, 33 new or changed check tests ran red against the fifth script: a line break other than a newline in a changed epics, memlog or ledger line, nine characters each (27); a heading in a fence or an HTML comment, which the readers count; a quoted ledger key; a heading moved out of a fence, not new; a frozen change `main` still holds, named on a later run; a branch merged into both the branch and `main`. The page test ran red on the fixed base, the ban on rebasing and the repeat naming (1 failed). After the sixth review, 39 new or changed check tests ran red against the sixth script: six heading forms the readers count; a line break other than a newline in an epics, memlog or ledger line, now judged piece by piece, nine characters each (27); a form feed in a planning note, which no longer blocks; a merge of `main` landed through a pull request, clean and frozen; a Story branch cut from `main`; `--incoming` from a checkout on `main`, and with a ref not on `main`. Three more tests kill the review's surviving mutants (a Story's carry judged against `main` now, not the `main` it merged; a Story merged after an overridden merge of `main`; a Story renumbered with a suffix). The page test ran red on the merge landing through a pull request (1 failed). For the amendment's ledger rule, 4 check tests ran red against the sixth build: an existing key's status move, a Story's landing, an entry gaining a comment, and a key moved out of `blocked`. After the seventh review, 15 new or changed check tests ran red against the seventh build, run with a shim that accepts `--freeze-start`: `--incoming` from a checkout on `main` and from a branch cut from `main`, each judged from the freeze's start; a freeze's start not on `main`; a merge into a branch that does not hold it; a ref older than it; the lead's merge of `main` in a pull request brought up to date or given a fix-up, clean and frozen (4); a heading dedented, raised a level or re-cased into one reader's range (3); a heading moved out of a fence, or a fence removed around one, new to `sprint_plan.py` (2); and the reader that gains the most naming every new line. Six more tests hold what the seventh build already did and kill mutants that survived without them: a Story that merged a sibling branch and then `main`; a Story that merged `main` after the lead's merge; two new headings of one number, both named; a new heading above an older one of its number, the only one named; a memlog line of two frozen pieces, named once; a `# Story` heading at level one, which scribe's compiler reads. The lead's merge test lands the branch's own planning meanwhile, and the `--incoming` test of a ref not on `main` asks for the stale-ref hint. The page test ran red on the amendment's parts and the seventh review's page gaps (9 failed). After the eighth review, 24 new or changed check tests ran red against the eighth build: thirteen heading edits now frozen (re-cased, re-levelled, retitled, re-indented, at level five, an Epic at level four, indented four spaces or by a tab, a form feed or a line separator before the number, split across two lines, a lettered id, deleted); a heading joined to a separator on the next line, joined by a removed line, or made by a fence re-indented by a tab; a heading moved out of a fence, a fence removed around one, and a new heading above an older one of its number, now named by their changed lines; a Story branch cut from a `main` that lands by merge commits; a Story that merged a branch older than the freeze; a merge of a commit of `main` older than the freeze; `GIT_DIFF_OPTS` with `diff.suppressBlankEmpty`; a deleted empty the initiative ticket. The page test ran red on (bv)'s parts and label (3 failed), and on (bx)'s part and label (3 failed).
- **Green.** Both test modules pass: 47 page tests, 197 check tests.
- **Mutation probes** on scratch copies of the script, 81 against the ninth build's code (of the eighth build's 68, 53 kept or re-anchored and 15 dropped with the reader model and the old carry; 28 new for the heading pattern, its spans, the fence rule, the gained headings, the walk that stops at `main`, the merge bases and `GIT_DIFF_OPTS`), each turning the check's tests red. Four survived the first run: `--no-textconv` dropped (the heading rule reads blobs, so the textconv test now also turns a memlog decision and a heading into allowed text), one merge base for `--all`, two merge bases since the freeze not refused, and a gained heading's copies named once. A test for each now kills the first three; the fourth showed the rule named only the first heading of a gained text, which may be the old one, so the check now names every heading of that text when no changed line names the new one, its test shown red first. The eighth build's surviving-mutant tests stand. Among the probes: the walk passing `main` or the branch; no start check on a second parent on `main`; the merge bases unfiltered or replaced by `main`; the heading pattern case-sensitive, without leading blanks, starting only after `\n`, with the word and id on one line, without a letter prefix, without a separator, or with the separator on its own line; a fence without its indent or its tildes; a span cut at its start, started a line early, or counted from miscounted line starts; removed lines judged on `main`'s side; no fence rule, or one in a file without a heading; no gained headings, gained without the base, or touched headings not counted.
- **AC3.** `planning-freeze-check -- --incoming origin/main` exits 0: `planning-freeze: ok (fa1314b136..40564451d6)`.
- **On real history.** The execution branch has had no merge of `main` yet, so the check was run on real merges of `origin/main` into other branches, each judged against its own second parent as `--main` and from its own cut as `--freeze-start` (those merges have since landed on `main` themselves, which the check refuses by default, and the default freeze start is not on their `main`: `--merge 6e3b2b891e --main 3d41de1868` alone exits 2): `--merge 6e3b2b891e --main 3d41de1868 --freeze-start e0655336f4` (`main` merged into steward's Story 162.1 branch on 2026-12-04) exits 1 with five frozen changes in two files, among them `## Epic 161` at steward `tickets.toml:11312`, which `e0655336f4` does not hold; `--merge 9cab39663d --main d8c461bffe --freeze-start 61a9c63eeb` exits 1 with twenty in four files, its ledger findings now new keys; `--merge f065a29420 --main 571e4c1657 --freeze-start 16d563205e` exits 0. `--merge 7ac3cb158f`, the execution branch merged into the prefix-spellings branch, exits 2: its second parent `09570997fa` is not on `origin/main`. The first build's Result read that merge as a merge of `main` with seven frozen changes; that was wrong. A run of the script from `src/` judges the whole repository (exit 1 on `6e3b2b891e`, five findings). A merge touching 1,407 planning files took about 10 s in the second review's measure; each run above takes 1 to 2 s.
- **The page's facts** gained in the third and fourth reviews: the done route checks the Epic's `epic-N` row, which `sprint-ledger-sync`'s rollup moves (`apply_epic_rollups`, `scripts/promote_sprint_status.py`), and that the feed folder is not a link back to the primary checkout, and sets the Story's `**Status:**` line and its story spec's `status:` in the same commit, as marshal's landing does; a key leaving `blocked` for `done` is no regression (`done` is protected), and one leaving it for another status is restored by a bare sync, which prints `REPAIRED`; the freeze block merges `main` between its two checks and says what the lead does on exit 1 and 2. The seventh review's: the lead's merge of `main` is made on a branch of its own cut from the execution branch's head on `origin`, and a link where the done folder goes is removed as a link, never through it.
- **The ledger's vocabulary.** The fourth review found this Story's key at `in-review`, a story-spec status the ledger does not use: the ledger says `review` (BMAD's `sprint_plan.py`, the sync's rollup, `docs_roadmap.py`), so the rollup had left `epic-164` at `backlog` and the roadmap had listed Epic 164 as next. The key and the Story's `**Status:**` line now read `review`, `epic-164` rolls up to `in-progress`, and the roadmap lists Epic 164 as now; the story spec keeps `in-review`, its own lifecycle's word.
- **AC4, AC5.** `docs-map-render` leaves `docs/MAP.md` unchanged and `docs-map-hygiene-check` exits 0. `pyforge-steward-test` and `pyforge-steward-live-test` exit 0.
- **Knock-on files.** The new pixi task regenerated `docs/how-to/pixi-tasks.md` and `docs/reference/environments.md` (steward estate reconcile), and left ten authored pages that cite `pixi.toml` stale; each was re-read and its `verified` date moved. Steward's the initiative ticket gained the surface line `scripts/planning_freeze_check.py`, rendered by an anchored script on the operator's choice, and STEWRD-CAP-199's ledger clause follows ruling (br), rendered the same way on the operator's 'Render STEWRD-CAP-199 (Recommended)' after the full preflight's scribe meta-test showed the amendment's memlog decision had wrongly said STEWRD-CAP-199's text does not move; the oracle map gives STEWRD-CAP-199 its own row. Five Specs were reconciled and stamped: steward, doctor, core, marshal and unifying-strategy.
- **Ninth review and merge.** The ninth review, on Sonnet and in a separate session, read the ninth build's diff only and passed it under ruling (bw): the real-history runs above gave the same exits, a sweep of 400 real first-parent merges of `main` changed one verdict from the eighth build's, the retitle at `f7f6f9a55b`, which ruling (bv) now names, and its synthetic topologies and heading cases came out as stated but one. That one and its six other findings are this story spec's seven `deferred:` entries and the steward deferred-work ledger's rows. The full-scope `pr-preflight` exited 0 on `f0a4d08aa5`, and pull request #2545 merged the Story into the execution branch as `e7828439bb` on 2026-12-11, on the operator's word. The lead wrote `done` by the page's route on 2026-12-11.

## Criteria (Story 164.8)

As the operator who releases each Story of the move and merges it into the one execution branch,
I want one tracked page that says how a Story is built, reviewed, released and judged on that branch, and a check that a merge of `main` brings no planning change into it,
So that every lane builds the same way, no planning change lands where the conversion moves its files, and a Story's done means one thing.


## Covers

The entry covers `STEWRD-REQ-72` (FR-73).
