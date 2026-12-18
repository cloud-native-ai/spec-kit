# analyze-a2 — 130-mieb-bounded-overdelivery — 第 1 轮有界只读分析发现件

- line: `130-mieb-bounded-overdelivery` / run: `r20261218T024002Z-130a` / package: `analyze-a2`
- 日期: 2026-12-18
- 读域（唯一判定依据，均只读）:
  - `.specify/specs/130-mieb-bounded-overdelivery/plan.md`
  - `.specify/specs/130-mieb-bounded-overdelivery/data-model.md`
  - `.specify/specs/130-mieb-bounded-overdelivery/quickstart.md`
  - `.specify/specs/130-mieb-bounded-overdelivery/feature-ref.md`
  - `.specify/specs/130-mieb-bounded-overdelivery/research.md`
- 口径 owner（规则参考，非判定对象）: `.specify/skills/internal/analyze-artifacts/SKILL.md` +
  `references/detection-and-severity.md` + `references/validation-and-report.md`；
  `.specify/shared/guidelines/decision-tension.md`；`.specify/shared/guidelines/fast-fail.md`
- 异常行: 未发现异常

## 计数摘要

| Severity | Count |
|----------|-------|
| CRITICAL | 0 |
| HIGH | 4 |
| MEDIUM | 3 |
| LOW | 5 |
| Total | 12 |

未发现宪法冲突类发现（无 CRITICAL）。

## 发现

### a2-F001

- **id**: a2-F001
- **severity**: HIGH
- **category**: decision-tension（Pass I，可采纳判据第 3 条）
- **artifact**: `.specify/specs/130-mieb-bounded-overdelivery/plan.md:103-112`（T-001；`decision` L105、`pole_a` L108、`pole_b` L109）
- **statement**: T-001 的两个极点约束被所选方案同时满足，张力不成立，违反 `decision-tension.md` 可采纳判据第 3 条（能同时满足时 MUST 改写为双赢解或降级为普通取舍，MUST NOT 保留为记录）。
- **evidence**: `sed -n '103,112p' plan.md`。`pole_a` 只要求 FR-015 的「只读、零落盘、不联网」；`pole_b` 只要求 FR-017 的「两面同封闭字段集、重复调用字节一致」与 FR-026 的「场景可观察读数+披露」。`decision`（「同一引擎一次求值、同一内存读数派生三面、不持久化」）同时满足两极：两面同源与字节一致不要求任何持久化，`pole_b` 与 `pole_a` 之间不存在互斥点；真正的取舍（历史读数不可独立打开）只出现在 `expected_sacrifice` L111。复算：对照 `decision-tension.md` L61-70 判据 3 与 L108-109 文本。
- **propagation_surface**: 计划 → 任务 / 实现

### a2-F002

- **id**: a2-F002
- **severity**: HIGH
- **category**: decision-tension（Pass I，可采纳判据第 3 条）
- **artifact**: `.specify/specs/130-mieb-bounded-overdelivery/plan.md:114-123`（T-002；`decision` L116、`pole_a` L119、`pole_b` L120）
- **statement**: T-002 的 `pole_b` 是支持所选方案的事实陈述（并直接给出结论「条目不是它的声明处」），与 `pole_a` 同为所选方案所满足的约束；`decision` 同时满足两极，按判据第 3 条该张力不成立。
- **evidence**: `sed -n '114,123p' plan.md`。`pole_a` 只禁「原句被改写」（FR-009）；`pole_b` 只陈述 FR-011 的值域枚举与 SC-002 扫描范围（原句不在条目值域内）。`decision` 的「owner 文本 + 引擎常量 + 三向测试钉」方案同时满足二者，两极之间无互斥；被放弃的一侧（可改配置轮换）只体现在 `antithesis` L117 与 `expected_sacrifice` L122。复算：对照 `decision-tension.md` L61-70 判据 3。
- **propagation_surface**: 计划 → 任务 / 实现

### a2-F003

