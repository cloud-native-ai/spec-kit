# Analyze Findings — analyze-r2-a3（Round 2 增量复检，a3 读域）

- **Line / Run / Stage / Package / Attempt**: `123-commission-fidelity` / `r20261210T040000Z-123a` / `analyze` / `analyze-r2-a3` / `r2-a3-a2-w1`
- **Date**: 2026-12-10 · **Mode**: bounded read-only detection worker（fresh context；未派发子代理、未提交、未 push、未写状态脊）
- **口径 owner**: `skills/internal/analyze-artifacts/SKILL.md` + `references/detection-and-severity.md` + `references/validation-and-report.md`
- **读域（本轮复检）**: `contracts/`（5 文件 / 28 条款）、`tasks.md`（32 行）、`research.md`
- **基线**: 第 1 轮 `a3-findings.md`（11 条：3 HIGH / 5 MEDIUM / 3 LOW；3 HIGH 经第 1 轮独立验证波 confirmed）；修复提交 `6dbaa2290`
- **域外只读核对（仅前提核验，不作新判定）**: `requirements.md` 的 SC-002 / SC-005 / SC-006 度量口径与例外 (iv) / FR-007 / FR-008 / FR-017 / FR-025、草案节六标签形态；`data-model.md:39,45,122`（r2-a3-F002 的对端）；`scripts/bash/run-tests.sh`；`.gitignore`（r2-a3-F001 的对端）
- **写面**: 本文件（唯一；未修改任何其他文件）

**复用声明**: **a1（需求侧）与 a2（计划侧）复用第 1 轮读数**（`a1-findings.md` / `a2-findings.md`）——依据：其读域未被 `6dbaa2290` 触碰（该提交仅改 `contracts/`×5、`tasks.md`、`test-evidence/`；`1fa3d76c4` 仅新增 a1/a2 读数文件；`git log 2c0510a11..HEAD -- <a1/a2 读域路径>` 为空）。复用域路径 + sha256 见 § 1。

## 0. 头部统计

- 第 1 轮必修集（3 HIGH + 5 MEDIUM）四态：**resolved 8 / partially-resolved 0 / unresolved 0 / invalidated-by-change 0**
- 第 1 轮 LOW（附报 3 条）：resolved 3 / partially-resolved 0 / unresolved 0 / invalidated-by-change 0
- **本轮新增 5 条：HIGH 1 / MEDIUM 2 / LOW 2**（`r2-a3-F001…F005`）
- **Verdict**: 修复闭合了第 1 轮全部 8 条必修发现与 3 条 LOW；但修复在本域引入 1 条新 HIGH 与 2 条新 MEDIUM（写边界判据不可满足、C-08 与 data-model 谓词投影互斥、七例判定集灵敏度缺口），**不得读作 ready-to-implement**。新 HIGH 待编排者的独立只读验证波（本包 detection-only）。按口径 owner § Rounds（增量协议）：增量轮留开 C/H ⇒ 下一轮须转**完整复跑**或先修复并验证。

## 1. 增量复检协议字段

**Touched-loci set（`6dbaa2290` 在本域触及的 loci）**: C-05 · C-06 · C-07 · C-08 · C-17 · C-19 · C-21 · C-23 · C-25 · C-28 第 3 项 · 四份契约的守卫义务段 · tasks T003 / T008 / T010 / T011 / T012 / T013 / T022 / T024 / T030 与 Parallel Opportunities 行。

**Reused domains（path + sha256；未触碰、未重检）**:

| domain | 路径 | sha256 |
|--------|------|--------|
| a1 | `requirements.md` | `fd0b5474…8c0ad` |
| a1 | `checklists/requirements.md` · `checklists/requirements-quality-2026-12-10.md` | `e7022b66…c1e4a` · `4ac3a8b4…c935` |
| a1 | `.specify/features.md` · `.specify/features/123-commission-fidelity.md` | `00c70318…3e3e0d` · `9ab9fa92…47333` |
| a1 | `test-evidence/analyze/a1-findings.md`（读数载体） | `007067cf…102c91` |
| a2 | `plan.md` · `data-model.md` | `de737522…60ec2` · `33d21a38…593d19` |
| a2 | `quickstart.md` · `feature-ref.md` | `2b94d2f2…0826ca` · `ac8496d0…380b8` |
| a2 | `test-evidence/analyze/a2-findings.md`（读数载体） | `f040cb7b…55b2fa` |

