# 跨制品一致性分析报告 — Feature 119 Driver Gate Batch（analyze · Round 4 全量复检）

**分析对象**：`.specify/specs/119-driver-gate-batch/`（requirements / plan / tasks / data-model / contracts ×6 / quickstart / feature-ref / checklists ×2）+ Feature 119 注册表与详情 + 宪法
**运行**：`r20261207T091408Z-119-analyze4` · 全量域复检（未复用任何轮次豁免）· 只读
**裁决（头部）**：**CRITICAL 0 · HIGH 0**。Round 3 唯一 CRITICAL/HIGH（E-36）已按所记落点关闭，并经独立只读校验 **confirm**（两个证据边界字段逐字见 §4.1）；本轮 **0 新增**（A–I 检测趟与 H 通道全通）；carried-over **LOW 5**（F-37 / C-27 / C-28 / F-36 / G-31）。
**清账与干净复检分别成立**：Resolved 1/1（E-36 关闭），New 0 —— 不是「凭已清旧账宣布就绪」，本轮复检自身亦无任何新 C/H/MEDIUM/LOW。**analyze 门 CRITICAL/HIGH 判据已清，可进入 implement；LOW 随实现期处置（建议见 §12）。**

## 1. 确定性门禁读数（固定步骤）

| 门禁 | 读数 |
|---|---|
| flow-class lookup | `spec:119-driver-gate-batch` → `flow_class=execution`（source=declaration, marker=null, basis=null；exit 0） |
| 前置脚本 | MODE C；AVAILABLE_DOCS = data-model.md, contracts/, quickstart.md, checklists/, feature-ref.md, tasks.md |
| `validate-requirements.py` | **0 error / 0 warning**（263 行 / 30 definition rows / 4 shared strings） |
| `validate-tasks.py` | **PASS 0/0** |
| `pre-analyze-check.py --stage plan` | **decision=pass, errors=0, advisories=22, waived=0**（fr=22 sc=8 tasks=36 clauses=58 files=14；2 external-clause + 20 条待建测试/夹具路径） |
| `pre-analyze-check.py --stage tasks` | **decision=pass, errors=0, advisories=22, waived=0**（同上） |
| `account-clause-coverage.py`（无 `--freeze`） | status **baseline-missing** — FR lane **pass 22/22**；clause lane 785 beyond 空基线、111 unparsable（仓级 universe 2819）；companion: claimed 58 / scanned 373 / FR 22 |
| `validate-decision-tensions.py --spec <dir> --json` | status **ok**；六标签全 0；2 records；errors 0 / warnings 0 |
| Green 声明机械核对 | 58 条款定义 ↔ 58 唯一 `[green:]` 声明；0 duplicate / 0 missing / 0 extra；逐文件计数一致（12/6/13/10/9/8）；green 行 = T011 / T020 / T016 / T026 / T031 / T033+T034 |
| 收录规则机械核对 | 36 行中 31 行入映射（unmapped = T001–T003 / T035–T036，恰为声明型豁免）；行自述 FR ↔ 映射单元 **0 违反** |
| SC 证据元素对账 | SC-001…SC-008 的证据元素均已有编写行；**SC-003 的包含性元素现由 T013 编写**（Round 3 E-36 的缺口已消除） |
| 只读证明 | 检测波与校验波前后 `git status --porcelain` 均 **0 行**（校验者独立复核） |

**阶段可见问题（不静默跳过）**：`coverage-baseline.txt` 仍未冻结（任务 T003 的实现期职责）。补救：implement Phase 1 在任何代码改动前执行 `python3 scripts/python/account-clause-coverage.py .specify/specs/119-driver-gate-batch --freeze > .specify/specs/119-driver-gate-batch/coverage-baseline.txt`。analyze 侧不冻结。

## 2. Findings（Round 4 主表；propagation_surface 先于 severity）

**本轮新增：无**（A 重复 / B 歧义 / C 欠指定 / D 宪法 / E 覆盖 / F 不一致 / G 特征联动 / I 决策张力 全趟 0 新；唯一历史 HIGH 已 Resolved，见 §4.1）。主表仅列 carried-over LOW：

