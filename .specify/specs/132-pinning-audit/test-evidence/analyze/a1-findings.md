# analyze-a1 findings — 132-pinning-audit

- **line**: 132-pinning-audit
- **run**: r20261218T024023Z-132a
- **package**: analyze-a1 · **round**: 1 · **executor_id**: 132-pinning-audit-analyze-a1
- **flow_class**: execution
- **read domain** (6 files, 严格限定):
  - `.specify/specs/132-pinning-audit/requirements.md`
  - `.specify/specs/132-pinning-audit/checklists/requirements.md`
  - `.specify/specs/132-pinning-audit/checklists/requirements-quality-2026-12-18.md`
  - `.specify/features.md`
  - `.specify/features/132-pinning-audit.md`
  - `.specify/features/120-pinning-methodology.md`
- **write surface**: `.specify/specs/132-pinning-audit/test-evidence/analyze/a1-findings.md`（唯一写入；未改其他文件、未提交 git）
- **severity counts**: CRITICAL 0 · HIGH 2 · MEDIUM 8 · LOW 1（总 11 条，≤50 预算内）
- **anomaly**: 未发现异常

> 判定依据仅限上述读域文件。读域外内容（`constitution.md`、`plan.md`、`tasks.md`、`contracts/`、`data-model.md`、`research.md` 等）未作判定依据，仅在个别 finding 中以 `cross-domain` 注明未裁决前提。

## Detection Passes Run（只读）

| Pass | 运行结果 |
|------|----------|
| A duplication | 读域内检查：无近重复需求需降级合并；`声明缺席既非遵从也非缺陷` / `非阻断` 的重述属需求可判定输出义务，不构成 finding。 |
| B ambiguity | 读域内检查：无占位符（`TODO`/`TKTK`/`???`/`TBD` 零命中）；发现 2 条（a1-F008、a1-F009）。 |
| C underspecification | 读域内检查：发现 a1-F003…F007、a1-F011。 |
| D constitution alignment | **未评估**：constitution 不在本包读域（cross-domain，未裁决）。 |
| E coverage gaps | 读域内 requirements 自洽映射检查：FR-001…FR-020 均至少被一个 SC / US Acceptance Scenario 承载；SC-001…SC-010 均带判据与证据指针；EP-001…EP-007 / RS-001…RS-012 行数一致。plan/tasks/contracts 级覆盖不在读域（cross-domain）。 |
| F inconsistency | 读域内检查：发现 a1-F001（SC-005 vs SC-007 验收判据冲突）、a1-F002（SC-009 包含性声明允许差异集缺口）。 |
| G feature relevance & linkage | 读域内检查：132 索引行 / 详情 / 绑定关系 / 最新阶段（checklist，2026-12-18）记录齐备；发现 1 条（a1-F010，LOW）。 |
| H checklist pass | 读域含 checklist：`checklists/requirements-quality-2026-12-18.md` 40 条全为未勾选，其中 6 条 `[Gap]` 全部 raised-as-finding（见 `## Checklist Accountability`）；`checklists/requirements.md` 全部 `- [x]`（19 项）。 |
| I decision tension records | **未评估**：判定对象为 `plan.md`，不在本包读域（cross-domain，未裁决）。 |

### Deterministic readings（只读工具）

- `python3 .specify/scripts/python/validate-requirements.py .specify/specs/132-pinning-audit/requirements.md` → `status: ok`，7 项检查（id-contiguous / doc-order / ref-resolvable / marker-count / dup-id / path-marker / assumptions-required）全 pass；`scanned: 369 lines, 30 definition rows, 8 shared strings`；0 error / 0 warning；rc 0。
- `python3 .specify/scripts/python/validate-checklist.py .specify/specs/132-pinning-audit/checklists/requirements-quality-2026-12-18.md --requirements .specify/specs/132-pinning-audit/requirements.md --json` → `status: ok`；`chk-contiguous` / `traceability` / `forbidden-leading` / `file-line` / `soft-cap` 全 pass；`lines: 99, items: 40, traceable: 40, traceability_ratio: 1.0`；0 error / 0 warning；rc 0。
- `python3 .specify/skills/sdd-loop-driver/scripts/pre-analyze-check.py --stage requirements --spec-dir .specify/specs/132-pinning-audit` → `decision=pass`，`errors: 0`，`advisories: 129`；其中读域内一条：`checklists/requirements-quality-2026-12-18.md:17` 的 `missing-path`（`.specify/.tmp/sdd-loop/tmp/132-pinning-audit/brief-requirements.md`），用于 a1-F011。
- 读域计数核对：20 FR / 10 SC / 6 用户故事 / 21 验收场景 / 15 Edge Cases / 16 Assumptions / 12 RS / 7 EP / 10 澄清问答行 / 8 Shared Strings —— 与 `.specify/features/132-pinning-audit.md:8` 及 checklist 头部读数一致。

