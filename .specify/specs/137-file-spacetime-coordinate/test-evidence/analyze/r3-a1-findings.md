# Analyze r3-a1 Findings — Feature 137 文件时空坐标

- **Worker**: `r3-a1`（repair-r2 后复跑；只读分析，读域 requirements ↔ plan 一致性 / 宪法对齐 / 委托保真）
- **Read domain**: `.specify/specs/137-file-spacetime-coordinate/requirements.md`、`.specify/specs/137-file-spacetime-coordinate/plan.md`、`.specify/constitution.md`、brief `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/tmp/137-file-spacetime-coordinate/brief-requirements.md`；权威参照 `.specify/shared/guidelines/{one-source-of-truth,closed-set-claims,bilingual-expression,decision-tension}.md`、`.specify/shared/workflow/acceptance-hardening.md`；plan 指标性证据 `test-evidence/fact-impact-sweep.txt`。
- **Analysis time**: `2026-12-23T06:02:23Z`（worktree HEAD `e10a1cd01`，branch `137-file-spacetime-coordinate`；工作树除 `test-evidence/analyze/` 未跟踪目录外无脏改动）
- **Scan scope summary**:
  - 委托原文复算：按 `**Input**: User description: "` 前缀与 `的格式` 后行尾闭引号截取，得 len=195 / UTF-8 bytes=423 / SHA-256 `08479d9bfd1ee40ffc3866410f2852efe3b694d17b073f5de81bfff7d0a00898`，与 brief canonical 逐字节一致；`test-evidence/verbatim-check.txt` 读数一致（PASS）。
  - 结构计数：FR-001…FR-022 连续 22 条；SC-001…SC-010 连续 10 条且每条恰 1 个 `**Path**` 标记位于行尾（SC-001…SC-005 `final`、SC-006…SC-010 `supporting`，满足 execution 类至少一个 final）；Assumptions A-01…A-18 连续；Shared Strings STR-001…STR-008 全部被引用且无未定义引用；Clarifications 10 条 Q/A 逐条映射到 FR/SC/Assumptions。
  - 宪法对齐：`.specify/constitution.md` 26 条原则标题/顺序与 `plan.md` § Constitution Check 26 行逐字一致，26 Pass / 0 Partial / 0 Fail；逐条复查未发现无理由 Fail。
  - Decision Tensions：`python3 scripts/python/validate-decision-tensions.py --spec .specify/specs/137-file-spacetime-coordinate` → `status: ok`、`0 error(s), 0 warning(s)`、5 records；人工复核 T-001…T-005 六字段 + 两极点 + expected_sacrifice 绑定已声明 SC-NNN Source（SC-002/003/004/005）均成立。
  - SC→验收覆盖：plan § Success Criteria Acceptance Coverage 10/10 行；场景单元 `US1 场景 1`…`US6 场景 2` 的 US 编号均解析到 requirements 现有 `### User Story 1…6` 标题；verification/evidence 单元非空。
  - 路径/基线读数：`scripts/python/declaration_reader.py` 496 行、`shared/declarations/contract.yaml` 122 行、`shared/declarations/facts/path-time-positioning.yaml` 56 行（顶层键 `fact/kind/statement/consumers/former_carriers`，与 plan T-005 层 A 顶层键集一致）、`scripts/python/path-time-positioning.py` 1421 行、`shared/definitions/path-time-positioning-definitions.md` 209 行、`scripts/python/sync-mirrors.py` 861 行，均与 requirements 现状锚点一致；`.specify/features.md` `**Total Features**: 130` 且数据行 130（base `2e4bfa60a` 为 129/129），135/136 行 `Ready for Review`、137 行 `Planned`；`.specify/.tmp` 被 `.specify/.gitignore:30` 忽略；`pyproject.toml:7` `requires-python = ">=3.8"`；`.specify/workflow/git.md`、`scripts/python/script_interface_cli.py`、`scripts/python/gitignore-gate.py` 等被引路径存在。
  - 扫描方式：对 requirements.md / plan.md 全文做模式扫描（format+prefix、旧维度/旧键、硬编码/集合相等断言、`启动断言` 残留、聚合词、`[[STR]]` 消费、全角术语形、FR 在 plan 的显式提及等）；并核对其被引用证据文件 `test-evidence/fact-impact-sweep.txt`（672 行，F-1…F-11 + Additional 16 wiring-source measurement）。

