---
name: "sessions-that-share-a-machine-agree-on-an-order-for-their-fu"
description: "Sessions on one machine take turns with full gates, and none merges to main while another's gate runs"
metadata:
  type: feedback
---

Sessions that share a machine agree on an order for their full preflights and run one at a time, and no session merges its pull request while another session's full preflight runs. Why: the receipt check asks GitHub for the tip of main (pyforge.steward.preflight_ci.head_contains_base), so a merge during a run leaves the finished run without a receipt; and on 2026-12-24 two full preflights side by side both went red on the ticket-store lock. How to apply: before a full run, list the units with systemctl --user list-units 'pyforge-preflight-*' and send each waiting session its place; when a run ends, the session before it merges first, the next one brings main in, and then starts.

Enforcement: prose — Sessions on one machine take turns with full gates, and none merges to main while another's gate runs
