# analyze-a3 — 跨产物一致性分析发现（124-docs-pattern-discipline）

**Package**: `analyze-a3`（第 1 轮，有界只读检测） · **Run**: `r20261211T040000Z-124a` · **Date**: 2026-12-11
**读域**: `contracts/`（5 文件）· `tasks.md` · `research.md`；只读对照 `docs/concepts/documentation-model.md`、`.specify/constitution.md`（X/XIV/XV/XVII/XIX）
**口径**: `skills/internal/analyze-artifacts/SKILL.md`（§ Domain and output budget · §5–§8）+ `references/detection-and-severity.md` + `references/validation-and-report.md`
**未执行（按派发纪律）**: 独立校验波（C/H）——「不派发」；覆盖会计与 prerequisite 脚本——读取 requirements/plan 等域外文件，按有界包跳过（由其读域包/编排者承担）。
**越域声明**: `requirements.md` / `plan.md` / `data-model.md` / `checklists/` / `test-evidence/`（本文件除外）/ registry 未读取、未作判定依据；涉及者逐条标 `cross-domain`。

## 发现汇总

| ID | Severity | Category | Artifact（路径:行/锚） | Statement（一行） | propagation_surface |
|----|----------|----------|------------------------|-------------------|---------------------|
| a3-F001 | HIGH | 内部不一致（F） | contracts/pattern-discipline.contract.md:12 (§C-04) | 两问三态分支重叠：owner 问「否」同时落入「MUST NOT 入文」与「允许」 | owner 页 R1 节（T007）→ face 5 钉句 / 文档作者 |
| a3-F002 | HIGH | 内部不一致（F） | contracts/navigation-index.contract.md:13 (§C-14) ↔ tasks.md:144 (T014) | 跨文档锚点：契约 MUST vs 任务 SHOULD，同一对象两种规范强度 | R2 owner 节（T014）→ 评审维度（T027） |
| a3-F003 | HIGH | 内部不一致（F） | contracts/navigation-index.contract.md:14 (§C-15) ↔ wiring-and-scope.contract.md:10 (§C-17) | 「R2 索引规则 owner」两个候选（docs 根索引层 / create-docs baseline）；「所有权声明计数=1」未定义计数对象 | R2 owner 节（T016）→ create-docs 接线（T017）→ SC-006 读数 |
| a3-F004 | HIGH | 歧义（B） | contracts/pattern-discipline.contract.md:36–37（§守卫义务） | 同一 owner 页：36 行要求指针行全解析判红，37 行称 owner 文档「不做判红」；示例行合法形态未定 | face 4（T024）+ R1 节作者（T008）+ GATE-1 |
| a3-F005 | MEDIUM | 歧义（B） | contracts/pattern-discipline.contract.md:14 (§C-05.1) | 「恰一个反引号路径」与「引用后可跟自由说明」冲突：说明文本内的反引号路径如何计数未定 | R1 节文法段（T008）+ face 4（T024） |
| a3-F006 | MEDIUM | 覆盖缺口（E） | contracts/navigation-index.contract.md:14/:24 (§C-15) ↔ tasks.md:159/:194 | SC-006 计数读数无具名生产者；SC-005 域内零具名锚点；T033 区间写法不产生逐 SC 证据 | US5 收口 / verification.md（T033） |
| a3-F007 | HIGH | 覆盖缺口（E/F） | contracts/wiring-and-scope.contract.md:13 (§C-20) ↔ tasks.md:190 (T029) | C-20 的 plan 级包含关系未被 T029 验证；27 成员投影不含任务实际写出的 17 个非成员证据文件 | 范围审计 / SC-008 → verification.md → 闭合门 |
| a3-F008 | MEDIUM | 内部不一致（F） | contracts/wiring-and-scope.contract.md:14 (§C-21) ↔ tasks.md:80 (T001) | 镜像基线 MUST 记于 test-evidence/，T001 实际写 notes/；T030 以 notes 基线比较 | 基线账本 / GATE-2 / T027 基线诚实性 |
| a3-F009 | MEDIUM | 歧义（B） | tasks.md:131 (T012) ↔ contracts/wiring-and-scope.contract.md:10 (§C-17) | R2 节被要求直写阈值「40」，与自指纪律「他人 owner 的值用指针」冲突；窗口 owner 是既有引擎 | owner 页 R2 节（T012）→ 本线自指验收（T026） |
| a3-F010 | MEDIUM | 内部不一致（F） | contracts/wiring-and-scope.contract.md:10 (§C-17) ↔ docs/concepts/documentation-model.md:22 | 「保留文件名」指针目标（create-docs baseline）vs owner 页自记来源（宪法 X / ADR-0002） | R2 节自指段（T016）→ docs 空间指针范例 |
| a3-F011 | MEDIUM | 歧义（B） | contracts/pattern-discipline.contract.md:19 (§C-08) | B2「带日期的记录」未带入 OSOT「never cited as current reality」限定；docs/decisions 的 ADR 落在边界上 | owner 页 B2 条目（T010）→ R1 语义评审（T027） |
| a3-F012 | LOW | 内部不一致（F） | tasks.md:93 (T005) · contracts/guard-module.contract.md:11 (§C-22) | C-22 绿点挂在红跑任务 T005，而非其满足点（T004 落地 + T021–T025 逐面） | 条款覆盖台账 / 追溯读数 |

