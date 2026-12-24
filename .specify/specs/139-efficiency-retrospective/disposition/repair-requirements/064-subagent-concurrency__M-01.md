# Repair Requirement — `064-subagent-concurrency#M-01`

> Carried via B: `verdict/verdict-summary.md` § 7 — `### \`064-subagent-concurrency#M-01\``（A record pointer and failure detail carried by B; C consumes only B）

- **source_spec**: 064-subagent-concurrency
- **claim_pointer**: source=.specify/specs/064-subagent-concurrency/requirements.md; locator=FR-001; reading=unique environment Line Registry; each line registers before first dispatch and status/recovery consume it; as_of=2026-12-24
- **failure_evidence**: verdict=partially_effective; mismatch_kind=activated-no-effect; counter_pointer=source=.specify/feedback/20261126T071947Z-skill-sdd-loop-driver.md; locator=line 19; reading=registry rejects sanctioned worktree root and worktree lines are not recorded in registry; status/recovery rely on spine prose instead; as_of=2026-12-24
- **target_behavior**: line-registry registration accepts the driver's sanctioned worktree path under `.specify/.tmp/` for `--write-line` lines (or explicitly records the sanctioned worktree root) so worktree lines are registered and visible to registry-driven status/recovery.
- **acceptance_criteria**: (1) `line-registry.py register --write-line --worktree-path <repo>/.specify/.tmp/...` exits 0 and writes a retrievable line record; (2) registry status/recovery reads the registered worktree line; (3) existing rejection of invalid/non-sanctioned paths remains covered by tests.
- **affected_surfaces**: `skills/external/sdd-loop-driver/scripts/line-registry.py` (worktree path validation/registration); `.specify/skills/sdd-loop-driver/scripts/line-registry.py` (installed mirror); `.specify/skills/sdd-loop-driver/references/state-awareness.md` (registry path contract, only if the sanctioned root rule is documented there)
- **handoff**: `.specify/specs/064-subagent-concurrency/requirements.md`（下游特性维修入口；登记于 `.specify/features/064-subagent-concurrency.md`；本次回顾只移交需求，不实现修复、不改被回顾 spec 或框架文件）
