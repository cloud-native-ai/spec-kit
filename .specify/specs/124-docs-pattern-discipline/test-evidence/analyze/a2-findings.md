# analyze-a2 findings — 124-docs-pattern-discipline

- Package: `analyze-a2` · Line: `124-docs-pattern-discipline` · Run: `r20261211T040000Z-124a`
- Date: 2026-12-11 · Mode: 严格只读（未修改制品、未派发、未写状态脊）
- 读域（判定依据）: `plan.md`(352 行) · `data-model.md`(122 行) · `quickstart.md`(60 行) · `feature-ref.md`(92 行)；缩写均指 `.specify/specs/124-docs-pattern-discipline/<file>`
- 口径: `skills/internal/analyze-artifacts/SKILL.md` + `references/detection-and-severity.md` + `references/validation-and-report.md`（仅方法；不作事实判定依据）
- 结论: **9 findings** — CRITICAL 0 · HIGH 2 · MEDIUM 5 · LOW 2。HIGH 行的独立验证波归编排者，本包不含验证结论。

## Findings

### a2-F001 · HIGH · F inconsistency — R1 两问判定在 owner=none 上同时产出「禁止」与「允许」

- id: `a2-F001`
- severity: `HIGH`
- category: `F · inconsistency（跨句矛盾）`
- artifact: `data-model.md:27`（E-2 判定句）· `data-model.md:96`（I-02 三态函数）· `quickstart.md:12-16`（S-1 三条 bullet）
- statement: E-2 把 `owner=none → 不得入文` 与 `任一为假 → 非具体事实（允许）` 并列为两条独立结论；但 owner 问的定义是「唯一可指认 owner 是否存在」（`data-model.md:27`），owner=none 即 owner 问为假，同一输入（owner=none，漂移问任意）同时落入「禁止」与「允许」。I-02 宣称的「三态函数」未给出该输入类的唯一归属；quickstart S-1 又写「两问皆真但无法指认唯一 owner → MUST NOT 入文」，与「两问皆真 ⇒ owner 可指认」的定义相抵。
- evidence（可复算）: 原句见 `data-model.md:27`："两问皆真 → 具体事实；`owner=none` → 不得入文；任一为假 → 非具体事实（允许）。"；`data-model.md:24` 定义 owner 字段 "唯一可指认的 owner；`none` 表示指认不出"；`quickstart.md:15` 原句："两问皆真但无法指认唯一 owner → 该事实 MUST NOT 入文"。真值表（O=owner 问，D=漂移问）：
  | O | D | 按句 2 | 按句 3 | 是否一致 |
  |---|---|---|---|---|
  | T | T | 具体事实 | 具体事实 | 一致 |
  | T | F | —（不触发） | 非具体事实（允许） | 一致 |
  | F | T | 禁止（owner=none） | 允许（任一为假） | **冲突** |
  | F | F | 禁止（owner=none） | 允许（任一为假） | **冲突** |
  仅凭读域内两文件即可复算，无需外部输入。
- propagation_surface: 计划 → 任务 / 实现：`docs/concepts/documentation-model.md` §R1 规范正文（implement 写入）与 I-02 的两复核者判定口径
- cross-domain: no

### a2-F002 · HIGH · F inconsistency — R2 索引「规则 owner」出现两处声明，单一 owner 裁决不可唯一落地

