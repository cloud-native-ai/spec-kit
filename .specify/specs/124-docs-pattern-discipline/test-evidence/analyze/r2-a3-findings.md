# analyze-r2-a3 — 增量复检发现（124-docs-pattern-discipline · 第 2 轮 · a3 读域）

- **Line / Run / Stage / Package / Attempt**: `124-docs-pattern-discipline` / `r20261211T040000Z-124a` / `analyze` / `analyze-r2-a3` / `stage_attempt 2`
- **Date**: 2026-12-11 · **Mode**: bounded read-only detection worker（fresh context；未派发子代理、未提交、未 push、未写状态脊；唯一写面 = 本文件）
- **口径 owner**: `skills/internal/analyze-artifacts/SKILL.md` + `references/detection-and-severity.md` + `references/validation-and-report.md`；四态词汇按 122/123 线增量复检先例（`resolved / partially-resolved / unresolved / invalidated-by-change`）
- **读域（本轮复检）**: `.specify/specs/124-docs-pattern-discipline/contracts/`（5 文件 / 23 主 + 8 子 = 31 条款）、`tasks.md`（34 任务行）、`research.md`
- **基线**: 第 1 轮 `a3-findings.md`（12 条：5 HIGH / 6 MEDIUM / 1 LOW；5 HIGH 均经第 1 轮独立验证器 confirm）；修复提交 `fe1908097`
- **域外只读核对（仅前提核验，不作新判定）**: requirements.md 的 FR-004 三态表（:220–228）、FR-013（:243）、FR-017（:250）、FR-020（:256）、度量口径 SC-006 计数对象（:343）与 SC-008 允许差异集（:344）、A-03（:287）；`docs/concepts/documentation-model.md`（:10–18 六类目录表、:22 保留文件名登记、6 个 `##` 节）；`data-model.md:27/:63/:96/:115` 与 `quickstart.md:12–16`（修复记录具名延后的对端）；`test-evidence/repair-r1-gates.txt`（修复处置记录）；README/index.md 链接面（闭包前提）。
- **复用声明**: a2 域（`plan.md` / `data-model.md` / `quickstart.md` / `feature-ref.md`）未被 `fe1908097` 触碰（`git log fe1908097^..HEAD -- <paths>` 为空；修复 stat 无这些文件）→ 沿用第 1 轮 a2 读数，本包不重检。a1 域的 `requirements.md` 被本修复触碰 → 不可复用，其复检归 a1 包；本包对 requirements 的读取仅作前提核验。**注意**：a2-F001 / a2-F002 的 plan 级对端按修复记录 § Residual deferrals 具名延后（未随修复闭合），其四态归 a2 复检包，本包不作判定（§5）。
- **research.md 状态**: 未被 `fe1908097` 触碰，但属本读域 → 本轮重读全文（无复用）。

## 0. 头部统计

- 第 1 轮本域必修集（5 HIGH）四态：**resolved 5 / partially-resolved 0 / unresolved 0 / invalidated-by-change 0**
- 附报第 1 轮 MEDIUM/LOW（本域 7 条：6 MEDIUM + 1 LOW）四态：**resolved 7 / partially-resolved 0 / unresolved 0 / invalidated-by-change 0**
- **本轮新增 5 条：HIGH 1 / MEDIUM 2 / LOW 2**（`r2-a3-F001…F005`）
- **Verdict**: 修复闭合了第 1 轮本域全部 5 HIGH 与 7 条 M/L；但修复在本域引入 1 条新 HIGH 与 2 条新 MEDIUM（自指判据与强制内容互斥、评审维度投影缺口、research 度量谓词滞后），**不得读作 ready-to-implement**。新 HIGH 待编排者独立只读验证波（本包 detection-only）；按增量协议，增量轮留开 C/H ⇒ 下一轮须转完整复跑或先修复并验证。

## 1. 增量复检协议字段

