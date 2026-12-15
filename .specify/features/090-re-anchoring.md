# Feature Detail: Re-Anchoring

**Feature ID**: 090
**Name**: Re-Anchoring
**Description**: Reload task and rule anchors through T0/T1/T2 evaluation, with Non-Disposable detection and review-confirmed disposition merged from 092.
**Status**: Implemented
**Created**: 2026-11-09
**Last Updated**: 2026-11-22

**Readers**: spec-kit 维护者、代理与贡献者——需要核对 Feature 090（Re-Anchoring）的功能范围、当前状态、交付面与 dated history 的读者；读者判定沿用 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者。  
**Reading scenario**: 当需要核对 Feature 090（Re-Anchoring）的当前状态与状态迁移依据、关键变更、实现注记、相关规格/文件路径，或追溯其历史记录与残余事项时打开本文档。

## Overview

把「开局加载一次规则」改为「每核心步骤按分层重载并评估」：agent 入口固化任务锚 + **规则锚**，每个核心步骤执行 compact → reload → evaluate，五问规则优先，三值判定。规则（如「无人值守」）被丢弃时不会在下一步显形，因此复习对象是规则而非目标。

## Latest Review

2026-11-22 implementation audit: rule anchors, T0/T1/T2 evaluation, rules-first checkpoint questions, and three-value verdicts are wired. The merged Non-Disposable capability also has a read-only detection engine, declaration-driven review roots, and the four-stage history flow. Root membership is owned only by `shared/declarations/facts/non-disposable-review-surface.yaml`; this detail no longer pins a numeric count.

## Key Changes

- 新 owner 文档 `shared/definitions/re-anchoring-definitions.md`（两个概念、T0/T1/T2、agent 义务）。
- 宪法模板与本仓宪法各新增一条 Re-Anchoring 原则；指令模板与 live 各新增常驻段。
- `agent-definitions.md` 新增 agent 侧 Re-Anchoring 义务；`manage-constitution` MUST include 清单新增条目。
- 驱动 checkpoint 协议 § Direction audit 改为规则优先五问。

## Implementation Notes

实现已在 `090-re-anchoring` 分支预先落地（`5a1041e4`、`55776937`），随后按 SDD 链补齐 clarify/plan/tasks/review。

## Plan Notes

- **方案（planned 2026-11-09）**：`plan.md` + `research.md`(R1–R9 实测记录) + `data-model.md`(6 实体 / 12 校验规则) +
  `contracts/`(4 页: faces / direction-audit / governance-landing / guard-tests) + `quickstart.md`(7 走查) +
  `feature-ref.md`。本 plan 描述并锚定已预落地的树，不重新设计。
- **唯一合规缺口**：`SC-002` 的「规则优先顺序」在协议中已写明（`checkpoint-protocol.md:43` / `- Q1 rules:`），
  但无任何测试在其被改回目标优先时转红。已记为 `contracts/guard-tests.contract.md` C-7 (OPEN) 与 `plan.md`
  Complexity Tracking 的 IV 行，作为带 red-first 义务的 tasks 产物，不在 plan 阶段补测。
- **验收口径**：契约套件在本次阶段开始前即为红（`49 failed, 6368 passed, 2 skipped`），因此判据是「对本特性四个
  守卫模块零新增失败」，不是「全绿」；基线按名字记于 `test-evidence/plan-contract-baseline-raw.txt`。
- **阶段门读数**：`pre-analyze-check --stage plan` → `decision=pass errors=0 advisories=2`；
  `decomposition-check --mode plan` → `proceed`（fr=10，无需拆包）。

## Related Files

- `shared/definitions/re-anchoring-definitions.md`
- `.specify/memory/constitution.md`、`templates/constitution-template.md`
- `templates/instructions-template.md`、`.specify/instructions.md`
- `shared/definitions/agent-definitions.md`
- `skills/external/sdd-loop-driver/references/checkpoint-protocol.md`

## SDD Chain (2026-11-09)

clarify → plan → tasks → checklist → analyze → implement → review completed under the sdd-loop-driver. Key outcomes: the rule anchor is a closed eight-member set owned by the definitions page and referenced by pointer everywhere else; the direction audit's rules-first ordering is pinned by one contract test with three red mutants; the two guard suites are judged against the frozen 49-name baseline (zero new). Closure verdict: accept, 4/4 SC pass.

