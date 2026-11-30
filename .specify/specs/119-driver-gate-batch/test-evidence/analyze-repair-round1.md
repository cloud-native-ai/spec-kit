# Analyze 修复轮 1 — 逐条关闭记录（2026-11-30）

**输入**：`test-evidence/analyze-report.md`（Round 1：CRITICAL 0 / HIGH 9 / MEDIUM 12 / LOW 1；HIGH 全部 confirm）
**修复面**：requirements.md、plan.md、tasks.md、data-model.md、contracts/×6、quickstart.md、feature-ref.md（checklists 不在本轮修复面；LOW 的 G-31 与 W2b 低于阈值项留 implement）
**读数**：本目录 `analyze-repair-validate-requirements.txt`（0 error）、`analyze-repair-validate-tasks.txt`（PASS 0/0）、`analyze-repair-pre-analyze.txt`（plan/tasks decision=pass，errors=0）、`analyze-repair-decision-tensions.txt`（0 error）。

## HIGH（9/9 关闭）

| ID | 修复 | 落点 |
|---|---|---|
| B-11 | FR-003 写入判别谓词：`form_of()` 读作 `md-none` + 含遗留 `[A-Z]{2,4}-\d{2}` 前缀条款记号 + 抽取为 0 = namespace 读取缺口（与 C-107 同一谓词）；A-02 改为「gate 侧前缀探针只是缺口探针、不构成第二套形态判定」；US1 IT/US1-3/SC-001/Key Entities 同步 | requirements.md FR-003 / A-02 / US1 / SC-001；data-model E-1；C-107 不动 |
| C-25 | 单点钉住授权语法：顶层 `slots` 为唯一槽位集；`scope` 只承载非空 `selection`；C-403 增加 `scope.selection` 缺失/为空与 `source` 违规；C-406 明确按顶层 `slots` 判定；E-3/FR-014/FR-016 同步 | contracts/budget-authorization-sequence C-401/403/406；requirements FR-014/FR-016；data-model E-3；tasks T021 |
| E-32 | SC-003 证据收窄为文档类：段落记号断言（U5 停环动作指针 + 不消耗重试 + no-kill 禁令）+ 种子流算术 + 包含性断言；SC-003 Source、US2 IT、T013/T014、quickstart 场景 6、feature-ref 同步；删除不可实现的 stalled 脊行/上送件/spy 证据声称 | requirements SC-003(+Source) / US2；tasks T013/T014；quickstart 场景 6；feature-ref SC-003 |
| F-11 | 采用报告建议的第二支：判死原因记入驱动自有派发行 `cause` 字段（C-306）；删除「owner 括注承载原因」声称；基础短语规范 owner 单点指向 validation-and-report § 5.5，review-sdd-process § 5 降为评审侧同形引用；两处 owner 保持只读、不纳入 FR-021 编辑面；A-03/FR-011/C-303/C-313/data-model E-2/tasks 同步 | requirements A-03/FR-011；verifier 契约 C-303/C-313；data-model E-2；plan Summary/Phase0-5 |
| F-12 | C-304/A-04/FR-010 去掉 `Registry blocked` 枚举，改为 U5 停环动作纯委派（stalled 脊 + 四要素上送件），并注明 `Registry blocked` 是 closure 落点、不属 U5 转态、不授予该转态；C-311/C-302 指针断言同步 | requirements A-04/FR-010；verifier 契约 C-304/C-311；plan/T-002；feature-ref FR-010 |
| F-13 | SC-004 Source 改为新文件 `tests/unit/test_audit_budget_authorizations.py`（守卫 `test_audit_test_budget.py` 逐字节不变）；守卫集路径枚举的单一 owner 为 C-603，SC-008/FR-021 以指针抵达（不复制枚举）；plan Anomaly triage 记录「requirements 侧已修正」 | requirements SC-004 Source / SC-008 / FR-021；plan Phase0-8/triage |
| F-14 | FR-010/A-04 明写判死**直接进入 U5 停环动作、不消耗阶段重试**，U5 步骤 1–2 对既有终止判定的重试路由逐字不变（与 US2/SC-003「触发即停」一致；重试优先读法与已记录验收目的不符，已记录于 plan「Retry-first reading resolved」） | requirements FR-010/A-04/US2；verifier 契约 C-304；data-model I-4；plan T-002 |
| F-21 | plan Phase 0 item4 与 C-203 的裸路径 `scripts/wp-gate.py` 改为实际路径 `skills/external/sdd-loop-driver/scripts/wp-gate.py`（item4 保留 `:816`） | plan line 163；tdd 契约 C-203 |
| F-32 | quickstart 包含性段改写为「七项具名守卫逐字节一致 + 声明的允许差异集 + C-604(c) 单一非守卫编辑」，删去整树全等声明；C-601 注明 EP-007 为规划期前提、闭合判定按 C-603/C-604 | quickstart.md § Containment check；stability 契约 C-601 |