| ID | Category | propagation_surface | Severity | Location(s) | Summary | Recommendation |
|---|---|---|---|---|---|---|
| F-37 | F（不一致） | tasks → implementation（fixture 播种） | LOW（carried over） | tasks.md:118（T012）；contracts/verifier-dispatch-death.contract.md:16（C-306）；data-model.md:9（E-2）；requirements.md:171（Key Entities 验证器派发尝试） | T012 声称 dispatch 对象携带「the C-306 reading fields（requested wall-clock cap, wall-clock start reading, elapsed time, outcome, cause, fallback literal, evidence pointer）」，与 C-306/E-2 的字段集漂移：多出 wall-clock start reading、漏掉 events_since_verdict。同一字段集四处载体仅 T012 不一致；无 SC/DoD/门禁继承该副本，不涉假绿 | 将 T012 括号改为子句引用（「the C-306 row fields and an ordered event list」），或补齐 `events_since_verdict` 并说明 wall-clock start reading 的归属 |
| C-27 | C（欠指定） | plan → tasks → implementation（审计语法） | LOW（carried over） | contracts/budget-authorization-sequence.contract.md:14（C-405）；data-model.md:10（E-3）；requirements.md:158（FR-014） | `derived_from_seq: <n>` 的 `<n>` 指代（授权行 seq？）与校验规则仍未定义；C-405 以「如」给出示例形态，审计无法据此判定标记是否合法；T021 只覆盖标记在场/缺失 | 在 C-405/E-3 单点写明 `<n>` 指代与校验 |
| C-28 | C（欠指定） | plan → tasks → implementation（C-306/C-309 交叉处） | LOW（carried over） | contracts/verifier-dispatch-death.contract.md:16（C-306）、:24（C-309） | C-306 规定 implement 的 U4 落同一 E3 文件；C-309 把 `driver-u4`/`host-no-subagent` 排除在判死之外，但该路径应写什么行（或无行）仍未定义 | 在 C-306/C-309 写明该路径的读数行内容或显式无行 |
| F-36 | F（内部引用） | contracts internal traceability | LOW（carried over） | contracts/verifier-dispatch-death.contract.md:18（C-313 位置）、:34–41（追溯表） | C-313 仍未出现在本契约追溯表（13 条只映射 12 条），且物理位置排在 C-306 与 C-307 之间、破坏编号文档序 | 追溯表补 C-313 行；按编号顺序重排或注明例外 |
| G-31 | G（特性联动） | features.md → 状态读者 / 下一阶段 | LOW（carried over） | `.specify/features.md`:124（行 119 注记）；`.specify/features/119-driver-gate-batch.md`:49（Related Files）、:56–65（Status Tracking） | 索引注记仍停在 plan/clarify，详情 Status Tracking 已有 tasks 行；两载体均未提及最新产物 `checklists/driver-gates.md`，详情 Related Files 只列 `checklists/requirements.md` | 索引补 tasks（checklist/analyze 不推进状态）；详情 Related Files 补 driver-gates 清单路径 |

## 3. 验证波（独立、只读、fresh context）

**法定校验波**：本轮新 CRITICAL/HIGH = **0** → 按 §5.5 规则 **sent 0**（MEDIUM/LOW 不进入校验波）。

**附加关闭校验**（本线恢复目标：确认 E-36 已关闭全部 C/H）：对 Round 3 唯一 HIGH 的关闭声明派发 1 个外部只读校验者 —— `qodercli` 子进程经 `skills/internal/create-team/scripts/dispatch.sh`（Recipe 7：`--tools Read Grep Glob Bash` 只读 allowlist + `--no-session-persistence` + `--permission-mode auto`；brief 只含 claim 与证据位置）。检测者（本会话全量单趟读）与验证者不相交。

| 校验对象 | Verdict | 最终严重度 |
|---|---|---|
| E-36 关闭声明 | **confirm** | —（关闭成立；无 C/H 残留） |

**指标**：sent 1 · confirm 1 · downgrade 0 · reject 0（降级率 0/1）。过程读数：12 turns / exit 0 / duration 182.7s（`validate-E-36-closure.status` = `exit=0`；`.end` = `2026-12-07T09:12:31Z`；日志在 git-ignored `.specify/.tmp/analyze4-validators/`）。

## 4. Rerun delta（Round 3 → Round 4）

### 4.1 Resolved Since Last Run（1/1，按所记落点关闭 + 独立 confirm）