## Findings

### a1-F001 · HIGH · inconsistency
- id: a1-F001
- severity: HIGH
- category: inconsistency
- artifact: `.specify/specs/132-pinning-audit/requirements.md:317`, `.specify/specs/132-pinning-audit/requirements.md:319`, `.specify/specs/132-pinning-audit/requirements.md:224`, `.specify/specs/132-pinning-audit/checklists/requirements-quality-2026-12-18.md:63`
- statement: SC-005 要求「既有 pinning 守卫绿」（绝对绿），而 SC-007 与 FR-019 把同一批守卫的验收判据定为相对冻结基线的零新增失败（`comm -13` 为空）；同一对象存在两条互不相容的验收判据。
- evidence: `requirements.md:317` SC-005：「既有三张闭集表与计量单位未被重定义、既有 pinning 守卫绿」；`requirements.md:319` SC-007：「失败名相对冻结基线 `comm -13` 为空」；`requirements.md:224` FR-019：「失败名相对冻结基线 `comm -13` 为空（基线在 implement 起点槽位冻结）」；`checklists/requirements-quality-2026-12-18.md:63` CHK029：「SC-005 的「既有 pinning 守卫绿」与 FR-019 / SC-007 的「失败名相对冻结基线 `comm -13` 为空」是否冲突——research 与 plan 记录 `test_pinning_distribution.py` 的两条测试在基线即红；SC-005 应读作「零新增失败」还是要求修复既有红项（后者与 FR-002 不改写 120 规格目录矛盾）？」（research/plan 的基线红项声明为 cross-domain，本包未独立核实）
- propagation_surface: `SC-005 / SC-007 验收判据与既有 pinning 守卫测试（tests/contract/test_pinning_*.py）`

### a1-F002 · HIGH · inconsistency
- id: a1-F002
- severity: HIGH
- category: inconsistency
- artifact: `.specify/specs/132-pinning-audit/requirements.md:321`, `.specify/specs/132-pinning-audit/requirements.md:365`, `.specify/specs/132-pinning-audit/requirements.md:225`, `.specify/specs/132-pinning-audit/checklists/requirements-quality-2026-12-18.md:81`
- statement: SC-009 的包含性声明以「plan.md § Expected Artifact Set 具名成员 ∪ 本特性规格子树证据类」为允许差异集，但未命名/未派生本线 clarifications 与 checklist 阶段强制产出的若干路径（`checklists/requirements-quality-2026-12-18.md`、`checkpoints/`、`journal.md`、`.specify/features/120-pinning-methodology.md`、`.specify/features.md` 120 行），且「本特性规格子树证据类」为未定义聚合词，允许差异集不能从需求文本机械推导。
- evidence: `requirements.md:321` SC-009：「允许差异集 = `plan.md` § Expected Artifact Set 的具名成员（按被编辑源与依赖映射派生或由守卫钉住）∪ 本特性规格子树证据类；允许集之外与基线逐字节一致」；`requirements.md:365` clarify：「同趟更新 `.specify/features.md` 两行（132 行描述与 Last Updated；120 行 Last Updated 跟进注记）、`.specify/features/132-pinning-audit.md` 与 `.specify/features/120-pinning-methodology.md`（Related Specifications 条目 + Latest Review 注记）」；`checklists/requirements-quality-2026-12-18.md:81` CHK038：「`plan.md` 的 Expected Artifact Set 与「本特性规格子树证据类」未明确纳入 `checklists/` 下本阶段新增 dated checklist、`checkpoints/`、`journal.md` 与 `.specify/features/120-pinning-methodology.md` 的绑定注记」；本读域实际存在该 dated checklist（`checklists/requirements-quality-2026-12-18.md`，见 `.specify/features/132-pinning-audit.md:69`）。（`plan.md` § Expected Artifact Set 是否已纳入上述路径为 cross-domain，未裁决）
- propagation_surface: `SC-009 验收判据 / plan.md § Expected Artifact Set / 变更集守卫`

