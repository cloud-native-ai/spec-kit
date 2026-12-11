# a1-findings — analyze 第 1 轮 · 有界只读分析包 analyze-a1

- Line / run / package: `124-docs-pattern-discipline` / `r20261211T040000Z-124a` / `analyze-a1`
- 读域（判定依据）: `.specify/specs/124-docs-pattern-discipline/requirements.md`、`checklists/`（2 份）、`.specify/features.md` 124 行（物理行 133）、`.specify/features/124-docs-pattern-discipline.md`
- 口径 owner（方法口径，非判定依据）: `skills/internal/analyze-artifacts/SKILL.md` + `references/detection-and-severity.md` + `references/validation-and-report.md`
- 检测路径: fresh-context SDD Analysis Worker 直接通读；所分析制品由本线 U1–U4 独立阶段执行体撰写，same-author 门不触发；未运行任何脚本（只读包，无脚本写面）。
- 域外声明: `plan.md` / `tasks.md` / `contracts/` / `constitution.md` / `test-evidence/` 其余文件未读，不作判定依据；依赖它们的发现标 `cross-domain` 并列证据边界。
- 校验状态: HIGH 行均为**候选**，须经独立只读 validator 波次（confirm / downgrade / reject）后方可保留 HIGH；本文件不是 analyze 门裁定。
- Fast-fail 行: `ANOMALY: 未发现异常`

## 发现总表

| ID | Category | Severity | 一句话 |
|----|----------|----------|--------|
| a1-F001 | inconsistency | HIGH | R1 守卫载体：clarify 已终裁 vs FR-020/A-07 仍留 plan 三选一 |
| a1-F002 | inconsistency | HIGH | FR-020 守卫最低面：首句「至少一项」vs 切分段五面 MUST |
| a1-F003 | inconsistency | HIGH | 「规范正文计数 = 1」例外集未分类 `.specify/features*`，本线自身元数据重述规则 |
| a1-F004 | inconsistency | HIGH | SC-006 计数对象与度量口径判别器不同一；合规裁决句可能不被计数 |
| a1-F005 | ambiguity | HIGH | 「到达」直达/传递未裁决；README 区域导航 + 4 处 index.md 使孤儿判定两义 |
| a1-F006 | underspecification | MEDIUM | 根入口既在 R2 主体集又是根索引；自指到达性与声明义务无判法 |
| a1-F007 | ambiguity | MEDIUM | FR-012 允许 Purpose「等价扩展」，守卫只认两行基线；「等价」无判据 |
| a1-F008 | ambiguity | MEDIUM | 两问判别的「文本单元」粒度与双复核程序未定义，「可复算」只在三个样例成立 |
| a1-F009 | ambiguity | MEDIUM | 「唯一可指认 owner」与 OSOT 选择次序两种读法互相拉扯（多候选事实两判） |
| a1-F010 | ambiguity | MEDIUM | `Source:` 行的行级解析边界（大小写/空白/围栏/自由说明反引号/目录/空行/完备性）未封界 |
| a1-F011 | underspecification | MEDIUM | FR-017「既有节字节级不变」缺 baseline referent / 比较单位 / 允许增量与插入锚点 |
| a1-F012 | feature-linkage | MEDIUM | 注册表行与详情 Description/Overview 滞后：「≥1 个既有守卫 / 载体制裁归 plan」 |
| a1-F013 | inconsistency | MEDIUM (cross-domain) | SC-008 ⑩ 可能不覆盖 plan 对既有 pinned test 的 modify |
| a1-F014 | ambiguity | MEDIUM | 冻结基线比较方向未写死；对称差读法会把本线改善读作回归 |
| a1-F015 | coverage gap | MEDIUM | 派生投影的过期责任/发现通道无 owner；守卫只查指针存在与路径可解析 |
| a1-F016 | ambiguity | MEDIUM | 「MUST NOT 重列 owner 枚举」与「存量重复不被扩大」无分界、无比较单位 |

## 发现明细

