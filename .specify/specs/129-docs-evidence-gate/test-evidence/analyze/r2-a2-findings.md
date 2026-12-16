# analyze-r2-a2 — 有界只读分析发现报（129-docs-evidence-gate，第 2 轮全量重跑）

- line: `129-docs-evidence-gate` · run: `r20261216T075246Z-129a` · package: `analyze-r2-a2` · round: 2（修复后全量重跑；全严重度集合）
- date: 2026-12-16
- read domain（判定仅以此 5 份为据）：
  - `.specify/specs/129-docs-evidence-gate/plan.md`
  - `.specify/specs/129-docs-evidence-gate/data-model.md`
  - `.specify/specs/129-docs-evidence-gate/quickstart.md`
  - `.specify/specs/129-docs-evidence-gate/feature-ref.md`
  - `.specify/specs/129-docs-evidence-gate/research.md`
- write scope: 仅本文件。未修改任何既有文件；未提交/推送/派发/加载驱动技能/写状态脊/切换分支。
- caliber owner consumed: `.specify/skills/internal/analyze-artifacts/SKILL.md` + `references/detection-and-severity.md` + `references/validation-and-report.md`
- 全量重跑依据：repair-r1（`62ea611af`）触碰 3/3 读域，按增量复检协议强制全量。本域 5 份中 2 份被触碰——`data-model.md`（E-6 `schema_closed` L65、E-10 `same_day` L107、V-07 L143）与 `quickstart.md`（S-1 第 4 步 L19–20）；`plan.md` / `feature-ref.md` / `research.md` 未改动（`git show --stat 62ea611af`）。全量重读 5 份并复算全部结构读数与第 1 轮 9 条 findings。
- fast-fail: 未发现异常

## 只读读数（可复算）

- Decision Tensions 确定器：`python3 .specify/scripts/python/validate-decision-tensions.py --spec .specify/specs/129-docs-evidence-gate --json` → exit 0；`status: ok`；`scanned: {lines: 419, records: 3}`；六标签（`dtr-anchor` / `dtr-section-missing` / `dtr-record-incomplete` / `dtr-tension-id` / `dtr-rejected-form` / `expected-sacrifice-unmapped`）全 pass（count 0）；`channel: {value_domain: HIGH-or-0, high: 0}`；`findings: []`。段位：`## Constitution Check`（plan.md:53）→ `## Decision Tensions`（plan.md:94）→ `## Project Structure`（plan.md:131）；记录 T-001/T-002/T-003（plan.md:98/109/120）。
- 结构计数（读域内，可复算）：
  - data-model：`^### E-` = 11（E-1…E-11）；`^| I-` = 10（I-01…I-10）；`^| V-` = 14（V-01…V-14）。
  - feature-ref：FR 行 20（FR-001…FR-020）；SC 行 10（SC-001…SC-010）；FR→条款并集 = C-01…C-28（28/28）；每 FR 行所列条款的文件归属与该条款号段（C-01…08 evidence-face / C-09…16 validate-baseline / C-17…22 expression-gates-wiring / C-23…28 dual-identity-and-guards）零错配。
  - plan：Constitution Check 行 26（I…XXVI 按序，`26/26 rows Pass`，plan.md:90）；EAS 表行 22（standard-spec-stage 11 / feature-delivery 8 / pinned-test 1 / lifecycle-target 2）；Execution Premises 6 行（EP-001…EP-006，仅 EP-003 `unverified`，其余 `verified`）；Inherited Blockers 表行 12（11 源行 + 1 哨兵零读数行）；Fact Impact Sweep 12 段（F-1、F-2、F-2b、F-3…F-11，每段 pattern/scope/command/hits 四字段齐备；命中条数 F-2b 7 / F-3 6 / F-6 17 / F-7 2 / F-8 2 / F-9 8 / F-10 3 / F-11 1，F-1/F-2/F-4/F-5 零命中）。
  - research：`^## Q` = 9（Q1…Q9）；正文绑定 M-id = M-01/M-02/M-03/M-04/M-06/M-08（缺 M-05、M-07，见 a2-F007）。
- repair-r1 本域 diff 复核：`data-model.md` 仅 3 行（L65、L107、L143），`quickstart.md` 仅 L19–20；其余 3 份 0 行。

## 第 1 轮 findings 闭合台账（a2-F001…a2-F009）

