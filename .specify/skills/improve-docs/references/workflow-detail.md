# Workflow detail — improve-docs

Per-step detail behind `SKILL.md` workflow steps 2, 4 and 6: the remaining admissible evidence sources, the trace-record reading discipline, the in-run update route, and the report reading. Diagram semantics — the verdict vocabulary, reason table and per-face step sequence — stay owned by [`create-docs/references/diagram-obligation.md`](../../create-docs/references/diagram-obligation.md), and the capability's routing criteria and delivery contract by `skills/external/draw-diagram`.

## Evidence sources

Other admissible evidence: a `/speckit.review` finding, a `memory-recall` hit, a distilled `.specify/history/` lesson, a user correction in this session, or a **verified** staleness signal — a path, command, flag, count, or version the document asserts that no longer holds. Verify each such claim against the repository (does the path exist? does `--help` still list the flag?) and record what you checked.

## Traceability record

Reading discipline for the trace record `docs/.speckit/runs/*-diagram-trace.json`, before deciding anything in the evidence step:

It is evidence of a fact, not a to-do list: a document with an entry is not thereby "up to date", and a document without one is not thereby wrong. What the record settles is ownership — which source file a content change has to travel to, and which engine that file's re-render must keep. Locate the entry by the document's own path; never guess the newest record. The judgement that turns this evidence into a verdict is `docs-utils.py --action obligation --only <this document>`, whose verdict vocabulary and reason table are written once, beside the engine that emits them, in [`create-docs/references/diagram-obligation.md`](../../create-docs/references/diagram-obligation.md), and are quoted nowhere here.

## In-run update

The update route for a Diagram-sync hit in `SKILL.md` step 4:

**On a Diagram-sync hit** the diagram travels with the edit, under the flow obligations the producing flow already carries: the entry the evidence step read names the source to change and the engine layer to keep, so an existing diagram is updated through its recorded engine and is never re-routed; a document that owns no diagram yet goes through the `draw-diagram` capability by path (`skills/external/draw-diagram`) rather than through anything improvised here.

## Report reading

The run report, after step 5's obligation check:

The report also carries the diagram reading it verified above: the verdict and reason the checker returned for this document, and — when the run touched a diagram — the four things a later reader needs in order to find it again: the source path, the rendered face path(s), the document's own reference line, and the trace-record path. A run that says "improved" while this reading is missing is claiming a result it did not measure.