### a1-F001 · HIGH · inconsistency — R1 守卫载体的终裁与开放裁定并存
- artifact: `requirements.md:222`（FR-006 载体裁定）、`:248`（FR-020）、`:283`（A-07）
- statement: 同一对象（R1 机械守卫载体）被两条互斥规则支配：FR-006 以 clarify 终裁把载体固定为定向契约测试；FR-020 同句仍写「R1 的机械部分按 plan 裁定（可为既有 duplicate 方向的消费、契约测试或 checklist + review 维度）」，A-07 亦写「归 plan 的 Expected Artifact Set 裁定」。一条已终结裁定、一条仍开放裁定，二者不可同读。
- evidence: FR-006「最终载体重选定为 (b) 目标定向契约测试——缺省路径 `tests/contract/test_docs_pattern_discipline.py`」；FR-020/`:248`「R1 的机械部分按 plan 裁定（可为既有 duplicate 方向的消费、契约测试或 checklist + review 维度，A-07）」；A-07/`:283`「R1 方向的最终载体…归 plan 的 Expected Artifact Set 裁定」+「clarify 已裁定：载体 = 定向契约测试（FR-006）」。
- propagation_surface: plan 的 Expected Artifact Set → `tests/contract/test_docs_pattern_discipline.py` 守卫模块 → SC-003(i) 证据
- remedy: 删除 FR-020/A-07 中澄清前的三选一措辞，保留 FR-006 的单一裁定句并注明 A-07 已被 FR-006 收编。

### a1-F002 · HIGH · inconsistency — 守卫最低覆盖面「一项」与「五面」并存
- artifact: `requirements.md:248`（FR-020 首句与同行「可机械范围切分」段）、`:189`（US6 Independent Test）
- statement: FR-020 首句的验收下限是「至少包含一个…覆盖…中的至少一项」——一个单面守卫即可合格；同行 clarify 切分段却写该模块 MUST 承载 (i)–(v) 五个可机械断言。守卫实现与复核对「最低交付」有两个答案，三反例承载（US6 IT）也因此不对齐。
- evidence: FR-020/`:248`「MUST 至少包含一个…中的至少一项，并能对对应反例判红」vs 同句「**可机械范围切分（clarify 裁决，2026-12-11）**：`tests/contract/test_docs_pattern_discipline.py`（经 `run-tests.sh`）MUST 承载下列可机械断言：(i)…(v)」。
- propagation_surface: 守卫模块验收 + SC-003 / SC-004 / SC-005 证据面
- remedy: 首句改为与 (i)–(v) 一致的 MUST 全量句；如确需分阶段，写明「本线交付五面」与「最低可放行面」两档。

### a1-F003 · HIGH · inconsistency — 计数=1 的例外集未分类本线自身的注册表/详情制品
- artifact: `requirements.md:334`（度量口径例外集 (i)–(iv)）、`:338`–`:343`（SC-001/SC-002/SC-006）；`.specify/features.md:133`；`.specify/features/124-docs-pattern-discipline.md:5`、`:20`–`:24`、`:31`
- statement: 「规范正文计数 = 1」的例外集只含生成镜像、测试字面量、带日期记录、`.specify/specs/124-*/` 设计制品；不含 `.specify/features/124-docs-pattern-discipline.md` 与 `.specify/features.md` 的 124 行。而详情页 § Latest Review 以规范语气重述 R1（「封闭四项，MUST NOT 增删」）与单一索引裁决（「为唯一全量机器可读索引」），按判别器 (b)(c) 可被计为第二份规范正文。若 (iii) 的「历史阶段记录」覆盖特性详情页的 dated 行则豁免——该分类本身未裁决，SC-001/002/006 的 count=1 因此不可复算。
- evidence: `:334` 例外 (iii)「.specify/history/、.specify/session/、各特性的 test-evidence/ 与历史阶段记录」、(iv)「.specify/specs/124-docs-pattern-discipline/ 下的 requirements / plan / tasks / contracts / checklists」；detail `:21`「封闭四项，MUST NOT 增删（FR-007…FR-011）」、`:22`「docs 根索引层（…）为唯一全量机器可读索引」；detail `:31` 五面守卫重述。
- propagation_surface: SC-001 / SC-002 / SC-006 计数证据 + 守卫 repo-scan 的逐命中归类记录
- remedy: 在例外集显式加入「特性注册表行与特性详情页的 dated 摘要（索引/摘要类，非 owner）」，或把 detail § Latest Review 改为纯指针句。

