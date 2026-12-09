# Feature Reference — 122-super-sub-channel → Feature 122 Super↔Sub Communication Channel（协议优先 + stdio 回退）

**Branch**: `122-super-sub-channel` | **Date**: 2026-12-09
**Spec**: `.specify/specs/122-super-sub-channel/requirements.md`（35 FR / 13 SC）
**Registry row**: `.specify/features.md` · **Detail**: `.specify/features/122-super-sub-channel.md`（本阶段 `Draft → Planned`）

## Binding

- **Feature ID / name**: 122 / Super↔Sub Communication Channel（协议优先 + stdio 回退）— standalone feature。
- **Binding basis**: clarify 2026-12-09 Mode A 裁定**保留新建 Feature 122**（候选 `095` / `019` / `060` / `061` / `023-agent-framework-redesign` / `104-agents-run` 逐条扫描；无候选以「super↔sub 通信通道」为范围）。本阶段复核维持该裁定，理由与读数见 `requirements.md` § Related Feature。
- **Status ceiling**: 本阶段推进 `Draft → Planned`；`Implemented` 迁移归 `/speckit.implement`。

## 共享交付根路径（跨特性重叠预检消费面）

> **声明精度约定**：本文件的反引号路径用于**本特性声明要改或要新建的路径**——下表九项交付根，以及下文「测试面」的八条测试路径（两者都是交付声明）。本特性**消费但不改**的路径（镜像同步引擎、测试唯一入口、061 的能力矩阵、095 的判定引擎、instructions 模板）在下文一律以**非反引号纯文本**写出，使机器读取的交付声明与实际变更集一致——消费输入 MUST NOT 被读成交付物。

| 共享交付根路径 | 动作 | 归属 |
|----------------|------|------|
| `shared/definitions/superagent-definitions.md` | modify | 通道概念 / 封闭分类 / 选择规则 / 读数与理由域 / 载体形态描述符集的唯一 owner（就地扩展，A-01） |
| `shared/definitions/subagent-definitions.md` | modify | 恰一条指向通道节的指针行 |
| `scripts/python/channel-probe.py` | create | 派发前能力探测的可执行形态（只读；满足脚本接口契约） |
| `skills/internal/run-agent/SKILL.md` | modify | 派发面通道选择与探测调用（按指针，不复制判据）；**并把该文件 § Role-edge downlink 载荷块中逐字列出的下行角色字段标识符改为按路径引用 owner 页**（analyze `A-11`：该块自述「never copied here」却逐字列出了全集） |
| `skills/internal/run-agent/references/dispatch-preflight.md` | modify | 探测的派发前宿主面（附加段；既有五族表零改动；结论按该文件既有记录面以 ≤3 行摘要写入调用方状态脊 / 派发凭证） |
| `skills/internal/create-team/scripts/dispatch.sh` | modify | 通道附加字段写入既有 attempt 记录；**该文件既有 `carrier` 字面量 `c2-subprocess` 在 owner 页 § Carrier Evidence 无对应声明（analyze `A-12`），本线不改动该字面量，但实现阶段 MUST 在通道节写明 `carrier`（C1–C6 派生词表）与 `carrier_shape`（通道载体形态键集）正交、不互相覆盖** |
| `skills/external/sdd-loop-driver/scripts/stage-runner.sh` | modify | 通道附加字段写入既有阶段 sidecar / attempt 记录 |
| `skills/external/sdd-loop-driver/references/dispatch-recipes.md` | modify | 探测与通道记录的命令配方（按指针） |
| `docs/reference/agents/design.md` | modify | 通道维度的用户面说明（按指针指向 owner 页） |

**不新建**：上列**九个**交付根下**不新建任何平行定义页、第二能力面、第二 registry、第二状态面或新运行时目录**。唯一新建文件是上表第三行的探测脚本。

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
| tests/、.specify/specs/122-super-sub-channel/test-evidence/ | — | 无镜像 / 无分发义务 |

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

本表由六份契约的条款体逐条生成（每条条款末尾的 FR 引用），条款所属契约文件一并给出，定位无需另查区间声明。

