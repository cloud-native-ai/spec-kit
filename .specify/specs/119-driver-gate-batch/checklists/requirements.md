# Specification Quality Checklist: Driver Gate Batch — 驱动门批（条款形态、TDD 切段、验证器判死、预算序列、复发计数）

**Purpose**: Validate specification completeness and quality before proceeding to planning
**Created**: 2026-11-30
**Feature**: [requirements.md](../requirements.md)
**Requirements (What)**: [requirements.md](../requirements.md)
**Specifications (How, context only)**: 本阶段尚无 plan/tasks；上下文来源为五份评审证据（068 / 080 / 084 / 086 的 review）与 114 自省表，以及 `.specify/skills/sdd-loop-driver/references/` 的五份 owner 参考。

**Note**: 计数与结构命题来自确定性 checker 与门禁的真实运行（见 § Notes），不手写。

## Content Quality

- [x] No implementation details in requirement statements — 交付面按仓库惯例点名 owner 文件与驱动参考（可发现性所需）；判定规则保持 WHAT/WHY；精确 schema、字段放置与落点行号留给 plan
- [x] Focused on user value — plan 尾即见条款形态缺口、验证器挂起不再静默、TDD 段预算不再耗尽、预算机器面与事实一致、复发观察必须处置
- [x] Written for non-technical stakeholders — 读者为框架维护者与驱动操作者；行话按项目白名单，判据以 readable 结果表达
- [x] All mandatory sections completed — Related Feature、User Scenarios & Testing、Requirements、Success Criteria 齐全；另含 Overview、Assumptions & Decisions、Edge Cases、Runtime Stack、Shared Strings、Clarifications、Out of Scope

## Requirement Completeness

- [x] No [NEEDS CLARIFICATION] markers remain — `marker-count` pass (0)
- [x] Requirements are testable and unambiguous — 22 条 FR 全部 MUST/MUST NOT，含 fixture、读数与 owner 声明；SC-001…SC-008 各有来源
- [x] Stability / containment claims name a baseline referent and a derivable allowed-delta set — FR-021 与 SC-008 点名特性起始提交与冻结名字级基线，允许差异集由被编辑 owner 面机械导出并有漂移断言，集合外具名守卫测试文件逐字节一致；无未定义聚合词
- [x] Success criteria are measurable — SC-001…SC-008 每条有可复算读数与来源（fixture、exit 码、记录行、名字级比较）
- [x] Success criteria are technology-agnostic — 以行为与记录表达；运行时依赖只在 Runtime Stack 表声明，不进入 SC 判据
- [x] All acceptance scenarios are defined — 5 条故事共 15 条 Given/When/Then
- [x] Edge cases are identified — 16 条（contracts 缺失/非 md/不可读/纯索引、非 TDD、包边界冲突、墙钟边界、进程已退、多次派发、宿主无法派发、遗留记录、seq 异常、更宽授权、身份不可建立、跨线复发、自由文本观察）
- [x] Scope is clearly bounded — § Out of Scope + A-01…A-09
- [x] Dependencies and assumptions identified — A-01…A-09；Runtime Stack 4 行（RS-001…RS-004）

## Feature Readiness

- [x] All functional requirements have clear acceptance criteria — FR-001…005→US1/SC-001/002；FR-006…008→US3/SC-006；FR-009…013→US2/SC-003；FR-014…017→US4/SC-004；FR-018…020→US5/SC-005；FR-021→SC-008；FR-022→SC-007
- [x] User scenarios cover primary flows — 五个门项各一条独立故事，均可独立测试与交付
- [x] Feature meets measurable outcomes defined in Success Criteria — Measurement Sources 逐条给出采集方式
- [x] No implementation details leak into specification — 精确字段放置、墙钟/N 精确值、契约条款编号、fixture 形态与测试文件名留待 plan

## Notes

- **Checker run**: `python3 scripts/python/validate-requirements.py .specify/specs/119-driver-gate-batch/requirements.md` → `status: ok`，`0 error(s), 0 warning(s)`，scanned **237 lines, 30 definition rows, 4 shared strings**；逐字输出 `../test-evidence/requirements-validator.txt`。
- **Stage gate**: `python3 skills/external/sdd-loop-driver/scripts/pre-analyze-check.py --spec-dir .specify/specs/119-driver-gate-batch --stage requirements --repo .` → `decision=pass errors=0 advisories=0`（fr=22 sc=8）；逐字输出 `../test-evidence/pre-analyze-requirements.txt`。
- **Decomposition gate**: `python3 skills/external/sdd-loop-driver/scripts/decomposition-check.py --mode plan --requirements .specify/specs/119-driver-gate-batch/requirements.md` → `decision=proceed`（fr_count=22 / ceiling 120）；逐字输出 `../test-evidence/decomposition-check-requirements.txt`。
- **Shared Strings**: 4 行（`[[STR-001]]`…`[[STR-004]]`），双向引用由 `ref-resolvable` 判 pass。
- **Self-adjudicated decisions**: A-01（门① advisory + E1/E2 具名升级）、A-02（`clause_extract` 唯一形态实现；namespace 缺口单列）、A-03（fallback 字面量复用）、A-04（验证器层判死、停线不杀）、A-05（`loop-state.py` 保持只读）、A-06（observations 正式化 + 遗留按 1 读）、A-07（来源行号指向 114 自省表）、A-08（无人值守自裁决）、A-09（来源目标路径现状修正）。
- **In-passing corrections disclosed**: (i) 首版 Runtime Stack 表未按门禁 schema 列（`ID | Capability | Form | Owner | Pin | Contract | Joint acceptance | FR | Premises`），被 requirements 门以 4 条 `runtime-stack-row` error 拒绝；改为规范表头后重跑至 pass。(ii) A-09 首版措辞引用已删除/不存在路径，产生 2 条 `missing-path` advisory；改写后归零。(iii) 三处来源前提按仓库实测修正并记录于 A-02 / A-05 / A-09：`external-clause` 是跨命名空间引用 advisory 而非形态检查；`loop-state.py` 是钉死的只读快照引擎；REC 指向的预算 owner 文件已被 085 删除。
- **Deferred to plan**: 授权序列的精确字段放置与 key schema；墙钟与 N 的精确取值（owner 声明处）；`§ Execution Premises` 的 EP-001…EP-004（plan 负责定义）；契约条款编号；fixture 形态与测试文件名；roster 声明的具体编辑与镜像同步命令。
- **No failing items; zero remaining validation iterations.** 首轮 checker 即绿；上述修正均为制品结构形态，不改变任何需求内容。