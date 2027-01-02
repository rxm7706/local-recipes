---
sources:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/capabilities-pyforge-guild/capabilities-pyforge-guild.md
  - scripts/flag_rule.py
  - scripts/flag_gate_check.py
  - docs/governance/flag-rule-baseline.json
  - src/shared/packages/pyforge-core/tests/unit/test_flags.py
  - _bmad/custom/bmad-agent-po.toml
  - _bmad/custom/bmad-agent-dev.toml
verified: 2027-01-02
---

# The story-spec flag block

Every capability ships behind a flag, and a check no station owns refuses a story that does not
say so (FTFLAG-CAP-1 on the guild initiative's ticket,
`_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md`; Dream:
`docs/dreams/feature-flag-governance.md`). The ticket states each capability's intent in one clause; the
capability's full text, with its `Success:` clause, is in the guild's capabilities companion,
`_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/capabilities-pyforge-guild/capabilities-pyforge-guild.md`. This page writes the one shape a story uses to say so,
in the frontmatter of its plan (`story-<slug>-plan.md`), or of its story file (`story-<slug>.md`) while it has no plan.
A Story minted under BMAD v7 says it in its story file. Status may sit in `story-<slug>-result.md` when there is no plan; that result file does not carry the flag block.
A story author copies it; `bmad-agent-dev` and Marshal read the same shape. The Qn numbers below (Q1,
Q3, Q4, Q5) are the operator rulings that the initiative's v6 Spec listed; that Spec is kept byte for
byte in the guild initiative's `archive-v6/specs/spec-feature-flag-governance/` folder.

## The rule

- **Who:** a story of build type `feature`: its plan's `type`, or, in a story file that came from a
  v6 story spec, `v6_type` (a story file's own `type` names the ticket's kind). `fix`, `chore` and
  `docs` stories need no flag (Q1): a fix restores intended behaviour, and flagging it would keep
  the bug reachable.
- **When:** a story minted on or after the rule date, **2026-09-28**. Stories that existed at that
  date are pre-rule: they warn and join the retrofit; they are never refused.
- **What:** the story's frontmatter carries exactly one of two things, a `flag:` block or a
  `flag-exempt:` value. Carrying both is a defect, and so is carrying neither.
- **Under BMAD v7:** FTFLAG-CAP-1, reworded on 2026-12-24, also covers every v7 Story of `type: story`
  minted from 2026-12-24, whatever it changes: v7 writes no build type. A spike and a bug stay outside
  it. The key goes in the story file, `story-<slug>.md`. A Story in scope with neither a story file nor
  a build plan is refused by name, marked or not. So write the file with `tickets.py pull`, which copies
  the entry's own text, and give it the key when the entry is minted.

### Pre-rule and post-rule

The line is drawn by `docs/governance/flag-rule-baseline.json`, never by the story's own
`created:` string. The baseline lists the plan or story file of every story whose v6 story spec was
in the git tree at the merge of PR #1654 (the commit where the Spec reached `ready`; the SHA is in
the file). The move to BMAD v7 stamped it once in that form (`scripts/flag_rule_baseline.py
--convert`, doctor Story 83.6), and `converted_from` names the v6 row each path stands for. A story
is post-rule exactly when its plan or story file is absent from that list. Several `type: feature`
stories minted on 2026-09-28 before the Spec was `ready` are therefore pre-rule, and a story cannot
move itself across the line by editing its date. The baseline only ever shrinks (`--prune`); no
tool adds a row.

For v7 Stories the same file holds a second list, `v7_stories`: the ones in the planning store of the
last commit on `main` before the first Story of 2026-12-24 (`v7_sha`), each written
`<initiative>:<epic id>.<entry id>`. `scripts/flag_rule_baseline.py --stamp-v7` wrote it once from that
commit's tree. A v7 Story of `type: story` that is not on the list is in scope. This list shrinks the same way.
A Story of the list that `tickets.py move` gives a new reference needs a key.

The gate judges one file for each story, and any file of an epic's `tickets/` folder that joins no
entry. For an entry from v6, a Story of the list, a spike or a bug the file is its build plan, else its
story file. For a Story in scope that was minted under BMAD v7 it is the story file, else the build
plan. A file there that names no `ticket` and whose `type` is not `story`, `spike` or `bug` is refused,
whatever key it holds; a note goes outside `tickets/`. Where a result file stands beside the
story file, the gate reads the status and the proof table from it. An entry from v6, a spike or a bug
with no file is not yet a story to judge. The gate lists them through Doctor's store adapter, and a
planning store it cannot read is exit `2`, never a pass over no story.