**Touched-loci（`fe1908097` 在本域触及）**: 契约条款 C-04 · C-05.1 · C-05.2 · C-05.3 · C-08 · C-12 · C-13 · C-14 · C-15 · C-17 · C-18 · C-20 · C-21 · C-22.2 · C-22.3 · C-22.4；四份契约的可追溯性行与守卫义务段；guard-module §SC 归属段；tasks T001 · T004 · T005 · T006 · T007 · T008 · T010 · T012 · T014 · T016 · T017 · T018 · T021 · T029 · T033 · Plan-Derived Coverage 表头与 #28 · Notes。

**本轮复检文件（sha256，供下轮复用判定）**:

| file | sha256 |
|------|--------|
| `contracts/guard-module.contract.md` | `15ad7509…8a91e3a` |
| `contracts/input-and-verbatim.contract.md` | `3310de61…89464ec` |
| `contracts/navigation-index.contract.md` | `dc89415f…377eafec` |
| `contracts/pattern-discipline.contract.md` | `037c7afe…6a834912` |
| `contracts/wiring-and-scope.contract.md` | `67917886…eb66e13` |
| `tasks.md` | `57f1418e…5b592482` |
| `research.md` | `5b9e2809…8912cd6c` |

## 2. 第 1 轮发现逐条判定

### 2.1 必修集（5 HIGH）

| id | 判定 | 闭合证据 |
|----|------|----------|
| a3-F001 | **resolved** | C-04（`pattern-discipline.contract.md:12`）判别语义收口为 `requirements.md` § FR-004 的**唯一三态表**（S1/S2/S3；契约与任务只引用、冲突以 FR-004 为准）。表体（requirements:224–226）分支互斥：S1 = Q1 找到 ∧ Q2 是；Q2=否 → 非具体事实（允许）；S2 = Q1 不存在 → MUST NOT 入文；S3 = Q1 无法判定 → MUST NOT 入文；复核程序与分歧按 S3（:228）。owner 页三行表由 T007 按表落文（tasks:105）；「非事实叙述」由 FR-004 适用范围句承接（C-04 按指针不复述）。原「owner=none 双归属」已删除。 |
| a3-F002 | **resolved** | C-14（`navigation-index.contract.md:13`）锚点义务 = **MUST**，明注「消除 MUST / SHOULD 漂移」；T014（tasks:145）同步 MUST 同强度。C-05.3 残留的 SHOULD 仅修饰 `Source:` 行锚点（不同对象，`pattern:16`）。 |
| a3-F003 | **resolved** | C-15（`navigation:14`）**所有权分层唯一读法**：索引面 owner = docs 根索引层；R2 规则规范正文 owner = owner 页 R2 节（唯一，C-17）；create-docs baseline 仅为「根入口=README、覆盖全部 docs/」**事实** owner（非第二 owner）；维护者 ≠ owner。C-18（`wiring:11`）钉住 create-docs 非编号段落 = 义务指针、非第二声明。计数对象已定义（requirements:343；C-15 镜像）：正面指派句、句子级、规范句+描述式均计、反面角色句与根入口定义事实句不计、例外集 (i)–(v)、期望 1；T018（tasks:160）执行并落 `single-owner-readings.txt`。残余落文风险见 r2-a3-F005。 |
| a3-F004 | **resolved** | 「owner 文档不做判红」总豁免句已删除；C-05.1（`pattern:14`）定义「围栏内同形行不参与行级判定；围栏外 `Source:` 行即受检指针行」；守卫义务（`pattern:36–37`）改为「围栏外指针行受检、围栏内示例豁免」；T008（tasks:106）强制文法示例与反例示范围栏化；C-22.4（`guard:15`）与 T004（tasks:93）同步。GATE-1 的自红/自绿二义消除。残余（T024 确认清单未同步新增用例）见 r2-a3-F004。 |
| a3-F007 | **resolved** | C-20（`wiring:13`）二层级包含 + **三合取**（变更集 ⊆ EAS ∪ 证据落点类；并集 ⊆ ①–⑩；变更集 ⊆ ①–⑩）+ 逐路径归类；证据落点类 = 本 spec 子树 `test-evidence/` 与 `notes/` 子树 + spec 根 `coverage-baseline.txt`（族类，非 EAS 第 28 成员）。T029（tasks:191）断言三合取；Plan-Derived Coverage #28（tasks:68）标注族类；FR-022/SC-008 ⑩ 同步点名两条 pinned-test（requirements:258、:344）。本包复算：tasks 具名证据路径 18 条全部落在 `test-evidence/`/`notes/` 子树（前缀扫描），`coverage-baseline.txt` 由类定义覆盖 → 27 成员投影外的实写面获得包含判定。 |

