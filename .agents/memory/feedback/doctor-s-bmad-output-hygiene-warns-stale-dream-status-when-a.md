---
name: "doctor-s-bmad-output-hygiene-warns-stale-dream-status-when-a"
description: "Before flipping a Dream to realized, run status-body-consistency: no progress or promissory phrase may stay"
metadata:
  type: feedback
---

doctor's bmad-output-hygiene warns stale-dream-status when a Dream still reads 'specified' while every entry of its station's ticket tree is done. But flipping it to 'realized' makes doctor's status-body-consistency fail if the Dream's body still carries progress phrases (for example '737 of 775 stories') or promissory language, and the doctor live tests run that source on the real tree. In the BMAD v7 completion warden's Dream flipped cleanly; doctor's (3 phrases) and herald's (15) had to be reverted. How to apply: run 'python -m pyforge.doctor.sources status-body-consistency' after the flip; trim the phrases first; the Dreams README row moves with the frontmatter and needs a scoped guild/pyforge-charter stamp.
