# Research — Commission Fidelity（委托保真）

**Feature**: 123-commission-fidelity → Feature 123 Commission Fidelity（委托保真）
**Stage**: plan (Phase 0) · **Date**: 2026-12-10 · **Baseline**: `8bcc12cef`

本文件回答本阶段必须核实的八个调研问题，并记录全部实测命令与读数。读数写于 2026-12-10；凡标「dated record」的行只作可行性输入，不作运行时保证。所有命令以仓库根为相对基准，可在同一树上复算。

## Q1 — 本仓是否已有同名 owner 文档或同义概念？

**答案（R-01）**：没有。新 owner 文档是新增概念而非既有能力的改写。

- **命令**：`ls shared/definitions/ | grep -i commission`
  **读数**：无输出，grep 退出码 1（零命中）。
- **命令**：`find shared skills templates docs .specify/shared .specify/skills .specify/templates -iname '*commission*'`
  **读数**：仅命中 `skills/external/merge-skills/references/decommission-and-wiring.md` 与其镜像——文件名中的 `commission` 属于 **decommission（退役）**，是 merge-skills 的退役流程词，与 Commission Fidelity 无关（同形不同义，见 § 冲突与消歧 C-D1）。
- **命令**：`grep -rniE 'commission fidelity|委托保真|fidelity ledger|保真台账' shared skills templates docs .specify/shared .specify/skills .specify/templates`
  **读数**：零命中（grep 退出码 1）。
- **命令**：`grep -rniE 'commission fidelity|委托保真|fidelity ledger|保真台账' .specify/specs --include='*.md' -l | grep -v '123-commission-fidelity'`
  **读数**：零命中（grep 退出码 1）。其他特性线不占用该概念。

**结论**：EP-002 成立（verified）；`shared/definitions/commission-fidelity-definitions.md` 为全新文件，不存在第二定义风险。

## Q2 — 同类 definitions 文档的体例与守卫风格是什么？

**答案（R-02）**：本仓 `shared/definitions/*-definitions.md` 的稳定体例是：双语标题 + 开篇 owner 声明（列出该页拥有的全部事实面）+ 各节封闭集表 + 增长规则 + 镜像说明；守卫测试（如 `tests/contract/test_pinning_owner_page.py`）以 `Path.read_text` + 正则表解析 + `tmp_path` 变异腿实现，`pytestmark = pytest.mark.contract`，不引入第三方依赖。

- **读取样本**：`shared/definitions/surface-interface-definitions.md`（§ 1 原则 / § 2 封闭词汇表 / § 3 判定准则 / § 4 范围；开篇以 `**归属 / Owner**` 声明唯一 owner）；`shared/definitions/pinning-definitions.md`（`## Owner Declaration(所有者声明)` 自声明十一个面，各节提供闭集表）；`tests/contract/test_pinning_owner_page.py`（正则解析 + 反向样本，只用标准库与 pytest）。
- **体例要件**：① 第一段声明「本文件是唯一 owner、框架源路径、镜像路径、其余位置 MUST 按路径引用」；② 每节标题即语义定位，标题字面被守卫逐字断言；③ 封闭集以 markdown 表承载，成员以代码跨度出现；④ 增长/删除规则写明「一次 owner 修订 + 同批守卫更新」。

**本特性的落法**：新 owner 文档采用同一体例；五节标题与表头行在 `contracts/principle-and-owner.contract.md` C-05 与 `contracts/ledger-and-classes.contract.md` C-07 逐字固定，守卫按该文法解析（见 Q6）。

## Q3 — 宪法编号现状与模板同步机制是什么？（决定线后交接的期望）

**答案（R-03）**：live 宪法有 24 条原则（最新为 XXIV. Surface Interface Classification，版本 1.21.0）；宪法模板有 23 条（最新为 XXIII）；per-surface 编号差异是本仓常态；落位一个新原则会连锁触发四处同批修改：live 宪法、宪法模板、`manage-constitution` 的 MUST-include 清单、两条守卫测试的计数钉。