### a1-F004 · HIGH · inconsistency — SC-006 的计数对象与判别器不同一
- artifact: `requirements.md:334`（「R1/R2 规范正文」判别器 (b)）、`:343`（SC-006）、`:237`（FR-015 裁决句）；`checklists/requirements-quality-2026-12-11.md:54`（CHK023）
- statement: SC-006 计数「全量机器可读索引所有权声明」，度量口径却只定义「R1/R2 规范正文」的判别规则，且要求规范语气（MUST / MUST NOT / 封闭 / 恰有 / 定义）。合规的裁决句按计划为描述式（如 `… is the single machine-readable index.`），不含上述语气词，因而可能不被 (b) 计数；同时「一条所有权声明」按句、按文件还是按命中未定义。count = 1 无法由两个独立复核者复算。
- evidence: `:334` (b)「以规范语气（MUST / MUST NOT / 封闭 / 恰有 / 定义）自行给出……的实质内容」；`:343`「按度量口径计数全仓「全量机器可读索引」所有权声明 = 1」；CHK023 引用裁决句形式「… is the single machine-readable index.」。
- propagation_surface: SC-006 验证 + owner R2 节文本
- remedy: 为 SC-006 定义独立计数单位（裁决句级、文件级、命中归类规则），并声明描述式裁决句计入。

### a1-F005 · HIGH · ambiguity — 索引「到达」的直达/传递语义未裁决
- artifact: `requirements.md:60`（R2 正文）、`:235`（FR-013）、`:146`（US3 AS3）、`:203`（Edge Cases）、`:237`（FR-015）、`:238`（FR-016）、`:81`（现状锚点）；`checklists/requirements-quality-2026-12-11.md:42`（CHK017）、`:44`（CHK019）
- statement: R2 正文与 FR-013 主体写「可被至少一个索引到达」，FR-013 验收与 US3/Edge Case 却写「直达链接」（A→B→文档 的传递可达不算）。现状是根入口 README 以「Documentation Navigation」表按区域指路、区域 `index.md` 仅 4 处。直达语义下多数文档现状即孤儿（与「README 索引全部 docs/」的基线读法冲突）；传递语义下孤儿集几乎为空；FR-016 的「缺失区域 index 收敛动作」在两种语义下负担截然不同。孤儿判定、冻结基线与守卫实现都随语义二选一。
- evidence: `:60`「每个文档 MUST 可被至少一个索引到达」；`:235` 判据「是否存在根入口或所属区域 index.md 的直达链接」；`:203`「两者都不被根入口或区域 index.md 直达 → 仍判孤儿」；`:81` README 按区域指路 + 4 处 `index.md`、4 区域无 `index.md`。
- propagation_surface: 孤儿守卫面（FR-020 (ii)）+ 冻结基线（FR-023）+ SC-003(ii) / SC-005
- remedy: owner 正文写死一种语义（建议「直达」），并把 README 区域导航的角色写明为「指向所属区域 index.md」；据此重算冻结基线。

### a1-F006 · MEDIUM · underspecification — 根入口的索引自指未裁决
- artifact: `requirements.md:279`（A-03）、`:234`（FR-012）、`:235`（FR-013）、`:335`（SC-008 允许差异集 ①–⑩）；`checklists/requirements-quality-2026-12-11.md:37`（CHK015）
- statement: A-03 把「项目根保留入口文档」纳入 R2 正式文档集，但根入口 `README.md` 自身是根索引（到达性起点），且不在 SC-008 允许差异集内（本线不能改它）。需求未给出「根索引是否需被到达」「其 Readers/Purpose 是否适用」的判法，也未给豁免句；4 个根入口路径的规则判定在两种读法下不同。
- evidence: A-03「正式文档集——`docs/` 六个正式类型目录（递归）与项目根保留入口文档」；FR-013「每个 docs 空间文档 MUST 可被至少一个索引到达」；`:335` ①–⑩ 不含 `README.md`。
- propagation_surface: owner R2 正文 + 冻结基线的成员集
- remedy: 明文写「根索引入口免到达性义务；其 Readers/Purpose 义务按 X 的保留入口惯例豁免或另行裁定」。

