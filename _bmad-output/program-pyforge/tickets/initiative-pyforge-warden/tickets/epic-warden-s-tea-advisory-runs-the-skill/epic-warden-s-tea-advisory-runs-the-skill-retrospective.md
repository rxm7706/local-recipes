---
epic: epic-warden-s-tea-advisory-runs-the-skill
date: '2026-12-24'
verdict: accepted-with-open-items
criteria: declared
headless: true
---

# Retrospective: warden Epic 40, warden's TEA advisory runs the skill

## Epic summary

- Tickets: Stories 40.1 and 40.2, both `done` (`tickets.py status` on the epic folder: total 2, done 2). No `built` row and no pending ticket. Story 40.2 was added after 40.1 was built (`e20450c3`).
- Built from `4933c931` to `3932d85b`, all on 2026-12-24.
- Review rounds, from the two result files: 40.1 four (FAIL, PASS, FAIL, PASS); 40.2 one, `FAIL (wording)`, corrected and closed by the lead under the operator's rule for this effort, so its `Verdict: PASS` line is not a reviewer's.
- Criteria: declared, the epic file's `## Requirements` and `## Done when`.
- Sources checked: the epic file, `tickets.toml` and the two Story and result files; the warden initiative's `.memlog.md` and `deferred-work-ledger.md`; `tea_advisory.py`, `engines.py`, `test_tea_advisory.py` and `conftest.py` by search; `docs/foundry/capability-id-map.yaml`; the five review reports (session files, not tracked; read in part). The epic keeps no memlog of its own.

## Environment improvements

Ranked. Each is proposed; none is applied in this run.

1. **Planning: a Story that adds a setting an operator reaches at run time is minted with its flag.** 40.1 was built with no flag. The lead then gave it `flag-exempt: detector-or-gate` (`23359840`), the review of doctor Story 89.2 refused that value, and Story 40.2 was minted to add the flag (warden `.memlog.md`, the decision line of 2026-12-24 on the flag). Proposed: the mint step asks for the flag block or the exemption before a build, and the reviewer of a Story judges the exemption's value, which a gate cannot.
2. **Automated check: a scanner that starts a program the project can steer runs after the verdict is published.** The first review of 40.1 showed a stand-in runner writing a waivers file and the scan's exit going from 1 to 0 (`bypassed`, six suppressions), because warden read the waivers after the runner. `08ae3ee7` fixes it for this scanner, and `test_tea_advisory.py:1130` and `:1184` hold it. Proposed: warden's contract states the rule for every optional scanner, and a meta-test reads the plugin registry for it.
3. **Brief guidance: say what an externally run program may touch.** The same review also found the runner inheriting the settings that start it, a relative module name loading a file of the project, and unbounded, uncleaned output (the 40.1 result file, `## Review`). Proposed: a brief for a Story that runs an outside program names the working folder, the environment, the output bound and the order against the verdict.
4. **Reviewer guidance: a safety warning claims no complete list.** The third review of 40.1 failed the warning for listing the project's files that steer a session as if the list were whole; two rules files and skill-folder `bmod.toml` files were missing. Proposed: review guidance that such a warning states the trust rule first and calls any list of files examples.
5. **Automated check: a `verify` command a lane did not run is run before `done`.** Story 40.2's `verify` asks for warden's two suites at exit 0; its result file says they were not run, because whole suites were held for the lane, and I found no later record of them. Proposed: the story record names the run that covered each held command, or `done` waits.

## Optional code follow-ups

- `DW-warden-40-2`: `resolve_flags_path` (`cutover_root.py:43` in `pyforge-core`) walks up from the folder a command starts in, also when `PYFORGE_FLAGS_PATH` names no file, and says nothing. The resolver is `pyforge-core`'s, so the fix is not warden's alone.
- `DW-warden-40-1`: warden does not confine the runner.

## Verdict

`accepted-with-open-items`. What a closure check has to weigh, by `## Done when` line:

1. Stories done: holds.
2. A stand-in runner's result is an advisory that moves no rung, status or exit code: the test is at `test_tea_advisory.py:911`. I did not run it.
3. With no runner named the report says so: `:970`; `conftest.py:418-419` clears both settings for each test.
4. Flag off, a named runner not started: `:1400`; `flags.json:633` holds the key with `defaultVariant` `off`.
5. No path runs the command `tea-test-review`: a search of `tea_advisory.py` and `engines.py` finds no `which(` for it, and `test_tea_advisory.py:983` puts a stand-in of that name on `PATH`.

- **The Outcome is not borne out by a real run.** Both result files say no harness session was started: the skill was never run through a runner, and that a harness can meet the runner's contract is not shown. Every `Done when` line rests on stand-ins.
- Open deferred rows of medium severity: `DW-warden-40-1` (the session can write into warden's own output and leave a process behind, so the printed report is not to be trusted on its own) and `DW-warden-40-2` (a scanned project can turn the flag on for itself).
- Story 40.2's two-suite command: not shown, as item 5 says.
- Requirement copies: `WARDEN-REQ-51`, `WARDEN-REQ-52` and `WARDEN-CAP-23` equal the initiative ticket's lines. The id-map row of `WARDEN-CAP-23` still reads `(shipped 2026-11-01)` with a handle that names the remote-tracking ref only, although the capability's line changed on 2026-12-24.
- Left to the operator: turning the flag on, naming a runner, and any session that would show the skill running through one.

## Assumptions

- The scope is the epic alone. The marshal-only drift stage of the retrospective skill does not apply.
- No test, check or gate was run for this file; `tickets.py status` and reads of the tree are all that ran.
- The review reports are session files; what is taken from them is restated by round because the files will not outlive the effort.
