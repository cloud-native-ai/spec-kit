# Analyze A1 Findings — Feature 135 Path-Time Positioning（文件路径的时空定位）

- **Line / Run / Package**: `135-path-time-positioning` / `r20261222T101738Z-135a` / `analyze-a1`（第 1 轮，全严重级集合）
- **Read domain**: `.specify/specs/135-path-time-positioning/requirements.md`; `checklists/requirements.md`; `checklists/requirements-quality-2026-12-22.md`; `.specify/features.md`（135 行）; `.specify/features/135-path-time-positioning.md`
- **Calibration owners (read-only, format/severity only)**: `.specify/skills/internal/analyze-artifacts/SKILL.md` + `references/detection-and-severity.md` + `references/validation-and-report.md`
- **Write surface**: this file only（未修改任何既有文件）
- **Concurrency reading**: `requested=24 / effective=1 / effective_reason=single-unit`
- **Verdict counts**: CRITICAL 0 · HIGH 3 · MEDIUM 5 · LOW 2 · **total 10**（≤50；无 overflow）

## 检查覆盖摘要（Coverage Summary）

- **FR 23/23**：FR-001…FR-023 逐条读取；23/23 含 MUST 判据并被至少一条 SC 引用（`SC-001`…`SC-010` 承载列表程序复算缺失 0）；23/23 出现在验收场景（27 条场景逐条带 SC 与 FR 锚）。
- **SC 10/10**：SC-001…SC-010 逐条读取；`Path: final` 6 / `supporting` 4；每条有 `### Measurement Sources & Collection Methods` 对应行（10/10）。
- **CHK 40/40**：`requirements-quality-2026-12-22.md` 40 条 CHK001…CHK040 连续且唯一；40/40 带追溯锚；40/40 带核心维度标签（Clarity 19 / Completeness 20 / Consistency 22 / Measurability 8 / Traceability 3 / Ambiguity 2 / Coverage 2 / Conflict 1）；覆盖 FR 23/23 + SC 10/10；41 个不重复 `Cnn` 条款引用；13/40 条引用 `Edge Cases`；`**Readers**`（line 8）与 `**Reading scenario**`（line 9）在前 40 非空行内；12 节覆盖 12 类高风险面；逐条人工通读 40/40 均为需求文本/裁决/条款问题，未发现「跑一遍产品才能回答」的实现行为问题。
- **Edge Cases / Assumptions / 其余结构**：Edge Cases 26/26（lines 212–237）；Assumptions A-01…A-17 17/17（334–350）；Shared Strings STR-001…STR-006 6/6（418–423）；Clarifications Session 2026-12-22 9/9（452–460）；Open Questions 4/4（Q-01/Q-02 deferred，Q-03/Q-04 resolved）；RS-001…RS-008 8/8；EP-001…EP-006 6/6（verified 5 / unverified 1〔EP-005〕）；相邻概念边界表 13 行（272–284）；采用分类面类映射表 14 行（292–305）；显式排除项 9/9；Key Entities 8/8；US 6/6；验收场景 27/27。
- **委托原文逐字（实测复算）**：`requirements.md:18` 按窗口 `User description: "` … 行末 `"` 提取 payload，`len=114` 字符、UTF-8 `306` 字节、SHA-256 `ee0372b287d6eb3aa0614c32402ac2d2d6e0a94dca9cf07f16e71840c5c3a22d` 与声明逐字节相等（含内嵌 ASCII 引号、逗号、括号、空格）；与 FR-001（:243）、SC-010（:399）、`checklists/requirements.md:41`、详情文件 line 25 的声明与证据指针 `test-evidence/verbatim-check.txt` 一致；Overview Commission Fidelity 台账（:47–52）与四条委托子句一致。证据文件内容本身在域外，未读取。
- **确定性校验器复跑（只读）**：`python3 .specify/scripts/python/validate-requirements.py .specify/specs/135-path-time-positioning/requirements.md` → `status: ok`，7 项检查全 pass（0），`scanned: 462 lines, 33 definition rows, 6 shared strings`，`0 error(s), 0 warning(s)`，rc 0；`python3 .specify/scripts/python/validate-checklist.py .specify/specs/135-path-time-positioning/checklists/requirements-quality-2026-12-22.md --requirements .specify/specs/135-path-time-positioning/requirements.md` → `status: ok`，5 项检查全 pass，`104 lines, 40 items, 40 traceable, ratio 1.0`，0 error / 0 warning，rc 0。无 `[NEEDS CLARIFICATION]` 标记；requirements 内 `\bC-\d+\b` 条款 token 数为 0（与 checklist Notes line 95 一致）。
- **Feature 135 两载体绑定**：`.specify/features.md:7` `**Total Features**: 128`；`awk` 数据行 128、135 行唯一（line 144，7 列与表头 line 11 一致）；该行 Status `Planned`、Detail `.specify/features/135-path-time-positioning.md`、Spec Path `.specify/specs/135-path-time-positioning/requirements.md`、Last Updated 覆盖 requirements/clarify/plan/tasks/checklist 五阶段；详情文件 line 6 `**Status**: Planned`、Status Tracking（lines 79–85）requirements `Draft` → clarify `Draft` → plan/tasks/checklist `Planned`；requirements `Related Feature`（:22–41）ID/Name 一致，Q-03 保留独立 Feature 135 与登记自洽；requirements `**Status**: Draft` 有注释（:6–9）声明为作者标注、非生命周期状态（权威在 features.md Status 列），不构成漂移。
- **Checklist H-pass（账实核对）**：两份 checklist 均无 `[Gap]` 标签；旧 `checklists/requirements.md` 42 行全 `[x]`；dated 质量清单 40 条全 `[ ]`（预期原始态，无 `[Gap]`）；`unchecked+unraised+undispositioned=0`。
- **执行 pass**：A 重复 / B 歧义 / C 欠指定 / E 覆盖（域内 FR↔SC、US↔FR）/ F 内部不一致 / G 特性链接 / H 清单均执行；D 宪法对齐仅能基于域内「既有约束」指针文本（constitution 本体在域外，未读，未发现可判定冲突）；I Decision Tension 判定对象为 `plan.md`（域外，未评）。
- **评估为「非 finding」（抽样留痕，避免误报）**：CHK018 CRLF/CR-only 行计数——FR-005 的 LF 切行 + `pin-audit.py::_heading_texts` 同源引用已可判定；CHK030 计划 7 statement 键 vs FR-019「至少含」——「至少含」为开放最小值，允许扩展（`plan.md` cross-domain，非判定）；CHK032 16 文件接线/CHK033 docs-sync——FR-016 明示由 plan 实测 Fact Impact Sweep 决定、FR-022 指向既有流程，属设计委托；CHK038 Tests Mode ON/红先——FR-021 已要求红/绿 fixture + 变异演练；CHK026 `parse`/`format` 成功不发结果标签——由 FR-008/FR-009 可推（仅「仅内容标识」冲突立为 F002）；dated 现状锚点/阶段记录与镜像路径按 do-not-flag 不报。