### a1-F007 · MEDIUM · ambiguity — Purpose 的「等价扩展」与机械面互斥
- artifact: `requirements.md:234`（FR-012）、`:248`（FR-020 (iii)）、`:282`（A-06）；`checklists/requirements-quality-2026-12-11.md:35`（CHK013）
- statement: FR-012 允许 Purpose「由 Reading scenario 行承载…或经与该基线等价的扩展承载」，而机械面 (iii) 与 A-06 只认 `**Readers**:` / `**Reading scenario**:` 两行；「等价」无判据、无 owner。按 FR-012 合规的扩展形态会被守卫判红，声明规则与验收面不一致。
- evidence: FR-012「或经与该基线等价的扩展承载」；FR-020 (iii)「复用既有 reader 面语义（前 40 非空行、两行、值非空）」；A-06「不引入第三形式」。
- propagation_surface: 守卫 Readers/Purpose 面（SC-004）
- remedy: 删除「等价扩展」选项，或把等价判据写进 owner 正文且守卫可识别。

### a1-F008 · MEDIUM · ambiguity — 两问判别的单元粒度与双复核程序未定义
- artifact: `requirements.md:220`（FR-004）、`:201`（Edge Cases）、`:105`（US1 Independent Test）；`checklists/requirements-quality-2026-12-11.md:17`（CHK001）、`:19`（CHK003）
- statement: FR-004 以「文本单元」为判别粒度但未定义切分（段落 / 句子 / 列表项 / 单元格），Edge Cases 只对混合表格表态「逐单元格」；「两个独立复核者 MUST 得出同一判定」缺独立性程序、分歧裁决与记录落点。「可复算」目前只在 US1 的三个样例上成立，对一般文本不可复算。
- evidence: FR-004「对样例逐单元输出三态」「两个独立复核者按本规则 MUST 得出同一判定」；Edge Cases 仅「逐单元格判定」；US1 三样例。
- propagation_surface: owner R1 正文 + 评审维度（FR-020「评审维度（不进 pytest）」）
- remedy: 定义单元切分（至少：表格单元、列表项、段落）与复核程序（复核者来源、分歧出口、记录位置）。

### a1-F009 · MEDIUM · ambiguity — 「唯一可指认 owner」与 OSOT 选择次序未对齐
- artifact: `requirements.md:220`（FR-004）、`:281`（A-05）；`checklists/requirements-quality-2026-12-11.md:18`（CHK002）、`:22`（CHK006）
- statement: 首问写「该文本单元的当前取值是否由唯一一个可指认的 owner 设定（owner 选择次序归 OSOT owner 页）」，随后又写「owner 问无法指认出唯一 owner → MUST NOT 入文」。存在多个候选 owner 时，按 OSOT 次序可确定唯一 owner（首问 = 是），按字面「唯一可指认」则判无唯一 owner（不得入文）——同一事实两判；「带日期记录作为复制源时记录不是 owner」也仅靠 OSOT 转指，未在规则中写明。
- evidence: FR-004 同句中的两种表述；A-05「owner 集内表格 / 枚举必须带指针；无法指认 owner 的具体事实不得入文」。
- propagation_surface: owner R1 正文 + R1 语义评审
- remedy: 首问改为「按 OSOT 次序可确定唯一 owner」，并补一句「记录不是 owner；从记录复制的事实按其真实 owner 判定」。

