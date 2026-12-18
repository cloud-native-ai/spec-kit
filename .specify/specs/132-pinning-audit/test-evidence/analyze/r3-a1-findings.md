# analyze-r3-a1 findings — 132-pinning-audit

- **Package**: `analyze-r3-a1`（round 3；repair-r2 提交 `ace1e803e` 后全量重跑，以当前工作树工件独立重新检测；未参考前轮 findings 文件）
- **Executor**: `132-pinning-audit-analyze-r3-a1` — SDD Analysis Worker（只读检测；本包只做检测，不做验证波）
- **Line / Run / Spec**: `132-pinning-audit` · `r20261218T024023Z-132a` · `.specify/specs/132-pinning-audit` · `flow_class=execution`
- **Date**: 2026-12-18
- **Harness**: `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit/AGENTS.md`
- **Authority readset**: `.specify/skills/internal/analyze-artifacts/SKILL.md`、`references/detection-and-severity.md`、`references/validation-and-report.md`
- **Read domain（唯一判定依据）**:
  - `.specify/specs/132-pinning-audit/requirements.md`
  - `.specify/specs/132-pinning-audit/checklists/requirements.md`
  - `.specify/specs/132-pinning-audit/checklists/requirements-quality-2026-12-18.md`
  - `.specify/features.md`
  - `.specify/features/132-pinning-audit.md`
  - `.specify/features/120-pinning-methodology.md`
- **读域外（不作判定依据）**: `.specify/constitution.md`（Pass D 无法裁定）；`plan.md` / `tasks.md` / `contracts/` / `data-model.md` / `test-evidence/` 内容（Pass I 的判定对象 `plan.md` 在读域外 → 未裁定）；涉及读域外内容的唯一一处已在 finding 中标注 `cross-domain` 并说明未裁决。

## Tool Readings（只读确定性读数）

- `validate-requirements.py .specify/specs/132-pinning-audit/requirements.md` → rc 0；`status: ok`；`id-contiguous` / `doc-order` / `ref-resolvable` / `marker-count` / `dup-id` / `path-marker` / `assumptions-required` 全 pass；`scanned: 369 lines, 30 definition rows, 8 shared strings`；`0 error(s), 0 warning(s)`。
- `validate-checklist.py .specify/specs/132-pinning-audit/checklists/requirements-quality-2026-12-18.md --requirements .specify/specs/132-pinning-audit/requirements.md --json` → rc 0；`status: ok`；`chk-contiguous` / `traceability` / `forbidden-leading` / `file-line` / `soft-cap` 全 pass；`scanned: 99 lines, 40 items, 40 traceable, traceability_ratio 1.0`；0 error / 0 warning。
- `pre-analyze-check.py --stage requirements --spec-dir .specify/specs/132-pinning-audit --repo .`（`.specify/skills/sdd-loop-driver/scripts/pre-analyze-check.py`）→ `decision=pass`，`errors=0`，`advisories=129`（全部为 `missing-path` / `external-clause` 提示类，无 error），`waived=0`。
- 结构读数（只读统计）：FR=20（FR-001…FR-020）、SC=10（`Path: final` 6 / `supporting` 4）、USER STORY=6、验收场景=21、Edge Cases=15、A=16、RS=12、EP=7（verified 5 / unverified 2）、STR=8、Q=10；`features.md` 数据行 124 = `**Total Features**` 124，120/132 行状态分别 `Ready for Review` / `Planned`，与两份详情文件 `**Status**` 一致。
- 未运行（判定对象在读域外）：`validate-tasks.py` / `validate-decision-tensions.py` / `clause_extract.py` / `account-clause-coverage.py`（读域不含 tasks / plan / contracts；覆盖记账包为 r3-a3）。

## Detection Passes（摘要）

