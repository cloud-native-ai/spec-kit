# analyze-a2 — 有界只读分析发现报（129-docs-evidence-gate）

- line: `129-docs-evidence-gate` · run: `r20261216T075246Z-129a` · package: `analyze-a2` · round: 1（全严重度集合；MEDIUM/LOW 本包不验证）
- date: 2026-12-16
- read domain（判定仅以此 5 份为据）:
  - `.specify/specs/129-docs-evidence-gate/plan.md`
  - `.specify/specs/129-docs-evidence-gate/data-model.md`
  - `.specify/specs/129-docs-evidence-gate/quickstart.md`
  - `.specify/specs/129-docs-evidence-gate/feature-ref.md`
  - `.specify/specs/129-docs-evidence-gate/research.md`
- caliber owner consumed: `.specify/skills/internal/analyze-artifacts/SKILL.md` + `references/detection-and-severity.md` + `references/validation-and-report.md`；指针规则 owner: `shared/guidelines/decision-tension.md`、`shared/guidelines/closed-set-claims.md`、`shared/guidelines/one-source-of-truth.md`、`shared/workflow/objective-analysis-gate.md`、`shared/workflow/acceptance-hardening.md`（§ Execution Premises / § Inherited Blockers）、`shared/guidelines/fast-fail.md`。
- write scope: 仅本文件。未修改任何既有文件；未提交/推送/切换分支/写状态脊。

## 只读读数（可复算）

- Decision Tensions 确定性校验器（口径 owner 指定消费源）：
  `python3 .specify/scripts/python/validate-decision-tensions.py --spec .specify/specs/129-docs-evidence-gate --json`
  → exit 0；`status: ok`；`scanned: {lines: 419, records: 3}`；六标签 `dtr-anchor` / `dtr-section-missing` / `dtr-record-incomplete` / `dtr-tension-id` / `dtr-rejected-form` / `expected-sacrifice-unmapped` 全 pass（count 0，severity 0）；`channel: {value_domain: HIGH-or-0, high: 0}`；`findings: []`。
  位置复核（读域内）：`## Constitution Check`（plan.md:53）→ `## Decision Tensions`（plan.md:94）→ `## Project Structure`（plan.md:131）；记录 T-001/T-002/T-003（plan.md:98/109/120）六字段 + `pole_a`/`pole_b` 子行齐备。
- 结构计数（读域内，可复算）：data-model E-1…E-11 = 11（`grep -c '^### E-' data-model.md` → 11）；I-01…I-10 = 10；V-01…V-14 = 14；feature-ref FR 行 = 20（FR-001…FR-020 密集）；SC 行 = 10（SC-001…SC-010）；FR→条款映射覆盖 C-01…C-28 全部 28 条（`awk '/^## FR → 条款映射/{f=1} /^## SC → 证据映射/{f=0} f' feature-ref.md | grep -o 'C-[0-9][0-9]' | sort -u` → 28 ids）；Constitution Check 行 = 26（I…XXVI；`26/26 rows Pass`，plan.md:90）；EAS 表行 = 22（`awk 'NR>=175 && NR<=199' plan.md | grep -c '^\| \`'` → 22）；镜像基线计数四文件一致（23/540/163/20/140/140 + 六条 projection ok：plan.md:204、feature-ref.md:28-32、quickstart.md:30、research.md:62-63）。
- 未在本包运行/无法以读域判定（cross-domain，未读内容作判定依据，仅标名）：`requirements.md`（FR/SC 正文、Measurement Sources、Clarifications）、`contracts/*.md`（C-01…C-28 条款正文）、`tasks.md`、`test-evidence/*`、注册表 `.specify/features*`、`.specify/constitution.md`、两个引擎源码与 `tests/`。因此本包不判定：plan→tasks 覆盖闭合、契约条款是否表达其 FR、registry 状态记录、Constitution Check 表与宪法原文逐条一致性、Fact Impact Sweep 命中复跑、SKILL §3 `account-clause-coverage.py` 的覆盖会计。

## Findings（9 条：C 0 / H 1 / M 4 / L 4）

