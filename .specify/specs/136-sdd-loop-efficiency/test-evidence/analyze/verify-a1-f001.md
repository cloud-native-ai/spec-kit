# Verify a1-F001

- **finding**: a1-F001 (原载 severity=HIGH) — requirements 只点名一处 stage-prompts SHA-256 重钉宿主，而 feature detail 声明两处（漏 `test_skill_delegation_owner_contract.py`）
- **verdict**: confirm
- **severity_after**: HIGH

## evidence_supported
- `.specify/specs/136-sdd-loop-efficiency/requirements.md:202`（FR-004）：仅写 `tests/integration/test_skill_delegation_postprocessing.py` 的 stage-prompts 内容 SHA-256 钉值同趟重钉；未提 `test_skill_delegation_owner_contract.py`
- `requirements.md:219`（FR-021）：被触及钉值同步列表仅含 `test_skill_delegation_postprocessing.py`、`test_suite_tier_contract.py`、`test_loop_state_recovery_contract.py`
- `requirements.md:295`（SC-001）：仅写 `test_skill_delegation_postprocessing.py` 的 stage-prompts 内容新哈希重钉保持绿
- `requirements.md:190`（Edge Cases）同样仅点名 `test_skill_delegation_postprocessing.py`
- 对 `requirements.md` 全文 grep `owner_contract` 命中 0 次（`test_skill_delegation` 命中均为 postprocessing）
- `.specify/features/136-sdd-loop-efficiency.md:48`：F-1 = 两处重钉 `test_skill_delegation_postprocessing.py` + `test_skill_delegation_owner_contract.py`；`:8`、`:68`、`:73`、`:91` 均记录「两处 / two stage-prompts SHA-256 host tests」
- `.specify/specs/136-sdd-loop-efficiency/checklists/requirements-quality-2026-12-23.md:88`（CHK008）：明载 requirements 仅点名 postprocessing、`test_skill_delegation_owner_contract.py` 在 requirements 实测 0 命中、仅 plan PA7 点名

## evidence_not_supported
- 发现将一个名为 `:36` 的 feature detail 行列入支持「两处宿主」的行列表，但 `:36`（clarify 段）实际只点名 `test_skill_delegation_postprocessing.py`（该行现象本身反而强化缺口）
- 未直接读取 `plan.md` PA7 原文核实「仅 plan PA7 点名」；未对 `test_skill_delegation_owner_contract.py` 本体核实其确实钉住 stage-prompts SHA-256
- 推荐动作中 "SC-007 if referenced"：SC-007 未点名任何宿主（仅泛称哈希钉值），无附加缺口