| ID | 第 1 轮 severity | 状态 | 闭合证据（可复算） |
|----|------------------|------|--------------------|
| a2-F001 | HIGH | **fixed** | V-07（data-model.md:143）已限定「`kind`/`path`/`detail` 空串」并注「`note` 允许空串，与 E-7/E-9/V-10 一致」；E-6 `schema_closed`（data-model.md:65）同句同步；E-7 `note`（:74 可为空串）、E-9 `added`（:93 `note` 取 `--note` 或 `""`）、V-10（:146 新增条目 `note` = `--note` 或 `""`）一致。`grep -n '空串' data-model.md` → 仅 :65/:74/:143，无未限定空串输入错误 |
| a2-F002 | MEDIUM | still-open | `grep -n '读数三元组' plan.md data-model.md` → plan.md:42、plan.md:92、data-model.md:102；data-model.md:103–106 仍为「四项读数之一」，quickstart.md:19 仍写「四项读数一致」 |
| a2-F003 | MEDIUM | still-open | feature-ref.md:19 / plan.md:196 仍写「C-25 八类用例（SC-001…SC-008、SC-010）」（8 类 vs 9 个 SC id）；`grep -o 'C-25([a-z])' feature-ref.md` → 仅 (a)…(e)（:71–75）；SC-006/007/008/010 行（:76–80）无 C-25 子项 |
| a2-F004 | MEDIUM | still-open | plan.md:37/88/92/415 未变；`grep -n '结构不变量' plan.md` 仅 :37 一行且未点名不变量；EAS 仍 22 行、`test-evidence` 无具名成员行 |
| a2-F005 | MEDIUM | still-open | plan.md:71 行 IX 证据文字未变（「复用既有引擎动作…只补最小规则句与一个基线声明文件路径」）；对照 plan.md:16、data-model.md:146/148、research.md:107–112 |
| a2-F006 | LOW | still-open | research.md:88 标题「四项关键设计裁决」未变；`grep -c '^- \*\*D-' research.md` → 6（D-1 :90、D-2 :95、D-3 :100、D-4 :107、D-5 :113、D-6 :117） |
| a2-F007 | LOW | still-open | `grep -o 'M-0[0-9]' research.md \| sort -u` → M-01/02/03/04/06/08（无 M-05、M-07）；plan.md:363 引 M-05、plan.md:381 引 M-07、plan.md:362 引「1008 行」在 research 内仍无解析锚点 |
| a2-F008 | LOW | still-open | quickstart.md:45 前提 2 与 :50–63 命令块未变；`sed -n '44,63p' quickstart.md \| grep -n 'user.email\|GIT_CONFIG\|commit -qm'` → 仅命中前提 2 行与 3 条不带 `-c` 的 commit；`--format json` 在 research/plan/data-model 仍无声明 |
| a2-F009 | LOW | still-open | plan.md:37「零新机制/服务/数据文件（FR-019）」未限定范围；plan.md:18/:32/:48/:71 措辞对照仍如第 1 轮 |

闭合合计：fixed 1（a2-F001）· still-open 8（a2-F002…a2-F009）。

## 第 2 轮新发现

`r2-a2-F<NNN>`：0 条。修复引入复检：E-6/E-10/V-07 三行与 quickstart S-1 第 4 步的改动与 E-7/E-9/V-10、plan.md:16/92、feature-ref、research 无新增矛盾；「同日」日轴定义在 data-model.md:107 与 quickstart.md:19–20 一致；V-07/E-6 空串口径与 `note` 允许空串四处一致（详见 a2-F001 闭合证据）。未发现修复引入的新问题。

## Residue 行（still-open，carried over；全严重度复判后 severity 维持第 1 轮）