| Pass | 状态 | 结果 |
|------|------|------|
| A duplication | 已跑 | 无 actionable duplication（FR-002 / FR-014 / 显式排除项 / SC-005 的边界重述带 FR 指针，属分层重述而非漂移副本，按 do-not-flag / stale-copy 测试不报） |
| B ambiguity | 已跑 | 见 r3-a1-F005、r3-a1-F013；其余歧义问题仅存在于 checklist 的未勾选提问项，本包不重复上抛 |
| C underspecification | 已跑 | 见 r3-a1-F001、r3-a1-F002、r3-a1-F003、r3-a1-F006 |
| D constitution alignment | 未裁定 | `.specify/constitution.md` 在读域外（brief：D 仅当 constitution 在读域内） |
| E coverage gaps | 已跑 | 见 r3-a1-F007、r3-a1-F011；无「需求零承载」缺口（20/20 FR 至少在一条验收场景或 SC 有映射；10/10 SC 在验收场景有映射） |
| F inconsistency | 已跑 | 见 r3-a1-F004、r3-a1-F008、r3-a1-F009、r3-a1-F010、r3-a1-F012 |
| G feature relevance/linkage | 已跑 | Feature 132 ↔ 120 绑定双向一致（requirements `Related Feature`、features.md 两行、两份详情 Related Specifications / Latest Review 互证）；索引行与详情文件的阶段记录同步到 checklist（最新阶段 = checklist，两记录面均含 2026-12-18 checklist 行）；`Status` 字段一致（132 Planned / 120 Ready for Review）；仅 Overview 残留一处 clarify 时点措辞（r3-a1-F009） |
| H checklist pass | 已跑 | 见 `## Checklist Accountability`：6 个未勾选 `[Gap]` 项全部 raised-as-finding，残差 0 |
| I decision tension records | 未裁定 | 判定对象 `plan.md` 在读域外，未读取 / 未判定 |

## Findings

### r3-a1-F001 · MEDIUM · underspecification
- id: r3-a1-F001
- severity: MEDIUM
- category: underspecification
- artifact: `.specify/specs/132-pinning-audit/requirements.md:202`、`:80`、`:249`、`:313`、`.specify/specs/132-pinning-audit/checklists/requirements-quality-2026-12-18.md:27`
- statement: FR-009 只列出 JSON 顶层键 `exit_scope`，需求文本没有定义该键的取值域及其与进程退出码 0/1/2/3 的映射；SC-001「`--json` 载荷与文本输出满足 FR-009 的键与节」因此无法从需求本身推出 `exit_scope` 的取值期望。
- evidence: requirements.md:202「JSON 载荷顶层键为 `workspace_root` / `families` / … / `not_observable` / `exit_scope`」（仅键名，同句无取值）；requirements.md:80「载荷含 `workspace_root` / … / `exit_scope`」；requirements.md:249「JSON 载荷或文本输出 + `exit_scope` + 退出码 0 / 1 / 2 / 3（FR-009）」；全文件 `exit_scope` 仅见于 80 / 202 / 249 三行，无取值定义；checklist:27 CHK008「[Gap, Ambiguity, FR-009, SC-001] JSON 顶层键 `exit_scope` 的取值域及其与进程退出码的映射是否在需求文本中定义（FR-009 只列键名…）？」
- propagation_surface: plan.md → contracts（audit-entry 输出 schema）→ tasks.md / 引擎守卫的 `--json` 断言

### r3-a1-F002 · MEDIUM · underspecification
- id: r3-a1-F002
- severity: MEDIUM
- category: underspecification
- artifact: `.specify/specs/132-pinning-audit/requirements.md:201`、`:179`、`:208`、`:316`、`.specify/specs/132-pinning-audit/checklists/requirements-quality-2026-12-18.md:56`
- statement: FR-008、「预算读数边界」与 SC-004 只给出 `skills`、`instruction` 面与 `shared` 三类的预算读数规则，缺少 FR-012 三族之一 `templates` 族的预算读数：`templates` 族内的 `form: inline` 声明按「仅 `form: inline` 的 pin 声明计入载体预算」仍须产生 `budget` 读数，但其 `over-budget` / `within-budget` / `not-evaluable` 取值不可由需求判定。
- evidence: requirements.md:201 FR-008「仅 `form: inline` 的 pin 声明计入载体预算；`skills` 族载体调用既有 `skills/external/improve-skills/scripts/skill-shape.py`（…）；`instruction` 面取声明行之前最近的 `## ` 节…；`shared` 族载体读数 `not-evaluable`；…」；requirements.md:208 FR-012「`families` 三项（`skills` → source `skills` / runtime `.specify/skills`；`templates` → source `templates` / runtime `.specify/templates`；`shared` → source `shared` / runtime `.specify/shared`）」；requirements.md:179「`skills` 族载体委派既有 `skill-shape.py`…；`instruction` 面…；`shared` 族 → `not-evaluable`。…」；requirements.md:316 SC-004「…`shared` 族 `not-evaluable`；…（判据：三类 budget fixture 与 exception fixture 断言…）」；checklist:56 CHK025「[Gap, Completeness, FR-008, SC-004] …未提 `templates` 族的 inline 载体读数…」
- propagation_surface: plan.md / data-model.md → contracts → tasks.md（budget fixture 矩阵）

