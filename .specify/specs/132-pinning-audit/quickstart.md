# Quickstart — 132-pinning-audit（Pinning Audit / 钉住审计）

**Feature**: `132-pinning-audit` → Feature 132 Pinning Audit（钉住审计）
**Date**: 2026-12-18 · 命令以仓库根（worktree）为相对基准。

五个场景：S-1 作者流声明样例（无命令）；S-2 本阶段已执行的只读基线命令（实测输出）；
S-3 审计入口场景（implement 后可用；逐例声明前提与钉住守卫）；S-4 接线与分发场景（implement 后可用；逐例声明前提与钉住守卫）；
S-5 证据与阶段门复算命令（部分已执行，实测输出）。

## S-1 — 在裁决点放置 pin 声明（作者流，无命令）

1. 在 `shared/definitions/pinning-definitions.md` § Audit Declaration and Semantics 读取声明语法与键约束（owner 页唯一定义点）。
2. 在目标载体上把声明块置于其 `site` 点名标题的**紧邻下方**（只允许空白行或其他注释介于两者之间），随后写声明块：

```markdown
## Hard Constraints

<!-- pin
kind: pin
form: inline
site: skills/external/example-skill/SKILL.md#Hard Constraints
theme: every MUST clause in Hard Constraints is checkable by the shape gate
consumer: improve-skills step-8 gate
reason: feedback entry cites two runs that skipped the rule
review: re-read when the shape gate baseline moves
-->
```

3. 若 `form: pointer`，必须带 `owner: path#Heading`；若同主题出现在两个及以上站点，只在一个主站点加一个 `kind: emphasis` 声明并在其 `sites` 列出全组站点（`|` 分隔，主 `site` 必须在其中）。

前提：上块仅作形态示例，plan 阶段不执行命令；其语法字段与约束由 `contracts/declaration-and-emphasis.contract.md` C-01…C-03 规定，并由 `tests/contract/test_pin_audit_engine.py`（语法红/绿腿）钉住。

## S-2 — 本阶段已执行的只读基线命令（2026-12-18 实测，可复跑）

```bash
python3 scripts/python/sync-mirrors.py --check
```

实测：rc 0；六对镜像 byte-identical（templates 23 / skills/external 540 / skills/internal 163 / agents 20 / scripts 141 / shared 140 files）+ 6 条 projection ok。

```bash
python3 scripts/python/regen-command-copies.py --check
```

实测：rc 0；`OK: all per-tool command copies match the source templates.`

```bash
python3 .specify/scripts/python/validate-requirements.py .specify/specs/132-pinning-audit/requirements.md
```

实测：rc 0；`status: ok`，`scanned: 369 lines, 30 definition rows, 8 shared strings`，`0 error(s), 0 warning(s)`。

```bash
python3 .specify/scripts/python/flow-class-check.py --action lookup --unit-id "spec:132-pinning-audit"
```

实测：rc 0；`flow_class: execution` / `flow_type: -` / `source: declaration`。

**前提**：上述四个命令在 plan 阶段真实运行，用于确认编辑前基线与类别声明；完整读数见 `test-evidence/plan-gates.txt` 与 `test-evidence/plan-measurements.txt`。

## S-3 — 审计入口场景（implement 后可用；逐例声明前提）

**按例声明（逐例）**：下列命令调用的 `scripts/python/pin-audit.py` 是本特性 implement 阶段交付物，plan 阶段尚未落地、不执行本条命令；
每条示例的可执行性前提与钉住契约如下（`/speckit.tasks` 与 `/speckit.implement` 应复测而非继承）：

- 前提 1：引擎按 `contracts/audit-entry.contract.md` C-10…C-20 实现，四份事实按 `contracts/wiring-and-distribution.contract.md` C-27 落位；
- 前提 2：fixture 位于 pytest `tmp_path` 或受制裁临时根之外的测试夹具中，含 `skills/` 或 `.specify/skills/` 等已声明族根；
- 前提 3：钉住守卫：`tests/contract/test_pin_audit_engine.py`（引擎与退出码腿）、`tests/contract/test_pin_audit_declarations.py`（事实失配腿）。

### S-3a — 干净树（合法声明）与缺陷树

```bash
python3 scripts/python/pin-audit.py --workspace-root <fixture> --json
```

预期（implement 后）：合法声明 fixture 退出 0，JSON 顶层键含 `workspace_root` / `families` / `scanned` / `declarations` / `findings` / `budget` / `exceptions` / `unreadable` / `not_observable` / `exit_scope`；缺陷 fixture 退出 1，findings 按 `(path, line, label)` 排序；相同工作树两次运行输出逐字节相同。
（未在 plan 阶段执行——引擎尚未落地；由 `tests/contract/test_pin_audit_engine.py` 的 JSON 键 / 排序 / 双跑腿钉住；前提同上。）

