# Data Model — 134-skill-delegation（技能委派、声明面、只读校验与后处理归属）

**Spec**: `.specify/specs/134-skill-delegation/requirements.md`
**Date**: 2026-12-21
**Scope note**: 本文件是 plan 阶段逻辑模型（实体、字段、取值域、状态转移、不变量与校验规则）；概念含义的 owner 是 `shared/definitions/skill-delegation-definitions.md`，机器读封闭值域的 owner 是 `shared/declarations/facts/skill-delegation.yaml`；本文件不重定义既有 owner 的封闭集（superagent/subagent/skill-reference/surface/stateful/feedback 等按指针引用）。

## 1. 实体（E-01…E-13）

### E-01 Skill Delegation（一次技能委派调用）

| Field | Type | Notes |
|-------|------|-------|
| `caller_skill` | skill name | 发起委派的正在执行的技能（调用者） |
| `target_raw` | string | 目标技能 raw 引用（经 § 声明/载荷归一化） |
| `target_normalized` | skill name / path+layer | 归一化输出（outcome 必须为 `skill`） |
| `form` | enum [[STR-002]] / [[STR-003]] | 恰选其一，逐字记录于调用者结果/回传（C-13） |
| `inline_reason` | enum [[STR-004]] / [[STR-005]] / [[STR-006]] \| null | 仅 `inline-session` 时必填且来自封闭集（C-16） |
| `condition_basis` | string? | 触发的声明行/条件依据（动态触发记录，C-35） |
| `chain` | E-03 | 链身份与深度位置（C-25） |
| `input_payload` | envelope composition | 既有信封字段组合（C-18）；无第二 schema |
| `return` | E-08 \| null | 结构化回传（C-21） |
| `write_domain` | string / territory | 声明的写线/写域（C-29） |
| `state` | enum `planned` \| `dispatched` \| `returned` \| `rejected` | 未选形态/非法内联理由/循环/超深度/缺字段 → `rejected`（无第二次执行） |

- 状态转移：`planned → dispatched → returned`（隔离形态）或 `planned → returned`（内联形态）；任一校验失败 → `rejected` 并具名理由码。

### E-02 Delegation Form（委派形态，封闭两值）

| Field | Type | Notes |
|-------|------|-------|
| `value` | literal | `isolated-subagent`（默认）\| `inline-session`（特殊） |
| `default` | bool | `isolated-subagent` 为默认：有界载荷 + 合法隔离承载必选（C-15） |
| `inline_reasons` | closed set | `session-bound-context` / `no-isolated-carrier` / `interactive-continuity`（C-16） |
| `rejected_reasons` | open rejection | 省事 / 更快 / 简单 / 成本 / 闭合集外 / 无理由 → 具名「非法内联理由」拒绝（C-15） |
| `concurrency` | enum | 隔离=可作并发单元（N≥2 须合法进程承载）；内联=严格串行、永不计并发/槽位/reserve（C-16, C-28） |

封闭：两值与三理由均大小写敏感、不得由技能/配置扩展（C-13, C-16）；两值不落 fact（R-05）。

### E-03 Delegation Chain（委派链身份）

| Field | Type | Notes |
|-------|------|-------|
| `parent_id` | identity | 父执行/父技能身份 |
| `child_id` | identity | 隔离子执行派发 label；内联=目标技能身份 + 调用链记录 |
| `run_id` | string | 共享 run 身份（既有 run-id 规则） |
| `root_id` | identity | 链根执行身份 |
| `depth` | int ≥ 0 | 链根执行=0，每层 +1；上限 2 条委派边（C-27） |
| `feature` | {`requirement_key`, `feature_id`?}? | 存在时逐层携带；进入记账 `--feature`/`--feature-id`（C-25, C-50） |
| `active_ancestry` | identity set | 用于自委派/祖先回环拒绝（C-26） |
| `children` | list of per-child result | 逐子项结果/证据/失败/异常；聚合不改写子证据（C-25） |

### E-04 Delegation Declaration（技能声明小节）

