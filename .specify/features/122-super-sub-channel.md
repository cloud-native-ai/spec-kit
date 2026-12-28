# Feature Detail: Super↔Sub Communication Channel（协议优先 + stdio 回退）

**Feature ID**: 122
**Name**: Super↔Sub Communication Channel（协议优先 + stdio 回退）
**Description**: 在 023 / 060 / 061 / 095 / 104 之上强化 super agent ↔ subagent 的通信通道：定义通道概念与封闭分类（成员集与语义的唯一 owner 为 `shared/definitions/superagent-definitions.md`），规定派发前的确定性零副作用能力探测，落实「支持协议则优先协议、不支持则回退 stdout/stderr」的判定链与具名回退记录，并要求两条通道下完成判定、结算语义、载体证据、上行五要素与四类消息保持同一语义；零新增机制（封闭成员集按 requirements FR-021 指针引用，不在此另立），新载体只以修订 `shared/definitions/superagent-definitions.md` 的方式落地。
**Status**: Ready for Review
**Created**: 2026-12-09
**Last Updated**: 2026-12-09（implement 完成：`closure-acceptance-check` accept，`Planned → Implemented`）；2026-12-28（remediation: review PASS，T051 closure 收口，状态 `Implemented → Ready for Review`）

**Readers**: spec-kit 维护者、代理与贡献者——需要核对 Feature 122（Super↔Sub Communication Channel（协议优先 + stdio 回退））的功能范围、当前状态、交付面与 dated history 的读者；读者判定沿用 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者。  
**Reading scenario**: 当需要核对 Feature 122（Super↔Sub Communication Channel（协议优先 + stdio 回退））的当前状态与状态迁移依据、关键变更、实现注记、相关规格/文件路径，或追溯其历史记录与残余事项时打开本文档。

## Overview

