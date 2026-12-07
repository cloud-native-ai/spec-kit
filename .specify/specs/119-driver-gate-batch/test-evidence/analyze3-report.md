所有阶段动作与记账已完成。以下为 analyze Round 3 全量复检回传正文（只读；唯一写面为 Wrap-up 三步；未提交、未 push）。

---

# 跨制品一致性分析报告 — Feature 119 Driver Gate Batch（analyze · Round 3 全量复检）

**分析对象**：`.specify/specs/119-driver-gate-batch/`（requirements / plan / tasks / data-model / contracts ×6 / quickstart / feature-ref / checklists ×2）+ Feature 119 注册表与详情 + 宪法
**运行**：`r20261130T104313Z-119-analyze3` · 全量域复检（未复用任何轮次豁免）· 只读
**裁决（头部）**：**CRITICAL 0 · E-34 关闭已确认（逐条证据见 §4.1）· 全量复检新增 HIGH 1（E-36，独立校验 confirm）· 新增 LOW 1（F-37）· carried-over LOW 4（C-27/C-28/F-36/G-31）**。Round 2 其余四条 MEDIUM（E-35/E-33/F-34/G-32）全部 Resolved。
**清账 ≠ 干净复检**：Round 2 的 5 条 finding 均已按落点关闭，但新 HIGH 使 analyze 门 CRITICAL/HIGH 判据**仍未清**，进入 implement 前须修复 E-36 并重跑 analyze。

## 1. 确定性门禁读数（固定步骤）

| 门禁 | 读数 |
|---|---|
| flow-class lookup | `spec:119-driver-gate-batch` → `flow_class=execution`（source=declaration, marker=null, error=null；exit 0） |
| 前置脚本 | MODE C；AVAILABLE_DOCS = data-model.md, contracts/, quickstart.md, checklists/, feature-ref.md, tasks.md |
| `validate-requirements.py` | **0 error / 0 warning**（262 行 / 30 definition rows / 4 shared strings） |
| `validate-tasks.py` | **PASS 0/0** |
| `pre-analyze-check.py --stage plan` | **decision=pass, errors=0, advisories=22**（2 external-clause + 20 条待建测试/夹具路径；fr=22 sc=8 tasks=36 clauses=58 files=14） |
| `pre-analyze-check.py --stage tasks` | **decision=pass, errors=0, advisories=22** |
| `account-clause-coverage.py`（无 `--freeze`） | status **baseline-missing** — FR lane **pass 22/22**；clause lane 785 beyond empty baseline、111 unparsable（仓级 universe 2819）；companion: claimed 58 / scanned 373 / FR 22 |
| `validate-decision-tensions.py --spec <dir> --json` | status **ok**；六标签全部 0；2 records；errors 0。注：`--spec` 取 **spec 目录**（传 plan.md 会按设计返回 `unreadable`/exit 2，非缺陷） |
| Green 声明机械核对 | 58 条款定义 ↔ 58 唯一 `[green:]` 声明；0 duplicate / 0 missing / 0 extra；逐文件计数一致 |
| 收录规则机械核对 | 36 行中 31 行入映射（unmapped = T001–T003 / T035–T036，恰为声明型豁免）；行自述 FR ↔ 映射单元 **0 违反**（E-33 规则现机械成立） |
| 只读证明 | 检测波与校验波前后 `git status --porcelain` 均 **0 行**（校验器独立复核） |

**阶段可见问题（不静默跳过）**：`coverage-baseline.txt` 仍未冻结（任务 T003 的实现期职责）。补救：implement Phase 1 在任何代码改动前执行 `python3 scripts/python/account-clause-coverage.py .specify/specs/119-driver-gate-batch --freeze > .specify/specs/119-driver-gate-batch/coverage-baseline.txt`。analyze 侧不冻结。

## 2. Findings（Round 3 主表；propagation_surface 先于 severity）