| Field | Type | Notes |
|-------|------|-------|
| `skill` | skill name | 声明所属技能（两层同规） |
| `path` | repo-relative path | `skills/external/<name>/SKILL.md` 或 `skills/internal/<name>/SKILL.md`（client 树对应 `.specify/skills/...`） |
| `section_state` | enum `absent` \| `empty` \| `non-empty` \| `duplicate` | 缺席/仅空行+注释 → 不委派；重复 H2 → `malformed-delegation-declaration` |
| `entries` | list of E-05 | 声明条目（仅非空小节） |
| `normalized_targets` | skill name set | 用于未声明审计与重复/环判断（C-34, C-39） |

### E-05 Declaration Entry（声明条目）

| Field | Type | Notes |
|-------|------|-------|
| `line` | int | 1-based 行号 |
| `raw_target` | string | 单个反引号内的单个 raw 引用（不含复合/空引用） |
| `normalized_target` | skill name \| path+layer \| null | 归一化输出须为 `skill`，否则 `unresolvable-delegation-target` |
| `condition` | string | 去首尾空白后非空自由文本；空 → `empty-delegation-condition` |
| `grammar_status` | enum `ok` \| `malformed` | 形状不符 → `malformed-delegation-declaration` |

### E-06 Validation Finding（校验/审计 finding）

| Field | Type | Notes |
|-------|------|-------|
| `code` | enum(7) | 见 V-01；逐字来自 fact `finding_labels` |
| `skill` | string | 受影响技能名 |
| `path` | repo-relative path | 文件路径 |
| `line` | int | 1-based 行号（文件级取节标题行或 1） |
| `detail` | string | 用户可读事实句（含触发事实，如重复节/环路径/未声明目标） |
| `order_key` | tuple（派生，不序列化） | 仅排序用 `(path, line, code, skill)`；JSON 输出键恰为 C-37 的 `code`/`skill`/`path`/`line`/`detail` 五键 |

### E-07 Delegated Execution Reference（未声明审计候选）

| Field | Type | Notes |
|-------|------|-------|
| `skill` | string | 源技能 |
| `line` | int | span 所在行号 |
| `sentence` | string | 反引号外句末标点切分后的所在句 |
| `raw_ref` | string | 单个反引号 span 内容 |
| `target` | skill name | 归一化结果，且 ≠ 自身技能、≠ `run-skills` |
| `cue` | string | 句中命中的 `execution_context_verbs` 成员 |
| `excluded` | bool + group | 命中 pointer/handoff/inbound/negation/runner 任一排除组即 true（C-41） |
| `declared` | bool | 目标是否在源技能声明归一化目标集中；false → `undeclared-delegation-target` |

### E-08 Delegation Return（结构化回传）

| Field | Type | Required |
|-------|------|----------|
| `result_path` | path | yes |
| `evidence_pointer` | path/pointer | yes |
| `anomaly_line` | string | yes（无异常时明确写「未发现异常」；异常时 `ANOMALY: <一句话事实>`） |
| `concurrency_triple` | {requested, effective, effective_reason} | yes（缺区间用 `not_evaluated`，禁 0/估算） |
| `returner_identity` | identity | yes |
| `harness_receipt` | `harness=<path>` \| `harness=absent` | 隔离形态 yes；内联 MUST NOT 伪造 |
| `settlement_evidence` | Termination settlement | 隔离形态 yes（既有封闭值集）；内联 MUST NOT 伪造 |
| `state_sync_line` | string? | 被委派有状态技能执行写入点时存在；调用者原样保留（C-23, C-53） |

- 缺任一必需项 → `incomplete`：父层 MUST NOT 消费结论、MUST NOT 补填（C-21）。

### E-09 Delegated Unit Record Key（记账单元键）