## R2 四条 HIGH 闭合复核（独立读数）

1. **format 前缀分支移除 — 已闭合**：`requirements.md:196`（FR-007）与 `:197`（FR-008）、`:121`（US3 场景 3）、`:338`（SC-003）一致规定 `format` 只收结构化 `{filepath, hash}`、无文本输入面、无前缀分量；`locator`/`prefix` 等未知键属畸形结构化输入退出 2；缺失 `file://` 前缀的拒绝明确归文本定位符动作 `parse`/`resolve`/`check`（C-01/C-06）。全文 `format`+前缀模式命中 5 行，均为「拒绝不归 format」的表述，无残留反向断言；plan Summary/T-002/F-10/F-11 与之无冲突。
2. **分层事实校验 — 已闭合**：`requirements.md:203`（FR-013）、`:339`（SC-004）、`:289`（A-11）、`:272`（Key Entities）、`:180`（Edge Cases）、`:404`（Q-07）、`:308`（RS-005）与 `plan.md:55`（XIV）、`:125-132`（T-005）、`:426`（Complexity Tracking）统一为—层 A：schema/键集/类型 + 协议标量常量（`file://`/`@`、0/1/2）校验；层 B：四成员词表仅来自读取结果作为唯一发射词汇，不硬编码第二份成员表、不做集合/键集合相等断言；事实缺失/损坏/结构键集失配 exit 2。`启动断言`/`第二份对外值域` 残留 0 处；plan T-005 层 A 顶层键集与现有 fact YAML 顶层键一致。
3. **Fact Impact Sweep 扩至 F-10/F-11 — 已闭合**：`plan.md:342-370` 含 F-10（146 行）与 F-11（185 行）及遗漏节点等价裁决；`test-evidence/fact-impact-sweep.txt` 含 `## F-10`（:311）与 `## F-11`（:463）原始命中行；分类读数自洽（F-10：71+73+1 affected + 1 coincidental=146；F-11：144+36+1+1+2 + declarations 202 coincidental=185）。证据指针层面有一处误引，见 `r3-a1-F006`（不影响 premise 真实性）。
4. **3 处残留措辞统一 — 已闭合**：`requirements.md` / `plan.md` 中 `启动断言`=0、`最小发射条件表` 仅 `requirements.md:203` 一处且语义为「读取所得值域即发射条件表（单一真源）」，与层 B 一致；plan Constitution VI/XIV/Complexity 均已改为「声明事实分层启动校验」。

---

## Findings

### r3-a1-F001

- **Severity**: MEDIUM
- **Location**: `.specify/specs/137-file-spacetime-coordinate/requirements.md:193`（FR-004），对照 `:200`（FR-011）、`:174`（Edge Cases）、`:106`（US2 场景 3）、`:337`（SC-002）
- **Evidence**:
  - FR-004（:193）：`file://host/path` 无主机含义：…（若仓库根确有该路径的常规文件则按普通文件处理，否则 `path-absent`）
  - FR-011（:200）：路径目标 MUST 解析为该提交树中的常规文件 blob（mode `100644`/`100755`），树（`040000`）、符号链接（`120000`）、gitlink 子模块（`160000`）MUST 判 `not-a-file`（exit 1），路径在该提交树不存在…MUST 判 `path-absent`（exit 1）
  - Edge Cases（:174）：`file://host/path@<hash>` 中 `host/path` 即仓库根相对路径，若不存在则 `path-absent`
  - SC-002（:337）：树/符号链接/gitlink 判 `not-a-file`、不存在判 `path-absent`
- **Description**: 对 `file://host/path@<hash>` 且提交树中 `host/path` 为树/符号链接/gitlink 的情形，FR-004 的括号简写按字面读得 `path-absent`，与 FR-011 / Edge Cases / US2 场景 3 / SC-002 一致规定的 `not-a-file` 冲突；同一输入存在两个可辩护的结果类别。
- **Recommendation**: 将 FR-004 括号内改为「按普通 `<filepath>` 规则解析：常规文件可继续；树/符号链接/gitlink 按 FR-011 判 `not-a-file`；不存在判 `path-absent`」，与 FR-011/SC-002/Edge Cases 对齐（当前其余四处一致指向 `not-a-file`，故按次要措辞不一致记 MEDIUM）。

