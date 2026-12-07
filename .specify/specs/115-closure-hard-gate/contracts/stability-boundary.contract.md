# Contract: stability-boundary（稳定边界与扇出守卫）

**Feature**: 115 | **Spec**: `../requirements.md` | **Plan**: `../plan.md`
**性质**: 守卫契约。把「零判定变更、单一定义、声明扇出」变成可机械判定的读数和失败名比较；条款只声明判据形态，阈值与语义归既有 owner。

## 字节不变与判定面冻结（FR-005 / FR-006 / SC-003）

**C-201** 守卫模块 MUST 以 SHA-256 字面量钉住两文件的逐字节不变，任一字节变化即失败：`scripts/python/closure-acceptance-check.py` → `ce28636c96f15eb8ebc3cf27004f4b3d1cb501e7acbe63a3cf43f08a28fe50cc`；`shared/declarations/facts/driver-completion-sentinels.yaml` → `892a232a7c1ec37df504ca2d945496b5dead1a267f635a47dd299646b154f8b7`（基线测量：`../test-evidence/plan-engine-contract.txt` / `research.md` M-15）。 (FR-005, FR-006)

**C-202** 既有判定面测试（`tests/contract/test_closure_acceptance_check.py`、`tests/contract/test_gate_wiring_081.py`、`tests/contract/test_acceptance_review_composition.py` —— 即 Acceptance Reality Check 组合的守卫模块、`tests/contract/test_sealed_status_domain.py`、`tests/contract/test_acceptance_schema_ownership.py` —— 即 owner 页 schema 唯一性守卫、`tests/unit/test_loop_state_engine.py`；六模块集，冻结基线以此集为准）MUST 经 `scripts/bash/run-tests.sh` 运行，并以失败名与 implement 起点冻结的基线文件（`EVIDENCE_DIR/suite-baseline-names.txt`，路径记入 `verification.md`）做名称级比较：失败名零新增。基线中的既有失败名与其成因分类 MUST 在 `verification.md` 具名披露；MUST NOT 以固定失败数替代名称级比较。（EP-007 fallback；基线读数：`../test-evidence/plan-baseline-closure-run.txt`、`plan-baseline-closure-names.txt`） (FR-005, SC-003)

## 单一定义与指针可解析（FR-004 / SC-004）

**C-203** 守卫 MUST 在框架源扫描域（`shared/`、`skills/`、`templates/`）断言：owner 小节标题字面量 `### The record-based hard gate at implement close-out` 以标题行计恰出现一次；固定文件名 `closure-verdict.json` 恰出现于 C-101 与 C-107 两处；两条指针行可解析——其路径存在、其章节锚指向 C-101 的标题；消费面 MUST NOT 携带第二定义段（四条件文本或理由集逐条文本）。扫描 MUST 输出命中路径与计数，MUST NOT 只给布尔值。 (FR-004, SC-004)

## 声明扇出包含性（SC-005）

**C-204** 守卫 MUST 以 `git diff --name-status <base>..<end>` 判定变更集包含于**声明扇出**；`base` 与 `end` 分别从 `verification.md` 的 `HARD_GATE_BASE_SHA=<40-hex>`（本特性 clarify 收尾提交，计划期已测：`6a8757bea6fc619dc914fc9fcb9267b554b23198`）与 `HARD_GATE_END_SHA=<40-hex>` 两行读取；任一行缺失 MUST 响亮失败，MUST NOT 退化为对工作树的 `base..HEAD` 判定（104 先例教训）。**`end` 是什么**：implement 收尾提交——两状态载体由 `Planned` 变为 `Implemented` 的那一次提交，它同时带入载荷、读数身份行与翻转（C-106）。**`end` 行的两段取值**（同一行按次序被写两次，MUST NOT 出现第二个行名）：implement 阶段在最后一次内容提交落账后写入该提交（前哨读数用），驱动 U4 在收尾提交落账后 MUST 把它重写为收尾提交本身（判定读数用，C-107 要素 (6)）。**被判定范围**是 `base..end` 且 `end` 取收尾提交——它因此包含两载体的翻转、载荷、读数身份行与实现阶段的两份守卫转录；前哨读数用同一守卫、同一判据，但 `end` 取收尾前值，只作翻转前自检，不构成 SC-005 的判定依据，其转录 MUST 记录所用 `end` 值。**一次性有界判定（用户裁定 2026-12-07）**：本条款的包含性主张恰以 `base..end` 这一闭区间为全部判定范围——`end` 之后的任何提交（END 重记录提交、U4 读数转录、Wrap-up 记账，以及此后任何特性或仓库变更）MUST NOT 被本守卫判定，本契约对其不作包含性主张，**后续变更不受本门约束**；守卫 MUST NOT 以 `HEAD` 或任何未记录的上界为判定边界（`MUST NOT 退化为 base..HEAD` 对整条主张成立，尾段断言已整体移除）；守卫自身的写入（新增测试模块与其实现期转录）落在 `base..end` 之内，由范围定义包含。SC-005 的「恰为声明扇出」按「集合之外零变更」判定——该 SC 自己的「集合之外……逐字节一致」句给出唯一可判形态；声明类别中无成员的类不构成失败，声明集合之外的任何路径出现即失败。声明扇出按类枚举：

