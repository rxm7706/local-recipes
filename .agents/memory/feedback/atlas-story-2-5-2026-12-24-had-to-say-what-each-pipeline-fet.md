---
name: "atlas-story-2-5-2026-12-24-had-to-say-what-each-pipeline-fet"
description: "Measure a pipeline's fetches from the logs of runs CI already made, before any live run"
metadata:
  type: feedback
---

Atlas Story 2.5 (2026-12-24) had to say what each pipeline fetches again. A live run sends requests to outside hosts, which needs the operator's explicit ask. It was not needed: the weekly workflow kedro-viz-publish.yml had already run the pipelines three times, and Kedro's log gives a timestamp to every 'Loading data from', 'Saving data to' and 'Running node' line. gh run view --job <id> --log, parsed so that a step lasts until the next step's line, gave the seconds of each of 69 catalog entries; the steps added up to Kedro's own total within a second. The datasets' own lines gave the counts (candidates eligible, identifiers asked, the cache's refusal). Three things to get right: rich wraps a long dataset name across lines, so rejoin it before matching; count only load, node and save steps, not the 'Completed N out of M' lines; and take every entry the run touches, not only the direct inputs of the nodes in question, or the sources behind intermediate tables are missed (the Story's first review sent it back for that).

Enforcement: prose — this record