| FR | 条款（所属契约文件） |
|----|----------------------|
| FR-001 | `C-001`（channel-owner）, `C-002`（channel-owner）, `C-009`（channel-owner） |
| FR-002 | `C-001`（channel-owner）, `C-018`（channel-owner） |
| FR-003 | `C-005`（channel-owner）, `C-006`（channel-owner）, `C-009`（channel-owner） |
| FR-004 | `C-011`（channel-owner）, `C-044`（channel-selection）, `C-049`（carrier-and-settlement） |
| FR-005 | `C-013`（channel-owner）, `C-014`（channel-owner）, `C-045`（carrier-and-settlement）, `C-046`（carrier-and-settlement）, `C-047`（carrier-and-settlement）, `C-050`（carrier-and-settlement） |
| FR-006 | `C-012`（channel-owner）, `C-046`（carrier-and-settlement）, `C-050`（carrier-and-settlement） |
| FR-007 | `C-015`（channel-owner） |
| FR-008 | `C-020`（capability-probe）, `C-021`（capability-probe）, `C-022`（capability-probe）, `C-025`（capability-probe）, `C-077`（research） |
| FR-009 | `C-007`（channel-owner）, `C-008`（channel-owner）, `C-009`（channel-owner）, `C-016`（channel-owner）, `C-024`（capability-probe）, `C-026`（capability-probe）, `C-027`（capability-probe）, `C-034`（capability-probe） |
| FR-010 | `C-007`（channel-owner）, `C-027`（capability-probe）, `C-028`（capability-probe） |
| FR-011 | `C-010`（channel-owner）, `C-022`（capability-probe）, `C-023`（capability-probe）, `C-025`（capability-probe）, `C-026`（capability-probe）, `C-029`（capability-probe）, `C-030`（capability-probe） |
| FR-012 | `C-016`（channel-owner）, `C-031`（capability-probe）, `C-032`（capability-probe） |
| FR-013 | `C-006`（channel-owner）, `C-035`（channel-selection）, `C-038`（channel-selection） |
| FR-014 | `C-006`（channel-owner）, `C-036`（channel-selection）, `C-037`（channel-selection）, `C-038`（channel-selection）, `C-039`（channel-selection）, `C-044`（channel-selection） |
| FR-015 | `C-003`（channel-owner）, `C-004`（channel-owner）, `C-039`（channel-selection）, `C-040`（channel-selection）, `C-041`（channel-selection）, `C-064`（engineering-discipline） |
| FR-016 | `C-013`（channel-owner）, `C-040`（channel-selection）, `C-041`（channel-selection）, `C-047`（carrier-and-settlement）, `C-048`（carrier-and-settlement）, `C-049`（carrier-and-settlement）, `C-052`（carrier-and-settlement） |
| FR-017 | `C-051`（carrier-and-settlement）, `C-052`（carrier-and-settlement） |
| FR-018 | `C-042`（channel-selection） |
| FR-019 | `C-043`（channel-selection） |
| FR-020 | `C-013`（channel-owner）, `C-045`（carrier-and-settlement）, `C-049`（carrier-and-settlement） |
| FR-021 | `C-015`（channel-owner）, `C-022`（capability-probe）, `C-044`（channel-selection）, `C-055`（engineering-discipline）, `C-056`（engineering-discipline）, `C-079`（research） |
| FR-022 | `C-057`（engineering-discipline）, `C-069`（engineering-discipline） |
| FR-023 | `C-033`（capability-probe）, `C-034`（capability-probe）, `C-056`（engineering-discipline）, `C-058`（engineering-discipline） |
| FR-024 | `C-059`（engineering-discipline） |
| FR-025 | `C-017`（channel-owner）, `C-060`（engineering-discipline） |
| FR-026 | `C-018`（channel-owner）, `C-019`（channel-owner）, `C-061`（engineering-discipline）, `C-062`（engineering-discipline）, `C-063`（engineering-discipline）, `C-070`（engineering-discipline） |
| FR-027 | `C-032`（capability-probe）, `C-053`（carrier-and-settlement）, `C-054`（carrier-and-settlement）, `C-065`（engineering-discipline）, `C-068`（engineering-discipline） |
| FR-028 | `C-055`（engineering-discipline）, `C-063`（engineering-discipline）, `C-064`（engineering-discipline）, `C-065`（engineering-discipline）, `C-070`（engineering-discipline） |
| FR-029 | `C-067`（engineering-discipline）, `C-078`（research） |
| FR-030 | `C-009`（channel-owner）, `C-071`（research）, `C-072`（research）, `C-073`（research）, `C-074`（research）, `C-075`（research）, `C-076`（research）, `C-077`（research）, `C-079`（research） |
| FR-031 | `C-066`（engineering-discipline） |
| FR-032 | `C-006`（channel-owner）, `C-009`（channel-owner）, `C-035`（channel-selection）, `C-038`（channel-selection）, `C-080`（channel-owner） |
| FR-033 | `C-040`（channel-selection） |
| FR-034 | `C-081`（channel-selection） |
| FR-035 | `C-082`（channel-selection） |

## SC → 证据面