### a1-F010 · MEDIUM · ambiguity — `Source:` 指针行的行级解析边界未封界
- artifact: `requirements.md:221`（FR-005）、`:384`（Clarifications Q2）；`checklists/requirements-quality-2026-12-11.md:28`（CHK009）、`:30`（CHK011）、`:31`（CHK012）
- statement: FR-005 声称「文法可由行级解析判定」，但未写：`Source:` 大小写敏感性、冒号后是否要求空白、代码围栏内同形行是否算、自由说明中出现其它反引号 token 时如何与「恰含一个 owner 引用」区分、路径终点可为目录还是必须文件、表与指针之间是否允许空行、「多 owner → 多行」是对行还是对投影完备性的约束。守卫 face (iv) 的判红/判绿因此不可复现。
- evidence: FR-005「行首…为字面量 `Source:`；随后恰含**一个** owner 引用——反引号包裹的**仓库根相对路径**，可选 `#<anchor>` 片段；引用后可跟自由说明」「表格用表正前或正后一行；段落/枚举用同段末尾」。
- propagation_surface: 守卫 face (iv) `Source:` 面（SC-003(i)）
- remedy: 补齐封闭文法（大小写与空白规则、围栏排除、首个 owner token 定位、路径须文件、放置格、投影完备性判法）。

### a1-F011 · MEDIUM · underspecification — FR-017 的字节级 containment claim 缺比较形态
- artifact: `requirements.md:242`（FR-017）、`:249`（FR-021）、`:335`（SC-008 结构不变量）；`checklists/requirements-quality-2026-12-11.md:77`（CHK037）
- statement: 「既有节字节级保持不变（另按 FR-021 补 Readers/Purpose 两行声明）」是 containment claim，但未给基线 referent（BASELINE 版本 vs 编辑前树）、比较单位（哪些节、如何切分）与可机械导出的允许增量（两行声明的插入锚点，如首个 `##` 前）；SC-008 的结构不变量只含 ③ 表头/数据行、⑥⑦ 镜像、⑩ pytest，不含该声明，故无机械检查承接。按 closed-set-claims 纪律该 claim 须可判定。
- evidence: FR-017 引句；`:335` 集合内结构不变量列举；CHK037 的提问。
- propagation_surface: owner 页 `docs/concepts/documentation-model.md` 编辑 + 评审
- remedy: 按 `.specify/shared/guidelines/closed-set-claims.md` 补 baseline referent、逐节比较单位与允许增量，并把两行插入锚点写死。

### a1-F012 · MEDIUM · feature-linkage — 注册表行与详情 Description/Overview 滞后于已到达阶段
- artifact: `.specify/features.md:133`；`.specify/features/124-docs-pattern-discipline.md:5`、`:14` 对比 `:20`–`:31`、`:50`、`:87`；`checklists/requirements-quality-2026-12-11.md:7`
- statement: 注册表行与详情 Description/Overview 仍写「≥1 个既有 pytest 守卫覆盖 R2 可机械面」「R1's mechanical carrier adjudicated at plan」；而本线自身后续记录（clarify：五面切分含 R1 指针面；plan：`tests/contract/test_docs_pattern_discipline.py` 五面守卫、新建）已越过该表述；「既有 pytest 守卫」与实际新建模块不符。特性元数据滞后于已到达的 plan/tasks 阶段。
- evidence: detail `:5`「至少一个既有 pytest 守卫覆盖 R2 可机械面」、`:14`「R1's mechanical carrier adjudicated at plan」；detail `:31`「pytest 承接五个可机械面」、`:50` 五面守卫新建；features.md `:133` 同款「≥1 个既有 pytest 守卫」。
- propagation_surface: 注册表 / 详情导航读者（无下游制品继承，按传播面规则止于 MEDIUM）
- remedy: 同趟刷新 description 与 Overview 至「五面守卫（含 R1 指针面）、模块新建」表述。

