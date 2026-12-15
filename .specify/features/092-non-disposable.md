# Feature Detail: Non-Disposable（不可一次性处置）

**Feature ID**: 092
**Name**: Non-Disposable（不可一次性处置）
**Description**: 把「过期 / 无用 / 延期」从一种沉默的默认状态变成一种必须被处置的状态，并把 `/speckit.history` 从「把会话蒸馏成主题文档」升级为「回顾 → 设计（方案）→ 用户确认 → 执行」四段。交付物是一个 stdlib 只读确定性检出引擎、一份唯一 owner 文档（八类检出闭集 / 四值处置集 / 豁免四字段 / 处置桥 / 取代与重编号协议 / 报告 schema）、一份声明式回顾面事实，以及按档 I（首轮修复）/ 档 II（检出 + 移交标记）分档的 A–H 语料处置。
**Status**: Relocated
**Created**: 2026-11-09
**Last Updated**: 2026-11-22（merged into Feature 090；当前实现与归档归属已核对）

**Readers**: spec-kit 维护者、代理与贡献者——需要核对 Feature 092（Non-Disposable（不可一次性处置））的功能范围、当前状态、交付面与 dated history 的读者；读者判定沿用 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者。  
**Reading scenario**: 当需要核对 Feature 092（Non-Disposable（不可一次性处置））的当前状态与状态迁移依据、关键变更、实现注记、相关规格/文件路径，或追溯其历史记录与残余事项时打开本文档。

## Overview

一条记录一旦写出，就倾向永远留在原地：它引用的文件被改名、它声明的计数被下一条特性改动、它的状态字段停在
`Planned` 而闭合裁决早已 `accept`。这些都不是错误行，而是**没有被处置的状态**——没有人被要求为它们做决定，
于是"什么都不做"成了唯一的默认处置，且不留痕迹。

本特性把这种沉默变成可检出的状态。三个失效面各自要有机制承接：

1. **检不出**——"过期/无用/延期"没有可观察定义，也没有程序可读的判据面，所以只能靠人工偶然发现；
2. **无处置词汇**——检出之后没有一套封闭的处置集，"先留着"不是一个值，却事实上是唯一结局；
3. **执行无形态**——`/speckit.history` 把会话蒸馏成文档，但它没有"先回顾、再设计、经用户确认、最后执行"的四段形态，因此任何"顺手修一下"的改动都不需要确认为方案条目。

本特性的交付物是**机制本身**，并把本仓既有记录作为第一批被检查对象：只写规则文字而不对现存语料分档处置，规则从
第一天起就是假的。

## Latest Review

2026-11-22 implementation audit: the detection engine, declaration-driven review roots, and four-stage history flow are present in framework source, with ownership merged into Feature 090. This row is a `Relocated` archive pointer, not a current Planned feature. The review-root set is owned by `shared/declarations/facts/non-disposable-review-surface.yaml`; no numeric count is repeated here.

Historical tasks record — 尚未进入 review。本阶段（tasks，2026-11-09，无人值守）产出与读数：

- `tasks.md`：150 行依赖有序任务，按 plan 的 P1–P8 分包；`[green:]` 条款认领 54/54，**每条款恰好一处**。
- `validate-tasks.py`：PASS，0 error / 0 warning（四个 green-* 检查全空）。
- `decomposition-check.py --mode tasks`：`proceed`，65 FR / 150 行（ceiling 120 / 160）。
- `account-clause-coverage.py`：条款车道 `pass`——1,962 条语料条款中 598 条未覆盖而**全部在冻结基线内**，本特性
  声明的 54 条全部被认领；FR 车道 `fail`——57/65 被契约引用组引注，**8 条未引**（FR-030、FR-046、FR-050、FR-051、
  FR-057、FR-063、FR-064、FR-065）已在 `test-evidence/tasks-gates.txt` § 5 具名。