**E-36（HIGH，Round 3）——已关闭，修复提交 `20b2c6e28`**。关闭证据（逐落点）：SC-003:191 钉死判定单位（调用面 = 发信号形态调用；语料 = references/ 全部参考文件；`kill -0` 探针与禁令句显式排除；合成阴性对照可红）；US2 IT:67、SC-003 Source:202、Clarifications:255 对齐；quickstart:10（场景 6）；tasks.md:20（DoD-4）、:65（FR-010 映射含 T013）、:119（T013 编写包含性断言）、:122（T016 引用 T013 断言而非 token count）、:180（T032 声明并归 T013）、:183（T035 场景 6 引用）；C-305:14（证据规则）与 C-311:28（测试义务及追溯行）；feature-ref:19/39。语料实测：15/15 文件为 `.md`；仅 `kill -0` 探针（watch-model.md:38/166/205/288；dispatch-recipes.md:75/77；cli/qodercli.md:118）与散文否定「不 kill」（watch-model.md:15/202），0 个 SIGKILL/SIGTERM/`terminate(`；按钉死单位读数可判定为零且阴性对照可红。

**校验者两个证据边界字段（逐字）**：
- `evidence_supported`：Decidable unit pinned in SC-003（requirements.md:191 ...）；mirrored consistently at requirements.md:67 / :202 / :255, quickstart.md:10, contracts/verifier-dispatch-death.contract.md:14 / :28, feature-ref.md:19 / :39；T013 authors、T016 cites（tasks.md:119 / :122；旧 "zero observed kill/terminate tokens" 措辞经 `git show 20b2c6e28` 确认已消失）；DoD-4 / T032 / T035 均路由到 T013 且明写 "never a token count"；FR-010 cell includes T013（tasks.md:65）；corpus decidability holds（15/15 `.md`；仅 `kill -0` 与散文否定；exclusion set 承重）；no new CRITICAL/HIGH inconsistency found；working tree clean、`20b2c6e28` 后无 spec 制品改动。
- `evidence_not_supported`：**Spec-level only** — no scanner/test/fixtures exist yet（test_verifier_dispatch_death.py 与 tests/fixtures/verifier-dispatch/ 缺席，36 行全开）；"closed" 仅指 E-36 的 spec 级缺陷（缺判定单位 + 缺编写行）已修复，非包含性读数已产出。**Corpus boundary** — 钉死语料只覆盖 reference markdown；driver 脚本（watch-target.sh:928；run-stage.sh:247,271,283；stage-runner.sh:393）存在真实 kill 调用面，位于语料之外；载体一致地限定「驱动参考」，此为范围边界而非矛盾，但包含性证据不覆盖驱动的可执行面。**Unit is syntactic** — 「`kill` 带非 0 信号」未声明裸 `kill <pid>`（隐式 SIGTERM）或 `pkill`/`killall` 的处理；语料当前无这些形态，故判定在现树成立，但未来若加入不一定被捕获。**Minor variances, immaterial** — 「全部参考文件」vs "every `.md` file"（今日相等 15/15）、`terminate()` vs `terminate(`、Clarifications 的 `references/` 缩写；均不改变判定或触及 HIGH。未重跑提交信息所引校验器；仅覆盖制品内容。

**派发简报哈希纠正（纠正类，已核实）**：阶段简报把修复提交记为 `a18e921ba`；该哈希实为 repair round 3 的 **wrap-up 记录**提交，E-36 修复本身是 `20b2c6e28`（两者均在本线、均在修复位）。不影响关闭判定；校验者 brief 中 FR-010 映射行号误写 :66（实为 tasks.md:65），校验者已自行纠正，无影响。

### 4.2 New Since Last Run

**无。** 修复本身未引入新 finding；A–I 全趟复检与机械对账均 0 新（含对修复引入面的专项排查：绝对「无任何」vs delta「未引入」措辞经钉死单位后两读法收敛为同一读数、语料范围「全部参考文件」= 15/15 `.md`、T013/T032 的包含性归属无重复 owner、FR-010 映射与 green 声明均一致）。

### 4.3 Carried over

F-37、C-27、C-28、F-36、G-31（均 LOW，未修复，落点经本轮复核未漂移，见主表）。F-37 为 Round 3 新记的低位项；C-27/C-28/F-36 与 G-31 分别跨 3–4 轮未处置。

## 5. Coverage Summary

- FR universe **22 / claimed 22 / uncovered 0**（[fr-uncovered] pass）；每 FR ≥2 条任务行（min 2 / max 10），**单任务行 FR 为 0**。
- 本特性条款面 **58/58** 由 green 行声明恰一次（0 duplicate / 0 missing / 0 extra，逐文件计数一致）。
- 行→映射机械核对 **0 违反**；**无孤儿任务**（未映射 5 行 = 声明豁免的 Setup/Polish 行）。
- **SC 证据元素对账**：SC-001/002/004/005/006/007/008 证据元素均有编写行；SC-003 的包含性元素现由 T013 编写（E-36 消除）。
- **零 C/H 地板（zero-finding floor）**：本轮无 C/H，按规则对覆盖映射执行抽样重读 —— 单任务行 FR 全集（0 条）+ 4 条抽样 FR（FR-009 → T012/T013/T014/T016；FR-010 → T013/T014/T016；FR-016 → T021/T022/T023/T026；FR-020 → T028/T029/T031）逐行对其内容复核：**4/4 真映射、0 缺口**（sample size 4）。
- 仓级 clause lane 为 baseline-missing：**阶段可见问题**，补救=T003 在 implement Phase 1 冻结基线（analyze 不冻结）。