### a2-F002（residue）
- id: `a2-F002`
- status: `still-open`
- disposition: `deferred`（repair-r1 notes 列为 Deferred；本轮未触碰）
- severity: `MEDIUM`
- category: `inconsistency`
- artifact: `plan.md:42`、`plan.md:92`；`data-model.md:102-106`；`quickstart.md:19`
- statement: 「gate-then-commit 读数」在 plan 两处称「读数三元组」，但 data-model E-10 实际定义四项读数（`exit_code` / `face_status` / `finding_set` / `degradation_set`，均标「四项读数之一」），E-10 `order` 自注 `requirements.md` FR-012 Q4 称「读数三元组」而「对应下列四项」；quickstart S-1 写「四项读数一致」。名称（三）与可判定字段数（四）不一致。
- evidence: `grep -n '读数三元组' plan.md data-model.md` → plan.md:42（PA1「gate-then-commit 读数三元组（Q4）」）、plan.md:92（「…基线日期、读数三元组、生命周期输出字段」）、data-model.md:102；data-model.md:103–106 四行「四项读数之一」；quickstart.md:19「四项读数一致」。
- propagation_surface: `tasks.md / implement（gate-then-commit 读数断言集，cross-domain）`

### a2-F003（residue）
- id: `a2-F003`
- status: `still-open`
- disposition: `deferred`（repair-r1 notes 列为 Deferred；本轮未触碰）
- severity: `MEDIUM`
- category: `coverage gap`
- artifact: `feature-ref.md:19`、`feature-ref.md:71-80`；`plan.md:196`；`quickstart.md:48`、`quickstart.md:72`
- statement: plan 与 feature-ref 称新守卫承载「C-25 八类用例（SC-001…SC-008、SC-010）」（8 类 vs 括号内 9 个 SC id），但 SC→证据映射只把 C-25(a)…(e) 绑给 SC-001…SC-005；SC-006 / SC-007 / SC-008 / SC-010 四行的条款列不含任何 C-25 子项，C-25(f)…(h) 与这些 SC 的对应关系在读域内不存在，验证链在 (f)…(h) 处断开。
- evidence: `grep -o 'C-25([a-z])' feature-ref.md | sort -u` → C-25(a)…C-25(e)（5 个，仅 feature-ref.md:71–75）；feature-ref.md:19、plan.md:196 原文；feature-ref.md:76–80 的 SC-006/007/008/009/010 行均无 C-25 子项。
- propagation_surface: `tasks.md / implement（守卫用例清单与 SC-006/SC-007/SC-008/SC-010 的验证映射，cross-domain）`

### a2-F004（residue）
- id: `a2-F004`
- status: `still-open`
- disposition: `deferred`（repair-r1 notes 列为 Deferred；本轮未触碰）
- severity: `MEDIUM`
- category: `underspecification`
- artifact: `plan.md:37`、`plan.md:88`、`plan.md:92`、`plan.md:171`、`plan.md:415`
- statement: Constraints 以「本特性规格子树证据类」为允许差异集成员并要求允许集之内「通过结构不变量」，但该类在读域内无闭合成员定义、无漂移守卫（唯一落点 plan.md:415 只给 `test-evidence/` 与四个示例文件名），「结构不变量」全文仅 plan.md:37 出现一次且未点名任何不变量；EAS 自述「enumerate every artifact this spec creates or modifies」（plan.md:171）却仅 22 个具名仓内路径、未列入已被引用的 `test-evidence/` 证据文件。仅凭 plan 无法机械重算允许差异集，规格子树内非 EAS 类（如 `checklists/`）的归类亦无从判定（cross-domain 的 SC-010 / 契约可能另给定义，本包未读）。
- evidence: `grep -n '规格子树证据类\|结构不变量' plan.md` → :37/:88/:92/:415；`grep -n '结构不变量' plan.md` 仅 :37；EAS 表行计数 22 且无 test-evidence 行；`grep -n 'test-evidence' plan.md feature-ref.md` → plan.md:33/47/50/51/78/79/414/415/419、feature-ref.md:69/79。
- propagation_surface: `SC-010 验收与 implement 变更集验证（cross-domain）`

### a2-F005（residue）
- id: `a2-F005`
- status: `still-open`
- disposition: `deferred`（repair-r1 notes 列为 Deferred；本轮未触碰）
- severity: `MEDIUM`
- category: `inconsistency`
- artifact: `plan.md:71`（Constitution Check 行 IX）vs `plan.md:16`、`data-model.md:146`、`data-model.md:148`、`research.md:107-112`
- statement: 行 IX 通过证据写「复用既有引擎动作、镜像与测试入口；只补最小规则句与一个基线声明文件路径」，但设计向 docs-utils 新增动作 `update-baseline`、两个新旗标（`--baseline` / `--note`）及基线分类/更新逻辑——既非「复用既有动作」，也不止「一条文件路径」，门禁行证据与 Summary/数据模型/研究相抵。
- evidence: plan.md:71 行 IX 原文；plan.md:16（Summary 明列 `--action update-baseline` 与 `--baseline <FILE>`/`--note`）；data-model.md:146（V-10 `update-baseline`）、:148（V-12「新旗标 `--baseline`、`--note` 与新动作 `update-baseline` 进入声明选项词表与 `--help`」）；research.md:107–112（D-4）。
- propagation_surface: `plan Constitution Check 表 → review 阶段同表复核（plan.md:57 声明）`

