# /speckit.analyze — Feature 113 Surface Interface Classification · 增量复检（attempt 2）

**Stage**: analyze（只读变体）· **Branch**: `113-surface-interface-classification` · **Entry**: `831afda13`
**Authority**: `.specify/specs/113-surface-interface-classification/requirements.md`（18 FR / 6 SC / A-01…A-09 / 3 clarify rulings）
**Previous report**: `test-evidence/analyze-report-20261128.md`（3 HIGH / 5 MEDIUM / 8 LOW）
**Read-only**: 未修改任何制品、未提交、未 push；验证波前后 `git status --porcelain` 均为 0 行。唯一落盘 = Wrap-up 记账（见 §12）。

## 1. 复检方式（增量复检协议）

**同作者门不触发**：被分析制品由更早执行体（clarify/plan/tasks/checklist）与修复轮执行体写入，均早于本会话；修复本体经 `af8aaab44` 提交、复核记录 `831afda13`。

**被修复触达的 loci（定向回归范围）**：
- `requirements.md`（sha256 `ce128f28…`）：A-09 (:33)、FR-008 (:135)、FR-012 (:139)、Key Entities (:149)、SC-002 (:173)、SC-005 (:176)、SC-002 Source (:182)。
- `data-model.md`（`e1c78ab5…`）：E-5 `duplicate-classification` 触发词 (:89)。
- `feature-ref.md`（`79384c67…`）：§5 SC-002 (:71)、§6 批准载体 (:84)。
- `tasks.md`（`d997eb97…`）：T005 (:202)、T016 (:213)、T039 (:307)、§修复记录 (:406–417)。

**一跳邻域（被修复 FR/条款所引用的节）**：契约 C-203(:13,:28)/C-205(:15)/C-208(:18)/C-305(:15,:32)/C-307(:17,:34)/C-403(:13)/C-405/C-409(:19,:34)/C-502(:25)/C-503(:26)/C-508(:18,:31)；DoD-5/7、GATE-4；US5 验收场景 (:109)；quickstart S-4/S-5；plan.md:5/:52、research.md:5、两份 checklist。

**复用域（声明式复用，path + sha256）**：plan.md `aa21c2aa…` · research.md `ac0684b1…` · quickstart.md `ab754d19…` · contracts ×6（human-facing `7653678b…` / machine-facing `aafd490f…` / marker-migration `3156866e…` / rollout-zero-regression `5e7dc535…` / surface-classification `de4d9cac…` / surface-interface-checker `adaa4891…`）· checklists ×2（`3f92e1c0…` / `0ab78281…`）· features.md `b63667e3…` · features/113 `b6cddf29…` · coverage-baseline `5d428adb…`。以上文件在本轮修复中零改动；其结论按上一轮复用，仅做被触达 loci 的定向交叉验证。

**并发评估（subagent-definitions 义务）**：class = `concurrent-by-default`（skill；must-concurrent）；carrier = 子进程只读 CLI 载具 `create-team/scripts/dispatch.sh`（`qodercli -p --tools Read Grep Glob Bash --no-session-persistence`，非宿主内建子代理、非会话 API）；partition = 3 个独立只读关闭复核单元。**读数：requested=3 · effective=2 · effective_reason=首轮启动的 shell 组合缺陷使 c02/c03 变量作用域丢失并立即失败（在途纠正，见 §13），c01 先单独完成，c02+c03 重派后重叠运行 → 最大重叠 2**。追加第 4 个单元（新发现 I-11）为第二小波（单单元）。

## 2. 确定性门（全部全量重跑）