**本轮复检文件（内容哈希，供下轮复用判定）**: `contract-test.contract.md` `f6c85b7d…5fa84` · `ledger-and-classes.contract.md` `b0612014…d793bb` · `mapping.contract.md` `633452c7…6ccc07` · `principle-and-owner.contract.md` `b34a0b8f…504681` · `scope-and-handoff.contract.md` `a4d26f3a…3cf317b` · `tasks.md` `e0a96c4c…cb1585` · `research.md` `8d875b3b…1b528e`（均未被本轮改动；research.md 未被 `6dbaa2290` 触碰）。

**Carried finding disposition（摘要）**: 11 条全部 `fixed`（逐条证据见 § 2）。

## 2. 第 1 轮发现逐条判定

### 2.1 必修集（3 HIGH + 5 MEDIUM）

| id | 第 1 轮 severity | 判定 | 闭合证据 |
|----|------------------|------|----------|
| a3-F001 | HIGH | **resolved** | C-17 规模判据唯一化：`mapping.contract.md:11` 「表体行数 MUST 恰为 6——SC-005 的「至少六」是下界，恰六时成立；>6 不合法」＋守卫义务 `:25`（行数恰 6 断言 + >6 变异方向）＋C-21⑤ `contract-test.contract.md:12`（表体行数恰六）＋T022 `tasks.md:142`（>6 或 <6 均违例）。与 DoD-3 `tasks.md:20`「只声明六个接触点」一致。跨域前提核验：SC-005 `requirements.md:305` 确为「至少含六个」下界 → 恰六合法。旧恒真式「覆盖数 = 声明数」已从 C-17 移除。 |
| a3-F002 | HIGH | **resolved** | C-23 `contract-test.contract.md:14` 重写为「不写仓库树内任何文件」＋显式边界「仓库树零写入；唯一允许的写是 pytest `tmp_path`（仓库外临时目录）内…副本」；守卫义务 `:52` 同口径；T024 `tasks.md:155` 同步（仓库树零文件写；tmp_path 例外）。原「tmp_path 腿 vs 不改任何文件」互斥已有仲裁文字。（新判据的残余缺口另立 r2-a3-F001，属新缺陷、非本行未闭合。） |
| a3-F003 | HIGH | **resolved** | C-06 `principle-and-owner.contract.md:23` 增「MUST NOT 以编号引用该原则（含草案编号 `XXV`）」＋三条可机械复算锚（① Rationale 结论句缺席；② 义务标签缺席；③ 编号缺席：全文无 `XXV` 且含「Commission Fidelity」行无独立罗马数字词元）；C-28 第 3 项 `scope-and-handoff.contract.md:18` 挂靠锚 ③；C-21⑥ `contract-test.contract.md:12`、T008 `tasks.md:95`、T011 `tasks.md:98` 同步。跨域前提核验：Rationale 结论句在草案节 `requirements.md:62` 存在 → 锚 ① 有意义；六标签按 `- **…**：` 文法可解析且恰六条（`requirements.md:55-60`，5 条带英文括注 + 1 条不带）→ 锚 ② 可实现。残余判据精度缺口另立 r2-a3-F004。 |
| a3-F004 | MEDIUM | **resolved** | C-05 `principle-and-owner.contract.md:15` 增「「仅携带」半句由 `^## ` 节标题计数恰为 5 强制——任一第六个 `## ` 节使守卫转红」；守卫义务 `:39` 增节计数断言与「新增第六个 `## ` 节」变异方向；C-21① `contract-test.contract.md:12`（`^## ` 节计数恰为 5）；T010 `tasks.md:97`（无第六节）。「仅」半句现有计划断言与灵敏度证明承载。 |
| a3-F005 | MEDIUM | **resolved** | C-06 锚 ② `principle-and-owner.contract.md:23`：标签集由草案节 `- **…**：` 解析（恰六条），守卫逐条断言字面不在 owner 文档出现；守卫义务 `:39` 增「把草案义务标签（如 `**保真台账（Fidelity ledger）**`）复制进 owner 文档」变异方向；T003 `tasks.md:81` 增草案义务标签解析；T011 `tasks.md:98` 增不转述义务标签。六标签字面与 C-26 三术语形态互为倒置（「保真台账（Fidelity ledger）」vs「Fidelity ledger（保真台账）」），无字面碰撞 → 断言可读绿。 |
| a3-F006 | MEDIUM | **resolved** | C-07 `ledger-and-classes.contract.md:11` 增「每行「语义」与「必填条件」两列 MUST 非空」；C-08 `:12` 固定全部五字段必填条件（`source_span`/`kind` 恒必填；`target_span` carried/renamed 必填、dropped 禁现；`disposition` 仅 dropped；`reason` renamed 或 excluded-with-reason）并将判定集扩为七例负例 + 一例正例；守卫义务 `:39` 同步测试钉值；T012 `tasks.md:110`、T013 `tasks.md:111` 同步。第 1 轮所指 source_span/kind/target_span 三字段必填条件与语义列非空性已闭合。（新发现：判定集灵敏度缺口 r2-a3-F003、与 data-model 的投影互斥 r2-a3-F002。） |
| a3-F007 | MEDIUM | **resolved** | C-19 `mapping.contract.md:13` 与 C-25 `scope-and-handoff.contract.md:12` 均显式点名 `.specify/specs/123-commission-fidelity/` 下设计制品（含 `contracts/`）属设计来源、不构成运行时第二 owner。跨域前提核验：SC-006 度量口径的例外 (iv) `requirements.md:297` 确逐项列出 `requirements / plan / tasks / contracts / checklists` → 契约的例外归类声明与 requirements 的允许例外集一致，自违例读法被显式边界排除。 |
| a3-F008 | MEDIUM | **resolved** | C-07 `ledger-and-classes.contract.md:11` 增「`disposition` 行的语义单元格 MUST 含限定语「丢弃处置」（与验收域的 `Disposition` 消歧；该限定义务源出 `research.md` C-D2）」；守卫义务 `:39` 增该限定语测试钉值；T012 `tasks.md:110` 增「语义含「丢弃处置」限定语」。research C-D2（`research.md:99`）的 MUST 已有条款 → 守卫 → 任务完整义务链。 |

