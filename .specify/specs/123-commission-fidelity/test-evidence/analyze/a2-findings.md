# analyze-a2 — Findings（有界只读分析包，第 1 轮）

- **Line / Run / Stage / Package**: `123-commission-fidelity` / `r20261210T040000Z-123a` / `analyze` / `analyze-a2`
- **Date**: 2026-12-10
- **Read domain（4 文件，互斥域）**: `.specify/specs/123-commission-fidelity/plan.md`、`data-model.md`、`quickstart.md`、`feature-ref.md`
- **口径 owner（已加载）**: `skills/internal/analyze-artifacts/SKILL.md` + `references/detection-and-severity.md` + `references/validation-and-report.md`
- **Discipline**: 严格只读（本文件为唯一写面）；未派发子代理、未提交/推送、未写状态脊；域外文件仅做存在性与文件名校验，未以其内容作判定依据；跨域项标 `cross-domain`。
- **Round-1 adjudication**: 全严重级（CRITICAL / HIGH / MEDIUM / LOW）。本包 0 CRITICAL / 0 HIGH → 独立验证波不触发（MEDIUM/LOW 免验，owner §5.5）；若主运行升级任何行为 C/H，须补验证。

## 异常（fast-fail）

ANOMALY: `quickstart.md:95` 的 premise 证据指针 `contracts/governance-landing.contract.md#C-25` 指向不存在的契约文件（相对 plan 声明的五契约集合），见 a2-F001；只读约束下不可就地纠正（本包写面仅限本文件），回抛 owner。
ANOMALY: `plan.md:127`、`plan.md:187` 的 `V-01…V-16` 与 `plan.md:315` 的 `V-01…V-17`（data-model 实际 17 行）自相矛盾，见 a2-F002；只读未修。
ANOMALY: `plan.md:318` 的「跨特性边界（10 行）」与 `feature-ref.md:77-83` 的 7 个数据行不符，见 a2-F003；只读未修。

其余检查（占位符、引用路径在位、FR/C 双射、SC 证据面、DTR 结构、镜像基线口径）未发现异常；a2-F004…a2-F007 为分析发现，不属执行态异常。

## Findings（7 条：CRITICAL 0 / HIGH 0 / MEDIUM 1 / LOW 6）

### a2-F001 — 不存在的契约文件被引为交接 premise 的证据
- **severity**: MEDIUM
- **category**: inconsistency（F，死引用）
- **artifact**: `.specify/specs/123-commission-fidelity/quickstart.md:95`
- **statement**: S-2 第 3 条的 premises 以 `contracts/governance-landing.contract.md#C-25` 作为「per-surface 编号差异是常态」的证据指针；该文件既不在本规格契约目录，也不在 plan 的 Expected Artifact Set（`plan.md:158-162`）与 Phase 1 回填的五契约清单（`plan.md:316`）中，指针无法解析。若意图指向 C-25，`feature-ref.md:53` 记录 C-25 = FR-025「OSOT 层级」，与「per-surface 编号差异」不是同一命题；C-24…C-28 属 `scope-and-handoff.contract.md`（`plan.md:162`）。
- **evidence（可复算）**: `ls .specify/specs/123-commission-fidelity/contracts/` → 恰 5 文件（contract-test / ledger-and-classes / mapping / principle-and-owner / scope-and-handoff）；`test -e .../contracts/governance-landing.contract.md` → MISSING；`grep -rn governance-landing` 于读域四文件 → 恰 1 命中（quickstart.md:95）。
- **propagation_surface**: quickstart S-2 #3 premises → 线后落位运行；review 的路径引用完整性复核。
- **cross-domain**: 契约文件内容不在读域（仅 `test -e`）；C-25 语义以 `feature-ref.md:53` 的行内读数为准。

### a2-F002 — V 规则条数在同一 plan 内两读并存（16 vs 17）
- **severity**: LOW
- **category**: inconsistency（F，计数漂移）
- **artifact**: `.specify/specs/123-commission-fidelity/plan.md:127`（次锚 `:187`）
- **statement**: plan 的 data-model 产物注释读为 `V-01…V-16`（16 条），与 `plan.md:315` 的回填读数「17 validation rules（V-01…V-17）」及 `data-model.md` 实际的 17 行（V-01…V-17）不一致。`:187` 的同字面若系有意裁剪（V-17 不属 Fact Impact Sweep 记录面），应写明排除理由；否则同为过期计数。
- **evidence（可复算）**: `plan.md:127`「V-01…V-16」；`plan.md:187`「V-01…V-16」；`plan.md:315`「17 validation rules（V-01…V-17）」；`data-model.md:116-134` 的 V 行计数 = 17（V-01..V-17）。
- **propagation_surface**: plan → tasks / implement / review 对守卫清单的读取（按 16 读取将漏 V-17）。

