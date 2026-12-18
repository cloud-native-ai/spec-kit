# Specification Quality Checklist: Pre-Action Structure Review（行动前结构审视）

**Purpose**: Validate specification completeness and quality before proceeding to planning
**Created**: 2026-12-18
**Feature**: [requirements.md](../requirements.md)

## Content Quality

- [x] Implementation details follow the class-scoped rule: `execution`-class criteria name technical carriers only on the machine-observable acceptance surface with a measurable result (spec paths, declared facts entry, engine and reading record named as acceptance-surface carriers; internal design stays in plan)
- [x] Focused on user value and business needs — the gate answers "how much structure does this request deserve" before the first real action; class verdict, explicit graph, degree bound, named serial reason and one read-only reading
- [x] Written for non-technical stakeholders — 按全局基准读者写作；术语首次出现带中文解释或路径指针（读者基准 owner：`.specify/shared/guidelines/user-facing-comprehension.md`）
- [x] All mandatory sections completed — Related Feature / User Scenarios & Testing / Requirements / Success Criteria 齐备；另有 Overview、现状锚点、既有约束、显式排除项、Key Entities、Runtime Stack & Dependency Ownership、Execution Premises、Inherited Blockers、Measurement Sources、Assumptions、Open Questions、Architecture、Shared Strings、Clarifications

## Requirement Completeness

- [x] No NEEDS CLARIFICATION markers remain — 校验器 `marker-count` pass (0)
- [x] Requirements are testable and unambiguous — FR-001…FR-025 每条带「可复算判据」；SC-001…SC-010 均为可判定表述
- [x] Stability / containment claims name a baseline referent and a derivable allowed-delta set (owner: `.specify/shared/guidelines/closed-set-claims.md`) — FR-025 的变更集界以「声明目标集」为基线参照物并列出成员；SC-008 / SC-010 以 implement-entry baseline 与基线失败名集为参照物；未定义聚合词不使用
- [x] Success criteria are measurable — 每条 SC 有判据与证据来源（`### Measurement Sources & Collection Methods` 逐条对应）
- [x] Success criteria follow the class-scoped technology-agnostic rule — `execution` 类验收面技术载体（路径、声明条目、引擎、退出码、镜像比较）均带可测结果
- [x] All acceptance scenarios are defined — 6 个用户故事共 28 条 Given/When/Then，逐条显式引用 SC
- [x] Edge cases are identified — 16 条边界情形（不可判定回落、trivial 反碎片化、上限绑定、验证者即执行者、carrier 消失、事实缺失/越域、运行中变化回基线、自动面无人值守、flow-class 正交、未声明字段、顶层 units 集合检查、既有 reading judge 容忍附加块、MIEB 缺失、常驻指令层、条件字段、结构面挂接与集成 owner 字节边界）
- [x] Scope is clearly bounded — 显式排除项 9 条 + FR-004 / FR-005 + FR-025 有界编辑集
- [x] Dependencies and assumptions identified — A-01…A-17；RS-001…RS-010；EP-001…EP-006；Inherited Blockers 指向 plan 侧
- [x] Open Questions carries no blocking item and every entry has a disposition — Q-01 已由 clarify 2026-12-18 关闭：disposition: `resolved by clarify 2026-12-18`（值域固定于 § Clarified Declared Value Domains；调用形态固定于 FR-019 与 Clarifications；plan 仅记录标定依据与重开条件）
- [x] Architecture assertions each trace to an FR, SC or explicit constraint; plan references rather than repeats — § Architecture 四组断言逐条括注 FR 编号；详细设计归 plan

## Feature Readiness

- [x] All functional requirements have clear acceptance criteria — 每条 FR 带可复算判据并挂到 SC 或 Acceptance Scenario
- [x] User scenarios cover primary flows — 统一前置门（US1）、显式执行图（US2）、粒度界（US3）、不可分解路径（US4）、只读读数（US5）、边界/双身份/seeded 验收（US6）
- [x] Feature meets measurable outcomes defined in Success Criteria — SC-001…SC-007 为 `final` 路径，SC-008…SC-010 为 `supporting` 路径，全部被至少一条 Acceptance Scenario 引用
- [x] Implementation details stay within the class-scoped exception — 无 expression 泄漏；判定面调用形态（`--record`/`--repo`/`--json`、退出码 0/1/2、输出 schema）与标定值（margin 0.25 / ceiling 4）已由 clarify 2026-12-18 固定（§ Clarified Declared Value Domains、FR-019、FR-020）