### 2.2 第 1 轮 LOW（附报）

| id | 判定 | 闭合证据 |
|----|------|----------|
| a3-F009 | **resolved** | C-08 `ledger-and-classes.contract.md:12` 已将「与」改为「或」（「`reason` 在 `kind = renamed` 或 `disposition = excluded-with-reason` 时必填」），与负例语义一致。跨域备注：requirements FR-008 `:192` / SC-002 `:302` 仍用「与」（只读、未改，修复已披露；其负例读法同样钉死析取语义）。 |
| a3-F010 | **resolved** | C-05 `principle-and-owner.contract.md:17-18` 两节标题英文已对齐 C-26 术语形（`Fidelity ledger field closed set` / `Load-bearing classes and discriminator`）；域内旧形态「Fidelity Ledger Field Closed Set」「Load-Bearing Classes and Discriminator」零残留。 |
| a3-F011 | **resolved** | T030 `tasks.md:170` 改为 `[blockedBy: T023,T025]` 并撤 `[P]`；Parallel Opportunities `tasks.md:197` 同步；validate-tasks.py 0 warning（§ 4）。 |

## 3. 本轮新增发现（5 条）

### r2-a3-F001 · HIGH · inconsistency · 「仓库树零写入」判据与被强制的测试运行互斥（解释器字节码缓存）
- **artifact**: `contracts/contract-test.contract.md:14`（C-23 文件写边界）、`:52`（守卫义务「仓库树零写入是 C-23 与 T024 的可判定判据」）vs `:13`（C-22 先红后绿强制运行）＋`tasks.md:82`（T004 红跑）、`:154`（T023 全模块运行）、`:155`（T024 审计）
- **statement**: 新判据把边界定义为「仓库树（工作树根起的全部跟踪与未跟踪路径）零写入」。但 C-22/T004/T023 强制经唯一入口运行 pytest；CPython 导入测试模块即在 `tests/contract/__pycache__/` 写入 `.pyc`（新模块首次运行必写），该路径是**未跟踪路径**（被 `.gitignore` 忽略但存在于工作树）。字面读法下：判据严格不可满足，而运行又被另一条款强制——审计要么照字面判违例，要么做无文字依据的豁免（主体读法：禁令只约束测试自身代码、解释器缓存不算「测试写」）。两种读法共存且无仲裁文字——与 a3-F002 同一缺陷类（HIGH，按第 1 轮先例）。
- **evidence**（可复算）: `tests/contract/__pycache__/test_anchor_definitions.cpython-311-pytest-8.4.2.pyc` 实存（mtime 2026-12-10 12:39，证明该机制在本仓生效）；`grep -n 'PYTHONDONTWRITEBYTECODE\|-B \|no:cacheprovider' scripts/bash/run-tests.sh` → 0 命中；`grep -n '__pycache__' .gitignore` → `:2`（忽略 ≠ 不写入）；T004/T023 命令（`tasks.md:82,154`）未设字节码抑制。
- **propagation_surface**: T024 边界审计读数 + C-23 / FR-023 判定 + T004/T023 运行命令形态。
- **recommendation（offer，不自动应用）**: 在 C-23 与守卫义务中点名「测试逻辑零写仓库树；解释器/运行器生成的缓存路径（`__pycache__`、`.pytest_cache`）不计入判据」，并把判据落到可复算命令（如 `git status --porcelain` 干净 + 测试代码静态审计）；或在 T004/T023 命令加 `PYTHONDONTWRITEBYTECODE=1` 与 `-p no:cacheprovider`。