| 门 | 结果 |
|---|---|
| `check-prerequisites.sh --json` | REQUIREMENTS_DIR 解析成功；MODE=C；8 类文档齐备 |
| `account-clause-coverage.py` | `status: ok`；0 error / 1 warning（既有 `clause-unparsable` 111，全局、非本特性）；FR universe 18 / claimed 18 / uncovered 0；claimed 62；基线外 0 |
| `validate-decision-tensions.py --spec …` | 0 error / 0 warning（N/A 形式带理由，被接受） |
| `validate-tasks.py` | PASS — 0 error / 0 warning |
| `pre-analyze-check.py --stage plan` | `decision=pass`；errors=0；advisories=98（基线 97 + 1 条预期内 planned-path：SC-002 Source 点名待建测试文件）；waived=0 |
| `pre-analyze-check.py --stage tasks` | 同上 `decision=pass`；0/98；waived=0 |
| `sync-mirrors.py --check` | rc 0（`shared/ == .specify/shared/`，133 files byte-identical） |
| `regen-command-copies.py --check` | rc 0（全部每工具副本一致） |
| `flow-class-check.py --action check` | 94 units / 0 findings（ledger 94 = inventory 94，gaps 0） |
| 占位符扫描（TODO/TKTK/???） | 无命中 |
| **pin 编写归属机械扫描**（本轮新增的确定性复核，覆盖 C-01/C-02 根因类） | 62 条款行 / 51 个带测试名的 pin 全部核对：**49 个有编写行命名或仓库已存在；2 个缺口 → C-05（见 §4）**；上一轮的 C-203、C-409 两处缺口已确认闭合 |

## 3. 复检结论（Resolved / New / carried-over）

### 3.1 Resolved Since Last Run（3 HIGH 全部实质关闭；2 项经独立验证 confirm，1 项核心成立、通用声明被 reject 并转出新发现）

| ID | 关闭证据（制品 + 位置） | 独立验证 |
|----|--------------------------|----------|
| C-01（HIGH，`test_finding_kinds_closed` 无编写行） | `tasks.md:202` T005 清单含该测试名；`tasks.md:106` 绿点仍 T014；T014(:211) 保持只读运行；契约 pin `surface-interface-checker.contract.md:28`。机械复核：该测试文件的 15 个 pin 与 T005 的 15 个名字集合完全相等 | **confirm** |
| C-02（HIGH，`test_internal_docs_presentation` 无编写行） | `tasks.md:307` T039 编写两支 docs 守卫；T039 位于 T038(:293) 之后、T040–T042(:308–310) 之前；绿点 T049(:317)；契约 pin `machine-facing-contract.contract.md:34`。机械复核：该声明测试文件的 12 个 pin 全部有编写归属（T027×7 / T034×3 / T039×2） | **confirm** |
| C-03（HIGH，SC-002 抽样腿无协议） | 选项②落地：`requirements.md:173` SC-002 改为两腿机器断言（声明守卫 + humanize 夹具），`:182` Source 同步、`:33` A-09 记录裁定；`feature-ref.md:71` 同步；C-305/C-307(:15/:17，pin :32/:34) 本即机器形态；DoD-5/GATE-4 仍可满足 | **核心 confirm / 通用声明 reject** → 残余提取为 **I-11**（§4） |

### 3.2 New Since Last Run（4 项：1 HIGH / 1 MEDIUM / 2 LOW）