**计数**: 12 条（HIGH 5 · MEDIUM 6 · LOW 1 · CRITICAL 0）。所有 HIGH 待编排者统一校验波（本包含「不派发」，检测不含校验）。

---

## 发现详述

### a3-F001 — HIGH — 内部不一致（F） — R1 两问三态不互斥
- **artifact**: `contracts/pattern-discipline.contract.md:12`（§C-04）；关联 `:11`（§C-03「按 C-04 输出三态」）。
- **statement**: C-04 规定「具体信息」判别 MUST 恰由两问构成，但分支集合不互斥：owner 问答「否」（无法指认唯一 owner）既落入「owner 问无法指认唯一 owner → 该事实 MUST NOT 入文」，又落入「两问任一『否』→ 非具体事实（允许）」。要区分「无 owner 的事实（禁入）」与「非事实的叙述（允许）」需要第三个判别（该文本单元是否在陈述事实），而条款禁止第三问。两个独立复核者可对同一「无 owner 的事实」给出相反判定，直接违反同句「两个独立复核者按本规则 MUST 得出同一判定」。
- **evidence**: `pattern:12` 逐分支对照即可复算；同一句的钉值 `An unowned concrete fact MUST NOT enter the documentation space.` 与「任一否→允许」分支冲突（按后者，unowned fact 属「非具体事实」而允许）。
- **propagation_surface**: R1 owner 节正文（`tasks.md:104` T007）→ face 5 仅钉两问与钉句、不钉分支（`guard-module.contract.md:16`）→ create-docs / improve-docs 的 R1 检查语义（T017）。不修则在 owner 页原样成文且不可复算。

### a3-F002 — HIGH — 内部不一致（F） — 跨文档锚点 MUST/SHOULD 漂移
- **artifact**: `contracts/navigation-index.contract.md:13`（§C-14）vs `tasks.md:144`（T014）。
- **statement**: C-14 规定跨文档引用「锚点 MUST 指向稳定标题」；T014 令 R2 节写成「锚点 SHOULD 指向稳定标题（锚点完整性不宣称机械保证）」。同一对象、同一作者面出现 MUST 与 SHOULD 两种规范强度，owner 页落哪个词取决于作者，评审按 C-14 会判 SHOULD 文本不达标。对照 `pattern:16`（§C-05.3 对 Source 锚点同样用 SHOULD）可见「锚点完整性不机械保证」的设计意图可能是 SHOULD，C-14 未同步措辞。
- **evidence**: 两处原文并列即可复算；`tasks.md:144` 明确写 SHOULD，`navigation:13` 明确写 MUST。
- **propagation_surface**: R2 owner 节链接规则（T014）→ 锚点完整性评审维度（`tasks.md:179` T027）。