| ID | Category | propagation_surface | Severity | Location(s) | Summary | Recommendation |
|---|---|---|---|---|---|---|
| E-36 | E（覆盖；次发 F：判定单位缺失） | requirements → tasks → verification（SC-003 行）→ GATE-4 闭合 | **HIGH**（校验 confirm） | requirements.md:67（US2 IT）、:191（SC-003）、:202（Source）、:252（证据类别 Clarifications）；quickstart.md:10（场景 6）；tasks.md:20（DoD-4）、:70（SC 映射）、:119（T013）、:122（T016）、:180（T032）、:183（T035）；contracts/verifier-dispatch-death.contract.md:14（C-305）、:28（C-311）、:37（追溯行） | SC-003（final）要求「驱动参考中无任何 kill/terminate 调用面（包含性断言）」，US2 IT 要求「包含性测试」、quickstart 场景 6 要求「禁令断言 + 包含性」、DoD-4 要求「no kill/terminate behavior anywhere」。**没有任何任务行编写该缺失扫描**：唯一 US2 测试行 T013 只断言禁令记号**在场**（presence）与段落唯一标记散落守卫；T016（green 行）声称「zero observed kill/terminate tokens」但无任何断言产出该读数；T032 的包含性测试只比路径集（`git diff --name-status`）与 confirmation-gates 阻断模式零命中（该模式含 kill/terminate 关键词吗？不含）；C-305 的行为半句由 T016 仅凭 token 在场置绿。同时 SC-003 该句**无判定单位**：未定义「调用面」，语料已含 `kill -0` 存活探针（dispatch-recipes.md:75,77；watch-model.md:38,166,205,288；references/cli/qodercli.md:118），且被要求的禁令句本身必含 kill/terminate 字样——任何朴素记号扫描自相矛盾 | 在 T013（或新增 T032 兄弟行）补一条**可判定**的包含性断言：先钉「调用面」= 发信号形态调用（kill 非 0 信号 / SIGKILL / SIGTERM / terminate()），声明扫描语料（四份驱动参考或新增段落文本）与对 `kill -0` 及禁令句的显式排除；T016 的「zero observed … tokens」改为引用该确切断言；可按需在 SC-003 文本钉同一判定单位 |
| F-37 | F（不一致） | tasks → implementation（fixture 播种） | LOW | tasks.md:118（T012）；contracts/verifier-dispatch-death.contract.md:16（C-306）；data-model.md:9（E-2）；requirements.md:171（Key Entities 验证器派发尝试） | T012 声称 dispatch 对象携带「the C-306 reading fields（requested wall-clock cap, wall-clock start reading, elapsed time, outcome, cause, fallback literal, evidence pointer）」，但该枚举与 C-306/E-2 的字段集**漂移**：多出 wall-clock start reading、漏掉 events_since_verdict（「自上次 verdict 起的事件数」）。同一字段集的四处载体（C-306 / E-2 / Key Entities / T012）仅 T012 不一致；无 SC/DoD/门禁继承该副本，故不涉假绿 | 将 T012 的括号改为子句引用（「the C-306 row fields and an ordered event list」），或补齐 `events_since_verdict` 并说明 wall-clock start reading 的归属 |
| C-27 | C（欠指定） | plan → tasks → implementation（审计语法） | LOW（carried over） | contracts/budget-authorization-sequence.contract.md:14（C-405）；data-model.md:10（E-3）；requirements.md:158（FR-014） | `derived_from_seq: <n>` 的 `<n>` 指代（授权行 seq？）与校验规则仍未定义；C-405 以「如」给出示例形态，审计无法据此判定标记是否合法；T021 只覆盖标记在场/缺失 | 在 C-405/E-3 单点写明 `<n>` 指代与校验 |
| C-28 | C（欠指定） | plan → tasks → implementation（C-306/C-309 交叉处） | LOW（carried over） | contracts/verifier-dispatch-death.contract.md:16（C-306）、:24（C-309） | C-306 规定 implement 的 U4 落同一 E3 文件；C-309 把 `driver-u4`/`host-no-subagent` 排除在判死之外，但该路径应写什么行（或无行）仍未定义 | 在 C-306/C-309 写明该路径的读数行内容或显式无行 |
| F-36 | F（内部引用） | contracts internal traceability | LOW（carried over） | contracts/verifier-dispatch-death.contract.md:18（C-313 位置）、:34–41（追溯表） | C-313 仍未出现在本契约追溯表（13 条只映射 12 条），且物理位置排在 C-306 与 C-307 之间、破坏编号文档序 | 追溯表补 C-313 行；按编号顺序重排或注明例外 |
| G-31 | G（特性联动） | features.md → 状态读者 / 下一阶段 | LOW（carried over，第 3 轮未处置） | `.specify/features.md`:124（行 119 注记）；`.specify/features/119-driver-gate-batch.md`:49（Related Files）、:56–60（Status Tracking） | 索引注记仍停在 plan/clarify，详情 Status Tracking 已有 tasks 行；两载体均未提及最新产物 `checklists/driver-gates.md`，详情的 Related Files 只列 `checklists/requirements.md` | 索引补 tasks（与 checklist 不推进状态）；详情 Related Files 补 driver-gates 清单路径 |

