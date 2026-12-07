# Contract: stability-boundary（稳定边界与扇出守卫）

**Feature**: 115 | **Spec**: `../requirements.md` | **Plan**: `../plan.md`
**性质**: 守卫契约。把「零判定变更、单一定义、声明扇出」变成可机械判定的读数和失败名比较；条款只声明判据形态，阈值与语义归既有 owner。

## 字节不变与判定面冻结（FR-005 / FR-006 / SC-003）

**C-201** 守卫模块 MUST 以 SHA-256 字面量钉住两文件的逐字节不变，任一字节变化即失败：`scripts/python/closure-acceptance-check.py` → `ce28636c96f15eb8ebc3cf27004f4b3d1cb501e7acbe63a3cf43f08a28fe50cc`；`shared/declarations/facts/driver-completion-sentinels.yaml` → `892a232a7c1ec37df504ca2d945496b5dead1a267f635a47dd299646b154f8b7`（基线测量：`../test-evidence/plan-engine-contract.txt` / `research.md` M-15）。 (FR-005, FR-006)

**C-202** 既有判定面测试（`tests/contract/test_closure_acceptance_check.py`、`tests/contract/test_gate_wiring_081.py`、`tests/contract/test_acceptance_review_composition.py` —— 即 Acceptance Reality Check 组合的守卫模块、`tests/contract/test_sealed_status_domain.py`、`tests/contract/test_acceptance_schema_ownership.py` —— 即 owner 页 schema 唯一性守卫、`tests/unit/test_loop_state_engine.py`；六模块集，冻结基线以此集为准）MUST 经 `scripts/bash/run-tests.sh` 运行，并以失败名与 implement 起点冻结的基线文件（`EVIDENCE_DIR/suite-baseline-names.txt`，路径记入 `verification.md`）做名称级比较：失败名零新增。基线中的既有失败名与其成因分类 MUST 在 `verification.md` 具名披露；MUST NOT 以固定失败数替代名称级比较。（EP-007 fallback；基线读数：`../test-evidence/plan-baseline-closure-run.txt`、`plan-baseline-closure-names.txt`） (FR-005, SC-003)

## 单一定义与指针可解析（FR-004 / SC-004）

**C-203** 守卫 MUST 在框架源扫描域（`shared/`、`skills/`、`templates/`）断言：owner 小节标题字面量 `### The record-based hard gate at implement close-out` 以标题行计恰出现一次；固定文件名 `closure-verdict.json` 恰出现于 C-101 与 C-107 两处；两条指针行可解析——其路径存在、其章节锚指向 C-101 的标题；消费面 MUST NOT 携带第二定义段（四条件文本或理由集逐条文本）。扫描 MUST 输出命中路径与计数，MUST NOT 只给布尔值。 (FR-004, SC-004)

## 声明扇出包含性（SC-005）

**C-204** 守卫 MUST 以 `git diff --name-status <base>..<end>` 判定变更集包含于**声明扇出**；`base` 与 `end` 分别从 `verification.md` 的 `HARD_GATE_BASE_SHA=<40-hex>`（本特性 clarify 收尾提交，计划期已测：`6a8757bea6fc619dc914fc9fcb9267b554b23198`）与 `HARD_GATE_END_SHA=<40-hex>`（implement 收尾提交）两行读取；任一行缺失 MUST 响亮失败，MUST NOT 退化为对工作树的 `base..HEAD` 判定（104 先例教训）。SC-005 的「恰为声明扇出」按「集合之外零变更」判定——该 SC 自己的「集合之外……逐字节一致」句给出唯一可判形态；声明类别中无成员的类不构成失败，声明集合之外的任何路径出现即失败。声明扇出按类枚举：

| 类 | 成员 |
|----|------|
| 被编辑源 | `shared/workflow/acceptance-hardening.md`；`skills/external/sdd-loop-driver/references/stage-prompts.md`；`templates/commands/implement.md`；`skills/internal/implement-feature/SKILL.md` |
| 生成副本 | `.specify/shared/workflow/acceptance-hardening.md`；`.specify/skills/sdd-loop-driver/references/stage-prompts.md`；`.specify/skills/internal/implement-feature/SKILL.md`；`.claude/commands/speckit.implement.md`；`.github/prompts/speckit.implement.prompt.md`；`.qoder/commands/speckit.implement.md`；`.opencode/command/speckit.implement.md` |
| 新增测试 | `tests/contract/test_closure_hard_gate.py` |
| 本特性 spec 目录 | `.specify/specs/115-closure-hard-gate/`（含 test-evidence） |
| 状态载体（本门治理的翻转） | `.specify/features.md`；`.specify/features/115-closure-hard-gate.md` |
| 阶段记账（声明驱动：`shared/declarations/facts/runtime-store-layout.yaml` 声明的全部 store 根 + `.specify/state/`） | 成员由声明在守卫运行时机械导出（含 `.specify/exec-quant/records/`）；合同不逐字枚举派生成员 |

集合之外的路径一旦出现在 diff 中即失败——首要是判定引擎脚本、哨兵声明与任何既有测试 / 夹具（含 `tests/fixtures/acceptance-hardening/**`）。 (SC-005)

**C-205** 集合之内的结构不变量 MUST 被守卫逐类断言，MUST 全部为程序判定、MUST NOT 由模型判断：
- **派生与副本**：三处 `.specify/` 镜像与各自源逐字节一致（复用 `sync-mirrors.py --check` 或逐对 `sha256`）；四个 per-tool 副本 MUST 与 `regen-command-copies.py` 对 `templates/commands/implement.md` 的当前生成输出逐字节相等（复用 `--check` 或逐对 `cmp`——「生成且在场」不构成内容相等）；owner 小节四条件与四转换的原文本仍在场；消费面新增内容仅为指针行（C-203 覆盖）。
- **状态载体**：`.specify/features.md` 的变更只涉及 Feature 115 一行，行内只允许 Status 与 Last Updated 两个单元格变化；`.specify/features/115-closure-hard-gate.md` 的 `**Status**` 取值 MUST 落在 `templates/feature-details-template.md` § Canonical Status State Machine 声明的封闭状态域，其 `### Canonical Status State Machine` 投影块逐字节不变、既有 H2 小节 MUST NOT 被删除；implement 切片内该详情文件的变更只允许 `**Status**`、`**Last Updated**` 行值、`## Latest Review` 的追加与 `## Status Tracking` 记项的更新。
- **本特性 spec 目录**：变更路径 MUST 全部属于本特性声明的制品（`requirements.md`、`plan.md`、`research.md`、`data-model.md`、`quickstart.md`、`feature-ref.md`、`tasks.md`、`verification.md`、`coverage-baseline.txt`，以及 `checklists/`、`contracts/`、`notes/`、`test-evidence/` 四个目录前缀），MUST NOT 出现删除或重命名；implement 切片（`HARD_GATE_IMPLEMENT_ENTRY_SHA`..`HARD_GATE_END_SHA`）内的变更 MUST 仅限 `verification.md`、`coverage-baseline.txt`、`notes/` 与 `test-evidence/`——入口 SHA 由 implement 起点的测量行（`git rev-parse HEAD`，记入 `notes/pre-change-measurements.md`）提供，缺失 MUST 响亮失败。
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