### a3-F003 — HIGH — 内部不一致（F，兼 B） — R2 单一索引 owner 裁决未唯一落地
- **artifact**: `contracts/navigation-index.contract.md:14`（§C-15）· `:24`（C-15 可追溯性行）· `contracts/wiring-and-scope.contract.md:10`（§C-17）。
- **statement**: C-15 在同一句把 owner 指派给两个不同指称：「单一机器可读索引 MUST 有且只有一个 owner；Owner = docs 根索引层……其规则 owner 是 create-docs 的 Desired-State Baseline（按指针）」。C-17 又规定 R2 规范正文只落 `docs/concepts/documentation-model.md`、全仓规范正文计数 = 1。于是「R2 索引规则本身的 owner」有两个候选（owner 页 vs create-docs baseline），裁决未唯一落地。C-15 的可复算判据「按 requirements 度量口径的『全量机器可读索引』所有权声明计数 = 1」未定义「所有权声明」指载体声明还是规则声明，而强制的 R2 裁决句只声明「哪个面是索引」（`The docs root index layer is the single machine-readable index.`），face 5 也只钉该句与 Map 角色句，不钉「规则 owner」。
- **evidence**: 引文并列复算；C-15 追溯行（`navigation:24`）要求「owner 节裁决句定位 + SC-006 计数检索记录」，但无任一任务说明该计数检索的对象与产出（另见 F006）。
- **propagation_surface**: owner 页 R2 节（T016）→ create-docs Desired-State Baseline / Reconcile Loop 接线（T017）→ SC-006 读数（T018/T033）。两种读法产出不同的 owner 页文本与不同的「计数=1」判定。

### a3-F004 — HIGH — 歧义（B） — face 4 对 owner 页的判定义务自相矛盾
- **artifact**: `contracts/pattern-discipline.contract.md:36–37`（§守卫义务）；关联 `contracts/guard-module.contract.md:15`（§C-22.4）、`tasks.md:92`（T004 受检文档 = `docs/concepts/documentation-model.md`）、`tasks.md:105`（T008 在 R1 节写文法段）。
- **statement**: 同一文件（owner 页，也是唯一变更集 docs 文档）得到两种互斥判法：`:36` 要求「变更集文档……的指针行（如有）全部可解析」、解析失败判红；`:37` 称「owner 文档路径本身可携带 `Source:` 行（它是 owner，不做判红）」。若按 `:37` 读作完全豁免，face 4 的变更集断言自始不成立；若按 `:36` 执行，T008 在 R1 节写的 Source 行文法示例（占位路径、反例示范、多路径反例）会被守卫按「不可解析/多路径」判红，而契约未给示例的合法形态（代码块是否豁免、占位符是否允许、是否必须用真实可解析路径）。GATE-1 因此可能在内容正确时被自身守卫判红，或反之放过。
- **evidence**: `pattern:36` / `pattern:37` 原文并列；`guard:15` 明列「多路径字面、不可解析路径判红」；T004 明示受检文档为 owner 页。
- **propagation_surface**: face 4（T024）· R1 节作者（T008）· GATE-1（`tasks.md:29`）。

### a3-F005 — MEDIUM — 歧义（B） — Source 行「恰一个反引号路径」在自由说明下不可计数
- **artifact**: `contracts/pattern-discipline.contract.md:14`（§C-05.1）；关联 `contracts/guard-module.contract.md:15`（§C-22.4）、`tasks.md:176`（T024）。
- **statement**: C-05.1 允许「引用后可跟自由说明（非规范内容）」，同时要求 Source 行「随后恰含一个 owner 引用——反引号包裹的仓库根相对路径」。自由说明内若再出现反引号路径（例如解释性提及另一文档），整行反引号路径计数为 2；条款未界定「owner 引用」与说明文本的边界（首个反引号段？冒号后全部？），而 face 4 的反例「多路径字面判红」依赖该计数。两个实现者可对同一合法行给出绿/红不同判定。
- **evidence**: `pattern:14` 两句并列；`guard:15` / `tasks.md:176` 的「多路径字面……判红」；无任何子句说明转义、代码围栏或说明段排除规则。
- **propagation_surface**: R1 节文法段（T008）· face 4（T024）。

