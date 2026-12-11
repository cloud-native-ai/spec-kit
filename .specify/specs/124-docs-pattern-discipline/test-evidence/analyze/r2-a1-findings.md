# r2-a1-findings — analyze 第 2 轮 · 增量复检 · 有界只读分析包 analyze-r2-a1

- Line / stage_attempt / package: `124-docs-pattern-discipline` / 2 / `analyze-r2-a1`
- 日期: 2026-12-11 · 修复基线提交: `fe1908097`（"analyze 回环1 — 12 HIGH 联合修复"）
- 第 1 轮基线: `test-evidence/analyze/a1-findings.md`（读域同本包；其 5 条 HIGH 全部落在本读域）
- 读域（判定依据，严格只读）: `.specify/specs/124-docs-pattern-discipline/requirements.md`；`checklists/`（2 份）；`.specify/features.md` 124 行（物理行 133）；`.specify/features/124-docs-pattern-discipline.md`
- 口径 owner（方法口径，非判定依据）: `skills/internal/analyze-artifacts/SKILL.md` + `references/detection-and-severity.md` + `references/validation-and-report.md`
- 增量范围（SKILL § Incremental re-check protocol）: 修复提交在 requirements.md 的全部 21 处落点 + 一跳邻居（全文已通读；§ 规则正文为 FR-002 逐字区，只作上游基准）
- 四态词表（本包显式声明）: **FIXED** = 落点收编且同对象无残留；**PARTIAL** = 主落点收编、同对象在相邻面仍留旧读（残留另立新发现，不双重计数）；**OPEN** = 未修复；**REGRESSED** = 修复引入更坏矛盾
- Fast-fail 行: `ANOMALY: 未发现异常`

## 0. 头部统计

| 项 | 读数 |
|----|------|
| 第 1 轮读域 C/H | CRITICAL **0** / HIGH **5**（a1-F001…F005） |
| 四态计数 | **FIXED 5 · PARTIAL 0 · OPEN 0 · REGRESSED 0** |
| 本轮新发现 | **5**：HIGH 1（candidate，待独立 validator）/ MEDIUM 1 / LOW 3 |
| 第 1 轮 MEDIUM 残留（C/H-only 轮 residue） | 11 行：fixed 10 / open 1（a1-F012，deferred） |
| Checklist [Gap] 问责 | unchecked[Gap] 3 − raised 3 − undispositioned 0 = 0 |
| 脚本与校验 | 未运行任何脚本（有界只读包）；HIGH 候选的独立 validator 波归编排者 |

## 1. 第 1 轮 C/H 四态判定（附证据）

### a1-F001 · HIGH → FIXED
- 判定: 三处落点已同读一个终裁，三选一措辞全部删除。
- 证据: `requirements.md:230`（FR-006「唯一载体 = …`tests/contract/test_docs_pattern_discipline.py`…也不构成并列候选」）；`:256`（FR-020「载体已由 FR-006 终裁，不再三选一」）；`:291`（A-07「已终结…不再是三选一开放项」）；`:189`（US6 IT 同读）。
- 残留面: Clarifications 第一场会话 Q 行（`:386`）仍为澄清前答案——属修复未收编的历史记录面，另立 `r2-a1-F003`（LOW），本行不双重计数。
- propagation_surface: plan EAS → 守卫模块 → SC-003——无下游仍可读作开放裁定。

### a1-F002 · HIGH → FIXED
- 判定: 验收下限已统一为封闭五面全量句。
- 证据: `:256`（FR-020「MUST 承载下列**封闭五面全部**（缺一面即不满足；analyze 联合修复：取消「至少一项」的最低面表述…）」）；`:189`（US6 IT「五面守卫…各自的反例分别判红」）；`:185`（US6 叙述「封闭五面」）。
- 残留: `:55` 的「至少一条…守卫方向」为简报 R1 正文逐字（FR-002 禁改区），非验收面，不构成第二答案。