### a1-F013 · MEDIUM (cross-domain) · inconsistency — SC-008 ⑩ 可能不覆盖既有 pinned test 的 modify
- artifact: `requirements.md:335`（SC-008 允许差异集 ⑩）；`.specify/features/124-docs-pattern-discipline.md:50`；`checklists/requirements-quality-2026-12-11.md:82`（CHK039）
- statement: SC-008 ⑩ 只覆盖「plan 的 Expected Artifact Set 声明的 `tests/contract/` 守卫模块（单一具名路径集）」；而详情转述的 plan 交付另含对既有 `tests/contract/test_expression_compatibility.py` 的 modify。若 EAS 的具名路径集只含守卫模块，该 modify 落在允许集外，SC-008 的变更集判定将红。cross-domain：`plan.md` 与 EAS 原文未读，本判定来自详情页与 checklist 的转述。
- evidence: `:335` ⑩ 引句；detail `:50`「tests/contract/test_expression_compatibility.py（既有 improve-docs 允许条目的日期化修订句，断言零变更）」。
- propagation_surface: SC-008 范围审计 + implement 变更集
- remedy: ⑩ 显式点名「守卫模块 + 既有 pinned test 修订」两条路径，或确认 EAS 路径集已含 modify。

### a1-F014 · MEDIUM · ambiguity — 冻结基线比较方向未写死
- artifact: `requirements.md:248`（FR-020 (ii)）、`:251`（FR-023）、`:341`（SC-004）、`:347`（SC-010）；`checklists/requirements-quality-2026-12-11.md:69`（CHK032）
- statement: 基线比较写作「零新增 / 名称级集合差为空」，未说差集是（变更后 − 基线）单向。本线按 FR-021 给 owner 页补 Readers/Purpose 会使基线内的「无声明」条目转合规；对称差读法把这一改善读作回归，使 SC-004 结构性变红。守卫 face (ii)/(iii) 只能自行选方向。
- evidence: FR-020 (ii)「变更集文档的基线相对零新增（…名称级集合差）」；SC-004「名称级集合差为空」；FR-023 只写「比较用名称 / 集合级差」。
- propagation_surface: 守卫 face (ii)/(iii) + SC-004 / SC-010 证据
- remedy: 所有基线比较统一写为 `(current − baseline)` 单向，并声明「改善（基线条目转合规）不计回归」。

### a1-F015 · MEDIUM · coverage gap — 派生投影的过期责任与发现通道无 owner
- artifact: `requirements.md:220`–`:221`（FR-004/FR-005）、`:248`（FR-020 (iv)）；`checklists/requirements-quality-2026-12-11.md:24`（CHK008）
- statement: R1 允许带 `Source:` 的派生投影，却未写投影过期后的刷新责任、发现通道与判红条件；守卫 face (iv) 只查指针存在与路径可解析，投影值漂移可带合法指针长期通过。需求也未明写「本线不保证投影新鲜度」。
- evidence: FR-004「MUST 携带 [[STR-001]] 指针命名其 owner」；FR-005 只给文法与路径解析义务；FR-020 (iv)「缺失指针反例判红 + `Source:` 行的仓库根路径可解析」。
- propagation_surface: owner R1 正文 + 评审维度（锚点/语义之外的第三缺口）
- remedy: 明写「投影新鲜度归 reconcile / 评审，本线不作机械保证」，或给出一条检查义务。

### a1-F016 · MEDIUM · ambiguity — 自指节「重列」与「存量重复不扩大」不可判定
- artifact: `requirements.md:242`（FR-017）、`:249`（FR-021）；`checklists/requirements-quality-2026-12-11.md:78`（CHK038）
- statement: 「新增节 MUST NOT 重列其他 owner 的枚举/值」与「存量重复不被新增节扩大」缺少可判定分界：「重列」与讨论 / 举例 / 指针附带说明如何区分；「未被扩大」无比较单位（枚举项计数？字节？）；SC-001/SC-002 只计规范正文，不承接该自指判据，故它落在五个机械面与四个评审维度之间。
- evidence: FR-017「新增节 MUST NOT 重列其他 owner 的枚举/值（自指，FR-021）——例如六类目录、保留文件名、notes 生命周期一律指向 create-docs Desired-State Baseline」；FR-021「既有文档的既有缺口不因本线扩大」。
- propagation_surface: owner 页新增节 + 评审维度
- remedy: 给出「重列」的操作判据（如引用同一 owner 的枚举条目数上限）或改为「只允许路径/锚点指针句」的纯指针义务。

## Checklist [Gap] 问责（H pass）