### a3-F006 — MEDIUM — 覆盖缺口（E） — SC-006 / SC-005 的具名证据生产者缺失（cross-domain: requirements.md）
- **artifact**: `contracts/navigation-index.contract.md:14`（§C-15 判据）· `:24`（C-15 追溯行「SC-006 计数检索记录」）↔ `tasks.md:159`（T018，只按 SC-001/SC-002 度量）· `tasks.md:194`（T033，只写「SC-001…SC-010」区间）。
- **statement**: C-15 的成功判据要求在 requirements 度量口径下完成「全量机器可读索引所有权声明计数 = 1」的检索记录（C-15 追溯行点名 SC-006），但 tasks 中无任何任务具名生产 SC-006 读数：T018 只做 R1/R2 规范正文的 SC-001/SC-002 检索，T033 的「SC-001…SC-010」区间写法不构成逐 SC 的证据产出。域内进一步核对：contracts 的可追溯性表只具名 SC-001/002/004/006/007/008/009/010；SC-005 在 contracts 与 tasks 中零具名锚点（仅 T033 区间隐含），SC-003 仅见于 GATE-4。成功判据→证据的链条在这三项上不可追溯。
- **evidence**: 复算 `grep -rn "SC-005" contracts/ tasks.md research.md` → 仅 research 中他特性 051 的同名读数；`grep -no "SC-0[0-9][0-9]" tasks.md` → 159/194/32 行；`grep -rno "SC-0[0-9][0-9]" contracts/` → 无 SC-003/SC-005。
- **cross-domain**: SC-005 / SC-006 的定义与度量口径在 `requirements.md`（域外，未读取）；本发现只判定「域内无具名生产者/锚点」。
- **propagation_surface**: US5 收口与 `verification.md` 的 SC 证据（T033）→ analyze / verify 门。

### a3-F007 — HIGH — 覆盖缺口（E/F） — C-20 的 plan 级包含关系未被验证；27 成员投影不含实写证据文件（cross-domain: plan.md）
- **artifact**: `contracts/wiring-and-scope.contract.md:13`（§C-20）↔ `tasks.md:190`（T029）· `tasks.md:41–67`（Plan-Derived Coverage 27 行）· `tasks.md:82`（T003 写 spec 根 `coverage-baseline.txt`）。
- **statement**: C-20 要求「变更集 MUST ⊆ plan 的 Expected Artifact Set，且 Expected Artifact Set MUST ⊆ requirements 的允许差异集 ①–⑩」；但其可复算判据只写「变更集与允许集之差 = 空」，T029 也只断言变更集 ⊆ 允许差异集 ①–⑩——plan 级包含关系（第一合取项）无任何验证动作。另一方面，tasks 自称投影的 27 成员中 test-evidence 仅有 `docs-pattern-baseline.md` 与 `verification.md` 两个成员；任务实际具名写出 13 个其余 `test-evidence/` 文件 + 3 个 `notes/` 文件（另加 spec 根 `coverage-baseline.txt`，共 17 个非成员路径），全部在 27 行投影之外。若 plan 的 Expected Artifact Set 恰为该 27 成员（tasks Basis 称「27 成员」），这些文件即越出 C-20 的允许集，而 T029 的检查按现文不会报红。
- **evidence**: 复算 `grep -oE '(test-evidence|notes)/[A-Za-z0-9._-]+' tasks.md | sort -u` → 17 路径（仅 `test-evidence/docs-pattern-baseline.md` 在 27 行表内；`verification.md` 在表内但不在该 grep 前缀内）；T003 的 `coverage-baseline.txt` 亦不在 27 行表内。
- **cross-domain**: plan 的 Expected Artifact Set 确切成员（是否含证据目录通配）在 `plan.md`（域外，未读取）；本发现的可确证部分是「T029 未验证第一合取项」与「tasks 自身投影与实写清单不一致」。
- **propagation_surface**: 范围审计 / SC-008（T029）→ `verification.md` → 本线闭合门。

