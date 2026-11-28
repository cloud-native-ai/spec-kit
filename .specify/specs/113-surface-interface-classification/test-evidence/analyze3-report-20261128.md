# /speckit.analyze — Feature 113 · 全量复检（attempt 3）

**Stage**: analyze（只读变体）· **Branch**: `113-surface-interface-classification` · **Entry**: `6feebaa4b`
**Authority**: `.specify/specs/113-surface-interface-classification/requirements.md`（18 FR / 6 SC / A-01…A-09 / 3 clarify rulings）
**Previous reports**: `test-evidence/analyze-report-20261128.md`（round 1）、`test-evidence/analyze2-report-20261128.md`（round 2）
**Read-only**: 未修改任何规格制品；验证波前后 `git status --porcelain` 均为 0 行。落盘仅 Wrap-up 三步记账（§12）与 `.specify/.tmp/` 内的被忽略临时简报/日志。

## 1. 复检方式（全量重跑，无增量豁免）

- **同作者门不触发**：被分析制品由更早执行体（clarify/plan/tasks/checklist）与 repair-1/2/3 写入，均早于本会话；repair-3 仅改 `requirements.md:109` 与 `plan.md:52`（1 行各一），`tasks.md` 零改动（sha256 `d997eb97…` 与 round 2 相同）。
- **全量域逐文件重读**：requirements（211 行）、plan（225 行）、research（163）、data-model（225）、contracts ×6（244）、quickstart（172）、feature-ref（99）、tasks（417）、checklists ×2（118）、features.md 行 113、Feature 113 详情、constitution（23 原则）——无复用豁免。
- **并发评估（subagent-definitions 义务）**：class = `concurrent-by-default`（skill）；carrier = fork（`create-team/scripts/dispatch.sh` → `qodercli -p --tools Read Grep Glob Bash --no-session-persistence`，非宿主内建子代理）；partition = 2 个独立只读关闭复核单元。**读数：requested=2 · effective=2**（两单元并行启动、各自 exit=0；无串行理由）。

## 2. 确定性门（全部全量重跑）

| 门 | 结果 |
|---|---|
| `check-prerequisites.sh --json` | REQUIREMENTS_DIR 解析；MODE=C；WRITABLE=true；6 类文档齐备 |
| `validate-requirements.py` | `status: ok`；0 error / 0 warning（211 行 / 24 definition rows / 4 shared strings） |
| `validate-tasks.py` | PASS；0 error / 0 warning |
| `pre-analyze-check.py --stage plan` | `decision=pass`；errors=0；advisories=98（基线 97 + 1 条预期内 planned-path：SC-002 Source 点名待建测试文件）；waived=0 |
| `pre-analyze-check.py --stage tasks` | 同上 `decision=pass`；0 / 98 / 0 |
| `account-clause-coverage.py` | `status: ok`；0 error / 1 warning（既有全局 `clause-unparsable` 111，非本特性）；FR 18/18；claimed 62；基线外 0 |
| `validate-decision-tensions.py --spec` | `status: ok`；六标签全 pass；0 record（N/A 带四类理由）；0/0 |
| `sync-mirrors.py --check` | rc 0；`shared/ == .specify/shared/` 133 files byte-identical；三条 projected 对 ok |
| `regen-command-copies.py --check` | rc 0 |
| `flow-class-check.py --action check` | 94 units / 0 findings；ledger 94 = inventory 94；gaps 0 |
| `scan-confirmation-gates.py --summary` | 30 blocking（destructive 22 / governance_kept 7 / reversible 1）；violations 0（与基线一致） |
| **pin 编写归属机械扫描**（62 条款全扫） | 62 条款行、0 重复；51 个带测试名 pin：**49 有编写行或仓库已存在；2 缺口 → C-05（C-502/C-503）** |
| 表面与计数实测 | 33 命令 / 61 技能（18 external + 43 internal）；命令标记 0；文档 31（缺 `measure`/`status`，PA9 已披露）；§1.5 等价性 `skills=61 divergences=0`（old 18 = new 18）；49 任务行、0 重复 ID；占位符 0 |
| `[green:]` 结构 | T014 20 / T015 8 / T033 12 / T038 7 / T049 15 = 62；测试编写行无 `[green:]` |

## 3. 复检结论（Resolved / New / carried-over）

### 3.1 Resolved Since Last Run（round 2 → round 3：1 项 HIGH 关闭）

