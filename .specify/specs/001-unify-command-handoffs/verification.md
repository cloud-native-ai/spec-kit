# Verification Log — 001-unify-command-handoffs

**Backfilled**: 2026-12-15 by the five-layer-alignment W3 follow-up batch `w3-fu-chains` (finding D3-F005, user adjudication Option 1).
**Recorded audit record**: `.specify/features/001-unify-command-handoffs.md` § Latest Review (2026-11-22 implementation audit: body 30/32, frontmatter 21/32, quickstart 15/32; legacy `Completed` retained pending explicit status decision); registry row `.specify/features.md:13` (Status `Completed`).
**Important**: Feature 001 never recorded a verification.md or a smoke record. Statuses below are derived from the recorded 2026-11-22 audit and a dated 2026-12-15 file-text re-measurement captured in `.specify/studies/five-layer-alignment/runs/r20261215T095429Z-94a2/w3-fu-chains.md`; no pass verdict is fabricated.
**Owner of the record shape**: `.specify/templates/verification-log-template.md` (status vocabulary `pass | fail | partial | blocked | deferred | unknown`).

## Backfilled vs remaining

- **Backfilled**: `plan.md` (replaced the unfilled template skeleton from `120f5e2d1`), `tasks.md`, `verification.md`.
- **Remaining (updated 2026-12-28)**: open task rows T004–T007 (body gap, frontmatter gap, quickstart coverage, malformed YAML/metadata); T008 is closed by the explicit status decision below.
- **Status decision (2026-12-28)**: legacy `Completed` reclassified to `Blocked` because final-path SC-001/SC-002/SC-003 remain partial; registry row 001 and the feature detail record `Blocked`; the `docs/usage.md` path gap is resolved as superseded by `docs/tutorials/quickstart.md` + `docs/reference/commands/`. (`.specify/features.md:13`); no smoke record was recorded; the requirements' `docs/usage.md` path is absent in the current tree (deleted in `5152b8b66`).
- **Dated re-measurement (2026-12-15, method and output in `w3-fu-chains.md`)**: 33 templates under `templates/commands/`; 30 carry `## Handoffs` (missing `decide.md`, `measure.md`, `status.md`); 21 carry a raw `handoffs:` frontmatter key; `docs/tutorials/quickstart.md` relationship table has 15 command rows; zero `## Follow Up` headings; YAML parse failure on `constitution.md` and `research.md` frontmatter; `plan.md` handoffs both carry `send: true`.
- **No smoke record**: legacy feature with partial audit coverage; omitted rather than fabricated.

## Success Criteria evaluation

```text
SC-001_status=partial
SC-001_value=recorded 2026-11-22 audit: quickstart relationship table covers 15/32 commands; 2026-12-15 re-measurement: 15 command rows in docs/tutorials/quickstart.md against 33 templates; docs/usage.md absent (deleted in commit 5152b8b66)
SC-001_note=requirements FR-001/FR-002 name docs/usage.md and coverage of all commands; neither holds in the current tree; relationship summary exists only in quickstart for 15 commands
SC-001_blocked_at=docs/usage.md absent; relationship table covers 15 of 33 templates (2026-12-15)
SC-001_reduced_measurement=count of command relationship rows in docs/tutorials/quickstart.md = 15
SC-001_reduced_measurement_run=yes
SC-001_why_reduced_insufficient=the criterion names docs/usage.md and coverage of all commands; a 15-row table in a different path does not satisfy it
SC-001_unblock=restore/point the relationship summary at the current docs path and extend it to all command templates, or record an explicit scope revision/waiver

SC-002_status=partial
SC-002_value=recorded 2026-11-22 audit: 21/32 templates carry frontmatter handoffs; 2026-12-15 re-measurement: 21/33 templates carry a raw `handoffs:` key (12 lack it); yaml.safe_load fails on constitution.md and research.md frontmatter
SC-002_note=consistency of YAML structure is not met while templates lack the key or fail YAML parsing
SC-002_blocked_at=not all templates carry handoffs; 12 of 33 lack the key at 2026-12-15; 2 templates fail YAML parse
SC-002_reduced_measurement=raw frontmatter `handoffs:` count = 21 of 33; YAML parse failures = 2 (constitution.md, research.md)
SC-002_reduced_measurement_run=yes
SC-002_why_reduced_insufficient=the criterion requires every templates/commands/*.md file to carry consistent handoffs frontmatter
SC-002_unblock=add/repair handoff frontmatter on remaining templates and validate YAML, or record an explicit waiver

SC-003_status=partial
SC-003_value=recorded 2026-11-22 audit: 30/32 templates carry `## Handoffs`; 2026-12-15 re-measurement: 30/33 carry `## Handoffs` (missing decide.md, measure.md, status.md); zero `## Follow Up` headings in templates/commands
SC-003_note=the single mechanism is in place where the body exists and no Follow Up headings remain, but three templates lack the unified body section at 2026-12-15
SC-003_blocked_at=3 templates lack `## Handoffs` (2026-12-15 re-measurement; recorded audit had 2/32)
SC-003_reduced_measurement=count `## Handoffs` headings = 30/33; count `## Follow Up` headings = 0
SC-003_reduced_measurement_run=yes
SC-003_why_reduced_insufficient=the criterion requires all templates to use the same handoff mechanism
SC-003_unblock=add the unified body section to remaining templates or record an explicit waiver

SC-004_status=partial
SC-004_value=2026-12-15 measurement: core main-path templates requirements/plan/tasks/implement carry frontmatter handoffs matching the quickstart table's primary next commands (requirements → clarify, plan; plan → tasks, checklist; tasks → analyze, implement; implement → review); implement additionally names analyze, which the quickstart next-commands cell does not list; no recorded per-SC verdict exists
SC-004_note=the primary next-step recommendation agrees for all four core commands; one optional branch (analyze on implement) is only in the template
SC-004_blocked_at=no recorded per-SC verdict and one optional next-command branch differs from the quickstart table
SC-004_reduced_measurement=4/4 core templates carry a matching primary next command; 1 extra optional branch in implement template (analyze)
SC-004_reduced_measurement_run=yes
SC-004_why_reduced_insufficient=consistency across the listed branches is not exact and the referenced docs/usage.md is absent
SC-004_unblock=align the implement template handoff or quickstart table and record the comparison

deferred_tasks=
```