### a2-F003 — feature-ref「跨特性边界」行数与 plan 回填读数不符
- **severity**: LOW
- **category**: inconsistency（F，计数漂移）
- **artifact**: `.specify/specs/123-commission-fidelity/plan.md:318` vs `.specify/specs/123-commission-fidelity/feature-ref.md:73`
- **statement**: plan Phase 1 回填称 feature-ref「跨特性边界（10 行）」；实际该表为 7 个数据行（12 个特性 ID，其中 6 个并入 1 行），行数与特性数（7 / 12）均不等于 10。`plan.md:311` 声称该区计数「read from the written files」，本读数与之相悖。
- **evidence（可复算）**: `feature-ref.md:73` 标题、`:75` 表头、`:76` 分隔行、`:77-83` 数据行 = 7 行；`plan.md:318`「跨特性边界（10 行）」。
- **propagation_surface**: plan → review 的 feature-ref 完整性复核。

### a2-F004 — 交接核验清单含不可判定的「合理状态」期望
- **severity**: LOW
- **category**: underspecification（C）
- **artifact**: `.specify/specs/123-commission-fidelity/quickstart.md:131`
- **statement**: S-3 第 4 条「落位后核验」的期望是「Feature 123 的 registry 读数推进到落位后的合理状态」；「合理状态」无可判定判据。该动作虽明示归落位运行流程，但它是 S-3 核验清单的一条，与本清单其余三条的可机械判定形成落差。
- **evidence（可复算）**: `quickstart.md:131` 原文；同节其余三条均给出可执行命令或可判定期望（`:111` grep、`:118` `sync-mirrors.py --check`、`:125` run-tests + `comm`）；`quickstart.md:6-8` 将 S-3 定义为核验场景。
- **propagation_surface**: quickstart S-3 #4 → 线后落位运行的登记推进核验。

### a2-F005 — Input 清单中的「4 RS」在读域内无定义
- **severity**: LOW
- **category**: ambiguity（B）
- **artifact**: `.specify/specs/123-commission-fidelity/plan.md:5`
- **statement**: Input 清单「28 FR / 10 SC / A-01…A-10 / 4 RS / 6 EP」中的「4 RS」在四个读域文件内无任何展开或定义，读者无法解析其指代；其余计数项均可在域内对齐（28 FR、10 SC 见 `feature-ref.md:29-56` / `:62-71`；EP-001…EP-006 = 6，`plan.md:261-268`）。
- **evidence（可复算）**: `grep -n '\bRS\b'` 于读域四文件 → 恰 1 命中（plan.md:5）。
- **propagation_surface**: none（纯元数据可读性；按传播面规则上限 MEDIUM，本行取 LOW）。
- **cross-domain**: 若 RS 的展开在 requirements / research 内，需域外核对后再定去留。

### a2-F006 — feature-ref 复述映射成员集的基数（第二出现面）
- **severity**: LOW
- **category**: duplication（A，单一来源漂移向量）
- **artifact**: `.specify/specs/123-commission-fidelity/feature-ref.md:15`
- **statement**: 该行以「六个接触点（六名 + 七路径）」复述映射封闭集的成员与基数。`data-model.md:109`（I-09）把接触点封闭集的唯一 owner 交给 owner 文档 § 适用面映射、要求其余位置按路径引用；`data-model.md:84` 与 `plan.md:35`（PA3）均声明「不复述成员清单」。feature-ref 的列表作为 overlap 零改动声明面有其用途，但「六个」的基数与成员名在 owner 文档增补成员（A-05 允许）时会失步，且该行未给出指向 owner § 5 的锚。stale-copy 判定：非机器再生副本、非测试钉值、无日期记录 → 不属 OSOT 三例外，按漂移向量保留。
- **evidence（可复算）**: `feature-ref.md:15` = 6 个成员名 + 7 条路径（脚本计数 7 paths）；`data-model.md:109`（I-09）；`data-model.md:84`；`plan.md:35`；`plan.md:265`（EP-003 七路径 7/7 在位）。
- **propagation_surface**: owner 文档 § 5 ↔ feature-ref 声明（review 的映射覆盖复核）。