| ID | 关闭证据（制品 + 位置） | 独立验证 |
|----|--------------------------|----------|
| I-11（HIGH：US5 AS2「人读面抽查」与 SC-002 机器化判定相斥） | `requirements.md:109` US5 验收场景 2 已改写为「再次运行分类检查与 SC-002 的两腿机器判定（声明守卫 + humanize 夹具）」，「抽查」消失；`plan.md:52` Principle IV 证据补齐（US5 AS2 完成腿机器执行，quickstart S-2/S-4/S-5/S-8 承接）；`tasks.md` 零改动（T033/T046/T047 本即机器腿）。活链检索：`抽查/抽样/spot-check` 仅存于 A-09 裁定说明（`:33`）、SC-002 排除性表述（`:173`/`:182`）与 dated 清单 CHK029 | **confirm**（validator V-I11） |

### 3.2 既往关闭在本轮全量复检中复证

- **C-01（HIGH）**：`tasks.md:202` T005 编写清单含 `test_finding_kinds_closed`；`:106` 分区表 pin 同归 T014；T014 保持只读运行。机械扫描：该文件全部 pin 名与 T005 清单集合相等。**复证成立**（round 2 已 confirm，loci 未变）。
- **C-02（HIGH）**：`tasks.md:307` T039 编写清单含 `test_internal_docs_presentation`；`:134` pin 归 T049；T039 位于 T038 之后、T040–T042（均 `[blockedBy: T039]`）之前。机械扫描：该声明测试文件 12 个 pin 全部有编写归属。**复证成立**。
- **C-03（HIGH）核心**：`requirements.md:173`/`:182`/`:33` 两腿纯机器判定 + Source 点名可执行测试路径；`feature-ref.md:71` 同步；C-305/C-307 pin 为机器形态。**独立验证器 confirm**（V-C03）。
- **round-1 五项 MEDIUM（已落地复核）**：C-04 → `tasks.md:213` T016 含 `specify init` 下游再初始化路径（C-508）；U-01 → `requirements.md:135` FR-008 `none` 分支；U-02 → `:139` FR-012 批准载体 + `feature-ref.md:84`；I-01 → `data-model.md` E-5 仅保留「同一文件键出现两次」；I-02 → `requirements.md:149` Key Entities 回写。**全部成立**。

### 3.3 New Since Last Run

**无。** 本轮全量检测未产生任何新 finding（1 项 MEDIUM 与 10 项 LOW 均为既有项 carried-over）。

### 3.4 Carried-over（1 MEDIUM + 10 LOW，全部有处置）

