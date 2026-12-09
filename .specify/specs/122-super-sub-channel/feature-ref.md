# Feature Reference — 122-super-sub-channel → Feature 122 Super↔Sub Communication Channel（协议优先 + stdio 回退）

**Branch**: `122-super-sub-channel` | **Date**: 2026-12-09
**Spec**: `.specify/specs/122-super-sub-channel/requirements.md`（31 FR / 13 SC）
**Registry row**: `.specify/features.md` · **Detail**: `.specify/features/122-super-sub-channel.md`（本阶段 `Draft → Planned`）

## Binding

- **Feature ID / name**: 122 / Super↔Sub Communication Channel（协议优先 + stdio 回退）— standalone feature。
- **Binding basis**: clarify 2026-12-09 Mode A 裁定**保留新建 Feature 122**（候选 `095` / `019` / `060` / `061` / `023-agent-framework-redesign` / `104-agents-run` 逐条扫描；无候选以「super↔sub 通信通道」为范围）。本阶段复核维持该裁定，理由与读数见 `requirements.md` § Related Feature。
- **Status ceiling**: 本阶段推进 `Draft → Planned`；`Implemented` 迁移归 `/speckit.implement`。

## 共享交付根路径（跨特性重叠预检消费面）

> **声明精度约定**：本文件的反引号路径**只用于实际交付面**（下表九项）。本特性消费但**不改动**的路径（镜像同步引擎、测试唯一入口、061 的能力矩阵、095 的判定引擎、instructions 模板）在下文一律以**非反引号纯文本**写出，使机器读取的交付声明与实际变更集一致——消费输入 MUST NOT 被读成交付物。

| 共享交付根路径 | 动作 | 归属 |
|----------------|------|------|
| `shared/definitions/superagent-definitions.md` | modify | 通道概念 / 封闭分类 / 选择规则 / 读数与理由域 / 载体形态描述符集的唯一 owner（就地扩展，A-01） |
| `shared/definitions/subagent-definitions.md` | modify | 恰一条指向通道节的指针行 |
| `scripts/python/channel-probe.py` | create | 派发前能力探测的可执行形态（只读；满足脚本接口契约） |
| `skills/internal/run-agent/SKILL.md` | modify | 派发面通道选择与探测调用（按指针，不复制判据） |
| `skills/internal/run-agent/references/dispatch-preflight.md` | modify | 探测的派发前宿主面（附加段；既有五族表零改动） |
| `skills/internal/create-team/scripts/dispatch.sh` | modify | 通道附加字段写入既有 attempt 记录 |
| `skills/external/sdd-loop-driver/scripts/stage-runner.sh` | modify | 通道附加字段写入既有阶段 sidecar / attempt 记录 |
| `skills/external/sdd-loop-driver/references/dispatch-recipes.md` | modify | 探测与通道记录的命令配方（按指针） |
| `docs/reference/agents/design.md` | modify | 通道维度的用户面说明（按指针指向 owner 页） |

**不新建**：上列七个交付根下**不新建任何平行定义页、第二能力面、第二 registry、第二状态面或新运行时目录**。唯一新建文件是上表第三行的探测脚本。

**消费但不改（因此不在交付声明内）**：镜像同步引擎 scripts/python/sync-mirrors.py、测试唯一入口 scripts/bash/run-tests.sh、061 的能力矩阵宿主 scripts/python/execution-config.py、095 的判定引擎 scripts/python/role-edge-check.py 及其契约测试、instructions 模板 templates/instructions-template.md 与运行时 .specify/instructions.md。

**测试面**（非重叠预检消费面，一并声明）：`tests/contract/test_communication_channel.py`、`tests/contract/test_channel_probe.py`、`tests/contract/test_channel_selection.py`、`tests/contract/test_carrier_and_settlement.py`、`tests/contract/test_channel_engineering.py`、`tests/contract/test_research_artifact.py`、`tests/integration/test_channel_fresh_init.py`、`tests/fixtures/channel/`。

## 镜像映射