### r3-a1-F002

- **Severity**: MEDIUM
- **Location**: `.specify/specs/137-file-spacetime-coordinate/requirements.md:196`（FR-007）、`:198`（FR-009）、`:338`（SC-003）、`:398`（Clarification Q1）
- **Evidence**:
  - FR-007（:196）：`x` 为规范结构化位置值 `{filepath, hash}`…时 `parse(format(x)) == x` MUST 成立，对规范文本 `s`，`format(parse(s))` MUST 产出规范文本形态；同句规定 `format` 拒绝未知键「含已移除的 `anchor`/`selector`/`content_identity` 以及 `locator`/`prefix` 等文本/前缀键」MUST 退出 2。
  - FR-009（:198）：`parse` MUST 为纯词法解析单条文本定位符，返回 hash 输入、`input_category`、原样字面 `filepath` 与原 `locator`。
  - SC-003（:338）与 Q1（:398）重复 `parse(format(x)) == x` 与 `format(parse(s))` 写法。
- **Description**: 按字面读，`parse` 的输出至少含 `hash`/`input_category`/`filepath`/`locator` 四个字段，不可能等于只含 `{filepath, hash}` 的 `x`；且 `format(parse(s))` 若把 `parse` 输出整体作为结构化输入交给 `format`，会因含未知键 `locator`（及 `input_category`）触发 FR-007/FR-008 的「畸形结构化输入退出 2」，与「MUST 产出规范文本形态」字面冲突。往返性质与比较域在 requirements 内未定义（推断意图为对 `{filepath, hash}` 坐标字段做投影比较）。
- **Recommendation**: 在 FR-007/SC-003/Q1 明确比较域与组合方式，例如：`project_{filepath,hash}(parse(format(x))) == x`；`format(parse(s))` 指把 `parse` 结果抽取出的 `{filepath, hash}` 作为 `format` 输入（或定义等价的组合接口）。若 plan/contract（如 C-12/C-20）已定义投影，请在此处补契约指针，避免字面读法冲突。

### r3-a1-F003

- **Severity**: MEDIUM
- **Location**: `.specify/specs/137-file-spacetime-coordinate/requirements.md:190`（FR-001），输入行 `:18-19`；对照 `test-evidence/verbatim-check.txt:2` 方法与 brief §1
- **Evidence**:
  - FR-001（:190）：「唯一比较窗口为 `**Input**` 行中 `User description: "` 前缀与其后闭环引号 `"` 之间的 payload（前缀与闭引号显式排除在窗口外…）」
  - 实际 `**Input**` payload 内部含 ASCII 引号 `"文件的时空坐标"`（:18）。
  - 复算（2026-12-23，Python）：若以 `User description: "` 之后**第一个** `"` 为闭引号，得 len=41、bytes=115、sha256=`fbd411be47f50fccfbbfea75a6b249f6787130676dfa4bf482a1208e9fdf3b80`；以 `的格式` 后行尾 `"` 为闭引号，得 len=195、bytes=423、sha256=`08479d9b…0898`（与 canonical 及 `verbatim-check.txt` 一致）。
- **Description**: FR-001 声称「唯一比较窗口」，但「其后闭环引号」未钉死为字段行尾（`的格式` 后的）引号；由于 payload 自身含成对 ASCII 引号，不同确定性提取器可得到 41 字符与 195 字符两种窗口，与「唯一」及 195/423/sha 断言的可判定性相左。
- **Recommendation**: 在 FR-001 明确闭引号为 `的格式` 之后、`**Input**` 字段行尾换行前的 `"`（即 payload 内允许出现字面 ASCII 引号，取字段末引号），与 brief §1 推荐做法及 `verbatim-check.txt` 方法一致。

### r3-a1-F004