| ID | Category | propagation_surface | Severity | Location(s) | Summary | Recommendation |
|----|----------|---------------------|----------|-------------|---------|----------------|
| I-11 | Inconsistency（跨条款相斥） | US5 完成验证 → 宪法 IV「验收场景自动化为测试」/ DoD-7 验收 | **HIGH（validated: confirm）** | `requirements.md:109`（US5 场景 2）、`:173`/`:182`（SC-002）、`:33`（A-09）；`plan.md:52`；`tasks.md` T033/T046/T047 | SC-002 判纯机器、明言「不含人工抽样判定」，而 US5 验收场景 2 仍要求「再次运行分类检查与**人读面抽查**」；「抽查」在全规格链无样本量/选择规则/判定规则，也无任务执行或记录（T033/T046 跑全量声明守卫、T047 跑 quickstart S-1…S-8，均非抽样）；宪法 IV 要求验收场景成为自动化测试，该步骤不可自动化 | 将该场景改写为机器形态（如「再次运行分类检查与人读面声明守卫」），或显式引用 SC-002 的两腿判定 |
| C-05 | Coverage gap（证据映射） | T015 验证门 → DoD-3 / GATE-3 | MEDIUM | `contracts/marker-migration.contract.md:25–26`；`tasks.md:137–138`、`:208`（T011）、`:212`（T015） | C-502 的 pin `test_script_interface_contract.py::test_1_5_path_only` 与 C-503 的 pin `::test_emit_rule_without_marker_limb` 在仓库不存在、且无任何编写行命名（T011 是唯一更新该文件的行，只描述语义更新与新增等价测试名，未命名这两支）。与 round-1 C-01/C-02 同根因类；区别：该文件的语义更新已有编写行承接（`test_c30_the_recomputation_limbs_are_published_by_the_rule` 等会被 T011 更新），属性覆盖在，pin 名为虚构 → MEDIUM | 二选一：在 T011 清单命名这两支测试（按 T005 修法），或把分区表 pin 改为 T011 实际更新的既有测试名 |
| I-09 | Inconsistency（计数漂移） | none | LOW | `plan.md:5`、`research.md:5`、`tasks.md:7`、`feature-ref.md:5`；`checklists` CHK037、`checklists/requirements.md:29` | A-09 新增后，6 处假设清单仍写「A-01…A-08」 | 更新四处活制品的清单（或改为派生/开区间表述）；两份 dated checklist 可留档 |
| I-10 | Coverage gap（记录回声） | 批次记录 → SC-005 证据 | LOW | `requirements.md:139`（FR-012）、`feature-ref.md:84`；`tasks.md:213`（T016）、`:313`（T045） | FR-012 要求批准载体「记录于 feature-ref §6 与对应批次证据」；§6 已落，但 T016/T045 的替代记录内容清单未点名批准载体（T045 的「records substitutions」仅弱蕴含） | 在 T016/T045 内容清单加「批准载体」一项 |

### 3.3 carried-over（8 项 LOW 维持具名延期；处置理由已记录）

`I-03`（旧来源消费者集合描述漂移）· `I-04`（T047「四个 executed / 四个 disclaimed」vs quickstart 3 executed / 5 disclaimed；C-01 验证器另指出 `tasks.md:400`「四个验证行」列五行——同一项）· `I-05`（STR-003/004 Consumed by 未列 FR-002）· `I-06`（FR-010「新的执行体」vs C-312「零派发」）· `I-07`（feature-ref §7 B1 31 份文档与 B2 humanize 行双计）· `I-08`（checklist-stage Detector A landing 列 12/19 行引用错误）· `A-01`（Overview 写死 31+/60+ 时点读数）· `F-01`（features.md 行 113 plan advisory 记 41，实际 48）。
**处置：deferred** — 理由：round-1 报告 §13 与 repair-1 记录 §4 明确「留待 implement 阶段处置」，均属记录/措辞卫生，不改变执行顺序；本轮逐项抽查仍存在，无加重。

**round-1 MEDIUM 残留处置（residue rows）**：`C-04` fixed（T016 增下游再初始化路径，C-508 文档半条有承接）· `I-01` fixed（E-5 仅保留「同一文件键出现两次」，`copy-disagreement` 单归 C-203/C-208/T008）· `I-02` fixed（Key Entities 回写为 id/路径/kind/分类/层级；来源由 path+layer 承载，与 E-1(:29–39)/C-205(:15) 一致）· `U-01` fixed（FR-008 `none` 分支；C-403/E-9/T035/T037 一致）· `U-02` fixed（FR-012 批准载体 = 本特性运行授权，SC-005 对齐，feature-ref §6 落地；任务级回声缺项另记 I-10）。

## 4. 独立验证波（fresh-context 只读）

**载具与完整性**：`dispatch.sh` 子进程只读（每单元一进程，互不可见，`--no-session-persistence`）。关闭复核 3 单元 + 新发现 1 单元 = 4 次派发，全部 exit=0；`git status` 前/后均 0 行。

**指标**：发送 4 · confirm 3 · reject 1 · downgrade 0 → **降级率 0%**；关闭复核确认率 2/3（C-03 的 reject 理由是提取出 I-11，非 SC-002 核心失败）。