| Field | Type | Notes |
|-------|------|-------|
| `unit_id` | string | `/speckit.<cmd>` \| `skill:<name>`（内联/隔离同） \| `custom:<owner>/<name>` |
| `run_id` | string | 链内共享 |
| `feature` | string? | 存在特性上下文时 `--feature <requirement-key>` |
| `feature_id` | string? | 已登记时 `--feature-id <ID>` |
| `unit_type` | enum(existing) | `command` / `skill` / `custom-unit` / `agent`（exec-quant 既有域，零改动） |
| `dedupe` | enum | 同 `(unit_id, run_id)` 第二次起 `duplicate: true`（feedback/run-determination）/ exec-quant duplicate 提示，不写第二条 |
| `simple_skip` | bool | `--complexity simple` → `{"skipped": "simple-unit"}`，不写判定记录 |

### E-10 Post-Processing Obligation Map（后处理归属，指针表）

| Layer | Obligation | Owner pointer |
|-------|-----------|---------------|
| 单元自身 | Run Determination / Exec Quant / Feedback Record（步骤 1–3） | `shared/workflow/feedback-step.md` § Nesting rule；`run-determination.py` / `exec-quant.py` / `feedback-utils.py` |
| 单元自身 | STATE-SYNC 提示行（`stateful: true` 写入点后） | `shared/definitions/stateful-skill-definitions.md` § State-Sync Notice at Execution End |
| 现有 owner | 只读阶段记账例外与 `WRAPUP-DEFERRED: <原因>` 补跑 | `skills/external/sdd-loop-driver/references/stage-prompts.md` |
| 单元自身 | closeout / artifact commit（产出制品者） | `shared/workflow/artifact-commit-step.md` |
| 现有 owner | probe 归因（`unit_id → probe object`） | `shared/definitions/probe-definitions.md` |
| 现有 owner | observer/journal、证据、镜像 | 既有 owner（不新增第二套） |
| 131 owner | pre-action 结构审视读数记录（不同记录类，不写第二份） | `shared/definitions/pre-action-structure-review-definitions.md`（不改写、不依赖其未落地句） |

### E-11 Skill-Delegation Fact Entry（声明事实）

| Field | Type | Notes |
|-------|------|-------|
| `fact` | literal | `skill-delegation` |
| `kind` | literal | `mapping` |
| `statement` | mapping | 恰 5 键，见 V-20 / C-40 |
| `consumers` | list | `scripts/python/skill-delegation-check.py`、`tests/contract/test_skill_delegation_validator_contract.py` |
| `former_carriers` | list | `[]` |
| `note` | string? | 可选说明 |

### E-12 Checker Envelope（检查器输出）

| Field | Type | Notes |
|-------|------|-------|
| `schema_version` | int | `1` |
| `action` | literal | `"check"` |
| `tree_mode` | enum | `framework-source` \| `client-install` |
| `verdict` | enum | `pass` \| `fail` |
| `skills_checked` | int | 实际扫描技能数 |
| `findings` | array of E-06 | 排序 `(path, line, code, skill)` |
| `fact` | literal | `"skill-delegation"` |
| 退出码 | int | 0 pass / 1 fail / 2 input error（stderr 诊断，无猜测性 pass 信封） |

### E-13 Wiring Surface（接线面与镜像映射）