| ID | Category | propagation_surface | Severity | Location(s) | Summary | Recommendation |
|----|----------|---------------------|----------|-------------|---------|----------------|
| C-05 | Coverage gap（证据映射） | tasks T015 验证 → DoD-3/GATE-3 条款绿点 | MEDIUM | `contracts/marker-migration.contract.md:25–26`；`tasks.md:137–138`、`:208`（T011）、`:212`（T015） | C-502 pin `test_script_interface_contract.py::test_1_5_path_only` 与 C-503 pin `::test_emit_rule_without_marker_limb` 在仓库不存在且无任何编写行命名（T011 只描述语义更新）；行为覆盖存在、pin 名为虚构 | 二选一：T011 清单命名这两支测试，或把分区表 pin 改为 T011 实际更新的既有测试名（延续 round-2 处置建议） |
| I-09 | Inconsistency（引用漂移） | none | LOW | `plan.md:5`、`research.md:5`、`tasks.md:7`、`feature-ref.md:5`；dated `checklists` CHK037、`checklists/requirements.md:29` | A-09 新增后 6 处仍写「A-01…A-08」 | 更新 4 份活制品（或改派生/开区间表述）；dated 清单可留档 |
| I-10 | Coverage gap（记录回声） | 批次证据 → SC-005/FR-012 | LOW | `requirements.md:139`（FR-012）、`feature-ref.md:84`；`tasks.md:213`（T016）、`:313`（T045） | FR-012 要求批准载体记入批次证据；T016/T045 内容清单未点名该字段 | T016/T045 内容清单加「批准载体」一项 |
| I-03 | Inconsistency（消费者集合描述漂移） | none | LOW | `requirements.md:129`（FR-002） | 需求只点名 `script-interface-check.py`；T010/T021 承接的 `script_interface_cli.py:139` 与 glossary 活指针未在需求描述内 | implement 阶段按 tasks 已有承接执行；需求文字可回写 |
| I-04 | Inconsistency（计数） | tasks T047 → quickstart 执行记录 | LOW | `tasks.md:315`（「four executed / four disclaimed」）、`:400`（「四个验证行」列五行）；`quickstart.md` S-1/S-7/S-8 | 与 quickstart 实际 3 执行 / 5+ disclaimed 不一致；同项双处 | 改写计数或改为不枚举 |
| I-05 | Traceability（表完整性） | none | LOW | `requirements.md:192–195`（Shared Strings） | FR-002 正文引用 STR-003/004，Consumed by 列未列 FR-002 | 补列或改为派生表述 |
| I-06 | Inconsistency（强度差） | none | LOW | `requirements.md:137`（FR-010）vs `contracts/human-facing-response.contract.md:22`（C-312） | FR-010「不派发新的执行体」vs C-312「零派发」——设计更严，非互斥 | 措辞对齐为「零派发」 |
| I-07 | Duplication（双计） | none | LOW | `feature-ref.md:91–92`（§7 B1 31 docs + B2 humanize 行） | humanize 文档行在 B1/B2 双计 | 归一处并注明 |
| I-08 | Traceability（dated 记录） | none | LOW | `test-evidence/checklist-stage-2026-11-28.md` Detector A landing 列 12/19 行引用错误 | dated 证据记录的行号引用错误 | 留档；后续同类记录注意行号 |
| A-01 | Accuracy（时点读数） | none | LOW | `requirements.md:19`（Overview「31+/60+」） | 未标注为时点读数的数量表述 | 标注 dated 或改派生表述 |
| F-01 | Accuracy（陈旧计数） | none | LOW | `.specify/features.md:122`（plan advisory 记 41）、`.specify/features/113-surface-interface-classification.md:23`（同记 41） | 实际 plan 阶段 48 advisories；本轮全量为 98 | 更新为实测值或标注时点 |

**处置**：C-05 建议在 implement 期间顺势对齐（不阻塞）；10 项 LOW 维持 analyze 历次记录中的 implement 阶段处置，均为记录/措辞卫生，不改变执行顺序。

## 4. 独立验证波（fresh-context 只读）

**载具与完整性**：fork 子进程（`dispatch.sh`），每单元一进程、互不可见、`--no-session-persistence`；写工具不在 allowlist。2 单元并行：13 轮 / 146 s 与 10 轮 / 99.6 s，均 exit=0；波后 `git status --porcelain` 0 行。

**指标**：发送 2 · confirm 2 · reject 0 · downgrade 0 → **降级率 0%**。

**V-I11（I-11 关闭）— confirm**
> **evidence_supported**：`requirements.md:109` 已改为「再次运行分类检查与 SC-002 的两腿机器判定（声明守卫 + humanize 夹具）」，「抽查」消失；`git show 6feebaa4b` 确认该行改写且提交仅动 `requirements.md:109`、`plan.md:52` 与 repair-3 记录（`tasks.md` 未动）。`requirements.md:173` SC-002 明写两腿机器断言；`:182` Source 点名声明守卫测试与 `test_humanize_session_summary.py`；`:33` A-09 记录裁定且指针存在。`plan.md:52` Principle IV 证据覆盖 US5 AS2，quickstart S-2/S-4/S-5/S-8 载体存在。`tasks.md:263/:264` T027/T028 编写测试；`:272` T033 运行；`:314` T046 完成判据；`:315` T047 执行 S-1…S-8；`:316/:317` T048/T049 记录。`feature-ref.md:71` 同步。活链无 `抽查`；残余 `抽样` 均为排除性表述，旧措辞仅存于 dated analyze/repair 记录。repair-3 四门捕获均绿。
> **evidence_not_supported**：尚无已执行的机器证据（测试文件、fixture、checker 与 owner 页均未创建，任务全开、DoD Status pending），「机器可执行」是设计/计划属性而非已观察运行。通用声明「活链任何处」对 dated 清单 CHK029（`checklists/surface-interface-2026-11-28.md:51`，仍 `[ ]`）为例外——它是 dated 评审问题、已被处置为 covered-by SC-002/A-09，不恢复人工抽查义务。`plan.md:52` 是前向映射而非已捕获执行（S-2/S-4/S-5/S-8 为 disclaimed）。完成行分裂：T046 跑分类检查与声明/文档守卫，不含 humanize 夹具腿；该腿由 T033/T047/T048 执行、T049 记录。SC-002 第一腿判声明块而非运行时默认输出（A-09 裁定）。未观察到本特性的 checker 或测试实际运行。