| SC | Path | 证据面 |
|----|------|--------|
| SC-001 | final | 通道分类定义性正文计数 = 1（「规范性定义正文」的判别规则与允许例外集按 `requirements.md` § Success Criteria 度量口径，本表不复述；扫描范围按 C-001 声明的框架源树与镜像子树，`.specify/specs/**` 显式排除），其余为路径引用或例外集成员；`test_communication_channel.py::test_single_defining_body` + 种植逆样本 |
| SC-002 | final | 本特性引入后产生的派发记录的 `channel` / `channel_reason` / `capability_probe_ref` 三字段非空可解析 + 父方与子方通道身份不一致时的具名冲突行读数（FR-034）+ 重试以新 label 为新尝试且旧尝试读数不被当作当前结果的读数（FR-035） |
| SC-003 | final | 同一 CLI 连续 ≥3 次探测的**探测脚本 stdout 输出与退出码**逐字节相同 + 按 `requirements.md` FR-008 的「探测零副作用」封闭成员集（5 项）逐成员读数成立（成员 ①–⑤ 的逐成员判据归 `requirements.md` SC-003，本表不复述）+ 探测前后两次 `git status --porcelain` 读数逐行相同（delta 为空；MUST NOT 要求读数本身为空）+ 三次运行均未触发 `surface-timeout` 分支（触发时具名上报为环境异常，MUST NOT 重跑至绿）；真实 CLI 与夹具各一次 |
| SC-004 | final | **八格**夹具矩阵（四个读数格「支持且载体形态可采纳 / 支持但载体形态不可采纳 / 不支持 / 无法判定」× `auto` / `stdio-only`）逐格通道与 `channel_reason` 一致且非空 + 「`stdio` 且理由缺失」记录计数 = 0 + 「支持但载体形态不可采纳」格落 `stdio` 且 `capability_reason` 点名载体形态理由（FR-032 / C-080） |
| SC-005 | final | 同一夹具在 **stdio 通道**执行一次结算的读数与变更前逐值一致 + 引擎动作集 / 退出码 / 违例种类零新增（`role-edge-check.py --help` 读数）+ 中途失效不被推断为取消的读数（FR-033）+ 上行五要素与四类消息的**定义源唯一性**：变更集内第二份定义性正文文件计数 = 0（两通道语义同一在本线以此承载；协议侧行为性判据属后续特性的条件义务，MUST NOT 以夹具替身冒充） |
| SC-006 | final | FR-015 封闭成员集（7 项）逐成员在 `BASELINE` 与 `HEAD` 之间的规范化正文 diff 为空——比较对象按 `requirements.md` 度量口径的「FR-015 成员 → owner 文件映射」所载具名 owner 文件（本表不复述映射条目），成员级比较，MUST NOT 以整文件 diff 代替 |
| SC-007 | final | 变更集结构审计中 FR-021 封闭成员集（8 项）逐成员文件计数全为 0 + 种植逆样本；「机制→文件」的二值判定方法按 `requirements.md` § Success Criteria 度量口径（本表不复述） |
| SC-008 | supporting | 载体表与结算副本按 repo scan 计数 = 0 + 既有引擎契约测试通过；本线不引入新回传载体，前件不成立时按 `not-applicable` 记录并给出该读数 |
| SC-009 | supporting | 既有 runner 完成判定读数一致 + 既有记录与 legacy 记录在 `BASELINE..HEAD` 区间的 `git diff` 为空 + 「标记为 modify 的既有记录文件」按 `plan.md` § Expected Artifact Set 的 `Action` 列认定且其计数 = 0（该交集 MUST 为空） |
| SC-010 | supporting | 变更集中每个 `.specify/` 运行时副本文件的改动逐个归入 ①（有对应框架源改动）或 ②（与框架源逐字节一致），无第三类 + `python3 scripts/python/sync-mirrors.py --check` 判「无新增漂移」（`HEAD` 失败对集合与编辑前 `BASELINE` 实测失败对集合逐对相同；为空时退出码 0）；对应关系按 `plan.md` § Mirror Obligations / 本文件 § 镜像映射认定 |
| SC-011 | supporting | 逐脚本 `--help` / `--version` / 未声明选项三项读数 |
| SC-012 | supporting | 实现前红读数、实现后绿读数与测试唯一入口的运行命令记录 |
| SC-013 | supporting | 本规格七条调研问题与 `research.md` 的逐条对照 + 事实三元组齐备性检查 |

## 本阶段披露的裁决

1. **协议通道在本特性中没有实现**（T-001）：本机实测显示 `qodercli` 1.1.108 **确实**暴露一个 ACP v1 服务端面（`--acp`，JSON-RPC over stdio），但 ACP v1 规范规定的唯一传输是 stdio，采用它会让子进程标准流被协议独占，从而**替换**完成判定路径（哨兵字面量 + 「最后非空行」判定）；A2A 规范要求 HTTP(S) 与 well-known Agent Card URI，需要端口与端点。两者都不落在可采纳载体形态上，因此通道维度交付的是**分类 + 选择规则 + 探测 + 具名回退**，协议承载留待后续特性并届时履行 FR-005 / FR-007 的 owner 页修订义务。
2. **探测用确定性静态标记扫描**（T-002）：探测对解析到的可执行文件做零进程、零端口、零写入的字节标记扫描。本机实测证明这是必要的——`qodercli` 1.1.108 的 `--acp` **不出现在 `--help` 中**，任何基于声明面读取的探测都会把它误判为「未声明协议面」。
3. **不新增 instructions 常驻节**：通道维度经 owner 页、派发前置检查与派发面可达；既有 instructions 指针节零改动。
4. **不新建 docs 页面**：在既有 agents 设计文档追加按指针的说明段，不新增导航项。
5. **本特性不修改 061 的执行配置引擎**：其能力矩阵保持零改动；载体形态描述符集由通道 owner 节拥有。
