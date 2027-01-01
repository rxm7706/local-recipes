# `.agents/memory/` — Team Memory

## Purpose

Checked-in, version-controlled memory shared by every developer and every
agent session working in this repo — the destination for decisions,
project state, and reference material that would otherwise stay trapped in
one person's user-local auto-memory
(`~/.claude/projects/<encoded-path>/memory/`), invisible to anyone else who
clones the repo. Written with the `scribe` CLI
(`src/shared/packages/pyforge-scribe/`) and loaded into every session via
root `CLAUDE.md`'s `@.agents/memory/MEMORY.md` import, and into the other harnesses
through their own always-on surfaces (`scripts/harness_projection.py` renders and
checks each; `docs/how-to/configure-your-coding-agent.md` lists them).

## Relationship to user-local auto-memory

This layer is **additive and selective**, never a replacement. User-local
auto-memory keeps per-user nuance (tone/terseness preferences, personal
working habits) exactly as it is today. `.agents/memory/` holds only what
would benefit a brand-new contributor on their first session (see
Team-relevance test below) — reusing the same frontmatter schema
byte-compatibly so moving an entry between the two layers is mechanical,
never a translation.

## Schema

Every `.agents/memory/<type>/*.md` file has YAML frontmatter:

```yaml
---
name: kebab-case-slug
description: "One-line description."
metadata:
  type: feedback   # feedback | project | reference
---
```

This is the CURRENT live auto-memory frontmatter shape — `type` **nested**
under a `metadata:` key, not a flat `type:` field — verified against
on-disk auto-memory entries (not just the architecture doc's flatter
shorthand). `pyforge.scribe.models.CaptureRecord` isolates the
(de)serialization of this exact shape in one place
(`to_frontmatter()`/`from_frontmatter()`), so a future upstream schema
change only has to touch that one module.

The body below the frontmatter is free-form markdown. For a direct
`scribe capture` it is the raw `--text` verbatim — no team-voice rewrite,
no `Why:`/`How-to-apply` structuring. A *promoted* entry (`scribe capture
--promote`, Story 1.3) is rewritten in team voice instead; direct capture
is deliberately fast and unstructured.

One line is not free-form: a `feedback` record's text ends with its enforcement line,
`Enforcement: <detector|hook|prose> — <enforcer>` (§ Currency below).

This tree is public, so no capture writes a secret-shaped value (Story 46.2,
SCRIBE-CAP-40): a `--text` or `--description`, or a promoted note, that holds a token, a key, a
password assignment or a private-key block exits 2 before any write, naming the
pattern and the line and never the value. The patterns are steward's declared table
(`_SECRET_PATTERNS` in its `keys.py`, the one `steward keys audit --secrets` reads) plus a
`password-assignment` pattern scribe adds; `src/shared/packages/pyforge-scribe/src/pyforge/scribe/secret_scan.py`
reads the table from that file, so a pattern steward adds reaches a capture with no change here.

`type` selects the subdirectory the file lands in: `feedback/`,
`project/`, or `reference/`.

## The two tiers: `MEMORY.md` and the hubs

Every session imports `MEMORY.md`, so every line of it is a cost every session
pays. It lists hubs only: one line per hub under its `## Feedback`,
`## Project` and `## Reference` headings, each saying when to read the hub:

```markdown
- [CI workflows](hubs/ci-workflows.md) — read before editing a workflow or a CI job's triggers
```

A hub is read on demand with `scribe hub <name>`. The listing is derived from
the records under `## Entries`, one line per record, the description being the rule itself:

```markdown
# CI workflows

Read when: editing .github/workflows/ or a job's triggers.

## Entries

- [slug](../feedback/slug.md) — the rule, at most 120 characters
```

The line's text is the record's `--description`. The flag is optional to the CLI, but
pass it every time: without it capture uses the start of `--text`, which rarely states
the rule.

A feedback record ends with one `Enforcement: <detector|hook|prose> — <enforcer>` line that names what enforces its rule: a merge-bar check, a session-hook denial row, or prose only. Capture writes it: `--enforcement "<tier> — <enforcer>"` names the check or the denial row, and a feedback record given none gets `Enforcement: prose — <its description>` (a promotion writes through the same path). A line already in `--text` is written in that one form (`-`, `--` or extra spaces become one space either side of an em dash); two lines or an invalid one exit 2, and a promotion checks every note's line before it writes any, naming each bad note. A project or reference record carries the line only when one is given.