**V-C03（C-03 核心）— confirm**
> **evidence_supported**：`requirements.md:33`（A-09）记录两腿机器判定裁定；`:173` SC-002 明写「纯机器可判」与「不含人工抽样判定」；`:182` Source 点名 `test_no_bare_usage_default` 等与 `test_humanize_session_summary.py`。`tasks.md:263` T027 编写声明守卫测试；`:264` T028 编写 humanize 测试；`:272` T033 为带 `[green: …#C-305]`…的验证行；`:118` 映射 C-305 → `test_no_bare_usage_default` → T033，与契约 `:32` 一致。`feature-ref.md:71` 同步。守卫的清单派生机制由 `contracts/human-facing-response.contract.md:43` 与 `research.md:113` 确立。此前的通用声明残余（I-11）已由 `repair-3-20261128.md:12,18-19` 修复，`requirements.md:109` 现引用两腿；活链 `抽样/抽查` 仅余排除性表述与 dated 记录。
> **evidence_not_supported**：测试文件与 checker/owner 页尚不存在，T027/T028/T033 均 `[ ]`——pin 路径是计划节点而非当前可运行测试；pre-analyze 将其计为 planned-path advisory。「完全机器可判」只在声明层成立，不是对运行时输出的观测（SC-002 度量声明文本；humanize 之外的运行时无参证据不存在）。「运行时清单派生」是设计契约而非已观察能力（checker 未实现）。T033 的 `[green:]` 是开放任务上的结构声明，无运行记录。仅凭所引位置不足以建立「全规格无人工抽样」——该结论另依赖 `requirements.md:109`；dated CHK029 仍带修复前「抽样」措辞，已处置为 dated record。范围说明：未观察到两腿的任何执行验证，关闭成立于规格/任务规划层。

## 5. 覆盖摘要

| 维度 | 总数 | 覆盖 | 备注 |
|------|------|------|------|
| FR | 18 | 18 / 18（100%） | 每条至少一个实现行；无 FR 仅靠单行（最少 2 行：FR-006/FR-013 = T028 + T033） |
| SC | 6 | 6 / 6 映射 | SC-002/SC-003 为 `final` 路径，机器判定 |
| 契约条款 | 62 | 62 认领 / **60 个 pin 名可得** | 缺口 C-502/C-503 → C-05 |
| 任务 | 49 | 49 行，0 重复 ID；44 FR 标签行 + 5 验证行 | `[green:]` 分区 20/8/12/7/15 = 62 |
| 检查清单 | 39 | 6 成立 / 33 开放（33/33 已处置） | 见 §7 |

**零 C/H 抽样复核（zero-finding floor）**：无 FR 的覆盖依赖单一任务行（最小 2 行）；抽取 FR-010（T028/T031/T032/T033/T047）、FR-015（T020/T039–T042/T049）、FR-017（T006/T024/T025）、SC-001（T023/T025/T026/T046）、SC-004（T034–T038/T047）、SC-006（T006/T017/T019/T022/T045/T046/T049）共 6 项逐行复读——实现行与验证/绿点行均存在且可执行。样本 6 / 6 无异常。

## 6. 宪法一致性

实读 23 条原则。**无 CRITICAL，无 Fail/Partial**。Principle IV（Test-First）：tests mode ON，红先行按契约命名；US5 AS2 现为机器腿并获独立验证。Principle VII（Workflow Gates）：状态维持 `Planned`，无回退。Principle XIV（One Source of Truth）：所有者页/标记载体分工为指针形态；I-09 是引用漂移而非第二所有者。Principle XXI（Script Interface）：新检查器经共享 guard 提供 `-h/--help/--version`、拒绝未声明选项、只读（C-201/C-207），未新增第二检查器。Principle XVI（Fast Fail）：冲突具名不静默择一；本轮异常行见 §13。

## 7. 检查清单问责（H 关卡）

`checklists/surface-interface-2026-11-28.md`：39 项，6 成立、33 开放；`checklists/requirements.md` 无未勾选项。
**计数：unchecked = 33，unraised = 0，undispositioned = 0**（33 行逐项处置）：

