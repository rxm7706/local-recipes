# Narration script — PyForge Genesis

> Extracted from the speaker notes (`data-speaker-notes`) of `project/PyForge Genesis.dc.html`; edit the notes there and re-extract with the deck.

## Scene 01 — Cover

The master vision deck. One line: PyForge is a Dream-to-Code factory — everything starts with a raw human aspiration, and a Guild of Smiths, one per station, carries it to shipped, validated code. This deck is the Charter's own deck; each station has its own chapter deck.

## Scene 02 — Act I — The Dream

Act I: the problem and the model. What a Dream is, and why the whole model starts there rather than with a ticket or a spec.

## Scene 03 — Tier 0 — where work starts

A Dream lives in docs/dreams — Tier 0, upstream of everything. Each station has one Dream, and a new capability is a dated entry appended to it. It holds the why; bmad-agent-po distills the Spec, the what, into the station's initiative ticket; code follows. The status names the act that completed: dreamt, pitched, specified, realized, archived.

## Scene 04 — Dream → Deck → Spec → Code

The cadence: Herald touches the Dream first and renders the deck — cheap visual alignment before expensive commitment. bmad-agent-po distills the same Dream into the Spec, the initiative ticket's capability lines; a numbered story precedes any code; the factory builds from the contract. Deck before spec; spec before story; story before code.

## Scene 05 — Act II — The Guild

Act II: the cast. The Smiths, one per station, each holding a lifecycle stage and the independent verdict over it — and each with its own chapter deck in this same design system.

## Scene 06 — The Smiths and their mottos

The Guild at a glance, each Smith with its motto. Herald proclaims and bookends the pipeline; Marshal runs the line; Atlas maps; Warden guards; Mason binds and ships; Doctor keeps it alive; Scribe keeps what the team knows; Steward provisions, holds the keys and keeps the lights on. Each station's chapter deck lives under presentations/, one folder per station.

## Scene 07 — The SDLC, staffed

Every lifecycle phase has an owner station, a command grammar and a wielded skill. Every station, Mason included, has its own station skill; the packaging craft skill is shared by every Smith who touches a recipe. Steward owns deployment and operations.

## Scene 08 — Act III — Running the line

Act III: running the line. How far the agents are trusted, and how a Dream moves through every station in one supervised loop.

## Scene 09 — The autonomy gradient

Autonomy is a gradient L1 to L5, not a leap of faith. L3, conditional with context gates, is the production ceiling running here: unattended story loops inside machine-readable bounds, and anything unsafe escalates to a human instead of being guessed. The level is set per story.

## Scene 10 — The Master Pipeline

The full automation loop, in each station's real grammar: Doctor checks the machinery before the run; Herald re-derives the vision deck from the repository; Marshal dispatches the story from the Spec; Atlas runs its pipelines; Warden scans; Mason builds and ships, a dry run until the operator says yes; Doctor keeps monitoring; Herald records the success claim and the notices. Supervised end to end by Marshal, opened and closed by Herald.

## Scene 11 — Act IV — The product

Act IV: the product. What the model is today — a real package per station, one grammar each, and the deck family that tells it.

## Scene 12 — One grammar per station

Each station is a real package with a real command grammar, its own environment, its own station skill, its own portal and an MCP face — and each says what it refuses. The refusals keep one station from quietly becoming a second copy of another.

## Scene 13 — The deck family

How the deck family hangs together: this deck is the Charter's; each station deck is one chapter, and the unifying-strategy deck tells the fleet's strategy — all in the shared Modernist system. Decks are authored in the repository; published Claude Artifacts are where people view, comment and edit; a wanted edit comes back by hand at the next refresh run, and a check holds every deck to the tree.

## Scene 14 — Act V — Where it runs

Act V: who it serves and where it runs — any framework, two repositories, and any repository that adopts the model.

## Scene 15 — Portable by construction

The portability contract: the Dream and the neutral Spec are the shared layers every framework can consume; decomposition and execution are per-framework. BMAD produces the Spec, but CrewAI, Agno, LangGraph or Devin can start from the same Dream or the same Spec — and be verified against the same oracle. No vendor lock, by construction.

## Scene 16 — Two roots — A writes, B regenerates

PyForge lives in two repositories. A, this one, local-recipes, is the control plane, the oracle and the root of record, and it is never archived. B, python-foundry, is the lasting root: it reads A at a pinned commit and regenerates each station from its foundry seed, the Dream, the initiative ticket and that ticket's memlog — never by moving code. Every capability crosses by its mode in the capability ledger; there is no move mode. The flag pyforge.cutover_root still names A, and only the operator flips it, by hand.

## Scene 17 — Installed anywhere

The operating model is installable: a greenfield repository born Dream-first, or a brownfield repository adopting the tiers and the Guild without disturbing what already runs. This repository is itself a brownfield adoption. The record of the model lives with the Charter; the installer is Marshal's to run.

## Scene 18 — Act VI — The road ahead

Act VI: the road ahead — what runs now, what comes next, what is named and deliberately not built, and the creed.

## Scene 19 — Now · next · later

Now: every station runs as a real package with its own grammar, skill, portal and MCP face; gated story loops are the production ceiling; the whole chain is checkable, and every deck is held to the tree. Next: the Guildhall referent, the one constitutional claim still unbacked, and the cutover's switch, which only the operator flips. Later, named and deliberately not built: a station beyond the roster, rewriting the Charter into a Spec, and Warden's vision axes.

## Scene 20 — Build More Architect Dreams

Close, the creed: the factory exists so that more Dreams get built — captured by Herald, run by Marshal, mapped by Atlas, guarded by Warden, bound by Mason, kept alive by Doctor, remembered by Scribe, provisioned by Steward. Everything starts with a Dream. Write yours in docs/dreams.