### a2-F001
- id: `a2-F001`
- severity: `HIGH`
- category: `inconsistency`
- artifact: `.specify/specs/129-docs-evidence-gate/data-model.md:143`（V-07）vs `data-model.md:74`（E-7 `note`）、`data-model.md:93`（E-9 `added`）、`data-model.md:146`（V-10）
- statement: V-07 把「空串」列为基线文件/条目 schema 闭合校验的 exit 2 输入错误且未限定字段；但 E-7 明定条目 `note` 可为空串，V-10 与 E-9 明定 `update-baseline` 缺省写出 `note = --note 或 ""`。同一对象（E-7 `note` 字段的空串取值）被两条规则赋予互斥判据：按 V-07 字面，刚由 `update-baseline` 写出的合法基线（未传 `--note`）再交给 `validate --baseline` 会因「空串」被 exit 2 拒绝。应将 V-07 的「空串」限定到 `kind`/`path`/`detail`（E-7:71-73 的「非空字符串」三项）。
- evidence: `grep -n '空串\|可为空串\|`--note` 或' data-model.md` → `:74`（E-7 note「可为空串；更新时留存条目原样保留」）、`:93`（E-9 added「`note` 取 `--note` 或 `""`」）、`:143`（V-07「缺失、多键、空串、错误类型 → exit 2」）、`:146`（V-10「新增条目 `note` = `--note` 或 `""`」）；`:71-73` 定义 kind/path/detail 为「非空字符串」。
- propagation_surface: `data-model V-07 → contracts/validate-baseline.contract.md（cross-domain）→ tasks.md / implement（docs-utils.py validate 校验实现与 C-25(d) 守卫用例）`

### a2-F002
- id: `a2-F002`
- severity: `MEDIUM`
- category: `inconsistency`
- artifact: `.specify/specs/129-docs-evidence-gate/plan.md:42`、`plan.md:92`；`.specify/specs/129-docs-evidence-gate/data-model.md:102-106`；`.specify/specs/129-docs-evidence-gate/quickstart.md:19`
- statement: 「gate-then-commit 读数」在 plan 两处称「读数三元组」，但 data-model E-10 实际定义四项读数（`exit_code` / `face_status` / `finding_set` / `degradation_set`，均标「四项读数之一」），并在 E-10 `order` 自注 `requirements.md` FR-012 Q4 称「读数三元组」而「对应下列四项」；quickstart S-1 亦写「四项读数一致」。名称（三）与可判定字段数（四）不一致，实施/断言存在按三项实现或与四项对不齐的读法。
- evidence: `grep -n '三元组\|四项' plan.md data-model.md quickstart.md` → plan.md:42（PA1「gate-then-commit 读数三元组（Q4）」）、plan.md:92（「…基线日期、读数三元组、生命周期输出字段」）；data-model.md:102（「…FR-012 Q4 称「读数三元组」，对应下列四项」）与 :103-106（四行「四项读数之一」）；quickstart.md:19（「四项读数一致——退出码、evidence face 状态、finding … 集与 degradation … 集」）。
- propagation_surface: `tasks.md / implement（gate-then-commit 读数断言集，cross-domain）`

### a2-F003
- id: `a2-F003`
- severity: `MEDIUM`
- category: `coverage gap`
- artifact: `.specify/specs/129-docs-evidence-gate/feature-ref.md:19`、`feature-ref.md:71-80`；`.specify/specs/129-docs-evidence-gate/plan.md:196`；`.specify/specs/129-docs-evidence-gate/quickstart.md:48`、`quickstart.md:72`
- statement: plan 与 feature-ref 称新守卫承载「C-25 八类用例（SC-001…SC-008、SC-010）」（8 类 vs 括号内列出 9 个 SC id），但 SC→证据映射只把 C-25(a)…(e) 绑给 SC-001…SC-005；SC-006 / SC-007 / SC-008 / SC-010 四行的条款列不含任何 C-25 子项，C-25(f)…(h) 三类与这些 SC 的对应关系在读域内不存在。从 SC 到守卫类别的验证链在 (f)…(h) 处断开，且「8 类」与「9 个 SC id」无法逐一核对。
- evidence: `grep -o 'C-25([a-z])' feature-ref.md | sort -u` → `C-25(a)`…`C-25(e)`（5 个，仅出现于 feature-ref.md:71-75）；`grep -n 'C-25' feature-ref.md plan.md quickstart.md` → feature-ref.md:19（「C-25 八类用例（SC-001…SC-008、SC-010）」）、plan.md:196（同）、quickstart.md:48/72（只钉 C-25(e)/(d)）；feature-ref.md:76-80 的 SC-006/SC-007/SC-008/SC-009/SC-010 行均无 C-25 子项。
- propagation_surface: `tasks.md / implement（守卫用例清单与 SC-006/SC-007/SC-008/SC-010 的验证映射，cross-domain）`