### S-3b — 不可读载体与缺席语义

```bash
python3 scripts/python/pin-audit.py --workspace-root <fixture-with-unreadable-carrier>
```

预期（implement 后）：存在不可读载体时退出 3，findings 仍完整打印，`unreadable-carrier` 与 `unreadable` 清单可见，文本输出含五条 `not observable` 与缺席陈述「声明缺席既非遵从也非缺陷；本审计只观测交付面」；无声明树输出 `declarations: 0` / `findings: 0` 并退出 0。
（未在 plan 阶段执行——引擎尚未落地；由 `tests/contract/test_pin_audit_engine.py` 的退出码与诚实腿钉住；前提同上。）

### S-3c — 事实失配 / 缺失（输入错误）

```bash
python3 scripts/python/pin-audit.py --workspace-root <fixture> --bogus-option
```

预期（implement 后）：未声明选项（含 `--` 之后的未声明 token）在任何读取前退出 2 且不输出读数；事实缺失、损坏、结构不合或与引擎条件表失配同样退出 2。
（未在 plan 阶段执行——引擎尚未落地；由 `tests/contract/test_pin_audit_engine.py` 的 CLI 与事实腿钉住；前提同上。）

## S-4 — 接线与分发场景（implement 后可用；逐例声明前提）

**按例声明（逐例）**：下列校验在 implement 改动落地后才成立；plan 阶段未执行对未落地内容的断言，只执行了其基线形态（S-2）。

- 前提 1：`templates/commands/plan.md` / `implement.md` 按 `contracts/wiring-and-distribution.contract.md` C-28 / C-29 在 `## Skill Delegation` 的 `- **Outputs**:` 之后各加一条 `- **Pinning (author side)**:` / `- **Pinning (consumer side)**:` 指针条目；
- 前提 2：四份事实与 `contract.yaml` 登记按 C-27 落位，owner 页按 `contracts/owner-and-sensors.contract.md` C-21 新增第 12 面；
- 前提 3：钉住守卫：`tests/contract/test_pin_audit_wiring.py`（接线行、副本、framework-map、镜像）、`tests/integration/test_pinning_audit_init.py`（fresh-init 清单）。

```bash
python3 .specify/scripts/python/declaration_reader.py --action get --fact pinning-scan-surface --repo .
```

预期（implement 后）：rc 0，JSON 显示 `statement.rule` 为 `source-shadows-runtime`、3 个族、`instruction_surface` 为 `.specify/instructions.md`、至少 3 条 `exclusions`、5 条 `non_observable`。
（未在 plan 阶段执行——事实尚未落位；由 `tests/contract/test_pin_audit_declarations.py` 钉住；前提同本场景。）

```bash
python3 scripts/python/sync-mirrors.py --check
python3 scripts/python/regen-command-copies.py --check
```

预期（implement 后）：两命令 rc 0；本 spec 触达的镜像对无新增漂移；per-tool 副本（`.claude/commands/`、`.github/prompts/`、`.qoder/commands/`、`.opencode/command/` 的 plan / implement 副本）含新增接线条目。
（未在 plan 阶段执行编辑后形态；plan 阶段测得的编辑前基线见 S-2；由 `tests/contract/test_pin_audit_wiring.py` 与 `tests/integration/test_pinning_audit_init.py` 钉住；前提同本场景。）

## S-5 — 证据与阶段门复算命令（plan 阶段已执行，实测输出）

```bash
python3 .specify/skills/sdd-loop-driver/scripts/pre-analyze-check.py --stage plan --spec-dir .specify/specs/132-pinning-audit --repo .
```

实测：rc 0，`decision=pass`，0 error；advisory 含两类——`missing-path`（本阶段尚未落地的计划路径与退役路径）与 `external-clause`（`AP-01` / `AP-05` 外部条款名告警）；完整计数与逐条读数见 `test-evidence/plan-gates.txt`（以该文件记录的实际读数为准）。

```bash
python3 scripts/python/validate-decision-tensions.py --spec .specify/specs/132-pinning-audit
```

实测：rc 0，`status: ok`，0 error / 0 warning（3 条记录 T-001…T-003）；完整读数见 `test-evidence/plan-gates.txt`。

**前提**：以上两条在 plan 阶段所有设计产物落盘后执行；实际输出记录于 `test-evidence/plan-gates.txt`，本节不预写计数。