| Surface | Source | Mirrors / copies | Action |
|---------|--------|------------------|--------|
| 概念 owner | `shared/definitions/skill-delegation-definitions.md` | `.specify/shared/definitions/skill-delegation-definitions.md` | create |
| 声明事实 | `shared/declarations/facts/skill-delegation.yaml` | `.specify/shared/declarations/facts/skill-delegation.yaml` | create |
| 声明层登记 | `shared/declarations/contract.yaml` | `.specify/shared/declarations/contract.yaml` | modify (append 1 line) |
| 只读检查器 | `scripts/python/skill-delegation-check.py` | `.specify/scripts/python/skill-delegation-check.py` | create |
| 反嵌套 additive 句 | `shared/definitions/subagent-definitions.md` | `.specify/shared/definitions/subagent-definitions.md` | modify |
| 派发治理接入 | `skills/internal/run-agent/SKILL.md` | `.specify/skills/internal/run-agent/SKILL.md` | modify |
| 框架地图 | `shared/definitions/framework-map.md` | `.specify/shared/definitions/framework-map.md` | modify (+3 rows) |
| 技能模板 | `templates/skills-template.md` | `.specify/templates/skills-template.md` | modify (comment pointer) |
| 技能脚手架 | `scripts/bash/create-new-skill.sh` | `.specify/scripts/bash/create-new-skill.sh` | modify (comment pointer) |
| 技能指南 | `templates/skills.md` | `.specify/templates/skills.md` + `.specify/skills.md`（byte-identical） | modify |
| 技能参考文档 | `docs/reference/skills/specification.md` | — | modify |
| 创作/改进/运行接入 | `skills/external/create-skills/{SKILL.md,references/skill-creation-quality-checklist.md}`、`skills/external/improve-skills/SKILL.md`、`skills/internal/run-skills/SKILL.md` | `.specify/skills/...` | modify |
| 8 技能声明回填 | manage-instructions / manage-todo / research-feature / sdd-loop-driver / sdd-project-setup / sdd-house-keeping / humanize-conclusion / coaching-skills `SKILL.md` | `.specify/skills/...` | modify (add section only) |

## 2. 不变量（I-01…I-14）

- **I-01 单一 owner**：技能委派概念定义/闭集只存在于 `shared/definitions/skill-delegation-definitions.md`；既有 owner 只含指针与最小修订，无第二定义点。
- **I-02 单一机器值域 owner**：校验器判决路径的封闭值域只存在于 `shared/declarations/facts/skill-delegation.yaml`；检查器源码不内嵌第二份字面量（由 AST/常量扫描守卫断言）。
- **I-03 形态封闭**：任一次委派恰为两形态之一；`inline-session` 必带三理由之一；两闭集与深度上限不可由技能/配置扩展。
- **I-04 继承而非重建**：输入载荷字段均映射既有信封；不新增载荷 schema、派发机制、存储、注册表、运行时、调度器、队列或依赖。
- **I-05 回传完整性**：回传缺任一必需项即不完整；父层不消费、不补填；失败/异常逐层原样上送。
- **I-06 内联保留**：内联形态原样保留被委派技能的异常行与 STATE-SYNC 提示行；不伪造派发边/结算/harness。
- **I-07 链有界**：自委派/祖先回环拒绝（`delegation-cycle`）；深度 ≤ 2 条委派边，超限拒绝（`delegation-depth-exceeded`）。
- **I-08 不放大**：委派不新增槽位/预算；N≥2 并发仅合法进程承载；内联永不计并发；缺区间记 `not_evaluated`。
- **I-09 写域安全**：并发写域不相交（既有机制串行化/拒绝）；内联不越出调用者写域；不引入第二把锁。
- **I-10 反嵌套保持**：既有反嵌套禁令逐字保留；仅允许 A-08 的单一声明目标叶子任务权威 additive 边界；`dispatch_duty` 不因委派授予。
- **I-11 声明是潜在集合**：动态触发按条件求值；不静态全量调用；未触发不构成缺陷；未声明执行引用是缺陷。
- **I-12 零写盘只读检查器**：检查器仅读；退出码 0/1/2；同输入同输出；缺失/坏 fact → exit 2。
- **I-13 逐单元自记**：链上每个运行时可达合格单元以自身 `(unit_id, run_id)` 记账；共享 run id、unit_id 互异；同键至多一条；不代写/不回填/不父写子或子写父。
- **I-14 范围闭合**：变更集 ⊆ `requirements.md` SC-010 的允许差异集（单一公式与 EAS 快照 `test-evidence/eas-snapshot-896b3f05d.txt` 见 SC-010；注册载体已由 EAS lifecycle-target 成员承载）；131 owner 与既有引擎 schema 逐字节未改；无 push。

## 3. 校验与转换规则（V-01…V-20）

