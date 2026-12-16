# Specification Quality Checklist: Requirements SC Acceptance (需求模板与 SC 验收门)

**Purpose**: Validate specification completeness and quality before proceeding to planning
**Created**: 2026-12-16
**Feature**: [requirements.md](../requirements.md)

## Content Quality

- [x] No implementation details (languages, frameworks, APIs) — 本特性为 `execution` 类，按 `shared/guidelines/requirements-guidelines.md` 的类作用域例外，可判定验收面所需的技术载体（路径、命令、校验器、模板）是验收对象本身；规格不含内部算法/数据结构等实现设计
- [x] Focused on user value and business needs — 核心价值：requirements 模板三节补齐与校验地位、technology-agnostic 与 execution-class 契约不再冲突、plan 阶段每条 SC 有 acceptance scenario 覆盖门禁
- [x] Written for non-technical stakeholders — 按全局基准读者写作；关键术语（flow_class、acceptance scenario、OSOT）首次出现带解释或路径指针
- [x] All mandatory sections completed — Related Feature / User Scenarios & Testing / Requirements / Success Criteria 齐备；另有 Overview、现状锚点、既有约束、显式排除项、Key Entities、Assumptions、Open Questions、Architecture、Runtime Stack & Dependency Ownership、Execution Premises、Inherited Blockers、Shared Strings、Clarifications

## Requirement Completeness

- [x] No NEEDS CLARIFICATION markers remain — 校验器 `marker-count` pass (0)
- [x] Requirements are testable and unambiguous — FR-001…FR-022 每条带「可复算判据」；SC-001…SC-010 均为可判定表述
- [x] Stability / containment claims name a baseline referent and a derivable allowed-delta set (owner: `.specify/shared/guidelines/closed-set-claims.md`) — SC-007 按五要件书写：基线参照物 = feature base 提交 `3152eaa216f281b881e5df14ca68180fac3e142c`；比较单元 = plan 声明的 Expected Artifact Set 产物类 + 证据落点类；允许差异集由被编辑源与依赖映射派生并可由漂移守卫钉住；允许集之外逐字节一致 + 允许集之内结构不变量；未定义聚合词清零
- [x] Success criteria are measurable — 每条 SC 给出判据与证据指针（`### Measurement Sources & Collection Methods` 逐条对应）
- [x] Success criteria are technology-agnostic (no implementation details) — execution 类按 owner 例外允许可判定验收面的技术载体（路径/命令/门禁）；SC-001…SC-010 判据对象是模板章节、文件集、门禁判决、文本一致性与存量读数，不含语言/框架选型
- [x] All acceptance scenarios are defined — 6 个用户故事共 20 条 Given/When/Then，逐条承载 FR / SC（每条 SC 至少被一条场景的判据引用）
- [x] Edge cases are identified — 15 条边界情形（legacy 未声明豁免、Assumptions 空节、Open Questions 阻塞项、clarify 推翻假设、类别切换 re-baseline、技术记号边界、无 SC 定义、仅散文提及 SC、覆盖表重复、旧 plan 无覆盖节、模板占位符、镜像漂移、pin 冲突、确认门控扫描、相邻点误触）
- [x] Scope is clearly bounded — § 显式排除项 10 条（含四条相邻点划界）+ FR-016 + SC-007
- [x] Dependencies and assumptions identified — A-01…A-14；RS-001…RS-008；EP-001…EP-008；Inherited Blockers 指向 plan 侧

## Feature Readiness

- [x] All functional requirements have clear acceptance criteria — 每条 FR 在本文件内有「可复算判据」并被至少一个 Acceptance Scenario 或 SC 承载
- [x] User scenarios cover primary flows — 模板三节与校验（US1）、technology-agnostic 例外（US2）、SC→acceptance scenario 计划门（US3）、相邻点划界与 OSOT（US4）、存量安全与分发（US5）、委托保真与范围闭合（US6）
- [x] Feature meets measurable outcomes defined in Success Criteria — SC-001…SC-010 与 FR 的承载关系逐条注明
- [x] No implementation details leak into specification — 无新服务/新机制；模板章节、例外边界、门禁与证据的结构要求是验收对象本身；具体脚本/节名细化归 plan（FR-014、FR-017）

