---
name: "never-delete-skip-xfail-loosen-to-nothing-or-baseline-withou"
description: "Never delete, skip, xfail or loosen a test to pass a lane; restate a changed fact and keep it failing on a break"
metadata:
  type: feedback
---

Never delete, skip, xfail, loosen to nothing or baseline without a reason a test, to get a lane green. A test that pins a fact a change made untrue is restated to the true fact, with one docstring sentence saying why, and must still fail on a planted break.

**Why:** a test that passes because it no longer checks anything hides the regression it was written for, and a reviewer reading a green lane cannot tell.

**How to apply:** for each test you change, show it red on a planted break before you commit it; a test that cannot be kept is the reviewer's and the lead's decision, named in the hand-back, never a quiet removal.

Enforcement: prose — this record
