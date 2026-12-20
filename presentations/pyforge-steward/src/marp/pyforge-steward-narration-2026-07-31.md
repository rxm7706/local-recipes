# Narration script — PyForge Steward

> The speaker notes of `PyForge Steward.dc.html`, scene by scene; rewritten with the deck.

## Scene 01 — Cover

One line: Steward runs the estate the factory stands on — Mason ships artifacts and stops at the registry, Doctor observes and prescribes, Steward provisions, deploys and operates. It owns Deployment and Operations, the lifecycle stage where Privilege Drift lives.

## Scene 02 — Act I — The Provisioner

Act I: the stage Steward owns. The Implementation view names Deployment and Operations a first-class lifecycle stage; Steward is the station that runs it, so nothing the factory stands on is left to habit.

## Scene 03 — Privilege drift

Mindset one: no privilege outlives its deployment. The case the Spec names: a registry API key attached to every outbound request regardless of host. A Doctor finding, a Steward fix, and a named regression test that keeps it closed; the key lifecycle is Steward's.

## Scene 04 — Budgets are governance

Mindset two: resource governance a machine can read. A ceiling is declared with budget set — 1500usd per month is the contract's example — and budget check answers not-configured, exit 3, until a real metered spend source exists. Declared, not enforced, until there is spend to enforce against.

## Scene 05 — Act II — The duties

Act II: the duties and the one CLI that carries them.

## Scene 06 — The duties and the CLI

The duties, grouped: the machine and its environments; the site, the platform and the cluster; the keys and the host's own hands; the ceilings, the ticket trees and CI; the BMAD core, the suite and the cutover's ledger. On the right, real commands from the station's contract. Every duty returns frozen evidence; only main owns the exit code.

## Scene 07 — Act III — Run by verbs

Act III: every estate chore is a named duty that returns evidence, so it can be run by an operator, an agent or a harness the same way.

## Scene 08 — The estate, run by verbs

Three surfaces. The Pages site: pages build checks it, pages deploy triggers one run of the one workflow, and the live site's hash decides whether anything deploys. The pixi estate: any environment by name, environment.yaml held to pixi.toml, and the pins moved on one policy with a cadence gate. The routing: every duty inherits the one resolver in _http.py, and air-gap parity is a failing check on the platform.

## Scene 09 — Deploy services, not artifacts

The differentiator versus Mason: Mason's job ends when the artifact reaches the registry. Steward's starts there — the Pages site, the platform on its chart with an OpenShift overlay, and NKP on kind next: hardened, budgeted, keyed, observed and answered-for when it breaks.

## Scene 10 — Keep the lights on

Close on the creed: nothing the factory needs is missing, and nothing it no longer needs stays privileged. Provision the line, hold the keys, keep the lights on.
