# Data Model: 127-deterministic-checklist-gate — 设计投影（Phase 1）

**Feature**: 127-deterministic-checklist-gate → Feature 127 Deterministic Checklist Gate（确定性 checklist 校验门）
**Date**: 2026-12-16 · 本文件是设计投影（实体、不变量、校验规则），不是运行时规则正文；运行时规则 owner 是
`shared/guidelines/checklist-methodology.md`（叙述/示例）与 `scripts/python/validate-checklist.py`
（常量/接口/判决）。**记录形态 owner**：`templates/plan-template.md` § Fact Impact Sweep（本文件不另立第二形状）。

## 实体（Entities）

### E-1 ChecklistDocument（checklist 文件）
- 字段：`path`（仓库相对或给定的输入路径）、`lines`（原始行列表）、`fenced_spans`（围栏代码块行索引集合）、
  `preamble`（首个 `##` 标题之前的行 = header meta block）、`sections`（`##` 标题列表）、`items`（E-2 列表）。
- 来源：输入文件路径（位置参数）；UTF-8 严格解码失败 → 退出 2。
- 关系：1 ChecklistDocument 含 0..N ChkItem（0 → 退出 2）、0..N Finding。

### E-2 ChkItem（CHK 条目）
- 字段：`line`（1-based 行号）、`checked`（` ` / `x` / `X`）、`raw_id`（原文出现的 CHK 记号或空）、
  `number`（合法三位数字时的整数，否则 null）、`format_valid`（布尔）、`text`（CHK 标识之后的正文）、
  `trace_elements`（E-10 列表）、`file_line_refs`（E-13 列表）。
- 识别规则：围栏代码块外的 checkbox 行（`^\s*-\s*\[[ xX]\]`，仅 `-` 列表符，与 FR-005 一致）；canonical 形态要求 id 为
  `CHK` + 三位零填充数字（`^\s*-\s*\[[ xX]\]\s+CHK(\d{3})(?:\s+(.*))?$`）；非 canonical 形态（`CHK1`、
  `CHK0001`、`CHK001a`、缺 id、缺空格）仍作为 item 计入 `scanned.items` 并报格式 finding（不归一化掩盖）。
- 校验：编号从 CHK001 起连续、唯一、升序；正文首词不得命中 `FORBIDDEN_LEADING`。

### E-3 Finding（判决条目）
- 字段：`label`（字符串；结构检查 label ∈ {`chk-contiguous`, `traceability`, `forbidden-leading`, `file-line`}；
  lint label ∈ 规则名；另有 `soft-cap-overflow-undeclared` 与 `repo-unresolvable` 两个告警 label）、
  `severity`（`error` / `warning`）、`line`（1-based 整数；文档级 finding 取 1 或触发行）、`message`（含双方
  行号的自由文本）。
- 顺序：按 `(line, emission_index)` 稳定排序（确定性）。

### E-4 CheckResult（逐检查结果）
- 字段：`label`（检查/lint 名）、`status`（`pass` / `fail` / `degraded`）、`count`（归属该检查的 finding 数：error + warning；finding label 不要求与 checks label 同名，如 `file-line` → `repo-unresolvable`、`soft-cap` → `soft-cap-overflow-undeclared`）。
- 语义：默认结构模式 `checks` 数组固定顺序五条：`chk-contiguous`、`traceability`、`forbidden-leading`、`file-line`、`soft-cap`；存在归属该检查的 error finding → `fail`；`file-line` 检查在未给 `--repo` 且默认仓库根不可解析时 → `degraded`（即使 count 仅为 warning）；否则 `pass`（含仅 warning finding 的检查，如超限未声明的 `soft-cap` 条目 `count=1`、`status=pass`）；lint 标签同形（每个选中规则一条，规则名即 finding label）。结构检查第四项 label 逐字为 `file-line`（FR-008/Edge Cases 规范名）；`file:line` 指被解析的引用语法与 SC-001 中的习惯称法，同一检查。

### E-5 ScanSummary（扫描读数）
- 字段：`lines`（文档总行数）、`items`（E-2 候选条目数）、`traceable`（携带任一追溯元素的条目数）、
  `traceability_ratio`（`traceable / items`，四舍五入至 4 位小数；`items == 0` 时不会产出报告——退出 2）。