- 未勾选且带 `[Gap]` 标签的条目 3 条，全部已处置：
  - `CHK008 disposition: raised-as-finding a1-F015`
  - `CHK015 disposition: raised-as-finding a1-F006`
  - `CHK019 disposition: raised-as-finding a1-F005`
- 计数：unchecked[Gap] 3 − raised 3 − undispositioned 0 = 0（H 门不见红）。
- 其余 37 条未勾选项不带 `[Gap]` 标签（checklist 自身声明 append-only、答案待写）；与实质发现的映射：CHK001/003→F008、CHK002/006→F009、CHK009/011/012→F010、CHK013→F007、CHK017/018/020→F005、CHK023→F004、CHK032→F014、CHK037→F011、CHK038→F016、CHK039→F013；其余保持 advisory，不构成本包门项。

## Coverage Summary（requirements 侧）

- FR 23/23 均带「可复算判据」，且各被至少一个 Acceptance Scenario 或 SC 承载（域内逐条核读；FR-018 由 US4 AS3 承载，FR-001/002 由 SC-009 承载）。
- SC 10 条：`Path: final` 3 / `supporting` 7（requirements 自述，与 checklist 读数一致）。
- 下游覆盖（plan → tasks → 证据）：**未读（域外）**，本包不独立复核；checklist 头部转述 FR 23/23、绿点 31/31、五面守卫，仅作为域内转述记录，不作判定依据。
- 编号漂移：0（FR / SC / A / RS / EP 在域内连续）；definition rows 33 与 checklist 转述一致（未运行 validator）。

## Feature Linkage Summary

- 绑定存在：`features.md:133` 124 行（Status `Planned`）↔ `.specify/features/124-docs-pattern-discipline.md`（Status `Planned`）↔ spec 目录/分支名一致；无缺详情文件。
- 发现：F012（Description/Overview 滞后）、F003（详情页重述与 count=1 例外集的冲突）。
- 其余候选特性行未读（读域限 124 行），绑定复核不在本包。

## Constitution Alignment

- `constitution.md` 在域外，**未读、未评**；本包不产出宪法冲突的确认结论（无域内证据支持 CRITICAL）。
- 域内可判断：requirements `:88`–`:95` 的边界段以指针方式引用 X / XIV / XV / XVII / XVIII / XIX，未复述原则正文；R1 自述为 XIV 的正向投影、R2 继承 X 的根入口与 XVII 的不建目录、XV 仅作评审判定——该段自身未见矛盾。
- 与宪法 X/XIV/XV/XVII/XIX 的实际一致性校验需 validator 读取 owner 文本后进行（cross-domain）。

## Systemic Observations

- **Post-clarify 陈旧层簇**（F001 / F002 / F007 / F012）：本线用 dated 追加段逐次裁决，但旧句仍以规范语气在位，形成「同一对象两个有效答案」；这是最大的 rework 风险面。
- **计数与闭合机制簇**（F003 / F004 / F005 / F014）：为让本线可验证而设计的 count=1、零新增基线、到达性三套判据，恰是语义最不固定的三处；rerun 结果可能因读法不同而漂移。
- **仅评审维度簇**（F008 / F009 / F015 / F016）：声称「可复算」的判断被委托给评审，但评审程序、单元粒度与比较单位未写，五个机械面与四个评审维度之间存在未认领缝隙。

## Metrics

- 读域文件：5（requirements 389 行；requirements-quality checklist 40 条；checklists/requirements.md；features.md 124 行；详情页 89 行）。
- Findings：16 — CRITICAL 0 / HIGH 5（F001 / F002 / F003 / F004 / F005）/ MEDIUM 11（F006–F016）/ LOW 0。
- 类别分布：inconsistency 5（F001–F004、F013）、ambiguity 7（F005、F007–F010、F014、F016）、underspecification 2（F006、F011）、coverage gap 1（F015）、feature linkage 1（F012）。
- 校验：5 条 HIGH 全部待独立 validator 波次确认（本文件不构成结论）；MEDIUM/LOW 按规则跳过校验。