| 框架源 | 镜像 / 生成副本 | 机制 |
|--------|-----------------|------|
| `shared/definitions/superagent-definitions.md` | .specify/shared/definitions/superagent-definitions.md | scripts/python/sync-mirrors.py（pair shared） |
| `shared/definitions/subagent-definitions.md` | .specify/shared/definitions/subagent-definitions.md | 同上 |
| `scripts/python/channel-probe.py` | .specify/scripts/python/channel-probe.py | 同上（pair scripts，strict） |
| `skills/internal/run-agent/SKILL.md` | .specify/skills/internal/run-agent/SKILL.md | 同上（pair skills/internal） |
| `skills/internal/run-agent/references/dispatch-preflight.md` | .specify/skills/internal/run-agent/references/dispatch-preflight.md | 同上 |
| `skills/internal/create-team/scripts/dispatch.sh` | .specify/skills/internal/create-team/scripts/dispatch.sh | 同上 |
| `skills/external/sdd-loop-driver/scripts/stage-runner.sh` | .specify/skills/sdd-loop-driver/scripts/stage-runner.sh | 同上（pair skills/external） |
| `skills/external/sdd-loop-driver/references/dispatch-recipes.md` | .specify/skills/sdd-loop-driver/references/dispatch-recipes.md | 同上 |
| `docs/reference/agents/design.md` | — | 无镜像（docs/ 不随框架分发） |
| tests/、test-evidence/ | — | 无镜像 / 无分发义务 |

instructions 模板与其运行时副本**不在本变更集内**（不新增 instructions 常驻节；既有指针节零改动）。

## 与既有特性的边界（继承 / 不改 / 不重复拥有）

| 既有 spec | 继承什么 | 不改什么 | 不重复拥有什么 |
|-----------|----------|----------|----------------|
| `023-agent-framework-redesign` | agent 三层分类法与术语 | 其概念模型、命令面与模板布局 | 三层分类法与 agent 定义存储 |
| `060-decompose-subagent-dispatch` | 派发机制、五族前置检查与配方真源 | 派发机制本身、编排本体、既有五族表的行集与判定 | 前置检查表与配方真源 |
| `061-subagent-cli-config` | CLI 能力事实可作**探测输入或候选面** | 其执行配置引擎的字段集、schema、解析规则与量化记录；能力矩阵**零改动** | 第二份 CLI 能力矩阵 |
| `095-superagent-role` | `shared/definitions/superagent-definitions.md` 的角色/边/深度、super↔sub 协议、结算七值、载体证据 C1…C6、§ Zero Second Mechanism；其判定引擎 | § Carrier Evidence 与 § Termination **零改动**；判定引擎与其契约测试**零改动**；§ Zero Second Mechanism **零改动** | 任何协议语义、结算副本或第二份载体表 |
| `104-agents-run` | `/speckit.agents run` 的派发面 | run 语法、呈现、角色自动性与输入输出契约 | 命令面与文档校正 |

## FR → 契约条款

| FR | 条款 |
|----|------|
| FR-001 | C-001, C-002, C-009 |
| FR-002 | C-001, C-018 |
| FR-003 | C-005, C-006, C-009 |
| FR-004 | C-011, C-044, C-049 |
| FR-005 | C-013, C-014, C-045, C-046, C-047, C-050 |
| FR-006 | C-012, C-046, C-050 |
| FR-007 | C-015 |
| FR-008 | C-020, C-021, C-022, C-025, C-077 |
| FR-009 | C-007, C-008, C-009, C-016, C-024, C-026, C-027, C-034 |
| FR-010 | C-007, C-027, C-028 |
| FR-011 | C-010, C-022, C-023, C-025, C-026, C-029, C-030 |
| FR-012 | C-016, C-031, C-032 |
| FR-013 | C-006, C-035, C-038 |
| FR-014 | C-006, C-036, C-037, C-038, C-039, C-044 |
| FR-015 | C-003, C-004, C-039, C-040, C-041, C-064 |
| FR-016 | C-013, C-040, C-041, C-047, C-048, C-049, C-052 |
| FR-017 | C-051, C-052 |
| FR-018 | C-042 |
| FR-019 | C-043 |
| FR-020 | C-013, C-045, C-049 |
| FR-021 | C-015, C-022, C-044, C-055, C-056, C-079 |
| FR-022 | C-057, C-069 |
| FR-023 | C-033, C-056, C-058 |
| FR-024 | C-059 |
| FR-025 | C-017, C-060 |
| FR-026 | C-018, C-019, C-061, C-062, C-063, C-070 |
| FR-027 | C-031, C-053, C-054, C-065, C-068 |
| FR-028 | C-055, C-063, C-064, C-065, C-070 |
| FR-029 | C-067, C-078 |
| FR-030 | C-009, C-071, C-072, C-073, C-074, C-075, C-076, C-077, C-079 |
| FR-031 | C-066 |