### r3-a1-F003 · MEDIUM · underspecification
- id: r3-a1-F003
- severity: MEDIUM
- category: underspecification
- artifact: `.specify/specs/132-pinning-audit/requirements.md:199`、`:202`、`:315`、`:175`、`.specify/specs/132-pinning-audit/checklists/requirements-quality-2026-12-18.md:44`
- statement: `unreadable-carrier` 的报告字段在需求层不闭合：FR-006 与边界情形只说「path 与 reason 可见」、FR-009 的顶层 `unreadable` 项只有 `path`/`reason`，而 SC-003 要求十类 finding（显式含 `unreadable-carrier`）逐类「带 `path` / `line` / `message` / `identity`」；`line`/`identity` 对不可读载体如何取值、不可读目标上的声明是否跳过后续判定、同一不可读路径多处发现时的去重规则均未写明。
- evidence: requirements.md:199 FR-006「载体或目标不可读（OSError / UnicodeDecodeError）→ `unreadable-carrier`（带 path 与 reason）且退出码 3——…」；requirements.md:175「读取失败（OSError / UnicodeDecodeError）→ `unreadable-carrier`（path 与 reason 可见）且退出码 3；…」；requirements.md:202 FR-009「finding 形如 `{label, path, line, message, identity}`…；`unreadable`（`path` / `reason`）…」；requirements.md:315 SC-003「十类 finding（…`unreadable-carrier`）逐类在红 fixture 上触发且带 `path` / `line` / `message` / `identity`…」；checklist:44 CHK019「[Gap, Clarity, FR-006, SC-003] `unreadable-carrier` 的报告字段与后续行为是否在需求层完整…」
- propagation_surface: plan.md / contracts → tasks.md（SC-003 红 fixture 断言）

### r3-a1-F004 · MEDIUM · inconsistency
- id: r3-a1-F004
- severity: MEDIUM
- category: inconsistency
- artifact: `.specify/specs/132-pinning-audit/requirements.md:191`、`:320`、`:163`
- statement: FR-001 的可复算判据把逐字承载写成「引号内文本是简报 §1.1 原文字符串的逐字符子串」，而 SC-008 与 US6 AS1 写成「与…原文逐字符一致 / 完全一致」；子串关系与相等关系在引文为原文真子串时给出相反判定。
- evidence: requirements.md:191 FR-001「**可复算判据**：`**Input**` 引号内文本是简报 §1.1 原文字符串的逐字符子串（SC-008）。」；requirements.md:320 SC-008「`**Input**` 引号内文本与派发简报 §1.1 原文逐字符一致（原语言 / 标点 / 空格不变，无改写、摘要或翻译）；…」；requirements.md:163 US6 AS1「**Then** 引文与原文完全一致（原语言与标点不变），比对记录落 `test-evidence/verbatim-check.txt`」
- propagation_surface: SC-008 判据 → 委派保真比对 / 守卫断言（`verbatim-check` 的判定口径）

### r3-a1-F005 · LOW · ambiguity
- id: r3-a1-F005
- severity: LOW
- category: ambiguity
- artifact: `.specify/specs/132-pinning-audit/requirements.md:82`、`:202`、`:203`、`.specify/specs/132-pinning-audit/checklists/requirements-quality-2026-12-18.md:26`
- statement: 退出 2 的输出义务只出现在 US1 验收场景 3（「退出 2 且不输出读数」），FR-009 / FR-010 未承载该义务；错误消息输出到 stdout 还是 stderr、是否禁止输出部分读数在需求层未写明。
- evidence: requirements.md:82 US1 AS3「**Then** 退出 2 且不输出读数；`-h` / `--help` 零副作用应答…」；requirements.md:202 FR-009「…2 用法或输入错误（未声明选项、缺失 workspace、缺失或不可用的声明事实）…」（无输出义务）；requirements.md:203 FR-010「…未声明选项非零退出（退出 2）…」；checklist:26 CHK007「[Gap, Clarity, FR-009, SC-001] 退出码 2 的输出义务是否在需求层写明…」
- propagation_surface: plan.md / contracts（audit-entry 错误路径）→ tasks.md（退出 2 fixture）