- 校验：比例判据以整数交叉乘法 `traceable * 100 >= floor * items` 判定（80% 恰过、79% 判红）。

### E-6 ValidationReport（JSON 载荷，`--json`）
- 顶层键（固定且唯一）：`file`（字符串路径）、`status`（`ok` / `error` / `degraded`）、`checks`（E-4 数组）、
  `errors`（int，error finding 数）、`warnings`（int，warning finding 数）、`findings`（E-3 数组）、
  `scanned`（E-5 对象）。
- `status` 派生（唯一优先级 `error` > `degraded` > `ok`，owner C-06）：任一 error finding → `error`；否则任一 degraded 检查（`file-line` 因仓库根不可解析）→ `degraded`；否则 `ok`。
- 人类可读输出与 `--json` 同构：`file`、`status`、逐检查 `[label] status (count)`、`scanned` 摘要、逐 finding、
  `N error(s), M warning(s)`。

### E-7 ClosedVocabulary（引擎模块级常量块，唯一定义点）
- 结构检查常量：`FORBIDDEN_LEADING`、`TRACE_MARKERS`、`TRACEABILITY_FLOOR_PERCENT = 80`、`SOFT_CAP_ITEMS = 40`。
- lint 常量：`MODAL_VERBS`（三档：strong=`MUST`/`MUST NOT`/`SHALL`/`SHALL NOT`；medium=`SHOULD`/`SHOULD NOT`；
  weak=`MAY`）、`CREDENTIAL_TERMS`、`CHANNEL_TERMS`、`QUANTIFIERS`、`CONDITION_LEADERS`、
  `QUESTION_AUXILIARIES`、`PREDICATE_LEADERS`。
- 规则名常量：检查标签元组（`chk-contiguous`, `traceability`, `forbidden-leading`, `file-line`, `soft-cap`）、`LINT_RULES = ("scope-predicate-drift", "modal-verb-consistency",
  "credential-channel-cross-reference")`。
- 不变量：每一词表/阈值只在本模块出现一次；方法指引按路径+常量名引用；模板/技能/命令模板只按指针引用。

### E-8 RequirementsIndex（requirements.md 解析索引）
- 字段：`fr_ids`、`sc_ids`（定义行 `- **FR-nnn**` / `- **SC-nnn**` 提取并规范为 3 位）、`sections`（`##`/`###`
  标题与编号分词）、`user_stories`（`### User Story N` → `US-N`）、`edge_case_section`（存在 `Edge Case(s)` 标题）、
  `clause_tokens`（文中出现的 `C-nnn` 记号集合）。
- 用途：checklist 追溯锚与 lint 锚解析目标的唯一来源；缺失/不可解析 → 退出 2。

### E-9 ScopePredicate（三维谓词）
- 字段：`quantifier`（规范化短语集合）、`condition`（规范化短语集合）、`subject`（规范化短语集合）。
- 归一化键：ASCII 小写（仅 A–Z 转换，不破坏 CJK）、去 Markdown 标记与反引号、空白折叠、去尾标点。
- 提取：`quantifier` = 命中 `QUANTIFIERS` 的短语；`condition` = 由 `CONDITION_LEADERS` 引出、裁到逗号/分号/
  句末的从句；`subject` = 定义行首个规范情态动词之前的主体短语 / 问句项首助动词之后至首个 `PREDICATE_LEADERS`
  词之前的主体短语。

### E-10 TraceAnchor（追溯锚）与解析结果
- 形态：需求锚（`[Req §...]`、`FR-nnn`、`SC-nnn`、`US-n` / `User Story n`、`Edge Case(s)`、`C-nnn`）或显式缺口
  标记（`TRACE_MARKERS` 成员）。
- 解析：需求锚逐类对 E-8 索引判定可解析/悬空；缺口标记恒可解析；两者皆无 → 该 item 不可追溯。

### E-11 OverflowDeclaration（soft-cap 溢出声明）
- 字段：`present`（布尔）、`non_empty`（布尔）、`line`（行号）。
- 位置：E-1 `preamble`（首个 `##` 之前）内匹配 `^\s*\*\*Overflow\*\*\s*[:：]\s*(.*)$`（[[STR-006]]）；
  值 strip 后非空才有效。

