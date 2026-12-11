# 路由裁定记录：Qoder IDE 指令路径补充（直接修改覆盖）

**日期**: 2026-12-11
**单元**: `/speckit.instructions` 生成链——为 Qoder IDE 补充 `.qoder/rules/instructions.md` 指令路径
**载体说明**: 本记录是本次直接修改的执行证据；路由裁决记录按 `shared/definitions/sdd-routing-definitions.md` § User override 落在 Agent 执行证据里。

## 1. 引擎裁决（覆盖前）

命令（只读）：

```console
$ python3 .specify/scripts/python/sdd-route.py --action route --nature feature \
    --traceability required --blast-radius cross-cutting --reversibility reversible \
    --complexity standard --format text
```

载荷（逐字）：

```text
verdict:            sdd
reason_code:        sdd-capability-or-contract-change
effective_radius:   cross-cutting
triggered:          nature-feature, traceability-required, blast-cross-cutting, reversal-reversible, complexity-low, bounded-correction-recorded
input change_nature: feature
input traceability: required
input blast_radius: cross-cutting
input reversibility: reversible
input complexity: standard
owner document:     /Users/liuqiming.lqm/project/cloud-native-ai/spec-kit/.specify/shared/definitions/sdd-routing-definitions.md
```

## 2. 用户覆盖（逐字）

用户原始请求：

> 针对qoder ide补充一个instrument路径: .qoder/rules/instructions.md

覆盖记录：

| 字段 | 值 |
|---|---|
| 被覆盖的裁决 | `sdd` |
| 理由码 | `sdd-capability-or-contract-change` |
| 覆盖值 | `direct`（用户显式指示直接补充该路径） |
| 覆盖单元 | user: Qiming Liu |
| 记录时间 | 2026-12-11T03:35Z（UTC） |
| 引擎输出保留 | 上方载荷原样保留，未抹除 |

## 3. 本次直接修改的边界

- 不建立 SDD 工件链、不经过驱动阶段与 handoff。
- 仍受全部适用质量门与确认门约束；证据见 §4。
- 仅补充路径，不移除既有 `.qoder/project_rules.md`（Qoder IDE 旧格式）。

## 4. 变更集与验证读数

变更集：

- `scripts/bash/generate-instructions.sh`（+ 投影镜像 `.specify/scripts/bash/generate-instructions.sh`）：生成 `.qoder/rules/instructions.md -> ../../.specify/instructions.md`
- `tests/contract/test_proactive_trigger_section.py`：C-10 枚举 +1，计数 8→9
- `shared/workflow/symlink-model.md`（+ 镜像）：消费者说明补新路径
- `skills/external/sdd-project-setup|sdd-house-keeping/scripts/logical-framework.py`（+ 镜像）：断链检查清单补新路径
- 文档：`docs/reference/cli/qoder-cli.md`、`docs/reference/commands/instructions.md`、`docs/tutorials/quickstart.md`
- 本仓实链：`.qoder/rules/instructions.md -> ../../.specify/instructions.md`

验证读数（2026-12-11）：

- 临时项目实跑 `bash scripts/bash/generate-instructions.sh` → exit 0；`.qoder/rules/instructions.md` 为符号链接且 `readlink` 解析为 `../../.specify/instructions.md`。
- `pytest tests/contract/test_proactive_trigger_section.py` → 22 passed / 1 failed；唯一失败 `test_c11_gate_scan_total_unchanged` 为既有红（冻结值 23，树实测 30），与本次改动无关（变更不新增任何确认门）。
- 三条普通镜像与源文件 `cmp` 字节一致；bash 镜像由 `sync-mirrors.py` 以 projection 重新生成。
- macOS 上 `/usr/bin/log` 遮蔽脚本兜底 `log()` 属既有可移植性缺陷，本次验证以注入同名函数绕过，未在本次范围内修复。