### a1-F003 · MEDIUM · underspecification
- id: a1-F003
- severity: MEDIUM
- category: underspecification
- artifact: `.specify/specs/132-pinning-audit/requirements.md:201`, `.specify/specs/132-pinning-audit/requirements.md:179`, `.specify/specs/132-pinning-audit/requirements.md:316`, `.specify/specs/132-pinning-audit/requirements.md:208`, `.specify/specs/132-pinning-audit/checklists/requirements-quality-2026-12-18.md:56`
- statement: FR-012 声明扫描面包含 `skills` / `templates` / `shared` 三族，但 FR-008、Edge Cases 预算条与 SC-004 只给出 `skills`、`instruction` 面与 `shared` 的预算读数，`templates` 族的 inline 载体预算读数在需求文本中没有规则（读法未封闭）。
- evidence: `requirements.md:208` FR-012：「`families` 三项（`skills` → source `skills` / runtime `.specify/skills`；`templates` → source `templates` / runtime `.specify/templates`；`shared` → source `shared` / runtime `.specify/shared`）」；`requirements.md:201` FR-008：「仅 `form: inline` 的 pin 声明计入载体预算；`skills` 族载体调用既有 ...；`instruction` 面取声明行之前最近的 `## ` 节 ...；`shared` 族载体读数 `not-evaluable`」；`requirements.md:179` Edge：「预算读数边界：`skills` 族载体委派既有 `skill-shape.py` ...；`instruction` 面 ...；`shared` 族 → `not-evaluable`」；`requirements.md:316` SC-004 同样只列 `skills` / `instruction` / `shared`；`checklists/requirements-quality-2026-12-18.md:56` CHK025 指出 data-model 与契约把 `templates` 定为 `not-evaluable`（cross-domain，未核实）。
- propagation_surface: `plan / data-model / contracts / 守卫测试（SC-004）`

### a1-F004 · MEDIUM · underspecification
- id: a1-F004
- severity: MEDIUM
- category: underspecification
- artifact: `.specify/specs/132-pinning-audit/requirements.md:202`, `.specify/specs/132-pinning-audit/requirements.md:249`, `.specify/specs/132-pinning-audit/checklists/requirements-quality-2026-12-18.md:27`
- statement: FR-009 只在 JSON 顶层键清单中列出 `exit_scope` 键名，需求文本未定义其取值域及其与进程退出码 0/1/2/3 的映射，验收判据不能仅凭需求判定该字段取值。
- evidence: `requirements.md:202` FR-009：「JSON 载荷顶层键为 `workspace_root` / `families` / `scanned` / `declarations` ... / `not_observable` / `exit_scope`」；`requirements.md:249` Key Entities：「**Audit Reading（审计读数）**：JSON 载荷或文本输出 + `exit_scope` + 退出码 0 / 1 / 2 / 3（FR-009）。」；`checklists/requirements-quality-2026-12-18.md:27` CHK008：「JSON 顶层键 `exit_scope` 的取值域及其与进程退出码的映射是否在需求文本中定义（FR-009 只列键名，取值 `clean` / `findings` / `unreadable-carrier` 仅见于契约）？」（契约内容为 cross-domain，未核实）
- propagation_surface: `plan / contracts / 守卫测试（SC-001 JSON 输出判据）`