### 2.2 附报（第 1 轮 6 MEDIUM + 1 LOW）

| id | 判定 | 闭合证据 |
|----|------|----------|
| a3-F005 | **resolved** | C-05.1（`pattern:14`）新增路径形 token 计数（恰一；自由说明可含标识符/命令名但禁第二路径形 token）+ 围栏排除；C-22.4 / T004 / T008 同步。 |
| a3-F006 | **resolved** | guard-module §SC 归属段（`guard:34`）具名 SC-003/SC-005/SC-006 生产者；T017 产出 `test-evidence/sc-005-wiring.txt`（tasks:159）；T018 产出 `single-owner-readings.txt`（tasks:160）；T033 十行逐 SC（tasks:195）；C-13/C-15/C-16 追溯行具名（`navigation:22,24,25`）。 |
| a3-F008 | **resolved** | C-21（`wiring:14`）基线位置唯一 = `test-evidence/pre-change-measurements.md`，与 T001 写面一致（tasks:81）；DoD-4 不再冲突。 |
| a3-F009 | **resolved** | C-12（`navigation:11`）窗口常量归引擎、owner 页 MUST NOT 重列数值；T006/T012（tasks:104,132）按指针表述；C-17（`wiring:10`）增「禁写阈值/计数具体数值」。 |
| a3-F010 | **resolved** | C-17（`wiring:10`）保留文件名 → **宪法 X**（ADR-0002 为来源记录）；T016（tasks:158）同步；六类目录 / notes 生命周期 → create-docs baseline。 |
| a3-F011 | **resolved** | C-08（`pattern:19`）继承 OSOT「被援引为现行权威」限定 + ADR 同判；T010（tasks:119）B2 条目 MUST 含限定句。 |
| a3-F012 | **resolved** | `[green: C-22]` 由 T005 移至 T004（tasks:93）；C-22.1–5 由 T021–T025 认领、C-23 由 T026；Notes（tasks:258）更新绿点语义；复算 `[green:]` 32 = 31 条款各 1 + 模板示例 1。 |

## 3. 本轮新增发现

### r2-a3-F001 · HIGH · inconsistency — C-17「新增节对基线枚举成员名集合命中 MUST 为空」与 T012/T016 强制写出 `README.md`/`index.md` 互斥

- **artifact**: `contracts/wiring-and-scope.contract.md:10`（C-17「重列」操作判定）· `tasks.md:132`（T012）· `tasks.md:158`（T016）· 对端基线：`docs/concepts/documentation-model.md:22`（保留文件名登记）；前提镜像：`requirements.md:250`（FR-017 同句）
- **statement**: 修复新增的「重列」操作判定把「存量重复不被扩大」的比较单位定为**基线枚举成员名集合**，并规定「新增节对该集合的**命中 MUST 为空**」。基线 owner 页 :22 的保留文件名登记包含 `README.md`（`index.md` 亦在同段出现）。修复后的 T012 要求 R2 节成文「源集 = 根入口 `README.md` 与全部 `index.md`」；T016 的裁决句括注要求「根入口 `README.md` 分层导航 + 各区域 `index.md`」。按字面（任何命中即违规），新增 R2 节必然违规；按「成组 ≥2 成员名」读法又与 C-17 前一分句重复、无法解释「MUST 为空」的平措辞。两种读法产出相反判定：作者按 T012/T016 写即违 C-17，按 C-17 字面写则 R2 规则无法成文。修复前该冲突被「未定义的操作判据」掩盖（第 1 轮 a1-F016 的 MEDIUM 只是不可判定），本修复将其机械化的同时未给规则必需指称留除外。
- **evidence（可复算）**: C-17 原句（`wiring:10`）与 T012/T016 原文并列；`docs/concepts/documentation-model.md:22` 登记表原文（含 `README.md`、`index.md`）；`grep -c 'README.md' .specify/specs/124-docs-pattern-discipline/tasks.md` 于 T012/T016 各 1 次。
- **propagation_surface**: owner 页 R2 节成文（T012/T016）→ T026 自指收口 → SC-010（supporting）/ 评审。无机械守卫判此项（五面不含重列检查），故无 gate 翻转，但规则不可同时满足。
- **recommendation（offer，不自动应用）**: 在 C-17（及 requirements FR-017 镜像句）加窄除外——规则句自身对根入口与索引文件名（`README.md`、`index.md`）的指称属**必需指称**，不计入重列；「命中为空」只约束以列表/枚举/表格成组重述他 owner 枚举的成员（≥2 成员）；同时明确 C-17 字节级 diff 允许 (α)(β) 处的结构性空行。