- id: `a2-F002`
- severity: `HIGH`
- category: `F · inconsistency（所有权声明冲突）`
- artifact: `data-model.md:63`（E-7）· `data-model.md:97`（I-03）· `plan.md:105`（T-002 decision）· `plan.md:16`（Summary R2）· `feature-ref.md:17`（create-docs 交付形态）
- statement: E-7 声明「`owner = docs root index layer`；**规则 owner = create-docs Desired-State Baseline（按指针）**；维护者 = `/speckit.docs` reconcile」，而同一 R2 纪律的规范正文被 I-03 / T-002 / SC-002 声明为全仓唯一落点 `docs/concepts/documentation-model.md`。读域四文件未定义「规则」与「规范正文」的边界，也未说明 create-docs 将新增的「baseline 非编号索引义务段落」是纯指针还是义务正文。读法 A（create-docs 拥有规则）⇒ R2 规则出现第二 owner，与「计数 = 1」相抵并触宪法 XIV；读法 B（create-docs 仅按指针引用）⇒ E-7 的「规则 owner =」标签失实。现状下「R2 单一 owner 是否唯一落地」不可判定。
- evidence（可复算）: `data-model.md:63` 原文："`owner = docs root index layer`：根入口 `README.md` 导航（索引全部 `docs/`）+ 各区域 `index.md`；规则 owner = create-docs Desired-State Baseline（按指针）；维护者 = `/speckit.docs` reconcile。"；`data-model.md:97`："R1 与 R2 的规范正文计数 = 1，落点唯一（`docs/concepts/documentation-model.md`）（SC-001/SC-002）。"；`plan.md:105`："裁决句与 Map 角色句只落 owner 页 R2 节"；`feature-ref.md:17`：create-docs 修改 = "baseline 非编号索引义务段落 + Reconcile Loop R2/R6 增量；指针引用 owner"。将「规则」代入两条声明即得相反的 owner 结论。
- propagation_surface: 计划 → 任务 / 实现：`skills/external/create-docs/SKILL.md` 义务段的落笔判据 + SC-002「计数 = 1」验收检索口径
- cross-domain: no

### a2-F003 · MEDIUM · B ambiguity — R2 根入口「索引全部 docs/」的必备覆盖（平铺全量 vs 分层入口）无唯一读法

- id: `a2-F003`
- severity: `MEDIUM`
- category: `B · ambiguity`
- artifact: `data-model.md:63`（E-7 根入口括注）· `plan.md:16`（R2 析取可达句）· `data-model.md:58`（E-6 target）· `data-model.md:115`（V-08 孤儿判定）· `plan.md:303`（EP-006 读数）
- statement: E-7 把 docs 根索引层描述为「根入口 `README.md` 导航（索引全部 `docs/`）+ 各区域 `index.md`」，但 R2 的可达规则是析取的（README **或**所属区域 index 任一到达）。若读作「README 直接索引每一份 docs 文档」，区域 index 层即冗余，且与基线现状（4 处 index.md、孤儿 79/95）不可调和；若读作「README 作为根入口覆盖整个 docs 空间（分层导航）」，则「索引全部 docs/」为失实表述。该读法决定 create-docs 索引义务段的对象与孤儿守卫的「直达」单位，读域内无法消解。
- evidence（可复算）: `data-model.md:63`："根入口 `README.md` 导航（索引全部 `docs/`）+ 各区域 `index.md`"；`plan.md:16`："每份文档可被根入口 `README.md` 或所属区域 `index.md` 到达（无孤儿）"；`data-model.md:58`：target "解析到存在的文档文件（目录链接 ≠ 文件直达）"；`data-model.md:115`：V-08 "不被根入口/区域 index 直达的文档 → 孤儿红"；`plan.md:303`："4 处 index.md；孤儿 79/95"。两组表述的析取/全量语义在文本上不可同时成立。
- propagation_surface: 计划 → 实现：`docs/concepts/documentation-model.md` §R2 正文 + create-docs 索引义务段 + 孤儿面守卫的判定对象
- cross-domain: no

### a2-F004 · MEDIUM · F inconsistency — 语料规模在读域内出现 91 / 95 / 99 三个分母且无换算声明