| 类 | 成员 |
|----|------|
| 被编辑源 | `shared/workflow/acceptance-hardening.md`；`skills/external/sdd-loop-driver/references/stage-prompts.md`；`templates/commands/implement.md`；`skills/internal/implement-feature/SKILL.md` |
| 生成副本 | `.specify/shared/workflow/acceptance-hardening.md`；`.specify/skills/sdd-loop-driver/references/stage-prompts.md`；`.specify/skills/internal/implement-feature/SKILL.md`；`.claude/commands/speckit.implement.md`；`.github/prompts/speckit.implement.prompt.md`；`.qoder/commands/speckit.implement.md`；`.opencode/command/speckit.implement.md` |
| 新增测试 | `tests/contract/test_closure_hard_gate.py` |
| 本特性 spec 目录 | `.specify/specs/115-closure-hard-gate/`（含 test-evidence） |
| 状态载体（本门治理的翻转） | `.specify/features.md`；`.specify/features/115-closure-hard-gate.md` |
| 阶段记账（声明驱动：`shared/declarations/facts/runtime-store-layout.yaml` 声明的全部 store 根 + `.specify/state/`） | 成员由声明在守卫运行时机械导出（含 `.specify/exec-quant/records/`）；合同不逐字枚举派生成员 |

集合之外的路径一旦出现在 diff 中即失败——首要是判定引擎脚本、哨兵声明与任何既有测试 / 夹具（含 `tests/fixtures/acceptance-hardening/**`）。 (SC-005)

**`end` 绑定义务（N-02，承 C-204 的条款 authority）**：本条款对 `end` 的定义不止于「收尾提交在场」，而是把 `end` **绑定**到被测量的候选树——守卫 MUST 断言 `verification.md` 记录的 `HARD_GATE_END_SHA` 的第一父提交（`end^`）逐字等于 `EVIDENCE_DIR/stage-evidence-index.md` 记录的 `CLOSURE_READING_COMMIT`，且该 `end` 提交本身 MUST 携带载荷 `closure-verdict.json`、阶段证据索引与两状态载体（C-105 / C-106）；`end^` 与读数身份行不相等、或收尾提交缺上述任一文件，即判失败并点名两值。读数身份行缺席时本合取不适用（前哨读数形态），但一旦身份行在场则 MUST 适用，MUST NOT 因「前哨已绿」而跳过。 (SC-005)