- **id**: a2-F003
- **severity**: HIGH
- **category**: decision-tension（Pass I，可采纳判据第 3 条）
- **artifact**: `.specify/specs/130-mieb-bounded-overdelivery/plan.md:125-134`（T-003；`decision` L127、`pole_a` L130、`pole_b` L131）
- **statement**: T-003 的 `pole_b`（FR-029「只编辑声明的目标集」）在 `decision` 把 `scripts/bash/generate-instructions.sh` 声明为本特性编辑目标后被同时满足，`pole_a`（FR-019 同趟重钉既有守卫钉）也被满足；两极同时满足，张力不成立。
- **evidence**: `sed -n '125,134p' plan.md`；`grep -n 'generate-instructions.sh' plan.md data-model.md feature-ref.md`（`plan.md:159,195,200,317` 与 `feature-ref.md:19,40` 均把该路径写入声明目标集/Expected Artifact Set）。`decision` 以「同趟抬升预算常量 + 追加 raise record」满足 `pole_a`，以「在目标集中显式声明该路径」满足 `pole_b`，无不可兼得之处；反题（先修订 requirements 目标集）才预设路径在集外。复算：对照 `decision-tension.md` L61-70 判据 3。
- **propagation_surface**: 计划 → 任务 / 实现

### a2-F004

- **id**: a2-F004
- **severity**: HIGH
- **category**: inconsistency（Pass F）
- **artifact**: `.specify/specs/130-mieb-bounded-overdelivery/data-model.md:88, 90-99, 117, 141`；关联 `.specify/specs/130-mieb-bounded-overdelivery/quickstart.md:70`
- **statement**: I-8 要求「每个 disposition 恰携 E-9 一个理由令牌」，但 E-9 只为拒绝定义理由（「拒绝恰携一个理由」，8 个令牌全为拒绝谓词）；accepted 行没有任何可用的 E-9 理由令牌。同时候选行「封闭十键」（L117）无条件包含 `reason`，E-9/E-10 均未定义 accepted 行的 `reason` 值（也未定义 rejected 行 `bound_index` 的取值），引擎 schema 与契约测试对 accepted 行无从判定该键的值域。
- **evidence**: `sed -n '88,101p;117p;141p' data-model.md`：L88「拒绝恰携一个理由」；L90-99 八个令牌均为拒绝谓词；L117 十键含 `reason`、`bound_index`；L141 I-8 字面「每个 disposition 恰携 E-9 一个理由令牌」；quickstart.md:70 只给 accepted 的 `bound_index: 1`，不含理由值；`grep -n '每个 disposition\|拒绝恰携一个理由\|封闭十键' data-model.md`。
- **propagation_surface**: 计划 → 任务 / 实现

### a2-F005

- **id**: a2-F005
- **severity**: MEDIUM
- **category**: inconsistency（Pass F）
- **artifact**: `.specify/specs/130-mieb-bounded-overdelivery/data-model.md:126`（关联 `:113, 134, 144`；`quickstart.md:71, 112, 159, 180`）
- **statement**: E-11 的 `no_over_delivery` 字段同一行内值域写「固定句或 null」而规则写「否则缺席」——键缺席（absent）与键在场取 null 是两种不同 JSON 形态，二义/自相矛盾；I-11（封闭字段集）、I-1（`no_over_delivery = null`）与 quickstart 四例预期 `disclosure.no_over_delivery: null` 均按「键在场、值为 null」读法，与「缺席」字面冲突。
- **evidence**: `grep -n 'no_over_delivery' data-model.md quickstart.md`：data-model.md:126 同行含「或 null」与「否则缺席」；data-model.md:134（I-1 写 `no_over_delivery = null`）、:144（I-11 封闭字段集）；quickstart.md:71/112/159/180 均写 `disclosure.no_over_delivery: null`。
- **propagation_surface**: 计划 → 任务 / 实现

### a2-F006

- **id**: a2-F006
- **severity**: MEDIUM
- **category**: coverage-gap（Pass E）
- **artifact**: `.specify/specs/130-mieb-bounded-overdelivery/plan.md:66, 95`；`.specify/specs/130-mieb-bounded-overdelivery/feature-ref.md:42-90`
- **statement**: plan 两处声称「4 份契约 35 条款全部有 FR/SC 承载（`feature-ref.md` 映射表；C-48 仅绑 SC）」，但 feature-ref 的 FR→条款映射表只出现 34 个不同条款（缺 C-48），SC→证据载体表没有条款列、也未出现 C-48；C-48 的 SC 绑定在域内映射表中不可观测，该覆盖论断的引用证据不支持自身。
- **evidence**: `grep '^| FR-' feature-ref.md | grep -oE 'C-[0-9]{2}' | sort -u | wc -l` → 34（C-01…C-08、C-10…C-17、C-20…C-29、C-40…C-47）；`grep -n 'C-48' plan.md data-model.md quickstart.md feature-ref.md research.md` → 仅 plan.md:66,95,188,486（feature-ref 零出现）；feature-ref.md:46-74（29 条 FR 行）、:80-90（11 条 SC 行，列为 SC/Path/证据载体）。cross-domain 备注：C-48→SC 的绑定可能写在 `contracts/scenarios-and-guards.contract.md` 正文，但本域被引用的映射表未呈现，不作域外判定。
- **propagation_surface**: 计划 → 任务 / 实现（追溯与评审）