### a2-F004
- id: `a2-F004`
- severity: `MEDIUM`
- category: `underspecification`
- artifact: `.specify/specs/129-docs-evidence-gate/plan.md:37`、`plan.md:88`、`plan.md:92`、`plan.md:171`、`plan.md:415`
- statement: Constraints 的包含性声明以类「本特性规格子树证据类」为允许差异集成员、并要求允许集之内「通过结构不变量」，但该类在读域内无闭合成员定义亦无漂移守卫（唯一落点 plan.md:415 仅给 `test-evidence/` 与四个示例文件名），「结构不变量」全文只在 plan.md:37 出现一次且未点名任何不变量；同时 Expected Artifact Set 自述「enumerate every artifact this spec creates or modifies」（plan.md:171），表内却只有 22 个具名仓内路径、未列入已被本 plan/feature-ref 引用的 `test-evidence/` 证据文件（SC-009 的 `test-evidence/verbatim-check.txt` 等）。依 `closed-set-claims.md` 五要件（要件 3 手写清单须配漂移守卫；要件 5 未定义聚合词须定义或删除），仅凭 plan 无法机械重算允许差异集，规格子树内非 EAS 类（如 `checklists/`）的归类亦无从判定。cross-domain 的 SC-010 / 契约可能另给定义（本包未读）。
- evidence: `grep -n '规格子树证据类\|结构不变量' plan.md` → 37（两类词同句）、88、92、415；`grep -n '结构不变量' plan.md` 仅 37 一行；`awk 'NR>=175 && NR<=199' plan.md | grep -c '^| \`'` → 22（EAS 具名行，无 test-evidence 行）；`grep -n 'test-evidence' plan.md feature-ref.md` → plan.md:33/47/50/51/78/79/414/415/419、feature-ref.md:69/79。
- propagation_surface: `SC-010 验收与 implement 变更集验证（cross-domain）`

### a2-F005
- id: `a2-F005`
- severity: `MEDIUM`
- category: `inconsistency`
- artifact: `.specify/specs/129-docs-evidence-gate/plan.md:71`（Constitution Check 行 IX）vs `plan.md:16`（Summary）、`data-model.md:146`（V-10）、`data-model.md:148`（V-12）、`research.md:110`（D-4）
- statement: Constitution Check 行 IX（Framework Scope Discipline）的通过证据写「复用既有引擎动作、镜像与测试入口；只补最小规则句与一个基线声明文件路径」，但设计本身向 docs-utils 新增动作 `update-baseline`、两个新旗标（`--baseline` / `--note`）及基线分类/更新逻辑——既非「复用既有动作」，也不止「一条文件路径」。门禁行的合规证据与 Summary/数据模型/研究相抵，复核者按该证据无法确认 IX 行陈述成立。
- evidence: plan.md:71（行 IX 证据原文）；plan.md:16（Summary「显式入口 `--action update-baseline` 输出 `added`/`removed`/`retained`…」）；data-model.md:146（V-10 `update-baseline` 缺省路径/幂等）、data-model.md:148（V-12「新旗标 `--baseline`、`--note` 与新动作 `update-baseline` 进入声明选项词表与 `--help`」）；research.md:110（D-4「`update-baseline` 显式冻结/更新」）。
- propagation_surface: `plan Constitution Check 表 → review 阶段同表复核（plan.md:57 声明）`

### a2-F006
- id: `a2-F006`
- severity: `LOW`
- category: `inconsistency`
- artifact: `.specify/specs/129-docs-evidence-gate/research.md:88`（标题）vs `research.md:90-118`（正文条目）
- statement: research Q7 标题写「四项关键设计裁决」，正文却列出 6 项（D-1…D-6）：标题计数与正文条目数不一致（D-5 owner 接线、D-6 守卫与预算 也在列）。
- evidence: research.md:88「## Q7 — 四项关键设计裁决（与 requirements Clarifications Q1–Q5 一致，仅细化实现落点）」；`sed -n '88,118p' research.md | grep -c '^- \*\*D-'` → 6（D-1:90、D-2:95、D-3:100、D-4:107、D-5:113、D-6:117）。
- propagation_surface: `none`

