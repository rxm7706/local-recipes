---
name: "steward-story-117-55-recorded-717-pre-shell-py-launches-at-7"
description: "Gate a serial module's saving on a serial measurement; a per-launch cost recorded under xdist overstates it"
metadata:
  type: feedback
---

Steward Story 117.55 recorded 717 pre-shell.py launches at 74 ms each inside the pyforge-doctor-scripts-test lane (xdist, with the recorder's overhead), and Story 117.56 gated the module run alone without xdist at 40 CPU-seconds from that figure. Measured, a launch without xdist costs about 55 ms and the module saved 34.4 CPU-seconds, so the gate was amended to 30 by the operator, while the lane under xdist saved 73.7 CPU-seconds, twice the serial saving (2026-12-05). Before writing a gate for a run shape, time one launch in that shape; contention under xdist inflates per-process CPU, and subprocess categories carry their children's CPU (the hook's own git calls stay after an in-process cut).