### r2-a3-F002 · MEDIUM · coverage gap — C-04/C-05.3 新委托给「评审维度」的两项检查在守卫契约与 T027 中无执行者

- **artifact**: `contracts/pattern-discipline.contract.md:12`（C-04 末句「判定表的存在与三态归属由评审维度核对」）· `:16`（C-05.3「投影新鲜度……评审与 reconcile 承担」）↔ `contracts/guard-module.contract.md:19–25`（§ 评审维度仅 4 项）· `tasks.md:180`（T027「按守卫契约 § 评审维度 逐项自查」同样仅 4 项）
- **statement**: 修复把「三行判定表的存在与三态归属」（C-04）与「投影新鲜度」（C-05.3）两项新检查委托给评审维度；requirements FR-020 的评审维度列表（:256）确含这两项，但守卫契约的 § 评审维度与唯一执行该清单的 T027 均未同步——T027 按「守卫契约 § 评审维度 逐项」执行，实际只覆盖 4 项，两项新义务无具名执行者。SC-001（final）的「承载……三态判定表」子句因此只剩计数检索（计正文位置，不验表存在）作为证据链。C-04 同一句内「三态归属（……供守卫地标核对）」与「由评审维度核对」并存，进一步使「谁核对」不明。
- **evidence**: 三处清单逐项比对（FR-020 5 项 vs guard 4 项 vs T027 4 项）；C-04 同句两个核对措辞原文。
- **propagation_surface**: T027 评审记录 → SC-001 判定表子句 / C-05.3 新鲜度义务的发现通道；评审维度（非 pytest）。
- **recommendation（offer）**: 把两项补入 guard-module § 评审维度与 T027 自查清单（或 T027 改指 FR-020 评审维度全集）；把 C-04 的「供守卫地标核对」改为「供评审核对」。

### r2-a3-F003 · MEDIUM · inconsistency — research M-04 的直达读数滞后于修复后的传递闭包谓词，T002 仍以其交叉核对冻结基线（cross-domain 前提：requirements FR-013）