- **Severity**: MEDIUM
- **Location**: `.specify/specs/137-file-spacetime-coordinate/requirements.md:246`（采用分类表「评审记录/验证记录/checkpoint/状态脊/seal 回执」行既有 owner 指针列），对照 `:228`（状态脊行）
- **Evidence**:
  - :246 指针列：`skills/external/sdd-loop-driver/references/stage-prompts.md`；`state-awareness.md`；`scripts/python/loop-state.py`；`scripts/python/seal-utils.py`
  - :228 正确指针：`skills/external/sdd-loop-driver/references/state-awareness.md`；`skills/external/sdd-loop-driver/scripts/loop-state.py`
  - 路径实测：`scripts/python/loop-state.py` 不存在；仓库中实际只有 `skills/external/sdd-loop-driver/scripts/loop-state.py`；`state-awareness.md` 实际位于 `skills/external/sdd-loop-driver/references/state-awareness.md`。
- **Description**: 采用分类表的既有 owner 指针含一个不可解析路径（`scripts/python/loop-state.py`）与一个裸文件名（`state-awareness.md`），违反 One Source of Truth 的「reference is a path … MUST be resolvable」要求，且与同文档 :228 的完整正确路径不一致。
- **Recommendation**: 将 :246 指针改为完整路径：`skills/external/sdd-loop-driver/references/state-awareness.md` 与 `skills/external/sdd-loop-driver/scripts/loop-state.py`（与 :228 一致）。

### r3-a1-F005

- **Severity**: MEDIUM
- **Location**: `.specify/specs/137-file-spacetime-coordinate/requirements.md:314-326`（§ Execution Premises 表）对照 `.specify/specs/137-file-spacetime-coordinate/plan.md:372-384`（§ Execution Premises）
- **Evidence**:
  - requirements § Execution Premises（:318-326）含完整 `ID | Premise | Evidence | Status | Decision` 7 行表（EP-001…EP-007 状态：6 verified + EP-005 unverified；Decision 均 `—`）；其说明（:316）自述「这些 id 的 `Evidence` / `Status` / `Decision` 权威读数由 plan 阶段的 `plan.md` § Execution Premises 拥有并测量」。
  - plan § Execution Premises（:376-384）为同名 7 行表，Status/Decision 与 requirements 一致、Evidence 措辞不同。
  - `.specify/shared/workflow/acceptance-hardening.md:484`：「Mandatory in `plan.md` of an `execution`-class feature.」；`:299`（A13 boundary）：「The same fact MUST live in exactly one of them, and the others reference it (`see § …`), never copy it」；`.specify/shared/guidelines/one-source-of-truth.md:31-41`：除 mechanical/guard copy 与 dated record 外，重复事实为 drifting copy，MUST 转为引用；`.specify/constitution.md:391` 同旨。
- **Description**: requirements.md 在说明自己只声明 EP 及其陈述、并承认 plan 为权威读数 owner 的同时，仍携带整列 `Evidence`/`Status`/`Decision` 副本（同批状态值重复写两处）。requirements 是现行 spec 工件而非 dated record，该副本属 drifting copy，状态若后续在 plan/implement 重测会产生静默分叉。
- **Recommendation**: requirements 只保留 `ID | Premise`（或纯指针 `see plan.md § Execution Premises`），把 `Evidence`/`Status`/`Decision` 实际列值删除或改为引用；若 requirements 结构校验需要完整列，至少将三列改为指针并说明取值 owner。

### r3-a1-F006

- **Severity**: MEDIUM
- **Location**: `.specify/specs/137-file-spacetime-coordinate/plan.md:384`（EP-007 Evidence）；证据文件 `.specify/specs/137-file-spacetime-coordinate/test-evidence/fact-impact-sweep.txt:173-194`（F-4）、`:195-245`（F-5）、`:653-671`（Additional 16 wiring-source measurement）
- **Evidence**:
  - EP-007（plan.md:384）：`test-evidence/fact-impact-sweep.txt` F-4/F-5（16 源 grep 命中 16 条纯指针、零旧字面量；`contract.yaml` 登记不变见 F-5）
  - 实测：F-4 是 `result_categories|RESULT_CATEGORIES` 命中（:173-194）；F-5 是 `contract.yaml` 登记/行数命中（:195-245），均不含 16 接线源 grep；16 源实测位于未编号的 `## Additional 16 wiring-source measurement (outside tests/; read-only)`（:653），其 grep 原始命中为 :655-671 共 **17 行**——16 条接线源行 + `skills/external/sdd-loop-driver/references/efficiency-model.md:225`（`git show <commit>:requirements.md`，既有 git 用法，该节未对其做 coincidental 分类）。
