# Round 1, push 3: open challenge — the second estate

Perspective: the architect of a second regulated estate who receives the core six months later.

## Findings

1. The locked defaults are written for the first estate. Which of them are core and which are overlay? Change: tag each ADR
   `core` or `overlay-default` in the architecture.
2. A second estate may have no AutoSys. Change: Airflow stays `schedule=None` in the core; the AutoSys trigger is an overlay
   component; the core exposes the same trigger endpoint for any scheduler.
3. A second estate may have no StorageGRID. Change: the core speaks S3 with `endpoint_url`; StorageGRID is an overlay value only.
4. Without a machine-checked list of required overlay keys, the second estate learns by failure. Change: an overlay schema and a
   pre-apply check (becomes a Wave 0 Story).