Every record is linked from exactly one hub. Each type has its own hub
(`hubs/feedback.md`, `hubs/project.md`, `hubs/reference.md`), which a capture
uses unless `--hub` names a topic hub. A new hub is a deliberate hand edit:
add the file and its line in `MEMORY.md`, then run
`python scripts/harness_projection.py --write` and `git add -f` the copies it
names, since the Cursor and Copilot copies of the index are rendered from it.
`scribe recall --mode memory` searches every record, whichever hub lists it.

`src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_index.py`
holds the shape (SCRIBE-CAP-36): `MEMORY.md` within 60 lines and
linking hubs only, each hub linked once and within 200 lines, every record
linked from one hub. The budget is the tokens the import costs, and Claude
Code's warning past 200 lines per instruction file. Claude Code truncates only
its own auto-memory `MEMORY.md` (200 lines or 25 KB), never an `@` import.

## Team-relevance test

Before anything lands here, it passes one heuristic: **"Would a
brand-new contributor to this repo, on their first session, without ever
having talked to me, benefit from this rule?"** Yes → belongs in
`.agents/memory/`. No → stays in user-local memory only.

Two kinds of text never pass it, whatever their value on the day:

- **A landing receipt** — what merged, its PR and commit. Git, the sprint
  ledger, the story spec and the Dream's realization log hold that.
- **A trap episode** — "the traps met doing X". Capture each reusable rule it
  holds as a record of its own, under the hub of its topic, and leave the
  episode to the PR and the memlog.

A rule that a check already enforces, or that a governed document already
states, is not captured again; the check or the document is its home.

`scribe capture --promote` applies the first two exclusions mechanically (Story 46.2): a note it
classifies `receipt` (its description, or most of its lines, says what merged, landed or closed) or
`spent` (a project note whose own text marks its state finished or an in-flight handoff) is
listed in the proposal with the rule that fired and is never proposed. A note's author opts back in
with `hub: <name>` (the note is filed on purpose) or `promote: true` in its frontmatter: both are read
before the two checks, and the proposal names the opt-out. The rest is the human's call at the confirm step.

## Promotion workflow (Story 1.3)

`scribe capture --type <type> --text "<text>" --description "<rule>" [--hub <name>] [--enforcement "<tier> — <enforcer>"]` (Story 1.1; `--hub`, Story 37.3; `--description`, Story 37.4; `--enforcement`, Story 46.2) is a **direct**
capture — verbatim, at the moment a decision is made, with no scan of
existing memory.

`scribe capture --promote [--source <dir>]` scans a user-local auto-memory
directory (default: Claude Code's per-project
`~/.claude/projects/<encoded-path>/memory/`; override with `--source` if the
auto-detected path is ever wrong). Every worktree of a repository shares the one folder that
the repository's **primary checkout** names, so the default is derived from that checkout (the
`commondir` of a linked worktree's `.git`), never from the working directory, and the command
works from any worktree. It classifies each entry — `team-relevant` / `personal` /
`already-promoted` / `stale` / `receipt` / `spent`, against the team-relevance test above —
mechanically rewrites the `team-relevant` ones into team voice (no LLM or
network call: strips first-person "I prefer"/"I want" framing, drops "(the)
user prefers" framing, drops parenthetical asides containing a bare
git-short-hash), and prints the full proposal (target path, topic hub and why, rewritten
content, hub line). A secret-shaped value in a note refuses the whole promotion with exit 2
before the proposal is shown. Nothing is written until you confirm — decline
and it exits cleanly with zero files changed, the source user-local file
left byte-for-byte untouched. On confirmation each promoted entry's source
file is rewritten to a pointer stub (next section).

Each promoted rule is filed under a **topic hub**, never only its type's hub: the hub a note
names in its frontmatter (`hub: <name>`; an unknown name classifies the note `stale` and lists the
hubs), else the hub whose title and `Read when:` line match the note's words firmly (at least two of the
hub's own words, ones no other hub shares, in the note's description or name; the proposal names the words),
else the type's own hub, which is where a thin match falls. To file a note elsewhere, add `hub: <name>` to the
private note's frontmatter.

`scribe promotion-lag [--source <dir>] [--limit N]` reports how long the notes `--promote` would
propose have waited: a summary (count, median and oldest age in days) and the oldest `N` notes
(default 10; 0 lists every one), each with its age, from the note's `modified:` stamp or its file time.
It also counts the notes left out as `receipt` or `spent`, so a hidden note is countable, and names a note it cannot read (not UTF-8 text) and skips it; `--promote` lists such a note as `stale`, `unreadable`, and goes on. It is advisory
(operator ruling 2026-12-19 (em), "At session close, advisory"): it writes nothing, exits
0 however long a note has waited, runs in no CI job, and the pre-push hook
(`scripts/pre_push_preflight.sh`) prints it after a green `pr-preflight` through the pixi task
`scribe-promotion-lag` without letting it change the push's verdict.

