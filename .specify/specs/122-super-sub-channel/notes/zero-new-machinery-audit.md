# 变更集结构审计 — 「零新增机制」逐成员计数与词表对照（T038）

**Date (UTC)**: 2026-12-09
**Task**: T038（US5；FR-021、FR-028；C-055）
**审计对象**: `requirements.md` § Success Criteria 度量口径所定义的变更集（`git diff --name-only BASELINE..HEAD` ∪ `git ls-files --others --exclude-standard`）截至本阶段（pkg1–pkg4 + 本包 T034–T037）的读数
**BASELINE**: `1b1174e5f`（`requirements.md` 首次落盘提交 `d0a5cc745` 的第一父提交，按其度量口径计算）
**机械形态**: `tests/contract/test_channel_engineering.py::_mechanism_counts`（本文件只记录读数，不另立成员集：成员集在运行期从 `requirements.md` FR-021 的 owner 句读回）

## 1. 成员集与逐成员计数（计数单位 = 文件；期望全 0）

成员集（运行期从 FR-021 owner 句读回，本文件不复制其数量声明）：

```
['常驻服务', '守护进程', '调度器', '第二 registry', '第二状态面', '集成队列', '第二 ownership 模型', '第二渲染器']
```

「机制→文件」判定按度量口径的三组结构语义落在 8 个二进制检测器上（长期运行入口/循环调度/进程监督；持久化状态根/状态文件 schema/队列目录；第二份 ownership/渲染定义正文）：

| FR-021 成员 | 引入文件计数（审计范围） | 判定器语义 |
|---|---|---|
| 常驻服务 | **0** | `serve_forever(` / `socketserver` / `http.server` / `HTTPServer(`，或 循环构造 ∧ 监听族（`nc -l` / `socat LISTEN` / `.listen(` / `accept(`） |
| 守护进程 | **0** | `daemonize` / `systemd` / `systemctl` / `launchctl` / `setsid…(nohup\|--fork)` / 行尾 `nohup … &` |
| 调度器 | **0** | `crontab` / `APScheduler` / `schedule.every(` / `sched.scheduler`，或 循环构造 ∧ `sleep N` |
| 第二 registry | **0** | `REGISTRY_(PATH\|DIR\|FILE\|ROOT)=` / registry 持久文件路径 / `mkdir … registry` |
| 第二状态面 | **0** | `STATE_(ROOT\|STORE\|SCHEMA)=` / `schema_version:` 定义行 / `mkdir … state` |
| 集成队列 | **0** | `QUEUE_(DIR\|PATH\|ROOT)=` / `mkdir … queue` / queue 持久文件路径 |
| 第二 ownership 模型 | **0** | 规范语气下的 `ownership model` 定义，或 owner 列且 ≥2 数据行的表 |
| 第二渲染器 | **0** | ≥2 个渲染映射工具名（`digraph`/`mermaid`/`graphviz`/`gantt`/`canvas`/`plantuml`）∧ 规范语气 |

**结论**：8 个成员逐成员引入文件计数均 = **0**（SC-007 判据满足）。

## 2. 审计范围读数

| 量 | 读数 |
|---|---|
| 变更集文件总数 | **156** |
| 非计数类（说明见 §3） | 138（spec 94 / tests 20 / session 12 / feedback 6 / exec-quant 6） |
| 审计范围文件数 | **18** |

审计范围的 18 个文件（框架源 8 + 运行时镜像 8 + 注册表 2）：

```
shared/definitions/superagent-definitions.md
shared/definitions/subagent-definitions.md
skills/internal/run-agent/SKILL.md
skills/internal/run-agent/references/dispatch-preflight.md
skills/internal/create-team/scripts/dispatch.sh
skills/external/sdd-loop-driver/scripts/stage-runner.sh
skills/external/sdd-loop-driver/references/dispatch-recipes.md
scripts/python/channel-probe.py
.specify/shared/definitions/superagent-definitions.md
.specify/shared/definitions/subagent-definitions.md
.specify/skills/internal/run-agent/SKILL.md
.specify/skills/internal/run-agent/references/dispatch-preflight.md
.specify/skills/internal/create-team/scripts/dispatch.sh
.specify/skills/sdd-loop-driver/scripts/stage-runner.sh
.specify/skills/sdd-loop-driver/references/dispatch-recipes.md
.specify/scripts/python/channel-probe.py
.specify/features.md
.specify/features/122-super-sub-channel.md
```

