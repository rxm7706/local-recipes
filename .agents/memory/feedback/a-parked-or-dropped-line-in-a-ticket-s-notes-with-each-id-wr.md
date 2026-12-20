---
name: "a-parked-or-dropped-line-in-a-ticket-s-notes-with-each-id-wr"
description: "Park or drop an uncovered id with a Notes line naming each id; ticket-trace and chain-completeness both accept it"
metadata:
  type: feedback
---

A 'Parked:' or 'Dropped:' line in a ticket's Notes, with each id written out one by one (no ranges), makes tickets.py and ticket-trace treat those ids as intentionally uncovered, so ticket-trace --fail-unevaluable exits 0. doctor's chain-completeness source reads these lines too since doctor Story 84.7 (DOCTOR-CAP-108), through tickets.py's own parser and per initiative, so the ids are no FAIL there; its FAIL count is zero and it left the advisory set (operator ruling (ci)). Why: the BMAD v7 completion (PR 2564) parked or dropped marshal, guild and atlas ids by operator rulings (dt), (du), (ea), (dy). How to apply: only on an operator ruling, with each id written out one by one; a line on another initiative's ticket exempts nothing.