- **命令**：`grep -cE '^### (I|II|...|XXIV)\. ' .specify/constitution.md` → **24**；`grep -E '^### ' templates/constitution-template.md` 计数 → **23**（末条 `### XXIII. Surface Interface Classification (表面接口分类)`）。
- **计数钉（2026-12-10 实测）**：`tests/contract/test_constitution_double_landing.py` — `TEMPLATE_COUNT = 23` / `LIVE_COUNT = 24` / `COMMAND_COUNT = 16`；`DOUBLE_LANDING_WATCHLIST` 11 条。`tests/contract/test_fast_fail_discipline.py:1117` 钉 live 版本 `1.21.0`。
- **per-surface 编号**：`contracts/governance-landing.contract.md#C-25` 已声明「live 与 template 代号不同是正常形态」；不会因落位而成为新分歧。
- **同步机制 owner**：`/speckit.constitution`（技能 `skills/internal/manage-constitution/SKILL.md`，MUST-include payload 在技能内、按指针引用各 owner 页）；模板为 `templates/constitution-template.md`；SYNC Impact Report 区块追加在 live 宪法头部——每次落位的惯例是「版本变更 / 新增原则 / 模板更新清单 / Follow-up」四段。
- **版本裁决**：新增原则 = MINOR（宪法 Governance § Amendment Procedure）。具体补丁位（`x.y.z.ddd`）由落位运行裁决（A-08）。

**对本线的含义**：本线 MUST NOT 触碰上述四处；线后落位运行的期望输入 = 草案逐字文本 + owner 文档路径 + 编号/版本裁决权（FR-028）；落位后 owner 文档按名称引用原则、不引用编号，无需回写。

## Q4 — 既有镜像同步机制是否覆盖 `shared/definitions/` 新文件？

**答案（R-04）**：覆盖。`scripts/python/sync-mirrors.py` 的 `MIRROR_PAIRS` 含 `("shared", ".specify/shared", False, set())`——lenient（镜像多余文件只提示不报错）、无路径排除；镜像按目录遍历投影，新文件自动纳入。

- **命令**：`python3 scripts/python/sync-mirrors.py --check --only shared`
  **读数**：`scope --only: shared` / `ok    shared/ == .specify/shared/ (138 files, byte-identical)`，退出码 0。**这是编辑前基线**：`shared/` 对零漂移。
- **写回方式**：实现阶段以 `python3 scripts/python/sync-mirrors.py --write --only shared` 生成镜像副本；判据是「相对该基线无**新增**漂移 + 新对逐字节一致」（FR-027），绝不以裸退出码或「全绿」作判据。
- **命令**：`grep -n requires-python pyproject.toml` → `requires-python = ">=3.8"`。

**结论**：EP-004 成立（verified）。新增 owner 文档经同一机制生成运行时副本，两顶帽子（宪法 XI）成立。

## Q5 — 唯一测试入口能否收集 `tests/contract/` 模块，失败名基线怎么冻结？

**答案（R-05）**：能。`scripts/bash/run-tests.sh` 是唯一入口，参数透传 pytest（路径选择生效），`--names-out <file>` 写出排序去重的失败 nodeid 列表（名称级基线）；全量失败名基线按驱动既有预算时序在 **implement 派发前**冻结为 E2 行，本阶段不跑全量。

- **命令**：`bash scripts/bash/run-tests.sh --help`
  **读数**：`usage: run-tests.sh [--names-out <file>] [--full] [pytest arguments...]`；`--names-out` 触发失败名清单写入；默认快档（excludes slow）。
- **命令**：`SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --collect-only tests/contract/test_anchor_definitions.py`
  **读数**：`5 tests collected in 0.03s`，退出码 0——以既有 contract 模块证明「路径选择 + 收集」经唯一入口生效；新模块 `tests/contract/test_commission_fidelity.py` 落盘后按同一路径收集。
- **基线冻结（义务落点）**：`skills/external/sdd-loop-driver/references/efficiency-model.md` § 2 的两槽位预算要求 implement 前由驱动写 `baseline` E2 行（全量 `--names-out`），implement 内不跑第二次全量；SC-009 的判据即「失败名相对冻结基线零新增」（`comm -13` 名称级比较）。

**结论**：EP-006 成立（verified）——机制能力已实测；名称级基线的实际冻结是 implement 入口的既定动作（PA5），不是 plan 阶段的全量运行。

## Q6 — owner 文档的确定性解析文法是否可行？（EP-005）