- **artifact**: `research.md:34–39`（M-04：判定 = 索引面 markdown 链接**直达**；可达 16 / 孤儿 79）↔ `contracts/navigation-index.contract.md:12`（C-13 修复后 = 传递闭包唯一判法）· `tasks.md:82`（T002「判定口径按 requirements A-03，与 research.md M-03/M-04/M-05/M-06 交叉核对」）
- **statement**: 修复把 C-13/FR-013 的到达性从「文件级直达」改为「索引链传递闭包」，但 research.md 未随修复更新（该提交未触碰；修复记录 § Residual deferrals 的具名延后清单也**未列本项**）。M-04 的度量语义与读数仍是直达口径（可达 16 / 孤儿 79），T002 冻结孤儿基线时又指令与 M-04 交叉核对——基线将在两个不同谓词之间取值，两读数不可同面比较。
- **evidence（可复算）**: 本包一次性只读复算（内联脚本，不落盘）：按 FR-013 谓词（源集 `README.md` ∪ 全部 `index.md`；索引节点文件级链接的传递闭包）→ 可达 **25**，`docs/concepts/documentation-model.md` 仍为孤儿；按 M-04 直达 → 可达 16。谓词差异实际改变读数（16 vs 25），非措辞问题。`git log fe1908097^..HEAD -- research.md` 为空。
- **propagation_surface**: T002 冻结基线 → guard face 2 零新增读数 → T030 相对判据 → T027 基线诚实性评审；SC-004 / SC-010（supporting）的记录读数。方向 `current − baseline` 使闭包孤儿 ⊆ 直达孤儿，机械零新增不会误红，但基线的谓词诚实与 79/95 分母的跨文档一致性受损。
- **recommendation（offer）**: 更新 research M-04 为传递闭包口径并重采读数；或在修复记录补具名延后，由 T002 以 FR-013 为准重算并在 `docs-pattern-baseline.md` 注明谓词与读数来源。

### r2-a3-F004 · LOW · inconsistency — T024 的 face-4 确认清单窄于 C-22.4 的判红类

- **artifact**: `contracts/guard-module.contract.md:15`（C-22.4：两路径形 token / **目录路径** / 不可解析路径判红；**围栏内同形行不计**）↔ `tasks.md:177`（T024「确认缺指针近拷贝 / 两路径字面 / 不可解析路径三类反例判红、正例判绿」）· 对照 `tasks.md:93`（T004 作者行含目录路径与围栏排除）
- **statement**: 修复给 C-22.4/C-05.1 增了「目录路径判红」与「围栏内同形行不计」两个判定元素，T004 已同步，但 T024（face-4 的逐面验证行）的确认枚举仍只列三类，未含目录路径与围栏豁免（T024 未被 `fe1908097` 触碰）。逐面验证按 T024 执行会漏检新增判定元素；全模块 T026 仍覆盖，故影响有限。
- **evidence**: 两行原文并列；changed-task 清单（T001/T004/T005/T006/T007/T008/T010/T012/T014/T016/T017/T018/T021/T029/T033）无 T024。
- **propagation_surface**: T024 输出（`guard-faces.txt`）对 C-22.4 的验证宽度；无执行顺序影响。
- **recommendation（offer）**: T024 增「目录路径反例判红」与「围栏内示例不计、围栏外受检」两项确认。

### r2-a3-F005 · LOW · ambiguity — T016 的所有权分层内容 vs SC-006 的句子级计数 = 1（cross-domain 前提：requirements SC-006）

- **artifact**: `tasks.md:158`（T016 裁决句括注含「所有权分层：索引面 owner = docs 根索引层唯一……」）↔ `contracts/navigation-index.contract.md:14`（C-15 只强制一条裁决句 + 一条角色句）· 前提：`requirements.md:343`（SC-006 计数对象：正面指派句、句子级；「任何第二条正面指派句即为违规」）· `requirements.md:352`（SC-006）
- **statement**: SC-006 计数对象把「唯一 + owner 指派」的规范句计入。若作者按 T016 括注把所有权分层写成 owner 页 R2 节的独立句子（「索引面 owner（唯一）= docs 根索引层」），句子级计数将为 2（裁决句 + 分层句）→ SC-006 期望读数 1 不可达；若只落裁决句，则 T016 括注的分层内容是否成文未定。C-15/T016 均未写明分层是否入 owner 页正文。
- **evidence**: T016 括注原文；C-15 强制句清单；requirements:343 计数对象与「第二条正面指派句即违规」；计数对象措辞「其唯一 owner / 单一索引角色」覆盖分层句形态。
- **propagation_surface**: owner 页 R2 节成文 → T018 计数检索 → SC-006（supporting）/ T033。
- **recommendation（offer）**: T016 明示分层为作者核对表（不落 owner 页正文）；或要求分层并入同一裁决句（句子级计数仍 = 1）；或在 C-15 注明分层描述句不计入计数对象。