```
CHK002 disposition: covered-by contracts/surface-classification.contract.md#C-111 + contracts/rollout-zero-regression.contract.md#C-604
CHK003 disposition: covered-by contracts/surface-interface-checker.contract.md#C-203
CHK004 disposition: covered-by contracts/surface-interface-checker.contract.md#C-204
CHK005 disposition: covered-by contracts/surface-classification.contract.md#C-101 + contracts/surface-interface-checker.contract.md#C-205
CHK006 disposition: covered-by contracts/machine-facing-contract.contract.md#C-404
CHK007 disposition: covered-by requirements.md §FR-008 (none 分支)
CHK008 disposition: covered-by tasks.md T016 + contracts/marker-migration.contract.md#C-508
CHK009 disposition: covered-by contracts/rollout-zero-regression.contract.md#C-601
CHK010 disposition: covered-by contracts/marker-migration.contract.md#C-503 + #C-506
CHK011 disposition: covered-by requirements.md §Key Entities
CHK012 disposition: covered-by contracts/human-facing-response.contract.md#C-307 + contracts/rollout-zero-regression.contract.md#C-604
CHK014 disposition: covered-by plan.md § Plan Assumptions PA6 + research.md M-003
CHK015 disposition: covered-by contracts/rollout-zero-regression.contract.md#C-604 + tasks.md T046/T049
CHK016 disposition: covered-by contracts/machine-facing-contract.contract.md#C-407
CHK017 disposition: covered-by contracts/human-facing-response.contract.md#C-301 + #C-310
CHK018 disposition: covered-by contracts/human-facing-response.contract.md#C-301 + #C-302
CHK019 disposition: covered-by contracts/human-facing-response.contract.md#C-303 + data-model.md §2 E-11
CHK020 disposition: covered-by requirements.md §SC-002 + §A-09
CHK021 disposition: covered-by contracts/machine-facing-contract.contract.md#C-402
CHK023 disposition: covered-by requirements.md §FR-012 + feature-ref.md §6
CHK024 disposition: covered-by contracts/human-facing-response.contract.md#C-311 + #C-312
CHK026 disposition: covered-by contracts/surface-classification.contract.md#C-109 + #C-110 + #C-111 + #C-112 + contracts/human-facing-response.contract.md#C-309
CHK027 disposition: raised-as-finding I-05
CHK029 disposition: covered-by requirements.md §SC-002 + §A-09（item 文本为 dated 记录）
CHK030 disposition: covered-by contracts/machine-facing-contract.contract.md#C-401 + #C-409
CHK031 disposition: covered-by tests/contract/test_surface_interface_contract.py::test_vocabulary_closed_and_equivalence_once + tasks.md T017/T022
CHK032 disposition: covered-by tasks.md T002 + T044
CHK033 disposition: covered-by research.md M-021/EP-006 + tests/contract/test_migration_distribution.py + flow-class 94-unit ledger
CHK034 disposition: covered-by contracts/surface-interface-checker.contract.md#C-204 + data-model.md §2 E-10
CHK035 disposition: covered-by contracts/machine-facing-contract.contract.md#C-407 + #C-401 + requirements.md §FR-008
CHK036 disposition: raised-as-finding A-01
CHK038 disposition: raised-as-finding I-03
CHK039 disposition: covered-by plan.md § Execution Premises EP-001…EP-011
```

## 8. Feature Linkage

索引行 `.specify/features.md:122`（Status `Planned`，Last Updated 2026-11-28）与详情 `.specify/features/113-surface-interface-classification.md`（Status `Planned`，Latest Review 最新 = checklist 2026-11-28）一致；实际到达的最新生命周期阶段为 checklist（analyze 不推进状态、不承担 register 更新义务）。F-01（plan advisory 41 vs 48，详情同记）仍在，按 LOW 处置。无 CRITICAL。

## 9. 系统性观察（不抬高单行严重级）

1. **repair 同步面仍是复发模式**：I-11 本身是 C-03 修复的残余；本轮修复已覆盖其同步面（US5 AS2 + plan:52），但 I-09（A-01…A-08 共 6 处）与 I-10（批准载体回声）说明「被改条款在所有制品中的引用」仍靠人工记忆，宜程序化导出。
2. **绿点 pin 的编写完备性仍是机械盲区**：C-05 与 round-1 C-01/C-02 同根因；建议把「分区表 pin 名 ⊆ 编写行清单 ∪ 既有测试」升为 validate-tasks 或独立确定性门。
3. **近义残留已收敛**：`抽查` 在活链消失，仅 A-09 说明与 dated 清单保留；近义词集（抽查/抽样/spot-check）建议保留在 analyze 标准检测面。
4. **检查清单问责健康**：33 项全部处置、7 个 `[Gap]` 无遗漏；本轮 5 项处置升级为 covered-by，反映修复已落到需求层。