### r2-a3-F002 · MEDIUM · inconsistency · C-08 的 `target_span` 条件与 data-model 完整性谓词投影互斥
- **artifact**: `contracts/ledger-and-classes.contract.md:12`（C-08：`target_span` 在 carried/renamed 必填、dropped **MUST NOT 出现**；正例「…且不含 `target_span`」判完整）vs `data-model.md:45`（谓词投影：`source_span` / `kind` / `target_span` 三者**非空**为无条件合取项，即 dropped 条目也必须有 `target_span`）、`data-model.md:39`（「丢弃时为台账内的具名缺口位」——明言 dropped 仍有落点）
- **statement**: 同一对象（dropped 台账条目的 `target_span` 在场性）存在互斥判据：按 C-08，正例（dropped、无 `target_span`）判**完整**、负例 7（dropped 而填 `target_span`）判**不完整**；按 data-model 谓词投影，同一正例缺 `target_span` 判**不完整**、负例 7 反而满足合取项判**完整**。修复的 cross-artifact note（`repair-a3-gates.txt` 称 data-model V-05「字面仍真…语义一致」）在此 loci 不成立——V-05 真正的问题是谓词投影与 C-08 相互矛盾，不只是「描述偏窄」。仲裁文字存在：data-model `:45` 声明「判定语义归 owner § 台账字段封闭集…以 owner § 2 为准」并指向 C-08 为实现形 → 实现无歧义、缺陷为漂移投影，故 MEDIUM（不按无仲裁互斥的 HIGH 计）。
- **evidence**（可复算）: `sed -n '39p;45p' data-model.md`；C-08 `ledger-and-classes.contract.md:12` 正例与负例 7 原文；V-05 `data-model.md:122`「三条负例与一条正例的完整性判定与预期一致」。a1 第 1 轮 a1-F003 亦以「source_span / kind / target_span 的无条件必填性」为前提记录（`a1-findings.md:45`），与本修复的条件化选择相左。
- **propagation_surface**: data-model 读者（V-05 guard 描述）+ 守卫实现者对正例/负例 7 的判读；`cross-domain`：对端属 a2 读域（只读，未作域内新判定）。
- **recommendation（offer）**: 裁定后二选一并对齐——(a) 保留 C-08 条件语义，同步修订 data-model `:39`/`:45`（并把「台账内具名缺口位」改述为缺口的位置由 `source_span` 承载）；(b) 回退 C-08 的 `target_span` 条件与该两条判定例。修复取向须由编排者裁定（见 § 6 异常）。