Standalone Feature registered at the requirements stage of line `122-super-sub-channel` (2026-12-09, per the dispatch brief's fixed identity: spec directory, branch and registry row all named `122-super-sub-channel`). Motivation: the framework's super↔sub communication today has exactly one shape — the parent hands a prompt through stdin to an independent child process (`qodercli` fork carrier or a heterogeneous agent's own CLI subprocess), the child's stdout/stderr land as logs, completion is judged by "the last non-empty log line equals the stage sentinel" plus the exit record, and the structured return fields are held in place by prompt discipline rather than by any channel-level contract. That channel is simple and efficient, but its limits are measured: the sentinel is a last-line literal comparison; the parse surface for structured fields is free text, so missing, wrong or truncated fields are invisible at the channel layer; the parent cannot know before dispatch whether the child supports any structured channel and can only fall back after a failure; anomaly lines, progress and results share one byte stream with no channel-level message-class guarantee.

This feature adds a **channel dimension** on top of that existing channel: the channel concept and its closed classification, a deterministic pre-dispatch capability probe, the "protocol first, stdio fallback" decision chain with a named fallback record, and the requirement that completion judgement, settlement semantics, carrier evidence, the five-element uplink and the four message classes mean the same thing on both channels. Protocol selection itself and all protocol facts stay out of this stage and land in the plan stage's `research.md`.

## Latest Review

Review（2026-12-10）四段 + ARC 全部通过（过程/制品/实现 pass，代码 not-evaluated + gate allow，ARC agree final_path 7/7；P0 0 / P1 9 / P2 6）；2026-12-28 remediation 完成 T051 closure 收口，两载体状态迁移 `Implemented → Ready for Review`。 **Binding resolved (2026-12-09, `/speckit.clarify` Mode A)**: the reuse-first rescan over candidates `095` / `019` / `060` / `061` / `023-agent-framework-redesign` / `104-agents-run` ruled **keep the new Feature 122** — no candidate has "super↔sub communication channel" as its scope; `095`'s only absorbed sibling (`106`) refined its own owner page's settlement contract without adding an owner page or a mechanism, while this feature needs an owner-page decision, a pre-dispatch probe surface and possibly a § Zero Second Mechanism amendment; `095` is also one step from terminal `Sealed`. Full scan readings and rationale live in `.specify/specs/122-super-sub-channel/requirements.md` § Related Feature / § Clarifications. Pending duty outside this line's write territory: the reverse cross-reference in `095` / `019` detail files.

## Key Changes

1. Requirements artifact landed: `.specify/specs/122-super-sub-channel/requirements.md` — 35 FR / 13 SC / 8 assumptions / 7 research questions; Flow Class `execution`.
2. Channel concept, closed classification and single-owner rule established as requirements (FR-001…FR-007), with the new-carrier landing rule bound to the existing owner page rather than a parallel table.
3. Pre-dispatch capability probe specified as deterministic, reproducible and side-effect-free, with named failure readings and conservative fallback (FR-008…FR-012).
4. Protocol-first / stdio-fallback decision chain with a named, recorded degradation and zero silent fallback (FR-013…FR-019).
5. Zero-new-machinery, carrier-evidence, concurrency-safety, script-interface, directory-governance and grounded-naming obligations carried as requirements (FR-020…FR-025), plus two-hats, migration compatibility and scope limits (FR-026…FR-031).
6. Clarify (Mode A, 2026-12-09): five self-adjudicated clarifications integrated — channel classification / selection-rule owner ratified as in-place extension of `shared/definitions/superagent-definitions.md` (no parallel page); the channel governs only the structured-return and message-class carrier while the sentinel + exit-record completion path stays present and unchanged on both channels (forms that would remove it are not adoptable); a 「支持」 reading comes only from the deterministic probe, with existing owner-declared capability facts usable as probe input only; new functional scripts stay admissible under FR-023 and dispatch-scoped ephemeral processes/sockets are admissible for the channel but never for the probe; terminology normalized to 「通信通道（Communication Channel）」 to avoid collision with the glossary's 「反馈通道」. Zero FR/SC added, removed or renumbered (31 / 13 unchanged).
7. Plan (2026-12-09): design artifact set landed under `.specify/specs/122-super-sub-channel/` — `plan.md`（Expected Artifact Set 32 项 / Mirror Obligations 8 对）、`research.md`（A2A / ACP 八维事实、可表示性与缺口、qodercli 本机实测）、`data-model.md`（E-1…E-4）、`quickstart.md`（四个场景）、`contracts/` ×6（82 条款，C-001…C-082）、`feature-ref.md`（九个共享交付根 + 镜像映射）。Plan rulings: 协议通道在本特性不实现（ACP v1 载体为 stdio 会替换完成判定路径；A2A 需 HTTP(S) 与 well-known URI，均不可采纳）、探测用可执行文件确定性静态标记扫描、不引入新回传载体（§ Carrier Evidence / § Termination 零改动）、`carrier` 与 `carrier_shape` 正交。
8. Tasks (2026-12-09): `tasks.md` 落盘并经受 analyze 回环修订 — 62 条任务行（T001–T063，T004 已按修复记录删除；含 T059 解释器解析与 T060–T063 验证行）、Tests Mode **ON**、82 条契约条款各被恰一条 `[green:]` 行认领（C-001…C-082；绿点统一收口于 Phase 7 的六条收口行）；依赖图经 `validate-tasks.py` 复算 0 error / 0 warning。

## Planned Delivery

Plan stage landed 2026-12-09. Design artifact set under `.specify/specs/122-super-sub-channel/`: `plan.md`、`research.md`（A2A / ACP 协议事实、可表示性与缺口、宿主 CLI 协议面、本机实测）、`data-model.md`（E-1…E-4）、`quickstart.md`（四个场景）、`contracts/`（六份，82 条款）、`feature-ref.md`（九个共享交付根 + 镜像映射 + 五项跨特性边界）。

Planned delivery surface（框架源，唯一新建文件是探测脚本）:

| 路径 | 动作 | 归属 |
|------|------|------|
| `shared/definitions/superagent-definitions.md` | modify | 通道概念 / 封闭分类 / 选择规则 / 读数与理由域 / 协议面描述符集与载体形态表的唯一 owner（就地扩展，不新建平行页） |
| `shared/definitions/subagent-definitions.md` | modify | 恰一条指向通道节的指针行 |
| `scripts/python/channel-probe.py` | create | 派发前能力探测的可执行形态（只读；零进程、零端口、零写入） |
| `skills/internal/run-agent/SKILL.md` | modify | 派发面通道选择与探测调用（按指针） |
| `skills/internal/run-agent/references/dispatch-preflight.md` | modify | 探测的派发前宿主面（附加段；既有五族表零改动） |
| `skills/internal/create-team/scripts/dispatch.sh` | modify | 通道附加字段写入既有 attempt 记录 |
| `skills/external/sdd-loop-driver/scripts/stage-runner.sh` | modify | 通道附加字段写入既有 sidecar / attempt 记录 |
| `skills/external/sdd-loop-driver/references/dispatch-recipes.md` | modify | 探测与通道记录的命令配方（按指针） |
| `docs/reference/agents/design.md` | modify | 通道维度的用户面说明（按指针） |

Plan-stage rulings carried into implementation:

1. **协议通道在本特性中没有实现**：实测显示 `qodercli` 1.1.108 确实暴露 ACP v1 服务端面（隐藏标志 `--acp`），但 ACP v1 的唯一规范传输是 stdio 且 agent stdout 被协议独占，采用它会替换完成判定路径；A2A 需 HTTP(S) 与 well-known URI。两者都不落在唯一可采纳载体形态上。协议承载留待后续特性，届时履行 FR-005 / FR-007 的 owner 页修订义务。
2. **探测用可执行文件的确定性静态标记扫描**：`--acp` 不出现在 `--help` 中，声明面读取会把它误判为「未声明协议面」。
3. **不引入新回传载体**：§ Carrier Evidence 与 § Termination 零改动，`scripts/python/role-edge-check.py` 与其契约测试零改动。
4. **不新增 instructions 常驻节、不新建 docs 页面、不改 061 的能力矩阵**。

## Implementation Notes

- Two Hats: every change intended for downstream projects lands in framework sources (`shared/`, `skills/`, `scripts/`, `templates/`); `.specify/` copies are generated mirrors reached through publish → install → `specify init` (FR-026).
- Existing judgement discipline is untouched: sentinel literal and last-non-empty-line rule, watcher verdict table and exit codes, stage deadline, stall handling, settlement value domain and confirmation gates all stay as they are (FR-015, FR-028).
- A new return carrier is landed only by revising `shared/definitions/superagent-definitions.md` § Carrier Evidence and § Termination together with its judgement engine's contract tests; no second carrier table or settlement copy anywhere (FR-005, FR-006).
- The protocol channel must not become a second judgement: settlement values, per-value positive evidence, reactions and violation kinds stay with their existing owner and engine (FR-016).
- Protocol selection, protocol facts and the capability-probe mechanism are plan-stage research, not requirements-stage conclusions (FR-030).

## Future Evolution Suggestions

- After the first real line runs on both channels, measure whether the probe's cost justifies any reuse of the existing CLI capability facts — no new scoring or blocking surface.
- Consider whether other host agent CLIs gain protocol surfaces later; today the feature records facts only and makes no adaptation commitment (FR-029).

## Related Files

- `.specify/specs/122-super-sub-channel/requirements.md` — this feature's spec (35 FR / 13 SC / 24 acceptance scenarios; Flow Class `execution`)
- `.specify/specs/122-super-sub-channel/plan.md` — implementation plan (Expected Artifact Set 32 项 / Mirror Obligations 8 对)
- `.specify/specs/122-super-sub-channel/research.md` — protocol research (A2A / ACP 八维事实、可表示性与缺口、qodercli 本机实测)
- `.specify/specs/122-super-sub-channel/data-model.md` — record shapes E-1…E-4
- `.specify/specs/122-super-sub-channel/quickstart.md` — four runnable scenarios
- `.specify/specs/122-super-sub-channel/contracts/` — six contracts, 82 clauses (C-001…C-082)
- `.specify/specs/122-super-sub-channel/feature-ref.md` — shared delivery roots + mirror map
- `.specify/specs/122-super-sub-channel/tasks.md` — dependency-ordered task list (62 rows, Tests Mode ON)
- `.specify/specs/122-super-sub-channel/test-evidence/requirements-validator.txt` — requirements validator transcript (status ok, 0 error / 0 warning)
- `.specify/specs/122-super-sub-channel/test-evidence/flow-class-lookup.txt` — flow-class lookup reading (`flow_class=execution`, `flow_type=-`, `source=declaration`)
- `.specify/specs/122-super-sub-channel/test-evidence/requirements.jsonl` — E3 `stage-status` row (`not-run-docs-only`)
- `.specify/specs/122-super-sub-channel/test-evidence/clarify-gates.txt` — clarify gate transcript (validate-requirements ok 0/0 with doc-order pass; pre-analyze `decision=pass`; append-only 7 → 12 rows)
- `.specify/specs/122-super-sub-channel/test-evidence/clarify.jsonl` — E3 `stage-status` row (`not-run-docs-only`)
- `.specify/shared/definitions/superagent-definitions.md` — owner of the super↔sub protocol, settlement contract and carrier evidence (in-place channel-section extension per A-01)
- `.specify/shared/definitions/subagent-definitions.md` — owner of the child side (execution modes, visibility contract, dispatch-time governance)
- `.specify/skills/sdd-loop-driver/references/watch-model.md` — owner of the verdict state machine, exit codes and deadline semantics (untouched)

## Status Tracking

| Date | Stage | Status | Note |
|------|-------|--------|------|
| 2026-12-09 | requirements | Draft | 31 FR / 13 SC / 8 assumptions / 7 research questions; validator ok 0 error / 0 warning (44 definition rows); flow-class lookup `execution` / `-` / `source=declaration`; E3 `not-run-docs-only`; Feature 122 row + this detail file registered per the dispatch brief; binding to be re-adjudicated at clarify |
| 2026-12-09 | clarify | Draft | Mode A：保留新建 Feature 122（候选 095 / 019 / 060 / 061 / 023-agent-framework-redesign / 104-agents-run 扫描读数与理由见 requirements § Related Feature）；5 条自行裁决写回 requirements（owner 页就地扩展 / 通道只管辖结构化回传载体 / 「支持」只来自探测 / 新增脚本与一次性进程边界 / 术语规范形）；零 FR·SC 增删改（31 / 13）；validate-requirements ok 0 error / 0 warning（343 行 / 44 definition rows，doc-order pass）；pre-analyze `--stage requirements` decision=pass errors=0 advisories=0；Clarifications append-only 7 → 12 行；E3 `not-run-docs-only`；clarify 无状态迁移权，状态保持 `Draft`；待办：095 / 019 详情文件的反向交叉引用（越出本线写域） |
| 2026-12-09 | plan | Planned | 设计产物集落盘（plan.md / research.md / data-model.md / quickstart.md / contracts×6 / feature-ref.md）；契约 79 条款（`clause_extract.form_of` 全部 `md-bold-closed`）；门读数：pre-analyze `--stage plan` `decision=pass errors=0 advisories=18`（18 条全为 `missing-path`，指向尚未创建的测试与镜像副本）、`validate-decision-tensions` `status=ok` 4 records 0 error、overlap-check `decision=overlap`（64 条，全部落在九个真实交付根上；对手方均为已收束或历史特性）；状态 `Draft → Planned`（`Implemented` 归 `/speckit.implement`）；E3 `not-run-docs-only`；本阶段不写实现代码、不落 `tasks.md`、不 push |
| 2026-12-09 | tasks | Planned | `tasks.md` 落盘（58 条任务行，窄模式 `^- [ ] T[0-9]{3}`；79 条契约条款绿点；Tests Mode **ON**）；门读数见 `test-evidence/tasks-gates.txt` 与 `checkpoints/04-tasks.md`（`decomposition-check --mode tasks` `proceed`；`pre-analyze --stage tasks` `decision=pass errors=0 advisories=62`）；状态不变（`Planned → Implemented` 归 `/speckit.implement`） |
| 2026-12-09 | requirements（analyze 上游修复，run `r20261209T035636Z-122a`） | Planned | 按 analyze 合并报告修复 `requirements.md`（`§1` wp01 的 CRITICAL/HIGH 与指向 requirements 的槽位条目）：FR 由 31 增至 **35**（新增 FR-032…FR-035，只承载已写明的义务）、SC 保持 13（编号稳定）；门读数见 `test-evidence/requirements-repair2-gates.txt`（`validate-requirements` ok 0 error / 0 warning；`pre-analyze --stage requirements` `decision=pass errors=0`；`decomposition-check --mode plan` `proceed`）；状态读数与索引行统一为 `Planned`（本文件此前六处 `Draft` 断言已消除） |
| 2026-12-09 | requirements（analyze 第 2 轮回环修复，run `r20261209T035636Z-122a` stage_attempt 2） | Planned | 按 analyze 合并报告 r2 修复 6 条新 HIGH + F-05 清单 part：F-34（`channel_preference` 两步判定规则收敛，FR-003 唯一 owner / FR-013 / SC-004 同源引用）、E-24（SC-002 判据扩三段以承载 FR-034/FR-035；SC-004 矩阵补「支持但载体形态不可采纳」维；SC-005 补定义源唯一性判据）、E-25（SC-003 补 FR-008 成员集 ②–⑤ 判据）、`r2-wp01-F004`（「规范性定义正文」判别规则与允许例外集，注册表描述改指针）、E-26（FR-012/022/024/025/029 各补验收场景出口：US2 AS5、US5 AS5–8）、`r2-wp01-F006`（SC-006/007/009/010 四项度量定义）、F-05（清单读数与覆盖声明按实测重章）；FR 保持 **35**、SC 保持 **13**（plan 侧「13 SC」live 计数断言不改）、验收场景 19 → **24**；门读数见 `test-evidence/requirements-repair3-gates.txt`（`validate-requirements` ok 0 error / 0 warning，408 行 / 48 definition rows；`pre-analyze --stage requirements` `decision=pass errors=0 advisories=65`；`decomposition-check --mode plan` `proceed`） |
| 2026-12-09 | implement（收口包 pkg6 / T049 登记复核） | Planned | plan + tasks 事实同步：Key Changes 增补 plan（设计产物集 / 82 条款 / plan 裁决）与 tasks（62 任务行 / Tests Mode ON / 82 条款绿点）两条；Related Files 补齐 plan / research / data-model / quickstart / contracts / feature-ref / tasks；索引行 Last Updated 同步。状态保持 `Planned`——`Implemented` 迁移归 `/speckit.implement` 收口提交 |
| 2026-12-09 | implement（收口包 pkg6 收尾提交） | Implemented | `closure-acceptance-check.py` 对候选收尾树复跑 `verdict=accept`（`final_path` 7/7 pass、四项完成条件全真、`waived` 空集）；payload `test-evidence/closure-verdict.json` + 读数身份行 `test-evidence/stage-evidence-index.md`（`CLOSURE_READING_COMMIT=5cf72e4aee76efdbdb273c108e3f2102a9abaa98`）与本翻转同批落账；62 任务行收口（61 `[X]` + T051 `[~]`，全量槽位归驱动 closure）；7 个测试模块 79/79 绿、7 个红跑块过 GATE-5；两载体同步 `Planned → Implemented` |
| 2026-12-28 | review / remediation | Ready for Review | T051 closure 收口（commit 00a98c55b）；review PASS + ARC agree；两载体 `Implemented → Ready for Review` |