## Findings

### a1-F001 — `format` 对「非法锚点」的结果类别与 FR-008 封闭定义冲突
- **severity**: HIGH
- **category**: inconsistency（冲突分类）
- **propagation_surface**: `plan.md → contracts → tasks.md → implementation + tests/fixtures`（下游继承同一不对称分类）
- **artifact**: `requirements.md:248 (FR-006)`, `:250 (FR-008)`, `:247 (FR-005)`, `:251 (FR-009)`, `:392 (SC-003)`, `:454/:458 (Clarifications Q/A 3/7)`; `checklists/requirements-quality-2026-12-22.md:39 (CHK013)`

- **statement**: `format` 把「非法锚点」归入 `unsafe-path`，但 FR-008 对 `unsafe-path` 的封闭定义仅含路径规范化/包含约束（绝对路径、前导 `/`、`./`、`.`/`..` 段、空段、尾斜杠、反斜杠形态、NUL/控制字符），而 FR-005 把锚点语法违规（空值、缺 `=`、未知种类、多锚点、未转义 `#`）归 `invalid-locator`、语义/唯一命中失败归 `anchor-unresolvable`。同一谓词（结构化输入中 `format` 收到非法锚点）在不同动作下落入两个互斥封闭结果类别，且 `unsafe-path` 定义根本不覆盖锚点；SC-003（:392）与 Clarifications（:454/:458）重复该不对称映射，CHK013 已将其记为 open 项。
- **evidence**: `grep -n '非法路径或非法锚点' .specify/specs/135-path-time-positioning/requirements.md` → 248, 251；`grep -n '非法路径/锚点' …/requirements.md` → 454, 458；FR-005 line 247「空值…属语法违规记 `invalid-locator`…非空但不满足…记 `anchor-unresolvable`」；FR-008 line 250 `unsafe-path` 定义无锚点子句；SC-003 line 392「format 拒绝非规范时间/非法路径/非法锚点并归 `invalid-locator`/`unsafe-path`」；CHK013 line 39 明言「unknown anchor kind would be `invalid-locator` under `parse` but `unsafe-path` under `format`」。
- **recommendation**: 在需求层二选一并全处一致化：(a) `format` 的非法锚点拒绝归 `invalid-locator`（语法/种类/value 形状）/`anchor-unresolvable`（语义），`unsafe-path` 保持纯路径作用域；或 (b) 显式扩展 FR-008 `unsafe-path` 定义覆盖锚点违规并同步 FR-005/FR-009/SC-003/Clarifications/CHK013；同步计划契约与红/绿 fixture（contracts 为 cross-domain 指针，非本包判定）。