### a3-F008 — MEDIUM — 内部不一致（F） — 镜像基线位置：test-evidence/ vs notes/
- **artifact**: `contracts/wiring-and-scope.contract.md:14`（§C-21）· `tasks.md:21`（DoD-4）↔ `tasks.md:80`（T001）· `tasks.md:191`（T030）。
- **statement**: C-21 要求「既有语料的 R2 违规……与镜像、测试的既有失败 MUST 在编辑前一次性冻结为基线并记录于 `test-evidence/`」，DoD-4 亦要求五类基线（含镜像失败对、测试失败名）采集于 `test-evidence/`；但 T001 把两顶帽子（镜像）与 reader 面基线写入 `notes/pre-change-measurements.md`，T030 又以「T001 编辑前基线」与 T028 终态比较。基线实际位置与 MUST 位置不一致；T027 的「冻结基线诚实性」评审按 C-21/DoD-4 在 `test-evidence/` 查找镜像基线时将找不到。
- **evidence**: 三处原文并列；T001 的唯一写面为 `notes/pre-change-measurements.md`；T030 明示比较的是 T001 基线而非 test-evidence 副本。
- **propagation_surface**: 基线账本 · GATE-2 与 T030 读数 · T027 基线诚实性评审。

### a3-F009 — MEDIUM — 歧义（B） — R2 节直写阈值 40 与自指指针纪律冲突
- **artifact**: `tasks.md:131`（T012「前 40 非空行窗口」）↔ `contracts/wiring-and-scope.contract.md:10`（§C-17「新增节 MUST NOT 重列其他 owner 的枚举/值」）· `contracts/guard-module.contract.md:17`（§C-23 同向）· `research.md:61`（`READER_WINDOW = 40`）。
- **statement**: T012 指示把「前 40 非空行窗口」直接写进 R2 节；C-12（`navigation:11`）的规范句也以该窗口定义声明规则。但该阈值 40 的机械 owner 是既有 reader 引擎（research:61 `READER_WINDOW = 40`，C-12 自称「复用既有 reader 面」），而 C-17/C-23 的自指纪律要求新增节对「其他 owner 的枚举/值」用指针而非重列。契约集未裁定 R2 节是该窗口的 owner 还是 consumer：若 consumer，owner 页成文即复制了他 owner 的值，按本线自己的漂移问会随引擎变化而过时；若 owner，则引擎成为规则的副本（宪法 VIII 代码优先次序下不成立）。
- **evidence**: 引文与 research:61 并列；C-17「枚举/值」未区分阈值与枚举。
- **propagation_surface**: owner 页 R2 节（T012）→ 本线自指验收（T026）与评审。

### a3-F010 — MEDIUM — 内部不一致（F） — 「保留文件名」指针目标非其 owner
- **artifact**: `contracts/wiring-and-scope.contract.md:10`（§C-17）· `tasks.md:157`（T016）↔ `docs/concepts/documentation-model.md:22` · `.specify/constitution.md:329`。
- **statement**: C-17 举例要求新增节把「保留文件名」枚举「一律指向 create-docs Desired-State Baseline 而非重列」；T016 重复该指令。但 owner 页既有节把同一登记表的来源明确记为 `Constitution Principle X, v1.7.0; ADR-0002`（documentation-model.md:22），宪法 X 自身承载该登记表（constitution:329）。同一事实因此有两个候选指针目标；R2 作者按 T016 指向 create-docs baseline 会把读者引向非该登记表 owner 的页面，与 C-17 同时要求的「按路径 + 锚点指向 owner」相悖。
- **evidence**: 三处原文并列；documentation-model.md:22 的括注是既有节（字节级受保护，T006 不动）。
- **propagation_surface**: R2 节自指段（T016）→ 本线要树立的 docs 空间指针范例（本特性的主题本身）。