**答案（R-06）**：可行。设计并实测了一套只用标准库的解析文法：五节标题逐字固定；台账字段表以表头行 `| 字段 | 语义 | 必填条件 |` 定位、第一列代码跨度取字段名；取值域由 `\`kind\` 取值域（恰三值）：…` 与 `\`disposition\` 取值域（恰三值）：…` 两行解析；要件以 `### 要件 N：<名>` 分节、节内恰一行 `- changes: ` 与一行 `- unchanged: `；回译以 `### 步骤 N：<名>` 分节、节内含 `- 输入：` / `- 输出：` / `- 判定：`；映射表以表头行 `| 接触点 | 路径引用 | 欠/不欠 | 判据 |` 定位。

**原型实测（2026-12-10，内联脚本，不落仓）**：构造符合该文法的 owner 文档样例并运行计划中的解析逻辑，读数：

- 五节标题各命中恰一次；
- 字段表解析结果 = `['source_span','kind','target_span','disposition','reason']`（count 5）；
- `kind` 取值域 = `['carried','renamed','dropped']`；`disposition` 取值域 = `['deferred','excluded-with-reason','asked']`；两条必填条件句在场 = True/True；
- 要件四类：每类 `changes=1`、`unchanged=1`；判别问句在场；`入口 ≠ 范围` / `示例 ≠ 全集` 在场；术语合并禁令在场；
- 回译四步：每步 `输入/输出/判定` 三要素齐备；两类处置与两条禁止在场；原文锚点义务在场；
- 映射表 = 6 行，逐行 `欠台账/不欠` + 非空判据；六个点名接触点全部覆盖；review 行同时点名 `review-feature-quality/SKILL.md` 与 `templates/commands/review.md`；无重复接触点；
- **负例判定**（完整性谓词原型）：缺 `reason` 的 `renamed` → 不完整（False）；对 `carried` 填 `disposition` → 不完整（False）；越域 `kind` → 不完整（False）；正例（`dropped` + `excluded-with-reason` + `reason`）→ 完整（True）。

**结论**：EP-005 成立（verified）。文法由 `contracts/` 的条款固定，测试按文法解析；owner 文档落盘时只需满足该文法，解析不依赖措辞猜测。

## Q7 — 台账落点与既有 session / task brief 载体是什么关系？

**答案（R-07，承接 clarify 裁决）**：台账落在**转述工件自身**（thinking 摘要 / 任务 brief / 派发载荷 / 评审记录中的转述发生处），不新建集中台账存储、索引或第二状态面。既有 session 记忆条目与 task brief 只是**承载位置**：载体为 session 条目时，台账是该条目内容的一部分，保留与回收随载体既有生命周期，不另立保留规则；载体回收不构成「静默丢弃」（该禁止针对转述时的未记录）。载体不是字段语义的 owner——字段语义 owner 仍是 owner 文档 § 台账字段封闭集。条目排序按原文顺序（`source_span` 在原文中的出现序）。本特性变更集无新增存储根。

## Q8 — Inherited Blockers 候选依赖的抽取读数是什么？

**答案（R-08）**：按 `shared/workflow/acceptance-hardening.md` § Inherited Blockers 的声明标记与三源抽取集，用**闭包判定引擎本身**（`scripts/python/closure-acceptance-check.py` 的 `declared_dependency_files()` / `extracted_dependency_rows()`，只读调用）对候选六依赖实测：

- **声明块实测**（内联调用，2026-12-10）：六依赖的详情与 `verification.md` 全部可解析；`005` 无 spec 目录（仅详情文件），故只声明详情。
- **抽取结果（14 行，逐字来自引擎）**：`051:SC-001_status`、`051:SC-002_status`、`051:SC-005_status`、`051:SC-006_status`、`051:SC-007_status`、`051:SC-018_status`、`051:deferred_tasks`（`T034,T060,T061`）、`052:SC-001_status`、`052:SC-007_status`、`052:SC-008_status`、`052:SC-009_status`、`052:SC-015_status`、`052:deferred_tasks`（值为 `(none) —— 2026-09-24 归零…`，非空字面，按引擎语法产出行）、`122:deferred_tasks`（`T051`）。
- **零行来源（读数，非处置）**：`113` / `109` 的 `verification.md` 全部 `SC-*_status=pass` 且 `deferred_tasks=` 为空；`005` 无 spec 目录、详情无 `## Deferred`；六依赖的详情均无 `## Deferred` 一节。
- **处置方向**：14 行全部 `not-applicable`——它们是各依赖自身的验收状态读数（独立评审、无样本、自身链的任务），本特性不消费其中任何测量作为前提；本特性与它们的边界是语义边界（`feature-ref.md` § 跨特性边界），不是继承测量。该表在 `plan.md` § Inherited Blockers 逐行处置。