### r2-a3-F003 · MEDIUM · underspecification · 「恰七例」判定集对两个条件分支无负例
- **artifact**: `contracts/ledger-and-classes.contract.md:12`（C-08 五字段必填条件与七例判定集）、`:39`（守卫义务「七例负例与一例正例」）、`contract-test.contract.md:12`（C-21②「七例负例」）、`tasks.md:111`（T013）
- **statement**: C-08 声明的条件中有两分支在七例负例中无对应样本：① `target_span` 在 `kind = renamed` 时必填（负例 6 只测 carried）；② `reason` 在 `disposition = excluded-with-reason` 时必填（无「dropped + excluded-with-reason 而缺 reason」负例；正例只证其在场、不证其缺失会转红）。一个只实现「renamed ⇒ reason」「carried ⇒ target_span」而漏掉上述两分支的谓词可通过全部八例——判定集对这两个 MUST 的灵敏度不可证明；且「谓词判定集**恰**七例」封闭了补例空间（加第八例即违「恰」）。
- **evidence**（可复算）: C-08 条件句与七例清单同见 `ledger-and-classes.contract.md:12`；逐例核对：缺 reason 的 renamed（覆盖 renamed⇒reason）、carried 填 disposition（覆盖 disposition 禁止）、越域 kind、缺 source_span、缺 kind、carried 缺 target_span、dropped 填 target_span；正例 dropped + excluded-with-reason + reason 在场。renamed 的 target_span 分支与 excluded-with-reason 的 reason 分支均无负例。对端 data-model `:45` 的谓词合取项含 `excluded-with-reason ⇒ reason`（故谓词定义面不缺，缺的是契约侧灵敏度钉值）。
- **propagation_surface**: 完整性谓词（交付守卫的判红能力）+ C-21② 断言类 + T013。
- **recommendation（offer）**: 将判定集改为「七例负例 + 两例分支负例（renamed 缺 target_span；dropped + excluded-with-reason 缺 reason）+ 一例正例」，或删去「恰」并将集合表述为下界（MUST 至少覆盖上述分支）。

### r2-a3-F004 · LOW · underspecification · C-06 锚 ③ 的判据面与语义义务宽窄失准
- **artifact**: `contracts/principle-and-owner.contract.md:23`（C-06 锚 ③：`\b[IVXLCDM]{1,8}\b` 与 `XXV` 字面）
- **statement**: 锚 ③ 相对其语义义务「MUST NOT 以编号引用该原则（含草案编号 `XXV`）」两侧失准：(a) **过宽**——正则匹配合仅为 I/V/X/L/C/D/M 的独立大写词元，常见缩写 `ID` / `CLI` / `XML` / `MD` 均命中（实测见 evidence），若 owner 文档含「Commission Fidelity」的行同时出现这类词，合规文档会误转红；(b) **过窄**——小写 `xxv` 与阿拉伯数字 `25` 不命中任一子检查，编号引用的这两种自然变体仍不被判红。主风险（`XXV` 大写写入）已闭合（故 F003 resolved），本条只判判据精度。
- **evidence**（可复算）: `python3 -c "import re;pat=re.compile(r'\\b[IVXLCDM]{1,8}\\b');print([pat.findall(s) for s in ['Commission Fidelity 要求输出 MD 文件','Commission Fidelity 的 CLI 入口','Commission Fidelity（委托保真）适用于 ID 生成','Commission Fidelity 与 XML 无关']])"` → `[['MD'],['CLI'],['ID'],['XML']]`（均误命中）；C-06 原文仅约束大写形态与 `XXV` 字面。
- **propagation_surface**: `test_principle_pointer_consistency` 的灵敏度与误报面（无下游执行歧义）。
- **recommendation（offer）**: 把词元正则收窄为罗马数字结构（如 `\b(?=[IVXLCDM])M{0,3}(CM|CD|D?C{0,3})(XC|XL|L?X{0,3})(IX|IV|V?I{0,3})\b` 并加白名单豁免常见缩写），同时把 `xxv`（大小写不敏感）与 `25`（同句阿拉伯数字）纳入缺席检查。

### r2-a3-F005 · LOW · inconsistency · C-08 父句失败面枚举窄于其判定集
- **artifact**: `contracts/ledger-and-classes.contract.md:12`（C-08）
- **statement**: C-08 把「不完整」的失败面枚举为「（缺失必填字段或出现禁止字段）」，但紧随其后的判定集包含「越域 `kind`」——取值越域既不是缺字段也不是禁止字段出现（字段在场、值非法），落在括注枚举之外。判定集本身钉死行为（可判定），本条只判措辞枚举与判定集不齐，避免实现者按括注实现谓词时对第三例的归类产生疑问。
- **evidence**（可复算）: C-08 `:12` 同一句内的括注与七例清单；越域 kind 例为该七例第 3 条。
- **propagation_surface**: 完整性谓词的实现者读法（判定集可仲裁，无下游歧义）。
- **recommendation（offer）**: 括注改为「（缺失必填字段、出现禁止字段或取值越域）」。

