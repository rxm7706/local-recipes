# `.claude/memory/` — Team Memory

## Purpose

Checked-in, version-controlled memory shared by every developer and every
agent session working in this repo — the destination for decisions,
project state, and reference material that would otherwise stay trapped in
one person's user-local auto-memory
(`~/.claude/projects/<encoded-path>/memory/`), invisible to anyone else who
clones the repo. Written with the `scribe` CLI
(`src/shared/packages/pyforge-scribe/`) and loaded into every session via
root `CLAUDE.md`'s `@.claude/memory/MEMORY.md` import.

## Relationship to user-local auto-memory

This layer is **additive and selective**, never a replacement. User-local
auto-memory keeps per-user nuance (tone/terseness preferences, personal
working habits) exactly as it is today. `.claude/memory/` holds only what
would benefit a brand-new contributor on their first session (see
Team-relevance test below) — reusing the same frontmatter schema
byte-compatibly so moving an entry between the two layers is mechanical,
never a translation.

## Schema

Every `.claude/memory/<type>/*.md` file has YAML frontmatter:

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

`type` selects the subdirectory the file lands in: `feedback/`,
`project/`, or `reference/`.

## The two tiers: `MEMORY.md` and the hubs

Every session imports `MEMORY.md`, so every line of it is a cost every session
pays. It lists hubs only: one line per hub under its `## Feedback`,
`## Project` and `## Reference` headings, each saying when to read the hub:

```markdown
- [CI workflows](hubs/ci-workflows.md) — read before editing a workflow or a CI job's triggers
```

A hub, `hubs/<name>.md`, is read on demand. It lists its records under
`## Entries`, one line per record, the description being the rule itself:

```markdown
# CI workflows

Read when: editing .github/workflows/ or a job's triggers.

## Entries

- [slug](../feedback/slug.md) — the rule, at most 120 characters
```

The line's text is the record's `--description`. The flag is optional to the CLI, but
pass it every time: without it capture uses the start of `--text`, which rarely states
the rule.

Every record is linked from exactly one hub. Each type has its own hub
(`hubs/feedback.md`, `hubs/project.md`, `hubs/reference.md`), which a capture
uses unless `--hub` names a topic hub. A new hub is a deliberate hand edit:
add the file and its line in `MEMORY.md`. `scribe recall --mode memory`
searches every record, whichever hub lists it.

`src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_index.py`
holds the shape (spec-pyforge-scribe CAP-36): `MEMORY.md` within 60 lines and
linking hubs only, each hub linked once and within 200 lines, every record
linked from one hub. The budget is the tokens the import costs, and Claude
Code's warning past 200 lines per instruction file. Claude Code truncates only
its own auto-memory `MEMORY.md` (200 lines or 25 KB), never an `@` import.

## Team-relevance test

Before anything lands here, it passes one heuristic: **"Would a
brand-new contributor to this repo, on their first session, without ever
having talked to me, benefit from this rule?"** Yes → belongs in
`.claude/memory/`. No → stays in user-local memory only.

Two kinds of text never pass it, whatever their value on the day:

- **A landing receipt** — what merged, its PR and commit. Git, the sprint
  ledger, the story spec and the Dream's realization log hold that.
- **A trap episode** — "the traps met doing X". Capture each reusable rule it
  holds as a record of its own, under the hub of its topic, and leave the
  episode to the PR and the memlog.

A rule that a check already enforces, or that a governed document already
states, is not captured again; the check or the document is its home.

## Promotion workflow (Story 1.3)

`scribe capture --type <type> --text "<text>" --description "<rule>" [--hub <name>]` (Story 1.1; `--hub`, Story 37.3; `--description`, Story 37.4) is a **direct**
capture — verbatim, at the moment a decision is made, with no scan of
existing memory.

`scribe capture --promote [--source <dir>]` scans a user-local auto-memory
directory (default: Claude Code's per-project
`~/.claude/projects/<encoded-path>/memory/`, derived from the current
working directory; override with `--source` if the auto-detected path is
ever wrong), classifies each entry — `team-relevant` / `personal` /
`already-promoted` / `stale`, against the team-relevance test above —
mechanically rewrites the `team-relevant` ones into team voice (no LLM or
network call: strips first-person "I prefer"/"I want" framing, drops "(the)
user prefers" framing, drops parenthetical asides containing a bare
git-short-hash), and prints the full proposal (target path, rewritten
content, `MEMORY.md` line). Nothing is written until you confirm — decline
and it exits cleanly with zero files changed, the source user-local file
left byte-for-byte untouched. On confirmation each promoted entry's source
file is rewritten to a pointer stub (next section).

## Pointer stubs (Story 1.4)

A promoted user-local entry is not deleted — once its content is written
under `.claude/memory/`, the source file is rewritten in place to a pointer
stub: `promoted: true` frontmatter (+ an ISO `promoted_date`) and a
one-line redirect body (`` Promoted to `.claude/memory/<type>/<slug>.md`
on <date>. ``). The original body content is not preserved in user-local
memory after promotion.

Re-running `scribe capture --promote` against the same source directory
classifies any stubbed entry `already-promoted` and skips it — no
re-proposal, no re-write, no duplicate `.claude/memory/` file. Promotion is
therefore safe to re-invoke.

## When to prune

Humans decide. When a rule becomes obsolete (a skill changes, a project
ships or gets retired, a check starts enforcing it), move the record with
`git mv` to `archive/.claude/memory/<type>/` and remove its line from its
hub — standard git workflow, no tooling required. Nothing is deleted
(CHAIN-STANDARD § 11); a record a live surface cites (an instruction file,
a test, a script, a docs page) keeps its path, and a dated record that
cites a moved one resolves at `archive/<original path>`.