### a2-F007 — Expected Artifact Set 收录 verification 却未收录 tasks（成员不对称）
- **severity**: LOW
- **category**: coverage（E，制品集完整性）
- **artifact**: `.specify/specs/123-commission-fidelity/plan.md:152-170`（次锚 `:132-133`）
- **statement**: Expected Artifact Set 收录后续阶段产出 `verification.md`（注明「本阶段不创建，但它是本制品集的成员」，`:164`），却未收录 `tasks.md`（仅在结构树 `:132` 以 `/speckit.tasks` 输出出现）。二者同为后续阶段的标准规格产物，该不对称在本域内无法解析为有意裁决；`tasks.md` 已实际存在。
- **evidence（可复算）**: `plan.md:152-170` 共 17 个成员行，无 tasks.md；`plan.md:164` verification.md 行；`plan.md:132-133` 结构树对二者的注释；`plan.md:148`「Finalized at the plan checkpoint」。
- **propagation_surface**: plan → review 的制品集完整性判定（Expected Artifact Set 的 owner 语义在域外）。
- **cross-domain**: 若该集合按设计仅收录交付物 + 规格输入（tasks.md 视为流程产物），可 reject。

## 特别关注项读数（assignment 指定五面）

1. **原则草案 ↔ owner 文档指针关系（原则复述字段表 = CRITICAL）**
   - 本域不含原则草案正文（在 `requirements.md`，域外）。域内锚：`plan.md:39`（PA7：草案表行 = 0；owner 不转述 Rationale 结论句与六条义务项 Bold 引导字面）；`quickstart.md:26`、`:44-60` 的 executed 记录：`table_rows=0`、`has_owner_pointer=True`、节 17 行。mtime 序：requirements.md 12:34 < quickstart.md 12:42，读数晚于底稿最后一次修改。
   - 域内字段表均为让渡型投影：`data-model.md:5` 总括声明唯一运行时定义正文在 owner 文档并给出优先级（不一致时 owner 为准、本文件即过期）；E-3（`:33`）、E-4（`:49`）、E-6（`:75`）另有节内让渡句，E-5 由 `:5` 覆盖。
   - 结论：域内无「原则复述字段表」证据，CRITICAL 不成立；落盘后由 V-14/V-17 与 SC-006 的 review 检索记录裁决（cross-domain）。
2. **28 条款 ↔ 32 任务可追溯（本域半程）**
   - FR-001…FR-028 ↔ C-01…C-28：28/28、连续、无重复（`feature-ref.md:29-56`）；逐契约文件分布 6/10/3/4/5 = 28，与 `plan.md:316`、`:321` 一致。SC→证据面 10/10 非空（`feature-ref.md:62-71`）。
   - V 规则 17 行 → 18 个 `::test_*` 函数名（`data-model.md:116-134`；计数另含模块名 `test_commission_fidelity` 一次），与 `plan.md:13` / `:168` 的「18 个测试函数」一致。
   - 32 任务半程在 `tasks.md`（域外）→ **cross-domain**，本包不裁决。
3. **台账字段封闭集完全性**
   - 恰五字段：`source_span` / `kind` / `target_span` / `disposition` / `reason`（`data-model.md:37-41`）；完整性谓词六合取项（`data-model.md:45`）：字段集 ⊆ 五字段、三必填非空、`kind` 域内、`dropped ⇔ disposition`、`renamed ⇒ reason`、`excluded-with-reason ⇒ reason`。域成员与必填条件显式归 owner § 2（`:5`、`:45`），守卫 V-03/V-04/V-05（`:120-122`）。
   - 域字面量在读域内的非 owner 出现：`data-model.md:43`（语义指针，投影）与 `plan.md:250-255`（F9 dated 消歧读数），均带让渡/日期属性，不构成第二定义。未见 finding。
4. **映射封闭集（声明 vs 接线）边界**
   - 六成员 / 七路径：`feature-ref.md:15`（脚本计数 7 条路径）与 `plan.md:265`（EP-003 7/7）一致；逐一 `test -e` → 7/7 PRESENT（`skills/internal/run-agent/SKILL.md`、`skills/external/sdd-loop-driver/references/stage-prompts.md`、`skills/internal/create-plan/SKILL.md`、`skills/internal/create-tasks/SKILL.md`、`skills/internal/create-requirements/SKILL.md`、`skills/internal/review-feature-quality/SKILL.md`、`templates/commands/review.md`）。
   - 零改动边界：`plan.md:28`（Constraints MUST NOT）、`:87`（T-001 decision）、`data-model.md:86`（MUST NOT 修改）；Expected Artifact Set（`plan.md:152-170`）不含任何接触点路径。声明不接线成立。
   - 残余张力：a2-F006（成员基数的第二出现面）。