## 3. 验证波（独立、只读、fresh context）

**派发**：1 个 CRITICAL/HIGH finding（E-36）→ 1 个 `validate-E-36` 外部子进程（qodercli 经 `dispatch.sh`；Read/Grep/Glob/Bash 只读 allowlist + `--no-session-persistence` + `--permission-mode auto`；brief 只含 finding 与证据位置）。检测者（本会话全量单趟读）与验证者不相交。

| Finding | Verdict | 最终 Severity |
|---|---|---|
| E-36 | **confirm** | (kept) HIGH |

**E-36 validator `evidence_supported`（逐字）**：
- The quoted requirements are verbatim: SC-003 "驱动参考中无任何 kill/terminate 调用面（包含性断言）" with **Path**: final (requirements.md:191); US2 Independent Test "包含性测试证明驱动参考未引入任何 kill/terminate 调用面" (requirements.md:67); quickstart scenario 6 "无任何 kill/terminate 记号（禁令断言 + 包含性）" (quickstart.md:10); DoD-4 "no kill/terminate behavior is introduced anywhere" (tasks.md:20). The Clarifications row even lists 包含性断言 as part of SC-003's evidence class (requirements.md:252), while SC-003 Source names only fixture output, paragraph token assertions and dispatch-row fields (requirements.md:202).
- The coverage map binds SC-003 to T013, T014, T016 only (tasks.md:70). T013 is token presence ("explicit no kill/terminate ban"), a unique-marker scatter guard and seeded-stream arithmetic (tasks.md:119); T014 is the paragraph edit adding the ban (tasks.md:120); T016 asserts "zero observed kill/terminate tokens" with no assertion authored anywhere that produces that reading (tasks.md:122).
- T032's legs are seven-guard byte-equality, `git diff --name-status` path sets, tests-tree allowlist, mirror/clean-tree checks, and a zero-hit of the `scan-confirmation-gates.py` blocking pattern over added reference text (tasks.md:180). That pattern (scan-confirmation-gates.py:46-64) and its destructive keywords (:67-70) contain no kill/terminate, so it is not such a scan. GATE-5/GATE-4 (tasks.md:30-31) inherit this, not a kill scan.
- C-305 carries a behavioral MUST NOT plus a ban-text presence duty (verifier-dispatch-death.contract.md:14); C-311 and the traceability row require only token assertions, marker scatter and arithmetic (:28, :37); T016 marks C-305 green (tasks.md:122). No test under `tests/` scans driver-reference content for kill/terminate (word-boundary search found only unrelated features, e.g. `tests/contract/test_settlement_scope.py` scans the settlement engine; the driver guard files contain none).
- Undecidability is substantiated: driver references already carry `kill -0` tokens (dispatch-recipes.md:75,77; watch-model.md:15,38,166,202,205,288; cli/qodercli.md:118) and the mandated ban sentence itself must contain "kill/terminate" (C-305), while "调用面" is nowhere defined, SC-003 says absolute "无任何" against US2 IT's delta "未引入", and "驱动参考" is not enumerated for this claim.

**E-36 validator `evidence_not_supported`（逐字）**：
- Nothing material. The claim's description of T032 omits its guard-byte-equality, mirror-parity and clean-tree legs, but those likewise do not scan for kill/terminate, so its conclusion stands.
- Could not observe implementation: all 36 task rows are `[ ]` and no `tests/contract/test_verifier_dispatch_death.py` exists, so the finding is correctly scoped to the planned rows; whether an implementer would spontaneously add an absence scan is unknowable.

