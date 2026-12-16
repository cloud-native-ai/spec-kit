# Specification Quality Checklist: Deterministic Checklist Gate（确定性 checklist 校验门）

**Purpose**: Validate specification completeness and quality before proceeding to planning
**Created**: 2026-12-16
**Feature**: [requirements.md](../requirements.md)
**Readers**: spec-kit 维护者与 requirements 阶段审阅者——需要核对 Feature 127 规格质量自检读数与缺口关闭状态的读者；读者基准沿用 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者。
**Reading scenario**: 当需要确认 requirements.md 的完整性、清晰度、追溯与门读数是否达标，或核对本阶段自检项与证据指针时打开本文档。

*Note*: this is the requirements-stage quality checklist of line 127 (self-check instrument produced by `/speckit.requirements` step 7); the standalone `/speckit.checklist` stage will produce a NEW dated requirements-quality checklist later and must not overwrite this file.

## Content Quality

- [x] No implementation details (languages, frameworks, APIs) — 交付物是确定性校验/ lint 引擎的契约、模板与方法指引缺口收敛、工作流接线与两处相邻修复；clarify 将载体与接口契约裁定为单一引擎 `scripts/python/validate-checklist.py`（[[STR-001]]）+ `--lint` 模式、`READER_MARKERS` 精确语法、`ARG_MANIFEST` 生成源修复；其余引用只指向既有框架接口与家族惯例（`doc-consistency-check.py` reader 面、`probe-utils.py` 编译面），不引入新依赖、服务或平台
- [x] Focused on user value and business needs — 核心价值：checklist 质量可复算、G-checklist-reader 首跑可过、soft cap 冲突有可判定结论、三条机械 lint 可判定、Wrap-up 记账与 sanitize 修复入口不漏
- [x] Written for non-technical stakeholders — 按全局基准读者写作；术语首次出现带解释或指针（scope predicate、modal verb、credential-channel、G-checklist-reader、Wrap-up、镜像）
- [x] All mandatory sections completed — Related Feature / User Scenarios & Testing / Requirements / Success Criteria 齐备；另有 Overview、现状锚点、既有约束、显式排除项、Key Entities、Assumptions、Runtime Stack & Dependency Ownership、Execution Premises、Inherited Blockers、Shared Strings、Clarifications

## Requirement Completeness

- [x] No NEEDS CLARIFICATION markers remain — 校验器 `marker-count` pass (0)
- [x] Requirements are testable and unambiguous — FR-001…FR-028 每条带可复算判据或明确验收场景；SC-001…SC-009 均为可判定表述
- [x] Stability / containment claims name a baseline referent and a derivable allowed-delta set (owner: `.specify/shared/guidelines/closed-set-claims.md`) — SC-009 按五要件书写：基线参照物 = feature base `3152eaa216f281b881e5df14ca68180fac3e142c`；比较单元 = plan 的 Expected Artifact Set 产物类与证据落点类；允许集由 plan 具名；允许集之外逐字节一致 + 允许集之内结构不变量；无未定义聚合词
- [x] Success criteria are measurable — 每条 SC 给出判据与证据指针（`### Measurement Sources & Collection Methods` 逐条对应）
- [x] Success criteria are technology-agnostic (no implementation details) — 判据对象是检查项的红/绿 fixture 结论、退出码契约、reader 面 pass、字面量存在、漂移为零与集合差，不含模型判断
- [x] All acceptance scenarios are defined — 7 个用户故事共 18 条 Given/When/Then，逐条承载 FR / SC
- [x] Edge cases are identified — 13 类边界情形（空/损坏输入、CHK 形态、追溯底线 80/79 边界、禁起首词边界、file:line 边界、lint 误报边界、模板读者声明、soft cap 边界、Wrap-up 编译面、镜像与命令副本、既有历史、脏文件与提交边界、仓库根不可解析降级）
- [x] Scope is clearly bounded — 显式排除项 6 条 + FR-002 + SC-009
- [x] Dependencies and assumptions identified — A-01…A-15；RS-001…RS-013；EP-001…EP-008；Inherited Blockers 指向 plan 侧

## Feature Readiness