### a1-F002 — 「仅含内容标识」结构化输入：`invalid-locator`（退出 1）与「畸形结构化输入」（退出 2）冲突
- **severity**: HIGH
- **category**: inconsistency（交叉子句对同一输入赋不同封闭失败类/退出码）
- **propagation_surface**: `plan.md → contracts → tasks.md → implementation + tests/fixtures`
- **artifact**: `requirements.md:247 (FR-005)`, `:248 (FR-006)`, `:250 (FR-008)`, `:251 (FR-009)`, `:229 (Edge Cases)`, `:460 (Clarifications)`; `checklists/requirements-quality-2026-12-22.md:64 (CHK026)`

- **statement**: 仅含内容标识（无空间+时间组件）的结构化输入在 FR-005/FR-008/Edge Cases/Clarifications 被明确列为 `invalid-locator`（结果类别 → 按 FR-009 为定位符级失败、退出 1）；但 FR-006 规定结构化字段形态的「必填时间组件与路径字段」，缺必填字段即落入 FR-008/FR-009 的「畸形结构化输入…不走结果类别而按输入错误退出 2」。需求未定义「畸形结构化输入」的封闭边界，同一输入同时满足两条互斥归类与退出码（1 vs 2）。
- **evidence**: `grep -n '只提供内容标识而无空间\|仅含内容标识\|畸形结构化输入' …/requirements.md` → 229, 247, 250, 251, 460；FR-005 line 247「结构化输入只提供内容标识而无空间+时间组件时不构成定位（按 `invalid-locator` 拒绝）」；FR-008 line 250 同时含「仅含内容标识而无空间+时间组件的输入」（`invalid-locator` 列表）与「畸形结构化输入与格式非法内容标识不走结果类别而按输入错误退出 2」；FR-009 line 251 exit 1 含 `invalid-locator`、exit 2 含「畸形结构化输入含格式非法内容标识」；FR-006 line 248「必填时间组件与路径字段」；CHK026 line 64 明确询问该例外归属。
- **recommendation**: 封闭定义「畸形结构化输入」（建议仅限无法解析/类型/未知键等 schema 级错误），并显式写明「仅含内容标识的结构化输入」是 `invalid-locator` 例外（退出 1），或反向迁移为退出 2 并从 FR-005/FR-008/Edge Cases/Clarifications 移除、同步 SC-003 fixture 断言。