## 4. 确定性门读数（本轮全量复跑）

- `python3 .specify/scripts/python/validate-tasks.py .specify/specs/123-commission-fidelity/tasks.md` → `PASS — 0 error(s), 0 warning(s)`，exit 0（32 行；T030 blockedBy 生效）。
- `python3 .specify/scripts/python/account-clause-coverage.py --spec-dir .specify/specs/123-commission-fidelity` → `status: ok`，exit 0；`[fr-uncovered] pass (0)`；`[clause-uncovered] pass (785)`（基线内）；`[coverage-baseline-delta] pass (0)`；`[clause-unparsable] fail (111)` 为全仓既有类（与 tasks 阶段同读数，非本修复引入）。
- 结构计数（可复算）: 条款 28（C-01…C-28 各出现恰一次、无新增 C-0xx）；任务 32（T001…T032、无重复 ID）；`[green:]` 认领 28 个、每条款恰一次；断言分布表 18 个测试函数；契约/任务内 `TODO`/`TKTK`/`???` 零命中。
- 旧措辞残留扫描（本域）: 「Fidelity Ledger Field Closed Set」「Load-Bearing Classes and Discriminator」「不改任何文件」「不创建、不修改任何文件」均零命中。

## 5. Cross-domain notes（未作新判定依据）

- **data-model V-05**（`data-model.md:122`「三条负例与一条正例」）现窄于 C-08 的八例钉值（修复已披露）；其中谓词投影与 C-08 的 `target_span` 矛盾见 r2-a3-F002（修复的披露判断在此 loci 不成立）。a2 读域只读，未作新判定。
- **requirements FR-008 / SC-002** 保留「与」合取字面（`requirements.md:192,302`），C-08 已改「或」；负例集与判定语义一致，requirements 只读（修复已披露）。归 a1 域后续处理。
- **FR-025 / A-04 的设计来源枚举**（`requirements.md:221,250`）未用排他措辞，C-25 依 SC-006 例外 (iv) 扩读；无字面冲突，operative 判据（SC-006 计数 = 1）一致。备注供 a1 域复核。
- **SC-008** 在本域仍无锚点（第 1 轮 cross-domain note 原样保留）；归持有 requirements / plan 的域处理。
- **checklists 节标题**「Load-Bearing Classes & Discriminator」为日期化质量检查表标题（只读，不在 C-26 术语判定域）——修复已披露。

## 6. Anomalies

ANOMALY: `contracts/ledger-and-classes.contract.md:12` 的 `target_span` 条件（dropped 禁现）与其对端 `data-model.md:39,45` 的谓词投影（dropped 也须 `target_span` 非空）互斥，`repair-a3-gates.txt` 的 cross-artifact note（「data-model V-05 字面仍真…语义一致」）在该 loci 不成立——见 r2-a3-F002；两种读法（改 data-model vs 回退 C-08 规则）须裁定，本层只读且写面唯一，未就地修。
ANOMALY: `contracts/contract-test.contract.md:14,52` 的「仓库树零写入」判据在字面读法下被解释器字节码缓存违反、又被 C-22 的强制运行互斥（见 r2-a3-F001），与 repair 记录「边界可判定」的预期不符；取向（豁免缓存 vs 收紧判据与命令）须裁定，未就地修。

## 7. Metrics

- 第 1 轮必修集四态：resolved 8 / partially-resolved 0 / unresolved 0 / invalidated-by-change 0；LOW 附报 resolved 3。
- 本轮新增：5（HIGH 1 / MEDIUM 2 / LOW 2）；新 HIGH 待独立验证波。
- 计数：条款 28 / 任务 32 / 测试函数 18 / 绿点 28 / 复用域文件 12。
- 只读证明：除本文件（唯一写面）外未创建或修改任何文件；未提交、未 push、未派发子代理、未写状态脊。