### a2-F007
- id: `a2-F007`
- severity: `LOW`
- category: `underspecification`
- artifact: `.specify/specs/129-docs-evidence-gate/plan.md:362`、`plan.md:363`、`plan.md:381` vs `.specify/specs/129-docs-evidence-gate/research.md:5`、`research.md:12-82`
- statement: plan 的 Execution Premises 与 Inherited Blockers 引用了 M-05、M-07（EP-001 另引 docs-utils「1008 行」），但 research.md 正文只把 M-01 / M-02 / M-03 / M-04 / M-06 / M-08 绑定到具体 Q 或读数（research.md:5 仅以范围「M-01…M-08」指向 cross-domain 的 `test-evidence/research-measurements.txt`）；读域内无法把 M-05、M-07（及「1008 行」）解析回 research 的任何一条实测，证据锚点在 research 文档内缺失。
- evidence: `grep -o 'M-0[0-9]' research.md | sort -u` → M-01, M-02, M-03, M-04, M-06, M-08（无 M-05、M-07）；`grep -n 'M-05\|M-07' plan.md research.md` → 仅 plan.md:363（EP-002「M-04/M-05」）与 plan.md:381（「三源抽取读数（M-07…）」）；`grep -n '1008' plan.md research.md` → 仅 plan.md:362（「1756 / 1008 / 190 行」）。
- propagation_surface: `none`

### a2-F008
- id: `a2-F008`
- severity: `LOW`
- category: `ambiguity`
- artifact: `.specify/specs/129-docs-evidence-gate/quickstart.md:45`（前提 2）vs `quickstart.md:50-63`（S-3 命令块）；`quickstart.md:55`、`:59`、`:61`
- statement: quickstart S-3 前提 2 要求「每步提交用显式 `-c user.email=... -c user.name=...` 与 `GIT_CONFIG_GLOBAL/SYSTEM` 隔离」，但 S-3 展示的三条 `git commit`（init / content / pointer）均未携带该参数与隔离变量；步骤 2 / 5 / 6 的写文件与「内容变更提交」只有注释、步骤 6 没有可复跑的复跑命令，`doc.md` 也从未被实际创建或编辑——按展示命令照抄不能复算。另 S-3 三条 `doc-consistency-check.py` 调用带 `--format json`，该旗标在读域内（research.md:29-32 的 CLI 清单、plan、data-model）无声明记录（cross-domain 未核）。
- evidence: quickstart.md:45（前提 2 原文）；`sed -n '44,63p' quickstart.md | grep -n 'user.email\|commit -qm\|GIT_CONFIG'` → 仅命中相对行 2（前提 2）、9（L52 `git commit -qm init`）、14（L57 `git commit -qm content`）、18（L61 `git commit -qm pointer && python3 … --format json`）；`grep -n -- '--format' research.md plan.md data-model.md` 无 `--format json` 声明（仅 `--format=%cs`/`--format=%H…` git 参数与 plan.md:15 的格式串）。
- propagation_surface: `tasks.md / implement（S-3 fixture 与 C-25(e) 守卫用例的复算脚本，cross-domain）`

### a2-F009
- id: `a2-F009`
- severity: `LOW`
- category: `ambiguity`
- artifact: `.specify/specs/129-docs-evidence-gate/plan.md:37` vs `plan.md:32`、`plan.md:48`、`plan.md:18`、`plan.md:71`
- statement: Constraints 写「零新机制/服务/数据文件（FR-019）」（无限定范围），与 Summary「零新命令/服务/登记系统」（plan.md:18）、行 IX「第二分类数据文件」（plan.md:71）措辞不一致；而本线明确新增消费项目声明文件 `docs/.speckit/validate-baseline.json`，Storage 自称「该数据文件」、PA7 又称「本仓不创建」。按 plan.md:37 字面，「新声明文件是否属被禁的新数据文件」存在两种读法，影响 FR-019（→ C-08/C-16/C-28）的验证判定。
- evidence: plan.md:37（「…零新机制/服务/数据文件（FR-019）；…」）；plan.md:32（「Storage: 消费项目内单一 JSON 声明文件 `docs/.speckit/validate-baseline.json`（…本仓不伪造该数据文件…）；无新框架存储…」）；plan.md:48（PA7「消费项目数据文件不入本仓」）；plan.md:18（「零新命令/服务/登记系统」）；plan.md:71（「第二分类数据文件」）；`grep -n '数据文件' plan.md` → 32/37/48/71。
- propagation_surface: `FR-019 / C-08、C-16、C-28（cross-domain）→ 验收判定`