### a1-F003 — `parse` 无仓库访问却须披露依赖「仓库对象格式」的封闭时间输入类别
- **severity**: HIGH
- **category**: underspecification（跨子句可判定性缺口）
- **propagation_surface**: `plan.md → contracts → tasks.md → implementation + tests/fixtures`
- **artifact**: `requirements.md:248 (FR-006)`, `:249 (FR-007)`, `:252 (FR-010)`, `:214 (Edge Cases)`, `:391 (SC-002)`; `checklists/requirements-quality-2026-12-22.md:56 (CHK021)`

- **statement**: FR-007 要求 `parse`「保留原始时间输入文本并披露输入类别」且「不访问仓库，不判定 ref/对象/锚点是否可解析」；但 FR-006/FR-010 定义「完整提交」「无歧义缩写提交」「可变 ref」依赖「当前仓库对象格式」（SHA-1 40 位 / SHA-256 64 位）与对象库事实（缩写唯一性、branch/tag 命名）。需求未给出无仓库的词法分类规则（如 40 位小写 hex 在 SHA-256 仓库中按 Edge Cases :214 是完整形状 → resolve 判 `revision-unresolvable`，但 `parse` 须归何类别？64 位 hex 在 SHA-1 仓库？40 位 hex 形态的 branch 名？）。且 SC-002（:391）写时间变体「被识别并在解析时归一化」，而 FR-007 的 `parse` 既不解析也不归一化（归一化属 `resolve`/FR-010），「解析/parse」措辞混用。
- **evidence**: `grep -n '当前仓库对象格式\|不访问仓库\|解析时归一化' …/requirements.md` → 248/339、249/342/392/458、391；FR-006 line 248「无歧义缩写提交 ID（小写十六进制且短于当前仓库对象格式的完整 ID）」；FR-007 line 249「`parse`…披露输入类别…不访问仓库，不判定 ref/对象/锚点是否可解析」；FR-010 line 252「完整提交 ID 长度 MUST 与仓库对象格式一致…完整 ID 形状但长度与仓库对象格式不符判 `revision-unresolvable`」；Edge Cases line 214「如 SHA-256 仓库收到 40 位完整形状」；SC-002 line 391「被识别并在解析时归一化」；CHK021 line 56 记录 40 vs 64 hex 的 parse 归类问题。
- **recommendation**: 在 FR-006/FR-007 增加 `parse` 的无仓库词法输入类别表（例如：40/64 位小写 hex → 完整提交形状；其他小写 hex 且满足最小长度 → 缩写提交形状；其余可接受输入 → 可变 ref；明确 41–63 位与非长度匹配 hex 的归类）并写明 `resolve` 才做对象格式长度核对；将 SC-002 的「解析时归一化」区分/更正为 `resolve` 归一化（或明确 parse 只分类不归一化）。

### a1-F004 — 大写/混合大小写十六进制时间输入的封闭类别未定
- **severity**: MEDIUM
- **category**: ambiguity
- **propagation_surface**: `plan.md → contracts → tasks.md → implementation + tests/fixtures`
- **artifact**: `requirements.md:248 (FR-006)`, `:252 (FR-010)`, `:235 (Edge Cases)`, `:454/:458 (Clarifications)`; `checklists/requirements-quality-2026-12-22.md:55 (CHK020)`