## Pointer stubs (Story 1.4)

A promoted user-local entry is not deleted — once its content is written
under `.agents/memory/`, the source file is rewritten in place to a pointer
stub: `promoted: true` frontmatter (+ an ISO `promoted_date`), a one-line redirect
(`` Promoted to `.agents/memory/<type>/<slug>.md` on <date>. ``), and, since Story 46.2, the
note's original body below that line, byte for byte. The team record carries the team-voice
rewrite; the private note keeps its own words.

Re-running `scribe capture --promote` against the same source directory
classifies any stubbed entry `already-promoted` and skips it — no
re-proposal, no re-write, no duplicate `.agents/memory/` file. Promotion is
therefore safe to re-invoke.

## Retired planning artifacts

Since the move to BMAD v7, a live rule never sends a session to an artifact
the move retired: the v6 Spec, story and ledger files, the removed planning
skills, the project switch script, the two 6.x reference files, or a path
below `.claude/skills/` (every skill is real under `.agents/skills/`, and git
neither stages nor diffs a path below a link).
`src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_retired_names.py`
holds the rule (SCRIBE-CAP-38): it reads every line of
`MEMORY.md` and of each hub, and each record's description and *How to
apply* (a `project` record's description only), and fails, naming the file
and the name, on a name from the closed list in
`src/shared/packages/pyforge-scribe/tests/meta/data/team_memory_retired_names.toml`;
a *Why* paragraph and `archive/.claude/memory/` stay as written. The same
file's kept list names the files that still carry such a name, each with its
reason (Story 44.9 left only records kept as written, a ruling or a rule held until
the Tier-3 feed retires, and the hub lines that carry their descriptions), and only
shrinks: when a file stops naming a retired artifact, remove its name from
the row in the same change.

## Currency: cited paths and the enforcement line

`src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_currency.py` holds
the rule (SCRIBE-CAP-41; operator ruling 2026-12-19 (ek), principles P2 and P4). It
reads every record under `feedback/`, `project/` and `reference/` (never the archive)
and fails, naming the record, on:

- **A cited path that is gone.** A backticked span, a fenced line or a link that names
  a path whose first segment is a top-level entry of the tree (`docs/…`, `scripts/…`,
  `src/…`) cites it; a `:line` suffix, a `#anchor` and a `::test` suffix are cut first,
  and a path with a placeholder or glob (`<name>`, `*`, `{a,b}`) names no one file.
  A path `.gitignore` covers (a build folder, a Tier-3 link, a runtime stub) is not
  judged, and nor is a retired name of the closed list above: that test judges those.
- **An enforcement line that is missing or wrong.** A `feedback` record ends with one
  line, `Enforcement: <tier> — <enforcer>`, and a record of another type may carry one:
  - `detector` names a detector `scripts/detectors.py` registers (its script name,
    its doctor-source name or its pixi task), or the path of a `test_*.py` or
    `*_check.py` file inside the repository that exists. A registered detector may
    be advisory: the tier says what checks the rule, not that a failure blocks a merge.
  - `hook` names an `id` under `session_denials` in `docs/governance/guild-roster.json`.
  - `prose` says nothing but the record enforces the rule; write `Enforcement: prose —
    this record`.
  - Several enforcers of one tier are separated by commas, and each must resolve.
  Prefer the tier that binds the most harnesses: a detector, then a hook, then prose.

`tests/meta/data/team_memory_currency_kept.toml` is the kept list: one row for each
record the check lets through, with its reason. A row with `holds = "enforcement"` is a
`feedback` record that predates the tier rule and has no line yet; a row with
`holds = "path"` is a record kept as written that cites a path the tree no longer has.
The list only shrinks: a row whose record has gained its line, no longer cites the path
or has moved fails the test, and the test bounds the row count (`KEPT_ROW_LIMIT`), so
remove the row and lower the bound in the same change. Give an old record its line
when you touch it; never add a row for a record you could correct.

## When to prune

Humans decide. When a rule becomes obsolete (a skill changes, a project
ships or gets retired, a check starts enforcing it), move the record with
`git mv` to `archive/.agents/memory/<type>/` and remove its line from its
hub — standard git workflow, no tooling required. Nothing is deleted
(CHAIN-STANDARD § 11); a record a live surface cites (an instruction file,
a test, a script, a docs page) keeps its path, and a dated record that
cites a moved one resolves at `archive/<original path>`. A record pruned
before the move to this neutral home (2026-12-19, Story 46.5) stays under
`archive/.claude/memory/`, as written.
