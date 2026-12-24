# Repair Requirement — `065a-state-awareness#M-01`

> Carried via B: `verdict/verdict-summary.md` § 7 — `### \`065a-state-awareness#M-01\``（A record pointer and failure detail carried by B; C consumes only B）

- **source_spec**: 065a-state-awareness
- **claim_pointer**: source=.specify/specs/065a-state-awareness/requirements.md; locator=FR-001; reading=deterministic read-only state aggregation entry; output loop_state and recovery action for every SDD stage; as_of=2026-12-24
- **failure_evidence**: verdict=partially_effective; mismatch_kind=activated-no-effect; counter_pointer=source=.specify/feedback/20261216T114200Z-skill-sdd-loop-driver.md; locator=Optimization point 9; reading=snapshot outputs UNKNOWN for analyze/implement stages that have multi-head packages or no single status, so those stages cannot use the state reading; as_of=2026-12-24
- **target_behavior**: loop-state.py snapshot produces a defined loop_state and recovery action for multi-package stages (analyze/implement) instead of UNKNOWN when multiple or no single status file exists.
- **acceptance_criteria**: (1) a fixture with a multi-head-package stage (analyze/implement) yields a non-UNKNOWN loop_state plus a valid recovery action; (2) single-head stage readings and existing snapshot behavior are unchanged; (3) existing loop-state tests remain green.
- **affected_surfaces**: `skills/external/sdd-loop-driver/scripts/loop-state.py` (snapshot state derivation for multi-package stages); `.specify/skills/sdd-loop-driver/scripts/loop-state.py` (installed mirror); `skills/external/sdd-loop-driver/references/state-awareness.md` (stage artifact map/contract, only if state mapping changes)
- **handoff**: `.specify/specs/065a-state-awareness/requirements.md`（下游特性维修入口；切片归属父线 `.specify/specs/065-loop-interruption-recovery/requirements.md`；本次回顾只移交需求，不实现修复、不改被回顾 spec 或框架文件）
