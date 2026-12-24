# Repair Requirement — `061-subagent-cli-config#M-01`

> Carried via B: `verdict/verdict-summary.md` § 7 — `### \`061-subagent-cli-config#M-01\``（A record pointer and failure detail carried by B; C consumes only B）

- **source_spec**: 061-subagent-cli-config
- **claim_pointer**: source=.specify/specs/061-subagent-cli-config/requirements.md; locator=FR-001; reading=config fields and merge precedence; resolve emits effective config, config_id, source_chain and cli_args; as_of=2026-12-24
- **failure_evidence**: verdict=partially_effective; mismatch_kind=activated-no-effect; counter_pointer=source=.specify/feedback/20261216T114200Z-skill-sdd-loop-driver.md; locator=line 21 point 1; reading=resolved cli_args hit ambiguous model alias; required workaround; suggests profile/default-layer ambiguity handling; as_of=2026-12-24
- **target_behavior**: execution-config resolution for the qodercli profile emits a unique, non-ambiguous model argument, or validation rejects the ambiguous alias before dispatch with an actionable error naming the ambiguity (no manual unique-key workaround required in the driver).
- **acceptance_criteria**: (1) resolve on the qodercli profile returns a unique model parameter accepted by the CLI, or a validation error that names the ambiguous alias and the selected unique key; (2) a regression test covers qodercli profile resolution/validation; (3) driver run-agent preflight no longer needs the ad-hoc explicit unique-key workaround.
- **affected_surfaces**: `scripts/python/execution-config.py` (resolve/validate and qodercli profile table); `.specify/scripts/python/execution-config.py` (strict mirror); `.specify/specs/064-subagent-concurrency/contracts/cli-profiles.md` (profile/alias contract, only if the profile declaration changes)
- **handoff**: `.specify/specs/061-subagent-cli-config/requirements.md`（下游特性维修入口；登记于 `.specify/features/061-subagent-cli-config.md`；本次回顾只移交需求，不实现修复、不改被回顾 spec 或框架文件）