## MEDIUM（可机械修复者全部处置）

| ID | 修复 |
|---|---|
| B-12 | FR-012 定为按阶段作用域（载体=该阶段 U4 记录；线级由阶段记录复算、不另设载体）；Edge③ 与 A-04 同步 |
| C-11 | FR-009 追加委托：验证器事件单位/verdict 定义/流来源/墙钟起点由同一 owner 段声明一次；C-301 同步 |
| C-12 | FR-019 指派检查者（下一次 U4 检查点步骤）、报告面（点名该观察的报告行）与效果（advisory，不阻断阶段推进）；C-506 同步 |
| C-13 | FR-018 写明无法建立身份的条目按畸形报告（报告面同 FR-019）；C-501 同步 |
| C-14 | US1 新增场景 4（tasks 阶段独立重发、E1 线级计数仍 1）；SC-001 同步 |
| F-22 | plan Phase0 item7 改写为「手维护 4 列索引、混合 ID 族/区间」；E-4/C-505 写明新铸 id 形态 `<PREFIX>-<feature>-NN`（例 `REC-119-NN`）；plan Storage 同步 |
| A-25 | E-5 降为 id+指针；I-9 改为「只在 § 6.6 定义一次」 |
| A-26 | I-4 的 180 分钟/3 次数值改为指针（取值归 § U5 owner） |
| C-26 | C-505 单点定义处置有效性谓词（`promoted` 解析到 register 现有行且该行含义点名 owner+目标；`parked` 路径存在于 `.specify/todo/`；`none` 仅 recurrence=1）；C-506 引用该谓词；E-4 同步 |
| F-26 | E-1 的触发改为 C-107/FR-003 同一谓词 |
| E-31 | 覆盖映射补 T009、T010、T012、T015、T030 并写「收录规则」 |
| F-33 | 覆盖映射与行括号对账：T005/T007→FR-004/FR-005；T013→FR-009；T022→FR-017；T031→FR-022 |
| 溢出项 | CHK011→A-01 定义 E1 身份与 E2 归因者；CHK018→FR-016/C-403 增 `source`；CHK022→FR-020 改为「SKILL.md 不被编辑、不声称指针形态」（C-508 同步）；CHK012→FR-011/C-313 写明重读者与时点（U4 执行者、停线上送前）；CHK026/CHK027→守卫集以 C-603 为路径枚举单一 owner、SC-008 写明双复核记录；CHK002→SC-001 Source 改为新文件 `test_pre_analyze_clause_form.py`（既有文件仅作计数适配） |

## 未处置（按指令留后续）

- G-31（LOW）：features.md 索引行与详情文载的阶段记录不对称 → 留 implement 的状态推进一并处理。
- W2b 低于阈值项（C-405 `derived_from_seq` 指代规则、C-313 追溯表行、implement-U4 `host-no-subagent` 行内容）→ 留 implement。

## 异常与就地纠正（fast-fail）

ANOMALY: 无。所有修复项均可由已记录意图单点裁决；F-14 的「重试优先」读法与 US2 / SC-003 / A-04 的「触发即停」直接冲突且与已记录验收目的不符，按已记录读法落笔（FR-010 明写），并在 plan「Retry-first reading resolved」与 requirements 修复轮 Clarifications 留痕，故未按 DECISION-NEEDED 停线。