## 冲突与消歧

- **C-D1 — commission vs decommission**：`merge-skills` 参考文件中的 `decommission` 指技能退役流程，与本特性的 `Commission（委托）` 无同义关系；本线不修改该文件，也不对其做术语归一。
- **C-D2 — 台账 `disposition` vs 验收 `Disposition`**（同形不同义）：本特性台账字段 `disposition` 的值域是 `deferred` / `excluded-with-reason` / `asked`（仅在 `kind = dropped` 时出现）；`shared/workflow/acceptance-hardening.md` § Inherited Blockers 的 `Disposition` 是继承 blocker 的处置，值域 `resolved` / `inherited` / `not-applicable`。两者 artifact 不同、值域不交。`disposition` 作为普通英文词在 `tests/` 中出现 262 处 / 66 个文件（2026-12-10 实测：`grep -rn --include=*.py -w disposition tests/ | wc -l` → 262），全部属于其它概念；本特性的台账字段只在**新** owner 文档与新守卫内出现，不进入任何既有断言。owner 文档 MUST 以「丢弃处置」限定该字段，避免与验收域混读。
- **C-D3 — `**Input**: User description:` 计数漂移**：需求阶段的 dated record 记 100（不含本规格）；当前全仓计数为 **101**（`grep -rl '\*\*Input\*\*: User description:' .specify/specs/*/requirements.md | wc -l`），增量即本规格自身——dated record 不回写，本读数不构成断言。
- **C-D4 — `138` 的命中**：`tests/` 内 `138` 的 2 处命中是任务号 `T138`（`test_validate_tasks_green_semantics.py:1/:20`），不是镜像文件计数；shared 镜像计数（138 → 落盘后 139）没有任何测试钉住数值，镜像判据是逐字节/无新增漂移。

## 本机实测命令清单（可复算）

| 编号 | 命令（repo-root 相对） | 读数 |
|------|------------------------|------|
| M-01 | `ls shared/definitions/ \| grep -i commission` | 零命中（rc 1） |
| M-02 | `grep -rniE 'commission fidelity\|委托保真\|fidelity ledger\|保真台账' shared skills templates docs .specify/shared .specify/skills .specify/templates` | 零命中（rc 1） |
| M-03 | `grep -rl '\*\*Input\*\*: User description:' .specify/specs/*/requirements.md \| wc -l` | 101（含本规格） |
| M-04 | 逐一 `test -f` 七个接触点路径 | 7/7 present |
| M-05 | `python3 scripts/python/sync-mirrors.py --check --only shared` | rc 0；138 文件逐字节一致 |
| M-06 | `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --collect-only tests/contract/test_anchor_definitions.py` | `5 tests collected`，rc 0 |
| M-07 | `grep -cE '^### (I\|…\|XXIV)\. ' .specify/constitution.md`；模板同法 | live 24 / template 23 |
| M-08 | `grep -n 'TEMPLATE_COUNT\|LIVE_COUNT\|COMMAND_COUNT' tests/contract/test_constitution_double_landing.py` | 23 / 24 / 16；watchlist 11 |
| M-09 | 闭包引擎内联调用 `extracted_dependency_rows()`（声明块见 plan） | 14 行（见 Q8） |
| M-10 | 解析器原型内联执行（文法见 Q6） | 全项通过；三负例全 False、正例 True |
| M-11 | `grep -rn --include=*.py -w disposition tests/ \| wc -l` / `grep -rl … \| wc -l` | 262 / 66（全部 coincidental） |
| M-12 | `grep -rn --include=*.py -E '(^\|[^0-9])138([^0-9]\|$)' tests/` | 2 处 `T138`，coincidental |

上述读数同时落盘于 `test-evidence/plan-measurements.txt`，供 review 阶段复核。