### a1-F003 · HIGH → FIXED
- 判定: count=1 例外集已把本线注册表行与详情页显式归类为计 0。
- 证据: `:342` 例外 (v)「特性索引与摘要——`.specify/features.md` 的特性行与 `.specify/features/<ID>.md` 特性详情页中的摘要 / 状态 / 历史段落…本线自身注册表与详情页的元数据重述因此计 0」；`:347`/`:348`（SC-001/SC-002「例外集 (i)–(v)」）；`:343`/`:352`（SC-006 例外同 (i)–(v)）。
- 校验: 全文 `(i)–(iv)` 旧引用 0 处（grep 0 命中）；详情页 Latest Review 的 dated 句落入 (iii)/(v)。

### a1-F004 · HIGH → FIXED
- 判定: SC-006 已有独立计数对象，与「规范正文」判别器解耦。
- 证据: `:343`「『全量机器可读索引』所有权声明计数对象（SC-006 专用…）：计数对象 = 一句正面…指派…的句子；计入 (α) 规范句 / (β) 描述式裁决句；计数单位 = 句子；反面角色句与根入口定义事实句不计；例外集同 (i)–(v)」；`:352`（SC-006）、`:245`（FR-015）、`:173`（US5 IT）三处引用同一对象，无第二判据。

### a1-F005 · HIGH → FIXED
- 判定: 到达性语义已裁决为传递闭包，且叙述/AS3/Edge Cases 同步。
- 证据: `:243`（FR-013「**到达性的唯一判定 = 索引链传递闭包**：索引节点 := 根入口 `README.md` 与全部 `index.md`；源集 := 索引节点集；文件级链接、目录/纯锚点/外链不产生边；根入口分层导航为覆盖义务而非逐文件直链」）；`:136`、`:146`、`:203` 同语义。
- 残留: `:140`（US3 Independent Test）仍写「未被任何索引**直达**的孤儿 fixture」——另立 `r2-a1-F004`（LOW），本行不双重计数。

## 2. 本轮新发现（r2-a1-FNNN）

### r2-a1-F001 · HIGH（candidate，待独立 validator）· inconsistency — SC-007「逐对相同」与度量口径新「单向比较」互斥
- artifact: `requirements.md:345`（冻结基线·比较方向）、`:353`（SC-007）、`:244`（FR-019 可复算判据）
- statement: 修复在度量口径新增「**所有基线比较一律单向 `current − baseline`…对称差不作判据**」，该段头明确覆盖 SC-007；而 SC-007 正文仍要求镜像失败对集合与基线「**逐对相同**」（= 对称相等），其自身「判据：两项检查零新增」又取单向——同一对象三句两义。基线条目转合规（改善）时，两读给出相反判决。
- evidence: `:345`「**冻结基线（SC-004 / SC-005 / SC-007 / SC-010）**…**比较方向（analyze 修复，2026-12-11）**：所有基线比较一律单向…对称差不作判据」；`:353`「失败对集合与编辑前冻结基线（同带两个 `--only` 选择器）逐对相同…判据：两项检查零新增」；`:244`「失败对集合相对冻结基线零新增（SC-007）」。
- 归因: 「逐对相同」句 pre-existed；冲突由修复新增的通用方向句与 SC-007 并存造成（修复引入，符合本轮检出义务）。
- propagation_surface: SC-007 verification → implement 收口读数；改善态下同一检查两判。
- validator 边界: 若认定改善态不可达，或按「判据：零新增」窄读消解正文，可降级 MEDIUM。
- remedy: SC-007 正文改为「`current − baseline = ∅`（零新增）；基线条目转合规属改善、不计回归」。