**E-36 validator NOTES（摘要）**：严重度有 rubric 依据（支撑 SC/DoD/门的包含性声称 = HIGH；不可测验收准则 = HIGH；SC-003 为 final-path 且经 GATE-4 闭合）；缺口与 spec 自身证据契约（requirements.md:252）相矛盾；禁令句必含 kill/terminate 使 T016 的「zero observed tokens」在任何 token 读法下不可产出；`kill -0` 探针的存在使缺失判定单位是承重的而非装饰。

**指标**：sent 1 · confirm 1 · downgrade 0 · reject 0（降级率 0/1）。校验波 `git status --porcelain` 前后均 0 行（校验者独立复核）；过程读数 17 turns / exit 0 / duration 140.4s（来自 `.status` 与 live log）。

## 4. Rerun delta（Round 2 → Round 3）

### 4.1 Resolved Since Last Run（5/5，全部按所记落点关闭）

| ID | 关闭证据 |
|---|---|
| E-34（HIGH） | **四项事件模型义务已全扇出**：FR-009:153 与 C-301:6 保留同段一次声明义务；tasks.md:118（T012）fixture schema 改为自足（C-306 读数字段 + 有序事件列表：序号/verdict 标记/相对墙钟起点偏移，「not one deferred to the paragraph authored at T014」），消除前向字段依赖；:119（T013）断言「the four event-model declarations … each present once and used to interpret the seeded streams」；:120（T014）编辑清单明列四项一次声明；C-311:28 记号清单含「四项事件模型声明各在场一次」；T016 的 C-301 置绿已有测试断言背书。前轮 T012 前向引用与 SC-003 依赖随之消解 |
| E-35（MEDIUM） | FR-018:162 畸形条目规则 + C-501:6（无法建立身份不计复发、按畸形报告、报告面同 C-506）+ C-509:22（fixture 与报告行断言）；tasks.md:166（T027 `malformed-entry.md` fixture）、:167（T028 两条断言：不计复发 + 报告行形态与缺处置违规一致）、:168（T029 规则声明） |
| E-33（MEDIUM） | tasks.md:56–66 映射补 T017→FR-006/FR-007、T018→FR-007、T028→FR-020、T011/T016/T026→FR-022；本轮机械核对 **0 违反**（仅 T001/T036 声明型豁免），收录规则成立 |
| F-34（MEDIUM） | C-508:20 改为「MUST NOT 被编辑…本契约不声称该文件已是指针形态」；feature-ref.md:29 改为「SKILL.md not edited (never claimed pointer-shaped)」；requirements FR-020:164 同读法 |
| G-32（MEDIUM） | `.specify/features/119-driver-gate-batch.md`:24 Key Changes 1 改为修复后谓词（`md-none` + 遗留前缀记号 + 抽取为 0 = namespace 读取缺口；gate 前缀探针只是缺口探针）；:26 Key Changes 3 改为「base literal（owner 括注仅覆盖 subagent unavailable）+ 驱动自有派发行 cause 字段」 |

### 4.2 New Since Last Run（含修复本身引入）

**E-36（HIGH，confirm）· F-37（LOW）**。E-36 不是 E-34 的重复：E-34 是 SC-003 证据清单中的「四项事件模型声明」元素，E-36 是同一清单中的「包含性断言」元素——Round 1 收窄 SC-003 时（E-32）保留了三元素证据类（段落记号断言 + 种子流算术 + 包含性断言），Round 2 修复只补齐了前两类与事件模型，包含性元素始终无任务行编写。

### 4.3 Carried over

C-27、C-28、F-36（LOW，未修复，见主表）· G-31（LOW，第 3 轮未处置）。

## 5. Coverage Summary

- FR universe **22 / claimed 22 / uncovered 0**（`account-clause-coverage` [fr-uncovered] pass）；每 FR ≥2 条任务行（min 2 / max 10），单任务 FR 集为空。
- 本特性条款面 **58/58** 由 green 行声明恰一次（机器核对：0 duplicate / 0 missing / 0 extra，逐文件计数一致）。
- 行→映射机械核对 0 违反（E-33 已闭）；**无孤儿任务**（未映射 5 行 = 声明豁免的 Setup/Polish 行）。
- **SC 证据元素对账（本轮新增步骤）**：SC-001/002/004/005/006/007/008 的证据元素均有编写行；**SC-003 的包含性元素无编写行（E-36）**。
- 仓级 clause lane 为 baseline-missing：**阶段可见问题**，补救=T003 在 implement Phase 1 冻结基线（analyze 不冻结）。