### E-12 CliInvocation（调用形态）
- 字段：`checklist`（位置参数，必填）、`requirements`（可选）、`repo`（可选）、`json`（bool）、
  `lint_rules`（封闭规则名列表或 `all`；可重复/逗号枚举）。
- 退出码：0（无 error，允许 warning/degraded）/ 1（至少一个 error finding）/ 2（输入/解析错误：checklist 缺失/
  不可读/非 UTF-8/0 项，requirements 缺失/不可解析，`--repo` 非目录，`--lint` 非法规则，未知选项）。

### E-13 FileLineRef（`file:line` 引用）
- 字段：`raw`、`path`（仓库相对路径）、`lineno_raw`（冒号后的原文 token）、`lineno`（正整数或 null）、`line`（所在 item 行号）。
- 解析：以仓库根解析目标路径（`realpath` 含符号链接）；`realpath` 越出根 → error；文件不存在 → error；
  行号非数字/≤0/超文件行数 → error；符号链接目标仍在根内 → 放行。

### E-14 CompiledFace（编译面单元）
- 字段：`path`（`templates/commands/*.md` 或 `skills/**/SKILL.md` 中带 AUTO-GENERATED banner 者；实测 87 个）、
  `mirror_or_copies`（命令模板 → 4 个 per-tool 副本；技能 → `.specify/skills/...` 镜像）。
- 关系：`ARG_MANIFEST["determine"]["source"]` 增列 `--feature` 后，全量 87 单元重编译并在 Run Determination 行
  渲染 `--feature <FEATURE>`。

### E-15 MirrorPair / EvidenceSinkClass
- `MirrorPair`：`sync-mirrors.py` `MIRROR_PAIRS` 六对（`scripts` strict）；`regen-command-copies.py` 四工具目录；
  `probe-utils.py --action compile-embeds` 编译面。
- `EvidenceSinkClass`（证据落点类）：`.specify/specs/127-deterministic-checklist-gate/test-evidence/`、
  `.specify/specs/127-deterministic-checklist-gate/checkpoints/` 与 `.specify/specs/127-deterministic-checklist-gate/checklists/`
  （后续阶段 dated checklist 产物类）下全部文件，加 spec 根 `.specify/specs/127-deterministic-checklist-gate/coverage-baseline.txt`
  （T002 冻结产出）与 `.specify/specs/127-deterministic-checklist-gate/baseline-failed.txt`（implement 起点全量槽位经
  `scripts/bash/run-tests.sh --full --names-out .specify/specs/127-deterministic-checklist-gate/baseline-failed.txt` 产生并冻结；
  owner = implement 阶段 E2 台账（状态脊 test-budget 围栏）/ implement U4）（路径族谓词，机械复算）。

## 不变量（Invariants）

- **I-01 只读确定性**：`scripts/python/validate-checklist.py` 只读标准库、Python `>=3.8`、无网络、零写盘；
  相同输入两次运行输出逐字节一致。
- **I-02 常量单一定义**：E-7 的每个闭合词表/阈值只在引擎出现一次；其它载体只按路径+常量名引用。
- **I-03 退出码映射**：E-12；错误 finding 只来自 error severity，warning 不改变退出码。
- **I-04 状态派生**：E-6（优先级 `error` > `degraded` > `ok`，owner C-06）；`status=ok` 当且仅当无 error 且无 degraded 检查。
- **I-05 追溯比例**：整数交叉乘法判定；`traceability_ratio` 与 `scanned.traceable/items` 一致。
- **I-06 围栏隔离**：围栏代码块内的行不参与 item 识别、meta 声明识别与锚提取。
- **I-07 历史隔离**：`## Clarifications` 节行不参与任何 lint 端点与配对；纯叙述行不参与。
- **I-08 单边/问题式不误报**：scope-predicate 仅在双端同维均有规范化集合且不等时报；问题式省略不报。
- **I-09 缺口标记恒有效**：`TRACE_MARKERS` 成员计入 traceable；不要求需求解析。
- **I-10 soft-cap 唯一数值**：引擎 `SOFT_CAP_ITEMS` 是唯一数值；无第二数字硬顶；历史 dated checklist 不回扫。
- **I-11 编译传播顺序**：`compile-embeds` → `regen-command-copies.py` → `sync-mirrors.py --write`；任何镜像/
  编译段/副本都由既有生成器产出，不手改；`--check` 为最终判据（相对编辑前基线无新增漂移）。