### a2-F006（residue）
- id: `a2-F006`
- status: `still-open`
- disposition: `deferred`（repair-r1 notes 列为 Deferred；本轮未触碰）
- severity: `LOW`
- category: `inconsistency`
- artifact: `research.md:88`（标题）vs `research.md:90-118`（正文条目）
- statement: research Q7 标题写「四项关键设计裁决」，正文却列 6 项（D-1…D-6）：标题计数与正文条目数不一致。
- evidence: research.md:88 原文；`grep -c '^- \*\*D-' research.md` → 6（D-1:90、D-2:95、D-3:100、D-4:107、D-5:113、D-6:117）。
- propagation_surface: `none`

### a2-F007（residue）
- id: `a2-F007`
- status: `still-open`
- disposition: `deferred`（repair-r1 notes 列为 Deferred；本轮未触碰）
- severity: `LOW`
- category: `underspecification`
- artifact: `plan.md:362`、`plan.md:363`、`plan.md:381` vs `research.md:5`、`research.md:12-82`
- statement: plan 的 Execution Premises 与 Inherited Blockers 引用 M-05、M-07（EP-001 另引 docs-utils「1008 行」），但 research.md 正文只把 M-01/M-02/M-03/M-04/M-06/M-08 绑定到具体 Q 或读数（research.md:5 仅以范围「M-01…M-08」指向 cross-domain 的 `test-evidence/research-measurements.txt`）；读域内无法把 M-05、M-07（及「1008 行」）解析回 research 的任何一条实测。
- evidence: `grep -o 'M-0[0-9]' research.md | sort -u` → M-01/M-02/M-03/M-04/M-06/M-08（无 M-05、M-07）；`grep -n 'M-05\|M-07' plan.md research.md` → 仅 plan.md:363、plan.md:381；`grep -n '1008' plan.md research.md` → 仅 plan.md:362。
- propagation_surface: `none`

### a2-F008（residue）
- id: `a2-F008`
- status: `still-open`
- disposition: `deferred`（repair-r1 notes 列为 Deferred；本域仅 S-1 第 4 步被改，S-3 未触碰）
- severity: `LOW`
- category: `ambiguity`
- artifact: `quickstart.md:45`（前提 2）vs `quickstart.md:50-63`（S-3 命令块）；`quickstart.md:55`、`:59`、`:61`
- statement: quickstart S-3 前提 2 要求「每步提交用显式 `-c user.email=... -c user.name=...` 与 `GIT_CONFIG_GLOBAL/SYSTEM` 隔离」，但 S-3 展示的三条 `git commit`（init / content / pointer）均未携带该参数与隔离变量；步骤 2/5/6 的写文件与「内容变更提交」只有注释、步骤 6 无复跑命令，`doc.md` 从未被实际创建或编辑；三条 `doc-consistency-check.py` 调用带 `--format json`，该旗标在读域内无声明记录（cross-domain 未核）。
- evidence: quickstart.md:45 原文；`sed -n '44,63p' quickstart.md | grep -n 'user.email\|GIT_CONFIG\|commit -qm\|--format'` → 仅前提 2 行与 :52/:57/:61 三条不带 `-c` 的 commit（:61 含 `--format json`）；`grep -n -- '--format' research.md plan.md data-model.md` 无 `--format json` 声明。
- propagation_surface: `tasks.md / implement（S-3 fixture 与 C-25(e) 守卫用例的复算脚本，cross-domain）`

