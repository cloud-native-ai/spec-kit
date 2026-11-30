# Specification Quality Checklist: Plan Fact Impact Sweep & Expected Artifact Set — 计划期事实影响清扫与预期制品集

**Purpose**: Validate specification completeness and quality before proceeding to planning
**Created**: 2026-11-30
**Feature**: [requirements.md](../requirements.md)
**Requirements (What)**: [requirements.md](../requirements.md)
**Specifications (How, context only)**: 本阶段尚无 plan/tasks；上下文来源为 ai-harness review 证据（`.ah/specs/{090,099,100}-*/review.md`，根 `/storage/project/cloud-native-ai/ai-harness`，仅证据源）与本仓 `shared/workflow/acceptance-hardening.md` § Review Composition（预期集派生 owner）。

**Note**: 计数与结构命题来自确定性 checker 的真实运行（见 § Notes），不手写。

## Content Quality

- [x] No implementation details in requirement statements — 交付面按仓库惯例点名 owner 文件与段落名（可发现性所需，见 114 先例）；判断规则保持 WHAT/WHY
- [x] Focused on user value — plan 期一次性点名事实影响与交付面，review/implement 不再各猜一次
- [x] Written for non-technical stakeholders — 读者为框架维护者与 SDD 流程操作者；行话按项目白名单
- [x] All mandatory sections completed

## Requirement Completeness

- [x] No [NEEDS CLARIFICATION] markers remain — `marker-count` pass (0)
- [x] Requirements are testable and unambiguous — 12 条 FR 全部 MUST/MUST NOT，含 fixture 与读数
- [x] Stability / containment claims name a baseline referent and a derivable allowed-delta set — SC-005 点名基线（首个实现提交前的树随记 SHA）、机械导出的允许差异集、集合外逐字节一致与集合内结构不变量；owner：`shared/guidelines/closed-set-claims.md`
- [x] Success criteria measurable — SC-001…SC-006 每条有来源与判定
- [x] Success criteria technology-agnostic — 以清扫记录、tasks 映射、契约测试红绿、`git diff` 与门禁读数表达
- [x] All acceptance scenarios are defined — 3 条故事共 12 条 Given/When/Then
- [x] Edge cases are identified — 8 条（子串巧合、缩减集、无标准目标、零事实、源-镜像双钉、预算外测试、plan 后修订、存量不追溯）
- [x] Scope is clearly bounded — § Out of Scope + A-01/A-02/A-06
- [x] Dependencies and assumptions identified — A-01…A-07；Runtime Stack 4 行

## Feature Readiness

- [x] All FRs have clear acceptance — 每条 FR 映射到故事场景、SC 读数或契约测试
- [x] User scenarios cover primary flows — 事实影响清扫（US1）、预期制品集定稿（US2）、特性详情投影（US3）
- [x] Feature meets measurable outcomes — Measurement Sources 逐条给出
- [x] No implementation leak — 段落的精确位置、契约条款编号、fixture 形态与测试模块留待 plan/contracts

## Notes

- **Checker run**: `python3 .specify/scripts/python/validate-requirements.py .specify/specs/117-plan-fact-impact/requirements.md` → `status: ok`，`0 error(s), 0 warning(s)`，scanned **184 lines, 18 definition rows, 4 shared strings**；逐字输出 `../test-evidence/requirements-validator.txt`（首轮为 0 错；后续修订均重跑并保持全绿）。
- **Stage gate**: `pre-analyze-check.py --spec-dir .specify/specs/117-plan-fact-impact --stage requirements --repo .` → `decision=pass errors=0 advisories=0`（fr=12 sc=6）；输出 `../test-evidence/requirements-pre-analyze.txt`。首轮两条 Runtime Stack 取值错误（Form 越出封闭值域、Contract 路径不可解析）已就地修正并重跑转绿。
- **Evidence anchoring**: § Overview 的证据锚表把两项义务指到 ai-harness 090/099/100 的具体 review 段落与本仓 114 自省 coverage 第 37/38 行；ai-harness 仅作证据源（A-05）。
- **Stability posture**: 模板/技能加法 + 镜像；零脚本、零新门禁、零新存储；不改既有 plan 门判据、扫描器模式与 total、任务行格式（FR-011/FR-012、SC-005）。
- **Deferred to plan**: 四个段落的精确落点、契约条款编号、fixture 形态与测试模块、基线 SHA 与门禁 total 的随记读数。
- **Plan-time re-validation (2026-11-30)**: after the QA-10 correction to SC-005, `validate-requirements.py` → `status: ok` 0/0, **193 lines** / 18 definition rows / 4 shared strings; `pre-analyze-check.py --stage requirements` → decision=pass (fr=12 sc=6; advisories are the not-yet-filled plan scaffold's example paths). Outputs: `../test-evidence/plan-req-validator.txt`, `plan-req-pre-analyze.txt`.
- **No failing items; zero remaining validation iterations.**