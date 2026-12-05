---
name: "systemd-run-wait-prints-its-summary-as-cpu-time-consumed-2mi"
description: "Read systemd-run's CPU time with every unit (h, min, s, ms, us)"
metadata:
  type: feedback
---

systemd-run --wait prints its summary as 'CPU time consumed: 2min 13.456s' once a unit passes a minute, and -q suppresses the summary entirely. Steward 117.50's dispatched run parsed only ms and s and read every lane over one minute (19 lanes, all the heavy ones) as 0.00 CPU-seconds, which made the heaviest lanes weightless. **How to apply:** parse every number-unit pair (h, min, s, ms, us) and sum them, or read CPUUsageNSec from systemctl --user show before the unit is collected; never pass -q when the summary is the measurement.