## Notes

- Deterministic checker run（verbatim 记录于 `../test-evidence/requirements-validator.txt`）：`status: ok`；`id-contiguous` / `doc-order` / `ref-resolvable` / `marker-count` / `dup-id` / `path-marker` 全部 pass；`scanned: 356 lines, 32 definition rows, 3 shared strings`；`0 error(s), 0 warning(s)`，rc 0。
- Flow-class lookup（`../test-evidence/flow-class-lookup.txt`）：`flow_class: execution`、`flow_type: -`、`source: declaration`，rc 0（派发断点前的 `owner-unavailable` 随 requirements.md 落盘解除）。
- Pre-analyze gate（`../test-evidence/pre-analyze.txt`）：`decision=pass`，0 error；advisory 为零（feature detail 已同趟落盘）。
- 本阶段为文档型阶段：测试预算 `status=not-run-docs-only`（E3 行见 `../test-evidence/requirements.jsonl`）。
- 委托原文逐字校验见 `../test-evidence/verbatim-check.txt`；现状读数见 `../test-evidence/measurements-2026-12-16.txt`。
- 已知摩擦：派发简报要求固定身份 128、不得运行 `create-new-requirements.sh` 另推编号；spec 目录按固定身份手工 scaffold（未运行创建脚本）。
- clarify 已运行（2026-12-16，Mode A 无人值守自裁，无提问）：5 项裁决（三节校验落点与作用域含标签 `assumptions-required` / technology-agnostic 例外 owner·类开关·消费面 / SC 覆盖计划门节名 `## Success Criteria Acceptance Coverage`·链接来源·门禁接入·检查名 `sc-acceptance-coverage`·判决形态 / 相邻四点·单一定义点·零新机制·写作合规复核 / 绑定复扫保留 128）回写 FR-003 / FR-004 / FR-005 / FR-011 / FR-012 / FR-014 与 A-02 / A-03 / A-04 / A-07 / A-10，并追加 `## Clarifications` 会话（Q 6 → 11，append-only）；FR / SC 计数不变（22 / 10），其余派生计数（3 STR / 14 Assumptions / 6 stories / 20 scenarios）不变；裁决后门读数见 `../test-evidence/clarify-gates.txt`（validator `status ok`，366 行 / 32 definition rows / 3 shared strings，doc-order pass；pre-analyze `--stage requirements` `decision=pass` 0 error；overlap `clear`）。
- Implement 后门读数（2026-12-16，pkg7 T040 刷新；证据见 `../test-evidence/quickstart-run.md`、`../test-evidence/us5-corpus-safety.txt`、`../test-evidence/mirror-parity-final.txt`、`../test-evidence/zero-new-mechanism.txt`）：
  - `validate-requirements` status：`status: ok`，七个标签（含 `assumptions-required`）全 pass，366 行 / 32 definition rows / 3 shared strings，`0 error(s), 0 warning(s)`，rc 0。
  - 门禁 fixture 矩阵（9 对，`pre-analyze-check.py --stage plan`）：`covered-source-a` / `covered-source-b` pass；`no-sc` pass（0 未覆盖）；`missing-sc` 点名 SC-002；`unknown-sc` 点名该 fixture 的未定义 SC id；`empty-scenario` / `empty-evidence` 点名 SC-002；`duplicate-invalid` 点名 SC-001；`prose-only` 点名 SC-001。
  - 镜像零漂移：`sync-mirrors.py --check` rc 0，六对目录 byte-identical；10 对触碰 source/mirror `cmp` rc 0。
  - 存量语料：声明类 spec 49/49 的 `assumptions-required` 检查 pass（fail 0），未声明 legacy 豁免。
  - 扫描基线：`scan-confirmation-gates.py --summary` 30 blocking gates / 0 violations，与 feature base 基线一致（零新增）。
  - 契约守卫：4 个新契约模块 `59 passed`（经唯一入口 `bash scripts/bash/run-tests.sh ... -q`，rc 0）。