## SC → 证据面

| SC | Path | 证据面 |
|----|------|--------|
| SC-001 | final | 通道分类定义性正文全仓计数 = 1，其余为路径引用；`test_communication_channel.py::test_single_defining_body` + 种植逆样本 |
| SC-002 | final | 本特性引入后产生的派发记录的 `channel` / `channel_reason` / `capability_probe_ref` 三字段非空可解析 |
| SC-003 | final | 同一 CLI 连续 ≥3 次探测的输出与退出码逐字节相同 + 探测前后工作树读数为空（真实 CLI 与夹具各一次） |
| SC-004 | final | 六格夹具矩阵逐格通道与理由一致且非空 + 「`stdio` 且理由缺失」记录计数 = 0 |
| SC-005 | final | 同一夹具两条通道各一次结算的读数逐值一致 + 引擎动作集 / 退出码 / 违例种类零新增 |
| SC-006 | final | 哨兵字面量、watcher 判定表与退出码集合、阶段 deadline、卡死处置与确认门的变更前后 diff 为空 |
| SC-007 | final | 变更集结构审计的成员集计数全为 0 + 种植逆样本 |
| SC-008 | supporting | 载体表与结算副本全仓计数 = 0 + 既有引擎契约测试通过 |
| SC-009 | supporting | 既有 runner 完成判定读数一致 + 既有记录与 legacy 记录 diff 为空 |
| SC-010 | supporting | 变更集清单无「只改运行时副本」的改动 + 镜像一致性检查读数（判据为「本次触及的镜像对无新增漂移」） |
| SC-011 | supporting | 逐脚本 `--help` / `--version` / 未声明选项三项读数 |
| SC-012 | supporting | 实现前红读数、实现后绿读数与测试唯一入口的运行命令记录 |
| SC-013 | supporting | 本规格七条调研问题与 `research.md` 的逐条对照 + 事实三元组齐备性检查 |

## 本阶段披露的裁决

1. **协议通道在本特性中没有实现**（T-001）：本机实测显示 `qodercli` 1.1.108 **确实**暴露一个 ACP v1 服务端面（`--acp`，JSON-RPC over stdio），但 ACP v1 规范规定的唯一传输是 stdio，采用它会让子进程标准流被协议独占，从而**替换**完成判定路径（哨兵字面量 + 「最后非空行」判定）；A2A 规范要求 HTTP(S) 与 well-known Agent Card URI，需要端口与端点。两者都不落在可采纳载体形态上，因此通道维度交付的是**分类 + 选择规则 + 探测 + 具名回退**，协议承载留待后续特性并届时履行 FR-005 / FR-007 的 owner 页修订义务。
2. **探测用确定性静态标记扫描**（T-002）：探测对解析到的可执行文件做零进程、零端口、零写入的字节标记扫描。本机实测证明这是必要的——`qodercli` 1.1.108 的 `--acp` **不出现在 `--help` 中**，任何基于声明面读取的探测都会把它误判为「未声明协议面」。
3. **不新增 instructions 常驻节**：通道维度经 owner 页、派发前置检查与派发面可达；既有 instructions 指针节零改动。
4. **不新建 docs 页面**：在既有 agents 设计文档追加按指针的说明段，不新增导航项。
5. **本特性不修改 061 的执行配置引擎**：其能力矩阵保持零改动；载体形态描述符集由通道 owner 节拥有。