### a1-F005 · MEDIUM · underspecification
- id: a1-F005
- severity: MEDIUM
- category: underspecification
- artifact: `.specify/specs/132-pinning-audit/requirements.md:202`, `.specify/specs/132-pinning-audit/requirements.md:82`, `.specify/specs/132-pinning-audit/requirements.md:313`, `.specify/specs/132-pinning-audit/checklists/requirements-quality-2026-12-18.md:26`
- statement: 退出码 2（用法 / 输入错误）的输出义务在需求层不完整：FR-009 与 SC-001 只规定退出码，未规定错误消息写到 stdout 还是 stderr、是否禁止任何部分/读数输出；「不输出读数」一句只出现在 US1 Acceptance Scenario 3。
- evidence: `requirements.md:202` FR-009：「退出码 0 干净（exceptions 仍可呈现）/ 1 至少一条 finding / 2 用法或输入错误（未声明选项、缺失 workspace、缺失或不可用的声明事实）/ 3 至少一个不可读载体（findings 仍打印并优先于 1）」；`requirements.md:82` US1 AS3：「**Then** 退出 2 且不输出读数；`-h` / `--help` 零副作用应答」；`requirements.md:313` SC-001：「用法 / 输入错误（未声明选项含 `--` 后、缺失 workspace、缺失 / 损坏事实）→ 退出 2」；`checklists/requirements-quality-2026-12-18.md:26` CHK007：「退出码 2 的输出义务是否在需求层写明——「退出 2 不输出读数」只在契约条款成文，错误消息写到 stdout 还是 stderr、是否禁止输出部分读数，需求文本能否独立判定？」
- propagation_surface: `plan / contracts / 守卫测试（SC-001 CLI 探针）`

### a1-F006 · MEDIUM · underspecification
- id: a1-F006
- severity: MEDIUM
- category: underspecification
- artifact: `.specify/specs/132-pinning-audit/requirements.md:199`, `.specify/specs/132-pinning-audit/requirements.md:202`, `.specify/specs/132-pinning-audit/requirements.md:175`, `.specify/specs/132-pinning-audit/checklists/requirements-quality-2026-12-18.md:44`
- statement: `unreadable-carrier` 的报告字段与后续行为在需求层不完整：FR-006 只说「带 path 与 reason」，而 FR-009 的 finding 统一形状含 `line` / `identity`；不可读载体与不可读目标下 `line` / `identity` 取值、指向不可读目标的声明是否跳过后续判定、同一不可读路径在多处被发现时的去重规则均未定义。
- evidence: `requirements.md:199` FR-006：「载体或目标不可读（OSError / UnicodeDecodeError）→ `unreadable-carrier`（带 path 与 reason）且退出码 3——不可读绝不报告为零 finding，findings 仍完整打印，退出 3 优先于退出 1。」；`requirements.md:202` FR-009：「finding 形如 `{label, path, line, message, identity}`」；`requirements.md:175` Edge：「读取失败（OSError / UnicodeDecodeError）→ `unreadable-carrier`（path 与 reason 可见）且退出码 3」；`checklists/requirements-quality-2026-12-18.md:44` CHK019：「`unreadable-carrier` 的报告字段与后续行为是否在需求层完整——`line` / `identity` 的取值（不可读载体与不可读目标是否一致）、不可读目标的声明是否跳过后续判定、同一不可读路径在多处被发现时的去重规则是否定义？」
- propagation_surface: `plan / contracts / 守卫测试（SC-003 finding 字段判据）`

### a1-F007 · MEDIUM · underspecification
- id: a1-F007
- severity: MEDIUM
- category: underspecification
- artifact: `.specify/specs/132-pinning-audit/requirements.md:219`, `.specify/specs/132-pinning-audit/requirements.md:318`, `.specify/specs/132-pinning-audit/requirements.md:287`, `.specify/specs/132-pinning-audit/checklists/requirements-quality-2026-12-18.md:71`
- statement: fresh `specify init` 分发的验收 fixture 在需求层未定义：所选 agent / 平台 / 脚本壳、临时根、复制入口与逐字节比较的产物清单均未写明，「fresh-init fixture 产物清单」作为 SC-006 判据不可从需求独立构造。
- evidence: `requirements.md:219` FR-017：「fresh `specify init` 项目 MUST 经既有资产复制收到引擎、四份事实、更新后的 owner 文档与命令副本。**可复算判据**：`--check` 读数、fresh-init fixture 产物清单与 framework-map 路径解析（SC-006）。」；`requirements.md:318` SC-006：「fresh `specify init` fixture 收到引擎、四份事实与更新文档 / 模板」；`requirements.md:287` RS-012 只声明 `specify init` 为「本仓既有 CLI（只消费，零改动）」；`checklists/requirements-quality-2026-12-18.md:71` CHK034：「fresh `specify init` 分发的验收 fixture 是否定义——所选 agent / 平台 / 脚本壳、临时根、复制入口（`specify_cli` 资产复制）与逐字节比较的产物清单是否写明，`specify init` 引擎自身是否声明为零改动消费？」
- propagation_surface: `plan / 守卫测试（SC-006 fresh-init fixture）`