### r3-a1-F006 · LOW · underspecification
- id: r3-a1-F006
- severity: LOW
- category: underspecification
- artifact: `.specify/specs/132-pinning-audit/requirements.md:219`、`:318`、`:287`、`.specify/specs/132-pinning-audit/checklists/requirements-quality-2026-12-18.md:71`
- statement: FR-017 与 SC-006 要求以 fresh `specify init` fixture 验收分发，但未定义该 fixture 的 agent / 平台、脚本壳、受制裁临时根、复制入口与逐字节比较的产物清单；`specify init` 引擎自身零改动消费已由 RS-012 声明（signed-contract，「本仓既有 CLI（只消费，零改动）」）。
- evidence: requirements.md:219 FR-017「…fresh `specify init` 项目 MUST 经既有资产复制收到引擎、四份事实、更新后的 owner 文档与命令副本。**可复算判据**：`--check` 读数、fresh-init fixture 产物清单与 framework-map 路径解析（SC-006）。」；requirements.md:318 SC-006「…fresh `specify init` fixture 收到引擎、四份事实与更新文档 / 模板…」；requirements.md:287 RS-012「…signed-contract | 本仓既有 CLI（只消费，零改动）…」；checklist:71 CHK034「[Gap, Measurability, FR-017, SC-006] fresh `specify init` 分发的验收 fixture 是否定义…」
- propagation_surface: plan.md → tasks.md（fresh-init fixture 任务）

### r3-a1-F007 · LOW · coverage-gap
- id: r3-a1-F007
- severity: LOW
- category: coverage-gap
- artifact: `.specify/specs/132-pinning-audit/requirements.md:321`、`:225`、`.specify/features.md:140`、`.specify/features/132-pinning-audit.md:8`、`.specify/specs/132-pinning-audit/checklists/requirements-quality-2026-12-18.md:81`
- statement: SC-009 的显式允许差异集并集点名了规格子树与 `.specify/features/120-pinning-methodology.md`，但未点名本线自己变动 / 新建的 `.specify/features.md` 与 `.specify/features/132-pinning-audit.md`（FR-020 明确要求改动 `.specify/features.md` 的 132 行与 `Total Features` 并维护详情文件）；两者是否落入 `plan.md` § Expected Artifact Set 属读域外（cross-domain，未裁决）——若不在，则 SC-009 的「允许集之外与基线逐字节一致」与其自身强制变更相矛盾（cross-domain：未裁决）。
- evidence: requirements.md:321 SC-009「允许差异集 = `plan.md` § Expected Artifact Set 的具名成员…∪ 本特性规格子树 `.specify/specs/132-pinning-audit/` 路径前缀下的全部文件…∪ `.specify/features/120-pinning-methodology.md`（clarify 绑定注记）…」；requirements.md:225 FR-020「…`.specify/features.md` 的 132 行与 `Total Features` 同趟编辑…与详情文件 `.specify/features/132-pinning-audit.md`…」；`.specify/features.md:140`（132 数据行在位）；`.specify/features/132-pinning-audit.md:8`（本详情文件在位）；checklist:81 CHK038「[Gap, Completeness, FR-002, SC-009] SC-009 的允许差异集是否覆盖全部本线产物…」
- propagation_surface: SC-009 判据 → 实现侧变更集归类 / 守卫断言