### r2-a1-F002 · MEDIUM · ambiguity — FR-005(b)「路径形 token」谓词未定义，命令名与路径重叠不可判
- artifact: `requirements.md:229`（FR-005 (a)(b)）、`:256`（FR-020 (iv)「两路径形 token 判红」）
- statement: (b) 要求行内「形如仓库根相对路径…者 MUST 恰为 1」，同时允许自由说明含「命令名」；但 `scripts/bash/run-tests.sh` 一类反引号 token 同时是命令名（MAY）与仓库根相对路径（第二路径形 token → 违规）。「路径形」无判定谓词，守卫 face 4 的判红/判绿随实现者读法漂移，FR-005「行级解析封闭」的自述在该 token 类上不成立。
- evidence: `:229` (b) 原句；`:256` (iv)「目录路径、两路径形 token 判红」。
- propagation_surface: face 4（守卫实现）← FR-005 可复算判据 ← SC-003。
- remedy: 给出封闭谓词（如含 `/` 或以文件扩展名结尾的非 owner token 逐类列举），或规定「自由说明禁含任何反引号路径 token，命令名以非路径写法书写」。

### r2-a1-F003 · LOW · inconsistency（历史记录面）— Clarifications 第一场会话答案被修复正文推翻但无取代标注
- artifact: `requirements.md:385`、`:386`（对比 `:242` FR-012、`:230` FR-006）
- statement: 第一场会话 Q&A 仍写「Purpose 由 Reading scenario 行**或等价扩展**承载」与「最终载体由 **plan** 在 Expected Artifact Set 裁定」；修复后的 FR-012 明写「不存在「等价扩展」通道」、FR-006 明写「载体已终裁…不再三选一」。Clarifications 为 append-only 审计记录（`shared/workflow/user-input-protocol.md:28`），按项目取代惯例应**追加**取代注记而非改写旧行；现无注记，读者沿答案内指回的 FR 编号会读到相反规则。
- evidence: `:385`/`:386` 原句；`:242`「不存在「等价扩展」通道」；`:230`「载体已**终裁**」。
- propagation_surface: requirements 读者/评审（历史记录 vs 正文反向阅读）；无下游制品直接继承（实现引用 FR 号）。
- validator 边界: 若项目判定 session 记录完全不具规范力，本行可判 rejected；当前按记录卫生与「沿指针读到相反规则」计 LOW。
- remedy: 在两条 Q 行后各追加一行「superseded by FR-012 / FR-006（analyze 回环1）」，不删除旧行。

### r2-a1-F004 · LOW · inconsistency（残留措辞）— US3 Independent Test 仍以「直达」描述孤儿判红
- artifact: `requirements.md:140`（对比 `:146` AS3、`:243` FR-013）
- statement: 修复把到达性统一为传递闭包并更新 US3 叙述 / AS3 / Edge Cases，唯独 US3 Independent Test 保留「未被任何索引**直达**的孤儿 fixture 被判红」；该修饰语可被读作以「无直达链接」为判红条件——传递可达但无直达的 fixture 将误判红，与传递闭包谓词相反。
- evidence: `:140` 原句（修复未改，与修复前逐字相同）；`:146`「不在索引链传递闭包内…判为孤儿（红）」；`:243` 谓词。
- propagation_surface: US3 IT → implement 的 fixture 设计；face (ii) 已由 FR-020 (ii) 钉到传递闭包谓词，故不升 MEDIUM。
- remedy: 改为「不在索引链传递闭包内的孤儿 fixture」。

### r2-a1-F005 · LOW · ambiguity — FR-005(d)「同段」未定义；相邻两表共享一条 `Source:` 行的绑定未定
- artifact: `requirements.md:229`（FR-005 (d)）
- statement: (d) 只写「段落/枚举用同段末尾」，未定义「同段」的 markdown 块单位（段落块 / 列表项 / 缩进续行）；亦未定义 `Source:` 行与投影的绑定关系——一条位于两张相邻表之间的 `Source:` 行同时满足「表正后一行」与「表正前一行」，可被读作同时服务两表，(e) 投影完备性随之两判。
- evidence: `:229` (d) 原句「表格用表正前或正后一行（两者之间无空行）；段落/枚举用同段末尾」。
- propagation_surface: face 4 行级解析；仅段落/列表放置与相邻表这类低频形态受影响。
- remedy: 定义「同段」= 同一段落块（列表 = 同一列表项含缩进续行）；一条 `Source:` 行只绑定一个投影。

