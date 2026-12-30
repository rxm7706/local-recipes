---
name: "story-96-2-could-not-edit-docs-governance-guild-roster-json"
description: "Keep retired flag-exemption grandfather lists on the flag-rule baseline when the roster file is operator-owned"
metadata:
  type: feedback
---

Story 96.2 could not edit docs/governance/guild-roster.json: the session hook treats that file as operator-owned. The retired exemption values and the Stories that already carried them were stamped on docs/governance/flag-rule-baseline.json instead.

Enforcement: prose — flag_rule.load_retired_exemptions