### a1-F008 · MEDIUM · ambiguity
- id: a1-F008
- severity: MEDIUM
- category: ambiguity
- artifact: `.specify/specs/132-pinning-audit/requirements.md:198`, `.specify/specs/132-pinning-audit/requirements.md:171`, `.specify/specs/132-pinning-audit/requirements.md:173`, `.specify/specs/132-pinning-audit/checklists/requirements-quality-2026-12-18.md:41`
- statement: 同一声明块同时违反块内约束与邻接性规则时，是合并为一条 `invalid-declaration` 还是记两条 finding 不明确；被判 `invalid-declaration` 的声明是否仍参与主题分组 / locator / 预算判定也未写明，存在两种可辩护读法。
- evidence: `requirements.md:198` FR-005：「任何违规（含未闭合块、块内空白行、未知键、重复键、空值、缺必填键）MUST 合并为一条 `invalid-declaration` finding（消息列出全部违规）；声明块紧接着的命名标题（最近的非空非注释行的标题文本）必须等于 `site` 的标题且声明所在载体路径等于 `site` 路径，否则同样记 `invalid-declaration`。」；`requirements.md:171` Edge：「同块合并为一条 finding，消息列出全部违规」；`requirements.md:173` Edge：「不满足 → `invalid-declaration`（不误报为 stale）。」；`checklists/requirements-quality-2026-12-18.md:41` CHK016：「同一声明块同时违反块内约束与邻接性规则时是合为一条 `invalid-declaration` 还是两条；被判 `invalid-declaration` 的声明是否仍参与主题分组 / locator / 预算判定（只报一条还是叠加其他 finding）？」
- propagation_surface: `plan / contracts / 守卫测试（SC-003 语法 fixture 矩阵）`

### a1-F009 · MEDIUM · ambiguity
- id: a1-F009
- severity: MEDIUM
- category: ambiguity
- artifact: `.specify/specs/132-pinning-audit/requirements.md:218`, `.specify/specs/132-pinning-audit/requirements.md:132`, `.specify/specs/132-pinning-audit/checklists/requirements-quality-2026-12-18.md:70`
- statement: 消费侧接线的触发判定「树携带 pin 声明时运行 [[STR-001]] 一次」未定义检测机制与「树」的范围：由谁检测（`grep` 记号还是先运行引擎）、以什么信号判定「携带」、树不含声明时跳过与「运行一次得 0 声明」两种读法不等价。
- evidence: `requirements.md:218` FR-016：「收尾时当树携带 pin 声明，运行 [[STR-001]] 一次（`--workspace-root <repo>` 形态），把 findings 与 exceptions 作为已披露的非阻断事实带入收尾报告」；`requirements.md:132` US4 AS2：「**Then** 收尾步骤在树携带 pin 声明时运行 [[STR-001]] 一次」；`checklists/requirements-quality-2026-12-18.md:70` CHK033：「消费侧「树携带 pin 声明时运行一次」的触发判定是否可判定——由谁检测（`grep` 记号还是先运行引擎）、以什么信号判定「携带」，树不含声明时跳过与「运行一次得 0 声明」两种读法是否等价？」
- propagation_surface: `templates/commands/implement.md 接线与 per-tool 副本 / 守卫测试（SC-006）`

### a1-F010 · LOW · feature-linkage
- id: a1-F010
- severity: LOW
- category: feature-linkage
- artifact: `.specify/features/120-pinning-methodology.md:81`, `.specify/features.md:140`, `.specify/features/132-pinning-audit.md:6`
- statement: 父特性 120 详情文件的 `Related Specifications` 条目仍把 spec 行 132 标注为 `Draft`，而注册表 132 行与 132 详情文件自 plan 阶段起状态为 `Planned`；该处为当前链接元数据（非带日期的阶段记录），未随 plan 阶段状态迁移同步或标明为 clarify 时点快照。
- evidence: `.specify/features/120-pinning-methodology.md:81`：「- `.specify/specs/132-pinning-audit/requirements.md` — 演化规格（spec 行 132，`Draft`；2026-12-18 clarify 绑定）：...」；`.specify/features.md:140` 132 行 Status 列：「Planned」；`.specify/features/132-pinning-audit.md:6`：「**Status**: Planned」
- propagation_surface: none