- **I-12 范围包含**：变更集 ⊆ Expected Artifact Set ∪ EvidenceSinkClass（EvidenceSinkClass 显式含 `test-evidence/`、
  `checkpoints/` 与后续阶段 dated checklist 的 `checklists/` 下全部文件，加 spec 根 `coverage-baseline.txt` 与 `baseline-failed.txt`）；允许集之外逐字节一致；允许集之内
  通过结构不变量（无未展开占位、既有节序列不变、指针可解析）；无未定义聚合词（SC-009 五要件）。

## 校验规则（Validation Rules）

- **V-01** checklist 文件缺失/不可读/非 UTF-8/0 个 item → 退出 2（不产生假绿报告）。
- **V-02** requirements 显式或推导缺失/不可读/不可解析 → 退出 2。
- **V-03** `--repo` 显式非存在目录 → 退出 2；默认仓库根不可推导 → `file-line` 检查 `degraded` + warning
  `repo-unresolvable` + 无 error finding 时总 `status=degraded`（存在 error finding 时按 C-06 优先级为 `error`）。
- **V-04** CHK 编号格式违规（非三位/字母后缀/缺空格/缺 ID）逐项 error finding + 行号。
- **V-05** CHK 缺号/重复/乱序逐项 error finding + 行号（期望值与实测值写入 message）。
- **V-06** 每 item 无追溯元素 → warning finding + 行号；追溯率低于 `TRACEABILITY_FLOOR_PERCENT` → error finding；
  悬空需求锚 → error finding（含行号与锚文本）。
- **V-07** 条目正文首词命中 `FORBIDDEN_LEADING`（大小写不敏感、词边界、跳前导标点）→ error finding + 行号；
  `Checklist`/`Are ...` 不报。
- **V-08** `file:line` 引用不可解析（文件缺失、行号非数字/≤0/超范围、路径越出仓库根（含 realpath））→ error finding
  + 行号；符号链接目标在根内 → 通过。
- **V-09** item 数 > `SOFT_CAP_ITEMS` 且 preamble 无有效 `**Overflow**:` 声明 → warning
  `soft-cap-overflow-undeclared`（`checks[]` 的 `soft-cap` 条目 `count=1`、`status=pass`，`warnings`+1，退出码不变）；
  有效声明 → soft-cap 维度无 finding（`count=0`、`status=pass`；不豁免其它检查 error）；≤ 上限 → 无需声明（`count=0`、`status=pass`）。
- **V-10** `--lint` 非法规则名/未知选项 → 退出 2；`--lint all` 展开为三条规则全集；重复/逗号枚举去重保序。
- **V-11** scope-predicate 漂移：双端同维集合不等 → error finding 点名源行与目标行；一致/单边缺失 → 不报。
- **V-12** modal-verb：FR 定义行缺规范情态或 FR/SC 定义行出现小写/混合大小写变体 → error finding（缺失检查仅对
  FR 定义行；反引号内代码跨度与围栏代码块不参与提取/判定；SC 定义行可为描述式、缺模态不报 finding）；双端均带
  规范情态且档位不同（SC 仅在双端均带规范情态时参与）→ error finding 点名双方行号；纯叙述/无规范情态问句项不参与。
- **V-13** credential-channel：触发集命中行的悬空锚 → error；单向缺回引 → error；改引其他互补触发行或自引 →
  conflict error；不命中触发集 → 零 finding。
- **V-14** 模板/方法指引/技能/命令模板/指令面：模板读者两行在前 40 非空行内、精确 `READER_MARKERS`、非空值、
  不在围栏内、无 spec 本地占位；模板派生 checklist reader 面首跑 exit 0、删行/清值变异 exit 1；
  `tests/contract/test_checklist_gate.py` 断言。
- **V-15** Wrap-up 编译面：`create-checklist` 编译后 Run Determination 行含 `--feature <FEATURE>`；全量编译面
  `compile-embeds --check` 零漂移；`regen-command-copies.py --check` 与 `sync-mirrors.py --check` 零新增漂移；
  `sanitize-materials` 与 `src` 两处 refusal + `docs` migrate 行含 `/speckit.sanitize --lane layout`。