- **statement**: FR-006 仅说「大写或混合大小写十六进制不属提交 ID 类」，FR-010 要求「十六进制对象 ID MUST 为小写 ASCII」，而 Edge Cases :235 与 Clarifications :454/:458 只固定了 `format` 对其拒绝为 `invalid-locator`。`parse`/`resolve` 收到大写/混合大小写 hex（尤其恰为 40/64 长度、且 Git 允许以大写 hex 形态命名 branch/tag）时，是判 `invalid-locator`、作为 ref 继续解析得 `revision-unresolvable`，还是可能命中同名 branch/tag，需求未定，验收场景/SC-002/SC-004 无法唯一断言。
- **evidence**: `grep -n '大写或混合大小写\|大写/混合大小写\|大写十六进制' …/requirements.md` → 212, 235, 248, 264, 338, 391, 454, 458；FR-006 line 248「大写或混合大小写十六进制不属提交 ID 类」；FR-010 line 252「十六进制对象 ID MUST 为小写 ASCII」；Edge Cases line 235 仅述 `format` 拒绝对应 `invalid-locator`；CHK020 line 55 明确记录该未决问题。
- **recommendation**: 在 FR-006/FR-010 明确 `parse`/`resolve` 对大写/混合大小写 hex（按长度形态区分）的分类与结果类别（是否拒绝为 `invalid-locator`、是否仍尝试 ref 解析），并补红 fixture 与 SC 证据行。

### a1-F005 — 路径安全封闭词汇欠量化：「控制字符」「反斜杠形态」未定义且列举开放式
- **severity**: MEDIUM
- **category**: underspecification
- **propagation_surface**: `plan.md → contracts → tasks.md → implementation + tests/fixtures`
- **artifact**: `requirements.md:250 (FR-008)`, `:254 (FR-012)`, `:213 (Edge Cases)`, `:347 (A-14)`; `checklists/requirements-quality-2026-12-22.md:43 (CHK014)`