- **Description**: EP-007 的 Evidence 指针把 16 接线源测量误引到 F-4/F-5（指向无关事实类别/登记行），读者按指针打开找不到对应测量；同时「16 源 grep 命中 16 条」与原始输出的 17 行差一条未分类命中（efficiency-model.md:225）。Premise 本身成立（16 条接线源确为纯指针、零旧字面量，`contract.yaml` 122 行不变亦属实）。
- **Recommendation**: 将 EP-007 Evidence 中的 `F-4/F-5` 改为 `§ Additional 16 wiring-source measurement`（或补一个正式 F 编号）；在该节对 `efficiency-model.md:225` 标注 `coincidental`（既有 `git show <rev>:<path>` 用法），并把计数写成「16 源 = 16 条纯指针命中（另 1 条 coincidental）」或等价表述。

### r3-a1-F007

- **Severity**: MEDIUM
- **Location**: `.specify/specs/137-file-spacetime-coordinate/requirements.md:203`（FR-013）；`.specify/specs/137-file-spacetime-coordinate/plan.md:125`（T-005 decision）、`:131`（T-005 expected_sacrifice）、`:284`（F-4 expected re-pin）
- **Evidence**:
  - FR-013（requirements.md:203）：该事实缺失、损坏或结构/键集不合（含必填键缺失、类型错误、`statement` 键集滞留 `anchor_kinds`、协议标量常量值不符）MUST 退出 2 且不输出结果…；四成员词表被篡改加入未实现成员时不靠代码内第二份成员表检测（T-005 expected_sacrifice），由结构/键集校验与引擎控制流 fail-closed。
  - T-005 decision（plan.md:125）：层 B 四成员词表成员 MUST 仅来自读取结果并作为唯一发射词汇，引擎代码 MUST NOT 硬编码与事实并行的成员表、MUST NOT 对这些成员做集合/键集合相等断言 against 硬编码期望值。
  - T-005 expected_sacrifice（plan.md:131）：事实被篡改加入未实现成员时不能靠第二份成员表做集合失配检测，只能依赖结构/键集校验与引擎控制流本身 fail-closed（退出 2、不静默接受）。
  - F-4（plan.md:284）：tamper 夹具改删 `not-a-file` 或新增未声明成员（未写期望结果）。
- **Description**: 「向合法列表追加一个未实现成员」不改变键集与类型，层 A 结构/键集校验无法发现；层 B 又禁止以硬编码期望集合做成员比较。FR-013 与 T-005 的「引擎控制流 fail-closed（退出 2、不静默接受）」容易被读成「仅启动即应 exit 2」，而这恰会要求被禁止的硬编码成员表比较；另一读法是「仅在该成员被实际执行/发射时由控制流兜底 fail-closed（如 `--action <未声明动作>` 落空退出 2），未触发的多余成员不导致启动失败」。plan F-4 的 tamper 夹具重钉指示只写「改删 `not-a-file` 或新增未声明成员」而未给期望 verdict，实现与守卫作者无法判定该夹具应断言 exit 2 还是断言不触发失配。
- **Recommendation**: 在 FR-013 / T-005 明确「新增未实现成员」的唯一期望行为（例如：启动时结构/键集校验通过、不做成员集合相等断言；当被篡改成员被实际触发时由控制流 fail-closed 退出 2、不输出伪造结果；未被触发的多余成员不改变输出），并据此在 plan F-4 写出该 tamper 夹具的期望结果（删 `not-a-file` 若属结构/控制流可检情形也应写明预期），保持层 A/层 B 边界不被破坏。

### r3-a1-F008