### r3-a1-F008 · LOW · inconsistency
- id: r3-a1-F008
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/132-pinning-audit/requirements.md:208`、`:314`、`:98`、`:247`、`:260`
- statement: FR-012 把 [[STR-004]] 事实的 `exclusions` 基数写作「至少三项」（允许更多），而 SC-002、US2 AS1、Key Entities 与 A-08 均写作「3 条排除」（恰三）；同一事实约束的基数口径不一致。
- evidence: requirements.md:208 FR-012「…`exclusions` 至少三项（扫描源的机器再生成镜像副本、测试载体与夹具、spec 目录下的 dated 记录）；…」；requirements.md:314 SC-002「…（`rule` = [[STR-003]]、3 族、instruction 面、3 条排除、5 条 `non_observable`）…」；requirements.md:98 US2 AS1「…3 条排除、5 条 `non_observable`…」；requirements.md:247「**Scan Surface（扫描面）**：[[STR-004]] 事实的 mapping：规则 [[STR-003]]、3 个族、instruction 面、3 条排除、5 条不可观测面（FR-004、FR-012）。」；requirements.md:260 A-08「…规则 [[STR-003]]、3 条排除与 5 条 `non_observable` 保持 ai-harness 语义…」
- propagation_surface: SC-002 的事实断言 → tasks.md / 事实守卫（`exclusions` 计数断言）

### r3-a1-F009 · LOW · inconsistency
- id: r3-a1-F009
- severity: LOW
- category: inconsistency
- artifact: `.specify/features/132-pinning-audit.md:15`、`:6`、`:99`、`.specify/features.md:140`
- statement: 详情文件 Overview 仍以现在时写「Feature 132 stays a registered spec row (`Draft`)」（该句未标为 clarify 时点记录），与同文件 `**Status**: Planned`、Status Tracking 的 `Draft → Planned` 行及索引行 `Planned` 不一致。
- evidence: `.specify/features/132-pinning-audit.md:15`「…Feature 132 stays a registered spec row (`Draft`) and Feature 120's status is held at `Ready for Review` (no regression).」；`:6`「**Status**: Planned」；`:99`「| 2026-12-18 | plan | Planned | …`Draft → Planned`…」；`.specify/features.md:140` Status 列 = `Planned`
- propagation_surface: none

### r3-a1-F010 · LOW · inconsistency
- id: r3-a1-F010
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/132-pinning-audit/checklists/requirements-quality-2026-12-18.md:98`、`:63`、`.specify/specs/132-pinning-audit/requirements.md:317`
- statement: dated checklist 的 Notes「Open findings posture」仍把 CHK029 描述为「SC-005『既有 pinning 守卫绿』与基线红项冲突」；同一文件 CHK029 已标注 repair-r1「已一致，冲突消除」，且 SC-005 现写作「相对冻结基线零新增失败」。
- evidence: checklist:98「**Open findings posture**: 高影响条目集中在…SC-005「既有 pinning 守卫绿」与基线红项冲突（CHK029）、…」；checklist:63 CHK029「…（repair-r1：已一致，冲突消除） [Conflict, Consistency, FR-019, SC-005, SC-007]」；requirements.md:317 SC-005「…既有 pinning 守卫相对冻结基线零新增失败（失败名 `comm -13` 为空，判据同 SC-007 / FR-019）；…」
- propagation_surface: none

### r3-a1-F011 · LOW · coverage-gap
- id: r3-a1-F011
- severity: LOW
- category: coverage-gap
- artifact: `.specify/specs/132-pinning-audit/requirements.md:197`、`:84`、`:313`、`:314`、`:202`、`:315`
- statement: FR-004 未被任何 SC 的「承载」注记认领（其判据引用 SC-001、SC-002，但两者承载列表均不含 FR-004，仅 US1 AS5 映射之）；FR-009 的判据引用 SC-003，而 SC-003 的承载列表不含 FR-009；FR↔SC 反向追溯不闭合。
- evidence: requirements.md:197 FR-004「**可复算判据**：源 / runtime 两形态目录 fixture 的 roots 与 scanned 读数（SC-001、SC-002）。」；requirements.md:84 US1 AS5「（承载：FR-004、FR-012；SC-001、SC-002）」；requirements.md:313 SC-001「（承载：FR-003、FR-009、FR-010；…）」；requirements.md:314 SC-002「（承载：FR-011、FR-012；…）」；requirements.md:202 FR-009「…（SC-001、SC-003）」；requirements.md:315 SC-003「（承载：FR-005、FR-006、FR-007；…）」
- propagation_surface: none