**C-205** 集合之内的结构不变量 MUST 被守卫逐类断言，MUST 全部为程序判定、MUST NOT 由模型判断：
- **生成副本（派生与副本）**：三处 `.specify/` 镜像与各自源逐字节一致（复用 `sync-mirrors.py --check` 或逐对 `sha256`）；四个 per-tool 副本 MUST 与 `regen-command-copies.py` 对 `templates/commands/implement.md` 的当前生成输出逐字节相等（复用 `--check` 或逐对 `cmp`——「生成且在场」不构成内容相等）；owner 小节四条件与四转换的原文本仍在场；消费面新增内容仅为指针行（C-203 覆盖）。
- **被编辑源**：四个成员在 `base..end` 内各自满足其消费面角色的不变量——owner 页 `shared/workflow/acceptance-hardening.md` 的四条件与四转换原文本仍在场；驱动参考 `skills/external/sdd-loop-driver/references/stage-prompts.md` 保留 `四条件同时成立` 字面量、MUST NOT 出现 `三条件同时成立`，且新增内容 MUST 仅为 C-107 声明的 `**阶段增补读数（115）**` 段与指向 C-101 小节的指针行；`templates/commands/implement.md` 与 `skills/internal/implement-feature/SKILL.md` 各新增恰一行指针，MUST NOT 复述条件表、理由集、阈值或退出码取值（C-109 / C-110）。
- **新增测试**：类内 MUST 恰为 `tests/contract/test_closure_hard_gate.py` 一个模块；该模块的测试函数名集合 MUST 逐名等于两份契约「可追溯性」表声明的守卫测试名集合（缺名或多名即失败）；MUST NOT 修改任何既有测试或夹具（C-208）。
- **状态载体**：`.specify/features.md` 的变更只涉及 Feature 115 一行，行内只允许 Status 与 Last Updated 两个单元格变化；`.specify/features/115-closure-hard-gate.md` 的 `**Status**` 取值 MUST 落在 `templates/feature-details-template.md` § Canonical Status State Machine 声明的封闭状态域，其 `### Canonical Status State Machine` 投影块逐字节不变、既有 H2 小节 MUST NOT 被删除；implement 切片内该详情文件的变更只允许 `**Status**`、`**Last Updated**` 行值、`## Latest Review` 的追加与 `## Status Tracking` 记项的更新。
- **本特性 spec 目录**：变更路径 MUST 全部属于本特性声明的制品（`requirements.md`、`plan.md`、`research.md`、`data-model.md`、`quickstart.md`、`feature-ref.md`、`tasks.md`、`verification.md`、`coverage-baseline.txt`，以及 `checklists/`、`contracts/`、`notes/`、`test-evidence/` 四个目录前缀），MUST NOT 出现删除或重命名；implement 切片（`HARD_GATE_IMPLEMENT_ENTRY_SHA`..`HARD_GATE_END_SHA`）内的变更 MUST 仅限 `verification.md`、`coverage-baseline.txt`、`notes/`、`test-evidence/` 与 `tasks.md`——入口 SHA 由 implement 起点的测量行（`git rev-parse HEAD`，记入 `notes/pre-change-measurements.md`）提供，缺失 MUST 响亮失败；切片内 `tasks.md` 的变更 MUST 仅限任务行标记变化（`- [ ]` → `- [X]` / `- [>]` / `- [~]`）与 `[~]` 行尾的 `<!-- deferred: <reason> -->` 注释追加——逐变更行比对：剥离标记与该注释后 MUST 与基线行逐字节相同，MUST NOT 新增或删除任务行，MUST NOT 改写任务描述、条款引用、阶段结构、DoD / Completion Gate 条目或 `## ` 标题。
- **阶段记账**：每条新增记录 MUST 为单条目、非空文件，MUST NOT 命中其 store 在 `runtime-store-layout.yaml` 声明的 `non_content` 名单；JSON 型 store 的记录经 `json.load` 可解析，Markdown/YAML 型 store 的记录以该 store 既有记录同形的首部起文（`---` front-matter 块或 `#` 标题行）；既有记录 MUST NOT 被删除。

声明类别的**派生等式** MUST 同时被断言：生成副本类 MUST 等于映射引擎（`sync-mirrors.py` 的 `MIRROR_PAIRS`、`regen-command-copies.py` 的副本映射）对四个被编辑源推导出的目标集合；阶段记账类 MUST 等于 `runtime-store-layout.yaml` 的 store 根集加 `.specify/state/`；声明集与推导集不相等即判失败（声明漂移）。 (FR-005, FR-006, SC-005)

## 测试先行与执行（FR-005）

**C-206** 守卫模块 MUST 先于实现落盘并先红后绿：红腿在源编辑之前经 `scripts/bash/run-tests.sh` 运行并留存记录（红因 = owner 小节 / 驱动段 / 指针行尚不存在），绿腿在实现收尾复跑；MUST NOT 以跳过、缩选或重试至绿替代。 (FR-005)

**C-207** 本契约的全部判定 MUST 为确定性程序（路径比较、计数、SHA-256、`git diff` 名称列表），MUST NOT 引入模型判断或第二判据。 (FR-005)

**C-208** 守卫 MUST NOT 要求修改任何既有测试或夹具：accept / block / 输入缺陷三类读数复用 `tests/fixtures/acceptance-hardening/{positive,smoke-mutation}` 与一个空的临时 spec 目录（计划期实测：accept 退出 0 / block 退出 1 / 输入缺陷退出 2，见 `../quickstart.md` § S-1…S-3）。 (FR-005, FR-006)

## 可追溯性

| 条款 | FR / SC | 守卫测试（`tests/contract/test_closure_hard_gate.py`，实现期） |
|------|---------|----------------------------------------------------------------|
| C-201 | FR-005, FR-006, SC-003 | `test_engine_and_sentinel_byte_identity` |
| C-202 | FR-005, SC-003 | 实现期读数 + `verification.md`（比较在任务内执行一次，结果入证据；守卫模块断言基线行在场且名称级比较已记录） |
| C-203 | FR-004, SC-004 | `test_single_definition_scan`, `test_pointer_lines_reach_owner_anchor` |
| C-204, C-205 | SC-005 | `test_declared_fanout_containment`, `test_in_set_structural_invariants` |
| C-206 | FR-005 | 红腿记录（`notes/red-first-evidence.md`）+ 绿腿复跑 |
| C-207, C-208 | FR-005, FR-006 | 上述测试共用；无模型判断、无既有夹具修改 |