### a2-F009（residue）
- id: `a2-F009`
- status: `still-open`
- disposition: `deferred`（repair-r1 notes 列为 Deferred；本轮未触碰）
- severity: `LOW`
- category: `ambiguity`
- artifact: `plan.md:37` vs `plan.md:32`、`plan.md:48`、`plan.md:18`、`plan.md:71`
- statement: Constraints 写「零新机制/服务/数据文件（FR-019）」（无限定范围），与 Summary「零新命令/服务/登记系统」（plan.md:18）、行 IX「第二分类数据文件」（plan.md:71）措辞不一致；而本线明确新增消费项目声明文件 `docs/.speckit/validate-baseline.json`，Storage 自称「该数据文件」、PA7 又称「本仓不创建」。按 plan.md:37 字面，「新声明文件是否属被禁的新数据文件」存在两种读法。
- evidence: plan.md:37 原文；plan.md:32、:48（PA7）、:18、:71；`grep -n '数据文件' plan.md` → :32/:37/:48/:71。
- propagation_surface: `FR-019 / C-08、C-16、C-28（cross-domain）→ 验收判定`

## 汇总（第 2 轮）

| 严重度 | 第 1 轮 | 闭合 fixed | 仍开 residue | 第 2 轮新发现（r2-a2-F） |
|--------|---------|------------|--------------|--------------------------|
| CRITICAL | 0 | 0 | 0 | 0 |
| HIGH | 1 | 1（a2-F001） | 0 | 0 |
| MEDIUM | 4 | 0 | 4（a2-F002/003/004/005） | 0 |
| LOW | 4 | 0 | 4（a2-F006/007/008/009） | 0 |
| 合计 | 9 | 1 | 8 | 0 |

按类别（residue）：inconsistency 3（F002/F005/F006）· coverage gap 1（F003）· underspecification 2（F004/F007）· ambiguity 2（F008/F009）。

## 已检无发现项（含证据）

- **Decision Tensions**：确定器 exit 0 / status ok / 3 records / 六标签全 pass / channel.high 0；段位 53→94→131；T-001…T-003 标题与六字段齐备（`grep -n '^### T-' plan.md` → :98/:109/:120）。
- **Constitution Check 结构**：26 行 I…XXVI 按序、`26/26 rows Pass`（plan.md:90）、Complexity Tracking N/A（plan.md:402）；表与宪法原文逐条一致性属 cross-domain（宪法未读），仅证表内结构与计数自洽。
- **EAS / Mirror Obligations**：EAS 22 行四类计数自洽；Mirror Obligations 4 组 source→mirror 与 1 组 no-mirror 行在 plan.md:206–212 与 feature-ref.md:34–40 路径逐字一致；编辑前基线计数四文件一致（23/540/163/20/140/140 + 六条 projection ok：plan.md:204、feature-ref.md:28–32、research.md:62–63）。
- **Fact Impact Sweep**：12 段四字段齐备；命中条数与条目自洽（见上）；命中复跑涉及 `tests/`（cross-domain）本包未复测。
- **Execution Premises**：EP-001…EP-006 密集唯一；Status 仅 verified/unverified（EP-003 `unverified`）；Decision 列全 `—`。
- **Inherited Blockers**：`**Dependency artifacts (declared, never implied)**` 起首，5 条依赖各带 detail + verification 路径；抽取读数 11 行（069×6、077×3、124×1、125×1）与表行 1–11 逐字对应；行 12 为 `—` 哨兵零读数行；Carrier 列与 not-applicable 相符。
- **实体/不变量/校验规则与契约 ID 映射**：E=11 / I=10 / V=14；FR 行 20、SC 行 10；FR→条款覆盖 C-01…C-28 全 28 条且文件归属零错配；data-model 唯一契约引用 `C-14`（:95）落在 validate-baseline 段（与 FR-010 映射一致）；quickstart 引用 C-25(e)/(d) 与 SC→证据行一致。
- **Research 结构**：Q1…Q9 共 9 节；M-id 缺失项已归 a2-F007；Q8 边界确认与 plan Summary 不冲突。
- **Quickstart S-1/S-2/S-4**：S-1 四项读数与 E-10 字段一致（含修复后的同日/跨日日轴）；S-2 两条命令与 research M-02/M-06 一致；S-4 步骤与 E-8/E-9/V-07…V-10 行为一致。
- **覆盖链 plan→tasks**：`tasks.md` 属读域外（cross-domain），本包不判定其覆盖闭合。
- **验证边界**：本包为分析包而非验证器；residue 全为 MEDIUM/LOW（无 CRITICAL/HIGH 残留），按口径跳过验证波。