**V-C01（C-01 关闭）— confirm**
> **evidence_supported**：C-203 pin 在 `contracts/surface-interface-checker.contract.md:13`/`:28`，分区表 `tasks.md:106` 同一 pin，绿点 T014；`tasks.md:202`（T005）是唯一以 "Author … `tests/unit/test_surface_interface_check.py`" 开头的行，清单 15 项末项即 `test_finding_kinds_closed`；该文件其余 pin（5 + 9 + C-508）与 T005 的 15 个名字集合完全相等，三份契约的可追溯表独立列同一组；T014(:211) 为 "Run … against" 只读运行，9 个 Author 行携带 `[green:]` 数量为 0；`af8aaab44` 恰在 T005 清单末项追加该名，T014 行未动；全文件字面检索该名仅见于 :106/:202/:412。
> **evidence_not_supported**：测试文件尚不存在、任务全 `- [ ]`，故"该测试确固定八种 kind"的实际行为不可观察，闭合成立于任务规划层（即声明所主张的层面）；T014 绿点为计划性声明；修复/复检记录为同作者自证，未作为证据。

**V-C02（C-02 关闭）— confirm**
> **evidence_supported**：C-409 在 `machine-facing-contract.contract.md:19`，追溯行 `:34` pin `test_surface_interface_declarations.py::test_internal_docs_presentation`；`tasks.md:134` 同 pin、绿点 T049，`:317` T049 携带 `[green: …#C-409]`；`:307`（T039）为编写行并显式含该测试名（全仓仅 :134/:307/:413 出现）；T038(:293) 在 T039 之前、T040–T042(:308–310) 均 `[blockedBy: T039]`，T046/T048/T049 经 T044←T040–T042←T039 传递阻塞；该文件 12 个 pin 全部有编写归属（T027×7 / T034×3 / T039×2）；`docs/reference/skills/specification.md` 当前无 machine-facing 措辞，red-first 成立；`validate-tasks.py` PASS 0/0。
> **evidence_not_supported**：计划层结论（文件尚不存在、任务全开）；validate-tasks 只查 green 结构、不认证编写归属；"T039 在 T038 之后"依赖阶段顺序与共享文件串行约定，非 `[blockedBy:]` 边；T039 的测试只指向单一文档页，其"是否构成 C-409 所指的文档"与检测强度属解释层，制品未明说。

**V-C03（C-03 关闭）— reject（核心成立，通用声明不成立）**
> **evidence_supported**：A-09(:33)/SC-002(:173)/Source(:182) 两腿机器断言；`feature-ref.md:71` 同步；C-305/C-307 及其 pin(:32/:34) 机器形态；DoD-5(:21)/GATE-4(:32) 与 T027/T028/T033/T047/T049 承接机器形态；quickstart S-4/S-5 由夹具测试钉住。
> **evidence_not_supported**：**ANOMALY：`requirements.md:109`（US5 验收场景 2）仍写「再次运行分类检查与人读面抽查」——「抽查」是特性规格中唯一一处此类要求，无定义/样本量/选择规则/判定规则；A-09 的同步面只含 SC-002 正文、Source、A-09、feature-ref §5，未触及 User Scenarios；无任务执行或记录「人读面抽查」；宪法 IV（`constitution.md:227`）要求验收场景成为自动化测试 → 与 C-03 同形。** 次要 ANOMALY：`checklists/surface-interface-2026-11-28.md:51`（CHK029）仍按修复前措辞描述 SC-002（dated checklist，已在 §8 处置）。