- id: `a2-F004`
- severity: `MEDIUM`
- category: `F · inconsistency（计数漂移）`
- artifact: `plan.md:128`（T-004 antithesis）· `plan.md:303`（EP-006）· `plan.md:267`（F6 标题）
- statement: 同一「语料」对象在三处被量化出三个数：T-004 写「91 份正式文档」，EP-006 的 reader 面分母为 95（Readers 1/95、孤儿 79/95），F6 又把「语料计数」枚举为 `91` / `99`。文中未给出三者的集合差异或换算关系；`99−4=95`、`95−4=91` 的推演在本包内成立但无任何声明支撑，F6 的事实冲击面也未扫描 `95`。读者无法复算「补声明」「Readers 比例」「扫描计数」各自对应哪个人群。
- evidence（可复算）: `plan.md:128`："为 91 份正式文档补声明、为缺失区域补 `index.md`、修断链"；`plan.md:303`："Readers 1/95；4 处 index.md；孤儿 79/95"；`plan.md:267`："### F6 — count: 语料计数 `91` / `99`"。三句逐字比对即可复现三个分母并确认无换算定义。
- propagation_surface: `none`（叙述性数字；冻结基线由引擎实测定义范围，不由此数继承）
- cross-domain: no

### a2-F005 · MEDIUM · F inconsistency — SC-007 证据命令丢失 `--only` 作用域，与编辑前基线不可同面比较

- id: `a2-F005`
- severity: `MEDIUM`
- category: `F · inconsistency（证据口径前后不一致）`
- artifact: `feature-ref.md:72`（SC-007 证据行）· `plan.md:207`（基线命令）· `quickstart.md:44-49`（S-3 命令与判据）· `feature-ref.md:32`· `plan.md:211-213`（Mirror Obligations 逐对核对）
- statement: SC-007 的证据行把编辑后核对写成未加作用域的 `sync-mirrors.py --check`，而编辑前基线、quickstart S-3 与 Mirror Obligations 的核对命令均以 `--only skills/external/create-docs --only skills/external/improve-docs` 采集。两次运行检查面不同，失败对集合的差集不可直接比较：未触达镜像对若报红会被误读为「新增漂移」。
- evidence（可复算）: `feature-ref.md:72`："编辑前后 `regen-command-copies.py --check` 与 `sync-mirrors.py --check` 输出对（失败对集合）"；`plan.md:207` 基线："`sync-mirrors.py --check --only skills/external/create-docs --only skills/external/improve-docs` → rc 0（8 files byte-identical）"；`quickstart.md:44` 命令同带 `--only`，`:49` 判据为 "重跑上两条命令…无新增漂移"。命令串逐字对比即得比较面不一致。
- propagation_surface: 计划 → 实现 / 评审：SC-007 的 verification 证据记录（失败对集合差）
- cross-domain: no

### a2-F006 · MEDIUM · C underspecification — SC-001/SC-002 的「计数 = 1」证据行缺检索域与合法重复判别

- id: `a2-F006`
- severity: `MEDIUM`
- category: `C · underspecification（验收证据不可复算）`
- artifact: `feature-ref.md:66`（SC-001）· `feature-ref.md:67`（SC-002）· `data-model.md:97`（I-03）· `plan.md:39-40`（PA2）
- statement: SC-001/SC-002 的证据行只写「规范正文计数检索记录（review）」「计数 = 1 检索记录（review）」，未声明检索范围与合法重复的排除规则。读域内可见的同句重复至少三处：plan.md PA2 的逐字引句、PA2 声明由契约 C-15 拥有的正文、守卫测试钉值（PA2 明示 OSOT 合法重复）。按全仓检索计数必然 > 1；要得到「1」必须先声明「规范正文」的检索域与测试钉值豁免，读域内两者皆无。
- evidence（可复算）: `feature-ref.md:67`："owner 页 R2 节结构地标 + 裁决句定位 + 计数 = 1 检索记录（review）"；`data-model.md:97`："规范正文计数 = 1"；`plan.md:39`："裁决句逐字含 `The docs root index layer is the single machine-readable index.`"；`plan.md:40`："守卫测试字面量 = 测试钉值，OSOT 合法重复"。将这三处计为命中即得 ≥3。
- propagation_surface: 计划 → 评审：SC-001 / SC-002 的验收检索记录（review 证据）
- cross-domain: yes — SC-001/SC-002 的规范定义与测量来源在 `requirements.md`（域外）；本行只判定读域内证据行不足以支撑「计数 = 1」

