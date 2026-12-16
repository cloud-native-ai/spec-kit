# Contract: sc-acceptance-coverage-gate（SC→acceptance scenario 计划门）

**Feature**: 128-requirements-sc-acceptance → Feature 128 Requirements SC Acceptance（需求模板与 SC 验收门）
**FR 覆盖**: FR-011, FR-012, FR-013, FR-014, FR-015, FR-016, FR-017, FR-019, FR-022
**载体**: `templates/plan-template.md`、`shared/workflow/acceptance-hardening.md`、`shared/workflow/expression-gates.md`、`shared/declarations/facts/driver-gate-roster.yaml`、`skills/external/sdd-loop-driver/scripts/pre-analyze-check.py`、`skills/internal/create-plan/SKILL.md`、`templates/requirements-template.md`、`shared/guidelines/requirements-guidelines.md`

本契约规定 plan 阶段 SC→acceptance scenario 覆盖门禁的语义 owner、覆盖链接来源、失败类、模板映射节、既有门禁接入、requirements 侧支持与测试矩阵。

## 条款

- **C-301** (coverage semantics owner): `shared/workflow/acceptance-hardening.md` MUST 新增章节 `## Success Criteria Acceptance Coverage` 作为覆盖语义的唯一 owner：对 `requirements.md` 中定义的每条 `SC-NNN`，至少存在一条覆盖链接即算覆盖——来源 (a) `**Acceptance Scenarios**` 块中某条场景行显式引用该 `SC-NNN`，或来源 (b) plan 覆盖表中该 SC 至少一行且场景单元有效（非空并指向有效验收场景）、验证路径/证据单元非空；场景单元指向有效验收场景的可判定定义为满足以下二者之一：(i) requirements 场景定位——匹配 `US(\d+)\s*场景\s*\d+`（可含编号区间）且每个 `US<n>` 在 `requirements.md` 中存在对应 `### User Story <n>` 标题（匹配 `^\s*###\s+User Story\s+(\d+)\b`）；(ii) plan 级 Given/When/Then 场景——按顺序含 `Given`、`When`、`Then` 三个整词标记（不区分大小写）；剥离后为空或落在空单元集合（`""`、`-`、`--`、`—`、`–`）的单元与不满足 (i)/(ii) 的非空单元均为无效行；仅散文提及不构成链接；同一 `SC-NNN` 多行均须有效；无 SC 定义时零未覆盖项（不虚构失败）；判决 MUST 确定性、可复跑、无网络、无模型判断，并对 execution 与 expression 两类 plan 同等适用。 (FR-011, FR-017)
- **C-302** (blocking failures and named ids): 任一 SC 缺链接、引用未定义 SC、或场景单元为空 MUST 判 blocking（非零退出 / decision=fail），finding MUST 点名具体 SC ID；plan 覆盖表行中场景单元非空但未指向有效验收场景（不满足 C-301 的 (i)/(ii)）或验证路径/证据单元为空 MUST 同样按行无效判失败并点名该 SC。 (FR-011, FR-012)
- **C-303** (plan template section): `templates/plan-template.md` MUST 新增恰一个二级章节 `## Success Criteria Acceptance Coverage` 作为必填映射节：指引 MUST 说明映射由 requirements 的 SC 定义衍生、不得在此重定义 SC、场景单元须指向有效验收场景（requirements 场景定位或 plan 级 Given/When/Then，判据见 C-301）、该节 MUST 在 plan 定稿前填写并接受门禁判定，模板指引 MUST 要求在定稿前运行 `pre-analyze-check.py --stage plan` 并报告读数；表头列集 MUST 为 `SC` / `Acceptance scenario` / `Verification path / evidence`；该节 MUST 置于既有 H2 序列末位（`## Phase 1: Design Artifacts Summary` 之后），不破坏既有相邻性 pin（Constitution Check → Decision Tensions → Project Structure → Fact Impact Sweep）；模板文本 MUST NOT 携带 owner 导出的 distinctive domain literal（`in-scope` / `verified` / `resolved` 等）；`tests/contract/test_expected_artifact_set_contract.py` 的 `PLAN_H2_SEQUENCE` pin MUST 同趟重钉为 12 项。 (FR-012, FR-014)
- **C-304** (gate wiring and declaration): 检查名 `sc-acceptance-coverage` MUST 登记进 `shared/declarations/facts/driver-gate-roster.yaml` 的 `statement.checks`（blocking，MUST NOT 进入 `strict_exempt`；`stages` 不变）；确定性实现 MUST 落在既有 `skills/external/sdd-loop-driver/scripts/pre-analyze-check.py` 的 plan 阶段判定（`--stage plan`），复用既有 `G-plan-fact` 调用点；MUST NOT 新增阶段算子行、新命令、新服务或第二门禁脚本；`shared/workflow/expression-gates.md` 的 `G-plan-fact` 行 MUST 同趟以指针指向覆盖语义 owner 与检查名 roster，且 MUST NOT 复制检查名清单。 (FR-014)
- **C-305** (plan-stage workflow): `skills/internal/create-plan/SKILL.md` MUST 在定稿前要求填写覆盖节并运行 plan 阶段门禁、报告读数；该编辑 MUST 落在既有步骤文本（Step 5 定稿清单），MUST NOT 修改 § Phase 1 段落（相邻点 1 零改动）；plan 阶段证据 MUST 记录门禁判决。 (FR-014, FR-016)
- **C-306** (requirements-side support): `templates/requirements-template.md` 的 `## User Scenarios & Testing` / Acceptance Scenarios 指引与 `shared/guidelines/requirements-guidelines.md` MUST 要求场景行显式引用其覆盖的 `SC-NNN` 并保持 Given/When/Then 结构，并说明 plan 覆盖门禁如何消费这些链接；既有 `validate-requirements.py` 的 `ref-resolvable` 能力 MUST 继续覆盖场景中的 SC 引用。 (FR-013)
- **C-307** (gate test matrix): 门禁测试 MUST 经 `scripts/bash/run-tests.sh` 运行且确定性，至少覆盖：(a) 全 SC 覆盖 → pass（来源 (a) 与来源 (b) 各一例）；(b) 删去某 SC 覆盖 → fail 且点名该 SC；(c) 引用未定义 SC → fail 并点名；(d) 空场景单元（及空验证路径/证据单元）→ fail 并点名；(e) 同输入复跑同判决；(f) execution 与 expression 两类 plan 均被判定；(g) 场景单元非空但未指向有效验收场景（无效场景定位：不满足 C-301 的 (i)/(ii)）→ fail 并点名该 SC；另覆盖仅散文提及不覆盖、重复行任一行无效即失败（由 `duplicate-invalid` 的无效行证明有效场景定位判据）、无 SC 定义不虚构失败；红先于实现。 (FR-015)
- **C-308** (existing plan-stage fixture compatibility): 既有 plan 阶段测试 fixture 中定义 SC 者 MUST 同趟补齐覆盖链接（来源 (a) 或 (b)），使新 blocking 检查不把既有绿测判红且 MUST NOT 削弱既有断言；涉及 `tests/fixtures/acceptance-hardening/` 的 plan 阶段 fixture（positive / inherited-clean / inherited-mutation / premise-mutation / runtime-gap-mutation / runtime-zero-row）与 `tests/contract/test_expression_gate_wiring.py` 的内联 wired fixture；旧已关闭 spec MUST NOT 被改写。 (FR-015, FR-019, FR-022)
- **C-309** (non-retroactive): 旧 plan 无覆盖节 MUST NOT 被追溯重写；门禁自本特性后的 plan 阶段起生效；本特性对既有 `.specify/specs/` 目录零编辑（含 053 / 081 的规格与契约）。 (FR-014, FR-022)

## 可追溯性

| 条款 | FR | 实现期测试 |
|------|-----|------------|
| C-301 | FR-011, FR-017 | `tests/contract/test_sc_acceptance_gate_contract.py` + 新 fixture 树 `tests/fixtures/requirements-sc-acceptance/` |
| C-302 | FR-011, FR-012 | 同上（失败类与点名 SC ID 断言） |
| C-303 | FR-012, FR-014 | 同上（模板节/列集/位置/运行要求断言）+ `tests/contract/test_expected_artifact_set_contract.py`（pin 重钉） |
| C-304 | FR-014 | 同上（roster/算子行断言） |
| C-305 | FR-014, FR-016 | 同上（skill 定稿步骤断言 + § Phase 1 零改动） |
| C-306 | FR-013 | 同上（模板/指南断言） |
| C-307 | FR-015 | 同上（门禁测试矩阵） |
| C-308 | FR-015, FR-019, FR-022 | fixture 兼容腿 |
| C-309 | FR-014, FR-022 | 变更集检查（旧 spec 不追溯） |