**V-I11（新发现）— confirm**
> **evidence_supported**：两条款同对象（`:109` vs `:173`/`:182`/`:33`）；全目录检索 抽查/抽样/spot-check 仅得场景本身、排除性表述、dated checklist 与 analyze/repair 记录，无协议；T033(:272)/T046(:314)/T047(:315) 都是全量枚举或 quickstart，非抽样；`constitution.md:227` Principle IV；`plan.md:52` 以「acceptance scenarios become the quickstart scenarios」声称 Pass，但无 quickstart 场景执行该抽查；矛盾是 C-03 修复的残余（repair-1 记录明确同步面不含用例段）。**ANOMALY：`plan.md:52` 的 Principle IV 合规证据对 US5 AS2 不完整（并入 I-11 位置）。**
> **evidence_not_supported**：SC-002/A-09 未字面禁止一切抽查，「不含人工抽样判定」仅限 SC-002 自身判定；「人读面抽查」未明说由人执行，宽松读者可映射为全量守卫（缺陷可退化为陈旧措辞）；测试文件不存在，"无任务执行"由文本而非运行确立；未发现把 AS2 转为验证项的机制所有者。

## 5. 覆盖摘要

| 维度 | 总数 | 覆盖 | 备注 |
|------|------|------|------|
| FR | 18 | 18 / 18（100%） | 每条至少一个实现行；最少行数 FR-006/FR-013 各 2 行（T028/T033），已逐条复读正文 |
| SC | 6 | 6 / 6 映射 | SC-002 现为纯机器两腿；US5-S2 的表述矛盾 → I-11 |
| 契约条款 | 62 | 62 认领 / **60 个 pin 名可得** | 本轮缺口为 C-502/C-503（C-05）；上一轮的 C-203/C-409 已闭合 |
| 任务 | 49 | 44 FR 标签行 + 5 验证行 | 验证行以 `[green:]` 认领，属正常结构 |
| 检查清单 | 39 | 6 成立 / 33 开放（全部处置） | 见 §8；`checklists/requirements.md` 无未勾选项 |

**零 C/H 抽样复核不适用**：本轮产出 1 项开放 HIGH（I-11），已按其要求走独立验证；覆盖映射抽样规模为：62 条款行全扫 + 51 个带测试名 pin 全查（49 命中归属/存在，2 缺口）。

## 6. 宪法一致性

实读 23 条原则。**无 CRITICAL**。Principle IV（Test-First）：修复把两个缺编写归属的 pin 补齐（红先顺序进一步增强）；I-11 是需求侧"验收场景可自动化"义务的未闭合项，按 HIGH 报告而非宪法 MUST 违反。Principle VII（Workflow Gates）：状态维持 `Planned`，无回退。Principle XIV（One Source of Truth）：A-09/SC-002/feature-ref §6 均为单一所有者页的裁定与指针，无第二定义点；I-09 是引用漂移而非所有者违反。Principle XXI（Script Interface）：本轮未新增脚本。

## 7. 检查清单问责（H 关卡）

`checklists/surface-interface-2026-11-28.md`（sha256 未变）：39 项，6 成立、33 开放；7 个 `[Gap]` 项（CHK002/003/004/006/007/012/016）全部在内。`checklists/requirements.md` 全勾选。
**计数：unchecked = 33，unraised = 0，undispositioned = 0**（33 行逐项处置；U-01/U-02/C-03/C-04/I-02 修复后相应处置升级为 covered-by）：