## 4. 确定性门读数（本轮只读复跑）

- `python3 .specify/scripts/python/validate-tasks.py .specify/specs/124-docs-pattern-discipline/tasks.md` → `PASS — 0 error(s), 0 warning(s)`，exit 0。
- 结构计数（可复算）: 任务行 34（`grep -cE '^- \[[ >]\]'`）；`[green:]` 32（31 条款各恰 1 + 模板示例 1，`sort | uniq -c` 逐条 1）；C-22 → T004、C-22.1–5 → T021–T025、C-23 → T026。
- 占位符扫描: `grep -rnE "TODO|TKTK|\?\?\?|FIXME|TBD" contracts/ tasks.md research.md` → 1 命中（C-21 的禁止性用语「另建 TODO/parked-idea 工件」），非未决占位符；其余零命中。
- 前提读数: owner 页 `##` 节数 = 6（C-17 「既有六节」referent 成立）；闭包复算可达 25、owner 页仍孤儿（T002 的预期成立）；`grep -rn 'notes/pre-change-measurements'` 零残留（F008 闭合无旧指针）。

## 5. Cross-domain notes（不作新判定依据）

- 修复记录（`repair-r1-gates.txt:67–72`）具名延后：data-model E-2/I-02、quickstart S-1、plan/feature-ref 的 E-7 与分母/作用域/检索域表述、registry——本包读对端仅作前提核验，**不判为未披露缺陷**；a2-F001 / a2-F002 的四态（其 HIGH 的 plan 级对端仍在）归 a2 复检包。
- a2-F003（README 平铺 vs 分层）的 owner 侧（C-13/C-15）已收口；data-model E-7 / V-08 的滞后属同名具名延后。
- `requirements.md` 被修复触碰（a1 域）→ 本包只作前提核验（FR-004/FR-013/FR-017/FR-020/度量口径/A-03），不作 a1 域新判定；其复检归 a1 包。

## 6. Anomalies

ANOMALY: C-17（`wiring:10`）的「新增节对基线枚举成员名集合命中 MUST 为空」与 T012/T016 强制写入 `README.md`/`index.md` 互斥（r2-a3-F001）；需编排者裁定读法（加必需指称除外 vs 重解判据范围）。本层只读且唯一写面为 findings 文件，未就地修。
ANOMALY: C-04/C-05.3 新委托给评审维度的两项检查（三态判定表存在性、投影新鲜度）在 `guard-module` § 评审维度与 T027 中缺席（r2-a3-F002）；需裁定执行者（补入清单 vs T027 改指 FR-020 全集）。
ANOMALY: `research.md` M-04 的直达口径读数（可达 16 / 孤儿 79）滞后于修复后的传递闭包谓词（C-13/FR-013），而 T002 仍指令以其交叉核对冻结基线；修复记录的具名延后清单**未列此项**（r2-a3-F003）。闭包口径实测可达 25，两谓词读数不同面。
ANOMALY: T024（`tasks:177`）的 face-4 确认清单未含修复新增的目录路径判红与围栏豁免（r2-a3-F004）；属局部纠正但本包无该写面。
ANOMALY: T016（`tasks:158`）的所有权分层内容与 SC-006 句子级计数 = 1 的落文形态未定（r2-a3-F005）；需裁定分层是否入 owner 页正文。

## 7. Metrics

- 第 1 轮必修集 5 条四态：resolved 5 / partially-resolved 0 / unresolved 0 / invalidated-by-change 0；附报 M/L 7 条：resolved 7。
- 本轮新增 5：HIGH 1 / MEDIUM 2 / LOW 2；新 HIGH 待独立验证波。
- 读数：条款 31（23+8）/ 任务 34 / 绿点 31+1 / validate-tasks PASS（0/0）。
- 域外前提核验文件 6 类：requirements 指定段、`documentation-model.md`、`data-model.md`、`quickstart.md`、`repair-r1-gates.txt`、README/index 链接面。
- 只读证明：除本文件外未创建或修改任何文件；未提交、未 push、未派发子代理、未写状态脊。