### a1-F011 · MEDIUM · underspecification
- id: a1-F011
- severity: MEDIUM
- category: underspecification
- artifact: `.specify/specs/132-pinning-audit/requirements.md:191`, `.specify/specs/132-pinning-audit/requirements.md:320`, `.specify/specs/132-pinning-audit/checklists/requirements-quality-2026-12-18.md:17`
- statement: FR-001 / SC-008 的逐字比对 canonical 参照物只写「派发简报 §1.1」，需求未声明持久副本或指纹（哈希 / 字符数摘要）；按 CHK001 该简报位于受制裁临时根（`.specify/.tmp/sdd-loop/tmp/132-pinning-audit/brief-requirements.md`），清理后下游无法复算 SC-008 的逐字符比对。
- evidence: `requirements.md:191` FR-001：「本规格的 `**Input**` 字段 MUST 逐字承载派发简报 §1.1 的委托原文 ... **可复算判据**：`**Input**` 引号内文本是简报 §1.1 原文字符串的逐字符子串（SC-008）。」；`requirements.md:320` SC-008：「`**Input**` 引号内文本与派发简报 §1.1 原文逐字符一致 ...；比对记录落 `test-evidence/verbatim-check.txt`」；`checklists/requirements-quality-2026-12-18.md:17` CHK001：「该简报位于受制裁临时根（`.specify/.tmp/sdd-loop/tmp/132-pinning-audit/brief-requirements.md`），临时载体清理后复核者拿不到参照原文；需求是否声明一个持久副本或指纹（哈希 / 字符数摘要）作为复算锚？」；确定性读数：`pre-analyze-check.py --stage requirements` 对 `checklists/requirements-quality-2026-12-18.md:17` 报 `missing-path`（该 brief 路径当前不存在）。
- propagation_surface: `SC-008 复核证据 / 后续阶段对委托原文的复算`

## Checklist Accountability (H pass)

`checklists/requirements-quality-2026-12-18.md` 共 40 条未勾选，其中 `[Gap]` 条目 6 条，全部 raised-as-finding（机器可检 disposition 标记如下）：

- CHK007 disposition: raised-as-finding a1-F005
- CHK008 disposition: raised-as-finding a1-F004
- CHK019 disposition: raised-as-finding a1-F006
- CHK025 disposition: raised-as-finding a1-F003
- CHK034 disposition: raised-as-finding a1-F007
- CHK038 disposition: raised-as-finding a1-F002

计数：unchecked [Gap] = 6；raised-as-finding = 6；unraised = 0；undispositioned = 0（未闭环计数 `unchecked + unraised + undispositioned` 的残留 = 0）。

非 `[Gap]` 但本包同样立案的未勾选条目：

- CHK001 disposition: raised-as-finding a1-F011
- CHK016 disposition: raised-as-finding a1-F008
- CHK029 disposition: raised-as-finding a1-F001
- CHK033 disposition: raised-as-finding a1-F009

`checklists/requirements.md`（requirements 阶段历史检查表）：19 项全部 `- [x]`，无未勾选 `[Gap]`。其余未勾选非 `[Gap]` 条目不具强制 disposition 义务，本包未逐一立案（advisory，留待复核者 / 后续轮次）。

## Severity Summary

| Severity | Count | Finding IDs |
|----------|-------|-------------|
| CRITICAL | 0 | — |
| HIGH | 2 | a1-F001, a1-F002 |
| MEDIUM | 8 | a1-F003, a1-F004, a1-F005, a1-F006, a1-F007, a1-F008, a1-F009, a1-F011 |
| LOW | 1 | a1-F010 |
| **Total** | **11** | — |

- CRITICAL 0；HIGH 2（a1-F001 验收判据冲突、a1-F002 包含性声明允许差异集缺口）；无 CRITICAL finding。
- 本包只做检测，未做验证波（validation wave 属后续独立派发）。
- 只读声明：除本文件外未修改任何文件、未提交 git、未写状态脊 / feature 注册表 / glossary / journal。