```
CHK002 disposition: covered-by contracts/surface-classification.contract.md#C-111 + contracts/rollout-zero-regression.contract.md#C-604
CHK003 disposition: covered-by contracts/surface-interface-checker.contract.md#C-203
CHK004 disposition: covered-by contracts/surface-interface-checker.contract.md#C-204
CHK005 disposition: covered-by data-model.md §2 E-2 + contracts/surface-interface-checker.contract.md#C-205
CHK006 disposition: covered-by contracts/machine-facing-contract.contract.md#C-404
CHK007 disposition: covered-by requirements.md §FR-008 (none 分支)
CHK008 disposition: covered-by tasks.md T016 + contracts/marker-migration.contract.md#C-508
CHK009 disposition: covered-by contracts/rollout-zero-regression.contract.md#C-601
CHK010 disposition: covered-by contracts/marker-migration.contract.md#C-503 + #C-506
CHK011 disposition: covered-by requirements.md §Key Entities
CHK012 disposition: covered-by contracts/human-facing-response.contract.md#C-307 + contracts/rollout-zero-regression.contract.md#C-604
CHK014 disposition: covered-by plan.md § Plan Assumptions PA6 + research.md M-003
CHK015 disposition: covered-by contracts/rollout-zero-regression.contract.md#C-604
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
CHK029 disposition: covered-by requirements.md §SC-002 + §A-09（item 文本为 dated 记录；US5-S2 残留由 I-11 承载）
CHK030 disposition: covered-by contracts/machine-facing-contract.contract.md#C-401 + #C-409
CHK031 disposition: covered-by tests/contract/test_surface_interface_contract.py::test_vocabulary_closed_and_equivalence_once + tasks.md T017/T022
CHK032 disposition: covered-by tasks.md T002 + T044
CHK033 disposition: covered-by research.md M-021/EP-006 + tests/contract/test_migration_distribution.py + flow-class 94-unit ledger
CHK034 disposition: covered-by contracts/surface-interface-checker.contract.md#C-204 + data-model.md §2 E-10
CHK035 disposition: covered-by requirements.md FR-012 + contracts/machine-facing-contract.contract.md#C-408
CHK036 disposition: raised-as-finding A-01
CHK038 disposition: raised-as-finding I-03
CHK039 disposition: covered-by plan.md § Execution Premises EP-001…EP-011
```

## 8. Feature Linkage（复用，哈希核验）

索引行 `.specify/features.md:122`（Status `Planned`，Last Updated 2026-11-28）与详情 `.specify/features/113-surface-interface-classification.md` 本轮零改动（哈希见 §1），绑定一致性沿用上一轮高置信判定；实际到达的最新生命周期阶段仍为 checklist（analyze 不推进状态，两载体职责未变）。F-01（plan advisory 41 vs 48）仍在，按 deferred 处理。无 CRITICAL。

## 9. 系统性观察（不抬高单行严重级）

1. **修复的同步面不完整是复发模式**：C-03 修 SC-002 时遗留 US5-S2（I-11）；U-02 修 FR-012 时任务回声未跟进（I-10）；A-09 新增后 6 处清单未更新（I-09）。共同建议：修复轮把「被改条款在所有制品中的引用」作为机械导出集，而非人工记忆。
2. **同义残留逃过字面检索**：SC-002 的「抽样」被替换，但「抽查」留存并绕过上一轮与本轮初检的 grep——本轮由独立验证器发现。建议近义词集扫描入 analyze 标准检测面。
3. **绿点 pin 的编写完备性仍是机械盲区**：C-502/C-503 与 round-1 的 C-01/C-02 同形，说明需要把「分区表 pin 名 ⊆ 编写行清单 ∪ 既有测试」升为 validate-tasks 或独立确定性门（本轮已以临时脚本执行该扫描，2 缺口）。
4. **检查清单问责健康**：33 项全部处置，7 个 `[Gap]` 无一遗漏；本轮把 5 项处置升级为 covered-by，反映修复已落到需求层。

## 10. 指标

- Total Reqs：18 FR + 6 SC + 4 STR；Tasks：49；契约条款：62。
- 覆盖：FR 100%（18/18）；SC 映射 100%（6/6）；pin 名可得 60/62；检查清单处置 100%（33/33）。
- 本轮发现：Critical 0；**High 1（I-11，validated confirm）**；Medium 1（C-05）；Low 2（I-09、I-10）。
- 上一轮遗留：3 HIGH → 全部实质关闭（2 confirm / 1 confirm-core + reject-universal）；5 MEDIUM → 全部 fixed；8 LOW → 全部 deferred。
- 验证：发送 4 / confirm 3 / reject 1 / downgrade 0（降级率 0%）。
- **CRITICAL/HIGH 计数：本次复检结束时 0 CRITICAL、1 项开放 HIGH（I-11）、3 项 HIGH 已关闭。**

## 11. 结论与下一步