- 登记写入（本阶段唯一允许的三处）：`.specify/memory/features.md` 的 092 行（`Planned`，`Total Features` 同趟
  85 → 86）、本详情文件、`.specify/memory/register.md` 的 `D-1`…`D-8` 八行。
- 证据：引用，as-of 2026-12-15，source: `.specify/archive/specs/092-non-disposable/test-evidence/tasks-gates.txt`（六段读数，含命令与退出码）。

**clarify 的八条裁定（一句话各，全文见 `requirements.md` § Clarifications）**：D-1 两套处置词汇不合并、建两张封闭
映射表 + 一条裁决规则；D-2 不落宪法原则；D-3 每类状态三项齐备、判定主体封闭两值；D-4 豁免四字段 + 封闭到期类
型；D-5 回顾面落 `shared/declarations/facts/` 的 `kind: closed-set` 事实声明；D-6 四段契约的零写盘 / 确认粒度 /
未确认可见 / 证据落点各自可达判定；D-7「大并发」只在既有机制内表达；D-8 A–H 语料按类别判据分档 I / 档 II。

## Key Changes

1. **唯一 owner 文档**：`shared/definitions/non-disposable-definitions.md` 持有八类检出闭集、四值处置集、豁免四字段与到期语义、处置桥映射表（与不可映射表）、取代协议与重编号判据面、报告 schema、与 sanitize/history 的边界。
2. **只读检出引擎**：`scripts/python/non-disposable-check.py`，stdlib-only、零写盘、退出码三值（`0` 无检出 / `1` 有检出 / `2` 参数或环境错误），按声明读取回顾根集、按 `--scope` 分片、确定性序列化、镜像投射块由 `sync-mirrors.py` 插入。
3. **声明式回顾面**：`shared/declarations/facts/non-disposable-review-surface.yaml`（`kind: closed-set`）是 `.specify/` 历史根集的唯一来源，经 `declaration_reader.py` 读取；目录增删只改这一处，本详情不复制数量。
4. **四段命令形态**：`/speckit.history` 的内核 `skills/internal/manage-history/SKILL.md` 与命令模板 `templates/commands/history.md` 同批获得 回顾 → 设计 → 确认 → 执行 四段；回顾与设计零写盘（两次快照逐字节比较），确认粒度封闭三值，`unconfirmed` 可见，执行段逐组落盘并按四段证据文件留痕。
5. **状态一致性复用既有裁决**：`status-unreadable` 类以子进程调用 `closure-acceptance-check.py --json` 并逐字复用其 `verdict` / reason code，MUST NOT 重建第二套裁决或第二套词表。
6. **A–H 语料分档**：35 条按类别判据分档——档 I 19 条（A1–A6、B1–B5、C1–C4、G1–G3）本特性首轮修复到名字级零；档 II 15 条（D1–D6、E1–E6、F1–F5、H1–H2）只检出 + 落移交标记，正文不动；H3（`.specify/.tmp/086-*`）登记为合法历史排除。
7. **不新增宪法原则**：按目标逐字判定（D-2），七面同批落地且 owner 唯一；若日后裁定补一条原则（OI-4），按 FR-065 走完整 MINOR 修订，本特性不预写其条号。

## Implementation Notes

- **两顶帽子**：`shared/`、`scripts/`、`templates/`、`skills/` 是源；`.specify/` 对应物由 `scripts/python/sync-mirrors.py` 生成，MUST NOT 手改（宪法 XI）。
- **冻结源**：`templates/commands/history.md` 与 `skills/internal/manage-history/SKILL.md` 都在 `tests/contract/test_expression_compatibility.py` 的 069a 清单内，改动必须同趟带 `ALLOWED_POST_BASELINE_CHANGES` 登记，且 markers 是本次**新增**的。
- **受保护闭集**：`scripts/python/sanitize-utils.py` 的 `CATEGORIES` / `DISPOSITIONS` / `STATES` / `DETECTIONS` 必须逐字节不变；两条宪法计数 pin 必须不动；`.specify/instructions.md` 必须在 `INSTRUCTIONS_BUDGET_BYTES` 内（本特性开工前实测 35,821 B，headroom 2,579 B）。
- **证据落点**：运行时证据一律进 `.specify/archive/specs/092-non-disposable/test-evidence/`（一次运行一个文件；四段 `readings` / `paths` / `corpus` / `dispositions`）。
- **档 II 只读**：档 II 的正文属于接收特性线，本特性的 diff 里不得出现它们（RK-5）。
- **条款分区**：`[green: <contract>#<clause>]` 每条款恰好一处；契约条款序在行序上 MUST NOT 倒退。