### a2-F007

- **id**: a2-F007
- **severity**: MEDIUM
- **category**: inconsistency（Pass F）
- **artifact**: `.specify/specs/130-mieb-bounded-overdelivery/data-model.md:80, 107-109, 143`（I-10）
- **statement**: I-10 首句断言「degree 仅是 agent 投影的函数」，但 E-7 明言 user 投影的作用包含「激活资格（两投影均在位且结构良好）」，E-10 规定 `not_evaluated` 时 `degree = null`；user 投影缺失/不完整会改变 `degree` 字段值，I-10 的绝对表述与 E-7/E-10 冲突（至少需限定在 `evaluation_state = evaluated` 内）。
- **evidence**: `sed -n '80p;107,109p;143p' data-model.md`：L80 E-7「user 投影绝不进入计数——其作用为激活资格（两投影均在位且结构良好）加范围与 explicit-decision key」；L109 E-10「`degree` … 恰在 `not_evaluated` 时为 null」；L143 I-10「degree 仅是 agent 投影的函数」。
- **propagation_surface**: 计划 → 任务 / 实现

### a2-F008

- **id**: a2-F008
- **severity**: LOW
- **category**: inconsistency（Pass F，锚点错指）
- **artifact**: `.specify/specs/130-mieb-bounded-overdelivery/plan.md:47`（PA6）；`.specify/specs/130-mieb-bounded-overdelivery/data-model.md:86-101, 103-117`
- **statement**: PA6 把「八类拒绝与十三类 not-evaluated 理由」一并指向「FR-018 与 `data-model.md` E-10 所列表」；E-10 只列 13 个 not-evaluated 理由（L115），8 个拒绝令牌的封闭表在 E-9（L90-99），按 E-10 锚点查找拒绝令牌表会落空。
- **evidence**: `sed -n '47p' plan.md`；`sed -n '86,101p' data-model.md`（E-9 表，含 8 个拒绝令牌）；`sed -n '103,117p' data-model.md`（E-10，仅 not-evaluated 理由集）；`grep -n 'decision-not-eligible' data-model.md` → 仅 L92（E-9）。
- **propagation_surface**: none

### a2-F009

- **id**: a2-F009
- **severity**: LOW
- **category**: inconsistency（Pass F，陈旧区间）
- **artifact**: `.specify/specs/130-mieb-bounded-overdelivery/plan.md:68`（Constitution Check 行 III）；`:54`（PA13）
- **statement**: Constitution Check 行 III 的证据格写「clarify 8 条裁决与 PA1…PA12 显式披露全部裁决」，但 Plan Assumptions 已列到 PA13（`PA13 — Tests Mode ON`），PA1…PA12 区间陈旧；PA13 在 plan 其余位置无引用。
- **evidence**: `grep -n 'PA1…PA12' plan.md` → L68；`grep -n 'PA13' plan.md` → 仅 L54；`sed -n '40,54p' plan.md` 列出 PA1…PA13。
- **propagation_surface**: none

### a2-F010

- **id**: a2-F010
- **severity**: LOW
- **category**: inconsistency（Pass F）
- **artifact**: `.specify/specs/130-mieb-bounded-overdelivery/research.md:200`（D-10 Rationale）；`.specify/specs/130-mieb-bounded-overdelivery/plan.md:325, 351-357`
- **statement**: research D-10 的 Rationale 把「F-4/F-5/F-6/F-7」同列为「实测扫描与命中」，但同域 plan.md 明确写「F-1…F-4 显式零命中」，F-4 的 hits 为零命中；F-4 不是 affected 命中来源，命中只为 F-5/F-6/F-7。
- **evidence**: `sed -n '200p' research.md`（「实测扫描与命中（plan.md § Fact Impact Sweep F-4/F-5/F-6/F-7）」）；`sed -n '325p;351,357p' plan.md`（L325「F-1…F-4 显式零命中」；F-4 hits「零命中」）。
- **propagation_surface**: none

### a2-F011