### a2-F007 · MEDIUM · F inconsistency — PA5 把「零新增失败名」绑定到 SC-007/SC-010，SC→证据表无此载体

- id: `a2-F007`
- severity: `MEDIUM`
- category: `F · inconsistency（SC 归属与证据载体失配）`
- artifact: `plan.md:43`（PA5）· `feature-ref.md:72`、`feature-ref.md:75`（SC-007 / SC-010 证据行）· `plan.md:27`（失败名基线冻结）
- statement: PA5 声明「SC-007 / SC-010 的测试侧『零新增失败名』以该冻结基线为 referent」，但 feature-ref 的 SC→证据表里 SC-007 只列 regen/sync 输出、SC-010 只列变更集检查 + 冻结语料基线 + 名称级集合差，两行均无失败名基线的载体。二者必居其一：PA5 越指（该判据不属于这两个 SC），或证据表缺行。读域内无法裁定归属。
- evidence（可复算）: `plan.md:43`："SC-007 / SC-010 的测试侧「零新增失败名」以该冻结基线为 referent"；`feature-ref.md:72`（SC-007）= regen/sync 输出对；`feature-ref.md:75`（SC-010）= 变更集 R1/R2 检查 + 冻结基线 + 名称级集合差。逐项比对无交集载体。
- propagation_surface: 计划 → 实现 / 评审：SC-007 / SC-010 的失败名证据与 `verification.md`
- cross-domain: yes — 需 `requirements.md` 的 SC-007/SC-010 原文裁定该判据归属

### a2-F008 · LOW · F inconsistency — 必需声明的名称漂移：「Readers/Purpose」vs 标记 `**Reading scenario**:`

- id: `a2-F008`
- severity: `LOW`
- category: `F · inconsistency（命名漂移，语义仍可对上）`
- artifact: `plan.md:16`、`plan.md:18`（Readers/Purpose）· `feature-ref.md:15`（Readers/Purpose 两行）· `data-model.md:49-50`（E-5 两标记）· `plan.md:39`（PA2 两标记）
- statement: 交付描述三处把开头的两行声明称为「Readers/Purpose」，而 E-5 与 PA2 钉住的第二个标记是 `**Reading scenario**:`。按「Purpose」检索不会命中实际标记；实现虽由 PA2 字面量兜底，评审与检索口径仍可能落空。
- evidence（可复算）: `plan.md:16`："文档开头声明 Readers/Purpose（复用既有 reader 面两行标记）"；`feature-ref.md:15`："Readers/Purpose 两行"；`data-model.md:50`：`scenario_line` 约束为 "`**Reading scenario**:` + 非空值"。读域内以 `Purpose` 检索，无一处落在行首标记位。
- propagation_surface: `none`（实现字面量由 PA2 钉住）
- cross-domain: no

### a2-F009 · LOW · F inconsistency — quickstart S-1 示例行的反引号嵌套破损

- id: `a2-F009`
- severity: `LOW`
- category: `F · inconsistency（示例呈现与行文法不一致）`
- artifact: `quickstart.md:13`
- statement: 允许示例把完整指针行写成内外两层同长反引号，Markdown 配对后渲染为「代码段 `Source: ` + 裸路径 + 空代码段」，未呈现 E-3 要求的「字面量标记 + 反引号路径」完整形态；读者照抄会得到与 E-3 行文法不一致的写法。
- evidence（可复算）: `quickstart.md:13` 原行含 4 个反引号："`Source: `docs/concepts/documentation-model.md#r2-navigation-and-index-discipline``"；`data-model.md:34` 定义 path 为「反引号路径」；`data-model.md:39` 行文法要求恰一个 owner 引用。按 CommonMark 配对规则复现渲染即得半代码化示例。
- propagation_surface: `none`（示例，非规范正文）
- cross-domain: no