### a3-F011 — MEDIUM — 歧义（B） — B2「带日期的记录」边界不可稳定判定
- **artifact**: `contracts/pattern-discipline.contract.md:19`（§C-08）；关联 `:17`（§C-06「逐项可判定」）、`.specify/constitution.md:369`（XIV 第三类合法重复「a dated record that is never cited as current reality」）、`docs/concepts/documentation-model.md:22`。
- **statement**: B2 以「带日期的记录」为类名，仅以 evidence / verification / review / history（各特性 `test-evidence/`、`.specify/history/`、`.specify/session/`）举例，未带入 OSOT 第三类合法重复的限定「never cited as current reality」。`docs/decisions/` 下的 ADR 是带日期的记录、位于 R1 主体集 `docs/` 内，且 ADR-0002 被 owner 页作为现行权威引用（即被援引为 current reality）——按 B2 字面可豁免，按 OSOT 则不应豁免。四例边界的第 ② 项由两个复核者可得出不同判定。
- **evidence**: C-06 的「逐项可判定」要求与 C-08 的宽类名并列；constitution:369 的限定条件；documentation-model.md:22 的 ADR 现行权威引用。
- **propagation_surface**: owner 页 B2 条目（T010）→ R1 语义评审（T027）→ `docs/decisions/` 的实际处理。

### a3-F012 — LOW — 内部不一致（F） — C-22 绿点挂在红跑任务
- **artifact**: `tasks.md:93`（T005，含 `[green: contracts/guard-module.contract.md#C-22]`）· `contracts/guard-module.contract.md:11`（§C-22）；关联 `tasks.md:92`（T004）、`:173–177`（T021–T025）、`:257`（Notes）。
- **statement**: 31 条款绿点各恰一次（复算见下），但 C-22 的认领行是 T005——该任务明确「在 R1/R2 节与声明均缺席的树上」运行并记录失败，且 Notes 称「内容作者行是条款转绿的认领行」。C-22 的实际满足点是 T004（模块落地）+ T021–T025（逐面夹具红 + 正例绿）；把绿点挂在红跑行与记账语义不一致，且 T004（守卫唯一写者）无任何绿点。
- **evidence**: 复算 `grep -o '\[green: [^]]*\]' tasks.md | wc -l` → 32（31 条款各 1 + §Format 的模板示例 1）；`grep -o '...' | sort | uniq -c` → 每条款恰 1，C-22 出现在 T005 行。
- **propagation_surface**: 条款覆盖台账 → 覆盖读数与评审追溯；不影响实现执行顺序。

---

## 覆盖摘要

### 条款 / FR 覆盖（域内可复算）

| 维度 | 读数 | 判定 |
|------|------|------|
| 契约文件 | 5（input-and-verbatim / pattern-discipline / navigation-index / guard-module / wiring-and-scope） | 齐备 |
| 条款体 | 23 primary + 8 sub（C-05.1–3、C-22.1–5）= 31 | 齐备 |
| primary 条款 ↔ FR | 23 条款对 FR-001…FR-023 一一对应（无重复、无缺口） | 通过 |
| 条款 ↔ 绿点 | 31 条款各恰 1 个 `[green:]`（+1 模板示例） | 通过（C-22 认领位置见 F012） |
| 契约 → 任务 | 每条款均有认领任务与验证行（Trace 表 + 绿点） | 通过 |

### 成功判据 → 证据链（域内）

- **具名链路**: SC-001/002/003 → T018/T033 + GATE-4；SC-004/010 → T030（经 C-21 追溯）；SC-007 → T019/T028（C-19 追溯）；SC-008 → T029（C-20 追溯）；SC-009 → T009（C-01/C-02 追溯）。
- **缺口**: SC-006 的计数检索记录无具名生产者（F006）；SC-005 域内零具名锚点、SC-003 仅 GATE-4（F006）；SC-008 的 plan 级包含关系未被验证（F007）。
- **cross-domain**: SC 定义与度量口径在 `requirements.md`；本包只判「域内证据链是否可追溯」。

### 特性链接 / 决策张力（未评估）

- 特性注册表（`.specify/features.md`、`.specify/features/124-…md`）与 `plan.md` 的 `## Decision Tensions` 均在读域之外；G（特性链接）与 I（决策张力记录）两面本包**未评估**，不代表通过。

## 宪法边界核对（X / XIV / XV / XVII / XIX）

