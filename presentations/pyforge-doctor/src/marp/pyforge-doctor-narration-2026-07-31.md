# Narration script — PyForge Doctor

> The speaker notes of `PyForge Doctor.dc.html`, scene by scene; rewritten with the deck.

## Scene 01 — Cover

One line: Doctor is the health and diagnostics authority of the PyForge factory — sound machinery before the run, a finger on the fleet's pulse after the ship, and the standing verdict on every other station's artifacts. Its instruments already exist across conda_forge_atlas and Warden; Doctor is the consolidation.

## Scene 02 — Act I — The Physician

Act I: who Doctor is. It verifies the machinery is sound before the factory runs, and keeps monitoring the shipped estate afterward — diagnosing faults early, prescribing the fix before an outage.

## Scene 03 — Preventive vigilance

Mindset one: a fault caught in triage is cheaper than one caught in production. The self-check runs before the factory spins — a missing engine fails fast, never mid-build, and an unscoped credential is reported before anyone's run needs it.

## Scene 04 — Continuous pulse

Mindset two: never one-and-done. Once packages ship, Doctor keeps watching — staleness, new advisories, abandonment, adoption and upstream lag — surfacing regressions the moment they appear.

## Scene 05 — Act II — The practice

Act II: the practice — the duties and their CLI.

## Scene 06 — The duties

The duties and their CLI: pre-flight diagnostics before the factory spins; continuous fleet monitoring across the shipped estate; and remediation guidance — findings translated into partitioned, ranked worklists with a named root cause.

## Scene 07 — Act III — Organs that already beat

Act III: Doctor is the consolidation of instruments the factory already runs — not an invention from scratch.

## Scene 08 — Existing instruments

The instruments Doctor unifies: the conda_forge_atlas health surface (feedstock-health, staleness-report, behind-upstream), the conda_forge_atlas advisory and lifecycle watch (cve-watcher, release-cadence, adoption), and Warden's engine self-check, called as a library. One bedside manner over all of them.

## Scene 09 — Prescriptions, not reports

The differentiator: Doctor never stops at a finding. With --prescribe every finding is partitioned into actionable, blocked or accepted-risk; the actionable set is ranked — KEV first, then EPSS, then the smaller upgrade lag — and each prescription names its root cause.

## Scene 10 — The standing verdict

The station that builds an artifact is never the final word on it. Every detector whose subject is another station's artifact is a Doctor source, barred from importing the station it judges: the Marshal's plans and chain first, then the requirement arrows, the frozen paths, the capability ledger and the writer lock, then steward's CI surfaces, the Pages site and herald's decks.

## Scene 11 — Operability, not policy

Doctor's exit code answers whether the machine can run, never whether the code may merge: zero when no finding fails, two on a failing finding, a usage error or a refused actuator, one-thirty when interrupted. A warn never changes the exit. Findings stay advisory or become Warden inputs; the merge bar is the detector aggregate's verdict, not Doctor's.

## Scene 12 — Keep the ecosystem alive

Close on the motto: check the vitals, diagnose the fault, keep the ecosystem alive. The factory only stays autonomous if something is always watching its health.