- **Severity**: LOW
- **Location**: `.specify/specs/137-file-spacetime-coordinate/requirements.md:360-373`（Shared Strings 表 :362-371 的 `Consumed by` 列）
- **Evidence**: 以 `[[STR-NNN]]` 实引统计对照表列：
  - STR-001 列 `FR-002, SC-005, SC-008`；实际 FR/SC 引用还含 `FR-003, FR-014, FR-015`。
  - STR-002/STR-003 列缺 `FR-014, SC-005`；STR-005 列缺 `FR-004, FR-005, FR-007, FR-009, FR-017, SC-001, SC-004`；STR-004 列仅 `FR-004, FR-006, SC-003`，实际还含 `FR-005, FR-007, FR-008, FR-009, FR-013, FR-017, SC-001, SC-004`；STR-006 列缺 `FR-004, FR-006, FR-007, FR-009, FR-017, SC-003, SC-004, SC-005`；STR-007 列缺 `FR-015, FR-019`。
  - 所有 `[[STR-NNN]]` 引用均可解析（无未定义 STR），缺陷仅在 `Consumed by` 清单不完整。
- **Description**: `Consumed by` 列只列了部分消费者，与正文实际引用不一致；若读者将其视作消费方清单会得到错误事实（同一文档内两份清单漂移）。
- **Recommendation**: 要么在表头/引注中明确 `Consumed by` 为主要消费者（代表性清单），要么由脚本从正文 `[[STR-NNN]]` 引用机械导出补齐；避免无说明的部分清单被当作权威枚举。

### r3-a1-F009

- **Severity**: LOW
- **Location**: `.specify/specs/137-file-spacetime-coordinate/requirements.md:266`（Key Entities），对照 `:1`（标题）、`:24`（Feature Name）、`:345`（SC-010）；`plan.md:1, :4`；STR-007 定义 `requirements.md:370`；FR-003 `:192`、FR-019 `:209`；`.specify/shared/guidelines/bilingual-expression.md:59-67`（覆盖定义面封闭集）
- **Evidence**:
  - STR-007（:370）：`文件时空坐标(File Space-Time Coordinate)`（半角括号、中文在前）。
  - Key Entities（:266）：`- **File Space-Time Coordinate（文件时空坐标）**：由协议前缀…`（全角括号、英文在前）。
  - 标题/Feature Name（:1、:24、:345；plan :1、:4）使用 `File Space-Time Coordinate（文件时空坐标）`（全角、英文在前，与既有 Feature 命名惯例如 135 的 `Path-Time Positioning（文件路径的时空定位）` 一致）。
  - bilingual-expression.md:59-67 的覆盖定义面封闭集不含 `.specify/specs/` 下的 spec 文档，机械检查器不覆盖 requirements/plan。
- **Description**: 同一份 requirements 中并存两种形态：定义性陈述句（FR-002/FR-003/SC-001 等）使用 STR-007 半角中文优先形，Key Entities 的加粗定义式行却使用英文优先全角括号形；标题与 Feature Name 沿用了项目 feature 名惯例。因 spec 文档不在 Bilingual Expression 覆盖封闭集、且 FR-003/SC-001 只约束 owner/glossary/framework-map 的定义处，这不构成机械违规，但存在「各文档一致」的观感与检索形态分叉风险。
- **Recommendation**: 将 Key Entities 首行改为 STR-007 逐字形 `文件时空坐标(File Space-Time Coordinate)`（或明确该行是 Feature Name 形态并说明其不受 STR-007 定义处约束）；标题/Feature Name 保持既有命名惯例，可在 spec 内注一句「Feature Name 采用既有 `English（中文）` 命名形，不作坐标术语定义」。

### r3-a1-F010

- **Severity**: LOW
- **Location**: `.specify/specs/137-file-spacetime-coordinate/plan.md:48`（Constitution Check 行 VII）；`.specify/specs/137-file-spacetime-coordinate/requirements.md:36`（Related Feature 绑定裁定）；`.specify/constitution.md:323`
- **Evidence**:
  - 宪法 VII（:323）：`Feature reuse-first: bind evolution/refactor specs to an existing Feature (many-specs-to-one-feature); create a new Feature only when none fits`。
  - requirements.md:36：「无既有 Feature 以…为职责；135 是同一能力的上一版且已是 `Ready for Review`（其坐标协议定义被 137 取代，但 135 档案只读不改）。按固定身份新建独立 Feature 137…」。
  - brief §5 固定身份 137；plan.md:48 行 VII Pass evidence 只写「本阶段止于 Planned…135/136 不回退…」，未引用 :36 的复用-first 绑定裁定。
