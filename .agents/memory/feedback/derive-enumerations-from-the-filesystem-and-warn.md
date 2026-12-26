---
name: "derive-enumerations-from-the-filesystem-and-warn"
description: "Derive lists of projects, homes or lines from the filesystem and warn when one is missing; never hand-enumerate"
metadata:
  type: feedback
---

A list of projects, loop homes or build lines typed by hand silently omits the newest item. Derive the structure from the filesystem, keep only editorial fields (a label, a blurb) hand-authored, and add a coverage check that warns when something that should be listed is not.

**Why:** on 2026-07-25/26 four hand-kept lists failed the same way. A fleet board showed no build line for four stations that had epics, two of them with shipped code, and a fixed list of loop-home directories hid marshal's live run after the homes moved. `scripts/fleet_scan.py` now derives both (`scan_projects` from each `tickets.toml`, `_discover_loop_homes` from the loop-home root) and `check_project_coverage` prints a WARN for a project that has an `tickets.toml` but no line.

**How to apply:** when code enumerates a family that already exists on disk (projects, Specs, stations, homes), glob for it instead of listing it. Where a judgement remains ("should this have a line at all?"), make the omission loud with a warning or a failing check, never silent.
