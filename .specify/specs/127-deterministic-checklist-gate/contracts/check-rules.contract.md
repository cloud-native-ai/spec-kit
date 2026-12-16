# Contract: 四项结构检查与 soft-cap 规则（check-rules）

**Feature**: 127-deterministic-checklist-gate → Feature 127 Deterministic Checklist Gate（确定性 checklist 校验门）
**FR 覆盖**: FR-005、FR-006、FR-007、FR-008、FR-014、FR-016
**载体**: `scripts/python/validate-checklist.py`（实现 owner）与 `shared/guidelines/checklist-methodology.md`（叙述/示例 owner）

## 条款

- **C-08** (chk-contiguous): `chk-contiguous` 检查识别围栏代码块外的 checkbox 条目行（`- [ ] CHK###` / `- [x] CHK###`；`- [X]` 接受）；CHK 编号 MUST 从 CHK001 起无缺口、唯一、三位零填充、按文档顺序升序；缺号、重复、乱序、零填充不一致、字母后缀与畸形行格式（如缺空格或缺 ID）MUST 逐项报告 error finding 并点名行号，不归一化掩盖；0 条 item 按退出 2 处理。 (FR-005)
- **C-09** (trace-elements): `traceability` 检查要求每条 item 至少携带一个追溯元素——需求锚（`[Req §...]`、`FR-nnn`、`SC-nnn`、`US-n` / `User Story n`、`Edge Case` / `Edge Cases`、契约条款锚 `C-nnn`）或显式缺口标记（闭合集 `TRACE_MARKERS` = `[Gap]` / `[Ambiguity]` / `[Conflict]` / `[Assumption]`，引擎模块级常量单一拥有）。 (FR-006, FR-014)
- **C-10** (trace-ratio): 追溯率 = 携带任一追溯元素的 item 数 ÷ 总 item 数，底线为 `TRACEABILITY_FLOOR_PERCENT = 80`（整数交叉乘法判定：80% 恰过、79% 判红，常量引擎单一拥有）；低于底线报 error finding；逐项无追溯元素报 warning finding 并点名行号；`requirements.md` 可解析时，被引用的 FR/SC/§/US/Edge Case/契约锚 MUST 解析到需求定义或章节，悬空引用按 error 报告；`requirements.md` 缺失或不可解析按退出 2 报输入错误。 (FR-006)
- **C-11** (forbidden-leading): `forbidden-leading` 检查对 item 正文（CHK 标识之后的文本）取首个词——跳过前导空白与标点后取首个字母/词元，大小写不敏感、按词边界匹配——MUST NOT 命中闭合禁用起首词表 `FORBIDDEN_LEADING = {Verify, Test, Confirm, Check}`（引擎常量单一拥有）；`Checklist` 等以禁用词开头但非独立词的正文不得误报；以问句（如 `Are …`）起首的项判绿；命中报 error finding 并点名行号。 (FR-007)
- **C-12** (file-line-syntax): `file-line` 检查解析 item 行中形如 `<仓库相对路径（含扩展名）>:<行号>` 的 `file:line` 引用；相对仓库根解析目标并断言文件存在且行号在 `1..文件行数` 范围内；文件不存在、行号 ≤ 0 或非数字、超出文件行数、路径越出仓库根（含符号链接解析目标越界）MUST 报 error finding 并点名行号；符号链接解析目标仍在仓库根内时放行；检查 label 逐字为 `file-line`（FR-008/Edge Cases 规范名；SC-001 的 `file:line` 指同一检查与引用语法）。 (FR-008)
- **C-13** (file-line-degraded): 仓库根不可解析时 `file-line` 检查判 `degraded` 并报 `label=repo-unresolvable`、`severity=warning` 的 finding；总 `status` 为 `degraded`（非 `ok`），该检查不得显示为 `pass`。 (FR-008)
- **C-14** (soft-cap): soft cap 数值由引擎常量 `SOFT_CAP_ITEMS = 40` 单一拥有；item 数 ≤ 上限无需声明；当覆盖 FR/SC 与交付/任务范围需要超过上限时，checklist 头部 meta 块（首个 `##` 标题之前）MUST 携带非空声明行 `**Overflow**:`（[[STR-006]]）后跟理由与覆盖映射；带有效声明时超限允许且零 finding；超限而无有效声明 MUST 报 `label=soft-cap-overflow-undeclared`、`severity=warning` 的 finding（不改变由 error 决定的退出码）；不设第二数字硬顶；历史已落盘 dated checklist 不被回扫。 (FR-016)
- **C-15** (constants-ownership): 检查标签、规则名、闭合词汇与数值阈值（`FORBIDDEN_LEADING`、`TRACE_MARKERS`、`MODAL_VERBS` 与档位、`CREDENTIAL_TERMS`、`CHANNEL_TERMS`、`QUANTIFIERS`、`CONDITION_LEADERS`、`QUESTION_AUXILIARIES`、`PREDICATE_LEADERS`（闭合成员集见 `contracts/lint-rules.contract.md` C-17）、`TRACEABILITY_FLOOR_PERCENT`、`SOFT_CAP_ITEMS`）的唯一机器可读定义点是 `scripts/python/validate-checklist.py` 的模块级常量（单一常量单一集合，不设第二份副本）；`shared/guidelines/checklist-methodology.md` 按路径+常量名引用而不复述独立第二份词表/阈值；checklist 模板、技能正文与命令模板只按指针引用方法指引 owner 页。 (FR-014)
- **C-16** (item-scanning): 围栏代码块内的行不参与 item 识别、meta 声明识别与锚提取；checklist item 是 `forbidden-leading` 与 `file-line` 的唯一端点；`## Clarifications` 历史节不参与任何 lint 比对；finding 输出按 `(line, emission order)` 确定性排序；`scanned.items` 计数与 item 候选行（含格式违规行）一致，`scanned.traceable` 为携带追溯元素的 item 数。 (FR-005, FR-006, FR-008)