## Future Evolution Suggestions

- OI-4：是否补一条宪法原则（当前裁定为"不"，见 D-2 / FR-065）。
- OI-5：宪法 XI「机制修复」子条是否改为指向 owner 文档。
- 档 II 的 15 条（D/E/F/H 组）由各自特性线处置；本特性的 shift 清单是移交凭据，不是延期凭据。

## Related Files

- Feature Index: `.specify/features.md`
- Feature Detail: `.specify/features/092-non-disposable.md`
- 规格：`.specify/archive/specs/092-non-disposable/requirements.md`（65 FR / 20 SC；clarify D-1…D-8）
- 计划：`.specify/archive/specs/092-non-disposable/plan.md`（P1–P8、T-001…T-007、EP-001…008、RK-1…RK-6、Shift List、A–H 分档）
- 任务：`.specify/archive/specs/092-non-disposable/tasks.md`
- 契约：`.specify/archive/specs/092-non-disposable/contracts/`（7 份 / 54 条款 C-101…C-707）
- 模型与走查：`.specify/archive/specs/092-non-disposable/data-model.md`、`quickstart.md`、`feature-ref.md`
- 语料来源：`.specify/archive/specs/092-non-disposable/notes/input-review-080-090.md`
- 门禁证据：引用，as-of 2026-12-15，source: `.specify/archive/specs/092-non-disposable/test-evidence/tasks-gates.txt`、`coverage-baseline.txt`
- 团队：`.specify/archive/specs/092-non-disposable/team/092-non-disposable/team.md`
- owner 页（实现后落地）：`shared/definitions/non-disposable-definitions.md`

## Status Tracking

- **Draft**: 特性行首次加入 `.specify/memory/features.md`（`/speckit.feature`）。
- **Planned** (historical): `plan.md`、`data-model.md`、`contracts/`、`quickstart.md` 齐备且宪法检查无未经论证的 Fail 行；这是合并前的生命周期记录。
- **Relocated** (current): 当前实现归属 Feature 090，本详情保留归档指针与历史证据。
- **Implemented**: `tasks.md` 零开放行 + 每条 SC 有状态行 + 每条 `final` 路径 SC 为 `pass` + smoke 记录 `pass`，四者同时成立（`/speckit.implement`）。
- **Blocked**: 任务已闭合但至少一条 `final` 路径判据未 `pass`（`/speckit.implement`）。
- **Ready for Review**: 四条合取条件同时成立，含当前代码段记录无 `blocking` 条目（`/speckit.review`）。
- **Completed**: 人工 / 治理最终验收。

状态机的权威表述在 `.specify/templates/feature-details-template.md` § Canonical Status State Machine（单一真源），
本节按该 owner 列出现值域，不另立规则。

### Constitution XI 边界

本特性新增的是**机制与 owner 文档**（`shared/definitions/`、`shared/declarations/facts/`、`scripts/python/`、契约守卫），
不新增宪法原则、不改 `scripts/python/sanitize-utils.py` 的四个闭集、不动两条计数 pin。宪法的七处落点中属于本特性
的是"指令面一行指针 + 目录治理登记 + 注册表行"，其余留待 OI-4 的独立裁定。

- 2026-11-09 consolidation: spec dir(s) archived to `.specify/archive/specs/` — 092-non-disposable (merged into 090) (see `.specify/archive/specs/CONSOLIDATION-LEDGER.md`).