## 6. Feature Linkage Summary

| 项 | 值 |
|---|---|
| Bound feature | **119 Driver Gate Batch（驱动门批）**（requirements §Related Feature；1:1，无兄弟规格） |
| Feature index | `.specify/features.md:124`：名、details 链接、spec path 与 requirements 一致；Status `Planned` |
| Feature detail | Status `Planned`；Status Tracking 含 clarify/plan/tasks 三行；Related Files 只列 `checklists/requirements.md` |
| 最新到达阶段（制品面） | checklist（`checklists/driver-gates.md`，f493e9c59）；analyze 为只读阶段、不产制品 |
| 状态判定 | `Planned` 合法保持（checklist/analyze 在 implement 前不发起迁移）；载体不对称 → **G-31（LOW，carried）** |
| 联动置信度 | **高**（ID/名称/路径一致） |

## 7. Constitution Alignment

- 宪法实测 **24 条** `### I.…XXIV.`（roster 与 plan.md 的 24 行 Constitution Check 一致，全部 Pass）。
- 本阶段独立抽查 IV（Tests Mode ON、红先行结构）、XIV（单点 owner）、XV（用户可读性）、XX（测试唯一入口 `run-tests.sh`）均无冲突。
- **无 MUST 级宪法冲突（CRITICAL=0）**。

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

`unchecked [Gap] = 5；unraised = 0；undispositioned = 0` → 合计 **0**（checklists/requirements.md 全项已勾选，无 [Gap]）。

## 10. Systemic Observations（聚类，不改变单行 severity）

1. **E-36 关闭质量好且校验确认**：Round 3 建议的「SC 证据清单 → 断言行矩阵」在修复轮得到执行 —— SC-003 的三类证据元素（段落记号断言、种子流算术、包含性断言）现各有编写行，且 T016 的读数绑定 T013 的确切断言。
2. **判定单位现活于 4 处载体**（SC-003、C-305、T013、日期化 Clarifications）：本轮一致，但未来任何变更须扇出全部活载体 —— 属维护风险观察，不构成 row。
3. **包含性语料是范围边界而非矛盾**（校验者边界）：references/ 之外的驱动脚本确有 kill 调用；SC-003 明说「驱动参考」，文档类证据类别已在 Clarifications 裁决 —— 后续版本可考虑在 SC-003 显式写出「可执行面不在本包含性之内」以防读者误读。
4. **单位示例未列裸 kill/pkill/killall**（校验者边界）：类别短语「发信号形态调用」语义上已覆盖；实现 T013 时建议按其类别实现（含裸 `kill <pid>` 与 pkill/killall），当前语料无此形态、判定成立。
5. **Carried LOW 已跨 3–4 轮**：F-37 建议并入 implement 的 T012 修复；C-27/C-28/F-36 并入 implement 早期修复；G-31 并入 tasks/checklist wrap-up 或下一次 sanitize/status pass。
6. **F-31 维持否决**（同 Round 3）：GATE-1/T033 的 `final-failed.txt` 写者作用域仍属工艺建议，不重升 finding。

## 11. Metrics

| 指标 | 值 |
|---|---|
| Total Reqs | 22 FR / 8 SC / 4 shared strings |
| Tasks | 36（7 phases；全部 `- [ ]`） |
| Coverage %（FR→task） | **100%**（22/22；min 2 / max 10） |
| Feature Linkage % | 119 绑定高置信（索引/详情一致） |
| Findings（本轮主表） | 5 行：**CRITICAL 0 / HIGH 0 / MEDIUM 0 / LOW 5（全部 carried，0 新）** |
| Resolved | 1（E-36，Round 3 唯一 HIGH；validator confirm） |
| Ambiguity / Duplication / Inconsistency | B 0 / A 0 / F 0 新（F-37/F-36 carried）/ C 0 新（C-27/C-28 carried）/ E 0 / G 0 新（G-31 carried） |
| Validation | 法定 C/H 波 sent 0（无 C/H）；附加 E-36 关闭校验 sent 1 · confirm 1 · downgrade 0 · reject 0（降级率 0%） |
| Deterministic | 七项读数全绿（覆盖基线缺失为已知实现期职责） |