- **V-01 finding 标签封闭集**（7）：`delegation-cycle`、`undeclared-delegation-target`、`unresolvable-delegation-target`、`duplicate-delegation-target`、`forbidden-delegation-target`、`empty-delegation-condition`、`malformed-delegation-declaration`；发射标签 MUST ∈ 事实 `finding_labels`。
- **V-02 声明节识别**：跳过 frontmatter/围栏代码块/HTML 注释后，H2 行 `rstrip()` 精确等于 `declaration_grammar.heading`；≥2 节 → `malformed-delegation-declaration`；节范围到下一个 H1/H2；仅空行/注释 → 不委派。
- **V-03 条目文法**：`item_prefix` 开头 + 单 `target_delimiter`（反引号）包裹单个非空 raw 目标 + `separator`（空格 U+2014 空格）+ 非空条件；一行恰一目标；不满足 → `malformed-delegation-declaration`。
- **V-04 条件空**：形状成立但条件 `strip()` 为空 → `empty-delegation-condition`（不重复报 malformed）。
- **V-05 目标归一化**：按 skill-reference-definitions 接受形式 + NP-2…NP-8（invocation 语境）；空/复合/placeholder/`command-surface`/失败 → `unresolvable-delegation-target`。
- **V-06 重复目标**：同一声明内归一化目标第二次起 → `duplicate-delegation-target`。
- **V-07 禁用目标**：归一化目标 ∈ 事实 `driver_loop_targets` → `forbidden-delegation-target`。
- **V-08 环**：目标 == 自身，或声明图中目标经声明边可达回源技能 → `delegation-cycle`（每条环边一 finding，detail 给环路径）。
- **V-09 审计扫描面**：仅 `SKILL.md` 正文，剥离 frontmatter/围栏/HTML 注释/声明节/Programmatic Contract 节；`references/**/*.md` 不扫描。
- **V-10 审计候选**：单个反引号 span 归一化为 `skill`；排除自身、`run-skills`、placeholder。
- **V-11 指令语境**：句级（`。`/`；`/`;` + 反引号外句末 `.`/`!`/`?` 切分）含 `execution_context_verbs` 任一成员（英文 whole-word；中文子串）。
- **V-12 排除组**：命中 `audit_exclusion_markers` 任一组成员（pointer / handoff / inbound / negation / runner）即该句不判（成员见 C-41）。
- **V-13 未声明判定**：候选目标不在源技能声明归一化目标集中 → `undeclared-delegation-target`；A-11 回填后 61 技能合计 0 条。
- **V-14 输出排序与退出码**：`(path, line, code, skill)` 升序；0 无 finding / 1 有 finding / 2 输入错误；JSON 信封键集合固定（E-12）。
- **V-15 只读与脚本接口**：零写盘/零 mtime 变更；`-h`/`--help`、`--version` 零副作用；未声明选项非零退出；缺失/坏 fact 经 `declaration_reader` 降级 exit 2。
- **V-16 树模式**：`framework-source`（skills/external 或 internal 存在）> `client-install`（`.specify/skills` 存在）> 否则 exit 2。
- **V-17 事实加载**：`block-subset/v1` 可解析；mandatory keys 齐全；`kind: mapping`；`fact` 名为 `skill-delegation`；`statement.finding_labels` 恰 7 值；`declaration_grammar` 四键；`driver_loop_targets` 非空序列；`execution_context_verbs` 非空序列；`audit_exclusion_markers` 五组非空；任一缺失/错型 → 加载即失败（exit 2）。
- **V-18 形态选择**：有界载荷 + 合法隔离承载 → 必选 `isolated-subagent`；仅三理由之一成立才可选 `inline-session`；其他理由/无理由 → 拒绝为非法内联理由，不静默降级；`no-isolated-carrier` 必须伴随载体探针/宿主能力读数。
- **V-19 回传完整性**：缺字段检测覆盖 E-08 的 7 个必填（隔离）或 5 个必填（内联）；缺项即 `incomplete`。
- **V-20 事实 statement 键顺序与成员**：`finding_labels`, `declaration_grammar`, `driver_loop_targets`, `execution_context_verbs`, `audit_exclusion_markers`；精确成员取值见 C-40/C-41；`tests/contract/test_skill_delegation_validator_contract.py` 以 `declaration_reader.parse_subset` 钉住。