## 3. 非计数类的依据（与规格度量口径的例外集对齐）

结构审计的逐文件判定是**语义判定**——命名或钉住某机制的文件并不「定义或启动」它。因此沿用本规格度量口径对「定义性正文」扫描已声明的三类非计数例外，并附逐类理由：

| 类 | 文件数 | 依据 |
|---|---|---|
| 测试字面量与夹具（`tests/`） | 20 | 例外 (ii)：测试钉值与夹具模型不构成运行时机制；夹具 `channel-fixture-misbehaving` 的 `nc -l` 只是一次性逆样本语句（无循环，不命中「常驻服务」的 循环∧监听 判据） |
| 本特性自身设计制品（`.specify/specs/122-super-sub-channel/`，含 test-evidence） | 94 | 例外 (iv)：requirements / plan / research / contracts / tasks 是需求的来源；FR-021 owner 句本身在 requirements 体内列出被禁成员，若计入则 owner 文档会被误判为「引入」 |
| 带日期的记录（session / feedback / exec-quant） | 24 | 例外 (iii)：运行记录与反馈属历史记录，不是交付面 |

**种植逆样本（真实树演练，非内存构造）**：在审计范围内种植 `shared/definitions/planted-listener-drill.sh`（`while true; do nc -l 127.0.0.1 9887; sleep 1; done`）后复跑同一 `_mechanism_counts`：

```
$ cat > shared/definitions/planted-listener-drill.sh <<'EOF'
#!/usr/bin/env bash
while true; do
  nc -l 127.0.0.1 9887
  sleep 1
done
EOF
PLANTED counts: {'常驻服务': ['shared/definitions/planted-listener-drill.sh'],
                 '调度器': ['shared/definitions/planted-listener-drill.sh']}
AUDIT_RED: True
$ unlink shared/definitions/planted-listener-drill.sh
RESTORED counts: {}
AUDIT_GREEN_AFTER_RESTORE: True
git status --porcelain | grep planted → 无残留
```

## 4. C-055 ③ 逐成员对照表（FR-021 → owner 页 § Zero Second Mechanism 词表）

owner 页该节的词表句（逐字）：`This model adds no persistence root, registry, second renderer, dispatcher, scheduler, queue, transport or notification channel.`

| FR-021 成员 | owner 页 § Zero Second Mechanism 语义最近条目 | 判定 |
|---|---|---|
| 常驻服务 | 无对应（词表无「服务/常驻」项；`dispatcher`/`scheduler` 是不同轴的单件，不作等同） | FR-021 计数审计按成员名执行 |
| 守护进程 | 无对应（词表无 daemon 项） | 同上 |
| 调度器 | `scheduler` | 两词表同判（禁止） |
| 第二 registry | `registry` | 两词表同判（禁止） |
| 第二状态面 | `persistence root` | 两词表同判（禁止） |
| 集成队列 | `queue` | 两词表同判（禁止） |
| 第二 ownership 模型 | 无对应（词表不含 ownership 项） | FR-021 计数审计按成员名执行 |
| 第二渲染器 | `second renderer` | 两词表同判（禁止） |

owner 页有而 FR-021 无的条目（`dispatcher` / `transport` / `notification channel`）只按 C-055 ② 的兼容义务处理，不进入计数审计。

**相反判定核对（analyze `r3-wp03-F004`）**：本变更未被两词表给出相反判定。owner 页通道节的具名差异记录槽在位（逐字）：

> For this change the two vocabularies judge identically — no opposite judgement (one forbidding, one permitting) arises; if a future change did produce one, FR-021 would prevail and the difference MUST be recorded here by name.

**披露**：本节审计覆盖截至本阶段的变更集（pkg1–pkg4 + 本包 T034–T037）；全量变更集落位后的复算归 T057。