- **Description**: 本特性是对既有 135 能力的原地演进却新建 Feature 137，直接触及宪法 VII 的「reuse-first / create a new Feature only when none fits」；给定 brief 固定身份 137 与 requirements 的绑定裁定，Pass 结论可辩护，但 plan 的 Constitution Check 证据未指向该裁定，读者仅看 plan 会看到一条未经说明的 Pass。
- **Recommendation**: 在 plan 行 VII（或行 II）的 Evidence 中补指针到 `requirements.md § Related Feature` 的绑定裁定（固定身份 137、135 作为上一版且状态只读不改、FR-018 保障），使 Pass 的宪法对齐依据在 plan 内自含可核。

### r3-a1-F011

- **Severity**: LOW
- **Location**: `.specify/specs/137-file-spacetime-coordinate/requirements.md:345`（SC-010）；对照当前 `.specify/features.md` 137 行 `Status: Planned`、`.specify/features/137-file-spacetime-coordinate.md` `**Status**: Planned`；`plan.md:19`、`:169-171`、`:209-210`
- **Evidence**:
  - SC-010（:345）：`.specify/features.md` 含 137 行且 `Status: Draft`…该详情存在且 `**Status**: Draft`…本阶段未创建/修改任何 plan-owned 文件。
  - 实测：`features.md` 137 行 Status = `Planned`；`features/137-file-spacetime-coordinate.md` **Status** = `Planned`（plan 阶段按 EAS `lifecycle-target` 合法翻转为 `Planned`，plan.md:19 写明）。
- **Description**: SC-010 把 requirements 阶段的瞬时快照（两载体 `Draft`、未创建 plan-owned 文件）写成验收断言；在 plan 阶段合法翻转状态后，该 SC 的字面检查在当前树已不成立，若 implement/review 照字面复核会误判 fail（依赖「本阶段」语义当成历史断言解读）。
- **Recommendation**: 将 SC-010 明确标注为「requirements 阶段快照（以 dated 证据为准）」并拆分出流程不变量（137 行存在、`Total Features`==数据行数、`Spec Path`/`Feature Details` 正确、135/136 状态未回退），或引用 FR-020 的阶段作用域，避免后续阶段把 Draft 断言当现行验收条件。

---

## 汇总

| 严重度 | 数量 | 条目 |
|--------|------|------|
| CRITICAL | 0 | — |
| HIGH | 0 | — |
| MEDIUM | 7 | r3-a1-F001 … r3-a1-F007 |
| LOW | 4 | r3-a1-F008 … r3-a1-F011 |
| 合计 | 11 | — |

- **零发现声明**：CRITICAL=0；HIGH=0（R2 四条 HIGH 经当前制品独立复核均已闭合；repair-r2 未引入新的 CRITICAL/HIGH）。
- **域内无发现项**：
  - 委托原文逐字保真（FR-001）：195 字符 / 423 字节 / SHA-256 `08479d9b…0898` 全等，`verbatim-check.txt` PASS。
  - 编号与结构完整性：FR-001…FR-022、SC-001…SC-010、A-01…A-18、STR-001…STR-008 全部连续且引用可解析；SC 全部带唯一行尾 `**Path**` 且 execution 类 final 数=5（≥1）。
  - 宪法逐条对齐：26/26 原则标题与顺序匹配，全 Pass，无 unjustified Fail（仅 F010 证据指针补充建议）。
  - Decision Tensions：`validate-decision-tensions.py --spec .specify/specs/137-file-spacetime-coordinate` → `status: ok`、`0 error / 0 warning`、5 records；expected_sacrifice 均映射已声明 Measurement Sources。
  - SC→验收覆盖：plan 表 10/10，场景单元全部解析到既有 User Story 标题；Clarifications 10 条裁决均已写回 FR/SC/Assumptions，无遗留阻塞 Q（Q-01/Q-02 已按 Disposition 移交 plan 并记录）。