## 汇总

| 严重度 | 条数 | ID |
|--------|------|----|
| CRITICAL | 0 | — |
| HIGH | 1 | a2-F001 |
| MEDIUM | 4 | a2-F002, a2-F003, a2-F004, a2-F005 |
| LOW | 4 | a2-F006, a2-F007, a2-F008, a2-F009 |
| 合计 | 9 | |

按类别：inconsistency 4（F001/F002/F005/F006）· coverage gap 1（F003）· underspecification 2（F004/F007）· ambiguity 2（F008/F009）。

## 已检无发现项（含证据）

- **Decision Tensions**：确定器 exit 0 / status ok / 3 records / 六标签全 pass / channel.high 0；段位 53→94→131 正确；T-001…T-003 六字段 + 双极点齐备；`expected_sacrifice` 三处分别映射 SC-003 / SC-004 / SC-001 Source ↑（validator `expected-sacrifice-unmapped` 0）。
- **Constitution Check 结构**：26 行 I…XXVI 按序、`26/26 rows Pass`（plan.md:90）、Complexity Tracking N/A（plan.md:402）与之一致；「动态派生」的源文本一致性属 cross-domain（宪法未读），本包只证表内结构与计数自洽。
- **实体/不变量/校验规则与契约 ID**：E=11、I=10、V=14；FR 行 20、SC 行 10；FR→条款表覆盖 C-01…C-28 全 28 条且各 FR 所列契约文件名与条款号段（evidence-face C-01…C-08 / validate-baseline C-09…C-16 / wiring C-17…C-22 / dual-identity C-23…C-28）逐行一致；data-model 唯一契约引用 `C-14`（data-model.md:95）落在 validate-baseline 段内，与 FR-010 映射相符。
- **Mirror Obligations**：4 组 source→mirror 与 1 组 no-mirror 在 plan.md:206-212 与 feature-ref.md:34-40 路径逐字一致；编辑前基线计数四文件一致（见上）。
- **Fact Impact Sweep**：F-1…F-11（含 F-2b）每条具 pattern/scope/command/hits；`affected: 0`；所列命中数与条目计数自洽（F-2b 7、F-3 6、F-6 17、F-7 2、F-8 2、F-9 8、F-10 3、F-11 1）；命中复跑涉及 `tests/`（cross-domain）本包未复测。
- **Execution Premises**：EP-001…EP-006 密集唯一；Status ∈ 闭域 {verified, unverified, falsified}（仅 EP-003 `unverified`，故无强制 Decision）；列集与 owner（acceptance-hardening.md § Execution Premises）逐字一致。
- **Inherited Blockers**：Dependency artifacts 块以字面 `**Dependency artifacts (declared, never implied)**` 起首，5 条依赖各带 detail + verification 两反引号路径；抽取读数 11 行（069×6、077×3、124×1、125×1）与表行 1–11 逐字对应；行 12 为 `—` 哨兵零读数行（owner 允许）；Carrier/Carrier slice 列与 not-applicable 义务相符。
- **Quickstart S-1 / S-2 / S-4**：S-1 四项读数与 E-10 字段一致；S-2 两条命令与 research M-02/M-06 读数一致；S-4 步骤与 E-8/E-9/V-07…V-10 行为一致（除 F008 所指 S-3 复算缺口与 F001 的 V-07 边界外）。
- **验证边界**：本包为分析包而非验证器；HIGH 1 条（a2-F001）的独立校验属编排者的验证波；MEDIUM/LOW 按口径跳过验证。