5. **宪法交接契约可判定性**
   - S-1 四步 executed 且命令可复算；S-2 五条期望逐条带 premises；S-3 四条核验中 3 条可机械判定（grep / `sync-mirrors.py --check` / run-tests + `comm`），第 4 条不可判定（a2-F004）；S-2 #3 的证据指针断链（a2-F001）。
   - `plan.md:17`「FR-028 交接契约四项」与 `quickstart.md:80-84`「入参三件」之间的第四项归属在本域不可对齐 → **cross-domain**，主运行应以 C-28 原文裁决。
   - 附注：`quickstart.md:111-113` 的 `grep 'Commission Fidelity'` 期望是「恰一行原则标题命中」；若 Sync Impact Report 区块提及该名，原始输出行数会 >1，判定须按期望文字（标题行）执行，而非按输出行数。

## 检测面覆盖与零发现证据

- **A 重复**：a2-F006；域内其余同事实多现均为指针或 dated 读数。
- **B 歧义**：a2-F004、a2-F005；占位符扫描 `TODO|TKTK|\?\?\?` → 0 命中（四文件全量）。
- **C 欠指定**：a2-F004；本域无「任务引用未定义组件」（任务域外）。
- **D 宪法对齐**：宪法原文不在读域 → **未裁决（cross-domain）**；plan 侧声明自洽：24 行 I–XXIV（`plan.md:50-75`）、IV 为 Partial 且有 Complexity Tracking 行（`plan.md:305-307`）。
- **E 覆盖**：详见特别关注 2/3；a2-F007 为制品集不对称；任务覆盖 **cross-domain**。coverage accountant（`account-clause-coverage.py`）未在本包运行（读 `coverage-baseline.txt` / `tasks.md`，域外）→ 主运行执行。
- **F 不一致**：a2-F001 / F002 / F003；术语与实体抽查：E-1…E-6 与 plan Phase 1 回填一致；containment 类声明均具名基线参照与比较单位（镜像「无新增漂移」`plan.md:176-180`、SC-009「零新增失败名」`plan.md:37`）→ 合法形态，不报。
- **G 特性链接**：四文件 Feature ID/Name 一致（`123-commission-fidelity` / `Commission Fidelity（委托保真）`）；registry 索引与详情 **cross-domain**。
- **H 清单问责**：`checklists/` 不在读域 → 本包未运行（cross-domain）。
- **I 决策张力记录**：位置合规（`## Constitution Check` `:42` → `## Decision Tensions` `:81` → `## Project Structure` `:118`）；T-001…T-003 唯一递增、六字段齐全、pole_a/pole_b 双极、expected_sacrifice 非空且各指一名 SC（SC-005 / SC-007 / SC-009）。确定性验证器（`validate-decision-tensions.py`）未运行（读 requirements.md，域外）→ **cross-domain**。

## 系统观察（非逐条 finding）

- **SO-1 回填计数需复算**：`plan.md:311` 声称 Phase 1 摘要的计数读自已落盘文件，但 `:318` 的「10 行」≠ 7、`:127` / `:187` 的 V-16 与 `:315` 的 V-17 并存 → 主运行宜把回填计数当「待复算声明」。
- **SO-2 接触点集合的表述框架**：`plan.md:28`（六个接触点文件 + review.md）、`:265`（六接触点 + 命令面 = 七路径）、`feature-ref.md:15`（六成员、七路径）三种措辞收敛于同一 7 路径集合；不单独计为 finding，供 review 统一措辞。

## 跨域登记（本包未裁决）

| 域外面 | 原因 | 指向 |
|---|---|---|
| `.specify/constitution.md` | 读域外（D 段） | 宪法对齐、落位后条款核验 |
| `requirements.md` | 读域外 | 原则草案正文、SC-006 计数、FR 原文、测量源 |
| `contracts/*.contract.md`（5 文件） | 读域外（仅 `test -e`） | C-01…C-28 条款文本、C-28 四项交接契约 |
| `tasks.md` | 读域外 | 28 条款 ↔ 32 任务的可追溯后半程 |
| `checklists/*.md` | 读域外 | H 段清单问责 |
| `.specify/features.md`、`.specify/features/123-*.md` | 读域外 | G 段 registry 状态与日期 |

## Metrics

- Files read: 4；只读核验命令 6 组（`ls` / `test -e` 结构校验、行计数脚本、token grep、placeholder grep、mtime）。
- Findings: 7（CRITICAL 0 / HIGH 0 / MEDIUM 1 / LOW 6）。
- Recomputable readings: FR/C 双射 28/28、SC 证据 10/10、V↔guard 17→18、契约分布 6+10+3+4+5=28、接触点路径 7/7、依赖产物 11/11、占位符 0、`governance-landing` 命中 1（quickstart:95）、`\bRS\b` 命中 1（plan:5）。