- [x] All functional requirements have clear acceptance criteria — 每条 FR 被至少一个 Acceptance Scenario 或 SC 承载，且 FR-001…FR-028 在 FR 正文带判据/指令
- [x] User scenarios cover primary flows — 委托保真与范围（US1）、确定性校验器（US2）、机械 lint（US3）、模板与方法指引缺口（US4）、工作流接线与 U4 裁定（US5）、sanitize 相邻修复（US6）、双身份镜像与守卫（US7）
- [x] Feature meets measurable outcomes defined in Success Criteria — SC-001…SC-009 与 FR 的承载关系逐条注明
- [x] No implementation details leak into specification — clarify 已裁定载体路径、接口字段面/`--json` schema、三条 lint 规则细则与闭合词汇/阈值 owner、边界划界与同步范围（FR-004/010/011/012/013/014/015/016/019/020/021）；具体编码实现细节归 plan

## Notes

- Deterministic checker run（verbatim 记录于 `../test-evidence/requirements-validator.txt`）：`status: ok`；`id-contiguous` / `doc-order` / `ref-resolvable` / `marker-count` / `dup-id` / `path-marker` 全部 pass；`scanned: 402 lines, 37 definition rows, 6 shared strings`（clarify 回写后）；`0 error(s), 0 warning(s)`，rc 0。
- Flow-class lookup（`../test-evidence/flow-class-lookup.txt`）：`flow_class: execution`、`flow_type: -`、`source: declaration`，rc 0（requirements.md 落盘后由 `owner-unavailable` 降级形态解除为声明值）。
- Pre-analyze gate（`../test-evidence/pre-analyze.txt`）：`decision=pass`，0 error / 0 advisory（feature detail 落盘后 4 条预期 missing-path advisory 清零），rc 0。
- 本阶段为文档型阶段：测试预算 `status=not-run-docs-only`（E3 行见 `../test-evidence/requirements.jsonl`，`stage_base=3152eaa216f281b881e5df14ca68180fac3e142c`）。
- 委托原文逐字校验见 `../test-evidence/verbatim-check.txt`（5 段原文逐字符 PASS）；现状读数见 `../test-evidence/measurements-2026-12-16.txt`。
- 缺省裁决（A-01…A-15，clarify 可推翻）要点：校验器默认 `scripts/python/validate-checklist.py`（家族对齐）；lint 载体同族拆分由 plan 裁定；checklist 阶段确定性算子默认**划界**（`pre-analyze --stage` 保持 requirements/plan/tasks）；soft cap 40 与 FR/delivery/task 区间冲突在 `checklist-methodology.md` 唯一 owner 收敛；Wrap-up `--feature` 在 manifest/渲染生成源修复并重编译；sanitize 修复入口最小交付为技能指引点名 `/speckit.sanitize --lane layout`。
- 特性注册：`.specify/features.md` 127 行 + `.specify/features/127-deterministic-checklist-gate.md` 已在本阶段建立（Status `Draft`，`**Total Features**` 120 → 121）；Feature 绑定 clarify reuse-first 复扫已裁定**保留绑定 127、不改绑**（A-12 关闭）。
- clarify 已运行（2026-12-16，Mode A 无人值守自裁，无提问）：5 条 Clarifications 行追加（Q 6 → 11，append-only）：校验器/lint 载体、接口契约字段面与 `--json` schema、闭合词汇/阈值 owner；三条 lint 规则细则；读者声明语法/G-checklist-reader 首跑与 checklist 阶段边界/driver U4 读数接口；Wrap-up `--feature` 生成源修复与 sanitize/migrate 修复入口（A-08）；双身份同步/守卫落点/受钉测试边界与 Feature 绑定复扫。回写 FR-003/004/006/007/008/010/011/012/013/014/015/016/017/018/019/020/021/022/023/024/025、User Scenarios、Edge Cases、Assumptions（A-02…A-10/A-12/A-15）与 Shared Strings（新增 `STR-006` = `**Overflow**:`，5 → 6）；FR / SC 计数不变（28 / 9）；门读数见 `../test-evidence/clarify-gates.txt`（validator `status ok` 0 error / 0 warning，402 行 / 37 definition rows / 6 shared strings，doc-order pass；pre-analyze `--stage requirements` pass；overlap `clear`）；E3 `not-run-docs-only`（`../test-evidence/clarify.jsonl`，stage_base=518ed1349）。