## 6. Feature Linkage Summary

| 项 | 值 |
|---|---|
| Bound feature | **119 Driver Gate Batch（驱动门批）**（requirements §Related Feature；1:1，无兄弟规格） |
| Feature index | `.specify/features.md:124`：名、details 链接、spec path 与 requirements 一致；Status `Planned` |
| Feature detail | Status `Planned`；Last Updated 2026-11-30；Status Tracking 含 clarify/plan/tasks 三行 |
| 最新到达阶段（制品面） | checklist（`checklists/driver-gates.md`，f493e9c59）；analyze 为只读阶段、不产制品 |
| 状态判定 | `Planned` 合法保持（checklist/analyze 在 implement 前不发起迁移）；载体不对称 → **G-31（LOW，carried）** |
| 联动置信度 | **高**（ID/名称/路径一致） |

## 7. Constitution Alignment

- plan.md 的 24 原则 Constitution Check 全部 Pass（宪法实测 24 条 `### I.…XXIV.`，roster 一致）；本阶段独立抽查 IV（Tests Mode ON、红先行结构）、XIV（单点 owner）、XV（用户可读性）、XX（测试唯一入口 `run-tests.sh`）均无冲突。
- **无 MUST 级宪法冲突（CRITICAL=0）**。E-36/F-37 是覆盖与引用对账信号，不构成 CRITICAL。

## 8. Unmapped Tasks

36 行中 31 行出现在 Requirement Coverage Map；未映射 5 行为声明型基础设施/闭合行：T001–T003（Setup）、T035–T036（Polish）。**无孤儿任务**；收录规则 0 违反。

## 9. Checklist Accountability（H 通道）

| CHK | 处置 |
|---|---|
| CHK003 | `CHK003 disposition: covered-by requirements.md#FR-018 + #FR-010 + contracts/checkpoint-recurrence.contract.md#C-501 + #C-509` |
| CHK004 | `CHK004 disposition: covered-by requirements.md#FR-019 + contracts/checkpoint-recurrence.contract.md#C-505 + #C-506` |
| CHK019 | `CHK019 disposition: covered-by contracts/budget-authorization-sequence.contract.md#C-404 + #C-407` |
| CHK021 | `CHK021 disposition: covered-by contracts/verifier-dispatch-death.contract.md#C-306 + data-model.md#E-2` |
| CHK025 | `CHK025 disposition: covered-by contracts/stability-containment.contract.md#C-602 + #C-604` |

`unchecked [Gap] = 5；unraised = 0；undispositioned = 0` → 合计 **0**。

## 10. Systemic Observations（聚类，不改变单行 severity）

1. **「证据清单多元素、修复只补其一」是本轮新 HIGH 的成因**：SC-003 的证据类自 Round 1 起含三元素；Round 2 修复补齐事件模型与算术，但包含性元素无编写行。修复轮应把 SC 证据清单机械展开成「元素 → 断言行」矩阵逐项对账，而非只修本轮 finding 指名的元素。
2. **包含性声称缺判定单位会连扫描器自身都不可写**：语料已含 `kill -0` 探针、禁令句必含 kill/terminate 字样——「调用面」不钉死则任何扫描自相矛盾（E-36 建议已给谓词）。
3. **任务行重抄契约字段集会漂移**（F-37）：T012 重列 C-306 字段集即出现增一漏一；任务行应引用子句而非复述枚举。
4. **契约自述不可判定债务**（C-27 `derived_from_seq` 指代、C-28 host-no-subagent 行、F-36 追溯/顺序）三轮均未动，同属 LOW 面。
5. **注册表/详情阶段注记不对称（G-31）已跨三轮**：建议并入 tasks/checklist 的 wrap-up 或 sanitize lanes。
6. **Round 2 关闭质量良好**：五条 finding 均以指针化、删除不可实现声称与机械落点关闭，本轮逐条复验未发现漂移。
7. **F-31 维持否决**：GATE-1/T033 的 `final-failed.txt` 写者作用域仍属工艺建议，不重升 finding。

## 11. Metrics