- **X（文档命名与位置）**: 未发现冲突。R2 索引面（根入口 `README.md` + 区域 `index.md`）与宪法 X 的保留名登记表一致；`docs/concepts/documentation-model.md` 为合规小写 kebab-case 路径；本线不新增保留名。（owner 页保持既有无入站文件级链接状态，属 T002 冻结的存量基线，不是 X 冲突。）
- **XIV（单一真源）**: 未断言 CRITICAL 级冲突；但存在四处第十四条暴露：F003（规则 owner 双候选）、F007（范围包含证据文件出集）、F009（阈值 40 的重列风险）、F010（保留文件名指针目标非 owner）。契约作为设计来源的例外集 (i)–(iv) 定义在 `requirements.md`（域外），故未把契约自身复述判为 D 级；R2 节成文前必须先裁定 F003/F009/F010，否则 owner 页可能新增可漂移副本。
- **XV（面向读者可理解）**: 未发现面向人类消息的行话/上下文违规。强制钉值为英文陈述句（R1 两问、无 owner 句、R2 裁决句/角色句），对文档作者可读。F001 中「两复核者同判」不可达属规则内部缺陷，非 XV 消息面缺陷。
- **XVII（目录治理）**: 未发现冲突。`notes/` 在 038/039/051/052/053/056–060 等既有 spec 目录中已成惯例；`test-evidence/`（57 个 spec 目录）与 `test-evidence/analyze/`（122/123 先例）均非新种类；本线不新建目录种类。
- **XIX（不言自明）**: 未发现冲突。C-16 把索引维度落进 `/speckit.docs` 的 reconcile（desired state + 机械检查），符合 XIX「reconcile 机制承载该维度」。观察项：本线同时引入 R1 与 R2 两个维度；若评审把本线视为 XIX 意义上的 optimization task，需裁定「one information dimension」上限——本次按 C-01/C-02 的逐字委托（两规则同属一份指令增量）不判为冲突，留评审裁定。

## 系统性观察（不提高单条严重度）

1. **「载体 vs 规则 owner」的重复切分**（F003/F009/F010）：contracts 在索引载体、规则 owner、维护者之间反复分层，但未给出统一的指称与判据；本特性以指针纪律为主题，自身的指针目标却需要先行裁定。建议在写 R2 节前由编排者一次性裁定三处 owner 指称。
2. **成功判据的证据生产依赖散文而非具名任务**（F006/F007）：多条 SC 只在 T033 的区间写法或追溯表的评注中出现，缺少「谁产出该读数」的任务级绑定；这与 FR-023 的「相对基线读数」精神不一致，建议在 tasks 增补具名证据行或在 verification 的 SC 状态行中逐条绑定产出命令。

## 方法与度量

- **读取**: 9 个域内制品（5 contracts + tasks.md + research.md + documentation-model.md + constitution.md 指定条款）；未读域外文件作判定依据；未修改除本文件外的任何文件；未提交、未 push、未派发、未写状态脊。
- **机械复算命令**: 绿点数 `grep -o '\[green: [^]]*\]' tasks.md | wc -l`；条款/FR 映射用逐行正则解析（23/23 双射）；SC 具名检索 `grep -rno "SC-0[0-9][0-9]" contracts/ tasks.md`；证据文件清单 `grep -oE '(test-evidence|notes)/[A-Za-z0-9._-]+' tasks.md | sort -u`。
- **占位符扫描**: `grep -rnE "TODO|TKTK|\?\?\?|FIXME|TBD" contracts/ tasks.md research.md` → 1 命中：`contracts/wiring-and-scope.contract.md:14`（C-21）中的描述性用语「另建 TODO/parked-idea 工件」，属禁止性条款用词，非未决占位符；其余模式（TKTK / ??? / FIXME / TBD）零命中。
- **噪声控制**: 未把契约作为设计来源的条款复述、模板示例绿点、既有六节/pre-existing 孤儿与无声明存量判为发现；未把「本线不修存量、后续 reconcile 收敛」判为缺陷（C-21 已明确该边界）。
- **校验状态**: 本包为检测包；5 条 HIGH 的独立只读校验与降级率统计由编排者统一执行（本包被禁止派发）。回传异常行见包回执。