## 3. 第 1 轮 MEDIUM 残留（residue 表；供编排者投影入 findings JSONL）

| ID | Sev | 状态 / disposition | 证据锚 |
|----|-----|--------------------|--------|
| a1-F006 | MEDIUM | **fixed** — 根入口/索引节点免到达义务 + Readers 义务适用已写明 | `:243`、`:287`（A-03 analyze 修复句）、`:242` |
| a1-F007 | MEDIUM | **fixed** — 等价扩展通道已删除；附录残留另立 r2-a1-F003 | `:242`、`:290` |
| a1-F008 | MEDIUM | **fixed** — 单元粒度（表格→单元格/列表→项/散文→段落）+ 复核程序 | `:220`、`:228` |
| a1-F009 | MEDIUM | **fixed** — 问 1 按 OSOT 次序、三值（找到/不存在/无法判定） | `:220` |
| a1-F010 | MEDIUM | **fixed** — (a)–(g) 行级文法；残余铰链另立 r2-a1-F002 / F005 | `:229` |
| a1-F011 | MEDIUM | **fixed** — containment claim 判定形态 + SC-008 ⑧ 结构不变量承接 | `:250`、`:344` |
| a1-F012 | MEDIUM | **open / deferred** — 修复波按协议只覆盖 12 条 HIGH；无其他记录理由。注册表与详情仍滞后：`features.md:133`「≥1 个既有 pytest 守卫」；detail `:5`「至少一个既有 pytest 守卫」、`:14`「at least one existing-style…adjudicated at plan」；`requirements.md:28` 的「收编」仅对自身文本成立 | `.specify/features.md:133`；`.specify/features/124-docs-pattern-discipline.md:5,14`；`requirements.md:28` |
| a1-F013 | MEDIUM (cross-domain) | **fixed** — SC-008 ⑩ 点名 create+modify 两路径 | `:344` ⑩ |
| a1-F014 | MEDIUM | **fixed** — 通用单向比较方向；与 SC-007 的新冲突另立 r2-a1-F001 | `:345` |
| a1-F015 | MEDIUM | **fixed** — FR-005 (g) 新鲜度归评审与 reconcile、发现通道写明 | `:229` (g) |
| a1-F016 | MEDIUM | **fixed** — 「重列」操作判据（纯指针句）+「存量扩大」比较单位 | `:250` |

计数：11 行 = fixed 10 / open 1；无 rejected。

## 4. Checklist [Gap] 问责（同第 1 轮规则）

- unchecked 且标签含 `[Gap]` 的条目 3 条：`CHK008`（`:24`）、`CHK015`（`:37`）、`CHK019`（`:44`）。
- disposition：`CHK008 → raised-as-finding a1-F015`、`CHK015 → raised-as-finding a1-F006`、`CHK019 → raised-as-finding a1-F005`；三条第一轮发现现均 FIXED（§1/§3），disposition 仍有效。
- 计数：unchecked[Gap] 3 − raised 3 − undispositioned 0 = **0**（H 门不见红）。其余 37 条未勾选项不带 Gap 标签，属 checklist 自身声明的 append-only 待答面，不构成本包门项。

## 5. 未触碰域复用声明（path + sha256；SKILL § Reuse is declared, never silent）

本包未读、未判定下列域的内容；其第 1 轮发现（a2 9 条 / a3 12 条）的复检归兄弟包；此处按当前树留 hash 供复用核对：

