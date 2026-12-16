# Quickstart: 127-deterministic-checklist-gate

**Feature**: 127-deterministic-checklist-gate → Feature 127 Deterministic Checklist Gate（确定性 checklist 校验门）
**Date**: 2026-12-16 · 命令以仓库根（worktree）为相对基准。

四个场景：S-1 流程推演（无命令）；S-2 新引擎与守卫运行（按例声明前提，implement 后可用，由契约测试钉住）；
S-3 镜像/编译/副本基线核对（本阶段已执行，输出为实测）；S-4 分发面核对（按例声明前提 + 契约测试钉住）。

## S-1 — checklist 校验与溢出声明流程推演（无命令）

对一份新生成的 checklist：

1. **生成**：按 `shared/guidelines/checklist-methodology.md` 与 `templates/checklist-template.md` 生成
   `checklists/<domain>.md`，条目从 `CHK001` 起连续编号，正文为问句式；头部 meta 块保留模板的
   `**Readers**:` / `**Reading scenario**:` 两行。
2. **结构校验**：运行 [[STR-001]]（不带 `--lint`）——默认结构模式五项检查 `chk-contiguous` / `traceability` /
   `forbidden-leading` / `file-line`（解析 `file:line` 引用）/ `soft-cap`（finding label `soft-cap-overflow-undeclared`）
   逐项给出 pass/fail 与计数（`soft-cap` warning-only 仍为 `pass`、`count=1`）；退出码 0 = 无 error、1 = 有 error（先修复再重跑）、
   2 = 输入错误（停下报告）。`--json` 载荷写入 `test-evidence/checklist-validator-<stem>.json`（FR-018）。
3. **规模裁决**：item 数 ≤ `SOFT_CAP_ITEMS` 在 soft-cap 维度直接通过；超过时若覆盖 FR/SC 与交付/任务范围需要，则在头部 meta
   块写一行非空 `**Overflow**:`（[[STR-006]]）声明理由与覆盖映射（soft-cap 维度判过且无 soft-cap finding，不豁免其它检查 error）；
   超限无声明报 `soft-cap-overflow-undeclared` warning（不改变由 error 决定的退出码）（FR-016）；不设第二数字硬顶。
4. **机械 lint**：按需运行 `--lint all`（或单条规则）——`scope-predicate-drift` / `modal-verb-consistency` /
   `credential-channel-cross-reference` 的 finding 以规则名为 label；红 fixture 退出 1、绿 fixture 退出 0。
5. **阶段读数**：checklist 阶段 deterministic 算子边界已裁定为**划界**——`pre-analyze-check.py --stage` 花名册
   保持 requirements/plan/tasks 三值不变；driver checklist U4 复跑同一校验器命令读取 verdict（exit 0 且
   `status=ok`）。

## S-2 — 运行新引擎与守卫（implement 后可用；按例声明前提）

```bash
python3 scripts/python/validate-checklist.py <checklist.md> --requirements <requirements.md> --json
python3 scripts/python/validate-checklist.py <checklist.md> --requirements <requirements.md> --lint all --json
SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_validate_checklist.py tests/contract/test_checklist_validator.py tests/contract/test_checklist_gate.py
```

**按例声明**（逐例）：以上命令指向的 `scripts/python/validate-checklist.py`、`tests/unit/test_validate_checklist.py`、
`tests/contract/test_checklist_validator.py`、`tests/contract/test_checklist_gate.py` 均由 implement 阶段创建
（本阶段不存在），故本阶段不执行；其可执行性与期望结果由以下契约测试钉住（`/speckit.tasks` 与 `/speckit.implement`
应复测而非继承）：

- 前提 1：引擎路径 = `scripts/python/validate-checklist.py`（C-01）；参数集合与 helper 契约 = C-02、C-06、C-07。
- 前提 2：`test_validate_checklist.py` 覆盖四项结构检查、soft-cap 检查与三条 lint 的红/绿 fixture、退出码 0/1/2、help/version/
  未知选项、零写盘（C-37 / C-22）。
- 前提 3：`test_checklist_validator.py` 断言 `--json` 顶层 schema 与 lint 模式同形（C-05、C-23）。
- 前提 4：唯一入口 `scripts/bash/run-tests.sh` 能收集新测试模块（本阶段已实测收集能力与 `--names-out`，见
  `test-evidence/research-measurements-2026-12-16.txt` M-14）；`SPECKIT_PYTHON=/usr/bin/python3` 为环境解释器。
- 前提 5：模板派生最小 checklist 的 reader 面首跑 pass 与删行/清值变异红由 C-25 的守卫断言钉住。

## S-3 — 镜像/编译/副本基线核对（本阶段已执行）

```bash
python3 scripts/python/probe-utils.py --action compile-embeds --check
python3 scripts/python/regen-command-copies.py --check
python3 scripts/python/sync-mirrors.py --check
```

实测输出（2026-12-16，编辑前基线）：

- `compile-embeds --check: 87 units, zero drift`（rc 0）
- `OK: all per-tool command copies match the source templates.`（rc 0）
- `sync-mirrors.py --check`：`templates/` 23 / `skills/external/` 540 / `skills/internal/` 163 / `agents/` 20 /
  `scripts/` 140 / `shared/` 140 全部 byte-identical，六条 projection ok（rc 0）

判定口径（C-32）：编辑发生在框架源后按 `compile-embeds` → `regen-command-copies.py` → `sync-mirrors.py --write`
顺序同步，重跑 `--check` 与上述**编辑前基线**做单向比较（无新增漂移）；不使用「全绿」作绝对判据。

## S-4 — 分发面核对（按例声明前提 + 契约测试钉住）

- **本阶段已执行的只读实测**（`test-evidence/research-measurements-2026-12-16.txt` M-13）：在受制裁临时根调用
  `specify_cli.copy_local_templates(project, "claude", "sh")`（资源根=仓库根）后，fresh 项目存在
  `.specify/templates/checklist-template.md`、`.specify/shared/guidelines/checklist-methodology.md`、
  `.specify/scripts/python/validate-requirements.py`（scripts 树整树复制入口）与
  `.specify/skills/internal/create-checklist/SKILL.md`；操作结束即清理临时目录。
- **按例声明**：implement 后的 fresh init fixture 对**新文件** `validate-checklist.py` 与更新后模板/方法指引的
  逐字节断言由 `tests/contract/test_checklist_gate.py`（C-31）在 implement 阶段执行；本阶段不创建该测试。
- 前提：`src/specify_cli/__init__.py` 的 `copy_tree_with_rewrite` 复制 `scripts/`、`shared/`、`templates/`、`skills/`
  （本阶段实读确认并实测，M-13）；`specify init` 的既有分发语义本线不改。