## Registering a flag

When a story ships a new flag, register it in all four places before verification passes:

1. **`src/platform/config/flags.json`** — add the flag key, variants, default variant, and metadata.
2. **`src/platform/config/flag-overlays.json`** — set per-environment variant values; they must follow the
   story's `flag.default` mapping (`production`, `staging`, `dev`).
3. **`src/shared/packages/pyforge-core/tests/unit/test_flags.py`** — add the key to `_FLAG_GATE_KEYS`.
   Flag-gate reads that tuple as text for a landed story whose Verification names this file. The clock
   checks read each flag's metadata from the registry (Story 96.3, DOCTOR-CAP-124).
4. **`src/platform/tests/test_openfeature_file_flags.py`** — add the key to `_FLAG_GATE_KEYS`.
   Flag-gate reads that tuple as text. The boolean checks read each flag from the registry
   (Story 96.3, DOCTOR-CAP-124).

Marshal's fix-turn prompt points here when verification or the story signals flag work; the first dev
session should use the same checklist.

## The `flag:` block

Six fields, all present and non-empty:

| Field | Holds |
|---|---|
| `key` | The flag's key in the one OpenFeature tree, `pyforge.<station>.<capability>`, or a list of such keys when `pyforge.doctor.multi_key_flags` is ON (Story 96.2). A key with no station segment is a defect: once it left the tree, no story could retire it. |
| `provider` | `openfeature-file`, the one provider (canopy:AD-11: one tree, no egress). |
| `default` | The default per environment, as a mapping (`production`, `staging`, `dev`). A retrofit flag defaults ON, so it works as a kill switch. |
| `scope` | `global`. Targeting rules (user, tenant) are a later CAP (Q5). |
| `fallback` | One line: the legacy behaviour that holds while the flag is OFF. |
| `cleanup` | When the flag is removed: 90 days after it is ON in every environment (Q4), or `permanent, no cleanup clock (decision 1 of 2026-12-29)` for the permanent class (DOCTOR-CAP-124). The owning station files the removal story for timed flags. |

A flagged story:

```yaml
---
title: 'A story that adds behaviour'
type: 'feature'
flag:
  key: pyforge.atlas.dependency_history
  provider: openfeature-file
  default: {production: off, staging: on, dev: on}
  scope: global
  fallback: "the legacy behaviour"
  cleanup: 90 days after ON in every environment (Q4)
---
```

The checker reads that a field is there, not what it holds: the value checks (a key that is not
in the tree, a flag past its cleanup date) belong to the gate, not to the story author. An
unquoted `off` is a value; YAML reads it as false, and the checker does not treat it as empty.

When several stories of one station share a flag key, each story's `default` records what that
story shipped; the gate compares the tree to the highest-numbered `done` (or `built`) story of that
station only, and an earlier story is never rewritten to match.

## The `flag-exempt:` value

A story that adds nothing that a flag of the estate's tree could switch names why, with one value from the
closed list in `docs/governance/guild-roster.json` (key `flag_exemptions`; its `$comment_flag_exemptions`
says what each value means). Give a value only when its meaning in the roster covers the story's change. A
story that no value covers carries a `flag:` block. The list is the roster's alone: this page does not
copy it, so it cannot drift, and adding, renaming or removing a value is a governance act. To read it:

```bash
python -c "import json; print(*json.load(open('docs/governance/guild-roster.json'))['flag_exemptions'], sep='\n')"
```

An exempt story:

```yaml
---
title: 'A story that changes the rule and not the product'
type: 'feature'
flag-exempt: detector-or-gate
---
```

A value that is not on the list is a defect that names the value.

A new Story may not take `detector-or-gate`, `no-new-user-surface`, `docs-only` or `standalone-product`
(Story 96.2, DOCTOR-CAP-124). An exemption an earlier Story already carries stays valid: those paths are
`retired_exemption_stories` in `docs/governance/flag-rule-baseline.json`. The roster list still names every
value a kept Story may hold. A Story that adds a gate declares a gate flag.

## A CLI verb whose flag is OFF

A verb behind an OFF flag stays **listed** in `--help`, marked disabled (Q3). Invoked, it
refuses with its station's own usage exit code and a "flag off" message. It mints no new exit
code: every station's frozen exit-code domain holds in both flag states. The story's
`## Verification` names a test that runs both states and, for such a verb, asserts the listing
and the refusal.

## Retiring a flag: `retires-flag:`