### r3-a1-F012 · LOW · inconsistency
- id: r3-a1-F012
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/132-pinning-audit/requirements.md:267`、`:51`
- statement: A-15 的「四份事实 14 / 22 / 13 / 34 行」未具名文件，且次序与 § 现状锚点按文件名列出的大小（declaration-kinds 14 / forms 13 / finding-labels 22 / scan-surface 34）不一致（13 与 22 对调）。
- evidence: requirements.md:51「4 份事实：`pinning-declaration-kinds.yaml` 14 行…；`pinning-forms.yaml` 13 行…；`pinning-finding-labels.yaml` 22 行…；`pinning-scan-surface.yaml` 34 行…」；requirements.md:267 A-15「…`pin-audit.py` 812 行、四份事实 14 / 22 / 13 / 34 行、…」
- propagation_surface: none

### r3-a1-F013 · LOW · ambiguity
- id: r3-a1-F013
- severity: LOW
- category: ambiguity
- artifact: `.specify/specs/132-pinning-audit/requirements.md:207`、`:258`、`:44`、`.specify/specs/132-pinning-audit/checklists/requirements-quality-2026-12-18.md:35`
- statement: FR-011 / A-06 只要求「在 `shared/declarations/contract.yaml` 的事实登记块中追加登记 / 各加一行」，§ 现状锚点记录该文件同时存在按事实分块与 `registered_facts` 序列两种既有形态；需求层未给出唯一登记形态判据（flat-key 顶层键或序列条目）。（cross-domain：checklist 注明 plan 侧 Decision Tension T-001 已裁定取 flat-key，该裁决文件在读域外，本包未裁决。）
- evidence: requirements.md:44「…含 append-only 事实登记块（如 093 / 105 / 094 / 110 各块与 `registered_facts` 序列）…」；requirements.md:207 FR-011「…并在 `shared/declarations/contract.yaml` 的事实登记块中追加登记…」；requirements.md:258 A-06「…在 `shared/declarations/contract.yaml` 的 append-only 事实登记块各加一行…」；checklist:35 CHK013「[Ambiguity, Consistency, FR-011, SC-002] …flat-key 顶层键（093 / 105 / 110 先例）与 `registered_facts` 序列行两种读法在需求层并存…」
- propagation_surface: plan.md → contracts / tasks.md（登记断言）

## Checklist Accountability（H pass）

- `.specify/specs/132-pinning-audit/checklists/requirements.md`：19 项全部为 `[x]`，无未勾选项。
- `.specify/specs/132-pinning-audit/checklists/requirements-quality-2026-12-18.md`：40 项未勾选（`- [ ]`）；其中带 `[Gap]` 标签的 6 项全部具有机器可检的处置标记：

| CHK | 处置标记（gate report 可直接采用） | 说明 |
|-----|-----------------------------------|------|
| CHK007 | `CHK007 disposition: raised-as-finding r3-a1-F005` | 退出 2「不输出读数」已在 US1 AS3，错误消息通道 / 部分输出禁令未写明（LOW） |
| CHK008 | `CHK008 disposition: raised-as-finding r3-a1-F001` | `exit_scope` 取值域及与退出码映射缺失（MEDIUM） |
| CHK019 | `CHK019 disposition: raised-as-finding r3-a1-F003` | `unreadable-carrier` 的 `line` / `identity`、后续判定与去重缺失（MEDIUM） |
| CHK025 | `CHK025 disposition: raised-as-finding r3-a1-F002` | `templates` 族预算读数缺失（MEDIUM） |
| CHK034 | `CHK034 disposition: raised-as-finding r3-a1-F006` | fresh-init fixture 参数未定义；零改动消费已由 RS-012 覆盖（LOW） |
| CHK038 | `CHK038 disposition: raised-as-finding r3-a1-F007` | SC-009 未显式点名 features.md / 132 详情（cross-domain 依赖 plan EAS）（LOW） |

- 计数：`unchecked[Gap] = 6`；`raised-as-finding = 6`；`covered-by = 0`；`unraised = 0`；`undispositioned = 0`；残差（既未 raised 也无 disposition 的未勾选 `[Gap]` 项）`= 0` → `unchecked + unraised + undispositioned` 残差 = 0。
- 其余 34 个未勾选条目不带 `[Gap]` 标签（Ambiguity / Clarity / Consistency / Measurability / Edge Cases / Dependencies / Coverage 等维度），按 skill 归 gate report 的 checklist 处置台账，本包未将其重复上抛为 finding。

## Severity Summary

| Severity | Count | IDs |
|----------|-------|-----|
| CRITICAL | 0 | — |
| HIGH | 0 | — |
| MEDIUM | 4 | r3-a1-F001、r3-a1-F002、r3-a1-F003、r3-a1-F004 |
| LOW | 9 | r3-a1-F005、r3-a1-F006、r3-a1-F007、r3-a1-F008、r3-a1-F009、r3-a1-F010、r3-a1-F011、r3-a1-F012、r3-a1-F013 |
| **Total** | **13** | r3-a1-F001 … r3-a1-F013 |

未发现 CRITICAL/HIGH。