| 域 | 路径 | sha256 |
|----|------|--------|
| plan | `plan.md` | `b478adda06754bf29ff7dc2a57cecf593557bcfdb24318503a921be4dd5bf80e` |
| plan 制品 | `data-model.md` | `4481029863a9489ebffef2e182d11849746da660e5bad2bebefff89b83c99d47` |
| plan 制品 | `quickstart.md` | `0010a78fafa7f38267301a542ff495b7b16487d5def01443c546ee7ca98cbfff` |
| plan 制品 | `feature-ref.md` | `e4b4cea80fad3c9925c951031143a98bf9c70b026842d6ad701c1a124d0a2fcc` |
| plan 制品 | `research.md` | `5b9e28093290f4258e350a244ec21ece08299877bad1e85b67dfd6d78912cd6c` |
| tasks | `tasks.md` | `57f1418e8f17ced70698b3562f0ddc34326ffe20e8e7dc4a097e5d975b592482` |
| contracts | `contracts/guard-module.contract.md` | `15ad750944ca31e636d4cc6298611693e42f549c3cddfac9d25f46add8a91e3a` |
| contracts | `contracts/input-and-verbatim.contract.md` | `3310de611e30a1333a6f7b22d0b16f0203facc89fe26a49f127fd23aa89464ec` |
| contracts | `contracts/navigation-index.contract.md` | `dc89415fb968614297a81fc51e4e43f483aabf5c90d16b227743409a377eafec` |
| contracts | `contracts/pattern-discipline.contract.md` | `037c7afe93849b2733dba78996235b6e2095eec12add5dbb58259f726a834912` |
| contracts | `contracts/wiring-and-scope.contract.md` | `67917886dd39939a5b3c090237f62250afaade5b055879ef878416a77eb66e13` |
| constitution | `.specify/constitution.md` | `d9edb8b1261f5a32ae169bc56a44718f031cda7a1736040bfde43d11a3560c98` |

本包自身读域文件 hash（供编排者核对判定所依据的树）：

| 文件 | sha256 |
|------|--------|
| `requirements.md` | `1f458226777a6e73c0a98d88ae21825e6b976970e0a1c3c4b3e9cf78a36a54e2` |
| `checklists/requirements.md` | `d765c5789783205c663a1224ab89a12a33759177388de5e7af94375594efffbf` |
| `checklists/requirements-quality-2026-12-11.md` | `084c1f0f1f935df1662779f4cdd2624d6de122671a523f3c3dd9545848dfbcf7` |
| `.specify/features.md` | `3069cfe3c09a1641714eb33f9dd1eb676c1b5865fedb130644275d77a323c48f` |
| `.specify/features/124-docs-pattern-discipline.md` | `a3894a5c19d5aed7fbe3414cd3062de5212dcf0db7174e8856dadf14e99a669c` |

## 6. 覆盖、边界与读数声明

- 本包未运行任何脚本、未派发子代理、未提交、未写脊；唯一写面 = 本文件。`HIGH` 行为**候选**，须经独立只读 validator 波次确认后方可保留。
- `constitution.md` 未读（沿第 1 轮域外声明）；本包不产出宪法冲突的确认结论（域内无 CRITICAL 证据）。
- a2/a3 读域（plan / data-model / quickstart / feature-ref / contracts / tasks / research）仅读文件头确认互斥边界，未作判定依据（hash 见 §5）。
- 交叉域提示（非本包判定）: `r2-a1-F002` 的 face 4 实现形态落在 contracts/tasks 域（由兄弟包复检）；`r2-a1-F003` 的取代注记惯例落在记录治理。
- Systemic observation: 本轮全部残留与新增均出现在「同一对象的非正文面」——历史附录（F003）、测试指令摘要（F004）、兄弟 SC 句（F001）、文法子谓词（F002/F005）。修复采用的「正文追加注记」模式有效收编了 5 条 HIGH，但未同步这些边缘面；下一修复波宜按「同一对象的所有出现面」逐一扫描。
