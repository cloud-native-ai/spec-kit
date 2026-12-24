# Repair Requirement — `059-exec-quant-recording#M-01`

> Carried via B: `verdict/verdict-summary.md` § 7 — `### \`059-exec-quant-recording#M-01\``（A record pointer and failure detail carried by B; C consumes only B）

- **source_spec**: 059-exec-quant-recording
- **claim_pointer**: source=.specify/specs/059-exec-quant-recording/requirements.md; locator=FR-001; reading=for every completed execution of a covered unit produce exactly one execution-quant record; as_of=2026-12-24
- **failure_evidence**: verdict=partially_effective; mismatch_kind=activated-no-effect; counter_pointer=source=.specify/exec-quant/records/20261125T053106506377Z-b562dd24.json; locator=unit_id/run_id; reading=record for skill:implement-feature run r20261125T022857Z-06dd; a second file 20261125T055147515842Z-d68672e9.json carries the same pair; as_of=2026-12-24
- **target_behavior**: exec-quant record writing enforces the exactly-one face for (unit_id, run_id): a repeated collect for the same pair is idempotent and leaves one durable per-entry record rather than two files carrying the same pair.
- **acceptance_criteria**: (1) two collect invocations for the same (unit_id, run_id) produce exactly one store record for that pair; (2) a recomputation over `.specify/exec-quant/records` finds 0 duplicate (unit_id, run_id) pairs; (3) written records still conform to schema_version 2 and existing probe bindings.
- **affected_surfaces**: `scripts/python/exec-quant.py` (collect/write path and idempotency check); `.specify/scripts/python/exec-quant.py` (strict mirror); `.specify/exec-quant/records/` (existing duplicate pair is cited evidence only and is not rewritten by this retrospective)
- **handoff**: `.specify/specs/059-exec-quant-recording/requirements.md`（下游特性维修入口；登记于 `.specify/features/059-exec-quant-recording.md`；本次回顾只移交需求，不实现修复、不改被回顾 spec 或框架文件）
