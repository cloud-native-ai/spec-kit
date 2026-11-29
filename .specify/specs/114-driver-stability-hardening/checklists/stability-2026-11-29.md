# Requirements Quality Checklist — Driver Stability Hardening（checklist 阶段）

**Purpose**: requirements-quality instrument for Feature 114 before analyze/implement.
**Created**: 2026-11-29 | **Feature**: [requirements.md](../requirements.md) | **Plan**: [plan.md](../plan.md) | **Tasks**: [tasks.md](../tasks.md)
**Note**: 计数来自确定性 checker 与 gate 的当次运行；不手写。

## Evidence & Traceability

- [x] CHK001 每个优化点都有 ai-harness 证据锚（§ Overview 表；FR-013）
- [x] CHK002 证据锚可定位（089/090/099/100 的 §5.x 与发现号；113 运行观察）
- [x] CHK003 FR → 任务覆盖表完整（13 FR 逐条有 Tasks 列）
- [x] CHK004 18 条契约条款各有唯一绿点行（validate-tasks PASS）
- [x] CHK005 条款 id 为规范形态 `C-N`，无 DP/AE 混用（两次 gate 复跑转绿）

## Stability Boundary

- [x] CHK006 稳定边界以 MUST NOT 明列（FR-011；C-111）
- [x] CHK007 唯一脚本改动是可选信封字段（FR-009；C-201/C-202）
- [x] CHK008 旧格式与既有 watcher 判定零变化（C-203/C-205）
- [x] CHK009 不新增存储/注册表/派发（§ Out of Scope；GATE-4）
- [x] CHK010 测试预算槽位不新增（plan Technical Context；C-111）

## Verifiability

- [x] CHK011 每个 HIGH 项有夹具或机械读数（SC-001…SC-007 来源）
- [x] CHK012 「合并后红」有 seeded fixture 与阻断断言（T011；quickstart S1）
- [x] CHK013 状态门/base/U1 三类负例有夹具（T012；quickstart S2–S4）
- [x] CHK014 运行期根有 `git status` 空读数（T014；quickstart S5）
- [x] CHK015 信封两形态有红绿契约测试（T003/T015）

## Ownership & Pointers

- [x] CHK016 提交分组/状态门/基线捕获保持原 owner（A-02；C-106/C-104/C-107）
- [x] CHK017 `SKILL.md` 仅指针（C-109；T016）
- [x] CHK018 ai-harness 仅作证据源、非依赖（A-03；research）
- [x] CHK019 驱动运行期根与 `.gitignore` 同批（C-108；T010）

## Risk & Edge

- [x] CHK020 只读线/abandoned 跳过重测（§ Edge Cases）
- [x] CHK021 旧 runner 输出不被判失败（C-202/C-203）
- [x] CHK022 无 monitor 宿主记录读数（C-112；EP-005）
- [x] CHK023 已知套件不稳定被显式记账（Environment Prerequisites；research E8）
- [x] CHK024 混合提交披露不另立规则（C-106）

## Notes

- **Checker**: `validate-requirements.py` → 0 error / 0 warning（196 lines / 20 definition rows / 3 shared strings）。
- **Gates**: `pre-analyze --stage requirements` pass（0/0）；`--stage plan` pass（0 err / 6 advisories）；`--stage tasks` pass（0 err / 9 advisories）；`validate-tasks.py` PASS（0/0）；`decomposition --mode tasks` proceed（13 FR / 18 tasks）。
- **Corrections disclosed**: clause ids normalized to `C-N`; clarify labels renamed `QA-1…QA-6` to avoid clause-id collision (found by the tasks gate).
- **Open items for analyze**: none known; analyze should confirm DP/AE→C mapping and the post-merge ordering against U6.