## 各 pass 结果（读域内）

- **A duplication — 0**：PA2 测试钉值（`plan.md:40`）、规格/研究/data-model 作为设计来源（`plan.md:71`，A-12 例外 iv）与机器再生成副本（`feature-ref.md:21,27-30`）均落在 OSOT 合法重复类内；未发现未声明的重复。
- **B ambiguity — 1**（a2-F003）。
- **C underspecification — 1**（a2-F006）。
- **D constitution — 0**（域内）：X / XIV / XV / XVII / XIX 行（`plan.md:67,71,72,74,76`）与读域事实一致，未建立违宪；a2-F002 留有条件性 XIV 牵连——若采用「create-docs 拥有规则」读法即为 CRITICAL，故该行停在 F/HIGH 而不判 D。
- **E coverage — 0**（域内）：FR→主条款 23/23（`feature-ref.md:38-60`，C-01…C-23 双射）；SC→证据载体 10/10（`feature-ref.md:66-75`）；V-01…V-12 覆盖五面（`data-model.md:106-119`）。任务侧覆盖率与 `[Gap]` 清点属域外（tasks.md / checklists），不在本包判定。
- **F inconsistency — 7**（a2-F001、F002、F004、F005、F007、F008、F009）。
- **G feature linkage — 0**：Feature 124 的 ID / 名称 / 规格路径在 `plan.md:3-4,59` 与 `feature-ref.md:3-8,90-91` 一致；跨特性边界 6 行（`feature-ref.md:79-87`）与 Inherited Blockers 依赖集（`plan.md:311-316`）同集合。注册表文件内容域外，未核验。
- **H checklist — 未运行**：`checklists/**` 不在读域；按口径记录为显式 skip，由持有该域的包/门执行计数与处置标记核验。
- **I decision tension — 结构面通过**：`## Decision Tensions`（`plan.md:88`）位于 `## Constitution Check`（`:48`）与 `## Project Structure`（`:136`）之间；T-001…T-004 唯一递增（`:92,103,114,125`），六字段与双极约束齐备。`validate-decision-tensions.py` 需 `--spec` 目录（会读 `requirements.md`，域外），本包未运行；expected_sacrifice 的测量源解析与 `SC-00X Source ↓` 记号不在本包判定。

## 覆盖与链接摘要（读域内）

| 面 | 读数 | 来源 |
|----|------|------|
| FR → 主条款 | 23/23（C-01…C-23 双射） | `feature-ref.md:38-60` |
| SC → 证据载体 | 10/10 | `feature-ref.md:66-75` |
| V 规则 → 守卫五面 | 5/5 面均有规则 | `data-model.md:106-119` |
| 任务覆盖 | 域外（cross-domain） | `tasks.md` 未读 |

## 指标

| 维度 | 值 |
|------|----|
| Total findings | 9 |
| CRITICAL / HIGH / MEDIUM / LOW | 0 / 2 / 5 / 2 |
| Category 分布 | B 1 · C 1 · F 7 |
| 有下游传播面 / `none` | 7 / 2 |

**Systemic observation**（聚合、不改单行严重级）：R1/R2 的「规范正文 / 规则 / 义务段落 / 索引层」四类载体在读域内没有一张「载体-owner-检索域」定义表，a2-F001、a2-F002、a2-F003、a2-F006 同源于此；建议在 owner 页正文落笔前补该定义表，作为评审与计数检索的共同基座。

## 域界（未判定项）

`requirements.md`、`tasks.md`、`contracts/**`、`checklists/**`、`research.md`、语料文档与注册表实体均未读取，未用作判定依据；涉及它们的裁定行已标 `cross-domain`，交编排者合并处理。

## Anomalies

未发现异常。
