---
name: "a-brief-pre-assigns-every-id-the-session-it-starts-may-mint"
description: "A brief pre-assigns every id its session may mint, read from the tree and every open side branch, never main alone"
metadata:
  type: feedback
---

A brief pre-assigns every id the session it starts may mint: CAP, REQ, Epic and Story numbers and DW rows. Read the highest id first in the live tree and on every open side branch (git log origin/main..<branch> for each), never on main alone, and write the assigned ids into the brief.

**Why:** on 2026-12-19 two side sessions, each told to mint the next id, branched from the same main and both minted DOCTOR-CAP-108; a third session's own sub-session minted STEWRD-CAP-201, Epic 167 and Story 167.1 while the lead's builder minted the same ids on another branch. Sessions cannot see each other's trees.

**How to apply:** a session that needs an id its brief did not give stops and asks the lead for one. This extends parallel-mint-agents-brief, which covers chain-mint agents only; ruling (ek) of 2026-12-19, principle P5, adds an id-mint collision check across open branches (doctor Story 86.1).

Enforcement: prose — this record