A flag leaves the tree 90 days after it is ON in every environment, and its owning station files
the removal story (Q4). That story names the key it removes in its frontmatter, beside its own
`flag-exempt:` value:

```yaml
---
title: 'A story that removes a flag'
type: 'feature'
flag-exempt: flag-infrastructure
retires-flag: pyforge.atlas.old_capability   # one key, or a list of keys
---
```

- **Only the owner retires a key.** The key's owning station is its `pyforge.<station>.` prefix,
  or, for a key with no station segment, the tree's `metadata.owner` while the tree holds the
  key. The tree's `metadata.owner` must name the prefix's station (a mismatch is a defect). A
  story's station is its initiative. A `retires-flag:` in a story of another station, at any
  status, is a defect that names the story's file, and it retires nothing. A key with no station
  segment has no known owner once it leaves the tree: its declaration then retires nothing and is
  not judged.
- **The key's history stays.** Once the owner retires the key and it leaves the tree, a `done`
  (or `built`) story whose `flag:` block names it is history: the gate no longer asks for the key
  in the tree or for its two-state test. The story is never rewritten.
- **No reader may stay.** Once a declared key leaves the tree, every tracked file that still names
  it is a defect that names the file, whoever declared the retirement. A read of a missing key
  silently returns its default. Every mention counts, comments and docstrings included; only a
  module path named like the key on an `import` line or in `import_module("...")` does not. The
  gate reads every file that can act on a flag: code, configuration, workflows (`.github/`), task
  files (`pixi.toml`), site code and content (`docs-site/`), BMAD config (`_bmad/`),
  and the values (not the comments) of each initiative's `marshal-policy.toml`.
  It does not read prose (`*.md`), tests (`tests`/`test` folders, `test_*.py`, `*_test.py`,
  `conftest.py`, and JS/TS test code `*.test.ts`, `*.spec.jsx` and the like), binary files, the
  planning and history record (`_bmad-output/`, `archive/`, `docs/dreams/`, `presentations/`,
  `.agents/memory/`), `recipes/` or the spec-surface baseline. So the retiring story's own absence
  test, which must name the key, never counts.
- **What the gate cannot see is the retiring story's own checklist.** Remove these by hand, with
  the flag's reader and its tests:
  - every environment stand-in for the flag, such as a `PYFORGE_*` variable a workflow reads, and
    the script that exports it from the flag;
  - every read that builds the key from parts (an f-string, `+`). **Spell a flag key literally at
    its read site**, so the gate can find it;
  - every reader inside a class the gate never reads: build code under `presentations/`, config
    held in `*.md` frontmatter, a runtime module inside a `tests` or `test` folder, a file the gate
    takes for binary (UTF-16 text included), and any other planning-tree file a tool runs.
- **A key still in the tree** is judged as any tree key is. Declaring its retirement early
  changes nothing.

The gate guards keys that a `done` (or `built`) story's `flag:` block names. A key no block names can leave the
tree with no declaration; its removal story still declares `retires-flag:`, so the reader check
runs.

The flag inventory names a retired key by its retiring story, never by the key. The rule is
FTFLAG-CAP-2's retirement path (doctor Story 34.7), written out in that capability's text in the companion.

## How a machine reads it

`scripts/flag_rule.py` is the pure reader: `classify(path)` returns `flag`, `exempt` or
`neither` with one reason per missing field or unknown value; `is_post_rule(path)` reads the
baseline; `in_scope(spec)` is build type `feature` (`v6_type` when the file carries one, else `type`);
`in_v7_scope(kind, ...)` is a v7 Story that is no spike, no bug and not on the baseline's v7 list. It lives outside every station package and reads
the exemption list from the roster at run time. It judges nothing itself: `scripts/flag_gate_check.py`
turns a verdict into a finding. It is a repo-scope detector, so `detectors-ci` runs it, and
`pixi run -e pyforge-guild flag-gate-check` runs it alone (exit 0 clean, 1 findings, 2 when the
roster, baseline, tree or planning store cannot be read). `python scripts/flag_gate_check.py --spec <path>` judges
one story (the file the rule above picks) and prints one JSON object: `verdict` (`pass`, `warn` or `red`), `findings` and
`rule_date`, exiting 0, 0 or 1 (2 when it cannot judge).

`bmad-agent-dev` does not carry its own copy of the shape: marshal Story 74.3 added a persistent fact
under `_bmad/custom/` (in `bmad-agent-po.toml` and `bmad-agent-dev.toml`) that points here.