- **statement**: `unsafe-path` 的封闭判据依赖两个未量化术语——「控制字符」（未给闭集：C0？DEL U+007F？C1 U+0080–U+009F？Unicode Cc？）与「反斜杠形态」（任意 `\`？Windows 盘符/UNC？）；FR-008 的枚举以「等」收尾，使封闭结果类别的触发集开放。此外 Edge Cases :213 列举「前导 `./`、`..` 段」，漏列 FR-012/FR-008 拒绝的中间 `.` 段（如 `a/./b`）；实现与夹具无法从需求唯一推出（或须隐式委托 plan C18，但需求文本未声明该委托）。
- **evidence**: `grep -n '控制字符\|反斜杠形态' …/requirements.md` → 213, 250, 254, 347；FR-008 line 250「…空段、尾斜杠、反斜杠形态、NUL/控制字符等」；FR-012 line 254「NUL 与控制字符」与「`.`/`..` 段」；Edge Cases line 213「前导 `./`、`..` 段」；A-14 line 347 同列未定义词；CHK014 line 43 要求闭区间/定义或显式委托。
- **recommendation**: 闭合词表：枚举控制码位范围（如 U+0000–U+001F、U+007F，是否含 U+0080–U+009F）、定义反斜杠拒绝（如任意 U+005C）、把「等」改为封闭列举并说明无其他豁免；对齐 Edge Cases :213 与 FR-012 的 `.`/`..` 段规则；若确归 plan，应在 FR-012/Q-01 写明委托范围。

### a1-F006 — FR-019「无第二份封闭元组」与「与自身条件表比对」张力及事实加载仓库未定
- **severity**: MEDIUM
- **category**: inconsistency
- **propagation_surface**: `plan.md → contracts → tasks.md → implementation + tests/fixtures`
- **artifact**: `requirements.md:249 (FR-007)`, `:262 (FR-019)`, `:392 (SC-003)`, `:396 (SC-007)`, `:419 (Shared Strings STR-002)`; `checklists/requirements-quality-2026-12-22.md:67 (CHK029)`

- **statement**: FR-019 同时要求「MUST NOT 在代码内保留第二份封闭元组」和「启动时从事实读取并与自身条件表比对，失配、缺失或损坏 MUST 作为输入错误退出 2」；「自身条件表」无定义——若其中保存期望封闭值即与「无第二份封闭元组」互斥，若仅含分支逻辑则「失配」如何被检出未说明。SC-003/SC-007 重复「失配退出 2 且无第二份封闭元组」。另外 FR-007/FR-019 未说明 `resolve`/`check` 以显式 `--repo` 指向非框架仓库时，[[STR-002]] 从引擎所属框架安装读取还是从目标仓库读取，影响客户端项目行为与缺失/损坏判定。
- **evidence**: `grep -n '条件表\|失配' …/requirements.md` → 条件表仅 262；失配 249, 251, 262, 264, 342, 392, 458；FR-019 line 262 原句；FR-007 line 249「封闭结果类别 MUST 与声明事实 [[STR-002]] 一致（…缺/坏/失配退出 2，MUST NOT 在代码内保留第二份封闭元组或静默默认）」；SC-003 line 392「声明事实缺失/损坏/失配退出 2 且无第二份封闭元组」；STR-002 line 419 路径为框架源 `shared/declarations/facts/path-time-positioning.yaml`；CHK029 line 67 记录同一张力与加载仓库问题。
- **recommendation**: 定义「条件表」的允许内容（例如仅行为分派/结构校验、不含封闭值清单；「失配」指 `declaration_reader` schema/键集校验失败或结构不符）或删除比对义务；显式规定 [[STR-002]] 从引擎安装的框架源/运行时镜像加载（不取目标 `--repo`），并写清两者并存时的优先级；同步 FR-007/FR-019/SC-003/SC-007。

### a1-F007 — Edge Cases 拒绝「`rev:path` 组合」与规范形态 `<commit-id>:<path>` / 可变 ref 输入冲突
- **severity**: MEDIUM
- **category**: ambiguity
- **propagation_surface**: `plan.md → contracts → tasks.md → implementation + tests/fixtures`
- **artifact**: `requirements.md:216 (Edge Cases)`, `:248 (FR-006)`, `:249 (FR-007)`, `:252 (FR-010)`

- **statement**: Edge Cases :216 写「时间组件使用区间…、相对表达式…、reflog 选择符或 `rev:path` 组合：不属本机制封闭时间值域，按 `invalid-locator` 拒绝」。但规范文本形态本身就是 `<commit-id>:<path>[#<anchor>]`（FR-006 :248），且可接受时间输入含 `HEAD`/branch/tag；按 FR-006 固定分段（首个 `:` 切分），`HEAD:<path>`、`<branch>:<path>`、`<tag>:<path>` 正是合法时空定位输入（字面即 `rev:path` 形状）。该条未限定其仅指左侧落在封闭时间域之外的 Git revision 表达式，按字面读会与规范形态及可变 ref 输入规则矛盾，`resolve`/`parse` 对 `HEAD:README.md` 这类输入是否合法无法唯一判定。
- **evidence**: `grep -n 'rev:path' …/requirements.md` → 仅 line 216；FR-006 line 248 规范形态 `<commit-id>:<path>[#<anchor>]`、步骤 (1)「在第一个 `:` 处切分…`HEAD`/branch/tag 名不含 `:`」、可接受变体含 `HEAD`/branch/tag；FR-010 line 252 接受可变 ref 输入并归一化；FR-007 line 249 `resolve` 接受一条定位符（时间可接受变体）。全文仅 :216 出现 `rev:path` 拒绝字样，无豁免/澄清。
- **recommendation**: 将 :216 改写为仅拒绝「左侧不在封闭时间值域内的 Git revision 表达式」（如 `base..head:path`、`HEAD~1:path`），并显式声明 `<accepted-time-input>:<path>`（含 `HEAD:<path>`、`<branch>:<path>`、`<tag>:<path>`）为合法输入；为两类各补 fixture。

### a1-F008 — 批量 `check`/环境错误的逐项输出与退出码 2 覆盖关系未定
- **severity**: MEDIUM
- **category**: ambiguity
- **propagation_surface**: `plan.md → contracts → tasks.md → implementation + tests/fixtures`
- **artifact**: `requirements.md:249 (FR-007)`, `:250 (FR-008)`, `:251 (FR-009)`, `:392 (SC-003)`; `checklists/requirements-quality-2026-12-22.md:65 (CHK027)`

- **statement**: FR-009 规定退出码优先级 `2>1>0` 与「环境/输入错误不得伪造逐项 `resolved`」，FR-007 要求批量 `check`「逐项封闭结果与聚合退出判定，按输入顺序稳定输出且每项携带输入索引」；但未规定环境/输入错误（`not-a-git-repo`、`unreadable`、事实缺失/损坏/失配、畸形结构化输入）发生时是否仍输出逐项行/是否允许逐项失败标签随退出 2 出现、环境检查与逐项求值的先后顺序，以及哪些退出 2 条件携带结果类别（`not-a-git-repo`/`unreadable` 属 11 类封闭结果）而哪些不携带（用法/畸形输入/内容标识格式非法「不走结果类别」）。批量输出形态与结果计数因此不可唯一验收。
- **evidence**: `grep -n '环境/输入错误\|not-a-git-repo' …/requirements.md` → 249, 251, 250, 251, 253, 254, 392, 393, 456, 458 等；FR-007 line 249 批量逐项输出句；FR-008 line 250 含 11 类（含 not-a-git-repo/unreadable）与「畸形结构化输入与格式非法内容标识不走结果类别而按输入错误退出 2」；FR-009 line 251 exit 2 列表与「环境/输入错误不得伪造逐项 `resolved`」；SC-003 line 392；CHK027 line 65 明确记录该问题。
- **recommendation**: 明确规则：例如「仓库上下文/事实/输入校验先于逐项求值；环境错误整体中止，仅返回单条错误记录（`not-a-git-repo`/`unreadable` 可带结果类别）且零逐项行；用法/畸形输入无结果标签；上下文合法时才输出有序逐项行」；在 FR-009/SC-003 落为可断言条款并配批量夹具。

### a1-F009 — FR-004 / FR-014 枚举项数与两张展开表行数不一致且未声明映射
- **severity**: LOW
- **category**: traceability（枚举↔表格奇偶一致性不可机械判定）
- **propagation_surface**: `plan.md → contracts → tasks.md → implementation guards`（owner 文档表奇偶/守卫）
- **artifact**: `requirements.md:246 (FR-004)`, `:268–284 (13 行边界表)`, `:257 (FR-014)`, `:286–305 (14 行采用表)`; `checklists/requirements-quality-2026-12-22.md:30 (CHK007)`, `:79 (CHK035)`, `:104 (Open findings posture)`

- **statement**: FR-004 逐项枚举 14 个相邻概念，但展开表仅 13 行（:272 将「普通文件路径 / Markdown 链接 / docs `Source:` pointer」合并为一行）；FR-014 逐项枚举 15 个面类，但采用分类表仅 14 行（:299 将 review/verification/checkpoint/状态脊/seal 五者并入一行，同时 :292/:293 把首项拆为两行）。表内单元格实际覆盖全部枚举项（无遗漏），但枚举→行的映射未写明，行数奇偶/owner 表覆盖率类守卫无法仅凭需求文本判定（CHK007/CHK035 已列 open）。
- **evidence**: 表行程序计数（python 逐行统计 `|` 表格行并去掉表头/分隔行）：边界表 13 行（requirements.md :272–284）、采用表 14 行（:292–305）；逐项人工清点：FR-004 :246 枚举 14 项（普通路径/Markdown 链接、docs `Source:` pointer、`path#Heading`、`path:line`、技能引用、证据指针、journal 指针+`commit:<sha>`、提交/区间引用、依赖版本 pin、seal `pinned_commit`、状态脊字段、Anchor/Goal、git 用法、内容标识），FR-014 :257 枚举 15 项（活交叉引用与链接、`path#Heading`+pin-audit、`path:line`、技能引用、证据指针、journal 指针、提交/区间引用、依赖版本 pin、seal 回执、状态脊与 checkpoint、评审与验证记录、feature 注册表/详情、history/session/knowledge、Anchor/Goal、commands/templates/skills/agents 指令面）；`grep -n '13 行\|14 个面类\|14 行' checklists/requirements-quality-2026-12-22.md` 与 Notes line 104 同向记录。
- **recommendation**: 在两表增补一行映射说明或增加「覆盖的 FR-004 概念 / FR-014 面类」列（或把 FR-004/FR-014 的枚举改为与表格同粒度），使行数/奇偶及 owner 表覆盖检查可机械判定；同步 checklist CHK007/CHK035 状态。

### a1-F010 — SC-010 证据指针含未绑定占位符 `<sha>`（`eas-snapshot-<sha>.txt`）
- **severity**: LOW
- **category**: traceability
- **propagation_surface**: `requirements.md (SC-010 acceptance evidence) → plan/verification evidence lookup`
- **artifact**: `requirements.md:399 (SC-010)`, `:412 (SC-010 Source)`; `features/135-path-time-positioning.md:71 (Related Files)`; `checklists/requirements-quality-2026-12-22.md:90 (CHK040)`

- **statement**: SC-010 的允许差异集参照物以 `test-evidence/eas-snapshot-<sha>.txt` 命名，`<sha>` 在 requirements 全文未绑定具体值（SC-010 正文与 Measurement Sources :412 均为占位形态；详情文件 :71 同）；验收者仅凭 requirements 文本无法解析到唯一证据文件，需扫描证据目录或读取域外 plan 制品才能确定。EAS 成员清单仅以「plan 的 Expected Artifact Set 具名成员」指针引用，本域不判定其成员数/`list_sha256` 一致性（cross-domain）。
- **evidence**: `grep -n 'eas-snapshot' .specify/specs/135-path-time-positioning/requirements.md` → 399, 412（字面 `test-evidence/eas-snapshot-<sha>.txt`，全文无具体 sha 绑定）；`grep -n 'eas-snapshot' .specify/features/135-path-time-positioning.md` → line 71 同样模板化；CHK040 line 90 要求 `<sha>` 可解析。
- **recommendation**: 将 SC-010 与 Measurement Sources（及详情 Related Files）中的 `<sha>` 替换为实际快照文件名/指纹（或在 requirements 内定义 `<sha>` 的确定来源，如 plan 阶段提交哈希并按既有 snapshots 命名规则唯一解析），同时保留只读指针；如该快照名属 plan-owned，仅作最小文字回填（不触及 plan 语义）。

## 证据边界（Evidence boundary）

- 本包严格只读五个域内文件 + 三个口径校准文件；**未读取** `plan.md` / `tasks.md` / `contracts/` / `data-model.md` / `quickstart.md` / `research.md` / `feature-ref.md` / `test-evidence/*` 内容，也未读取其他 analyze 包 findings。凡涉及 plan 契约条款号（`Cnn`）、EAS 成员数、plan/tasks 行数、证据文件内容的引用均为 **cross-domain** 指针，只作非判定引用。
- 未独立验证：`.specify/features/` 详情文件总数（clarify 记录 119）、`test-evidence/` 各证据文件内容与存在性（含 `verbatim-check.txt`、`checklist-gates.txt`）、features.md 中其他 Feature 行、constitution 本体（D pass 仅基于域内约束指针文本）。域内可复算读数与校验器复跑结果见上「检查覆盖摘要」。
- 未执行 CRITICAL/HIGH 独立验证器派发（本包为分析包，非验证器层；验证读数由编排者另行派发）。