| 指标 | 值 |
|---|---|
| Total Reqs | 22 FR / 8 SC / 4 shared strings |
| Tasks | 36（7 phases；全部 `- [ ]`） |
| Coverage %（FR→task） | **100%**（22/22） |
| Feature Linkage % | 119 绑定高置信（索引/详情一致） |
| Findings（本轮主表） | 6 行：CRITICAL 0 / HIGH 1 / MEDIUM 0（新）/ LOW 5（1 新 + 4 carried） |
| Resolved | Round 2 全部 5 条（E-34 + E-35/E-33/F-34/G-32） |
| Ambiguity / Duplication / Inconsistency | B 0 / A 0 / F 1 新（F-37）+ 1 carried（F-36）；C 2 carried；E 1；G 1 carried |
| Validation | sent 1 · confirm 1 · downgrade 0 · reject 0（降级率 0%） |

## 12. Next Actions & Remediation

- **E-36（HIGH，阻断）**：在 T013（或新增兄弟包含性行）补可判定断言——钉「调用面」= 发信号形态调用（kill 非 0 信号 / SIGKILL / SIGTERM / terminate()），声明扫描语料与对 `kill -0` 探针及禁令句的显式排除；T016 的读数改为引用该断言；可同步在 SC-003 文本钉判定单位。修复后重跑 analyze（Round 4）。
- **F-37（LOW）**：T012 的字段枚举改子句引用或补齐 `events_since_verdict`。
- **C-27/C-28/F-36/G-31（LOW）**：随 implement 或下一次 sanitize/status 阶段处理。
- **修复入口**：requirements/plan/tasks 的既有命令；apply 不属于本技能。

## 13. 并发读数、派发形态与只读证明

- **Class**：concurrent-by-default（skill 执行体）；全量复检按派发简报要求不做增量豁免（touched-loci = 全域；reused = 无；carried 处置 = deferred with reason）。
- **检测**：本会话单趟全量读取（同作者条件未触发——制品由更早阶段与修复轮代理在不同会话产出）。
- **校验波**：external process form — `qodercli` 子进程经 `dispatch.sh`（只读 allowlist + `--no-session-persistence`）；requested=1 · effective=1；检测者与验证者不相交。
- **只读证明**：检测/校验波前后 `git status --porcelain` 均 **0 行**；校验器独立复核。
- **Wrap-up 后工作树**：恰 3 个未跟踪记录文件（见下），未提交、未 push。

---

## Wrap-up 记账（完成哨兵前）

1. **Run Determination** — 已执行：`.specify/session/20261130T104657Z-run-determination-skill-analyze-artifacts-r20261130t104313z.md`；四量口径如实：token 消耗 / 耗时 / 制品正确性 / 满意度均 `not_evaluated`（来源不可得或待下一回合），`trigger_feedback=false`。
2. **Exec Quant** — 已执行：`.specify/exec-quant/records/20261130T104700632972Z-0e3d61f9.json`。
3. **Feedback Record** — 已执行（`--feature 119-driver-gate-batch`）：`.specify/feedback/20261130T104707Z-skill-analyze-artifacts.md`；阈值提示 `should_prompt=true`（累计 681 / 阈值 10）。**非阻断通知（三选一，不暂停等待；沉默视为本次跳过）**：① 让 `/speckit.feedback` 无参裁决（本框架仓就地消化；需要投递包时显式 `/speckit.feedback package`，代理绝不自行发送）；② 本次跳过；③ 停止提示（提高阈值）。
4. **Token reflection** — 4 条优化点已入 feedback（2 条 token-efficiency：SC 证据清单逐元素扇出、任务行契约字段集改引用；2 条 process：包含性声称先钉判定单位、注册表/详情注记已跨三轮）。token 计数不可得，未编造。
5. **Docs Sync Eval** — **无需记录**（只读分析；无用户可见能力、行为、结构或约定变化）。
6. **Close-out** — 只读运行未产制品 → Artifact Commit 跳过并说明；上述 wrap-up 记录按阶段指令**未提交、未 push**，close-out receipt 留给 driver。

**异常与就地纠正（fast-fail）**：未发现异常。派发简报的预期（「无新 CRITICAL/HIGH」）经全量复检被推翻并如实报告；校验器 brief 中 `cli/qodercli.md` 的路径简称经复核解析为 `skills/external/sdd-loop-driver/references/cli/qodercli.md`（证据成立，纠正类，不影响 verdict）。

ANALYZE-DONE