**结论：NOT-READY** —— 上一轮 3 项 HIGH 的 backlog 已清除，且关闭本身经独立验证（C-01/C-02 confirm；C-03 核心成立）；但本轮新发现 1 项开放 HIGH（I-11：US5 验收场景 2 的「人读面抽查」与 SC-002 相斥且不可自动化），"清空旧账 ≠ 本轮干净"。

- **必须先修（HIGH）**：I-11 —— 一行场景改写（改为机器守卫表述或显式引用 SC-002 两腿）。
- **建议顺手修（MEDIUM/LOW）**：C-05（pin 名与编写行二选一对齐）、I-09（6 处 A-01…A-08 清单）、I-10（T016/T045 增批准载体项）。
- **协议约束（重要）**：因本轮增量复检结束时仍有开放 HIGH，按增量复检协议，修复后的下一轮 analyze **MUST 为全量重跑**（不得再次增量）。
- LOW 8 项维持 implement 阶段处置。

## 12. Wrap-up 记账（只读变体唯一写面）

- **Run Determination**：`.specify/session/20261128T031448Z-run-determination-speckit-analyze-r20261128T031425z-113-anal.md` —— token `not_evaluated`(source_unavailable) / elapsed `regressed`（实测 1,014,000 ms 外钟：state-spine 派发 02:57:31Z → wrap-up 03:14:25Z，含载具开销；已按实相记） / artifact `not_evaluated`(no_declared_checks) / satisfaction `pending_next_turn`；trigger_feedback=false；settle 上一轮 `r20261128T024345Z-113-analyze` → `not_evaluated`（该引擎动作同时更新了上一轮记录文件的 settle 字段，属记账而非制品改动）。
- **Exec Quant**：`.specify/exec-quant/records/20261128T031452636017Z-7703197c.json`。
- **Feedback**：`.specify/feedback/20261128T031503Z-speckit-analyze.md`（`--feature 113-surface-interface-classification` 已绑定；`should_prompt=true`，累计 652 / 阈值 10）。
- **阈值提示（非阻塞，单行）**：本地已累积反馈条目达到提示阈值——可在任意时刻运行 `/speckit.feedback`（无参数）由它判断去向并路由；忽略则视为本次跳过，不产生任何自动外传。
- **Token 反思（`token-efficiency` 标记）**：本轮以程序化 pin 归属扫描 + 定向条款读取替代全文重读，准确定位 2 处缺口；唯一可避免消耗是首轮验证派发的 shell 组合缺陷（c02/c03 立即失败重派），已披露并纠正。
- **Close-out**：本阶段只读、按派发契约不提交不 push，故不执行 close-out 提交；上述三份记账文件为本轮唯一落盘（另有 1 份上一轮记录的 settle 字段更新），留待后续写阶段收口。

## 13. 异常与在途纠正披露

```
ANOMALY: C-03 关闭声明被独立验证器 reject —— US5 验收场景 2 的「人读面抽查」为 C-03 修复的残余（无协议、无承接、与 SC-002 相斥），已提取为开放 HIGH I-11（独立验证器 confirm）并按最快失败上报，未就地修平。
ANOMALY: C-502/C-503 的 pinning test 名在仓库与编写行中均不存在（C-05）——属 round-1 检测盲区，本轮机械扫描捕获，按 MEDIUM 记录（语义覆盖存在，pin 名为虚构），未就地修平。
ANOMALY: C-01 验证器指出 tasks.md:400「四个验证行」却列五行 —— 映射既有 I-04（LOW，deferred），非新项。
ANOMALY: plan.md:52 的 Principle IV 合规证据对 US5 AS2 不完整 —— 并入 I-11 的位置清单，不单列。
```

**在途纠正（已披露）**：① 首轮验证派发的 shell 组合缺陷（变量作用域仅绑定首个后台链）致 c02/c03 立即失败，改以 runner 脚本重派并复用 c01 产物；② 本会话初检仅检索「抽样」而漏「抽查」（近义残留），由 C-03 验证器捕获并采纳；③ `validate-decision-tensions.py` 首次调用缺 `--spec` 参数报错，立即改正后 0/0。除上述外，未发现异常。

ANALYZE-DONE