## Notes

- Deterministic checker run（verbatim 记录于 `../test-evidence/requirements-validator.txt`）：`status: ok`；`id-contiguous` / `doc-order` / `ref-resolvable` / `marker-count` / `dup-id` / `path-marker` / `assumptions-required` 全部 pass；`scanned: 395 lines, 35 definition rows, 4 shared strings`；0 error(s), 0 warning(s)，rc=0。
- Flow-class lookup（`../test-evidence/flow-class-lookup.txt`）：`flow_class: execution`、`flow_type: -`、`source: declaration`，rc 0（落盘前 `declaration-malformed` 降级读数见 `../test-evidence/flow-class-lookup-before.txt`）。
- Pre-analyze gate（`../test-evidence/pre-analyze.txt`）：requirements 阶段读数 `decision=pass`，0 error；预期 missing-path advisory 均为尚未落盘的 owner 定义、声明 fact、其镜像与测试/夹具路径（plan/implement 交付物）；`fr=25, sc=10`。clarify 阶段复跑仍 `decision=pass`、0 error（advisory 随新增路径引用升至 40 条，均为同一类预期 missing-path；读数见 `../test-evidence/clarify-gates.txt`）。
- 本阶段为文档型阶段：测试预算 `status=not-run-docs-only`（E3 行见 `../test-evidence/requirements.jsonl`，stage_base=`3ee961a17`）。
- 委托原文逐字校验见 `../test-evidence/verbatim-check.txt`（brief §1.1 的两段原文逐字符命中 `**Input**` 载荷）。
- 特性绑定：requirements 阶段按固定身份注册 Feature 131（`Draft`），候选 093/060/064/070/094/095/122 复核不改绑；clarify 2026-12-18 已按 reuse-first 门复扫同一候选集并裁定**保留 131、不改绑**（A-09；读数见 `../test-evidence/clarify-gates.txt` 与 requirements § Clarifications）。
- Clarify 阶段（2026-12-18，Mode A，无人值守自裁决）：9 条 Q→A 追写至 `## Clarifications`（「### Session 2026-12-18」）；同步修订 FR-003 / FR-005 / FR-006 / FR-013 / FR-014 / FR-016 / FR-017 / FR-019 / FR-020 / FR-021 / FR-025、SC-002、A-03 / A-04 / A-17、Q-01 与新增 § Clarified Declared Value Domains；FR / SC 计数不变（25 FR / 10 SC / 4 shared strings）；validate-requirements `status: ok` 0 error / 0 warning（425 行 / 35 definition rows / 4 shared strings）；pre-analyze `decision=pass` 0 error；overlap-check `decision=clear`；E3 `not-run-docs-only` 见 `../test-evidence/clarify.jsonl`。
- Implement 阶段门读数刷新（2026-12-18）：`validate-requirements.py` `status: ok`（0 error / 0 warning，复跑见 `../test-evidence/scope-closure.txt`）；`pre-analyze-check.py --stage plan|tasks` 均 `decision=pass`（0 error / 59 预期 advisory）；五守卫模块经唯一入口 smoke `81 passed`（exit 0；`../test-evidence/smoke-2026-12-18.txt`），补充定向读数 owner 10 passed（`../test-evidence/us6-boundary-guard-run.txt`）、declarations 10 passed（`../test-evidence/mirror-parity-final.txt`）、flip legs + mutation drill 10 passed（`../test-evidence/us6-flip-mutation.txt`）；镜像零漂移：`sync-mirrors.py --check` 两次复跑 rc 0（scripts 142 / shared 142 byte-identical）且四对 `cmp` rc 0（`../test-evidence/mirror-refresh-verify.txt`）；受影响定向套件 223 passed / 1 skipped / 1 failed（唯一失败名在冻结基线 285 名内，`comm -13` 空；`../test-evidence/affected-suite-run.txt`）；条款覆盖终算 `status: ok`（24/24 clauses claimed 一次、FR 25/25、uncovered beyond baseline 0；`../test-evidence/coverage-accounting-implement.txt`）；范围闭合分类 violations 0（T030 初采 84 路径、终态复采 93 路径 = 65 EAS 成员 + 28 证据落点类；`../test-evidence/scope-closure.txt`）。