- **id**: a2-F011
- **severity**: LOW
- **category**: ambiguity（Pass B）
- **artifact**: `.specify/specs/130-mieb-bounded-overdelivery/plan.md:95`（Re-check ②）；`.specify/specs/130-mieb-bounded-overdelivery/data-model.md:105-117, 119-126`
- **statement**: plan Re-check ② 的计数标签「读数十键、disclosure 七键」与 data-model 的嵌套层级不对应：E-10 的顶层读数只有 7 个字段（L107-113），封闭十键是候选行（L117）；E-11 的 `disclosure` 只有 2 个字段（`applied_deltas` / `no_over_delivery`，L125-126），七键是 `applied_deltas` 行内字段（L125）。标签未写明所指层级，易被读成「读数 10 键 / disclosure 7 键」。
- **evidence**: `sed -n '95p' plan.md`；`sed -n '105,117p;119,126p' data-model.md`；`grep -n '十键\|七键' plan.md data-model.md`（两标签只在 plan.md:95 出现，data-model 无同名字面量）。cross-domain 备注：若契约文另定义 10 键读数形态，本域 data-model 未同步，供复核者决定。
- **propagation_surface**: none

### a2-F012

- **id**: a2-F012
- **severity**: LOW
- **category**: underspecification（Pass C）
- **artifact**: `.specify/specs/130-mieb-bounded-overdelivery/plan.md:351-357`（F-4）
- **statement**: F-4 标题与 token 描述称覆盖「新声明域标识（… / 拒绝令牌）」，但 pattern 只枚举 8 个拒绝令牌中的 3 个（`decision-not-eligible`、`beyond-category-allowance`、`beyond-step-bound`），其余 5 个（`outside-delta-set`、`not-in-user-scope`、`reverses-explicit-decision`、`duplicate-element`、`no-grounding-evidence`）未入扫描；「F-4 显式零命中」只对这 3 个令牌成立，对另 5 个令牌的既有测试命中无覆盖。
- **evidence**: `sed -n '351,357p' plan.md`（L353 pattern 逐字）；与 `sed -n '90,99p' data-model.md` 的 8 个拒绝令牌清单比对，命中 3/8。
- **propagation_surface**: 计划 → 任务 / 实现

## 已核验且未出发现的要点（复算留痕）

- Constitution Check 表 26 行（`awk` 计 `| I |`…`| XXVI |` = 26），锚点顺序 `## Constitution Check` L56 → `## Decision Tensions` L97 → `## Project Structure` L136 连续，T-001…T-003 行文法与 expected_sacrifice 绑定格式合规（`grep -n '^### T-\|pole_a\|pole_b' plan.md`）。
- Expected Artifact Set 共 122 成员行，无重复路径；按类别 106 feature-delivery / 11 standard-spec-stage / 3 pinned-test / 2 lifecycle-target；`tests/fixtures/mieb/` 成员恰 90 行，与 plan.md:38「90 个夹具文件」一致；降级夹具 16 树（12 单树理由类 + 4 个 facts-invalid-* 变体）与 data-model E-12、quickstart S-6 一致。
- data-model 12 个 E 实体 + 12 条 I 不变量；`facts` 条目十一域（feature-ref.md:16）与 E-2 表 11 个 statement 键一致；三组封闭理由集 2/8/13 计数一致；阈值 3/3 标定方向「条目 → 夹具」在 PA2、data-model E-2、research D-2 一致。
- quickstart S-1…S-6 六块均含逐例免责声明 + Premises + Pinned by；预期读数与 E-12/PA9/C-40 一致（typo small/1、omitted-flag bounded-max/3、semantic-error small/2、no-evidence off/0、over-reach small/1）。
- Fact Impact Sweep affected 行去重 7 行跨 3 个既有测试文件（F-5/F-6/F-7；F-6/F-7 共享 L534-535）与 plan.md:325 读数一致；Execution Premises EP-001…EP-010 共 10 行全 verified；Inherited Blockers 12 个声明依赖、16 个源行 + 1 个零行读数；SC Acceptance Coverage 11 行覆盖 SC-001…SC-011。
- feature-ref 29 条 FR 行 / 11 条 SC 行 / 5 个共享交付根 / 44 条 overlap 拆分（same-path 32 = 25+7；nested-path 12 = 7+2+1+1+1）与 quickstart 实测一致；research R-1…R-10、D-1…D-10、RU-1…RU-2 计数与 plan 摘要一致。
- 读域内治理测量（M-01…M-11 相关数字、行数）与 owner 文档当前行数抽核一致（口径参考，非判定依据）。
