# Repair Requirement — `061-subagent-cli-config#M-02`

> Carried via B: `verdict/verdict-summary.md` § 7 — `### \`061-subagent-cli-config#M-02\``（A record pointer and failure detail carried by B; C consumes only B）

- **source_spec**: 061-subagent-cli-config
- **claim_pointer**: source=.specify/specs/061-subagent-cli-config/requirements.md; locator=FR-012; reading=exec-quant collect-dispatch action; per-dispatch agent quantification; idempotent key (unit_id, run_id); as_of=2026-12-24
- **failure_evidence**: verdict=not_effective; mismatch_kind=unwired; counter_pointer=source=scripts/python/exec-quant.py; locator=ACTIONS / collect-dispatch; reading=collect-dispatch action defined; grep over scripts/skills/shared/templates finds no dispatch caller; store has 0 agent records; as_of=2026-12-24
- **target_behavior**: each external dispatch entry path invokes the existing exec-quant collect-dispatch action with unit_id=agent:<slug> and the dispatch label as run_id, so per-dispatch agent quantification is actually written to the durable exec-quant store.
- **acceptance_criteria**: (1) the dispatch entry path contains a caller of `exec-quant.py collect-dispatch` with unit_id=agent:<slug> and the dispatch label as run_id; (2) one covered external dispatch yields one schema_version 2 agent:<slug> record; (3) repeated collection for the same (unit_id, run_id) stays idempotent and a store recompute shows agent unit_type count > 0 after a real dispatch.
- **affected_surfaces**: `skills/internal/run-agent/SKILL.md` (dispatch entry wiring); `scripts/python/exec-quant.py` (collect-dispatch invocation contract); `.specify/scripts/python/exec-quant.py` (strict mirror)
- **handoff**: `.specify/specs/061-subagent-cli-config/requirements.md`（下游特性维修入口；登记于 `.specify/features/061-subagent-cli-config.md`；本次回顾只移交需求，不实现修复、不改被回顾 spec 或框架文件）