## Non-Disposable（不可一次性处置，absorbed from 092）

原 092 特性（`Non-Disposable`）按用户指令（2026-11-09，`.specify/archive/specs/092-non-disposable/notes/refactor-anchoring-merge.md`）并入本特性，本段是本仓库该能力在 registry 中的唯一叙述入口；权威正文仍在 `.specify/archive/specs/092-non-disposable/requirements.md` 与 `.specify/features/092-non-disposable.md`（归档指针，状态标注 `merged into 090`）。

**解决的问题**：一条记录一旦写出就倾向永远留在原地——它引用的文件被改名、它声明的计数被下一条特性改动、它的状态字段停在 `Planned` 而闭合裁决早已 `accept`。这些不是错误行，而是**没有被处置的状态**：没有人被要求为它们做决定，于是「什么都不做」成了唯一默认处置且不留痕迹。三个失效面各自需要机制承接——**检不出**（"过期/无用/延期"没有可观察定义与程序可读判据面）、**无处置词汇**（"先留着"不是一个值，却事实上是唯一结局）、**执行无形态**（`/speckit.history` 把会话蒸馏成文档，但没有"先回顾、再设计、经用户确认、最后执行"的四段形态）。

**交付物（七面同批落地，owner 唯一）**：

1. **唯一 owner 页** `shared/definitions/non-disposable-definitions.md`——八类检出闭集、四值处置集、豁免四字段与到期语义、处置桥映射表（与不可映射表）、取代与重编号协议、报告 schema、与 sanitize / history 的边界。
2. **只读检出引擎** `scripts/python/non-disposable-check.py`——stdlib-only、零写盘、退出码三值（`0` 无检出 / `1` 有检出 / `2` 参数或环境错误），按声明读取回顾根集、按 `--scope` 分片、确定性序列化、镜像投射块由 `sync-mirrors.py` 插入。
3. **声明式回顾面事实** `shared/declarations/facts/non-disposable-review-surface.yaml`（`kind: closed-set`）——`.specify/` 历史根集的唯一来源，唯一读入口 `declaration_reader.py`；目录增删只改这一处，本详情不复制数量。
4. **四段命令形态**——`skills/internal/manage-history/SKILL.md` 与 `templates/commands/history.md` 同批获得 回顾 → 设计 → 确认 → 执行 四段；回顾与设计零写盘（两次快照逐字节比较），确认粒度封闭三值，`unconfirmed` 可见，执行段逐组落盘并按四段证据文件留痕。
5. **状态一致性复用既有裁决**——`status-unreadable` 类以子进程调用 `closure-acceptance-check.py --json` 并逐字复用其 `verdict` / reason code；MUST NOT 重建第二套裁决或第二套词表。
6. **A–H 语料 35 条分档**——按类别判据：档 I 19 条（A1–A6、B1–B5、C1–C4、G1–G3）本特性首轮修复到名字级零；档 II 15 条（D1–D6、E1–E6、F1–F5、H1–H2）只检出 + 落移交标记，正文不动；H3（`.specify/.tmp/086-*`）登记为合法历史排除。
7. **不新增宪法原则**（clarify D-2，按目标逐字判定）——新增的是机制与 owner 文档，不动 `sanitize-utils.py` 的四个闭集、不动两条计数 pin；若日后裁定补一条原则（OI-4），按 FR-065 走完整 MINOR 修订。

**两能力的关系**：Re-Anchoring 规定「每个核心步骤重载并评估规则」，Non-Disposable 规定「未被处置的状态必须可检出、可处置」，二者在同一循环里相邻——重载的评估结果需要处置词汇才能落地，处置证据又需要重载才不被丢弃。合并后本特性同时持有两份 owner 文档与两套守卫契约。

**合并期证据**：092 的 checklists / checkpoints / test-evidence 已按 `092-` 前缀复制进 `test-evidence/checklists/`、`test-evidence/checkpoints/` 与 `test-evidence/`（逐字节一致，W3-M4 复制任务）；原始文件仍在 092 目录，未被删除或修改。

- 2026-11-09 consolidation: spec dir(s) archived to `.specify/archive/specs/` — 092-non-disposable (see `.specify/archive/specs/CONSOLIDATION-LEDGER.md`).
