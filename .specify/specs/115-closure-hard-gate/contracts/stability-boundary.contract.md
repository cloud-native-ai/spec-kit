# Contract: stability-boundary（稳定边界与扇出守卫）

**Feature**: 115 | **Spec**: `../requirements.md` | **Plan**: `../plan.md`
**性质**: 守卫契约。把「零判定变更、单一定义、声明扇出」变成可机械判定的读数和失败名比较；条款只声明判据形态，阈值与语义归既有 owner。

## 字节不变与判定面冻结（FR-005 / FR-006 / SC-003）

**SB-01** 守卫模块 MUST 以 SHA-256 字面量钉住两文件的逐字节不变，任一字节变化即失败：`scripts/python/closure-acceptance-check.py` → `ce28636c96f15eb8ebc3cf27004f4b3d1cb501e7acbe63a3cf43f08a28fe50cc`；`shared/declarations/facts/driver-completion-sentinels.yaml` → `892a232a7c1ec37df504ca2d945496b5dead1a267f635a47dd299646b154f8b7`（基线测量：`../test-evidence/plan-engine-contract.txt` / `research.md` M-15）。 (FR-005, FR-006)

**SB-02** 既有判定面测试（`tests/contract/test_closure_acceptance_check.py`、`tests/contract/test_gate_wiring_081.py`、`tests/contract/test_acceptance_review_composition.py` —— 即 Acceptance Reality Check 组合的守卫模块、`tests/contract/test_sealed_status_domain.py`、`tests/unit/test_loop_state_engine.py`）MUST 经 `scripts/bash/run-tests.sh` 运行，并以失败名与 implement 起点冻结的基线文件（`EVIDENCE_DIR/suite-baseline-names.txt`，路径记入 `verification.md`）做名称级比较：失败名零新增。基线中的既有失败名与其成因分类 MUST 在 `verification.md` 具名披露；MUST NOT 以固定失败数替代名称级比较。（EP-007 fallback；基线读数：`../test-evidence/plan-baseline-closure-run.txt`、`plan-baseline-closure-names.txt`） (FR-005, SC-003)

## 单一定义与指针可解析（FR-004 / SC-004）

**SB-03** 守卫 MUST 在框架源扫描域（`shared/`、`skills/`、`templates/`）断言：owner 关键子句在 HG-01 小节恰出现一次；固定文件名 `closure-verdict.json` 恰出现于 HG-01 与 HG-07 两处；两条指针行可解析——其路径存在、其章节锚指向 HG-01 的标题；消费面 MUST NOT 携带第二定义段（四条件文本或理由集逐条文本）。扫描 MUST 输出命中路径与计数，MUST NOT 只给布尔值。 (FR-004, SC-004)

## 声明扇出包含性（SC-005）

**SB-04** 守卫 MUST 以 `git diff --name-status <base>..<end>` 判定变更集包含于**声明扇出**；`base` 与 `end` 分别从 `verification.md` 的 `HARD_GATE_BASE_SHA=<40-hex>`（本特性 requirements 收尾提交，计划期已测：`6a8757bea6fc619dc914fc9fcb9267b554b23198`）与 `HARD_GATE_END_SHA=<40-hex>`（implement 收尾提交）两行读取；任一行缺失 MUST 响亮失败，MUST NOT 退化为对工作树的 `base..HEAD` 判定（104 先例教训）。SC-005 的「恰为声明扇出」按「集合之外零变更」判定——该 SC 自己的「集合之外……逐字节一致」句给出唯一可判形态；声明类别中无成员的类不构成失败，声明集合之外的任何路径出现即失败。声明扇出按类枚举：

| 类 | 成员 |
|----|------|
| 被编辑源 | `shared/workflow/acceptance-hardening.md`；`skills/external/sdd-loop-driver/references/stage-prompts.md`；`templates/commands/implement.md`；`skills/internal/implement-feature/SKILL.md` |
| 生成副本 | `.specify/shared/workflow/acceptance-hardening.md`；`.specify/skills/sdd-loop-driver/references/stage-prompts.md`；`.specify/skills/internal/implement-feature/SKILL.md`；`.claude/commands/speckit.implement.md`；`.github/prompts/speckit.implement.prompt.md`；`.qoder/commands/speckit.implement.md`；`.opencode/command/speckit.implement.md` |
| 新增测试 | `tests/contract/test_closure_hard_gate.py` |
| 本特性 spec 目录 | `.specify/specs/115-closure-hard-gate/`（含 test-evidence） |
| 状态载体（本门治理的翻转） | `.specify/features.md`；`.specify/features/115-closure-hard-gate.md` |
| 阶段记账（声明类别，104 先例的 process-evidence 类） | `.specify/session/`、`.specify/feedback/`、`.specify/retention/`、`.specify/state/`、`.specify/knowledge/` |

集合之外的路径一旦出现在 diff 中即失败——首要是判定引擎脚本、哨兵声明与任何既有测试 / 夹具（含 `tests/fixtures/acceptance-hardening/**`）。 (SC-005)

**SB-05** 集合之内的结构不变量 MUST 被守卫断言：三处 `.specify/` 镜像与各自源逐字节一致（由 `sync-mirrors.py` 映射派生，判定复用 `--check` 或逐对 `sha256`）；四个 per-tool 副本由 `regen-command-copies.py` 生成并在场；owner 小节四条件与四转换的原文本仍在场；消费面新增内容仅为指针行（SB-03 覆盖）。结构不变量 MUST NOT 由模型判断，MUST 全部为程序判定。 (FR-005, FR-006, SC-005)

## 测试先行与执行（FR-005）

**SB-06** 守卫模块 MUST 先于实现落盘并先红后绿：红腿在源编辑之前经 `scripts/bash/run-tests.sh` 运行并留存记录（红因 = owner 小节 / 驱动段 / 指针行尚不存在），绿腿在实现收尾复跑；MUST NOT 以跳过、缩选或重试至绿替代。 (FR-005)

**SB-07** 本契约的全部判定 MUST 为确定性程序（路径比较、计数、SHA-256、`git diff` 名称列表），MUST NOT 引入模型判断或第二判据。 (FR-005)

**SB-08** 守卫 MUST NOT 要求修改任何既有测试或夹具：accept / block / 输入缺陷三类读数复用 `tests/fixtures/acceptance-hardening/{positive,smoke-mutation}` 与一个空的临时 spec 目录（计划期实测：accept 退出 0 / block 退出 1 / 输入缺陷退出 2，见 `../quickstart.md` § S-1…S-3）。 (FR-005, FR-006)

## 可追溯性

| 条款 | FR / SC | 守卫测试（`tests/contract/test_closure_hard_gate.py`，实现期） |
|------|---------|----------------------------------------------------------------|
| SB-01 | FR-005, FR-006, SC-003 | `test_engine_and_sentinel_byte_identity` |
| SB-02 | FR-005, SC-003 | 实现期读数 + `verification.md`（比较在任务内执行一次，结果入证据；守卫模块断言基线行在场且名称级比较已记录） |
| SB-03 | FR-004, SC-004 | `test_single_definition_scan`, `test_pointer_lines_reach_owner_anchor` |
| SB-04, SB-05 | SC-005 | `test_declared_fanout_containment`, `test_in_set_structural_invariants` |
| SB-06 | FR-005 | 红腿记录（`test-evidence/hard-gate-red-leg.txt`）+ 绿腿复跑 |
| SB-07, SB-08 | FR-005, FR-006 | 上述测试共用；无模型判断、无既有夹具修改 |