## 10. 指标

- Total Reqs：18 FR + 6 SC + 4 STR；Tasks：49；契约条款：62；检查清单：39。
- 覆盖：FR 100%（18/18）；SC 映射 100%（6/6）；条款认领 62/62；pin 名可得 60/62（96.8%）；清单处置 100%（33/33）。
- 本轮发现：Critical 0；**开放 High 0**（I-11 resolved）；Medium 1（C-05）；Low 10（carried-over）。
- 验证：发送 2 / confirm 2 / reject 0 / downgrade 0（降级率 0%）。
- **CRITICAL/HIGH 计数：全量复检结束时 0 CRITICAL、0 开放 HIGH；1 项 HIGH（I-11）本轮关闭；3 项既往 HIGH（C-01/C-02/C-03）关闭复证成立。**

## 11. 结论与下一步

**结论：READY** —— 上一轮唯一开放的 HIGH（I-11）已实质关闭并经独立验证 confirm；既往 3 项 HIGH 与 5 项 MEDIUM 的关闭在本轮全量复检中复证成立；本轮未发现任何新 CRITICAL/HIGH。开放项仅为 1 项 MEDIUM（C-05，pin 名对齐）与 10 项 LOW（记录/措辞卫生，deferred）。

- **建议（不阻塞 implement）**：C-05 —— 在 T011 清单命名 `test_1_5_path_only` / `test_emit_rule_without_marker_limb`，或把分区表 pin 改为 T011 实际更新的既有测试名（二选一）。
- LOW 10 项维持 implement 阶段处置。
- 全量重跑协议已满足（本轮未复用任何未触达域）；无进一步 analyze 强制轮次。

## 12. Wrap-up 记账（只读变体唯一写面）

- **Run Determination**：`.specify/session/20261128T032902Z-run-determination-speckit-analyze-r20261128t032902z-113-anal.md` —— token `not_evaluated`(source_unavailable) / elapsed **`improved`**（608,000 ms，外钟：state-spine dispatch 03:18:54Z → wrap-up 03:29:02Z，含载具开销；基线 1,014,000 ms）/ artifact `not_evaluated`(no_declared_checks) / satisfaction `pending_next_turn`；`trigger_feedback=false`；settle 上一轮 `r20261128T031425Z-113-analyze2` → `not_evaluated`（该引擎动作更新了上一轮记录文件的 settle 字段，属记账）。
- **Exec Quant**：`.specify/exec-quant/records/20261128T032913567778Z-a21d0395.json`。
- **Feedback**：`.specify/feedback/20261128T032913Z-speckit-analyze.md`（`--feature 113-surface-interface-classification` 已绑定；`should_prompt=true`，累计 653 / 阈值 10）。
- **阈值提示（非阻塞，单行）**：本地反馈条目已达提示阈值——可在任意时刻运行 `/speckit.feedback`（无参数）由它判断去向并路由；忽略即视为本次跳过，不产生任何自动外传。
- **Token 反思（`token-efficiency` 标记）**：本轮为协议要求的全量重跑，采用「全量逐文件读取 + 程序化 pin 归属/近义残留/计数扫描 + 2 单元并行关闭复核」，未做无关重跑；可避免消耗主要是验证器 JSONL 取证体积（1.2 MB，属外置载具日志，未进入主上下文）。
- **Close-out**：本阶段只读、按派发契约不提交不 push，故不执行 close-out 提交；上述三份记账文件为本轮唯一落盘（另有 1 份上一轮记录的 settle 字段更新），留待后续写阶段收口。

## 13. 异常与在途纠正披露

```
未发现异常
```

- 无在途纠正；未修改任何规格制品。
- 验证器的 `evidence_not_supported` 边界（无已执行测试、声明层判定、完成行分裂）均为实现前状态的边界陈述，不构成新 finding；已在 §4 原样保留。
- 唯一在检查中被复核的 dated 残留：`checklists/surface-interface-2026-11-28.md:51`（CHK029）仍带修复前「抽样」措辞，已按 dated 记录处置为 covered-by SC-002/A-09（§7），不恢复人工抽查义务。

ANALYZE-DONE