## 12. Next Actions & Remediation

- **无 CRITICAL/HIGH**：analyze 门通过，可进入 `/speckit.implement`。
- **Implement 入口**：Phase 1 先按 T003 冻结 `coverage-baseline.txt`（本报告的 stage-visible 项）；T013 的扫描器按 SC-003 钉死单位实现（建议覆盖裸 `kill <pid>`（隐式 SIGTERM）与 pkill/killall 的类别形态）。
- **LOW（建议，不阻断）**：F-37 → T012 字段枚举改子句引用或补齐 `events_since_verdict`；C-27 → C-405 写明 `<n>` 指代与校验；C-28 → C-306/C-309 写明 host-no-subagent 路径的读数行或其无行；F-36 → 追溯表补 C-313 并处理物理顺序；G-31 → 索引补 tasks、详情 Related Files 补 driver-gates 清单。
- **修复入口**：requirements/plan/tasks 的既有命令；apply 不属于本技能。

## 13. 并发读数、派发形态与只读证明

- **Class**：concurrent-by-default（skill 执行体）；按派发简报执行**全量域复检**（无增量豁免）：touched-loci = 全域；reused = 无；carried 处置 = deferred with reason（§4.3）。
- **检测**：本会话单趟全量读取（同作者条件未触发——制品由更早阶段与修复轮代理在不同会话产出）。
- **校验波**：external process form — `qodercli` 子进程经 `dispatch.sh`（只读 allowlist + `--no-session-persistence`）；requested=1 · effective=1；检测者与验证者不相交。
- **只读证明**：检测波前后与校验波前后 `git status --porcelain` 均 **0 行**（校验者独立复核工作树干净、`20b2c6e28` 后无 spec 制品改动）。

**制品哈希（本轮复检读取面，sha256）**：requirements `9acb60e5…`；plan `ed880fa4…`；tasks `01233f62…`；data-model `7b82a2da…`；quickstart `df08d7e6…`；feature-ref `f99a5d8d…`；contracts（按文件名序）`61d9eea5…` / `5629c0f3…` / `f4a9d8ee…` / `a3d35365…` / `58807ca7…` / `a304112b…`；checklists `42400ac8…` / `84f1f043…`（完整值见本会话读数）。

---

## Wrap-up 记账（完成哨兵前）

1. **Run Determination** — 已执行：`.specify/session/20261207T091419Z-run-determination-skill-analyze-artifacts-r20261207t091408z.md`；四量口径如实：token 消耗 / 耗时 / 制品正确性 / 满意度均 `not_evaluated`（来源不可得或待下一回合），`trigger_feedback=false`。
2. **Exec Quant** — 已执行：`.specify/exec-quant/records/20261207T091422024998Z-94cc7c21.json`。
3. **Feedback Record** — 已执行（`--feature 119-driver-gate-batch`）：`.specify/feedback/20261207T091434Z-skill-analyze-artifacts.md`；阈值提示 `should_prompt=true`（累计 684 / 阈值 10）。**非阻断通知（三选一，不暂停等待；沉默视为本次跳过）**：① 让 `/speckit.feedback` 无参裁决（本框架仓就地消化；需要投递包时显式 `/speckit.feedback package`，代理绝不自行发送）；② 本次跳过；③ 停止提示（提高阈值）。
4. **Token reflection** — 6 条优化点已入 feedback（1 条 token-efficiency：全量单趟 + 有界校验、计数不可得不编造；5 条 process：证据元素矩阵、可执行面边界注记、载体扇出、carried LOW 回收、T013 类别扫描建议）。
5. **Docs Sync Eval** — **无需记录**（只读分析；无用户可见能力、行为、结构或约定变化）。
6. **Close-out** — 收据：`.specify/retention/closeout/20261207T091451Z-r20261207T091408Z-119-analyze4.md`；报告 + 3 条 wrap-up 记录 + 收据按阶段指令提交为一个 commit `chore(119-driver-gate-batch): analyze round 4 records and report`；不 push。

**异常与就地纠正（fast-fail）**：未发现需上送的异常。两处纠正类偏差已在 §4.1 披露：阶段简报的修复提交哈希（实为 wrap-up 提交，修复为 `20b2c6e28`）与校验者 brief 的 FR-010 行号笔误（实为 tasks.md:65）。派发简报的预期「E-36 已关闭全部 CRITICAL/HIGH」经全量复检与独立校验确认成立。

ANALYZE-DONE